# Object store: every object is "<type> <size>\0<content>", named by its SHA-1,
# zlib-compressed at .gito/objects/<first 2 hex>/<last 38 hex>.
import os
import hashlib
import zlib
from gito import repo

# True if an object with this hash is stored.
def hashexists(thehash):
    return os.path.isfile(object_path(thehash))

# Hash -> file path (2/38 split keeps folders small).
def object_path(thehash):
    return os.path.join(repo.GITO_DIR,"objects",thehash[:2],thehash[2:])

# Raw bytes of a file ("rb": binary-safe).
def read_file(file):
    with open(file,"rb") as f:
        return f.read()

# Hash header+content; if ifsave, also store it compressed. Returns the hex hash.
def write_object(typeof,content,ifsave):
    header = f"{typeof} {len(content)}\0"
    header = header.encode()
    thehash = hashlib.sha1(header+content)
    thehash = thehash.hexdigest()
    if(ifsave):
        data = zlib.compress(header+content)
        os.makedirs(os.path.join(repo.GITO_DIR,"objects",thehash[:2]),exist_ok=True)
        path = object_path(thehash)
        with open(path,"wb") as f:
            f.write(data)
    return thehash

# Returns (content, type, size). Split at the first \0 only: content may contain \0.
def read_object(thehash):
    path = object_path(thehash)
    with open(path,"rb") as f:
        comp_data = f.read()
        decomp_data = zlib.decompress(comp_data)
        header , content = decomp_data.split(b"\x00",1)
        header_parts = header.decode().split()
        return content , header_parts[0] , header_parts[1]

# Store a folder as a tree (post-order DFS: children first). Returns its hex hash.
# Entry: "<mode> <name>\0<20 raw hash bytes>". Empty subfolders return None (git skips them);
# the root always gets a tree, even if empty.
def write_tree(folder,isroot):

    # Git's order: byte order, folders compared as "name/".
    def sort_key(name):
        full_path = os.path.join(folder,name)
        if os.path.isdir(full_path):
            return name.encode() + b"/"
        return name.encode()

    inside = sorted(os.listdir(folder),key=sort_key)
    entries = []
    for name in inside:
        if name == ".gito" or name == ".git":
            continue
        full_path = os.path.join(folder, name)
        if os.path.isdir(full_path):
            thehash = write_tree(full_path,False)
            if thehash is None:
                continue
            entries.append(b"40000 " + name.encode() + b"\0" + bytes.fromhex(thehash))
        else:
            thehash = write_object("blob",read_file(full_path),True)
            entries.append(b"100644 " + name.encode() + b"\0" + bytes.fromhex(thehash))
    if len(entries)==0 and not isroot:
        return None
    return write_object("tree",b"".join(entries),True)

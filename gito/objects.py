import os
import hashlib
import zlib
from gito import repo

def hashexists(thehash):
    return os.path.isfile(object_path(thehash))

def object_path(thehash):
    return os.path.join(repo.GITO_DIR,"objects",thehash[:2],thehash[2:])

def read_file(file):
    with open(file,"rb") as f:
        return f.read()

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

def read_object(thehash):
    path = object_path(thehash)
    with open(path,"rb") as f:
        comp_data = f.read()
        decomp_data = zlib.decompress(comp_data)
        header , content = decomp_data.split(b"\x00",1)
        header_parts = header.decode().split()
        return content , header_parts[0] , header_parts[1]

def write_tree(folder,isroot):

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
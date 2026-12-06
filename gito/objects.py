import os
import hashlib
import zlib
from gito import repo

def hashexists(thehash):
    return os.path.isfile(object_path(thehash))

def object_path(thehash):
    return os.path.join(repo.GITO_DIR,"objects",thehash[:2],thehash[2:])

def hash_object(file,ifsave):
    with open(file,"rb") as f:
        content = f.read()
        header = f"blob {len(content)}\0"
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
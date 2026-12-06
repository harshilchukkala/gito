import os
import hashlib
import zlib
from gito import repo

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
            path = os.path.join(repo.GITO_DIR,"objects",thehash[:2],thehash[2:])
            with open(path,"wb") as ff:
                ff.write(data)
        return thehash
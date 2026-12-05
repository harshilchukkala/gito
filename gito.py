import sys
import os
import hashlib
import zlib

def ifhash(file,ifsave):
    with open(file,"rb") as f:
        content = f.read()
        header = f"blob {len(content)}\0"
        header = header.encode()
        thehash = hashlib.sha1(header+content)
        thehash = thehash.hexdigest()
        if(ifsave):
            data = zlib.compress(header+content)
            if not (os.path.isdir(".gito")):
                print("not a gito repository (run init first)")
                sys.exit(1)
            os.makedirs(f".gito/objects/{thehash[:2]}",exist_ok=True)
            path = f".gito/objects/{thehash[:2]}/{thehash[2:]}"
            with open(path,"wb") as ff:
                ff.write(data)
        print(thehash)

def ifinit():
    os.makedirs(os.path.join(".gito","objects"),exist_ok=True)
    os.makedirs(os.path.join(".gito","refs","heads"),exist_ok=True)
    head = os.path.join(".gito","HEAD")
    with open(head,"w") as headf:
        headf.write("ref: refs/heads/main\n")
    print("gito has been initialised")
    
def ifcat():
    print("cat-file was called")

def main():
    if(len(sys.argv)<2):
        print("no argument passed down")
        sys.exit(1)

    if(sys.argv[1]=="init"):
        ifinit()
    elif(sys.argv[1]=="hash-object"):
        if(len(sys.argv)<3):
            print("no file passed down")
            sys.exit(1)
        if(sys.argv[2]=="-w"):
            index = 3
            save = True
        else:
            index = 2
            save = False
        if(len(sys.argv)<index+1):
            print("no file passed down")
            sys.exit(1)
        if not (os.path.isfile(sys.argv[index])):
            print("file doesn't exist")
            sys.exit(1)
        ifhash(sys.argv[index],save)
    elif(sys.argv[1]=="cat-file"):
        ifcat()
    else:
        print("command not found")
        sys.exit(1)

main()

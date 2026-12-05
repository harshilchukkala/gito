import sys
import os
import hashlib

def ifhash(file):
    with open(file,"rb") as f:
        content = f.read()
        header = f"blob {len(content)}\0"
        header = header.encode()
        thehash = hashlib.sha1(header+content)
        thehash = thehash.hexdigest()
        print(thehash)

def ifinit():
    os.makedirs(os.path.join(".gito","objects"),exist_ok=True)
    os.makedirs(os.path.join(".gito","refs","heads"),exist_ok=True)
    head = os.path.join(".gito","HEAD")
    with open(head,"w") as headf:
        headf.write("ref: refs/heads/main\n")
    print("gito has been intialised")
    
def ifcat():
    print("cat-file was called")

def main():
    if(len(sys.argv)<2):
        print("no argument passed down")
        sys.exit(1)

    if(sys.argv[1]=="init"):
        ifinit()
    elif(sys.argv[1]=="hash-object"):
        ifhash(sys.argv[2])
    elif(sys.argv[1]=="cat-file"):
        ifcat()
    else:
        print("command not found")
        sys.exit(1)

main()

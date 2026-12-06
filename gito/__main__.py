import sys
import os
from gito import repo
from gito import objects

def main():
    if(len(sys.argv)<2):
        print("no argument passed down")
        sys.exit(1)

    if(sys.argv[1]=="init"):
        repo.init()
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
        if (not (repo.exists())) and save:
            print("not a gito repository (run init first)")
            sys.exit(1)
        print(objects.hash_object(sys.argv[index],save))
    elif(sys.argv[1]=="cat-file"):
        # ifcat()
        print("cat is called")
    else:
        print("command not found")
        sys.exit(1)

main()
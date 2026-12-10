import sys
import os
from gito import repo
from gito import objects
from gito import commit

def main():

    if len(sys.argv)<2 :
        print("no argument passed down")
        sys.exit(1)


    if sys.argv[1]=="init" :
        repo.init()


    elif sys.argv[1]=="hash-object" :

        if len(sys.argv)<3 :
            print("no file passed down")
            sys.exit(1)

        if sys.argv[2]=="-w" :
            index = 3
            save = True
        else:
            index = 2
            save = False

        if len(sys.argv)<index+1 :
            print("no file passed down")
            sys.exit(1)

        if not os.path.isfile(sys.argv[index]):
            print("file doesn't exist")
            sys.exit(1)

        if not repo.exists() and save:
            print("not a gito repository (run init first)")
            sys.exit(1)

        print(objects.write_object("blob",objects.read_file(sys.argv[index]),save))


    elif sys.argv[1]=="cat-file" :

        if not repo.exists():
            print("not a gito repository (run init first)")
            sys.exit(1)

        if len(sys.argv)<3 :
            print("flag and hash not mentioned")
            sys.exit(1)

        elif sys.argv[2] not in ("-p", "-t", "-s"):
            print("unknown flag")
            sys.exit(1)

        if len(sys.argv)<4 :
            print("hash not mentioned")
            sys.exit(1)
            
        if not objects.hashexists(sys.argv[3]):
            print("unknown hash")
            sys.exit(1)

        if sys.argv[2] == "-p":
            sys.stdout.buffer.write(objects.read_object(sys.argv[3])[0])
        elif sys.argv[2] == "-t":
            print(objects.read_object(sys.argv[3])[1])
        elif sys.argv[2] == "-s":
            print(objects.read_object(sys.argv[3])[2])

    elif sys.argv[1]=="write-tree" :

        if not repo.exists():
            print("not a gito repository (run init first)")
            sys.exit(1)

        print(objects.write_tree(".",True))

    elif sys.argv[1]=="identity" :
        repo.identity()

    elif sys.argv[1]=="commit-tree" :

        if not repo.exists() :
            print("not a gito repository (run init first)")
            sys.exit(1)

        if len(sys.argv)<3 :
            print("tree hash not passed")
            sys.exit(1)

        if not objects.hashexists(sys.argv[2]):
            print("unknown tree hash")
            sys.exit(1)

        if len(sys.argv)<4 :
            print("flag not passed")
            sys.exit(1)

        if sys.argv[3]=="-m" and len(sys.argv)!=5:
            print("proper arguments not passed")
            sys.exit(1)

        if len(sys.argv)==5 and sys.argv[3]=="-m":
            print(commit.commit_tree(sys.argv[2],None,sys.argv[4]))
            sys.exit(0)
            
        if sys.argv[3]=="-p":
            if len(sys.argv)!=7:
                print("proper arguments not passed")
                sys.exit(1)
            elif sys.argv[5]!="-m":
                print("message flag incorrect (-m)")
                sys.exit(1)
            elif not objects.hashexists(sys.argv[4]):
                print("unknown parent hash")
                sys.exit(1)
            print(commit.commit_tree(sys.argv[2],sys.argv[4],sys.argv[6]))
            
        else:
            print("unknown command")
            sys.exit(1)
    else:
        print("command not found")
        sys.exit(1)

main()
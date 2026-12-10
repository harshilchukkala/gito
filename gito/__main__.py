# Entry point: python3 -m gito <command> [args]. Reads sys.argv and calls the right function.
# Every error prints a message and exits with code 1.
import sys
import os
from gito import repo
from gito import objects
from gito import commit

def main():

    if len(sys.argv)<2 :
        print("no argument passed down")
        sys.exit(1)


    # init: create .gito
    if sys.argv[1]=="init" :
        repo.init()


    # hash-object [-w] <file>: print the blob hash; -w also stores it
    elif sys.argv[1]=="hash-object" :

        if len(sys.argv)<3 :
            print("no file passed down")
            sys.exit(1)

        # With -w the file is one position later.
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

        # Hashing alone needs no repo; storing does.
        if not repo.exists() and save:
            print("not a gito repository (run init first)")
            sys.exit(1)

        print(objects.write_object("blob",objects.read_file(sys.argv[index]),save))


    # cat-file (-p | -t | -s) <hash>: print an object's content, type or size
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

        # Content is raw bytes: write them unchanged (print would show b'...').
        if sys.argv[2] == "-p":
            sys.stdout.buffer.write(objects.read_object(sys.argv[3])[0])
        elif sys.argv[2] == "-t":
            print(objects.read_object(sys.argv[3])[1])
        elif sys.argv[2] == "-s":
            print(objects.read_object(sys.argv[3])[2])

    # write-tree: store the current folder as trees and blobs, print the root tree hash
    elif sys.argv[1]=="write-tree" :

        if not repo.exists():
            print("not a gito repository (run init first)")
            sys.exit(1)

        print(objects.write_tree(".",True))

    # identity: save name and email used in commits
    elif sys.argv[1]=="identity" :
        repo.identity()

    # commit-tree <tree> [-p <parent>] -m <message>: create a commit, print its hash
    elif sys.argv[1]=="commit-tree" :

        if not repo.exists() :
            print("not a gito repository (run init first)")
            sys.exit(1)

        # Parse: match one of the two valid shapes (length checked first, so indexes are safe).
        if len(sys.argv)==5 and sys.argv[3]=="-m":
            treehash , parenthash , commit_tree_message = sys.argv[2],None,sys.argv[4]
        elif len(sys.argv)==7 and sys.argv[3]=="-p" and sys.argv[5]=="-m":
            treehash , parenthash , commit_tree_message = sys.argv[2],sys.argv[4],sys.argv[6]
        else:
            print("usage: gito commit-tree <treehash> [-p <parenthash>] -m <message>")
            sys.exit(1)

        # Validate: the hashes must be stored objects.
        if not objects.hashexists(treehash):
            print("unknown treehash")
            sys.exit(1)
        elif parenthash is not None and not objects.hashexists(parenthash):
            print("unknown parenthash")
            sys.exit(1)

        # Act.
        print(commit.commit_tree(treehash,parenthash,commit_tree_message))

    # commit -m <message>: write-tree + commit-tree + move the branch, in one step
    elif sys.argv[1]=="commit":

        if not repo.exists() :
            print("not a gito repository (run init first)")
            sys.exit(1)

        # Parse: the only valid shape.
        if len(sys.argv)==4 and sys.argv[2]=="-m":
            commit_message = sys.argv[3]
        else:
            print("usage: gito commit -m <message>")
            sys.exit(1)

        # Act: snapshot the folder, commit it on top of the current head (None on the first commit), move the branch.
        repo.update_head(commit.commit_tree(objects.write_tree(".",True),repo.head_commit(),commit_message))

    else:
        print("command not found")
        sys.exit(1)

main()

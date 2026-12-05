import sys

def ifhash():
    print("hash-object was called")

def ifinit():
    print("init was called")

def ifcat():
    print("cat-file was called")

def main():
    if(len(sys.argv)<2):
        print("no argument passed down")
        sys.exit(1)
    c = sys.argv[1]
    if(c=="init"):
        ifinit()
    elif(c=="hash-object"):
        ifhash()
    elif(c=="cat-file"):
            ifcat()
    elif(c==""):
        print("no command given")
    else:
        print("command not found")

main()

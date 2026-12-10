import os
import sys
GITO_DIR = ".gito"
GITO_USERNAME = ""
GITO_EMAIL = ""

def init():
    os.makedirs(os.path.join(GITO_DIR,"objects"),exist_ok=True)
    os.makedirs(os.path.join(GITO_DIR,"refs","heads"),exist_ok=True)
    head = os.path.join(GITO_DIR,"HEAD")
    with open(head,"w") as headf:
        headf.write("ref: refs/heads/main\n")
    print("gito has been initialised")

def exists():
    return os.path.isdir(GITO_DIR)

def check_identity():
    config_path = os.path.join(GITO_DIR,"config")
    if os.path.isfile(config_path):
        with open(config_path,"r") as f:
            print(f.read())
    else:
        print("Identity not defined (use gito identity)")

def identity():
    print("username : ",end="")
    GITO_USERNAME = input().strip()
    print("email : ",end="")
    GITO_EMAIL = input().strip()
    if GITO_USERNAME == None or GITO_EMAIL == None:
        print("Username or email not provided")
        sys.exit(1)
    config_path = os.path.join(GITO_DIR,"config")
    with open(config_path,"w") as f:
        f.write(f"GITO_USERNAME : {GITO_USERNAME}\n")
        f.write(f"GITO_EMAIL : {GITO_EMAIL}")
    with open(config_path,"r") as f:
        print(f.read())
import os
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

def checkauth():
    config_path = os.path.join(GITO_DIR,"config")
    return os.path.isfile(config_path)

def auth():
    print("username : ",end="")
    GITO_USERNAME = input()
    print("email : ",end="")
    GITO_EMAIL = input()
    config_path = os.path.join(GITO_DIR,"config")
    with open(config_path,"w") as f:
        f.write(f"GITO_USERNAME : {GITO_USERNAME}\n")
        f.write(f"GITO_EMAIL : {GITO_EMAIL}")
    with open(config_path,"r") as f:
        print(f.read())
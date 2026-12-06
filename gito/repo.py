import os
GITO_DIR = ".gito"

def init():
    os.makedirs(os.path.join(GITO_DIR,"objects"),exist_ok=True)
    os.makedirs(os.path.join(GITO_DIR,"refs","heads"),exist_ok=True)
    head = os.path.join(GITO_DIR,"HEAD")
    with open(head,"w") as headf:
        headf.write("ref: refs/heads/main\n")
    print("gito has been initialised")

def exists():
    return os.path.isdir(GITO_DIR)
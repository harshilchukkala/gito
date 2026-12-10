# Repository setup: the .gito folder and the user's identity.
import os
import sys
GITO_DIR = ".gito"

# Create .gito with objects/, refs/heads/ and HEAD pointing to branch main.
def init():
    os.makedirs(os.path.join(GITO_DIR,"objects"),exist_ok=True)
    os.makedirs(os.path.join(GITO_DIR,"refs","heads"),exist_ok=True)
    head = os.path.join(GITO_DIR,"HEAD")
    with open(head,"w") as headf:
        headf.write("ref: refs/heads/main\n")
    print("gito has been initialised")

# True if the current folder is a gito repository.
def exists():
    return os.path.isdir(GITO_DIR)

# Identity file path. Not named "config": git reads .gito/config when GIT_DIR=.gito.
def configpath():
    return os.path.join(GITO_DIR,"gitoconfig")

# Exit with an error if no identity has been saved.
def configexists():
    config_path = configpath()
    if not os.path.isfile(config_path):
        print("Identity not defined (use gito identity)")
        sys.exit(1)

# Ask for name and email, save them: line 1 name, line 2 email.
def identity():
    print("username : ",end="")
    username = input().strip()
    print("\nemail : ",end="")
    email = input().strip()
    if username == "" or email == "":
        print("Username or email not provided")
        sys.exit(1)
    config_path = configpath()
    with open(config_path,"w") as f:
        f.write(f"GITO_USERNAME : {username}\n")
        f.write(f"GITO_EMAIL : {email}")
    with open(config_path,"r") as f:
        print(f.read())

# Path of the current branch file. HEAD holds "ref: refs/heads/main"; drop "ref: " and join with .gito.
def ref_path():
    head_path = os.path.join(GITO_DIR,"HEAD")
    if not os.path.isfile(head_path):
        print("gito not initialised (run gito init)")
        sys.exit(1)
    with open(head_path,"r") as f:
        return os.path.join(GITO_DIR,f.read()[5:].strip())

# Latest commit hash on the current branch, or None before the first commit (branch file not created yet).
def head_commit():
    path = ref_path()
    if not os.path.isfile(path):
        return None
    with open(path,"r") as ff:
        return ff.read().strip()

# Point the current branch at a new commit. "w" creates the file on the first commit, overwrites after.
def update_head(commithash):
    path = ref_path()
    with open(path,"w") as f:
        f.write(commithash + "\n")

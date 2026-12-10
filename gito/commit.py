import os
import time
from gito import repo
from gito import objects

def commit_tree(treehash,parenthash,message):
    repo.configexists()
    config_path = repo.config_path()
    if os.path.isfile(config_path):
        with open(config_path,"r") as f:
            username = f.readline()[15:].strip()
            email = f.readline()[13:].strip()
    timee = int(time.time())

    content = f"tree " + treehash + "\n"
    if parenthash is not None:
        content += f"parent " + parenthash + "\n"
    content += f"author " + username + " <" + email + "> " + f"{timee}" + " " + f'{time.strftime("%z")}' + "\n"
    content += f"committer " + username + " <" + email + "> " + f"{timee}" + " " + f'{time.strftime("%z")}' + "\n" + "\n"
    content += ( message + "\n" )

    return objects.write_object("commit",content.encode(),True)
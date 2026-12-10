# Commit objects: plain text pointing to a tree and (optionally) a parent commit.
import os
import time
from gito import repo
from gito import objects

# Build and store a commit. Returns its hex hash.
def commit_tree(treehash,parenthash,message):
    repo.configexists()
    config_path = repo.configpath()
    if os.path.isfile(config_path):
        with open(config_path,"r") as f:
            # Strip the "GITO_USERNAME : " / "GITO_EMAIL : " prefixes.
            username = f.readline()[15:].strip()
            email = f.readline()[13:].strip()
    # One timestamp for author and committer (seconds since 1970).
    timee = int(time.time())

    # Exact git format: tree, parent (if any), author, committer, blank line, message.
    content = f"tree " + treehash + "\n"
    if parenthash is not None:
        content += f"parent " + parenthash + "\n"
    content += f"author " + username + " <" + email + "> " + f"{timee}" + " " + f'{time.strftime("%z")}' + "\n"
    content += f"committer " + username + " <" + email + "> " + f"{timee}" + " " + f'{time.strftime("%z")}' + "\n" + "\n"
    content += ( message + "\n" )

    return objects.write_object("commit",content.encode(),True)

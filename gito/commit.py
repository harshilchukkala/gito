import os
import time
from gito import repo
from gito import objects

def commit_tree(treehash,message):
    content = f"tree <{treehash}>\n"
    content += f"author <{repo.GITO_USERNAME}> <<{repo.GITO_EMAIL}>> <{int(time.time())}> <{time.strftime("%z")}>\n"
    content += f"committer <{repo.GITO_USERNAME}> <<{repo.GITO_EMAIL}>> <{int(time.time())}> <{time.strftime("%z")}>\n\n"
    content += f"{message}\n"
    return objects.write_object("tree",content.encode(),True)
# gito

A small reimplementation of git's object storage in Python, built from scratch to learn how git works inside. It can create a repository, hash and store files, and read stored objects back.

## Compatible with real git

gito writes objects in exactly the same format as git:

- `python3 -m gito hash-object <file>` prints the same hash as `git hash-object <file>`.
- Real git can read objects that gito stored: `GIT_DIR=.gito git cat-file -p <hash>`.

## Requirements

- Python 3 (no external packages)

## Getting started

```
$ git clone https://github.com/harshilchukkala/gito.git
$ cd gito
```

Run every command from this folder.

## Usage

```
$ python3 -m gito init
$ python3 -m gito hash-object [-w] <file>
$ python3 -m gito cat-file (-p | -t | -s) <hash>
```

- `init`: creates the hidden `.gito` folder with `objects/`, `refs/heads/` and a `HEAD` file that holds the name of the current branch (`ref: refs/heads/main`).
- `hash-object`: prints the SHA-1 hash of the file's content with a header (type and size) in front. With `-w`, it also saves the object inside `.gito/objects`.
- `cat-file`: reads the stored object with the given hash. `-p` prints its content, `-t` its type, and `-s` its content size in bytes.

## Example

```
$ echo "hello gito" > hello.txt
$ python3 -m gito init
gito has been initialised
$ python3 -m gito hash-object -w hello.txt
c5a803013d5c4f50ef75ab385c95d9c45273a132
$ python3 -m gito cat-file -t c5a803013d5c4f50ef75ab385c95d9c45273a132
blob
$ python3 -m gito cat-file -s c5a803013d5c4f50ef75ab385c95d9c45273a132
11
$ python3 -m gito cat-file -p c5a803013d5c4f50ef75ab385c95d9c45273a132
hello gito
```

## How it works

Every file is stored as an object: the header `blob <size>\0` followed by the file's content. The SHA-1 hash (from `hashlib`) of that object becomes its name, so the same content always gets the same name. The object is compressed with `zlib` and saved at `.gito/objects/<first 2 characters>/<last 38 characters>`. Splitting on the first two characters spreads the objects across up to 256 folders instead of piling them all into one, which keeps each folder small and fast for the filesystem.

## Layout

```
gito/
  __main__.py   reads the command-line arguments, handles the edge cases and calls the right function
  repo.py       creates the repository and checks that it exists
  objects.py    hashes, writes and reads objects
```

## Roadmap

- Trees (folders)
- Commits
- `log`
- Branches

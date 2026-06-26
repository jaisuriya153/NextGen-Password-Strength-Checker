import os

PATH="data/dictionary.txt"

def check(password):

    if not os.path.exists(PATH):
        return False

    with open(PATH,"r",encoding="utf8") as f:

        words=f.read().splitlines()

    return password.lower() in words
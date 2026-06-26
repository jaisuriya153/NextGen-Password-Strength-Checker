import os

PATH="data/common_passwords.txt"

def leaked(password):

    with open(PATH,"r",encoding="utf8") as f:

        data=f.read().splitlines()

    return password.lower() in data
import random
import string

def generate(length=16):

    chars=string.ascii_letters+string.digits+"@#$%&!*?"

    password=""

    for _ in range(length):

        password+=random.choice(chars)

    return password
def repeated(password):

    if len(set(password))==1:
        return True

    return False


def sequence(password):

    sequences=[
        "123456789",
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm"
    ]

    password=password.lower()

    for s in sequences:

        if password in s:
            return True

    return False
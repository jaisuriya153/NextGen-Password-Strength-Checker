patterns=[
"qwerty",
"asdfgh",
"zxcvbn",
"123456",
"098765"
]

def detect(password):

    password=password.lower()

    for p in patterns:

        if p in password:
            return True

    return False
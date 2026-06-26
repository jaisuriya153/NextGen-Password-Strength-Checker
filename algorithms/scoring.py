def calculate(data):

    score=0

    if data["length"]>=8:
        score+=20

    if data["uppercase"]>0:
        score+=20

    if data["lowercase"]>0:
        score+=20

    if data["digits"]>0:
        score+=20

    if data["symbols"]>0:
        score+=20

    if score<=20:
        strength="Very Weak"

    elif score<=40:
        strength="Weak"

    elif score<=60:
        strength="Medium"

    elif score<=80:
        strength="Strong"

    else:
        strength="Very Strong"

    return score,strength
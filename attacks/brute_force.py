def estimate(password):

    l=len(password)

    if l<=4:
        return "Instant"

    elif l<=6:
        return "Few Minutes"

    elif l<=8:
        return "Few Days"

    elif l<=10:
        return "Months"

    elif l<=12:
        return "Years"

    return "Centuries"
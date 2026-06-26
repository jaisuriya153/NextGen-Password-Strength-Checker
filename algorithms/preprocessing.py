import re

def preprocess(password):

    data={}

    data["length"]=len(password)
    data["uppercase"]=len(re.findall(r"[A-Z]",password))
    data["lowercase"]=len(re.findall(r"[a-z]",password))
    data["digits"]=len(re.findall(r"\d",password))
    data["symbols"]=len(re.findall(r"[^A-Za-z0-9]",password))

    return data
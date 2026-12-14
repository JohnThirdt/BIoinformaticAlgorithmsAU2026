def reverse_complement(pattern: str) -> str: 

    s = ""
    for i in pattern:
        if i=="A":
            s="T"+ s
        elif i=="T":
            s="A"+ s
        elif i=="G":
            s="C"+ s
        elif i=="C":
            s ="G" + s
        else:
            print("Error")
            return None
    return s
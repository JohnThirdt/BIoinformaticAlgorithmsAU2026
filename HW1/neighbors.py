from itertools import product

def hamming_distance(first: str, second: str) -> int:
    if len(first) != len(second):
        return None
    d = 0
    for i in range(len(first)):
        if first[i]!=second[i]:
            d+=1

    return d

def neighbors(pattern: str, d: int) -> set[str]:
    nucl = {"A","T","G","C"}
    s = set()
    n = len(pattern)
    s0 = {''.join(p) for p in product(nucl, repeat=n)}
    for w in s0:
        if hamming_distance(pattern,w)<=d:
            s.add(w)

    return s
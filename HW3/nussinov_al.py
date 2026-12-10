def nussinov_matrix(dna:str)->list[list[int]]:
    n = len(dna)
    S = [[0] * n for _ in range(n)]
    valid_pairs = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}

    for m in range(4,n): # цикл по длинам от 4 иттерации 
        for i in range(n - m): # начало шпильки
            j = i + m # конец
            S[i][j] = max(S[i + 1][j], S[i][j - 1]) # если не комплиментарные

            if (dna[i], dna[j]) in valid_pairs:
                S[i][j] = max(S[i][j], S[i+1][j-1] + 1) # если комплииментарные
            for k in range(i+1, j):
                S[i][j] = max(S[i][j], S[i][k] + S[k+1][j]) 

    return S


def nussinov_back(S: list[list[int]], dna: str) -> list[tuple[int, int]]:
    n = len(dna)
    valid_pairs = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}
    pairs = []

    def way_back(i: int, j: int): # восстанавливаем индексы для шпилек - подробнее в ридми
        if j-i<4:
            return 
        elif S[i][j] == S[i+1][j]:
            way_back(i+1,j)
        elif S[i][j] == S[i][j-1]:
            way_back(i,j-1)
        elif (S[i][j] == S[i+1][j-1]+1) * ((dna[i],dna[j]) in valid_pairs):
            pairs.append((i+1,j+1))       
            way_back(i+1,j-1)
        else:
            for k in range(i+1,j):
                if S[i][j] == S[i][k] + S[k+1][j]:
                    way_back(i, k)
                    way_back(k+1, j)
                    break
    way_back(0,n-1)
    pairs.sort()
    return pairs

def nussinov_alg(dna: str) -> list[tuple[int, int]]: # финальный алгоритм
    S = nussinov_matrix(dna)
    P = nussinov_back(S, dna)
    output = " ".join(f"{i} {j}" for i, j in P)
    return output

"""
dna_set = ["GGACC", "AAACAUGAGGAUUACCCAUGU", "CGGGAUGAUGGAUCUUGAUGUGCCGAGACAUUG"]

for dna in dna_set:
    print(nussinov_alg(dna))
"""
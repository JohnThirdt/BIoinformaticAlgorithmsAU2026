def nussinov_matrix(dna:str)->list[list[int]]:
    n = len(dna)
    S = [[0] * n for _ in range(n)]
    valid_pairs = {("A", "U"), ("U", "A"), ("G", "C"), ("C", "G")}

    for m in range(3,n): # цикл по длинам от 4 иттерации 
        for i in range(n - m): # начало шпильки
            j = i + m # конец
            S[i][j] = max(S[i + 1][j], S[i][j - 1]) # если не комплиментарные

            if (dna[i], dna[j]) in valid_pairs:
                S[i][j] = max(S[i][j], S[i+1][j-1] + 1) # если комплииментарные
            for k in range(i+1, j):
                S[i][j] = max(S[i][j], S[i][k] + S[k+1][j]) 

    return S
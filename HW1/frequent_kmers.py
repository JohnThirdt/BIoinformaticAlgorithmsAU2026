from neighbors import hamming_distance, neighbors
from reverse_complement import reverse_complement
def frequent_words_with_mismatches_and_reverse_complements( 
text: str, 
k: int, 
d: int 
) -> set[str]:
    n = len(text)

    s = {}
    for i in range(n-k+1):
        pattern = text[i:i+k]
        r_pattern = reverse_complement(pattern)
        for neighbor in neighbors(pattern,d):
            s[neighbor] = s.get(neighbor, 0) + 1
        for neighbor in neighbors(r_pattern,d):
             s[neighbor] = s.get(neighbor, 0) + 1
    max_f = max(s.values())
    return set([kmer for kmer, count in s.items() if count==max_f])

        
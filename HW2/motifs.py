import random 
 
def random_motifs( 
    dna: list[str], 
    k: int, 
    rng: random.Random, 
) -> list[str]: 
    """Select one random k-mer from every DNA string."""

    li = []
    for text in dna:
        s = rng.randint(0,len(text)- k)
        li.append(text[s:s+k])

    return li

def profile_randomly_generated_kmer( 
    text: str, 
    k: int, 
    profile: dict[str, list[float]], 
    rng: random.Random, 
) -> str: 
    """Sample a k-mer proportionally to its profile probability.""" 

    kmers = [text[i:i+k] for i in range(len(text) - k + 1)]

    weights = []
    for kmer in kmers:
        w = 1.0
        for j, s in enumerate(kmer):
            w = w * profile[s][j]
        weights.append(w)

    return rng.choices(kmers,weights=weights,k=1)[0]
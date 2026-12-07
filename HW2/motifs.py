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

def build_profile(motifs: list[str]) -> dict[str, list[float]]:
    bases = "ACGT"
    pseudocount = 1.0
    k = len(motifs[0])
    counts = {b: [pseudocount] * k for b in bases}
    for motif in motifs:
        for j, ch in enumerate(motif):
            counts[ch][j] += 1.0
    total = len(motifs) + 4 * pseudocount
    return {b: [counts[b][j] / total for j in range(k)] for b in bases}

def score(motifs: list[str]) -> int:
    bases = "ACGT"
    k = len(motifs[0])
    total = 0
    for j in range(k):
        col = [m[j] for m in motifs]
        best = max(bases, key=col.count)
        total += len(col) - col.count(best)
    return total

def gibbs_sampler( 
    dna: list[str], 
    k: int, 
    n_iterations: int, 
    rng: random.Random, 
) -> list[str]: 
    """Run one Gibbs sampling trajectory and return its best motifs."""

    t = len(dna)

    motifs = random_motifs(dna, k, rng)
    best_motifs = list(motifs)
    best_score = score(motifs)

    for s in range(n_iterations):
        i = rng.randrange(t)          
        rest = motifs[:i] + motifs[i + 1:]
        profile = build_profile(rest)
        motifs[i] = profile_randomly_generated_kmer(dna[i], k, profile, rng)
        current_score = score(motifs)
        if current_score < best_score:
            best_score = current_score
            best_motifs = list(motifs)
            
    return best_motifs


def repeated_gibbs_sampler( 
    dna: list[str], 
    k: int, 
    n_iterations: int, 
    n_restarts: int, 
    seed: int, 
) -> tuple[list[str], list[int]]: 
    """Run GibbsSampler repeatedly and return best motifs and all scores."""

    rng = random.Random(seed)

    scores = []
    best_motifs = []
    best_score = 10.0 ** 20

    for r in range(n_restarts):
        motifs = gibbs_sampler(dna, k, n_iterations, rng)
        s = score(motifs)
        scores.append(s)
        if s < best_score:
            best_score = s
            best_motifs = list(motifs)

    return best_motifs, scores


"""
dna1 = [
    "CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA",
    "GGGCGAGGTATGTGTAAGTGCCAAGGTGCCAG",
    "TAGTACCGAGACCGAAAGAAGTATACAGGCGT",
    "TAGATCAAGTTTCAGGTGCACGTCGGTGAACC",
    "AATCCACCAGCTCCACGTGCAATGTTGGCCTA",
]


dna2 = [
    "AATTGGCACATCATTATCGATAACGATTCGCCGCATTGCC",
    "GGTTAACATCGAATAACTGACACCTGCTCTGGCACCGCTC",
    "AATTGGCGGCGGTATAGCCAGATAGTGCCAATAATTTCCT",
    "GGTTAATGGTGAAGTGTGGGTTATGGGGAAAGGCAGACTG",
    "AATTGGACGGCAACTACGGTTACAACGCAGCAAGAATATT",
    "GGTTAACTGTTGTTGCTAACACCGTTAAGCGACGGCAACT",
    "AATTGGCCAACGTAGGCGCGGCTTGGCATCTCGGTGTGTG",
    "GGTTAAAAGGCGCATCTTACTCTTTTCGCTTTCAAAAAAA",
]

dna3 = [
    "GCACATCATTAAACGATTCGCCGCATTGCCTCGATTAACC",
    "TCATAACTGACACCTGCTCTGGCACCGCTCATCCAAGGCC",
    "AAGCGGGTATAGCCAGATAGTGCCAATAATTTCCTTAACC",
    "AGTCGGTGGTGAAGTGTGGGTTATGGGGAAAGGCAAGGCC",
    "AACCGGACGGCAACTACGGTTACAACGCAGCAAGTTAACC",
    "AGGCGTCTGTTGTTGCTAACACCGTTAAGCGACGAAGGCC",
    "AAGCTTCCAACATCGTCTTGGCATCTCGGTGTGTTTAACC",
    "AATTGAACATCTTACTCTTTTCGCTTTCAAAAAAAAGGCC",
]


for name, dna, k, n in [
    ("input_1", dna1, 8, 100),
    ("input_2", dna2, 6, 500),
    ("input_3", dna3, 6, 200),
]:
    motifs, scores = repeated_gibbs_sampler(dna, k, 200, 30, 42)
    print("=" * 40)
    print(name, "k =", k, "N =200")
    print("Best score:", score(motifs))
    print("min(scores):", min(scores))
    for m in motifs:
        print(" ", m)
    print("All scores:", scores)
    print("One line:", " ".join(map(str, scores)))
"""
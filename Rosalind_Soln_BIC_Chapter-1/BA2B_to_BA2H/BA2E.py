def profile_pseudocount(motifs):
    k=len(motifs[0])
    profile=[]

    for ch in "ACGT":
        row=[]

        for i in range(k):
            count=1

            for motif in motifs:
                if motif[i]==ch:
                    count+=1
            row.append(count/(len(motifs)+4))
        profile.append(row)
    return profile

def probability(kmer,profile):
    p=1
    for i in range(len(kmer)):
        row="ACGT".index(kmer[i])
        p*=profile[row][i]
    return p

def profile_most_probable(text,k,profile):
    best_kmer=text[:k]
    best_prob=-1
    for i in range(len(text)-k+1):
        kmer=text[i:i+k]

        prob=probability(kmer,profile)
        if prob>best_prob:
            best_prob=prob
            best_kmer=kmer
    return best_kmer

def score(motifs):
    k=len(motifs[0])
    total=0
    for i in range(k):
        count=[0,0,0,0]
        for motif in motifs:
            row="ACGT".index(motif[i])
            count[row]+=1
        total+=len(motifs)-max(count)
    return total

def greedy_motif_search(dna,k,t):
    best_motifs=[text[:k] for text in dna]

    for i in range(len(dna[0])-k+1):
        motifs=[dna[0][i:i+k]]

        for j in range(1,t):
            profile=profile_pseudocount(motifs)
            pattern=profile_most_probable(dna[j],k,profile)
            motifs.append(pattern)

        if score(motifs)<score(best_motifs):
            best_motifs=motifs
    return best_motifs

k, t = map(int, input().split())
dna=[]
for i in range(t):
    dna.append(input().strip())
print(*greedy_motif_search(dna, k, t))

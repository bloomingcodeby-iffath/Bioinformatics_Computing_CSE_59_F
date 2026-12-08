def profile_pseudo(motifs):
    k=len(motifs[0])
    profile=[]
    for ch in "ACGT":
        row=[]
        for i in range(k):
            count=1
            for motif in motifs:
                if (motif[i]==ch):
                    count+=1
            row.append(count/(len(motifs))+4)
        profile.append(row)
    return profile


def probability(profile,kmer):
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
        prob=probability(profile,kmer)
        if prob>best_prob:
            best_prob=prob
            best_kmer=kmer
    return best_kmer

def score(motifs):
    k=len(motifs[0])
    tot=0
    for i in range(k):
        count=[0,0,0,0]
        for motif in motifs:
            row="ACGT".index(motif[i])
            count[row]+=1
        tot+=len(motifs)-max(count)
    return tot


profile=[]
for i in range(4):
    profile.append(list(map(float,input().split())))


    
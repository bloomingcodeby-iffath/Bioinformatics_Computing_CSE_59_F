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

text=input().strip()
k=int(input())
profile=[]
for i in range(4):
    profile.append(list(map(float,input().split())))
print(profile_most_probable(text, k, profile))

from itertools import product

def hamming_distance(a,b):
    count=0
    for i in range(len(a)):
        if(a[i]!=b[i]):
            count+=1
    return count

def distance(pattern,text):
    k=len(pattern)
    min_dist=float('inf')
    for i in range(len(text)-k+1):
        kmer=text[i:i+k]

        dist=hamming_distance(pattern,kmer)
        min_dist=min(min_dist,dist)
    return min_dist

def median_string(k,dna):
    best_pattern=""
    best_distance=float('inf')

    for chars in product("ACGT", repeat=k):
        pattern=''.join(chars)
        total=0

        for text in dna:
            total+=distance(pattern,text)
        if total<best_distance:
            best_distance=total
            best_pattern=pattern

    return best_pattern
k=int(input())
dna=input().split()
print(median_string(k, dna))


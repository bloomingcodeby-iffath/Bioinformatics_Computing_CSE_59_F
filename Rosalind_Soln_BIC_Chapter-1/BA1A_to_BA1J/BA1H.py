def hamming(a, b):
    mis = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            mis += 1
    return mis

def approximate_matching(pattern,text,d):
    positions=[]
    k=len(pattern)
    for i in range(len(text)-k+1):
        kmer=text[i:i+k]

        if hamming(pattern,kmer)<=d:
            positions.append(i)
    return positions
pattern=input()
text=input()
d=int(input())
print(approximate_matching(pattern,text,d))
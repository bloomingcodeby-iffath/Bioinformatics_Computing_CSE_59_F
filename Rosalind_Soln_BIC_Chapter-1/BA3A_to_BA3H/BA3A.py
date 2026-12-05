##K-mers from a text Lexicographically
text=input("Enter the DNA String")
k=int(input())
n=len(text)
kmers=[]
for i in range(n-k+1):
    kmer=text[i:i+k]
    kmers.append(kmer)

print(sorted(kmers))

text=input()
k=int(input())
count={}

for i in range(len(text)-k+1):
    kmer=text[i:i+k]
    count[kmer]=count.get(kmer,0)+1

maximum=max(count.values())

for kmer in count:
    if count[kmer]==maximum:
        print(kmer,end=" ")

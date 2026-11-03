genome=input("Genome: ")
k=int(input("k: "))
l=int(input("L: "))
t=int(input("t: "))
count=[]
n=len(genome)

for i in range(n-l+1):
    for j in range(i, i+n-k):
        if(genome[i:i+l].count(genome[j:j+k]))==t:
            count.append(genome[j:j+k])

count=set(count)
print(" ".join(count))
        
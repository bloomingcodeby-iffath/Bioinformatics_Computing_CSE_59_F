g1=input("Genome 1: ")
g2=input("Genome 2: ")
count=0

for i in range(len(g1)):
    if(g1[i]!=g2[i]):
        count+=1
print(count)

##De-bruijn Graph
k=int(input())
text=input()
graph={}
kmers=[]

for i in range(len(text)-k+1):
    kmers.append(text[i:i+k])
    kmers=sorted(kmers)

for kmer in kmers:
      prefix=kmer[:-1]
      suffix=kmer[1:]

      if prefix not in graph:
         graph[prefix]=[]
      graph[prefix].append(suffix)

for node in graph:
    print(node,"-->",",".join(graph[node]))


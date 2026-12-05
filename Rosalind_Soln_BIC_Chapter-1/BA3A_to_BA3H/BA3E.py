##De-Bruijn from k-mers:
kmers=(input().split())
kmers=sorted(kmers)
graph={}
for kmer in kmers:
    prefix=kmer[:-1]
    suffix=kmer[1:]
    if prefix not in graph:
        graph[prefix]=[]
    graph[prefix].append(suffix)

for node in graph:
    print(node,"-->",",".join(graph[node]))


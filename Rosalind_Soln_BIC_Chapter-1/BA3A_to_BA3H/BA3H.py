kmers = input().split()

graph = {}
degree = {}

for kmer in kmers:
    prefix = kmer[:-1]
    suffix = kmer[1:]

    if prefix not in graph:
        graph[prefix] = []

    graph[prefix].append(suffix)

    degree[prefix] = degree.get(prefix, 0) + 1
    degree[suffix] = degree.get(suffix, 0) - 1


start = None

for node in degree:
    if degree[node] == 1:
        start = node
        break


stack = [start]
path = []

while stack:
    node = stack[-1]

    if graph.get(node):
        stack.append(graph[node].pop())

    else:
        path.append(stack.pop())

path.reverse()

text = path[0]

for node in path[1:]:
    text += node[-1]

print(text)
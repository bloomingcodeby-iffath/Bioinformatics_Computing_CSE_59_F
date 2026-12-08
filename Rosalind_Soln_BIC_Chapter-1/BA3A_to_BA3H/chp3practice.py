k = int(input())
kmers = []

for i in range(8):
    kmers.append(input())

graph = {}
degree = {}

# De Bruijn Graph
for km in kmers:
    prefix = km[:-1]
    suffix = km[1:]

    if prefix not in graph:
        graph[prefix] = []

    graph[prefix].append(suffix)

    degree[prefix] = degree.get(prefix, 0) + 1

    degree[suffix] = degree.get(suffix, 0) - 1

# Start and End
start = None
end = None

for node in degree:
    if degree[node] == 1:
        start = node

    elif degree[node] == -1:
        end = node

# Eulerian Path
stack = [start]
path = []

while stack:
    node = stack[-1]

    if graph.get(node):
        next_node = graph[node].pop()
        stack.append(next_node)

    else:
        path.append(stack.pop())

path.reverse()

# Genome Reconstruction
text = path[0]

for node in path[1:]:
    text += node[-1]

print(start)
print(end)
print(text)
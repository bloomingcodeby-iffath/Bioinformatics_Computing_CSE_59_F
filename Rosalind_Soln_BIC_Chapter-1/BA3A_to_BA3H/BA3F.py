## Eularian Cycle from graph

graph = {}

while True:
    try:
        line = input()
        if not line:
            break

        node, neighbors = line.split(" -> ")
        graph[node] = neighbors.split(",")

    except EOFError:
        break

start = next(iter(graph))
stack = [start]
cycle = []

while stack:
    node = stack[-1]

    if graph.get(node):
        next_node = graph[node].pop()
        stack.append(next_node)
    else:
        cycle.append(stack.pop())

cycle.reverse()

print("->".join(cycle))

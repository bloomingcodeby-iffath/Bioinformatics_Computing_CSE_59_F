##Eularian path, in degree n outdegree, start and end

graph={}
degree={}
while True:
    try:
        line=input()
        if not line:
            break
        node, neighbors=line.split(" -> ")
        graph[node]=neighbors.split(",")

        degree[node]=degree.get(neighbors,0)+1
        for n in neighbors:
            degree[n]=degree.get(n,0)-1
        
    except EOFError:
        break
start=None
end=None

for node in degree:
    if degree[node]==1:
        start=node
    elif degree[node]==-1:
        end=node

stack=[start]
path=[]
while stack:
    node=stack[-1]
    if graph.get(node):
        next_node=graph[node].pop()
        stack.append(next_node)
    else:
        path.append(stack.pop())
    
path.reverse()
print("->".join(path))
print("Start node: ",start)
print("End node: ",end)
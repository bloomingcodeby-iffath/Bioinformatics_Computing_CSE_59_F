##Overlap Graph from k-mers:
patterns=input().split()
sorted_pattern=sorted(patterns)

for p in sorted_pattern:
    for q in sorted_pattern:
        if p!=q and p[1:]==q[:-1]:
            print(p,"-->",q)

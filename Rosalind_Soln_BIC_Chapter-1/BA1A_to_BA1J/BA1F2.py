genome=input("Genome: ")
skew=0
min_skew=0
positions=[0]
skew_values=[0]

for i in range(len(genome)):
    if genome[i]=='C':
        skew-=1
    elif genome[i]=='G':
        skew+=1
    skew_values.append(skew)

    if skew<min_skew:
        min_skew=skew
        positions=[i+1]
    elif skew==min_skew:
        positions.append(i+1)

print(*skew_values)
print(*positions)
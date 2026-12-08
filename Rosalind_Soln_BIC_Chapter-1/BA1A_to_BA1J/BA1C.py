
pattern = input().strip()

complement = ""

for ch in pattern:
    if ch == 'A':
        complement += 'T'
    elif ch == 'T':
        complement += 'A'
    elif ch == 'C':
        complement += 'G'
    else:
        complement += 'C'

print(complement[::-1])

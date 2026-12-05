## Reconstructing String from K-mers
patterns=input().split()
text=patterns[0]
for pattern in patterns[1:]:
    text+=pattern[-1]

print(text)
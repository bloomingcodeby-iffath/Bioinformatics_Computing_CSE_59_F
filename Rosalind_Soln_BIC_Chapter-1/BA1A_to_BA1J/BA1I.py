from itertools import product

def hamming(a, b):
    mis = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            mis += 1
    return mis

def most_freq_mismatch(text, k, d):
    best_pattern = []
    max_count = 0

    for chars in product("ACGT", repeat=k):
        pattern = ''.join(chars)
        count = 0

        for i in range(len(text)-k+1):
            kmer = text[i:i+k]

            if hamming(pattern, kmer) <= d:
                count += 1

        if count > max_count:
            max_count = count
            best_pattern = [pattern]

        elif count == max_count:
            best_pattern.append(pattern)

    return best_pattern

text, k, d = input().split()
k, d = int(k), int(d)

print(*most_freq_mismatch(text, k, d))

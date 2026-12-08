from itertools import product
def hamming(a,b):
    mismatch=0
    for i in range(len(a)):
        if a[i]!=b[i]:
            mismatch+=1
    return mismatch

def reverse_complemet(pattern):
    complement=""
    for char in pattern:
        if char=="A":
            complement+="T"
        elif char=="T":
            complement+="A"
        elif char=="G":
            complement+="C"
        elif char=="C":
            complement+="G"
    complement=complement[::-1]
    return complement



def most_freq_mismatch(text,k,d):
    best_pattern=[]
    max_count=0
    for chars in product("ACGT",repeat=k):
        pattern=''.join(chars)
        rc=reverse_complemet(pattern)
        count=0

        for i in range(len(text)-k+1):
            kmer=text[i:i+k]

            if hamming(pattern,kmer)<=d:
                count+=1
            if hamming(rc,kmer)<=d:
                count+=1
        if count>max_count:
            max_count=count
            best_pattern=[pattern]
        elif count==max_count:
            best_pattern.append(pattern)
    return best_pattern

text, k, d = input().split()
k, d = int(k), int(d)

print(*most_freq_mismatch(text, k, d))




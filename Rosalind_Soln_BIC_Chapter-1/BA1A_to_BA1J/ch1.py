from itertools import product
def hamming(a,b):
    mismatch=0
    for i in range(len(a)):
        if a[i]!=b[i]:
            mismatch+=1
    return mismatch

def most(text, pattern, d):
    best_pattern=[]
    max_count=0
    k=len(pattern)
    for char in product("ACGT",repeat=k):
        pattern=''.join(char)
        count=0
        for i in range(len(text)-k+1):
            kmer=text[i:i+k]
            if hamming(kmer,pattern)<=d:
               count+=1
        if count>max_count:
             max_count=count
             best_pattern=[pattern]




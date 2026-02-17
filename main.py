#77
def kesishma(a,b):
    return list(set(a) & set(b))

print(kesishma([1,2,3,4],[3,4,5,6]))

#78
def birlashma(a,b):
    return list(set(a) | set(b))

print(birlashma([1,2],[2,3,4]))

#79
import string

def pangrammi(text):
    alf = set(string.ascii_lowercase)
    return alf <= set(text.lower())

print(pangrammi("the quick brown fox jumps over the lazy dog"))

#80
def chastota(text):
    d = {}
    for c in text:
        d[c] = d.get(c,0)+1
    return d

print(chastota("hello"))

#81
def chunk(lst, size):
    return [lst[i:i+size] for i in range(0,len(lst),size)]

print(chunk([1,2,3,4,5,6,7],3))

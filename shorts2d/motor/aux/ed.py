import sys
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        n=s.count(a)
        if n<1: print("FALTA",a[:70]); continue
        s=s.replace(a,b)
    open(p,"w").write(s)

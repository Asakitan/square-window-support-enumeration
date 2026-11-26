"""Support inversion for all adjacent four-cell sums; exact GF identities."""
from fractions import Fraction
from collections import Counter
from itertools import combinations
from math import comb,isqrt

def subsets(A):
    for n in range(len(A)+1):
        for s in combinations(sorted(A),n):
            yield frozenset(s)

def weights(S,A):
    even,odd=Counter(),Counter()
    for t in sorted(A):
        for e0 in subsets(A-{t}):
            E=e0|{t}
            for O in subsets(A):
                if not O: continue
                be=sum(all(p+b-t in A for p in E) and all(p-b+t in A for p in O) for b in A)
                bo=sum(all(-p+b+t in A for p in E) and all(S-p-b-t in A for p in O) for b in A)
                if not bo: continue
                for i in range(1,len(E)+1):
                    for j in range(1,len(O)+1):
                        u=comb(len(E)-1,i-1)*comb(len(O),j)*(-1)**(len(E)+len(O)-i-j)
                        I,J=i*be,j*bo
                        even[I*J]+=u*J
                        odd[I*J]+=u*I*J
    return {z:(even[z],odd[z]) for z in sorted(even) if even[z] or odd[z]}

def trim(p):
    while len(p)>1 and p[-1]==0:p.pop()
    return p
def mul(a,b):
    p=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):p[i+j]+=u*v
    return trim(p)
def add(a,b):
    c=[0]*max(len(a),len(b))
    for p in (a,b):
        for i,u in enumerate(p):c[i]+=u
    return trim(c)
def gf(weights):
    P,Q=[0],[1]
    for z,(e,o) in weights.items():
        D=[1,0,-z]
        P,Q=add(mul(P,D),mul(Q,[0,0,e,o])),mul(Q,D)
    return P,Q

small=mul(mul([1,-1],[1,0,-4]),[1,0,-2])
large=mul(small,[1,0,-8])
refs={
25:(4,[0,0,7,17,-13,-20,12],small),
26:(1,[0,0,42,116,-320,-848,368,896,-128],large),
27:(4,[0,0,7,15,-19,-32,8],small),
29:(12,[0,0,3,9,-21,-64,16,64],large),
30:(16,[0,0,3,2,-22,-4],mul(mul([1,-1],[1,-2]),[1,0,-8]))}
if __name__=='__main__':
    for S,(scale,p,q) in refs.items():
        w=weights(S,{i*i for i in range(isqrt(S)+1)})
        a,b=gf(w)
        assert mul(a,q)==mul(mul(b,p),[scale]),S
        print(S,[(z,str(Fraction(e,scale)),str(Fraction(o,scale))) for z,(e,o) in w.items()])

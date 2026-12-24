import sys
from math import gcd
N=int(sys.argv[1]); M61=(1<<61)-1
# sigma recurrence: n p(n) = sum_{k=1}^n sigma(k) p(n-k)
sig=[0]*(N+1)
for d in range(1,N+1):
    for m in range(d,N+1,d): sig[m]+=d
p=[1]+[0]*N
for n in range(1,N+1):
    s=0
    for k in range(1,n+1): s+=sig[k]*p[n-k]
    assert s%n==0; p[n]=s//n
assert p[100]==190569292 and p[1000]==24061467864032622473692149727991
res=[]; pre=1
cvals={}
for n in range(1,N+1):
    g=p[n]; d=gcd(g,pre%g if g>1 else 0)
    while d!=1:
        g//=d; d=gcd(g,d)
    if g==1: res.append(n)
    if n in (1000,5000): cvals[n]=(g%M61,g.bit_length())
    pre*=p[n]
print("naive no-new list:",res)
print("c values:",cvals)

import flint
N=200
# own route: pentagonal recurrence in Python ints
p=[1]+[0]*N
for n in range(1,N+1):
    s=0;k=1
    while True:
        g1=k*(3*k-1)//2
        if g1>n: break
        sg=1 if k%2 else -1
        s+=sg*p[n-g1]
        if g1+k<=n: s+=sg*p[n-g1-k]
        k+=1
    p[n]=s
assert p[200]==3972999029388
primes=set(); F={}; nonew=[]
for n in range(1,N+1):
    fac=[int(q) for q,e in flint.fmpz(p[n]).factor()] if p[n]>1 else []
    # cross-check factorisation
    prod=1
    for q,e in flint.fmpz(p[n]).factor(): prod*=int(q)**e; assert flint.fmpz(q).is_prime()
    assert prod==p[n]
    new=[q for q in fac if q not in primes]
    if not new: nonew.append(n)
    primes.update(fac); F[n]=len(primes)
print("F(115)=",F[115],"F(116)=",F[116])
print("no-new n<=200 by factorisation:",nonew)
print("F(1..200):",[F[n] for n in range(1,N+1)])
# check F(n)=n - (#no-new among 1..n)? (F increases by #new primes, may be >1)

# PIR exacta de cadenas de Markov (b = H(X_t|X_t-1) - H(X_t|X_t-1,X_t+1)) y su estimación con 400 notas
import random, math, numpy as np
from collections import Counter
V=12
def cadena(k,seed,mezcla=0.0):
    r=random.Random(seed); P=np.zeros((V,V))
    for i in range(V):
        for j in r.sample(range(V),k): P[i,j]+=1/k
    return (1-mezcla)*P+mezcla/V
def estacionaria(P):
    w,v=np.linalg.eig(P.T); x=np.real(v[:,np.argmin(abs(w-1))]); return x/x.sum()
def H(p): p=p[p>0]; return -(p*np.log(p)).sum()
def pir_exacta(P):
    pi=estacionaria(P); h=sum(pi[i]*H(P[i]) for i in range(V))
    # H(X_t | X_t-1, X_t+1)
    Hc=0
    for a in range(V):
        for c in range(V):
            pj=P[a,:]*P[:,c]; s=pj.sum()
            if s>0: Hc+=pi[a]*s*H(pj/s)
    return h, h-Hc
def muestra(P,N,seed):
    r=np.random.default_rng(seed); s=[0]
    for _ in range(N-1): s.append(r.choice(V,p=P[s[-1]]))
    return s
def pir_plugin(s):
    c2=Counter(zip(s,s[1:])); c1=Counter(s[:-1]); c3=Counter(zip(s,s[1:],s[2:])); c13=Counter(zip(s,s[2:]))
    n2=sum(c2.values()); n3=sum(c3.values())
    h=-sum(v/n2*math.log(v/c1[a]) for (a,b),v in c2.items())
    hc=-sum(v/n3*math.log(v/c13[(a,c)]) for (a,b,c),v in c3.items())
    return h, h-hc
print(f"{'cadena':22s} {'h exacta':>8s} {'PIR exacta':>10s} {'PIR est. 400':>12s} {'PIR est. barajada':>17s}")
for nombre,P in [(f"{k} sucesores",cadena(k,3)) for k in (1,2,3,4,6,8,12)]+[("2 suc. + 20% azar",cadena(2,3,0.2)),("3 suc. + 20% azar",cadena(3,3,0.2))]:
    h,b=pir_exacta(P); s=muestra(P,400,5); _,bh=pir_plugin(s)
    sb=s[:]; random.Random(1).shuffle(sb); _,bb=pir_plugin(sb)
    print(f"{nombre:22s} {h:8.2f} {b:10.3f} {bh:12.3f} {bb:17.3f}")

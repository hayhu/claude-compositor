# Aprendiz de bigramas con prior de Dirichlet: A = suma de sorpresas bayesianas, IC, eta
import math, random
from scipy.special import gammaln, digamma
import numpy as np
V=12; ALPHA=0.5
def medir(seq):
    cnt=np.full((V,V),ALPHA); A=0.0; IC=0.0
    for t in range(1,len(seq)):
        c,x=seq[t-1],seq[t]; a=cnt[c].copy(); s=a.sum()
        IC+=-math.log(a[x]/s)
        # KL(Dir(a+e_x) || Dir(a)) en forma cerrada simplificada
        a2=a.copy(); a2[x]+=1; s2=s+1
        kl=(gammaln(s2)-gammaln(a2).sum()-gammaln(s)+gammaln(a).sum()
            +((a2-a)*(digamma(a2)-digamma(s2))).sum())
        A+=kl; cnt[c,x]+=1
    n=len(seq)-1
    return A, IC/n, A/IC
def markov(k,N,seed):
    r=random.Random(seed); succ=[r.sample(range(V),k) for _ in range(V)]
    s=[0]
    for _ in range(N-1): s.append(r.choice(succ[s[-1]]))
    return s
def motivo_var(N,p,seed):
    r=random.Random(seed); m=[0,4,7,4,5,2,11,0]; s=[]
    while len(s)<N:
        s+= [ (x if r.random()>p else r.randrange(V)) for x in m]
    return s[:N]
N=400
print(f"{'secuencia':28s} {'A (nats)':>9s} {'IC/nota':>8s} {'eta':>7s}")
for nombre,seq in [("repeticion literal",motivo_var(N,0,1))]+\
   [(f"motivo, var p={p}",motivo_var(N,p,2)) for p in (0.05,0.15,0.3,0.6)]+\
   [(f"Markov {k} sucesores",markov(k,N,3)) for k in (1,2,3,4,6,12)]:
    A,ic,eta=medir(seq); print(f"{nombre:28s} {A:9.1f} {ic:8.2f} {eta:7.3f}")

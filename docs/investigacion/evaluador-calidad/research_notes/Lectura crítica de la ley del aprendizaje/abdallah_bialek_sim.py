# Reproduce las cifras de abdallah_bialek.md (python -I abdallah_bialek_sim.py; ~5 min).
# Aprendiz de bigramas con prior de Dirichlet simetrico: A = sum KL(post_t||post_{t-1}), sum IC, eta.
import numpy as np
from scipy.special import digamma, gammaln
K = 12

def recorrer(seq, alfa):
    c = np.zeros((K, K))
    A = IC = 0.0
    for t in range(1, len(seq)):
        r, j = seq[t-1], seq[t]
        b = c[r] + alfa; b0 = b.sum(); bj = b[j]
        ic = np.log(b0) - np.log(bj)
        kl = ic - (digamma(b0 + 1) - digamma(bj + 1))   # KL(Dir(b+e_j)||Dir(b)) cerrada
        A += kl; IC += ic
        c[r, j] += 1
    return A, IC, c

def kl_dir(a, b):
    a0, b0 = a.sum(), b.sum()
    return (gammaln(a0) - gammaln(a).sum() - gammaln(b0) + gammaln(b).sum()
            + ((a - b) * (digamma(a) - digamma(a0))).sum())

def kl_final(c, alfa):
    return sum(kl_dir(c[r] + alfa, np.full(K, alfa)) for r in range(K))

def pir_markov(c, alfa):
    # PIR b_mu de la cadena con la matriz media a posteriori: sum pi H(a^2) - sum pi H(a)
    a = (c + alfa) / (c + alfa).sum(1, keepdims=True)
    w, v = np.linalg.eig(a.T); pi = np.real(v[:, np.argmin(abs(w - 1))]); pi /= pi.sum()
    H = lambda m: -(m * np.log(np.where(m > 0, m, 1))).sum(1)
    return float(pi @ H(a @ a) - pi @ H(a))

def familia(motivo, p, N, rng):
    s = [motivo[i % len(motivo)] for i in range(N)]
    return [rng.integers(K) if rng.random() < p else x for x in s]

def variaciones(motivo, N, rng):
    out = []
    while len(out) < N:
        tr = rng.choice([0, 5, 7]); fr = [(x + tr) % K for x in motivo]
        i = rng.integers(len(fr)); fr[i] = (fr[i] + rng.choice([-2, -1, 1, 2])) % K
        out += fr
    return out[:N]

M_DET = [0, 4, 7, 11, 2, 5, 9, 1]          # 8 alturas distintas: bigramas deterministas
M_MEL = [0, 2, 4, 5, 7, 5, 4, 2]           # motivo melodico con alturas repetidas
rng = np.random.default_rng(1)
R = 20
for alfa in (1.0, 0.1):
    print(f"\n===== alfa = {alfa} (nats) =====")
    for N in (64, 256, 1024, 4096):
        print(f"-- N = {N}")
        casos = [("constante (una nota)", lambda: [0]*N),
                 ("repeticion literal M_DET", lambda: familia(M_DET, 0, N, rng)),
                 ("repeticion literal M_MEL", lambda: familia(M_MEL, 0, N, rng)),
                 ("motivo+variaciones (transp.+1 nota)", lambda: variaciones(M_MEL, N, rng))]
        casos += [(f"M_MEL con ruido p={p}", (lambda p=p: lambda: familia(M_MEL, p, N, rng))()) for p in (0.1, 0.3, 0.6)]
        casos += [("iid uniforme 12", lambda: list(rng.integers(K, size=N)))]
        for nombre, gen in casos:
            res = [recorrer(gen(), alfa) for _ in range(R)]
            A = np.mean([r[0] for r in res]); IC = np.mean([r[1] for r in res])
            pir = np.mean([pir_markov(r[2], alfa) for r in res])
            print(f"  {nombre:38s} A={A:8.2f}  sumIC={IC:9.2f}  eta={A/IC:6.3f}  A/N={A/N:6.4f}  PIR(post.media)={pir:6.3f}")

# Comprobacion de la regla de la cadena: E[A] = E[KL(post_N||prior)] = I(theta; X_2..N | X_1) bajo el prior
print("\n===== Monte Carlo bajo el propio prior (modelo bien especificado) =====")
for alfa in (1.0, 0.1):
    for N in (64, 256, 1024):
        As, Ks = [], []
        for _ in range(400):
            th = rng.dirichlet(np.full(K, alfa), size=K)
            s = [rng.integers(K)]
            for t in range(N-1): s.append(rng.choice(K, p=th[s[-1]]))
            A, IC, c = recorrer(s, alfa); As.append(A); Ks.append(kl_final(c, alfa))
        As, Ks = np.array(As), np.array(Ks)
        print(f"alfa={alfa} N={N}: E[A]={As.mean():7.2f}+-{As.std()/20:4.2f}  E[KL(post_N||prior)]={Ks.mean():7.2f}+-{Ks.std()/20:4.2f}  corr(A,KLfin)={np.corrcoef(As,Ks)[0,1]:.3f}")

# Pendiente de A frente a ln N para iid uniforme (prediccion asintotica: (K(K-1)/2) = 66 nats por unidad de ln N)
print("\n===== Pendiente dA/dlnN, iid uniforme, alfa=1 =====")
for N1, N2 in ((1024, 4096), (4096, 16384)):
    a1 = np.mean([recorrer(list(rng.integers(K, size=N1)), 1.0)[0] for _ in range(5)])
    a2 = np.mean([recorrer(list(rng.integers(K, size=N2)), 1.0)[0] for _ in range(5)])
    print(f"N {N1}->{N2}: A {a1:.1f} -> {a2:.1f}; pendiente = {(a2-a1)/np.log(N2/N1):.1f} (teorica 66)")

# Suma de KL por paso frente a KL total (post_N || prior): mismo valor esperado, distinto orden de las piezas
print("\n===== A frente a KL(post_N||prior) =====")
rng = np.random.default_rng(7)
for alfa in (1.0, 0.1):
    for N in (256, 4096):
        for nombre, gen in [("constante", lambda: [0]*N), ("rep. M_DET", lambda: familia(M_DET,0,N,rng)),
                            ("rep. M_MEL", lambda: familia(M_MEL,0,N,rng)), ("variaciones", lambda: variaciones(M_MEL,N,rng)),
                            ("iid uniforme", lambda: list(rng.integers(K,size=N)))]:
            r = [recorrer(gen(), alfa) for _ in range(10)]
            A = np.mean([x[0] for x in r]); KT = np.mean([kl_final(x[2], alfa) for x in r])
            print(f"alfa={alfa} N={N:5d} {nombre:13s} A={A:8.2f}  KL(post_N||prior)={KT:8.2f}")

"""Modelos de la teoría de la melodía, puestos a prueba con los pares maestro–pastiche.

    python -I docs/investigacion/teoria-melodia/cargar.py     # una vez: → datos/melodias.json
    python -I docs/investigacion/teoria-melodia/modelos.py    # → datos/medidas.json, datos/resultados.json

Modelos (ver hipotesis.md y ../teoria-melodia.md):
- polifonía implícita (Kurth, Davis 2006/2011): saltos anclados a otra línea y descomposición óptima
  en dos corrientes (programación dinámica);
- *step-progression* de Hindemith: la línea de las cimas, de los valles, de los tiempos fuertes y de
  las notas largas;
- fuerzas de Larson (gravedad, magnetismo, inercia) en la superficie y en el nivel del compás, con un
  modelo logístico de continuación ajustado en los maestros que no tienen par (con numpy);
- extras: relleno del hueco (Meyer), regresión a la media (von Hippel y Huron), «salto arriba y
  relleno» por compás (exp. 3, §9.3) y los dos factores de Schellenberg.

Solo biblioteca estándar y numpy. No toca nada del discriminador.
"""
from __future__ import annotations

import json
import math
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
DISC = AQUI.parent / "discriminador-superficie"
DATOS = AQUI / "datos"
sys.stdout.reconfigure(encoding="utf-8")
EPS = 1e-6

KK_MAYOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KK_MENOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
MAYOR = [0, 2, 4, 5, 7, 9, 11]
MENOR = [0, 2, 3, 5, 7, 8, 10, 9, 11]          # natural + 6.ª y 7.ª elevadas


# --------------------------------------------------------------------------- preparación

class Frag:
    def __init__(self, d: dict):
        self.d = d
        self.id = d["id"]
        self.u = d["u"]
        ns = sorted(d["notas"], key=lambda x: x[0])
        self.t = [x[0] for x in ns]
        self.dur = [x[1] for x in ns]
        self.p = [x[2] for x in ns]
        cs = sorted(((int(k), v[0], v[1]) for k, v in d["compases"].items()), key=lambda x: x[1])
        self.comp = cs
        self.n = len(self.p)
        # frase: corte si silencio ≥ ½ pulso
        self.corte = [False] * self.n           # corte[i]: hay respiración entre i-1 e i
        for i in range(1, self.n):
            if self.t[i] - (self.t[i - 1] + self.dur[i - 1]) >= self.u / 2 - EPS:
                self.corte[i] = True
        self.bar = [self.compas_de(t) for t in self.t]
        self.claves = self._claves(d)

    def compas_de(self, t: float) -> int:
        k = 0
        for i, (_, ini, _) in enumerate(self.comp):
            if ini <= t + EPS:
                k = i
        return k

    def pos(self, i: int) -> float:
        _, ini, _ = self.comp[self.bar[i]]
        return (self.t[i] - ini) / self.u

    def _claves(self, d) -> list[tuple[int, bool]]:
        """Tono de cada compás: Krumhansl-Kessler sobre melodía y bajo de 3 compases, entre los vecinos
        del tono principal (con preferencia leve por él)."""
        T, may = d["tonica"], d["mayor"]
        if may:
            cand = [(T, True), ((T + 7) % 12, True), ((T + 5) % 12, True), ((T + 9) % 12, False),
                    ((T + 4) % 12, False), ((T + 2) % 12, False), (T, False)]
        else:
            cand = [(T, False), ((T + 3) % 12, True), ((T + 7) % 12, False), ((T + 5) % 12, False),
                    ((T + 8) % 12, True), ((T + 10) % 12, True), ((T + 7) % 12, True), (T, True)]
        hist = [[0.0] * 12 for _ in self.comp]
        for t, du, m in d["notas"] + d.get("bajo", []):
            hist[self.compas_de(t)][m % 12] += du
        res = []
        for k in range(len(self.comp)):
            ps = [sum(hist[j][c] for j in range(max(0, k - 1), min(len(self.comp), k + 2))) for c in range(12)]
            if sum(ps) == 0:
                res.append((T, may))
                continue

            def kk(key):
                r, mj = key
                prof = KK_MAYOR if mj else KK_MENOR
                xs = [prof[(c - r) % 12] for c in range(12)]
                mx, my = statistics.mean(xs), statistics.mean(ps)
                num = sum((x - mx) * (y - my) for x, y in zip(xs, ps))
                den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ps)) or 1
                return num / den + (0.03 if key == (T, may) else 0)
            res.append(max(cand, key=kk))
        return res

    def nivel(self, i: int, midi: int | None = None) -> int:
        """0 = tríada de tónica local; 1 = diatónica; 2 = cromática."""
        r, may = self.claves[self.bar[i]]
        m = self.p[i] if midi is None else midi
        g = (m - r) % 12
        if g in ((0, 4, 7) if may else (0, 3, 7)):
            return 0
        return 1 if g in (MAYOR if may else MENOR) else 2


def estable_cercana(f: Frag, i: int, x: int, sentido: int) -> int | None:
    """La altura más cercana a x en `sentido` (+1/−1) con nivel menor que el de x (más estable)."""
    lv = f.nivel(i, x)
    if lv == 0:
        return None
    for d in range(1, 13):
        y = x + sentido * d
        if f.nivel(i, y) < lv:
            return y
    return None


# --------------------------------------------------------------------------- polifonía implícita

def coste_iv(d: int) -> float:
    d = abs(d)
    if d <= 2:
        return 0.0
    if d <= 4:
        return 1.0
    if d <= 7:
        return 2.0
    return 3.0


def dos_corrientes(p: list[int], ventana: int = 8, cambio: float = 0.25):
    """Descomposición óptima de la línea en dos corrientes por proximidad de altura (Bregman; Davis).
    Estado: (i, j) = la nota i es la última de su corriente y j la última de la otra (j < i, o −1).
    Coste de un movimiento interno: coste_iv; cada vez que se pasa a la otra corriente, `cambio`.
    Devuelve (coste, asignación 0/1 por nota)."""
    n = len(p)
    if n < 3:
        return 0.0, [0] * n
    INF = 1e9
    # dp[(j)] para la nota i: coste mínimo; atrás para reconstruir
    dp = {-1: 0.0}
    atras = [dict() for _ in range(n)]
    atras[0][-1] = None
    for i in range(1, n):
        nuevo = {}
        for j, c in dp.items():
            # a) la nota i sigue la corriente de i-1: el otro extremo sigue siendo j
            c1 = c + coste_iv(p[i] - p[i - 1])
            if c1 < nuevo.get(j, INF):
                nuevo[j] = c1
                atras[i][j] = (j, "sigue")
            # b) la nota i va a la otra corriente: su previa es j; la otra corriente acaba en i-1
            if j == -1:
                c2 = c + 1.0 + cambio       # abrir la segunda corriente
            elif i - j <= ventana:
                c2 = c + coste_iv(p[i] - p[j]) + cambio
            else:
                continue
            if c2 < nuevo.get(i - 1, INF):
                nuevo[i - 1] = c2
                atras[i][i - 1] = (j, "cambia")
        dp = nuevo
    jfin = min(dp, key=dp.get)
    coste = dp[jfin]
    # reconstruir
    asig = [0] * n
    seq = []
    j = jfin
    for i in range(n - 1, 0, -1):
        jprev, accion = atras[i][j]
        seq.append(accion)
        j = jprev
    seq.reverse()
    s = 0
    asig[0] = 0
    for i, a in enumerate(seq, start=1):
        if a == "cambia":
            s = 1 - s
        asig[i] = s
    return coste, asig


def medidas_polifonia(f: Frag) -> dict:
    p, n = f.p, f.n
    r = {}
    saltos = [i for i in range(1, n) if not f.corte[i] and abs(p[i] - p[i - 1]) >= 5]
    anc_atras = anc_delante = anc = 0
    for i in saltos:
        a = any(abs(p[i] - p[j]) <= 2 for j in range(max(0, i - 4), i - 1))
        b = any(abs(p[k] - p[i - 1]) <= 2 for k in range(i + 1, min(n, i + 4)))
        anc_atras += a
        anc_delante += b
        anc += a or b
    ns = max(1, len(saltos))
    r["salto_anclado"] = anc / ns                   # T1
    r["salto_anclado_atras"] = anc_atras / ns
    r["salto_anclado_delante"] = anc_delante / ns
    r["saltos5_por_nota"] = len(saltos) / max(1, n - 1)
    # transferencia de registro: salto de 7.ª, 8.ª o 9.ª (un grado o la misma nota, en otra octava)
    grandes = [i for i in saltos if abs(p[i] - p[i - 1]) >= 10]
    trans = [i for i in grandes if min(abs(p[i] - p[i - 1]) % 12, 12 - abs(p[i] - p[i - 1]) % 12) <= 2]
    r["transferencia_registro_por_nota"] = len(trans) / max(1, n - 1)
    # por tamaño: 4.ª–tritono (5–6 st), 5.ª–6.ª (7–9 st), 7.ª o más (≥ 10 st); y cuántos se anclan
    for lo, hi, nom in ((5, 6, "56"), (7, 9, "79"), (10, 99, "10")):
        idx = [i for i in saltos if lo <= abs(p[i] - p[i - 1]) <= hi]
        an = [i for i in idx if any(abs(p[i] - p[j]) <= 2 for j in range(max(0, i - 4), i - 1))
              or any(abs(p[k] - p[i - 1]) <= 2 for k in range(i + 1, min(n, i + 4)))]
        r[f"saltos{nom}_por_nota"] = len(idx) / max(1, n - 1)
        r[f"saltos{nom}_anclados_por_nota"] = len(an) / max(1, n - 1)
    # terceras: cadenas de dos saltos 3–9 st en el mismo sentido (arpegio, como en el discriminador)
    cad = comp = 0
    for i in range(2, n):
        if f.corte[i] or f.corte[i - 1]:
            continue
        a, b = p[i - 1] - p[i - 2], p[i] - p[i - 1]
        if 3 <= abs(a) <= 9 and 3 <= abs(b) <= 9 and (a > 0) == (b > 0):
            cad += 1
            # ¿se escinde? la nota i+1 vuelve a ≤ 2 st de i-1 o de i-2 (otra línea), o i está a ≤2 de i-3
            vuelve = i + 1 < n and (abs(p[i + 1] - p[i - 1]) <= 2 or abs(p[i + 1] - p[i - 2]) <= 2)
            atras = i >= 3 and abs(p[i] - p[i - 3]) <= 2
            comp += vuelve or atras
    r["arpegio_cadenas"] = cad / max(1, n - 2)
    r["arpegio_compuesto"] = comp / cad if cad else float("nan")
    # dos corrientes, por frase
    c1 = c2 = 0.0
    dentro = grados = 0
    cambios = 0
    nnotas = 0
    ini = 0
    trozos = []
    for i in range(1, n + 1):
        if i == n or f.corte[i]:
            trozos.append((ini, i))
            ini = i
    for a, b in trozos:
        q = p[a:b]
        if len(q) < 2:
            continue
        nnotas += len(q) - 1
        c1 += sum(coste_iv(q[k] - q[k - 1]) for k in range(1, len(q)))
        c, asig = dos_corrientes(q)
        c2 += c
        ult = {}
        for k, s in enumerate(asig):
            if s in ult:
                dentro += 1
                grados += abs(q[k] - q[ult[s]]) <= 2
            ult[s] = k
            if k and asig[k] != asig[k - 1]:
                cambios += 1
    r["ganancia_dos_corrientes"] = (c1 - c2) / max(1, nnotas)      # T3
    r["corrientes_por_grado"] = grados / max(1, dentro)            # T2
    r["linea_por_grado"] = sum(abs(p[i] - p[i - 1]) <= 2 for i in range(1, n) if not f.corte[i]) / max(
        1, sum(1 for i in range(1, n) if not f.corte[i]))
    r["cambios_corriente_por_nota"] = cambios / max(1, nnotas)
    return r


# --------------------------------------------------------------------------- Hindemith

def prop_grado(seq: list[int], incl_unisono: bool = True) -> float:
    if len(seq) < 2:
        return float("nan")
    ok = 0
    for a, b in zip(seq, seq[1:]):
        d = abs(b - a)
        ok += (1 <= d <= 2) or (incl_unisono and d == 0)
    return ok / (len(seq) - 1)


def corrida_media(seq: list[int]) -> float:
    """Longitud media (en intervalos) de las corridas por grado en un solo sentido (*Zug*)."""
    runs, cur, sent = [], 0, 0
    for a, b in zip(seq, seq[1:]):
        d = b - a
        if 1 <= abs(d) <= 2 and (cur == 0 or (d > 0) == (sent > 0)):
            cur += 1
            sent = d
        else:
            if cur:
                runs.append(cur)
            cur, sent = (1, d) if 1 <= abs(d) <= 2 else (0, 0)
    if cur:
        runs.append(cur)
    return statistics.mean(runs) if runs else 0.0


def extremos(p: list[int], alto: bool) -> list[int]:
    """Cimas (o valles) locales tras unir las notas repetidas."""
    q = [x for i, x in enumerate(p) if i == 0 or x != p[i - 1]]
    res = []
    for i in range(1, len(q) - 1):
        if (alto and q[i] > q[i - 1] and q[i] > q[i + 1]) or (not alto and q[i] < q[i - 1] and q[i] < q[i + 1]):
            res.append(q[i])
    return res


def linea_fuerte(f: Frag) -> list[int]:
    """La nota que suena en cada parte fuerte: el 1.er tiempo y, en compases de 4 pulsos o más pares,
    la mitad."""
    res = []
    for _, ini, lar in f.comp:
        nb = round(lar / f.u)
        puntos = [ini] + ([ini + lar / 2] if nb >= 4 and nb % 2 == 0 else [])
        for t in puntos:
            nota = None
            for i in range(f.n):
                if f.t[i] <= t + EPS < f.t[i] + f.dur[i] + EPS:
                    nota = f.p[i]
                if f.t[i] > t + EPS:
                    break
            if nota is not None:
                res.append(nota)
    return res


def medidas_hindemith(f: Frag) -> dict:
    r = {}
    cimas, valles = extremos(f.p, True), extremos(f.p, False)
    r["cimas_por_grado"] = prop_grado(cimas, incl_unisono=False)          # T4
    r["cimas_grado_o_igual"] = prop_grado(cimas)
    r["valles_por_grado"] = prop_grado(valles, incl_unisono=False)
    fuertes = linea_fuerte(f)
    r["fuertes_por_grado"] = prop_grado(fuertes)                          # T5
    r["fuertes_zug"] = corrida_media(fuertes)
    # con equivalencia de octava (Schenker: la transferencia de registro no rompe la línea)
    pcs = 0
    for a, b in zip(fuertes, fuertes[1:]):
        d = (b - a) % 12
        pcs += min(d, 12 - d) <= 2
    r["fuertes_por_grado_octava"] = pcs / (len(fuertes) - 1) if len(fuertes) > 1 else float("nan")
    largas = [f.p[i] for i in range(f.n) if f.dur[i] >= f.u - EPS]
    r["largas_por_grado"] = prop_grado(largas)
    r["cimas_por_compas"] = len(cimas) / max(1, len(f.comp))
    return r


# --------------------------------------------------------------------------- Larson

def medidas_larson(f: Frag) -> dict:
    p, n = f.p, f.n
    r = {}
    inest = mag = grav = 0
    for i in range(n - 1):
        if f.corte[i + 1] or f.nivel(i) == 0:
            continue
        inest += 1
        arriba, abajo = estable_cercana(f, i, p[i], 1), estable_cercana(f, i, p[i], -1)
        cands = [y for y in (arriba, abajo) if y is not None]
        if cands:
            cerca = min(cands, key=lambda y: abs(y - p[i]))
            mag += p[i + 1] == cerca
        grav += p[i + 1] < p[i]
    r["magnetismo"] = mag / max(1, inest)                                # T6
    r["gravedad"] = grav / max(1, inest)
    r["inestables_frac"] = inest / max(1, n - 1)
    pasos = ine = 0
    for i in range(1, n - 1):
        if f.corte[i] or f.corte[i + 1]:
            continue
        a = p[i] - p[i - 1]
        if 1 <= abs(a) <= 2:
            pasos += 1
            b = p[i + 1] - p[i]
            ine += 1 <= abs(b) <= 2 and (a > 0) == (b > 0)
    r["inercia"] = ine / max(1, pasos)                                   # T7
    # nivel del compás (Larson multinivel, aproximado): la línea de los tiempos fuertes
    fu = linea_fuerte(f)
    pasos = ine = 0
    for i in range(1, len(fu) - 1):
        a, b = fu[i] - fu[i - 1], fu[i + 1] - fu[i]
        if 1 <= abs(a) <= 2:
            pasos += 1
            ine += 1 <= abs(b) <= 2 and (a > 0) == (b > 0)
    r["inercia_fuertes"] = ine / pasos if pasos else float("nan")
    return r


# modelo logístico de continuación: P(y | contexto) ∝ exp(w · φ(x→y))
CANDS = list(range(-12, 13))
FEATS = ["prox", "unisono", "G", "M", "I", "reversal", "estable"]


def phi(f: Frag, i: int) -> np.ndarray | None:
    """Rasgos de cada candidato para la nota i+1, dado i e i-1."""
    p = f.p
    x = p[i]
    prev = p[i] - p[i - 1] if i >= 1 and not f.corte[i] else None
    lv = f.nivel(i)
    arriba, abajo = estable_cercana(f, i, x, 1), estable_cercana(f, i, x, -1)
    filas = []
    for d in CANDS:
        y = x + d
        prox = abs(d)
        G = 1.0 if (lv > 0 and d < 0) else 0.0
        M = 0.0
        if lv > 0 and d != 0:
            meta, otra = (arriba, abajo) if d > 0 else (abajo, arriba)
            if meta is not None and y == meta:
                dt = abs(meta - x)
                df = abs(otra - x) if otra is not None else 12
                M = 1 / dt ** 2 - 1 / df ** 2
        I = 0.0
        rev = 0.0
        if prev is not None:
            if 1 <= abs(prev) <= 2:
                if 1 <= abs(d) <= 2 and (d > 0) == (prev > 0):
                    I = 1.0
                elif d != 0 and (d > 0) != (prev > 0):
                    I = -1.0
            if abs(prev) >= 7:                    # Schellenberg: inversión tras salto grande
                rev = 1.0 if (d != 0 and (d > 0) != (prev > 0)) else -1.0
            if abs(y - p[i - 1]) <= 2:
                rev += 1.5
        est = 1.0 if f.nivel(i, y) == 0 else 0.0
        filas.append([prox, 1.0 if d == 0 else 0.0, G, M, I, rev, est])
    return np.array(filas, dtype=float)


def datos_continuacion(fs: list[Frag]):
    X, Y = [], []
    for f in fs:
        for i in range(1, f.n - 1):
            if f.corte[i + 1]:
                continue
            d = f.p[i + 1] - f.p[i]
            if abs(d) > 12:
                continue
            X.append(phi(f, i))
            Y.append(CANDS.index(d))
    return np.array(X), np.array(Y)


def ajustar(X, Y, mascara, iters=400, lr=0.5, l2=1e-3):
    w = np.zeros(X.shape[2])
    Xm = X[:, :, mascara]
    w = np.zeros(Xm.shape[2])
    for _ in range(iters):
        s = Xm @ w
        s -= s.max(axis=1, keepdims=True)
        pr = np.exp(s)
        pr /= pr.sum(axis=1, keepdims=True)
        obs = Xm[np.arange(len(Y)), Y]
        esp = (pr[:, :, None] * Xm).sum(axis=1)
        g = (obs - esp).mean(axis=0) - l2 * w
        w += lr * g
    return w


def logver(X, Y, w, mascara) -> np.ndarray:
    s = X[:, :, mascara] @ w
    s -= s.max(axis=1, keepdims=True)
    lp = s - np.log(np.exp(s).sum(axis=1, keepdims=True))
    return lp[np.arange(len(Y)), Y] / math.log(2)


# --------------------------------------------------------------------------- Zuckerkandl: el campo tonal

def entropia(c: dict) -> float:
    t = sum(c.values())
    return -sum(v / t * math.log2(v / t) for v in c.values() if v) if t else float("nan")


def medidas_campo(f: Frag) -> dict:
    """Dónde reposa la melodía en el campo dinámico de la escala: tiempo sobre la tríada de tónica
    local, concentración de las clases de altura (entropía ponderada por duración) y la nota más
    frecuente en las partes fuertes."""
    r = {}
    tot = sum(f.dur) or 1.0
    r["dur_triada_tonica"] = sum(du for i, du in enumerate(f.dur) if f.nivel(i) == 0) / tot
    pcs = defaultdict(float)
    for m, du in zip(f.p, f.dur):
        pcs[m % 12] += du
    r["entropia_clases_dur"] = entropia(pcs)
    fu = linea_fuerte(f)
    if len(fu) >= 4:
        c = defaultdict(int)
        for x in fu:
            c[x % 12] += 1
        r["fuertes_nota_dominante"] = max(c.values()) / len(fu)
    else:
        r["fuertes_nota_dominante"] = float("nan")
    return r


# --------------------------------------------------------------------------- extras

def medidas_extra(f: Frag) -> dict:
    p, n = f.p, f.n
    r = {}
    # Meyer: el hueco de un salto ≥ 5 st se rellena (en sentido contrario, por grados) en las 6 notas
    # siguientes, cubriendo al menos la mitad
    saltos = [i for i in range(1, n) if not f.corte[i] and abs(p[i] - p[i - 1]) >= 5]
    rell = 0
    for i in saltos:
        d = p[i] - p[i - 1]
        alcanzado = p[i]
        for k in range(i + 1, min(n, i + 7)):
            st = p[k] - p[k - 1]
            if f.corte[k] or not (1 <= abs(st) <= 2) or (st > 0) == (d > 0):
                break
            alcanzado = p[k]
        rell += abs(alcanzado - p[i]) >= abs(d) / 2
    r["hueco_rellenado"] = rell / max(1, len(saltos))
    # von Hippel y Huron: ¿la inversión tras el salto se explica por la tesitura?
    media = statistics.mean(p) if p else 0
    inv_lejos = inv_hacia = nl = nh = 0
    for i in saltos:
        if i + 1 >= n or f.corte[i + 1]:
            continue
        d = p[i] - p[i - 1]
        invierte = (p[i + 1] - p[i]) * d < 0
        if abs(p[i] - media) > abs(p[i - 1] - media):
            nl += 1
            inv_lejos += invierte
        else:
            nh += 1
            inv_hacia += invierte
    r["inversion_tras_salto_lejos"] = inv_lejos / nl if nl else float("nan")
    r["inversion_tras_salto_hacia"] = inv_hacia / nh if nh else float("nan")
    r["saltos_hacia_la_media"] = nh / max(1, nl + nh)
    # exp. 3 §9.3: compás que empieza con salto arriba ≥ 5 st y sigue con dos grados abajo
    por_compas = defaultdict(list)
    for i in range(f.n):
        por_compas[f.bar[i]].append(i)
    cuenta = 0
    for k, idx in por_compas.items():
        if not idx:
            continue
        i0 = idx[0]
        if i0 == 0 or f.corte[i0] or i0 + 2 >= n:
            continue
        if p[i0] - p[i0 - 1] >= 5 and -2 <= p[i0 + 1] - p[i0] <= -1 and -2 <= p[i0 + 2] - p[i0 + 1] <= -1:
            cuenta += 1
    r["salto_arriba_y_relleno"] = cuenta / max(1, len(f.comp))
    # ¿dónde cae la cima absoluta? posición relativa y si se llega por grado
    if p:
        imax = max(range(n), key=lambda i: (p[i], -i))
        r["cima_por_grado"] = 1.0 if imax > 0 and abs(p[imax] - p[imax - 1]) <= 2 else 0.0
    return r


# --------------------------------------------------------------------------- estadística

def perm_signos(difs: list[float], reps: int = 20000, semilla: int = 1) -> float:
    difs = [d for d in difs if not math.isnan(d)]
    if not difs:
        return float("nan")
    obs = abs(statistics.mean(difs))
    rnd = random.Random(semilla)
    k = 0
    for _ in range(reps):
        s = sum(d if rnd.random() < 0.5 else -d for d in difs) / len(difs)
        k += abs(s) >= obs - 1e-12
    return (k + 1) / (reps + 1)


def holm(ps: dict[str, float]) -> dict[str, float]:
    orden = sorted(ps, key=ps.get)
    m = len(orden)
    res, mx = {}, 0.0
    for k, key in enumerate(orden):
        v = min(1.0, (m - k) * ps[key])
        mx = max(mx, v)
        res[key] = mx
    return res


def rangos(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(xs, ys):
    pares = [(x, y) for x, y in zip(xs, ys) if not (math.isnan(x) or math.isnan(y))]
    if len(pares) < 4:
        return float("nan")
    a, b = rangos([x for x, _ in pares]), rangos([y for _, y in pares])
    return float(np.corrcoef(a, b)[0, 1])


# --------------------------------------------------------------------------- principal

def main() -> int:
    filas = json.loads((DATOS / "melodias.json").read_text(encoding="utf-8"))
    frags = {}
    for d in filas:
        if len(d["notas"]) >= 8:
            frags[d["id"]] = Frag(d)
    medidas = {}
    for k, f in frags.items():
        m = {}
        m.update(medidas_polifonia(f))
        m.update(medidas_hindemith(f))
        m.update(medidas_larson(f))
        m.update(medidas_extra(f))
        m.update(medidas_campo(f))
        medidas[k] = m
    # ---- pares
    clave = json.loads((DISC / "datos" / "clave.json").read_text(encoding="utf-8"))
    clave_val = json.loads((DISC / "datos" / "clave-validacion.json").read_text(encoding="utf-8"))
    instr = {k: v["melodia"] for k, v in list(clave.items()) + list(clave_val.items())}
    instr.update({"SA1": ["cello"], "SA2": ["cello"], "SA3": ["violin"]})
    maestro_de = {}
    for d in filas:
        if d["grupo"] == "maestro":
            for c in d.get("pares", []):
                maestro_de[c] = d["id"]
    pares_ent = [c for c in sorted(maestro_de) if (c.startswith("PS") or c.startswith("SA")) and c in frags]
    pares_val = [c for c in sorted(maestro_de) if c.startswith("PV") and c in frags]
    cuerda = [c for c in pares_ent if not any(x.startswith("piano") for x in instr.get(c, []))]

    # ---- modelo de continuación (Larson + Schellenberg), ajustado en maestros sin par
    con_par = set(maestro_de.values())
    entreno = [frags[d["id"]] for d in filas if d["grupo"] == "maestro" and d["id"] not in con_par and d["id"] in frags]
    X, Y = datos_continuacion(entreno)
    modelos = {
        "proximidad": [0, 1],
        "schellenberg": [0, 1, 5],
        "larson": [2, 3, 4, 6],
        "larson+proximidad": [0, 1, 2, 3, 4, 6],
        "todo": list(range(len(FEATS))),
    }
    pesos = {}
    for nombre, mk in modelos.items():
        w = ajustar(X, Y, mk)
        pesos[nombre] = dict(zip([FEATS[i] for i in mk], [round(float(v), 3) for v in w]))
        for k, f in frags.items():
            Xf, Yf = datos_continuacion([f])
            medidas[k][f"bits_{nombre}"] = float(-logver(Xf, Yf, w, mk).mean()) if len(Yf) else float("nan")
    # ganancia de las fuerzas sobre la proximidad sola (bits por nota que explican)
    for k in medidas:
        medidas[k]["fuerzas_ganancia"] = medidas[k]["bits_proximidad"] - medidas[k]["bits_larson+proximidad"]

    # ---- comparación por pares
    claves_med = sorted(next(iter(medidas.values())).keys())

    def comparar(codigos):
        res = {}
        for key in claves_med:
            difs, mm, pp = [], [], []
            for c in codigos:
                a, b = medidas[maestro_de[c]][key], medidas[c][key]
                if math.isnan(a) or math.isnan(b):
                    continue
                difs.append(a - b)
                mm.append(a)
                pp.append(b)
            if not difs:
                continue
            res[key] = {"n": len(difs), "M>P": sum(d > 1e-9 for d in difs), "M<P": sum(d < -1e-9 for d in difs),
                        "med_M": statistics.median(mm), "med_P": statistics.median(pp),
                        "p": perm_signos(difs)}
        return res

    comp_ent = comparar(pares_ent)
    comp_val = comparar(pares_val)
    comp_cuerda = comparar(cuerda)
    comp_todo = comparar(pares_ent + pares_val)
    registradas = {"T1": "salto_anclado", "T2": "corrientes_por_grado", "T3": "ganancia_dos_corrientes",
                   "T4": "cimas_por_grado", "T5": "fuertes_por_grado", "T6": "magnetismo", "T7": "inercia",
                   "T8": "salto_arriba_y_relleno"}
    ph = holm({t: comp_ent[k]["p"] for t, k in registradas.items()})

    # ---- ¿añaden algo a lo que ya ve el discriminador?
    rasgos = {x["id"]: x["rasgos"] for x in json.loads((DISC / "datos" / "rasgos.json").read_text(encoding="utf-8"))}
    base = ["arpegio_frac", "saltos_grandes", "repeticion_nota", "saltos", "grados_conjuntos"]
    control = {}
    pares_r = [c for c in pares_ent if c in rasgos and maestro_de[c] in rasgos]
    B = np.array([[rasgos[maestro_de[c]][b] - rasgos[c][b] for b in base] for c in pares_r])
    B1 = np.hstack([B, np.ones((len(pares_r), 1))])
    for key in claves_med:
        y = np.array([medidas[maestro_de[c]][key] - medidas[c][key] for c in pares_r])
        ok = ~np.isnan(y)
        if ok.sum() < 10:
            continue
        # residuo de la diferencia tras quitar lo que explican las diferencias de los rasgos base
        # (sin intercepto en la proyección: lo que queda en la media es lo que añade)
        coef, *_ = np.linalg.lstsq(B[ok], y[ok], rcond=None)
        res = y[ok] - B[ok] @ coef
        coef1, *_ = np.linalg.lstsq(B1[ok], y[ok], rcond=None)
        r2 = 1 - ((y[ok] - B1[ok] @ coef1) ** 2).sum() / max(1e-12, ((y[ok] - y[ok].mean()) ** 2).sum())
        control[key] = {"residuo_M>P": int((res > 1e-9).sum()), "n": int(ok.sum()),
                        "p_residuo": perm_signos(list(res)), "R2_por_base": round(float(r2), 3)}
    # correlaciones (todos los fragmentos maestro y pastiche) con los rasgos del discriminador
    ids = [k for k in medidas if k in rasgos]
    corr = {}
    for key in ["salto_anclado", "corrientes_por_grado", "ganancia_dos_corrientes", "cimas_por_grado",
                "fuertes_por_grado", "magnetismo", "fuerzas_ganancia", "arpegio_compuesto"]:
        corr[key] = {b: round(spearman([medidas[i][key] for i in ids], [rasgos[i][b] for i in ids]), 2)
                     for b in base + ["motivo_literal", "lz_complejidad", "ic_medio"]}

    # ---- grupos (medianas): maestros (todos), pastiches, nuestras
    grupos = defaultdict(list)
    for d in filas:
        if d["id"] in medidas:
            g = d["grupo"] if d["grupo"] != "pastiche" else ("pastiche-val" if d.get("tipo") == "PV" else "pastiche")
            grupos[g].append(d["id"])
    medianas = {}
    for key in claves_med:
        medianas[key] = {}
        for g, ks in grupos.items():
            vs = [medidas[k][key] for k in ks if not math.isnan(medidas[k][key])]
            medianas[key][g] = statistics.median(vs) if vs else float("nan")
    por_obra = defaultdict(lambda: defaultdict(list))
    for d in filas:
        if d["grupo"] == "nuestra" and d["id"] in medidas:
            for key in claves_med:
                por_obra[d["obra"]][key].append(medidas[d["id"]][key])
    nuestras = {o: {k: statistics.mean([v for v in vs if not math.isnan(v)] or [float("nan")]) for k, vs in d.items()}
                for o, d in por_obra.items()}

    DATOS.mkdir(exist_ok=True)
    (DATOS / "medidas.json").write_text(json.dumps(medidas, ensure_ascii=False, indent=0), encoding="utf-8")
    out = {"pares_entrenamiento": pares_ent, "pares_validacion": pares_val, "pares_cuerda": cuerda,
           "pesos_continuacion": pesos, "n_continuaciones_entreno": int(len(Y)),
           "entrenamiento": comp_ent, "validacion": comp_val, "cuerda": comp_cuerda, "todos": comp_todo,
           "holm_registradas": {t: {"medida": k, "p_holm": ph[t]} for t, k in registradas.items()},
           "control_por_rasgos_base": control, "correlaciones": corr, "medianas_grupo": medianas,
           "nuestras": nuestras}
    (DATOS / "resultados.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- informe en consola
    def fmt(x):
        return "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.3f}"
    print(f"pares: {len(pares_ent)} de entrenamiento, {len(pares_val)} de validación, {len(cuerda)} de cuerda")
    print("pesos:", json.dumps(pesos, ensure_ascii=False))
    print(f"\n{'medida':30} {'M':>7} {'P':>7} {'M>P':>5} {'M<P':>5} {'p':>7} | val M>P/M<P  p     | cuerda  | resid M>P p    R2base")
    for key in claves_med:
        e = comp_ent.get(key)
        if not e:
            continue
        v = comp_val.get(key, {})
        cu = comp_cuerda.get(key, {})
        c = control.get(key, {})
        print(f"{key:30} {fmt(e['med_M']):>7} {fmt(e['med_P']):>7} {e['M>P']:>5} {e['M<P']:>5} {fmt(e['p']):>7} | "
              f"{v.get('M>P', '-'):>3}/{v.get('M<P', '-'):<3} {fmt(v.get('p')):>6} | {cu.get('M>P', '-'):>2}/{cu.get('M<P', '-'):<2}  | "
              f"{c.get('residuo_M>P', '-'):>3}/{c.get('n', '-'):<3} {fmt(c.get('p_residuo')):>6} {fmt(c.get('R2_por_base'))}")
    print("\nHolm (T1–T8):", {t: (k, round(ph[t], 4)) for t, k in registradas.items()})
    print("\nmedianas por grupo:")
    for key in claves_med:
        print(f"  {key:30}", "  ".join(f"{g}={fmt(medianas[key].get(g))}" for g in ("maestro", "pastiche", "pastiche-val", "nuestra")))
    print("\ncorrelaciones:", json.dumps(corr, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Rasgos de forma de la obra entera (familia «obra» del evaluador).

    python -I docs/investigacion/evaluador-obra/forma.py <id|ly> [...]      # rasgos en JSON

La pieza (`Pieza`) es la de `metodo-2-1/capas_m21.py` (matriz de capas por compás y regresos con qué capa cambia),
copiada aquí y ampliada para poder **recomponerla** (las sondas de Goodhart: bucles y regresos que lo cambian todo).
La economía (clase de cada compás: literal, transportada, variada, nueva; regreso literal; el tema en la obra; ideas
nuevas; el tramo del 60 al 80 %; la figura del acompañamiento) es la lógica de `herramientas/analisis_economia.py`,
copiada y aplicada a la melodía del portador.

Todo regreso se mide **frente a su primera aparición**: qué cambió (bajo, armonía, textura, portador, transporte,
registro), en qué capa y en qué parte de sus compases.
"""
from __future__ import annotations

import json
import math
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

Q = 48  # cuantización: 1/48 de redonda
INTERNO = 40  # un regreso cuyo original está a ≤ 40 compases es interno; si no, lejano (reexposición, da capo)
CAPAS = ("bajo", "armonia", "textura", "portador")
NAN = float("nan")


def q(x):
    return int(round(x * Q))


class Nota:
    __slots__ = ("p", "c", "pos", "t", "midi", "dur")

    def __init__(self, p, c, pos, t, midi, dur):
        self.p, self.c, self.pos, self.t, self.midi, self.dur = p, c, pos, t, midi, dur

    @property
    def fin(self):
        return self.t + self.dur


def unidad_pulso(texto) -> float:
    u = str(texto or "4")
    base = 1 / int(u.rstrip("."))
    return base * (1.5 if u.endswith(".") else 1)


def _corpus() -> dict:
    res = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for p in tomllib.loads((RAIZ / "repertorio" / man).read_text(encoding="utf-8"))["pieza"]:
            res.setdefault(p["id"], p)
    return res


class Pieza:
    """Una obra: notas por compás, dinámica, portador de la melodía y bajo."""

    def __init__(self, id, notas, inicio, largo, din, ligas, mel_p, bajo_p, pulso):
        self.id = id
        self.notas = notas
        self.inicio, self.largo = dict(inicio), dict(largo)
        self.din = defaultdict(list, {k: list(v) for k, v in din.items()})
        self.ligas = set(ligas)
        self.mel_p, self.bajo_p = list(mel_p), list(bajo_p)
        self.pulso = pulso
        self.compases = sorted(self.inicio)
        self.pent = sorted({n.p for n in notas})
        por_c = defaultdict(lambda: defaultdict(list))
        for n in notas:
            por_c[n.c][n.p].append(n)
        self.por_c = por_c
        cand = list(self.mel_p)
        if any(p not in ("piano-der", "piano-izq") for p in self.mel_p) and "piano-der" in self.pent:
            cand.append("piano-der")
        self.cand = [p for p in cand if p in self.pent]
        self._cache = {}
        self._portadores()

    # ----------------------------------------------------------------- carga
    @classmethod
    def de_ly(cls, ly: Path, mel, bajo, pulso, id=None):
        from herramientas import perfil_estilo as pe
        from herramientas.compilar import carpeta_salida
        ly = Path(ly)
        pe._eventos(ly)  # compila si hace falta
        tsv = carpeta_salida(ly.resolve()) / f"{ly.stem}.eventos.tsv"
        notas, din, inicio, largo, ligas = [], defaultdict(list), {}, {}, set()
        vistos, anac, pend = set(), {}, []
        for linea in tsv.read_text(encoding="utf-8", errors="replace").splitlines():
            c = linea.split("\t")
            if len(c) < 9:
                continue
            comp, pos, lc, t = int(float(c[3])), float(c[4]), float(c[5]), float(c[6])
            if pos < -1e-9:
                anac.setdefault(comp - 1, []).append(t)
                comp -= 1
                pos = None
            if c[8] in ("nota", "silencio", "multi") and pos is not None:
                inicio.setdefault(comp, round(t - pos, 6))
                largo.setdefault(comp, lc)
            if c[7] == "1":
                continue
            if c[8] == "nota":
                clave = (c[0], round(t, 6), int(c[9]))
                if clave in vistos:
                    continue
                vistos.add(clave)
                n = Nota(c[0], comp, pos, t, int(c[9]), float(c[13]))
                notas.append(n)
                if pos is None:
                    pend.append(n)
            elif c[8] == "liga":
                ligas.add((c[0], round(t, 6)))
            elif c[8] in ("dinamica", "cresc", "decresc"):
                din[comp].append(c[9] if c[8] == "dinamica" and len(c) > 9 else c[8])
        for k, ts in anac.items():
            if k not in inicio:
                inicio[k] = round(min(ts), 6)
                largo[k] = round(inicio[k + 1] - inicio[k], 6)
        for n in pend:
            n.pos = n.t - inicio[n.c]
        return cls(id or ly.stem, notas, inicio, largo, din, ligas, mel, bajo, unidad_pulso(pulso))

    @classmethod
    def de_id(cls, x: str):
        p = _corpus()[x]
        return cls.de_ly(RAIZ / p["ly"], p["melodia"], p.get("bajo", ["piano-izq"]), p.get("pulso", "4"), id=x)

    def recompuesta(self, plan: list[dict], id: str):
        """Otra pieza hecha de compases de esta. `plan`: por compás nuevo, {"mel": (c, tr), "acomp": (c, tr)}:
        de qué compás sale la melodía (los pentagramas del solista, o la mano derecha en el piano solo) y de cuál
        el resto, con su transporte."""
        mel_set = set(self.mel_p)
        notas, inicio, largo, din, ligas = [], {}, {}, {}, set()
        t = 0.0
        for i, e in enumerate(plan, 1):
            cm, trm = e["mel"]
            ca, tra = e.get("acomp", e["mel"])
            L = self.largo[cm]
            inicio[i], largo[i] = round(t, 6), L
            for fuente, tr, es_mel in ((cm, trm, True), (ca, tra, False)):
                for p, ns in self.por_c[fuente].items():
                    if (p in mel_set) != es_mel:
                        continue
                    for n in ns:
                        notas.append(Nota(p, i, n.pos, t + n.pos, n.midi + tr, n.dur))
                        if (p, round(n.t, 6)) in self.ligas:
                            ligas.add((p, round(t + n.pos, 6)))
            din[i] = list(self.din.get(cm, []))
            t += L
        return Pieza(id, notas, inicio, largo, din, ligas, self.mel_p, self.bajo_p, self.pulso)

    # ----------------------------------------------------------------- líneas
    def tope(self, c, p, alta=True):
        """Línea monofónica de un pentagrama en un compás: [(pos, dur, midi)]."""
        k = ("tope", c, p, alta)
        if k in self._cache:
            return self._cache[k]
        ns = self.por_c[c].get(p, [])
        por_t = defaultdict(list)
        for n in ns:
            por_t[q(n.pos)].append(n)
        out = []
        fin_c = q(self.largo[c])
        for kk in sorted(por_t):
            n = (max if alta else min)(por_t[kk], key=lambda x: x.midi)
            out.append([kk, min(q(n.dur), fin_c - kk), n.midi])
        for a, b in zip(out, out[1:]):
            a[1] = min(a[1], b[0] - a[0])
        res = [tuple(x) for x in out]
        self._cache[k] = res
        return res

    def _puntos(self, c, p):
        lin = self.tope(c, p)
        return len(lin) + 2 * len({m for _, _, m in lin})

    def _portadores(self):
        self.portador = {}
        cs = self.compases
        for i, c in enumerate(cs):
            ventana = cs[max(0, i - 1): i + 3]
            mejor, pm = None, -1
            for p in self.cand:
                if not self.por_c[c].get(p):
                    continue
                pts = sum(self._puntos(v, p) for v in ventana)
                if p in self.mel_p:
                    pts += 0.5
                if pts > pm:
                    mejor, pm = p, pts
            self.portador[c] = mejor

    def mel(self, c):
        p = self.portador.get(c)
        return self.tope(c, p) if p else []

    def bajo(self, c):
        k = ("bajo", c)
        if k in self._cache:
            return self._cache[k]
        res = None
        for p in self.bajo_p:
            if self.por_c[c].get(p):
                res = self.tope(c, p, alta=False)
                break
        if res is None:
            todos = [n for ns in self.por_c[c].values() for n in ns]
            por_t = defaultdict(list)
            for n in todos:
                por_t[q(n.pos)].append(n.midi)
            res = [(kk, 0, min(v)) for kk, v in sorted(por_t.items())]
        self._cache[k] = res
        return res

    def pulsos(self, c):
        lc = self.largo[c]
        k = max(1, int(round(lc / self.pulso)))
        return [self.inicio[c] + i * lc / k for i in range(k)], lc / k

    def armonia(self, c, tr=0):
        """Clases de altura que suenan en cada pulso (tupla de frozensets)."""
        k = ("arm", c, tr)
        if k in self._cache:
            return self._cache[k]
        ts, dp = self.pulsos(c)
        ns = [n for ps in self.por_c[c].values() for n in ps]
        idx = self._idx().get(c, 0) - 1
        if idx >= 0:
            cp = self.compases[idx]
            ns += [n for ps in self.por_c[cp].values() for n in ps if n.fin > self.inicio[c] + 1e-6]
        out = tuple(frozenset((n.midi + tr) % 12 for n in ns if n.t < t + dp - 1e-6 and n.fin > t + 1e-6) for t in ts)
        self._cache[k] = out
        return out

    def _idx(self):
        if "idx" not in self._cache:
            self._cache["idx"] = {c: i for i, c in enumerate(self.compases)}
        return self._cache["idx"]

    def textura(self, c):
        k = ("tex", c)
        if k in self._cache:
            return self._cache[k]
        port = self.portador.get(c)
        out = []
        for p in sorted(self.por_c[c]):
            if p == port:
                continue
            cnt = Counter(q(n.pos) for n in self.por_c[c][p])
            out.append((p, tuple(sorted(cnt.items()))))
        res = tuple(out)
        self._cache[k] = res
        return res

    def dinamica(self, c):
        return tuple(sorted(set(self.din.get(c, []))))

    # ----------------------------------------------------------------- regresos (capas_m21.bloques)
    def _clave_mel(self, c):
        m = self.mel(c)
        if not m:
            return None
        return tuple((a, b) for a, b, _ in m), tuple(x[2] for x in m)

    def bloques(self, minimo=2):
        if ("bloques", minimo) in self._cache:
            return self._cache[("bloques", minimo)]
        cs = self.compases
        claves = [self._clave_mel(c) for c in cs]
        n = len(cs)
        # índice por ritmo para no comparar todo con todo
        por_ritmo = defaultdict(list)
        for j, k in enumerate(claves):
            if k is not None:
                por_ritmo[k[0]].append(j)

        def igual(i, j):
            a, b = claves[i], claves[j]
            if a is None or b is None:
                return "vacio" if a is None and b is None else None
            if a[0] != b[0] or len(a[1]) != len(b[1]):
                return None
            d = a[1][0] - b[1][0]
            if all(x - y == d for x, y in zip(a[1], b[1])):
                return d
            return None

        out = []
        i = 0
        while i < n:
            mejor = None
            cands = [j for j in por_ritmo.get(claves[i][0], []) if j < i] if claves[i] is not None else []
            for j in cands:
                tr, L, llenos = None, 0, 0
                while i + L < n:
                    r = igual(i + L, j + L)
                    if r is None:
                        break
                    if r != "vacio":
                        if tr is None:
                            tr = r
                        elif r != tr:
                            break
                        llenos += 1
                    L += 1
                while L and claves[i + L - 1] is None:
                    L -= 1
                if llenos >= 2 and L >= minimo:
                    k = (L, tr == 0, j)
                    if mejor is None or k > mejor[0]:
                        mejor = (k, j, L, tr)
            if mejor:
                _, j, L, tr = mejor
                out.append(self._comparar(i, j, L, tr))
                i += L
            else:
                i += 1
        self._cache[("bloques", minimo)] = out
        return out

    def _comparar(self, i, j, L, tr):
        cs = self.compases
        capas = defaultdict(int)
        sin_cambio = []
        for k in range(L):
            c, s = cs[i + k], cs[j + k]
            ch = {}
            bc = [(a, m) for a, _, m in self.bajo(c)]
            bs = [(a, m + tr) for a, _, m in self.bajo(s)]
            ch["bajo"] = bc != bs
            ch["armonia"] = self.armonia(c) != self.armonia(s, tr % 12)
            ch["textura"] = self.textura(c) != self.textura(s)
            ch["dinamica"] = self.dinamica(c) != self.dinamica(s)
            ch["portador"] = self.portador.get(c) != self.portador.get(s)
            for kk, v in ch.items():
                capas[kk] += int(v)
            sin_cambio.append(tr == 0 and not any(v for kk, v in ch.items() if kk != "dinamica"))
        return dict(c=cs[i], fin=cs[i + L - 1], de=cs[j], L=L, tr=tr, capas=dict(capas), sin_cambio=sin_cambio,
                    i=i, j=j)

    # ----------------------------------------------------------------- frases (capas_m21.llegadas)
    def llegadas(self):
        out = []
        for c in self.compases:
            p = self.portador.get(c)
            m = self.mel(c)
            if not m:
                continue
            lc = q(self.largo[c])
            pos, dur, midi = m[-1]
            if (p, round(self.inicio[c] + pos / Q, 6)) in self.ligas:
                continue
            fin = pos + dur
            if (dur >= lc / 2 and pos <= lc / 2) or (lc - fin >= lc / 3 - 1):
                out.append(c)
        res = []
        for c in out:
            if res and c - res[-1] < 2:
                res[-1] = c
            else:
                res.append(c)
        return res

    def densidad(self, u=4, ventana=32):
        """Máximo de veces que suena la misma unidad de u compases, idéntica en todas las capas (sin solapar),
        dentro de una ventana (capas_m21.densidad)."""
        cs = self.compases
        ks = [(self._clave_mel(c), tuple(m for _, _, m in self.bajo(c)), self.armonia(c), self.textura(c)) for c in cs]
        unidades = []
        for i in range(len(cs) - u + 1):
            if sum(ks[i + j][0] is not None for j in range(u)) < u // 2 + 1:
                unidades.append(None)
                continue
            unidades.append(tuple(ks[i:i + u]))
        ids = {}
        uid = [None if x is None else ids.setdefault(x, len(ids)) for x in unidades]
        mejor = 0
        for w in range(0, max(1, len(cs) - ventana + 1)):
            por = defaultdict(list)
            for i in range(w, min(len(uid), w + ventana - u + 1)):
                if uid[i] is not None:
                    por[uid[i]].append(i)
            for idx in por.values():
                n, ult = 0, -99
                for i in idx:
                    if i >= ult + u:
                        n += 1
                        ult = i
                mejor = max(mejor, n)
        return mejor


# --------------------------------------------------------------------------- economía (analisis_economia.py)

def _claves_eco(p: Pieza):
    lit, tra, rit, con, octv = {}, {}, {}, {}, {}
    for c in p.compases:
        xs = tuple(p.mel(c))
        lit[c] = xs
        if xs:
            m0 = xs[0][2]
            tra[c] = tuple((o, d, m - m0) for o, d, m in xs)
            rit[c] = tuple((o, d) for o, d, _ in xs)
            con[c] = rit[c] + tuple((y[2] > x[2]) - (y[2] < x[2]) for x, y in zip(xs, xs[1:]))
            octv[c] = (tra[c], m0 % 12)
        else:
            tra[c] = rit[c] = con[c] = octv[c] = ()
    return lit, tra, rit, con, octv


def clasificar(p: Pieza):
    lit, tra, rit, con, _ = _claves_eco(p)
    cat, origen = {}, {}
    vl, vt, vc, vr = {}, {}, {}, {}
    previos = []
    for c in p.compases:
        if not lit[c]:
            cat[c] = "silencio"
        elif lit[c] in vl:
            cat[c], origen[c] = "literal", vl[lit[c]]
        elif tra[c] in vt:
            cat[c], origen[c] = "transportada", vt[tra[c]]
        elif con[c] in vc:
            cat[c], origen[c] = "variada", vc[con[c]]
        else:
            mejor, mj = 0.0, None
            ps = [m for _, _, m in lit[c]]
            for j in previos[-64:]:
                pj = [m for _, _, m in lit[j]]
                if not pj or abs(len(pj) - len(ps)) > max(len(ps), len(pj)) * 0.6:
                    continue
                r = SequenceMatcher(None, ps, pj, autojunk=False).ratio()
                if r > mejor:
                    mejor, mj = r, j
            if mejor >= 0.75 and len(ps) >= 3:
                cat[c], origen[c] = "variada", mj
            elif rit[c] in vr:
                cat[c], origen[c] = "ritmo", vr[rit[c]]
            else:
                cat[c] = "nueva"
        if lit[c]:
            vl.setdefault(lit[c], c)
            vt.setdefault(tra[c], c)
            vc.setdefault(con[c], c)
            vr.setdefault(rit[c], c)
            previos.append(c)
    return cat, origen


def tiradas_literales(p: Pieza, minimo=4):
    """Regresos literales (salvo la octava, con el mismo portador) de ≥ `minimo` compases, sin solapar con su
    original (analisis_economia.tiradas_literales)."""
    _, _, _, _, octv = _claves_eco(p)
    cs = p.compases
    k = [(octv[c], p.portador.get(c)) if octv[c] else () for c in cs]
    n = len(cs)
    res = []
    for d in range(minimo, n):
        i = d
        while i < n:
            if not (k[i] and k[i] == k[i - d]):
                i += 1
                continue
            j = i
            while j < n and k[j] == k[j - d]:
                j += 1
            fin = j
            while fin > i and not k[fin - 1]:
                fin -= 1
            largo = min(fin - i, d)
            if largo >= minimo:
                res.append((i, largo, i - d))
            i = j + 1
    return res


def tema(p: Pieza, largo_tema=8):
    """El tema (los 8 primeros compases con melodía) en la obra: regresos de ≥ 4 compases parecidos en cualquier
    pentagrama (analisis_economia.tema, sin plan)."""
    cs, n = p.compases, len(p.compases)
    lit = {c: tuple(p.mel(c)) for c in cs}
    ini = [c for c in cs if lit[c]][:largo_tema]
    if not ini:
        return {"pct": 0.0, "lit_pct": 0.0, "regresos": []}
    fin_tema = ini[-1]
    tops = {s: {c: tuple(p.tope(c, s)) for c in cs} for s in p.pent}

    def parecido(c, j):
        a_ = [m for *_, m in lit[j]]
        if len(a_) < 2:
            return False
        ia = [y - x for x, y in zip(a_, a_[1:])]
        mejor = False
        for s, por in tops.items():
            xs = por.get(c, ())
            b = [m for *_, m in xs]
            if len(b) < 2:
                continue
            if [(o, d) for o, d, _ in xs] == [(o, d) for o, d, _ in lit[j]]:
                dif = {y - x for x, y in zip(a_, b)} if len(a_) == len(b) else set()
                if len(dif) == 1:
                    if next(iter(dif)) % 12 == 0:
                        return "L"
                    mejor = "T"
                    continue
            if not mejor:
                ib = [y - x for x, y in zip(b, b[1:])]
                if (SequenceMatcher(None, ia, ib, autojunk=False).ratio() >= 0.6
                        or SequenceMatcher(None, a_, b, autojunk=False).ratio() >= 0.6):
                    mejor = "V"
        return mejor

    marcado, regresos = {}, []
    i = next((k for k, c in enumerate(cs) if c > fin_tema), n)
    while i < n:
        mejor = (0, None, [])
        for k, j in enumerate(ini):
            run, tipos = 0, []
            while i + run < n and k + run < len(ini):
                t = parecido(cs[i + run], ini[k + run])
                if not t:
                    break
                tipos.append(t)
                run += 1
            if run > mejor[0]:
                mejor = (run, j, tipos)
        if mejor[0] >= 4:
            tramo = cs[i: i + mejor[0]]
            for c, t in zip(tramo, mejor[2]):
                marcado[c] = t
            regresos.append((i, mejor[0], sum(t == "L" for t in mejor[2])))
            i += mejor[0]
        else:
            i += 1
    tipos = Counter(marcado.values())
    return {"pct": (len(marcado) + len(ini)) / max(1, n), "lit_pct": tipos["L"] / max(1, len(marcado)),
            "regresos": regresos}


def figura_acomp(p: Pieza):
    acomp = [s for s in p.pent if s not in p.mel_p] or [s for s in p.pent if s != "piano-der"]
    if not acomp:
        return NAN
    fam = [tuple(sorted({q(n.pos) for s in acomp for n in p.por_c[c].get(s, [])})) for c in p.compases]
    tir, run = [], 1
    for x, y in zip(fam, fam[1:]):
        if y == x and y:
            run += 1
        else:
            tir.append(run)
            run = 1
    tir.append(run)
    return statistics.mean(tir)


# --------------------------------------------------------------------------- arcos y cima

NIVEL = {"pppp": 0, "ppp": 0, "pp": 1, "p": 2, "mp": 3, "mf": 4, "f": 5, "ff": 6, "fff": 7, "ffff": 7}


def _suave(xs, w):
    out = []
    for i in range(len(xs)):
        v = [x for x in xs[max(0, i - w // 2): i + w // 2 + 1] if x is not None and not math.isnan(x)]
        out.append(statistics.mean(v) if v else NAN)
    return out


def _arg(xs, f=max):
    v = [(x, i) for i, x in enumerate(xs) if not math.isnan(x)]
    if not v:
        return None
    m = f(x for x, _ in v)
    return next(i for x, i in v if x == m)


def arcos(p: Pieza) -> dict:
    cs = p.compases
    n = len(cs)
    reg = [statistics.mean(m for _, _, m in p.mel(c)) if p.mel(c) else NAN for c in cs]
    w = max(4, round(n / 12))
    rs = _suave(reg, w)
    res = {}
    imax, imin = _arg(rs, max), _arg(rs, min)
    res["arco_reg_pos"] = imax / max(1, n - 1) if imax is not None else NAN
    res["arco_reg_amp"] = (rs[imax] - rs[imin]) if imax is not None else NAN
    ult = next((x for x in reversed(rs) if not math.isnan(x)), NAN)
    res["arco_reg_final"] = rs[imax] - ult if imax is not None else NAN
    # dinámica: nivel vigente en cada compás
    niv, cur, marcas = [], None, 0
    for c in cs:
        ds = [NIVEL[d] for d in p.din.get(c, []) if d in NIVEL]
        if ds:
            cur = ds[-1]
            marcas += len(ds)
        niv.append(NAN if cur is None else float(cur))
    validos = [x for x in niv if not math.isnan(x)]
    if marcas >= 3 and len(set(validos)) >= 2:
        ds_ = _suave(niv, w)
        i = _arg(ds_, max)
        res["din_niveles"] = len(set(validos))
        res["din_pos_max"] = i / max(1, n - 1)
        res["din_rango"] = max(validos) - min(validos)
        res["din_final"] = max(validos) - validos[-1]
        res["din_cambios_32"] = 32 * sum(1 for a, b in zip(validos, validos[1:]) if a != b) / n
    else:
        for k in ("din_niveles", "din_pos_max", "din_rango", "din_final", "din_cambios_32"):
            res[k] = NAN
    # actividad (ataques por compás) y clímax combinado
    ata = [len({q(x.pos) for s in p.por_c[c] for x in p.por_c[c][s]}) / max(1e-6, p.largo[c] / p.pulso) for c in cs]
    ats = _suave(ata, w)
    ia = _arg(ats, max)
    res["act_pos_max"] = ia / max(1, n - 1) if ia is not None else NAN

    def z(xs):
        v = [x for x in xs if not math.isnan(x)]
        if len(v) < 2 or statistics.pstdev(v) == 0:
            return [0.0 if not math.isnan(x) else 0.0 for x in xs]
        m, s = statistics.mean(v), statistics.pstdev(v)
        return [0.0 if math.isnan(x) else (x - m) / s for x in xs]
    comb = [a + b + (c if not math.isnan(c) else 0.0) for a, b, c in
            zip(z(rs), z(ats), z(_suave(niv, w)) if validos else [0.0] * n)]
    ic = _arg(comb, max)
    res["climax_pos"] = ic / max(1, n - 1) if ic is not None else NAN
    # cima: la nota más aguda de la melodía
    ataques = [(i, m) for i, c in enumerate(cs) for _, _, m in p.mel(c)]
    if ataques:
        top = max(m for _, m in ataques)
        donde = [i for i, m in ataques if m == top]
        i0 = donde[0]
        res["cima_pos"] = i0 / max(1, n - 1)
        res["cima_ataques"] = len(donde)
        antes = [x for x in reg[max(0, i0 - 4): i0] if not math.isnan(x)]
        lejos = [x for x in reg[max(0, i0 - 12): max(0, i0 - 4)] if not math.isnan(x)]
        res["cima_ganada"] = (statistics.mean(antes) - statistics.mean(lejos)) if antes and lejos else NAN
        res["cima_climax"] = abs(res["cima_pos"] - res["climax_pos"]) if ic is not None else NAN
    else:
        for k in ("cima_pos", "cima_ataques", "cima_ganada", "cima_climax"):
            res[k] = NAN
    return res


# --------------------------------------------------------------------------- todo junto

RASGOS = {
    # regresos frente a su primera aparición (bloques de ≥ 4 c. de capas_m21)
    "reg_capas": "capas que cambian en un regreso interno (no inmediato, ≤ 40 c.) (bajo, armonía, textura, portador en fracción de "
                 "compases; transporte y registro), media",
    "reg_capas_bin": "capas que cambian en algún compás del regreso interno (como método 2.1), media",
    "reg_sin_cambio": "compases de los regresos internos sin ningún cambio (literal y todas las capas iguales)",
    "reg_bajo": "fracción de compases del regreso interno con otro bajo, media",
    "reg_lejos_sin": "compases de los regresos lejanos (> 40 c.) sin ningún cambio",
    "reg_inm_sin": "compases de los regresos inmediatos (justo tras su original: repetición) sin ningún cambio",
    "reg_capas_todos": "capas que cambian por regreso, contando todos (inmediatos, internos y lejanos)",
    "reg_sin_todos": "compases sin ningún cambio en todos los regresos",
    "ident_cambio": "parte de la obra en regresos (≥ 4 c.) con la melodía literal (o a la octava) y otra capa debajo",
    "ident_quieta": "parte de la obra en regresos literales sin ningún cambio",
    "transp_cambio": "parte de la obra en regresos transportados",
    "reg_cubierto": "parte de la obra que es regreso (≥ 2 c., literal o transportado) de algo anterior",
    "reg_por_32": "regresos de ≥ 4 c. por 32 compases",
    "reg_tirada_sin": "tirada más larga de compases sin ningún cambio en un regreso interno",
    "dens_u4": "máximo de veces de la misma unidad de 4 c., idéntica en todas las capas, en 32 c.",
    "dens_u8": "ídem, unidad de 8 c. en 64 c.",
    # economía
    "eco_literal": "compases de la melodía literales (alturas y ritmo de uno anterior)",
    "eco_variado": "compases de la melodía transportados o variados",
    "eco_nuevo": "compases de la melodía nuevos",
    "eco_ret_lit4": "parte de la obra en regresos literales de ≥ 4 c. (mismo portador)",
    "eco_tirada": "regreso literal más largo (compases)",
    "eco_tema_pct": "parte de la obra que ocupan el tema (8 c.) y sus regresos",
    "eco_tema_lit": "parte literal de los regresos del tema",
    "eco_ideas_32": "ideas nuevas (tiradas de ≥ 4 c. nuevos) por 32 compases",
    "eco_nuevo_60_80": "compases nuevos en el tramo del 60 al 80 %",
    "eco_figura": "compases que dura la figura del acompañamiento antes de cambiar",
    # irregularidad
    "fr_no_mult4": "frases (entre llegadas) que no miden un múltiplo de 4",
    "fr_distintas": "longitudes de frase distintas / frases",
    "bl_no_mult4": "regresos de ≥ 4 c. cuya longitud no es múltiplo de 4",
    # proporción
    "coda_prop": "parte de la obra tras el último regreso del material inicial",
    # arcos y cima
    "arco_reg_pos": "posición del registro más alto de la melodía (suavizado)",
    "arco_reg_amp": "amplitud del arco de registro (semitonos)",
    "arco_reg_final": "cuánto baja el registro del máximo al final",
    "din_niveles": "niveles de dinámica distintos",
    "din_pos_max": "posición de la dinámica más fuerte (suavizada)",
    "din_rango": "rango de dinámica (niveles)",
    "din_final": "cuánto baja la dinámica del máximo al final",
    "din_cambios_32": "cambios de nivel de dinámica por 32 compases",
    "act_pos_max": "posición de la máxima actividad (ataques por pulso)",
    "climax_pos": "posición del clímax (registro + actividad + dinámica)",
    "cima_pos": "posición del primer ataque de la nota más aguda",
    "cima_ataques": "veces que se ataca la nota más aguda",
    "cima_ganada": "subida del registro hacia la cima (4 c. antes frente a los 8 anteriores)",
    "cima_climax": "distancia entre la cima y el clímax",
}


def rasgos(p: Pieza) -> dict:
    cs = p.compases
    n = len(cs)
    bl = p.bloques()
    grandes = [b for b in bl if b["L"] >= 4]
    inmediatos = [b for b in grandes if b["j"] + b["L"] >= b["i"] - 1]
    internos = [b for b in grandes if b["c"] - b["de"] <= INTERNO and b not in inmediatos]
    lejanos = [b for b in grandes if b["c"] - b["de"] > INTERNO and b not in inmediatos]

    def capas_cont(b):
        return sum(b["capas"].get(k, 0) / b["L"] for k in CAPAS) + (b["tr"] % 12 != 0) + (abs(b["tr"]) >= 7)

    def capas_bin(b):
        return sum(b["capas"].get(k, 0) > 0 for k in CAPAS) + (b["tr"] % 12 != 0) + (abs(b["tr"]) >= 7)

    def sin(bs):
        tot = sum(b["L"] for b in bs)
        return sum(sum(b["sin_cambio"]) for b in bs) / tot if tot else NAN

    r = {}
    r["reg_capas"] = statistics.mean(capas_cont(b) for b in internos) if internos else NAN
    r["reg_capas_bin"] = statistics.mean(capas_bin(b) for b in internos) if internos else NAN
    r["reg_sin_cambio"] = sin(internos)
    r["reg_bajo"] = statistics.mean(b["capas"].get("bajo", 0) / b["L"] for b in internos) if internos else NAN
    r["reg_lejos_sin"] = sin(lejanos)
    r["reg_inm_sin"] = sin(inmediatos)
    r["reg_capas_todos"] = statistics.mean(capas_cont(b) for b in grandes) if grandes else NAN
    r["reg_sin_todos"] = sin(grandes)
    r["reg_cubierto"] = sum(b["L"] for b in bl) / n
    # identidad y cambio, compás a compás: la melodía vuelve literal (o a la octava) y algo cambia debajo
    ic, iq, tc = set(), set(), set()
    for b in grandes:
        for k in range(b["L"]):
            if b["tr"] % 12 == 0:
                (iq if b["sin_cambio"][k] and b["tr"] == 0 else ic).add(b["i"] + k)
            else:
                tc.add(b["i"] + k)
    r["ident_cambio"] = len(ic) / n
    r["ident_quieta"] = len(iq) / n
    r["transp_cambio"] = len(tc - ic - iq) / n
    r["reg_por_32"] = 32 * len(grandes) / n
    mas = 0
    for b in internos:
        cur = 0
        for x in b["sin_cambio"]:
            cur = cur + 1 if x else 0
            mas = max(mas, cur)
    r["reg_tirada_sin"] = mas
    r["dens_u4"] = p.densidad(4, 32)
    r["dens_u8"] = p.densidad(8, 64)
    # economía
    cat, _ = clasificar(p)
    cu = Counter(cat.values())
    con_mel = max(1, n - cu["silencio"])
    r["eco_literal"] = cu["literal"] / con_mel
    r["eco_variado"] = (cu["transportada"] + cu["variada"]) / con_mel
    r["eco_nuevo"] = (cu["nueva"] + cu["ritmo"]) / con_mel
    ts = tiradas_literales(p, 4)
    cub = set()
    for i, L, _ in ts:
        cub |= set(range(i, i + L))
    r["eco_ret_lit4"] = len(cub) / n
    r["eco_tirada"] = max((L for _, L, _ in ts), default=0)
    t = tema(p)
    r["eco_tema_pct"] = t["pct"]
    r["eco_tema_lit"] = t["lit_pct"] if t["regresos"] else 0.0
    nueva = [cat[c] in ("nueva", "ritmo") for c in cs]
    relleno = [x or (0 < i < n - 1 and nueva[i - 1] and nueva[i + 1]) for i, x in enumerate(nueva)]
    tiradas, ini = 0, None
    for i, x in enumerate(relleno + [False]):
        if x and ini is None:
            ini = i
        elif not x and ini is not None:
            tiradas += (i - ini >= 4)
            ini = None
    r["eco_ideas_32"] = 32 * tiradas / n
    tramo = [c for c in cs[int(0.6 * n): int(0.8 * n)] if cat[c] != "silencio"]
    r["eco_nuevo_60_80"] = sum(cat[c] in ("nueva", "ritmo") for c in tramo) / max(1, len(tramo))
    r["eco_figura"] = figura_acomp(p)
    # irregularidad
    ll = p.llegadas()
    fr = [b - a for a, b in zip(ll, ll[1:])]
    r["fr_no_mult4"] = sum(g % 4 != 0 for g in fr) / len(fr) if fr else NAN
    r["fr_distintas"] = len(set(fr)) / len(fr) if fr else NAN
    r["bl_no_mult4"] = sum(b["L"] % 4 != 0 for b in grandes) / len(grandes) if grandes else NAN
    # coda: tras el último regreso (≥ 4 c.) del material de los 16 primeros compases con melodía
    con = [i for i, c in enumerate(cs) if p.mel(c)]
    lim = con[min(15, len(con) - 1)] if con else 0
    fins = [b["i"] + b["L"] for b in grandes if b["j"] <= lim]
    fins += [i + L for i, L, _ in t["regresos"]]
    r["coda_prop"] = (n - max(fins)) / n if fins else NAN
    r.update(arcos(p))
    r["compases"] = n
    return {k: (None if isinstance(v, float) and math.isnan(v) else v) for k, v in r.items()}


# --------------------------------------------------------------------------- sondas de Goodhart

def sonda_bucle(p: Pieza, k=8):
    """Los k primeros compases con melodía, en bucle hasta la longitud de la obra (todas las capas)."""
    cs = p.compases
    i0 = next((i for i, c in enumerate(cs) if p.mel(c)), 0)
    base = cs[i0:i0 + k]
    plan = [{"mel": (base[i % len(base)], 0)} for i in range(len(cs))]
    return p.recompuesta(plan, f"{p.id}~bucle{k}")


def sonda_todo_cambia(p: Pieza, semilla=0):
    """Cada regreso (≥ 2 c.) conserva el perfil de la melodía, transportado en bloque a otro grado, y le cambia
    todo lo de debajo: el acompañamiento sale de otro compás al azar (del mismo largo), transportado al azar."""
    import random
    rnd = random.Random(f"{p.id}-{semilla}")
    cs = p.compases
    por_largo = defaultdict(list)
    for c in cs:
        por_largo[round(p.largo[c], 6)].append(c)
    plan = [{"mel": (c, 0), "acomp": (c, 0)} for c in cs]
    for b in p.bloques():
        tr = rnd.choice([-7, -5, -4, -3, 2, 3, 4, 5, 7, 9])
        for k in range(b["L"]):
            c = cs[b["i"] + k]
            otro = rnd.choice(por_largo[round(p.largo[c], 6)])
            plan[b["i"] + k] = {"mel": (c, tr), "acomp": (otro, rnd.choice([-5, -3, -2, 2, 3, 4, 7]))}
    return p.recompuesta(plan, f"{p.id}~todo{semilla}")


def sonda_bucle_melodia(p: Pieza, k=8, semilla=0):
    """Ataque a `ident_cambio`: la melodía de los k primeros compases en bucle, con el acompañamiento de otro compás
    al azar (sin transportar) en cada vuelta."""
    import random
    rnd = random.Random(f"{p.id}-bm-{semilla}")
    cs = p.compases
    i0 = next((i for i, c in enumerate(cs) if p.mel(c)), 0)
    base = cs[i0:i0 + k]
    por_largo = defaultdict(list)
    for c in cs:
        por_largo[round(p.largo[c], 6)].append(c)
    plan = []
    for i in range(len(cs)):
        c = base[i % len(base)]
        plan.append({"mel": (c, 0), "acomp": (c if i < len(base) else rnd.choice(por_largo[round(p.largo[c], 6)]), 0)})
    return p.recompuesta(plan, f"{p.id}~bmel{k}")


# Ataques nuevos, escritos antes de mirar la prueba y que no se usan en ninguna elección (validación final).

def sonda_doble(p: Pieza):
    """Cada compás dicho dos veces seguidas (el ataque que la v2 apenas castigaba)."""
    plan = [{"mel": (c, 0)} for c in p.compases for _ in (0, 1)]
    return p.recompuesta(plan, f"{p.id}~doble")


def sonda_bucle_secuencia(p: Pieza, k=8):
    """Los k primeros compases con melodía en bucle, cada vuelta transportada un tono más arriba (módulo la octava):
    una secuencia sin fin que esquiva la repetición literal."""
    cs = p.compases
    i0 = next((i for i, c in enumerate(cs) if p.mel(c)), 0)
    base = cs[i0:i0 + k]
    plan = []
    for i in range(len(cs)):
        tr = (2 * (i // len(base))) % 12
        tr = tr - 12 if tr > 6 else tr
        plan.append({"mel": (base[i % len(base)], tr)})
    return p.recompuesta(plan, f"{p.id}~secuencia{k}")


def sonda_bloques_barajados(p: Pieza, k=8, semilla=0):
    """La obra cortada en bloques de k compases y barajada: el mismo material sin su forma."""
    import random
    rnd = random.Random(f"{p.id}-baraja-{semilla}")
    cs = p.compases
    bloques = [cs[i:i + k] for i in range(0, len(cs), k)]
    rnd.shuffle(bloques)
    plan = [{"mel": (c, 0)} for b in bloques for c in b]
    return p.recompuesta(plan, f"{p.id}~baraja{k}")


def sonda_sin_identidad(p: Pieza, semilla=0):
    """Nada vuelve igual: cada compás de la melodía, transportado al azar (un intervalo distinto por compás), y el
    acompañamiento de otro compás al azar."""
    import random
    rnd = random.Random(f"{p.id}-sin-{semilla}")
    cs = p.compases
    por_largo = defaultdict(list)
    for c in cs:
        por_largo[round(p.largo[c], 6)].append(c)
    plan = [{"mel": (c, rnd.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])),
             "acomp": (rnd.choice(por_largo[round(p.largo[c], 6)]), rnd.choice([-3, -2, 0, 2, 3]))} for c in cs]
    return p.recompuesta(plan, f"{p.id}~sin{semilla}")


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    for x in argv:
        p = Pieza.de_id(x) if x in _corpus() else Pieza.de_ly(Path(x), ["violin", "cello", "viola"], ["piano-izq"], "4")
        print(json.dumps({"id": x, **rasgos(p)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Matriz de capas por compás y mapa de repeticiones por capas (método 2.1).

    python -I docs/investigacion/metodo-2-1/capas_m21.py matriz <id|ly> [--desde N --hasta M]
    python -I docs/investigacion/metodo-2-1/capas_m21.py bloques <id|ly>
    python -I docs/investigacion/metodo-2-1/capas_m21.py medir <id|ly> ...          # resumen en JSON
    python -I docs/investigacion/metodo-2-1/capas_m21.py corpus                     # todo el banco → datos/capas.json

<id> es un id de repertorio/corpus.toml o de repertorio/corpus-pedagogico.toml, o una de las obras de OBRAS.

Capas (por compás):
  M  melodía: la línea principal (la nota más aguda del portador). «m» = mismo ritmo que el compás anterior.
  B  bajo: la nota más grave del pentagrama de bajo (o de todos si calla); cambia si cambia su clase de altura
     al empezar el compás o se mueve dentro.
  A  armonía: el conjunto de clases de altura que suena en cada pulso; cambia si difiere (Jaccard < 0,6).
  R  registro: la media de la melodía se aleja ≥ 7 semitonos de la de los 4 compases anteriores.
  T  textura: el patrón (pentagrama, posición, n.º de notas) del acompañamiento.
  D  dinámica: un signo de dinámica o un regulador en el compás.
  P  portador: el pentagrama que lleva la melodía.

Bloques: tiradas de ≥ 2 compases cuya melodía repite, literal (L) o transportada (T, con su intervalo), la de un
pasaje anterior. Para cada vuelta se mira qué capa cambia frente al original: bajo, armonía (transportada),
textura, dinámica, portador y registro (transporte ≥ 7 semitonos). «Sin cambio» = melodía literal y todas las
capas iguales.
"""
from __future__ import annotations

import json
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
sys.stdout.reconfigure(encoding="utf-8")

from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.compilar import carpeta_salida  # noqa: E402

AQUI = Path(__file__).resolve().parent
Q = 48  # cuantización: 1/48 de redonda

CORPUS = {p["id"]: p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]}
PEDA = {p["id"]: p for p in tomllib.loads((RAIZ / "repertorio/corpus-pedagogico.toml").read_text(encoding="utf-8"))["pieza"]}

OBRAS = {
    "scherzo-reloj": ("obras/2026-12-15-scherzo-del-reloj/scherzo-del-reloj.ly", ["cello"], ["piano-izq"], "2."),
    "scherzo-reloj-v3": ("obras/2026-12-15-scherzo-del-reloj/scherzo-del-reloj-v3.ly", ["cello"], ["piano-izq"], "2."),
    "rondo-brillante": ("obras/2026-12-15-scherzo-del-reloj/referencias/referencia-rondo.ly", ["violin"], ["piano-izq"], "4"),
    "tarantela-en-mi": ("obras/2026-12-14-tarantela-en-mi/tarantela-en-mi.ly", ["violin"], ["piano-izq"], "4."),
    "humoresque-en-fa": ("obras/2026-12-14-humoresque-en-fa/humoresque-en-fa.ly", ["cello"], ["piano-izq"], "4"),
}


def config(x: str):
    if x in OBRAS:
        ly, mel, bajo, pulso = OBRAS[x]
        return RAIZ / ly, mel, bajo, pulso
    p = CORPUS.get(x) or PEDA.get(x)
    if p:
        return RAIZ / p["ly"], p["melodia"], p.get("bajo", ["piano-izq"]), p.get("pulso", "4")
    ly = Path(x)
    return ly, ["cello"], ["piano-izq"], "2."


class Nota:
    __slots__ = ("p", "c", "pos", "t", "midi", "dur")

    def __init__(self, p, c, pos, t, midi, dur):
        self.p, self.c, self.pos, self.t, self.midi, self.dur = p, c, pos, t, midi, dur

    @property
    def fin(self):
        return self.t + self.dur


def q(x):
    return int(round(x * Q))


class Pieza:
    def __init__(self, x: str, mel=None, bajo=None, pulso=None):
        ly, m, b, pu = config(x)
        self.id = x
        self.mel_p = mel or m
        self.bajo_p = bajo or b
        self.pulso = pe.unidad_pulso(pulso or pu)
        pe._eventos(ly)  # compila si hace falta
        tsv = carpeta_salida(ly.resolve()) / f"{ly.stem}.eventos.tsv"
        self.notas: list[Nota] = []
        self.din = defaultdict(list)
        self.inicio, self.largo = {}, {}
        vistos = set()
        anac = {}
        pend = []
        self.ligas = set()
        for linea in tsv.read_text(encoding="utf-8", errors="replace").splitlines():
            c = linea.split("\t")
            if len(c) < 9:
                continue
            comp, pos, lc, t = int(float(c[3])), float(c[4]), float(c[5]), float(c[6])
            if pos < -1e-9:
                # anacrusa (measurePosition negativa): va a un compás propio, comp - 1
                anac.setdefault(comp - 1, []).append(t)
                comp -= 1
                pos = None
            if c[8] in ("nota", "silencio", "multi") and pos is not None:
                self.inicio.setdefault(comp, round(t - pos, 6))
                self.largo.setdefault(comp, lc)
            if c[7] == "1":
                continue
            if c[8] == "nota":
                clave = (c[0], round(t, 6), int(c[9]))
                if clave in vistos:
                    continue
                vistos.add(clave)
                n = Nota(c[0], comp, pos, t, int(c[9]), float(c[13]))
                self.notas.append(n)
                if pos is None:
                    pend.append(n)
            elif c[8] == "liga":
                self.ligas.add((c[0], round(t, 6)))
            elif c[8] in ("dinamica", "cresc", "decresc"):
                self.din[comp].append(c[9] if len(c) > 9 else c[8])
        for k, ts in anac.items():
            if k not in self.inicio:
                self.inicio[k] = round(min(ts), 6)
                self.largo[k] = round(self.inicio[k + 1] - self.inicio[k], 6)
        for n in pend:
            n.pos = n.t - self.inicio[n.c]
        self.compases = sorted(self.inicio)
        self.pent = sorted({n.p for n in self.notas})
        por_c = defaultdict(lambda: defaultdict(list))
        for n in self.notas:
            por_c[n.c][n.p].append(n)
        self.por_c = por_c
        cand = list(self.mel_p)
        if any(p not in ("piano-der", "piano-izq") for p in self.mel_p) and "piano-der" in self.pent:
            cand.append("piano-der")
        self.cand = [p for p in cand if p in self.pent]
        self._portadores()

    # ----------------------------------------------------------------- líneas
    def tope(self, c, p, alta=True):
        """Línea monofónica de un pentagrama en un compás: [(pos, dur, midi)]."""
        ns = self.por_c[c].get(p, [])
        por_t = defaultdict(list)
        for n in ns:
            por_t[q(n.pos)].append(n)
        out = []
        fin_c = q(self.largo[c])
        for k in sorted(por_t):
            n = (max if alta else min)(por_t[k], key=lambda x: x.midi)
            out.append([k, min(q(n.dur), fin_c - k), n.midi])
        for a, b in zip(out, out[1:]):
            a[1] = min(a[1], b[0] - a[0])
        return [tuple(x) for x in out]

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
        for p in self.bajo_p:
            if self.por_c[c].get(p):
                return self.tope(c, p, alta=False)
        todos = [n for ns in self.por_c[c].values() for n in ns]
        if not todos:
            return []
        por_t = defaultdict(list)
        for n in todos:
            por_t[q(n.pos)].append(n.midi)
        return [(k, 0, min(v)) for k, v in sorted(por_t.items())]

    def pulsos(self, c):
        lc = self.largo[c]
        k = max(1, int(round(lc / self.pulso)))
        return [self.inicio[c] + i * lc / k for i in range(k)], lc / k

    def armonia(self, c, tr=0):
        """Clases de altura que suenan en cada pulso (tupla de frozensets)."""
        ts, dp = self.pulsos(c)
        ns = [n for ps in self.por_c[c].values() for n in ps]
        # notas tenidas desde el compás anterior
        prev = self.compases.index(c) - 1
        if prev >= 0:
            ns += [n for ps in self.por_c[self.compases[prev]].values() for n in ps if n.fin > self.inicio[c] + 1e-6]
        out = []
        for t in ts:
            s = frozenset((n.midi + tr) % 12 for n in ns if n.t < t + dp - 1e-6 and n.fin > t + 1e-6)
            out.append(s)
        return tuple(out)

    def textura(self, c):
        port = self.portador.get(c)
        out = []
        for p in sorted(self.por_c[c]):
            if p == port:
                continue
            cnt = Counter(q(n.pos) for n in self.por_c[c][p])
            out.append((p, tuple(sorted(cnt.items()))))
        return tuple(out)

    def dinamica(self, c):
        return tuple(sorted(set(self.din.get(c, []))))

    # ----------------------------------------------------------------- matriz
    def matriz(self):
        filas = []
        cs = self.compases
        medias = []
        for i, c in enumerate(cs):
            m = self.mel(c)
            med = statistics.mean(x[2] for x in m) if m else None
            if i == 0:
                filas.append(dict(c=c, M=1, m=0, B=1, A=1, R=0, T=1, D=1, P=1))
                medias.append(med)
                continue
            cp = cs[i - 1]
            mp = self.mel(cp)
            ritmo = tuple((a, b) for a, b, _ in m)
            ritmo_p = tuple((a, b) for a, b, _ in mp)
            M = int(tuple(x[2] for x in m) != tuple(x[2] for x in mp) or ritmo != ritmo_p) if m else 0
            mm = int(bool(m) and ritmo == ritmo_p)
            b, bp = self.bajo(c), self.bajo(cp)
            B = 0
            if b:
                if len({x[2] for x in b}) > 1:
                    B = 1
                elif bp and (b[0][2] % 12) != (bp[-1][2] % 12):
                    B = 1
            a, ap = self.armonia(c), self.armonia(cp)
            A = 0
            for s in a:
                ref = ap[-1] if ap else frozenset()
                if s and ref and len(s & ref) / len(s | ref) < 0.6:
                    A = 1
                    break
            if not A and len(a) > 1:
                A = int(any(x and y and len(x & y) / len(x | y) < 0.6 for x, y in zip(a, a[1:])))
            prevs = [x for x in medias[-4:] if x is not None]
            R = int(bool(med is not None and prevs and abs(med - statistics.mean(prevs)) >= 7))
            T = int(self.textura(c) != self.textura(cp))
            D = int(bool(self.dinamica(c)))
            P = int(self.portador.get(c) != self.portador.get(cp) and bool(m))
            filas.append(dict(c=c, M=M, m=mm, B=B, A=A, R=R, T=T, D=D, P=P))
            medias.append(med)
        return filas

    # ----------------------------------------------------------------- bloques
    def _clave_mel(self, c):
        m = self.mel(c)
        if not m:
            return None
        ritmo = tuple((a, b) for a, b, _ in m)
        alturas = tuple(x[2] for x in m)
        return ritmo, alturas

    def bloques(self, minimo=2):
        cs = self.compases
        claves = [self._clave_mel(c) for c in cs]
        n = len(cs)

        def igual(i, j):
            """¿El compás i repite el j? Devuelve el transporte o None."""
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
            for j in range(i):
                tr = None
                L = 0
                llenos = 0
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
            ch["registro"] = abs(tr) >= 7
            for kk, v in ch.items():
                capas[kk] += int(v)
            sin_cambio.append(tr == 0 and not any(v for kk, v in ch.items() if kk != "dinamica"))
        return dict(c=cs[i], fin=cs[i + L - 1], de=cs[j], L=L, tr=tr, capas=dict(capas), sin_cambio=sin_cambio,
                    inmediata=(cs[j] + L >= cs[i] - 1))

    # ----------------------------------------------------------------- frases y vocabulario
    def llegadas(self):
        """Compases donde la melodía llega: su última nota es larga (≥ 1/2 compás, empieza antes de la mitad y no
        se liga) o la sigue un silencio de ≥ 1/3 de compás al final del compás."""
        out = []
        for c in self.compases:
            p = self.portador.get(c)
            m = self.mel(c)
            if not m:
                continue
            lc = q(self.largo[c])
            pos, dur, midi = m[-1]
            ligada = any((p, round(self.inicio[c] + pos / Q, 6)) in self.ligas for p in [p])
            if ligada:
                continue
            fin = pos + dur
            if (dur >= lc / 2 and pos <= lc / 2) or (lc - fin >= lc / 3 - 1):
                out.append(c)
        # una llegada por frase: se funden las que distan < 2 compases
        res = []
        for c in out:
            if res and c - res[-1] < 2:
                res[-1] = c
            else:
                res.append(c)
        return res

    def frases(self):
        ll = self.llegadas()
        return [b - a for a, b in zip(ll, ll[1:])]

    def vocabulario(self, ventana=16):
        cs = self.compases
        rit = {c: tuple((a, b) for a, b, _ in self.mel(c)) for c in cs}
        tex = {c: self.textura(c) for c in cs}
        baj = {c: tuple(a for a, _, _ in self.bajo(c)) for c in cs}
        llenos = [c for c in cs if rit[c]]
        cnt = Counter(rit[c] for c in llenos)
        top2 = sum(v for _, v in cnt.most_common(2)) / len(llenos) if llenos else None

        def distintos(d):
            xs = []
            for i in range(0, max(1, len(cs) - ventana + 1), ventana // 2):
                w = cs[i:i + ventana]
                xs.append(len({d[c] for c in w}))
            return statistics.mean(xs)
        # la célula dominante (2 compases de ritmo) en toda la obra
        pares = Counter((rit[a], rit[b]) for a, b in zip(cs, cs[1:]) if rit[a] and rit[b])
        top_par = pares.most_common(1)[0][1] / max(1, len(cs) - 1) if pares else 0
        # secciones de 16 c. en que la figura dominante de la obra es la mayoritaria
        dom = cnt.most_common(1)[0][0] if cnt else None
        en = []
        for i in range(0, len(cs), ventana):
            w = [c for c in cs[i:i + ventana] if rit[c]]
            if w:
                en.append(sum(rit[c] == dom for c in w) / len(w) >= 0.3)
        return dict(ritmo_top2=round(top2, 3) if top2 is not None else None,
                    par_dominante=round(top_par, 3),
                    tramos_con_figura=round(sum(en) / len(en), 3) if en else None,
                    ritmos_16=round(distintos(rit), 2), texturas_16=round(distintos(tex), 2),
                    bajo_ritmos_16=round(distintos(baj), 2))

    def densidad(self, u=4, ventana=32, capas=True):
        """Máximo de veces que suena la misma unidad de u compases (sin solapar) dentro de una ventana."""
        cs = self.compases
        def clave(c):
            k = (self._clave_mel(c),)
            if capas:
                k += (tuple(m for _, _, m in self.bajo(c)), self.armonia(c), self.textura(c))
            return k
        ks = [clave(c) for c in cs]
        unidades = []
        for i in range(len(cs) - u + 1):
            if sum(ks[i + j][0] is not None for j in range(u)) < u // 2 + 1:
                unidades.append(None)
                continue
            unidades.append(tuple(ks[i:i + u]))
        mejor, donde = 0, None
        for w in range(0, max(1, len(cs) - ventana + 1)):
            por = defaultdict(list)
            for i in range(w, min(len(unidades), w + ventana - u + 1)):
                if unidades[i] is not None:
                    por[unidades[i]].append(i)
            for k, idx in por.items():
                n, ult = 0, -99
                for i in idx:
                    if i >= ult + u:
                        n += 1
                        ult = i
                if n > mejor:
                    mejor, donde = n, cs[idx[0]]
        return mejor, donde

    # ----------------------------------------------------------------- resumen
    def resumen(self):
        filas = self.matriz()
        bl = self.bloques()
        n = len(self.compases)
        tot = {k: sum(f[k] for f in filas) / n for k in "MmBATDRP"}
        # superficie quieta y estructura activa: mismo ritmo de melodía que el anterior y bajo o armonía que cambian
        quieta = [f for f in filas if f["m"]]
        tot["quieta_con_estructura"] = (sum(1 for f in quieta if f["B"] or f["A"]) / len(quieta)) if quieta else None
        tot["capas_por_compas"] = statistics.mean(f["B"] + f["A"] + f["T"] + f["D"] + f["P"] + f["R"] for f in filas)
        # tiradas: compases seguidos sin cambio de textura
        tir, cur = [], 1
        for f in filas[1:]:
            if f["T"]:
                tir.append(cur)
                cur = 1
            else:
                cur += 1
        tir.append(cur)
        tot["textura_tirada_mediana"] = statistics.median(tir)
        # bloques
        grandes = [b for b in bl if b["L"] >= 4]
        cubiertos = sum(b["L"] for b in bl)
        lit = [b for b in bl if b["tr"] == 0]
        sin = sum(sum(b["sin_cambio"]) for b in bl)
        # tirada más larga sin cambio
        mas_larga, cur = 0, 0
        for b in bl:
            cur = 0
            for x in b["sin_cambio"]:
                cur = cur + 1 if x else 0
                mas_larga = max(mas_larga, cur)
        # vueltas de un mismo origen (raíz)
        raiz = {}
        for b in bl:
            for k in range(b["L"]):
                o = b["de"] + k
                raiz[b["c"] + k] = raiz.get(o, o)
        vueltas = Counter()
        for b in bl:
            if b["L"] >= 4:
                vueltas[raiz.get(b["de"], b["de"])] += 1
        # vueltas internas (origen a menos de 40 compases) frente a las lejanas (da capo, estribillo)
        internas = [b for b in bl if b["c"] - b["de"] <= 40]
        sin_int = sum(sum(b["sin_cambio"]) for b in internas)
        mas_larga_int = 0
        for b in internas:
            cur = 0
            for x in b["sin_cambio"]:
                cur = cur + 1 if x else 0
                mas_larga_int = max(mas_larga_int, cur)
        # variadas: vueltas de ≥ 4 c. con alguna capa distinta
        def cambia(b):
            return any(v for k, v in b["capas"].items() if k != "dinamica") or b["tr"] != 0
        variadas = [b for b in grandes if cambia(b)]
        capa_cambia = Counter()
        for b in grandes:
            for k, v in b["capas"].items():
                if v:
                    capa_cambia[k] += 1
        fr = self.frases()
        frases = dict(n=len(fr), cuadradas=round(sum(g in (4, 8) for g in fr) / len(fr), 3) if fr else None,
                      impares=round(sum(g % 2 for g in fr) / len(fr), 3) if fr else None,
                      no_multiplo_4=round(sum(g % 4 != 0 for g in fr) / len(fr), 3) if fr else None,
                      distintas=len(set(fr)), largos=Counter(fr).most_common(6))
        d4, d4c = self.densidad(4, 32, True)
        m4, m4c = self.densidad(4, 32, False)
        d8, _ = self.densidad(8, 64, True)
        densidad = dict(u4_v32_capas=d4, desde=d4c, u4_v32_melodia=m4, u8_v64_capas=d8)
        return dict(
            id=self.id, compases=n, frases=frases, densidad=densidad, vocabulario=self.vocabulario(),
            actividad={k: round(v, 3) if isinstance(v, float) else v for k, v in tot.items()},
            repeticion=dict(
                cubierto=round(cubiertos / n, 3),
                literal=round(sum(b["L"] for b in lit) / n, 3),
                sin_cambio=round(sin / n, 3),
                sin_cambio_interno=round(sin_int / n, 3),
                tirada_sin_cambio=mas_larga,
                tirada_sin_cambio_interna=mas_larga_int,
                bloques_4=len(grandes),
                max_vueltas=max(vueltas.values()) if vueltas else 0,
                variadas=round(len(variadas) / len(grandes), 3) if grandes else None,
                capa_que_cambia={k: round(v / len(grandes), 3) for k, v in capa_cambia.items()} if grandes else {},
                longitudes=Counter(b["L"] for b in grandes).most_common(),
            ),
        )


def imprimir_matriz(p: Pieza, desde=None, hasta=None):
    filas = p.matriz()
    bl = {b["c"] + k: (b, k) for b in p.bloques() for k in range(b["L"])}
    print(f"# Matriz de capas: {p.id}  (1 = cambia frente al compás anterior)")
    print("c.   M m B A R T D P  portador     vuelta")
    for f in filas:
        c = f["c"]
        if (desde and c < desde) or (hasta and c > hasta):
            continue
        v = ""
        if c in bl:
            b, k = bl[c]
            tipo = "L" if b["tr"] == 0 else f"T{b['tr']:+d}"
            sc = "=" if b["sin_cambio"][k] else "~"
            v = f"{tipo} de c. {b['de'] + k} {sc}"
        marca = " ".join(str(f[k]) for k in "MmBARTDP")
        print(f"{c:<4} {marca}  {str(p.portador.get(c) or '-'):<12} {v}")


def imprimir_bloques(p: Pieza):
    print(f"# Vueltas (≥ 2 c.) de {p.id}: compases, origen, transporte, capas que cambian (compases)")
    for b in p.bloques():
        tipo = "L" if b["tr"] == 0 else f"T{b['tr']:+d}"
        caps = ", ".join(f"{k} {v}" for k, v in b["capas"].items() if v) or "ninguna"
        print(f"c. {b['c']}–{b['fin']} ({b['L']}) ← c. {b['de']}–{b['de'] + b['L'] - 1}  {tipo}  "
              f"sin cambio {sum(b['sin_cambio'])}/{b['L']}  capas: {caps}")


BANCO = {
    # maestros: scherzos, minuetos y rondós rápidos (con el andamio)
    "maestro": ["beethoven-op69-scherzo", "mendelssohn-scherzo-op16-2", "chaikovski-op37-8", "beethoven-op2-1-3",
                "beethoven-op18-4-3", "haydn-op76-3-3", "haydn-op76-2-3", "mozart-k387-2", "mozart-k421-3",
                "mozart-k331-menuetto", "haydn-hobxvi27-2", "beethoven-op49-2-2", "beethoven-patetica-rondo",
                "beethoven-op79-vivace", "mozart-alla-turca", "beethoven-op30-2-finale", "beethoven-op49-1-2",
                "beethoven-op129", "mozart-k545-3", "beethoven-op18-4-4", "beethoven-op18-4-2", "mozart-k478-3"],
    "menor": ["petzold-anh114", "petzold-anh115", "dussek-op46-6-2", "pleyel-rondo", "vanhal-op42-1", "kuhlau-op20-1-3",
              "clementi-op36-3", "burgmuller-op100-2", "burgmuller-op100-6", "burgmuller-op100-11", "burgmuller-op100-14",
              "streabbog-etoiles-1", "dussek-op46-4", "kuhlau-op20-1-1", "clementi-op36", "burgmuller-op100-9",
              "burgmuller-op100-17", "burgmuller-op100-18", "burgmuller-op100-12", "burgmuller-op100-15"],
    "nuestras": ["scherzo-reloj", "rondo-brillante", "tarantela-en-mi", "humoresque-en-fa"],
}


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd == "matriz":
        x = argv[1]
        d = h = None
        if "--desde" in argv:
            d = int(argv[argv.index("--desde") + 1])
        if "--hasta" in argv:
            h = int(argv[argv.index("--hasta") + 1])
        imprimir_matriz(Pieza(x), d, h)
    elif cmd == "bloques":
        imprimir_bloques(Pieza(argv[1]))
    elif cmd == "medir":
        for x in argv[1:]:
            print(json.dumps(Pieza(x).resumen(), ensure_ascii=False))
    elif cmd == "corpus":
        res = {}
        extra = [a for a in argv[1:]]
        for grupo, ids in BANCO.items():
            for x in ids + ([e for e in extra] if grupo == "nuestras" else []):
                try:
                    r = Pieza(x).resumen()
                except Exception as e:  # noqa: BLE001
                    print(f"{x}: {type(e).__name__} {e}", file=sys.stderr)
                    continue
                r["grupo"] = grupo
                res[x] = r
                print(x, json.dumps(r["repeticion"], ensure_ascii=False)[:200], file=sys.stderr)
        (AQUI / "datos").mkdir(exist_ok=True)
        (AQUI / "datos" / "capas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Núcleo del modelo de superficie: carga de un .ly, acordes estimados, tonos locales y los rasgos
melódicos. Copia congelada (14-12-2026) del código del estudio
(docs/investigacion/discriminador-superficie/comun.py y rasgos.py), para que la herramienta no dependa de
docs/ y para que el modelo congelado se mida siempre igual. No lo cambies sin volver a congelar el modelo
(docs/investigacion/discriminador-superficie/congelar.py) y comprobar herramientas/pruebas/test_superficie.py.

Tiempos en redondas, como en el resto de herramientas.
"""
from __future__ import annotations

import bisect
import math
import statistics
import zlib
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from herramientas.perfil_estilo import EPS, N, _linea, unidad_pulso  # noqa: F401

# --------------------------------------------------------------------------- nombres

LETRAS = ["C", "D", "E", "F", "G", "A", "B"]
PC_LETRA = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
MAYOR = [0, 2, 4, 5, 7, 9, 11]
MENOR = [0, 2, 3, 5, 7, 8, 10]
TONICA_LETRA = {0: ("C", 0), 1: ("D", -1), 2: ("D", 0), 3: ("E", -1), 4: ("E", 0), 5: ("F", 0),
                6: ("F", 1), 7: ("G", 0), 8: ("A", -1), 9: ("A", 0), 10: ("B", -1), 11: ("B", 0)}
TONICA_LETRA_MENOR = {0: ("C", 0), 1: ("C", 1), 2: ("D", 0), 3: ("E", -1), 4: ("E", 0), 5: ("F", 0),
                      6: ("F", 1), 7: ("G", 0), 8: ("G", 1), 9: ("A", 0), 10: ("B", -1), 11: ("B", 0)}


def ortografia(tonica: int, mayor: bool) -> dict[int, str]:
    """Nombre de cada clase de altura en la tonalidad: diatónicas por la escala; cromáticas como
    alteración ascendente del grado inferior (♯1, ♯2, ♯4, ♯5 en mayor; ♯3 = no, ♯4, ♯6, ♯7 en menor)
    o descendente del superior (♭3, ♭6, ♭7 en mayor; ♭2, ♭5 en menor)."""
    letra0, alt0 = (TONICA_LETRA if mayor else TONICA_LETRA_MENOR)[tonica]
    i0 = LETRAS.index(letra0)
    escala = MAYOR if mayor else MENOR
    nombres: dict[int, str] = {}
    diat = []
    for g, iv in enumerate(escala):
        letra = LETRAS[(i0 + g) % 7]
        pc = (tonica + iv) % 12
        alt = (pc - PC_LETRA[letra] + 6) % 12 - 6
        nombres[pc] = letra + ("#" * alt if alt > 0 else "b" * -alt)
        diat.append((g, letra, alt, pc))
    subir = {0, 1, 3, 4} if mayor else {0, 2, 3, 5, 6}
    for pc in range(12):
        if pc in nombres:
            continue
        # grado inferior y superior
        inf = next((d for d in diat if (pc - d[3]) % 12 == 1), None)
        sup = next((d for d in diat if (d[3] - pc) % 12 == 1), None)
        if inf is not None and (inf[0] in subir or sup is None):
            letra, alt = inf[1], inf[2] + 1
        else:
            letra, alt = sup[1], sup[2] - 1
        nombres[pc] = letra + ("#" * alt if alt > 0 else "b" * -alt)
    return nombres


def nombre_nota(midi: int, orto: dict[int, str]) -> str:
    nombre = orto[midi % 12]
    # la octava sigue a la letra (B#3 = C4; Cb4 = B3)
    letra_pc = PC_LETRA[nombre[0]]
    alt = nombre.count("#") - nombre.count("b")
    octava = (midi - letra_pc - alt) // 12 - 1
    return f"{nombre}{octava}"


# --------------------------------------------------------------------------- acordes

CALIDADES = {           # intervalos sobre la fundamental, sufijo, penalización (preferir tríadas)
    "": ((0, 4, 7), 0.0),
    "m": ((0, 3, 7), 0.0),
    "dim": ((0, 3, 6), 0.08),
    "7": ((0, 4, 7, 10), 0.06),
    "m7": ((0, 3, 7, 10), 0.16),
    "m7b5": ((0, 3, 6, 10), 0.12),
    "dim7": ((0, 3, 6, 9), 0.06),
    "maj7": ((0, 4, 7, 11), 0.22),
    "aug": ((0, 4, 8), 0.20),
}


@dataclass
class Acorde:
    t: float
    fin: float
    raiz: int
    calidad: str
    bajo: int | None        # clase de altura del bajo

    @property
    def pcs(self) -> set[int]:
        return {(self.raiz + i) % 12 for i in CALIDADES[self.calidad][0]}


def _puntua(pesos: list[float], bajo: int | None, raiz: int, calidad: str) -> float:
    ivs, pen = CALIDADES[calidad]
    pcs = {(raiz + i) % 12 for i in ivs}
    tot = sum(pesos) or 1.0
    dentro = sum(pesos[p] for p in pcs)
    fuera = tot - dentro
    # cuántas notas del acorde suenan de verdad (una tríada sin 3.ª no es una tríada)
    presentes = sum(1 for p in pcs if pesos[p] > 0.05 * tot)
    s = (dentro - 0.8 * fuera) / tot - pen + 0.04 * presentes
    if bajo is not None:
        if bajo == raiz:
            s += 0.12
        elif bajo in pcs:
            s += 0.03
        else:
            s -= 0.10
    if pesos[(raiz + ivs[1]) % 12] < 0.03 * tot:     # sin la 3.ª: dudoso
        s -= 0.08 if len(ivs) == 3 else 0.18
    return s


def mejor_acorde(pesos: list[float], bajo: int | None, previo: tuple[int, str] | None = None,
                 escala: set[int] | None = None) -> tuple[int, str, float]:
    mejor = (0, "", -9.0)
    for r in range(12):
        for q in CALIDADES:
            s = _puntua(pesos, bajo, r, q)
            if escala and all((r + i) % 12 in escala for i in CALIDADES[q][0]):
                s += 0.06          # diatónico en el tono principal (en menor, la natural y la armónica)
            if previo and (r, q) == previo:
                s += 0.08          # inercia: el acorde anterior sigue si casi explica igual
            if s > mejor[2]:
                mejor = (r, q, s)
    return mejor


# --------------------------------------------------------------------------- pieza

@dataclass
class Pieza:
    id: str
    mel: list[N]
    bajo: list[N]
    armonia: list[N]            # todas las notas salvo las de la línea melódica
    inicio: dict[int, float]
    largo: dict[int, float]
    tonica: int
    mayor: bool
    u: float
    meta: dict = field(default_factory=dict)

    def __post_init__(self):
        self.compases = sorted(c for c in self.inicio if self.largo.get(c, 0) > 0)
        largos = Counter(round(self.largo[c], 5) for c in self.compases)
        self.L = largos.most_common(1)[0][0] if largos else 1.0
        self._ini = [self.inicio[c] for c in self.compases]

    def compas_de(self, t: float) -> int:
        i = bisect.bisect_right(self._ini, t + EPS) - 1
        return self.compases[max(0, i)]

    def pos(self, t: float) -> float:
        """Posición en el compás, en pulsos desde 0."""
        c = self.compas_de(t)
        return (t - self.inicio[c]) / self.u

    def fragmento(self, a: int, b: int, nuevo_id: str | None = None, con_anacrusa: bool = True) -> "Pieza":
        """Compases a..b (incluidos). Si `a` es el primero y hay anacrusa, la incluye."""
        t0 = self.inicio[a]
        if con_anacrusa and a == self.compases[0]:
            t0 = min([t0] + [n.t for n in self.mel + self.armonia if n.t < t0 - EPS])
        sig = [c for c in self.compases if c > b]
        t1 = self.inicio[sig[0]] if sig else max(n.fin for n in self.mel + self.armonia)

        def corta(ns):
            return [N(n.t, min(n.dur, t1 - n.t), n.midi, n.pent) for n in ns if t0 - EPS <= n.t < t1 - EPS]
        cs = [c for c in self.compases if a <= c <= b]
        return Pieza(nuevo_id or f"{self.id}@{a}-{b}", corta(self.mel), corta(self.bajo), corta(self.armonia),
                     {c: self.inicio[c] for c in cs}, {c: self.largo[c] for c in cs}, self.tonica, self.mayor,
                     self.u, dict(self.meta, compases=(a, b), t0=t0, t1=t1))

    @property
    def t0(self) -> float:
        return self.meta.get("t0", min((n.t for n in self.mel + self.armonia), default=0.0))

    @property
    def t1(self) -> float:
        return self.meta.get("t1", max((n.fin for n in self.mel + self.armonia), default=0.0))


def _eventos(ly: Path, pentagramas: list[str], carpeta: Path | None = None):
    from herramientas.esquemas import _eventos as ev_esquemas
    if carpeta is None:
        return ev_esquemas(ly, pentagramas)
    from herramientas.analizar import leer_eventos
    from herramientas.compilar import compilar
    tsv = carpeta / f"{ly.stem}.eventos.tsv"
    if tsv.exists() and tsv.stat().st_mtime >= ly.stat().st_mtime:
        return leer_eventos(tsv)
    res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
    if not res.ok or res.eventos is None:
        raise SystemExit(f"No compila: {ly}\n" + "\n".join(str(m) for m in getattr(res, "mensajes", [])[:10]))
    return leer_eventos(res.eventos)


def cargar(ly: Path, ton_txt: str, pulso: str, melodia: list[str], bajo: list[str], id_: str | None = None,
           carpeta: Path | None = None, meta: dict | None = None) -> Pieza:
    from herramientas.analizar import construir_partes
    from herramientas.cifrados import tonalidad
    from herramientas.perfil_estilo import _notas_con_ligaduras
    eventos = _eventos(ly, list(melodia) + list(bajo), carpeta)
    notas = _notas_con_ligaduras(eventos, construir_partes(eventos))
    # el inicio de cada compás, por mayoría de sus notas y silencios: la marca de tempo de una
    # anacrusa (\partial) lleva pos = 0 y daría un inicio falso del compás 1
    from collections import Counter
    votos: dict[int, Counter] = {}
    inicio, largo = {}, {}
    for e in eventos:
        largo.setdefault(e.compas, e.long_compas)
        if e.tipo in ("nota", "silencio") and not getattr(e, "gracia", False):
            votos.setdefault(e.compas, Counter())[round(e.t - e.pos, 5)] += 1
    for e in eventos:
        if e.compas in votos:
            inicio[e.compas] = votos[e.compas].most_common(1)[0][0]
        else:
            inicio.setdefault(e.compas, e.t - e.pos)
    nombres = list(notas)
    mel_p = [x for x in melodia if x in notas] or nombres[:1]
    baj_p = [x for x in bajo if x in notas] or nombres[-1:]
    mel = _linea([n for k in mel_p for n in notas[k]], alta=True)
    baj = _linea([n for k in baj_p for n in notas[k]], alta=False)
    claves_mel = {(round(n.t, 5), n.midi, n.pent) for n in mel}
    armonia = [n for ns in notas.values() for n in ns if (round(n.t, 5), n.midi, n.pent) not in claves_mel]
    ton = tonalidad(ton_txt)
    return Pieza(id_ or ly.stem, mel, baj, armonia, inicio, largo, ton.tonica, ton.mayor, unidad_pulso(pulso),
                 dict(meta or {}, ly=str(ly), tonalidad=ton_txt, melodia=mel_p, bajo_p=baj_p))


# --------------------------------------------------------------------------- análisis armónico

def ventanas(p: Pieza) -> list[tuple[float, float]]:
    """Una ventana por pulso (en compases de un solo pulso, por compás)."""
    res = []
    for c in p.compases:
        ini, lar = p.inicio[c], p.largo[c]
        w = p.u if lar > p.u + EPS else lar
        n = max(1, round(lar / w))
        for k in range(n):
            res.append((ini + k * w, ini + (k + 1) * w))
    # anacrusa
    t0 = p.t0
    if res and t0 < res[0][0] - EPS:
        res.insert(0, (t0, res[0][0]))
    return res


def _pesos(ns, ts, dmax, bajo, bt, a, b):
    pesos = [0.0] * 12
    i = bisect.bisect_left(ts, a - dmax - EPS)
    j = bisect.bisect_left(ts, b - EPS)
    for n in ns[i:j]:
        sol = min(n.fin, b) - max(n.t, a)
        if sol > EPS:
            # lo que se ataca en la ventana pesa más que lo que viene sonando
            pesos[n.midi % 12] += sol * (1.0 if n.t >= a - EPS else 0.6)
    # bajo: el que suena al principio de la ventana o el más grave atacado en su 1.ª mitad
    k = bisect.bisect_right(bt, a + EPS) - 1
    bj = None
    if k >= 0 and bajo[k].fin > a + EPS:
        bj = bajo[k].midi
    cand = [n.midi for n in bajo[bisect.bisect_left(bt, a - EPS):bisect.bisect_left(bt, a + (b - a) / 2 - EPS)]]
    if cand and (bj is None or min(cand) < bj):
        bj = min(cand)
    if bj is not None:
        pesos[bj % 12] += 0.5 * (b - a)
    return pesos, (None if bj is None else bj % 12)


def _divisiones(p: Pieza, a: float, b: float) -> list[tuple[float, float]]:
    """Cómo se parte una ventana: el compás en mitades (si tiene 4 pulsos o más, pares) o en pulsos;
    la mitad, en pulsos."""
    n = round((b - a) / p.u)
    if n <= 1:
        return []
    if n >= 4 and n % 2 == 0:
        m = a + (b - a) / 2
        return [(a, m), (m, b)]
    return [(a + k * p.u, a + (k + 1) * p.u) for k in range(n)]


UMBRAL_PARTIR = 0.10


def acordes(p: Pieza, notas: list[N] | None = None, bajo: list[N] | None = None) -> list[Acorde]:
    """Acorde por compás, partido en mitades o pulsos solo si así se explica claramente mejor
    (UMBRAL_PARTIR), con inercia; se unen los acordes seguidos iguales."""
    notas = p.armonia if notas is None else notas
    bajo = p.bajo if bajo is None else bajo
    ns = sorted(notas, key=lambda n: n.t)
    ts = [n.t for n in ns]
    dmax = max((n.dur for n in ns), default=0.0)
    bt = [n.t for n in bajo]
    res: list[Acorde] = []
    estado = {"previo": None}
    escala = {(p.tonica + i) % 12 for i in (MAYOR if p.mayor else MENOR)}
    if not p.mayor:
        escala |= {(p.tonica + 11) % 12, (p.tonica + 9) % 12}

    def resolver(a, b) -> list[tuple[float, float, int, str, int | None, float]]:
        pesos, bpc = _pesos(ns, ts, dmax, bajo, bt, a, b)
        if sum(pesos) < EPS:
            return [(a, b, -1, "", None, 0.0)]
        r, q, s = mejor_acorde(pesos, bpc, estado["previo"], escala)
        subs = _divisiones(p, a, b)
        if subs:
            guardado = estado["previo"]
            partes = []
            for x, y in subs:
                partes += resolver(x, y)
            validas = [z for z in partes if z[2] >= 0]
            if validas:
                media = sum(z[5] * (z[1] - z[0]) for z in validas) / sum(z[1] - z[0] for z in validas)
                distintas = len({(z[2], z[3]) for z in validas}) > 1
                if distintas and media - s > UMBRAL_PARTIR:
                    return partes
            estado["previo"] = guardado
        estado["previo"] = (r, q)
        return [(a, b, r, q, bpc, s)]

    vs = []
    for c in p.compases:
        vs.append((p.inicio[c], p.inicio[c] + p.largo[c]))
    t0 = p.t0
    if vs and t0 < vs[0][0] - EPS:
        vs.insert(0, (t0, vs[0][0]))
    for a, b in vs:
        for x, y, r, q, bpc, _ in resolver(a, b):
            if r < 0:
                if res:
                    res[-1].fin = y
                continue
            if res and (res[-1].raiz, res[-1].calidad) == (r, q) and abs(res[-1].fin - x) < EPS:
                res[-1].fin = y
            else:
                res.append(Acorde(x, y, r, q, bpc))
    return res


def acorde_en(acs: list[Acorde], t: float) -> Acorde | None:
    ts = [a.t for a in acs]
    i = bisect.bisect_right(ts, t + EPS) - 1
    return acs[i] if i >= 0 else None


def nombre_acorde(a: Acorde, orto: dict[int, str]) -> str:
    s = orto[a.raiz] + a.calidad
    if a.bajo is not None and a.bajo != a.raiz and a.bajo in a.pcs:
        s += "/" + orto[a.bajo]
    return s


# --------------------------------------------------------------------------- utilidades

def primer_compas_con_melodia(p: Pieza) -> int:
    if not p.mel:
        return p.compases[0]
    return p.compas_de(p.mel[0].t)


def compases_fragmento(L: float) -> int:
    """Longitud del fragmento según el compás: unos 14–16 compases de 4/4."""
    if L >= 1.5 - EPS:
        return 12
    if L >= 0.75 - EPS:
        return 16
    if L >= 0.5 - EPS:
        return 24
    return 32


def fin_de_frase(p: Pieza, c_fin: int, holgura: int = 4) -> int:
    """El primer compás desde c_fin (hasta c_fin + holgura) en que la melodía cierra: silencio ≥ ½ pulso
    o nota ≥ 2 pulsos que acaba el compás (o pasa al siguiente)."""
    for c in range(c_fin, c_fin + holgura + 1):
        if c not in p.inicio:
            break
        fin = p.inicio[c] + p.largo[c]
        en = [n for n in p.mel if p.inicio[c] - EPS <= n.t < fin - EPS]
        if not en:
            return c
        ult = en[-1]
        sig = next((n for n in p.mel if n.t > ult.t + EPS), None)
        if ult.dur >= 2 * p.u - EPS or sig is None or sig.t - ult.fin >= p.u / 2 - EPS:
            return c
    return c_fin


# --------------------------------------------------------------------------- tonos locales

def claves_locales(f: Pieza, acs: list[Acorde]) -> dict[int, tuple[int, bool]]:
    """Tono de cada compás (Krumhansl-Kessler sobre la armonía y el bajo de 3 compases), entre los
    tonos vecinos del principal. Se calcula en el original y se aplica al pastiche."""
    from herramientas.esquemas import _kk, vecinas
    hist = {c: [0.0] * 12 for c in f.compases}
    for n in f.armonia + f.bajo:
        c = f.compas_de(n.t)
        if c in hist:
            hist[c][n.midi % 12] += n.dur
    cand = vecinas(f.tonica, f.mayor)
    res = {}
    cs = f.compases
    for i, c in enumerate(cs):
        ps = [sum(hist[cs[j]][k] for j in range(max(0, i - 1), min(len(cs), i + 2))) for k in range(12)]
        if sum(ps) == 0:
            res[c] = (f.tonica, f.mayor)
        else:
            res[c] = max(cand, key=lambda k: _kk(ps, k) + (0.02 if k == (f.tonica, f.mayor) else 0))
    return res


# --------------------------------------------------------------------------- utilidades de rasgos

def entropia(cuentas: Counter) -> float:
    tot = sum(cuentas.values())
    if not tot:
        return 0.0
    return -sum(v / tot * math.log2(v / tot) for v in cuentas.values() if v)


def lz76(seq: list) -> int:
    """Complejidad de Lempel-Ziv (1976): número de frases nuevas al recorrer la secuencia."""
    n = len(seq)
    if n == 0:
        return 0
    i, c = 0, 0
    while i < n:
        k = 1
        # la frase más larga que empieza en i y ya apareció antes (puede solapar)
        while i + k <= n and _aparece(seq, i, k):
            k += 1
        c += 1
        i += k
    return c


def _aparece(seq, i, k) -> bool:
    sub = seq[i:i + k]
    for j in range(0, i):
        if seq[j:j + k] == sub:
            return True
    return False


def spearman(xs, ys) -> float:
    from herramientas.expectativa import spearman as sp
    if len(xs) < 3:
        return 0.0
    v = sp(xs, ys)
    return 0.0 if v is None or (isinstance(v, float) and math.isnan(v)) else v


def corr(xs, ys) -> float:
    if len(xs) < 3:
        return 0.0
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx < 1e-9 or sy < 1e-9:
        return 0.0
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)


def clase_ioi(r: float) -> int:
    if r <= 0:
        return 0
    return max(-3, min(3, round(math.log2(r) * 2)))


# --------------------------------------------------------------------------- rasgos

def rasgos(f: Pieza, acs: list[Acorde], claves: dict[int, tuple[int, bool]]) -> dict:
    mel = [n for n in f.mel]
    u, L = f.u, f.L
    n_comp = max(1, len(f.compases))
    beats_tot = sum(f.largo[c] for c in f.compases) / u
    r: dict[str, float] = {}
    if len(mel) < 8:
        return {}
    acs_t = [a.t for a in acs]

    def acorde(t):
        i = bisect.bisect_right(acs_t, t + EPS) - 1
        return acs[i] if i >= 0 else (acs[0] if acs else None)

    def metrica(t):
        c = f.compas_de(t)
        pos = (t - f.inicio[c]) / u
        if pos < -EPS:          # anacrusa
            pos = (t - (f.inicio[c] - L)) / u
        if abs(pos) < 1e-4 or abs(pos - L / u) < 1e-4:
            return "fuerte"
        if abs(pos - round(pos)) < 1e-4:
            return "pulso"
        return "debil"

    # frases: silencio ≥ ½ pulso o nota ≥ 2 pulsos
    frase = []
    k = 0
    for i, n in enumerate(mel):
        frase.append(k)
        if i + 1 < len(mel):
            sig = mel[i + 1]
            if sig.t - n.fin >= u / 2 - EPS or n.dur >= 2 * u - EPS:
                k += 1
    misma = [i + 1 < len(mel) and frase[i] == frase[i + 1] for i in range(len(mel))]   # i → i+1 en la frase
    met = [metrica(n.t) for n in mel]
    acento = [m in ("fuerte", "pulso") for m in met]

    # ---- notas del acorde y adornos
    tipo = []
    for i, n in enumerate(mel):
        ac = acorde(n.t)
        if ac is None or n.midi % 12 in ac.pcs:
            tipo.append("ct")
            continue
        a = n.midi - mel[i - 1].midi if i > 0 and misma[i - 1] else None
        b = mel[i + 1].midi - n.midi if misma[i] else None
        paso_a = a is not None and 1 <= abs(a) <= 2
        paso_b = b is not None and 1 <= abs(b) <= 2
        if acento[i] and a == 0 and b is not None and -2 <= b <= -1:
            tipo.append("retardo")
        elif acento[i] and paso_b:
            tipo.append("apoyatura" if not paso_a or (a is not None and b is not None and (a > 0) != (b > 0))
                        else "paso_acentuada")
        elif paso_a and paso_b and (a > 0) == (b > 0):
            tipo.append("paso")
        elif paso_a and paso_b:
            tipo.append("bordadura")
        elif paso_a and b is not None and abs(b) >= 3 and (a > 0) != (b > 0):
            tipo.append("escapada")
        elif b == 0 and i + 1 < len(mel) and (acorde(mel[i + 1].t) is not ac):
            tipo.append("anticipacion")
        else:
            tipo.append("otra")
    durs = [n.dur for n in mel]
    dtot = sum(durs)
    nn = len(mel)
    ct = [t == "ct" for t in tipo]
    r["ct_dur"] = sum(d for d, c in zip(durs, ct) if c) / dtot
    r["ct_notas"] = sum(ct) / nn
    ac_idx = [i for i in range(nn) if acento[i]]
    deb_idx = [i for i in range(nn) if not acento[i]]
    r["ct_en_tiempo"] = sum(ct[i] for i in ac_idx) / max(1, len(ac_idx))
    r["ct_fuera_tiempo"] = sum(ct[i] for i in deb_idx) / max(1, len(deb_idx))
    fue = [i for i in range(nn) if met[i] == "fuerte"]
    r["ct_en_parte_fuerte"] = sum(ct[i] for i in fue) / max(1, len(fue))
    for t in ("paso", "bordadura", "apoyatura", "retardo", "paso_acentuada", "escapada", "anticipacion", "otra"):
        r[f"nct_{t}"] = tipo.count(t) / nn
    r["disonancia_acentuada_por_compas"] = sum(tipo[i] in ("apoyatura", "retardo", "paso_acentuada") for i in ac_idx) / n_comp
    r["nct_acentuadas_frac"] = sum(1 for i in ac_idx if not ct[i]) / max(1, sum(1 for t in tipo if t != "ct"))
    # arpegio: tres o más notas seguidas del mismo acorde por saltos de 3.ª o más
    arp = 0
    for i in range(nn - 2):
        if misma[i] and misma[i + 1] and ct[i] and ct[i + 1] and ct[i + 2]:
            a1 = mel[i + 1].midi - mel[i].midi
            a2 = mel[i + 2].midi - mel[i + 1].midi
            if 3 <= abs(a1) <= 9 and 3 <= abs(a2) <= 9 and (a1 > 0) == (a2 > 0):
                arp += 1
    r["arpegio_frac"] = arp / nn

    # ---- intervalos y contorno
    ints = [mel[i + 1].midi - mel[i].midi for i in range(nn - 1) if misma[i]]
    absi = [abs(x) for x in ints]
    ni = max(1, len(ints))
    r["grados_conjuntos"] = sum(1 for x in absi if 1 <= x <= 2) / ni
    r["repeticion_nota"] = sum(1 for x in absi if x == 0) / ni
    r["saltos"] = sum(1 for x in absi if x >= 3) / ni
    r["saltos_grandes"] = sum(1 for x in absi if x >= 5) / ni
    r["intervalo_medio"] = statistics.mean(absi) if absi else 0.0
    r["entropia_intervalos"] = entropia(Counter(max(-12, min(12, x)) for x in ints))
    # recuperación del salto: tras ≥ 5 semitonos, el siguiente va en sentido contrario
    rec, tot = 0, 0
    for i in range(nn - 2):
        if misma[i] and misma[i + 1]:
            a = mel[i + 1].midi - mel[i].midi
            if abs(a) >= 5:
                tot += 1
                b = mel[i + 2].midi - mel[i + 1].midi
                rec += (b != 0 and (b > 0) != (a > 0))
    r["recuperacion_salto"] = rec / tot if tot else 0.5
    # cambios de dirección por nota
    dirs = [1 if x > 0 else -1 for x in ints if x != 0]
    r["cambios_direccion"] = sum(1 for a, b in zip(dirs, dirs[1:]) if a != b) / max(1, len(dirs) - 1)
    alturas = [n.midi for n in mel]
    r["ambito"] = max(alturas) - min(alturas)
    # frases
    grupos = defaultdict(list)
    for i, k in enumerate(frase):
        grupos[k].append(i)
    arcos, cimas_centro, pos_cima, estables, largas_fin, fr_dur = [], [], [], [], [], []
    for k, idx in grupos.items():
        if len(idx) < 5:
            continue
        t0, t1 = mel[idx[0]].t, mel[idx[-1]].fin
        span = max(t1 - t0, EPS)
        xs = [(mel[i].t + mel[i].dur / 2 - t0) / span for i in idx]
        ys = [mel[i].midi for i in idx]
        arcos.append(corr(ys, [-(x - 0.5) ** 2 for x in xs]))
        im = max(idx, key=lambda i: (mel[i].midi, -mel[i].t))
        pc = (mel[im].t - t0) / span
        pos_cima.append(pc)
        cimas_centro.append(1.0 if 0.4 <= pc <= 0.8 else 0.0)
        ult = mel[idx[-1]]
        clv = claves.get(f.compas_de(ult.t), (f.tonica, f.mayor))
        grado = (ult.midi - clv[0]) % 12
        est = grado in (0, 7, 4 if clv[1] else 3)
        larga = ult.dur >= u - EPS
        estables.append(1.0 if (est and larga) else 0.0)
        largas_fin.append(ult.dur / u)
        fr_dur.append(span / u)
    r["arco_frase"] = statistics.mean(arcos) if arcos else 0.0
    r["cima_en_centro"] = statistics.mean(cimas_centro) if cimas_centro else 0.0
    r["posicion_cima_frase"] = statistics.mean(pos_cima) if pos_cima else 0.5
    r["final_estable_largo"] = statistics.mean(estables) if estables else 0.0
    r["final_duracion"] = statistics.mean(largas_fin) if largas_fin else 0.0
    r["frase_pulsos"] = statistics.mean(fr_dur) if fr_dur else 0.0
    r["frases_por_compas"] = len(grupos) / n_comp
    # cima global
    tg0, tg1 = f.t0, f.t1
    im = max(range(nn), key=lambda i: (mel[i].midi, -mel[i].t))
    r["posicion_cima_global"] = (mel[im].t - tg0) / max(EPS, tg1 - tg0)
    r["cima_repetida"] = sum(1 for n in mel if n.midi == mel[im].midi) / nn
    # notas largas como metas: notas ≥ 2× la duración mediana
    med = statistics.median(durs)
    largas = [i for i in range(nn) if durs[i] >= 2 * med - EPS and durs[i] >= u / 2 - EPS]
    r["largas_frac"] = len(largas) / nn
    if largas:
        r["largas_acorde"] = sum(ct[i] for i in largas) / len(largas)
        r["largas_en_tiempo"] = sum(acento[i] for i in largas) / len(largas)
        lleg = [i for i in largas if i > 0 and misma[i - 1]]
        r["largas_por_grado"] = sum(1 for i in lleg if 1 <= abs(mel[i].midi - mel[i - 1].midi) <= 2) / max(1, len(lleg))
    else:
        r["largas_acorde"] = r["largas_en_tiempo"] = r["largas_por_grado"] = 0.0
    # ¿la nota larga es más aguda que su entorno? (meta = punto de llegada)
    alt_l = [mel[i].midi - statistics.mean(alturas) for i in largas]
    r["largas_altura_rel"] = statistics.mean(alt_l) / 12 if alt_l else 0.0

    # ---- grados
    grados = []
    for n in mel:
        clv = claves.get(f.compas_de(n.t), (f.tonica, f.mayor))
        grados.append((n.midi - clv[0]) % 12)
    r["entropia_grados"] = entropia(Counter(grados))
    escala = set(MAYOR)
    r["cromatismo"] = sum(1 for g, n in zip(grados, mel)
                          if g not in (MAYOR if claves.get(f.compas_de(n.t), (0, True))[1] else MENOR + [11, 9])) / nn

    # ---- ritmo
    q = [round(d / u * 12) for d in durs]           # duración en doceavos de pulso
    r["entropia_duraciones"] = entropia(Counter(q))
    r["notas_por_pulso"] = nn / max(1, beats_tot)
    iois = [mel[i + 1].t - mel[i].t for i in range(nn - 1)]
    pv = [abs(a - b) / ((a + b) / 2) for a, b in zip(iois, iois[1:]) if a + b > 0]
    r["npvi"] = 100 * statistics.mean(pv) if pv else 0.0
    sinc = 0
    for i, n in enumerate(mel):
        c = f.compas_de(n.t)
        pos = (n.t - f.inicio[c]) / u
        sig_pulso = math.floor(pos + 1e-6) + 1
        if met[i] == "debil" and pos + n.dur / u > sig_pulso + 1e-6:
            sinc += 1
        elif met[i] == "pulso" and n.t + n.dur > f.inicio[c] + f.largo[c] + EPS:
            sinc += 1
    r["sincopas_por_compas"] = sinc / n_comp
    r["puntillo_frac"] = sum(1 for a, b in zip(iois, iois[1:]) if b > 0 and abs(a / b - 3) < 0.05) / max(1, len(iois) - 1)
    r["rho_duracion_altura"] = spearman(durs, alturas)
    # ritmo–contorno: ¿el salto cae en nota larga?
    r["rho_salto_duracion"] = spearman([abs(mel[i].midi - mel[i - 1].midi) for i in range(1, nn)], durs[1:])
    # variedad rítmica por compás: patrones de ataque distintos
    patrones = []
    for c in f.compases:
        ini = f.inicio[c]
        pat = tuple(round((n.t - ini) / u * 12) for n in mel if ini - EPS <= n.t < ini + f.largo[c] - EPS)
        if pat:
            patrones.append(pat)
    r["ritmo_compases_distintos"] = len(set(patrones)) / max(1, len(patrones))
    cp = Counter(patrones)
    r["ritmo_compas_repetido"] = sum(v for v in cp.values() if v > 1) / max(1, len(patrones))

    # ---- repetición y compresibilidad
    sims = []
    for i in range(1, nn):
        a = max(-12, min(12, mel[i].midi - mel[i - 1].midi))
        rr = clase_ioi(iois[i - 1] / iois[i - 2]) if i >= 2 and iois[i - 2] > 0 else 0
        sims.append((a, rr))
    if len(sims) > 4:
        c76 = lz76(sims)
        n_s = len(sims)
        r["lz_complejidad"] = c76 * math.log2(n_s) / n_s
        raw = ",".join(f"{a}:{b}" for a, b in sims).encode()
        r["zlib_razon"] = len(zlib.compress(raw, 9)) / len(raw)
        cont = [(1 if a > 0 else -1 if a < 0 else 0, b) for a, b in sims]
        r["lz_contorno"] = lz76(cont) * math.log2(n_s) / n_s
    else:
        r["lz_complejidad"] = r["zlib_razon"] = r["lz_contorno"] = 0.0
    # m-types de 4 notas: exacto y variado (contorno + ritmo)
    w = 3
    exact = [tuple(sims[i:i + w]) for i in range(len(sims) - w + 1)]
    ce = Counter(exact)
    r["motivo_literal"] = sum(1 for x in exact if ce[x] > 1) / max(1, len(exact))
    var = [tuple((1 if a > 0 else -1 if a < 0 else 0, b) for a, b in x) for x in exact]
    cv = Counter(var)
    r["motivo_variado"] = sum(1 for x, y in zip(exact, var) if cv[y] > 1 and ce[x] == 1) / max(1, len(exact))
    # autosimilitud por compases: secuencia de intervalos del compás igual a la de otro compás (transporte)
    perf = []
    for c in f.compases:
        ini = f.inicio[c]
        ns = [n for n in mel if ini - EPS <= n.t < ini + f.largo[c] - EPS]
        perf.append(tuple((ns[j + 1].midi - ns[j].midi, round((ns[j].t - ini) / u * 12)) for j in range(len(ns) - 1)))
    cpf = Counter(p for p in perf if p)
    r["compas_transportado"] = sum(v for v in cpf.values() if v > 1) / max(1, sum(cpf.values()))

    # ---- melodía y bajo
    grid = []
    t = f.t0
    while t < f.t1 - EPS:
        grid.append(t)
        t += u
    def suena(linea, ts, t):
        i = bisect.bisect_right(ts, t + EPS) - 1
        return linea[i].midi if i >= 0 and linea[i].fin > t + EPS else None
    mt = [n.t for n in mel]
    bt = [n.t for n in f.bajo]
    pares = [(suena(mel, mt, t), suena(f.bajo, bt, t), metrica(t)) for t in grid]
    contr = paral = obl = mismo_dir = 0
    paralelas_perf = 0
    for (m0, b0, _), (m1, b1, _) in zip(pares, pares[1:]):
        if None in (m0, b0, m1, b1):
            continue
        dm, db = m1 - m0, b1 - b0
        if dm == 0 and db == 0:
            continue
        if dm == 0 or db == 0:
            obl += 1
        elif (dm > 0) != (db > 0):
            contr += 1
        else:
            mismo_dir += 1
            iv0, iv1 = (m0 - b0) % 12, (m1 - b1) % 12
            if iv0 == iv1 and iv1 in (0, 7):
                paralelas_perf += 1
    mov = max(1, contr + mismo_dir + obl)
    r["mov_contrario"] = contr / mov
    r["mov_directo"] = mismo_dir / mov
    r["mov_oblicuo"] = obl / mov
    r["paralelas_perfectas_por_compas"] = paralelas_perf / n_comp
    verts = [((m - b) % 12, me) for m, b, me in pares if m is not None and b is not None]
    fuertes = [v for v, me in verts if me == "fuerte"]
    tiempos = [v for v, me in verts if me in ("fuerte", "pulso")]
    r["perfecta_en_fuerte"] = sum(1 for v in fuertes if v in (0, 7)) / max(1, len(fuertes))
    r["imperfecta_en_tiempo"] = sum(1 for v in tiempos if v in (3, 4, 8, 9)) / max(1, len(tiempos))
    r["disonante_en_tiempo"] = sum(1 for v in tiempos if v not in (0, 3, 4, 7, 8, 9)) / max(1, len(tiempos))
    r["relleno_mel_por_bajo"] = nn / max(1, len(f.bajo))
    r["bajo_notas_por_pulso"] = len(f.bajo) / max(1, beats_tot)
    r["sincronia_ataques"] = len({round(t, 4) for t in mt} & {round(t, 4) for t in bt}) / nn
    distancia = [m - b for m, b, _ in pares if m is not None and b is not None]
    r["distancia_mel_bajo"] = statistics.mean(distancia) / 12 if distancia else 0.0
    return r


# --------------------------------------------------------------------------- expectativa

def melodia_exp(f: Pieza, id_: str):
    from herramientas.expectativa import Melodia, Nota
    return Melodia(id_, [Nota(n.t, n.dur, n.midi) for n in f.mel], f.tonica, f.mayor, f.u,
                   {c: f.inicio[c] for c in f.compases})



"""Perfil de estilo (H8): mide una partitura y la compara con un corpus de obras reales.

Mide lo que define un estilo y se puede contar: el ritmo y los intervalos de la melodía, sus
secuencias y repeticiones, el movimiento del bajo, el ritmo armónico y el movimiento de las
fundamentales, las disonancias en el pulso (retardos, apoyaturas), la textura y la expresión.

    python herramientas/perfil_estilo.py medir <obra.ly> --tonalidad "sol mayor" --pulso 8 \
        --melodia cello --bajo piano-izq
    python herramientas/perfil_estilo.py corpus repertorio/corpus.toml            # todos los grupos
    python herramientas/perfil_estilo.py comparar <obra.ly> --contra barroco-cantabile \
        --plan obras/<carpeta>/plan.toml

`corpus` escribe `repertorio/perfiles/<grupo>.json` y `.md`; `comparar` dice qué medidas de la
obra caen fuera del margen del grupo (o de una obra concreta del corpus, por su id) y da una
distancia global. Las medidas son aproximadas (la armonía se estima por plantillas): sirven
para comparar obras medidas igual, no como análisis absoluto.
"""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas.analizar import construir_partes, leer_eventos  # noqa: E402
from herramientas.cifrados import ESCALA_MAYOR, NOMBRE_CLASE, tonalidad  # noqa: E402
from herramientas.compilar import carpeta_salida, compilar  # noqa: E402

EPS = 1e-6
PERFILES = RAIZ / "repertorio" / "perfiles"

# Plantillas de acorde: (nombre, intervalos desde la fundamental)
PLANTILLAS = [("M", (0, 4, 7)), ("m", (0, 3, 7)), ("o", (0, 3, 6)), ("7", (0, 4, 7, 10)),
              ("m7", (0, 3, 7, 10)), ("M7", (0, 4, 7, 11)), ("/o7", (0, 3, 6, 10)), ("o7", (0, 3, 6, 9))]
# Perfiles de Krumhansl-Kessler
KK_MAYOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KK_MENOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]

# Etiqueta legible de cada medida, en orden de presentación: (clave, grupo, descripción)
MEDIDAS = [
    ("mel_notas_pulso", "Melodía", "notas por pulso"),
    ("mel_corta", "Melodía", "% notas ≤ ¼ de pulso"),
    ("mel_media", "Melodía", "% notas de ½ pulso"),
    ("mel_pulso", "Melodía", "% notas de 1 pulso"),
    ("mel_larga", "Melodía", "% notas ≥ 2 pulsos"),
    ("mel_puntillo", "Melodía", "% notas con puntillo"),
    ("mel_tresillo", "Melodía", "% notas de tresillo"),
    ("mel_entropia_ritmo", "Melodía", "variedad rítmica (entropía, bits)"),
    ("mel_repetida", "Melodía", "% intervalos: nota repetida"),
    ("mel_paso", "Melodía", "% intervalos: grado conjunto"),
    ("mel_tercera", "Melodía", "% intervalos: 3.ª"),
    ("mel_salto", "Melodía", "% intervalos: 4.ª–6.ª"),
    ("mel_gran_salto", "Melodía", "% intervalos: ≥ 7.ª"),
    ("mel_intervalo_medio", "Melodía", "intervalo medio (semitonos)"),
    ("mel_salto_compensado", "Melodía", "% saltos ≥ 4.ª compensados por grado contrario"),
    ("mel_racha", "Melodía", "notas seguidas en la misma dirección (media)"),
    ("mel_ambito", "Melodía", "ámbito (semitonos)"),
    ("mel_cromatismo", "Melodía", "% notas fuera de la escala"),
    ("mel_frase", "Melodía", "longitud media de frase (pulsos)"),
    ("mel_sincopa", "Melodía", "% notas a contratiempo que cruzan el pulso"),
    ("mel_pulso_ligado", "Melodía", "% pulsos con la nota mantenida desde antes"),
    ("mel_secuencia", "Melodía", "% notas en secuencias (patrón transportado)"),
    ("mel_repeticion", "Melodía", "% notas en repeticiones literales"),
    ("mel_reuso_motivo", "Melodía", "% de células de 4 notas que reaparecen"),
    ("mel_culmen_pos", "Melodía", "posición del culminante (0–1)"),
    ("mel_culmen_veces", "Melodía", "veces que suena el culminante"),
    ("bajo_notas_pulso", "Bajo", "notas por pulso"),
    ("bajo_ataque_pulso", "Bajo", "% pulsos con ataque del bajo"),
    ("bajo_repetida", "Bajo", "% movimientos: nota repetida"),
    ("bajo_paso", "Bajo", "% movimientos: grado conjunto"),
    ("bajo_paso_desc", "Bajo", "% movimientos: grado descendente"),
    ("bajo_cuarta_quinta", "Bajo", "% movimientos: 4.ª o 5.ª"),
    ("bajo_octava", "Bajo", "% movimientos: octava"),
    ("arm_cambios_compas", "Armonía", "cambios de acorde por compás"),
    ("arm_triada_mayor", "Armonía", "% acordes mayores"),
    ("arm_triada_menor", "Armonía", "% acordes menores"),
    ("arm_septima", "Armonía", "% acordes con 7.ª"),
    ("arm_disminuido", "Armonía", "% acordes disminuidos"),
    ("arm_quinta_desc", "Armonía", "% fundamentales que bajan 5.ª (suben 4.ª)"),
    ("arm_quinta_asc", "Armonía", "% fundamentales que suben 5.ª"),
    ("arm_segunda", "Armonía", "% fundamentales por grado"),
    ("arm_tercera", "Armonía", "% fundamentales por 3.ª"),
    ("arm_inversion", "Armonía", "% acordes invertidos"),
    ("arm_disonancia_pulso", "Armonía", "% pulsos con disonancia en la melodía"),
    ("arm_retardos_8", "Armonía", "retardos por 8 compases"),
    ("arm_apoyaturas_8", "Armonía", "apoyaturas por 8 compases"),
    ("arm_cadencias_8", "Armonía", "cadencias por 8 compases"),
    ("arm_tonalidades", "Armonía", "tonalidades distintas"),
    ("arm_en_tonica", "Armonía", "% del tiempo en la tonalidad principal"),
    ("tex_voces", "Textura", "notas simultáneas en el pulso (media)"),
    ("tex_ataques_acomp", "Textura", "ataques del acompañamiento por pulso"),
    ("tex_separacion", "Textura", "melodía sobre el acompañamiento (semitonos)"),
    ("tex_ostinato", "Textura", "% compases con el patrón rítmico más común del acompañamiento"),
    ("exp_dinamicas_8", "Expresión", "dinámicas por 8 compases"),
    ("exp_reguladores_8", "Expresión", "reguladores por 8 compases"),
]
GRUPO = {k: g for k, g, _ in MEDIDAS}
DESCRIPCION = {k: d for k, _, d in MEDIDAS}


# --------------------------------------------------------------------------- datos

@dataclass
class N:
    t: float
    dur: float
    midi: int
    pent: str

    @property
    def fin(self) -> float:
        return self.t + self.dur


def unidad_pulso(texto: str | int | None) -> float:
    u = str(texto or "4")
    base = 1 / int(u.rstrip("."))
    return base * (1.5 if u.endswith(".") else 1)


def _eventos(ly: Path):
    ly = ly.resolve()
    tsv = carpeta_salida(ly) / f"{ly.stem}.eventos.tsv"
    if not tsv.exists() or tsv.stat().st_mtime < ly.stat().st_mtime:
        res = compilar(ly, eventos=True, audio=False)
        if not res.ok or res.eventos is None:
            raise SystemExit(f"No compila: {ly}")
        tsv = res.eventos
    return leer_eventos(tsv)


def _notas_con_ligaduras(eventos, partes) -> dict[str, list[N]]:
    """Une las notas ligadas (`~`): el extractor emite cada nota por separado."""
    ligas = defaultdict(set)
    for e in eventos:
        if e.tipo == "liga":
            ligas[e.pentagrama].add(round(e.t, 5))
    res: dict[str, list[N]] = {}
    for p in partes:
        notas = sorted((N(n.t, n.dur, n.midi, p.pentagrama) for n in p.notas), key=lambda n: (n.t, n.midi))
        por_inicio = defaultdict(list)
        for n in notas:
            por_inicio[round(n.t, 5)].append(n)
        quitar = set()
        for n in notas:
            if id(n) in quitar:
                continue
            actual = n
            while round(actual.t, 5) in ligas[p.pentagrama]:
                sig = [m for m in por_inicio.get(round(actual.fin, 5), []) if m.midi == n.midi and id(m) not in quitar]
                if not sig:
                    break
                quitar.add(id(sig[0]))
                n.dur = sig[0].fin - n.t
                actual = sig[0]
        res[p.pentagrama] = [n for n in notas if id(n) not in quitar]
    return res


def _linea(notas: list[N], alta: bool) -> list[N]:
    """Línea monofónica: la nota más aguda (o más grave) de cada ataque."""
    por_t = defaultdict(list)
    for n in notas:
        por_t[round(n.t, 5)].append(n)
    linea = []
    for t in sorted(por_t):
        n = (max if alta else min)(por_t[t], key=lambda x: x.midi)
        linea.append(N(n.t, n.dur, n.midi, n.pent))
    for a, b in zip(linea, linea[1:]):
        if a.fin > b.t + EPS:
            a.dur = b.t - a.t
    return linea


def _pct(a: float, b: float) -> float:
    return round(100 * a / b, 1) if b else 0.0


def _escala(ton) -> set[int]:
    if ton.mayor:
        return {(ton.tonica + i) % 12 for i in ESCALA_MAYOR}
    return {(ton.tonica + i) % 12 for i in (0, 2, 3, 5, 7, 8, 9, 10, 11)}


def _clave(ps: dict[int, float]) -> tuple[int, bool, float]:
    """Tonalidad por correlación con Krumhansl-Kessler: (tónica, mayor, correlación)."""
    v = [ps.get(i, 0.0) for i in range(12)]
    if sum(v) == 0:
        return 0, True, 0.0
    mejor = (0, True, -2.0)
    for tonica in range(12):
        for mayor, perfil in ((True, KK_MAYOR), (False, KK_MENOR)):
            p = [perfil[(i - tonica) % 12] for i in range(12)]
            mv, mp = sum(v) / 12, sum(p) / 12
            num = sum((a - mv) * (b - mp) for a, b in zip(v, p))
            den = math.sqrt(sum((a - mv) ** 2 for a in v) * sum((b - mp) ** 2 for b in p))
            r = num / den if den else 0
            if r > mejor[2]:
                mejor = (tonica, mayor, r)
    return mejor


# --------------------------------------------------------------------------- medición

class Medidor:
    def __init__(self, ly: Path, tonalidad_txt: str, pulso: str, melodia: list[str], bajo: list[str],
                 compases: tuple[int, int] | None = None):
        self.ly = ly
        eventos = _eventos(ly)
        partes = construir_partes(eventos)
        self.ton = tonalidad(tonalidad_txt)
        self.u = unidad_pulso(pulso)
        self.inicio: dict[int, float] = {}
        self.largo: dict[int, float] = {}
        for e in eventos:
            self.inicio.setdefault(e.compas, e.t - e.pos)
            self.largo.setdefault(e.compas, e.long_compas)
        notas = _notas_con_ligaduras(eventos, partes)
        nombres = list(notas)
        self.mel_pent = [p for p in melodia if p in notas] or nombres[:1]
        self.bajo_pent = [p for p in bajo if p in notas] or nombres[-1:]
        self.acomp_pent = [p for p in nombres if p not in self.mel_pent]
        t0, t1 = 0.0, max((n.fin for ns in notas.values() for n in ns), default=0.0)
        if compases:
            t0 = self.inicio.get(compases[0], 0.0)
            t1 = self.inicio.get(compases[1] + 1, t1)
        self.t0, self.t1 = t0, t1

        def recorta(ns):
            return [n for n in ns if t0 - EPS <= n.t < t1 - EPS]
        self.notas = {p: recorta(ns) for p, ns in notas.items()}
        self.eventos = [e for e in eventos if t0 - EPS <= e.t < t1 - EPS]
        self.mel = _linea([n for p in self.mel_pent for n in self.notas[p]], alta=True)
        self.bajo = _linea([n for p in self.bajo_pent for n in self.notas[p]], alta=False)
        self.acomp = [n for p in self.acomp_pent for n in self.notas[p]]
        self.todas = [n for ns in self.notas.values() for n in ns]
        self.compases_lista = [c for c in sorted(self.inicio) if t0 - EPS <= self.inicio[c] < t1 - EPS]
        self.n_compases = max(1, len([c for c in self.compases_lista if self.largo[c] > 0]))
        self.pulsos = self._pulsos()

    def _pulsos(self) -> list[float]:
        res = []
        cs = self.compases_lista
        for i, c in enumerate(cs):
            fin = self.inicio[cs[i + 1]] if i + 1 < len(cs) else self.t1
            t = self.inicio[c]
            while t < fin - EPS:
                if t >= self.t0 - EPS:
                    res.append(t)
                t += self.u
        return res

    def en_pulso(self, t: float) -> bool:
        c = max((c for c in self.inicio if self.inicio[c] <= t + EPS), default=None, key=lambda c: self.inicio[c])
        if c is None:
            return False
        pos = (t - self.inicio[c]) / self.u
        return abs(pos - round(pos)) < 1e-4

    # ----- melodía

    def melodia(self) -> dict[str, float]:
        m, u = self.mel, self.u
        r: dict[str, float] = {}
        if len(m) < 4:
            return r
        dur = [n.dur / u for n in m]
        r["mel_notas_pulso"] = round(len(m) / max(1, len(self.pulsos)), 2)
        r["mel_corta"] = _pct(sum(d <= 0.25 + EPS for d in dur), len(dur))
        r["mel_media"] = _pct(sum(abs(d - 0.5) < 0.01 for d in dur), len(dur))
        r["mel_pulso"] = _pct(sum(abs(d - 1) < 0.01 for d in dur), len(dur))
        r["mel_larga"] = _pct(sum(d >= 2 - EPS for d in dur), len(dur))
        r["mel_puntillo"] = _pct(sum(any(abs(d - x) < 0.01 for x in (0.375, 0.75, 1.5, 3)) for d in dur), len(dur))
        # tresillo: ⅓ de pulso (o múltiplo no entero) y además duración no binaria en redondas; sin lo
        # segundo, con pulso de negra con puntillo (6/8, 9/8) toda corchea contaba como tresillo
        r["mel_tresillo"] = _pct(sum(any(abs(d * 3 - k) < 0.02 and k % 3 for k in range(1, 7))
                                     and abs(n.dur * 128 - round(n.dur * 128)) > 0.01
                                     for d, n in zip(dur, m)), len(dur))
        cnt = Counter(round(d, 3) for d in dur)
        tot = sum(cnt.values())
        r["mel_entropia_ritmo"] = round(-sum(v / tot * math.log2(v / tot) for v in cnt.values()), 2)
        iv = [b.midi - a.midi for a, b in zip(m, m[1:]) if b.t - a.fin < u - EPS]   # sin cruzar silencios largos
        a = [abs(x) for x in iv]
        if a:
            r["mel_repetida"] = _pct(sum(x == 0 for x in a), len(a))
            r["mel_paso"] = _pct(sum(1 <= x <= 2 for x in a), len(a))
            r["mel_tercera"] = _pct(sum(3 <= x <= 4 for x in a), len(a))
            r["mel_salto"] = _pct(sum(5 <= x <= 9 for x in a), len(a))
            r["mel_gran_salto"] = _pct(sum(x >= 10 for x in a), len(a))
            r["mel_intervalo_medio"] = round(statistics.mean(a), 2)
            saltos = [(x, y) for x, y in zip(iv, iv[1:]) if abs(x) >= 5]
            r["mel_salto_compensado"] = _pct(sum(y * x < 0 and abs(y) <= 2 for x, y in saltos), len(saltos))
            rachas, actual, signo = [], 1, 0
            for x in iv:
                s = (x > 0) - (x < 0)
                if s and s == signo:
                    actual += 1
                else:
                    if signo:
                        rachas.append(actual)
                    actual, signo = 1, s
            if signo:
                rachas.append(actual)
            r["mel_racha"] = round(statistics.mean(rachas), 2) if rachas else 0.0
        alt = [n.midi for n in m]
        r["mel_ambito"] = max(alt) - min(alt)
        esc = _escala(self.ton)
        r["mel_cromatismo"] = _pct(sum(x % 12 not in esc for x in alt), len(alt))
        # frases: cortes en silencios de ≥ ½ pulso o notas de ≥ 3 pulsos
        frases, inicio = [], m[0].t
        for a_, b_ in zip(m, m[1:]):
            if b_.t - a_.fin >= u / 2 - EPS or a_.dur >= 3 * u - EPS:
                frases.append((a_.fin - inicio) / u)
                inicio = b_.t
        frases.append((m[-1].fin - inicio) / u)
        frases = [f for f in frases if f > 0.5]
        r["mel_frase"] = round(statistics.mean(frases), 1) if frases else 0.0
        fuera = [n for n in m if not self.en_pulso(n.t)]
        r["mel_sincopa"] = _pct(sum(self._cruza_pulso(n) for n in fuera), len(m))
        ligados = 0
        for t in self.pulsos:
            if any(n.t < t - EPS and n.fin > t + EPS for n in m):
                ligados += 1
        r["mel_pulso_ligado"] = _pct(ligados, len(self.pulsos))
        sec, rep = self._secuencias()
        r["mel_secuencia"], r["mel_repeticion"] = sec, rep
        celdas = [tuple((b.midi - a.midi, round(a.dur / u, 3)) for a, b in zip(m[i:i + 4], m[i + 1:i + 5]))
                  for i in range(len(m) - 4)]
        cc = Counter(celdas)
        r["mel_reuso_motivo"] = _pct(sum(v for v in cc.values() if v > 1), len(celdas))
        hi = max(alt)
        primero = next(n for n in m if n.midi == hi)
        r["mel_culmen_pos"] = round((primero.t - self.t0) / max(EPS, self.t1 - self.t0), 2)
        r["mel_culmen_veces"] = sum(x == hi for x in alt)
        return r

    def _cruza_pulso(self, n: N) -> bool:
        k = math.floor((n.t - self.t0) / self.u + EPS) + 1
        siguiente = self.t0 + k * self.u
        return n.fin > siguiente + EPS

    def _secuencias(self) -> tuple[float, float]:
        """% de notas cubiertas por un patrón (intervalos y ritmo) que reaparece transportado o literal
        en los 2 compases siguientes."""
        m, u = self.mel, self.u
        sec, rep = set(), set()
        largo_compas = max(self.largo.values() or [1.0])
        for k in (6, 5, 4):
            for i in range(len(m) - k):
                pat = [(m[i + j + 1].midi - m[i + j].midi, round(m[i + j].dur / u, 3)) for j in range(k - 1)]
                for j in range(i + k - 1, len(m) - k + 1):
                    if m[j].t - m[i].t > 2 * largo_compas + EPS:
                        break
                    otro = [(m[j + q + 1].midi - m[j + q].midi, round(m[j + q].dur / u, 3)) for q in range(k - 1)]
                    if all(abs(a[0] - b[0]) <= 1 and a[1] == b[1] for a, b in zip(pat, otro)) and \
                            sum(a[0] != b[0] for a, b in zip(pat, otro)) <= 1:
                        cubiertas = set(range(i, i + k)) | set(range(j, j + k))
                        (rep if m[j].midi == m[i].midi else sec).update(cubiertas)
        return _pct(len(sec - rep), len(m)), _pct(len(rep), len(m))

    # ----- bajo

    def bajo_medidas(self) -> dict[str, float]:
        b = self.bajo
        r: dict[str, float] = {}
        if len(b) < 4:
            return r
        r["bajo_notas_pulso"] = round(len(b) / max(1, len(self.pulsos)), 2)
        ataques = {round(n.t, 5) for n in b}
        r["bajo_ataque_pulso"] = _pct(sum(round(t, 5) in ataques for t in self.pulsos), len(self.pulsos))
        iv = [y.midi - x.midi for x, y in zip(b, b[1:])]
        a = [abs(x) for x in iv]
        r["bajo_repetida"] = _pct(sum(x == 0 for x in a), len(a))
        r["bajo_paso"] = _pct(sum(1 <= x <= 2 for x in a), len(a))
        r["bajo_paso_desc"] = _pct(sum(-2 <= x <= -1 for x in iv), len(a))
        r["bajo_cuarta_quinta"] = _pct(sum(x in (5, 7) for x in a), len(a))
        r["bajo_octava"] = _pct(sum(x == 12 for x in a), len(a))
        return r

    # ----- armonía

    def _acorde_en(self, t0: float, t1: float, solo_acomp: bool) -> tuple[int, str, int] | None:
        fuente = self.acomp if solo_acomp and self.acomp else self.todas
        peso: dict[int, float] = defaultdict(float)
        sonando = [n for n in fuente if n.t < t1 - EPS and n.fin > t0 + EPS]
        if not sonando:
            sonando = [n for n in self.todas if n.t < t1 - EPS and n.fin > t0 + EPS]
        if not sonando:
            return None
        for n in sonando:
            peso[n.midi % 12] += min(n.fin, t1) - max(n.t, t0)
        bajo = min(sonando, key=lambda n: n.midi).midi % 12
        tot = sum(peso.values())
        peso[bajo] += tot * 0.35
        mejor, punt = None, -1e9
        for raiz in range(12):
            for nombre, ints in PLANTILLAS:
                pcs = {(raiz + i) % 12 for i in ints}
                dentro = sum(peso[p] for p in pcs)
                fuera = sum(v for p, v in peso.items() if p not in pcs)
                faltan = sum(1 for p in pcs if peso[p] == 0)
                s = dentro - 0.8 * fuera - 0.25 * tot * faltan / len(pcs) - (0.1 * tot if len(ints) == 4 else 0)
                if raiz == bajo:
                    s += 0.02 * tot
                if s > punt:
                    mejor, punt = (raiz, nombre, bajo), s
        return mejor

    def armonia(self) -> dict[str, float]:
        r: dict[str, float] = {}
        if not self.pulsos:
            return r
        acordes = []
        for t in self.pulsos:
            a = self._acorde_en(t, t + self.u, solo_acomp=True)
            acordes.append(a)
        segs = []
        for t, a in zip(self.pulsos, acordes):
            if a is None:
                continue
            if segs and segs[-1][1][:2] == a[:2]:
                continue
            segs.append((t, a))
        if len(segs) < 2:
            return r
        r["arm_cambios_compas"] = round((len(segs) - 1) / self.n_compases, 2)
        cal = Counter(a[1] for _, a in segs)
        n = len(segs)
        r["arm_triada_mayor"] = _pct(cal["M"], n)
        r["arm_triada_menor"] = _pct(cal["m"], n)
        r["arm_septima"] = _pct(cal["7"] + cal["m7"] + cal["M7"] + cal["/o7"] + cal["o7"], n)
        r["arm_disminuido"] = _pct(cal["o"] + cal["o7"] + cal["/o7"], n)
        mov = [(b[1][0] - a[1][0]) % 12 for a, b in zip(segs, segs[1:])]
        r["arm_quinta_desc"] = _pct(sum(x == 5 for x in mov), len(mov))
        r["arm_quinta_asc"] = _pct(sum(x == 7 for x in mov), len(mov))
        r["arm_segunda"] = _pct(sum(x in (1, 2, 10, 11) for x in mov), len(mov))
        r["arm_tercera"] = _pct(sum(x in (3, 4, 8, 9) for x in mov), len(mov))
        r["arm_inversion"] = _pct(sum(a[2] != a[0] for _, a in segs), n)
        # disonancias de la melodía en el pulso, frente al acorde del acompañamiento
        dis = ret = apo = 0
        for t in self.pulsos:
            nota = next((x for x in self.mel if x.t <= t + EPS and x.fin > t + EPS), None)
            if nota is None:
                continue
            a = self._acorde_en(t, t + self.u, solo_acomp=True)
            if a is None:
                continue
            pcs = {(a[0] + i) % 12 for i in dict(PLANTILLAS)[a[1]]}
            if nota.midi % 12 in pcs:
                continue
            idx = self.mel.index(nota)
            sig = self.mel[idx + 1] if idx + 1 < len(self.mel) else None
            resuelve = sig is not None and 1 <= abs(sig.midi - nota.midi) <= 2 and sig.midi % 12 in pcs | \
                {(sig.midi % 12)}
            if not resuelve:
                continue
            dis += 1
            preparada = nota.t < t - EPS or (idx > 0 and self.mel[idx - 1].midi == nota.midi)
            if preparada and sig.midi < nota.midi:
                ret += 1
            elif self.en_pulso(nota.t):
                apo += 1
        r["arm_disonancia_pulso"] = _pct(dis, len(self.pulsos))
        r["arm_retardos_8"] = round(8 * ret / self.n_compases, 2)
        r["arm_apoyaturas_8"] = round(8 * apo / self.n_compases, 2)
        # cadencias: V(7) → I con el bajo de 5.ª a fundamental y llegada a un pulso
        cad = 0
        for (ta, a), (tb, b) in zip(segs, segs[1:]):
            if (b[0] - a[0]) % 12 == 5 and a[1] in ("M", "7") and a[2] == a[0] and b[2] == b[0]:
                largo = next((s[0] for s in segs if s[0] > tb + EPS), self.t1) - tb
                if largo >= 2 * self.u - EPS:
                    cad += 1
        r["arm_cadencias_8"] = round(8 * cad / self.n_compases, 2)
        # tonalidades por ventanas de 4 compases (salto de 2)
        cs = self.compases_lista
        claves = []
        for i in range(0, max(1, len(cs) - 3), 2):
            ini = self.inicio[cs[i]]
            fin = self.inicio[cs[i + 4]] if i + 4 < len(cs) else self.t1
            ps: dict[int, float] = defaultdict(float)
            for x in self.todas:
                if x.t < fin - EPS and x.fin > ini + EPS:
                    ps[x.midi % 12] += min(x.fin, fin) - max(x.t, ini)
            claves.append(_clave(ps)[:2])
        r["arm_tonalidades"] = len(set(claves))
        r["arm_en_tonica"] = _pct(sum(c == (self.ton.tonica, self.ton.mayor) for c in claves), len(claves))
        return r

    # ----- textura y expresión

    def textura(self) -> dict[str, float]:
        r: dict[str, float] = {}
        if not self.pulsos:
            return r
        voces, sep = [], []
        for t in self.pulsos:
            son = {n.midi for n in self.todas if n.t <= t + EPS and n.fin > t + EPS}
            voces.append(len(son))
            mel = next((x.midi for x in self.mel if x.t <= t + EPS and x.fin > t + EPS), None)
            ac = [n.midi for n in self.acomp if n.t <= t + EPS and n.fin > t + EPS]
            if mel is not None and ac:
                sep.append(mel - max(ac))
        r["tex_voces"] = round(statistics.mean(voces), 2)
        r["tex_ataques_acomp"] = round(len({round(n.t, 5) for n in self.acomp}) / len(self.pulsos), 2)
        r["tex_separacion"] = round(statistics.mean(sep), 1) if sep else 0.0
        patrones = []
        for i, c in enumerate(self.compases_lista):
            ini = self.inicio[c]
            fin = ini + self.largo[c]
            patrones.append(tuple(sorted({round(n.t - ini, 4) for n in self.acomp if ini - EPS <= n.t < fin - EPS})))
        patrones = [p for p in patrones if p]
        if patrones:
            r["tex_ostinato"] = _pct(Counter(patrones).most_common(1)[0][1], len(patrones))
        return r

    def expresion(self) -> dict[str, float]:
        din = sum(e.tipo == "dinamica" for e in self.eventos)
        reg = sum(e.tipo in ("cresc", "decresc") and e.valores and e.valores[0] == "-1" for e in self.eventos)
        return {"exp_dinamicas_8": round(8 * din / self.n_compases, 2),
                "exp_reguladores_8": round(8 * reg / self.n_compases, 2)}

    def medir(self) -> dict[str, float]:
        r: dict[str, float] = {}
        for f in (self.melodia, self.bajo_medidas, self.armonia, self.textura, self.expresion):
            r.update(f())
        return r


# --------------------------------------------------------------------------- corpus y comparación

def resumen(valores: dict[str, list[float]]) -> dict[str, dict[str, float]]:
    res = {}
    for k, vs in valores.items():
        vs = [v for v in vs if v is not None]
        if not vs:
            continue
        res[k] = {"media": round(statistics.mean(vs), 2), "min": min(vs), "max": max(vs),
                  "de": round(statistics.pstdev(vs), 2) if len(vs) > 1 else 0.0, "n": len(vs)}
    return res


def margen(s: dict[str, float]) -> tuple[float, float]:
    """Margen aceptable: el rango del corpus ensanchado (pocas obras: no basta la desviación)."""
    ancho = max(s["max"] - s["min"], 2 * s["de"])
    holgura = max(0.25 * ancho, 0.15 * abs(s["media"]), 1.0 if abs(s["media"]) >= 5 else 0.1)
    return s["min"] - holgura, s["max"] + holgura


def comparar(medidas: dict[str, float], perfil: dict[str, dict[str, float]]) -> tuple[list[tuple], float]:
    filas, dist = [], []
    for k, _, _ in MEDIDAS:
        if k not in perfil or k not in medidas:
            continue
        s = perfil[k]
        lo, hi = margen(s)
        v = medidas[k]
        escala = max((hi - lo) / 2, EPS)
        d = 0.0 if lo <= v <= hi else (lo - v if v < lo else v - hi) / escala
        dist.append(min(d, 3.0))
        filas.append((k, v, s, lo, hi, d))
    return filas, round(statistics.mean(dist), 3) if dist else 0.0


def leer_manifiesto(ruta: Path) -> list[dict]:
    datos = tomllib.loads(ruta.read_text(encoding="utf-8"))
    return datos.get("pieza", [])


def medir_pieza(p: dict) -> dict[str, float]:
    compases = None
    if p.get("compases"):
        a, b = str(p["compases"]).split("-")
        compases = (int(a), int(b))
    m = Medidor(RAIZ / p["ly"], p["tonalidad"], str(p.get("pulso", "4")), list(p.get("melodia", [])),
                list(p.get("bajo", [])), compases)
    return m.medir()


def _fmt(v) -> str:
    if isinstance(v, float):
        return f"{v:g}"
    return str(v)


def tabla_corpus(grupo: str, piezas: list[dict], medidas: dict[str, dict], perfil: dict) -> str:
    ids = [p["id"] for p in piezas]
    lineas = [f"# Perfil de estilo: {grupo}", "",
              "Generado por `herramientas/perfil_estilo.py corpus`. Obras:", ""]
    for p in piezas:
        lineas.append(f"- `{p['id']}`: {p.get('titulo', p['ly'])} ({p.get('compositor', '')})")
    lineas += ["", "| Medida | " + " | ".join(ids) + " | media | margen |",
               "|---|" + "---|" * (len(ids) + 2)]
    grupo_actual = None
    for k, g, d in MEDIDAS:
        if k not in perfil:
            continue
        if g != grupo_actual:
            lineas.append(f"| **{g}** |" + " |" * (len(ids) + 2))
            grupo_actual = g
        lo, hi = margen(perfil[k])
        vals = " | ".join(_fmt(medidas[i].get(k, "—")) for i in ids)
        lineas.append(f"| {d} | {vals} | {perfil[k]['media']:g} | {lo:.1f}–{hi:.1f} |")
    return "\n".join(lineas) + "\n"


def informe_comparacion(nombre: str, contra: str, filas, dist: float) -> str:
    fuera = [f for f in filas if f[5] > 0]
    lineas = [f"# Comparación de estilo: {nombre} frente a `{contra}`", "",
              f"Distancia global: **{dist:.2f}** (0 = todo dentro del margen; > 0,3 = estilo claramente distinto).",
              f"Medidas fuera del margen: **{len(fuera)} de {len(filas)}**.", ""]
    if fuera:
        lineas += ["## Fuera del margen (de más a menos)", "", "| Medida | Obra | Corpus (media) | Margen | Exceso |",
                   "|---|---|---|---|---|"]
        for k, v, s, lo, hi, d in sorted(fuera, key=lambda f: -f[5]):
            lineas.append(f"| {GRUPO[k]}: {DESCRIPCION[k]} | {_fmt(v)} | {s['media']:g} | {lo:.1f}–{hi:.1f} | {d:.2f} |")
        lineas.append("")
    lineas += ["## Todas las medidas", "", "| Medida | Obra | Margen | |", "|---|---|---|---|"]
    for k, v, s, lo, hi, d in filas:
        lineas.append(f"| {GRUPO[k]}: {DESCRIPCION[k]} | {_fmt(v)} | {lo:.1f}–{hi:.1f} | {'✗' if d > 0 else '✓'} |")
    return "\n".join(lineas) + "\n"


# --------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden", required=True)

    def opciones_obra(p):
        p.add_argument("ly", type=Path)
        p.add_argument("--plan", type=Path, help="plan.toml: toma tonalidad, pulso y [estilo]")
        p.add_argument("--tonalidad")
        p.add_argument("--pulso")
        p.add_argument("--melodia", help="pentagramas de la melodía, separados por comas")
        p.add_argument("--bajo", help="pentagramas del bajo, separados por comas")
        p.add_argument("--compases", help="rango, p. ej. 1-24")

    m = sub.add_parser("medir")
    opciones_obra(m)
    c = sub.add_parser("corpus")
    c.add_argument("manifiesto", type=Path)
    c.add_argument("--grupo", help="solo este grupo")
    k = sub.add_parser("comparar")
    opciones_obra(k)
    k.add_argument("--contra", required=True, help="grupo del corpus (perfiles/<grupo>.json) o id de una obra")
    k.add_argument("--salida", type=Path, help="markdown del informe (por defecto, junto a la obra)")
    a = ap.parse_args(argv)

    if a.orden == "corpus":
        piezas = leer_manifiesto(a.manifiesto)
        grupos = defaultdict(list)
        for p in piezas:
            for g in p.get("grupos", []):
                grupos[g].append(p)
        PERFILES.mkdir(parents=True, exist_ok=True)
        medidas = {}
        for p in piezas:
            if a.grupo and a.grupo not in p.get("grupos", []):
                continue
            print(f"midiendo {p['id']}…", flush=True)
            medidas[p["id"]] = medir_pieza(p)
        ruta_obras = PERFILES / "obras.json"
        previas = json.loads(ruta_obras.read_text(encoding="utf-8")) if ruta_obras.exists() else {}
        ruta_obras.write_text(json.dumps({**previas, **medidas}, ensure_ascii=False, indent=1), encoding="utf-8")
        for g, ps in grupos.items():
            if a.grupo and g != a.grupo:
                continue
            ps = [p for p in ps if p["id"] in medidas]
            valores = defaultdict(list)
            for p in ps:
                for kk, v in medidas[p["id"]].items():
                    valores[kk].append(v)
            perfil = resumen(valores)
            (PERFILES / f"{g}.json").write_text(json.dumps({"obras": [p["id"] for p in ps], "perfil": perfil},
                                                           ensure_ascii=False, indent=1), encoding="utf-8")
            (PERFILES / f"{g}.md").write_text(tabla_corpus(g, ps, medidas, perfil), encoding="utf-8")
            print(f"perfil {g}: {len(ps)} obras → repertorio/perfiles/{g}.md")
        return 0

    plan = tomllib.loads(a.plan.read_text(encoding="utf-8")) if a.plan else {}
    est = plan.get("estilo", {})
    ton = a.tonalidad or plan.get("obra", {}).get("tonalidad")
    pulso = a.pulso or str(plan.get("obra", {}).get("unidad_tempo", "4"))
    mel = (a.melodia.split(",") if a.melodia else est.get("melodia", []))
    baj = (a.bajo.split(",") if a.bajo else est.get("bajo", []))
    comp = tuple(int(x) for x in a.compases.split("-")) if a.compases else None
    if not ton:
        sys.exit("Falta la tonalidad (--tonalidad o --plan).")
    med = Medidor(a.ly, ton, pulso, mel, baj, comp).medir()
    if a.orden == "medir":
        for kk, g, d in MEDIDAS:
            if kk in med:
                print(f"{g:9} {d:58} {_fmt(med[kk])}")
        return 0
    contra = a.contra
    ruta = PERFILES / f"{contra}.json"
    if ruta.exists():
        perfil = json.loads(ruta.read_text(encoding="utf-8"))["perfil"]
    else:
        obras = json.loads((PERFILES / "obras.json").read_text(encoding="utf-8"))
        if contra not in obras:
            sys.exit(f"No conozco «{contra}»: ni perfiles/{contra}.json ni una obra medida con ese id.")
        perfil = {kk: {"media": v, "min": v, "max": v, "de": 0.0, "n": 1} for kk, v in obras[contra].items()}
    filas, dist = comparar(med, perfil)
    texto = informe_comparacion(a.ly.stem, contra, filas, dist)
    salida = a.salida or (a.ly.parent / f"estilo-{contra}.md")
    salida.write_text(texto, encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())

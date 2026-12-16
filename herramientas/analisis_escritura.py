"""Errores de escritura que nombra un juez independiente (G1) y que el analizador no veía.

Origen: `docs/investigacion/errores-escritura-g1.md`. G1 (Gemini, `docs/investigacion/juez-gemini/`) separa maestro de
menor 35 de 36 veces y pone las obras m24 por debajo del menor; sus razones son tropiezos concretos de escritura,
verificables en la partitura. Este módulo mide los que son objetivos, **sin el plan** (para medir igual el corpus de
maestros y nuestras obras), y los calibra con los maestros (`python -I herramientas/calibrar_escritura.py`).

Detectores (cada uno devuelve casos con compás):

- `choque de manos`: la m.d. y la m.i. del piano en la **misma tecla** a la vez (unísono entre manos), por debajo del
  do central. Lento-chelo m24, c. 18 y 38: m.d. `[D3 F3]` con m.i. `D3`. El cruce (m.d. por debajo de la m.i.) se mide
  aparte y no cuenta: los maestros cruzan voces entre pentagramas (el tenor de la Träumerei).
- `grave cerrado`: un intervalo entre notas vecinas del piano que suenan juntas por debajo de su **límite grave**
  (la regla de los «low interval limits»: 2.ª m sobre Mi3, 3.ª m sobre Do3, 3.ª M sobre Si♭2…), con la nota de arriba
  en la m.d. (la mano derecha que baja al barro). Lento-chelo m24, c. 9: `[C#3 A3]` sobre `A2` (3.ª M La2–Do♯3).
- `séptima abandonada`: la 7.ª (o la sensible) de un acorde de 7.ª de dominante, en la melodía, que dura un pulso o
  más y se abandona en un silencio o por salto, sin resolver por grado (ni en la misma voz ni, en la misma octava, en
  otra). La armonía se lee de lo que suena (raíz y tritón presentes, con la grafía de una 7.ª menor), no del plan.
  Lento-chelo m24, c. 28–29: `G4` sobre La7 que acaba en silencio. **No separa** a los maestros de nuestras obras:
  solo nombra sitios.
- `disonancia suelta`: una 2.ª, 7.ª, 9.ª o tritón entre la melodía y el acompañamiento, en una sonoridad que no es un
  acorde (tríada, 7.ª, 9.ª de dominante, 6.ª francesa), que dura un pulso o más (como mucho una negra) y que **ninguna**
  de las dos notas resuelve por grado: no es nota de paso, bordadura, apoyatura ni retardo. Un pedal en el bajo no
  cuenta. Danza m24, c. 8: `G5` del violín sobre `D2–A3–C4`, y el piano calla.
- `aumentada suelta`: la melodía forma con el acompañamiento una tríada aumentada (Si♭–Re–Fa♯) durante un pulso o
  más (como mucho una negra), que el acompañamiento solo no tiene. Lento-chelo m24, c. 39: `Bb3` sobre `[D4 F#4]`.
  Casos de un compás: solo nombra sitios.
- `roce largo`: el diagnóstico de densidad, sin el filtro de la resolución: una 2.ª, 7.ª o 9.ª entre la melodía y el
  acompañamiento, fuera de acorde, de un pulso o más (como mucho una negra), resuelva o no. Es el que más separa:
  coincide con los «choques» que G1 nombra en los lentos m24 (c. 5, 19, 33 y 36 del violonchelo; c. 1, 7, 15 y 28
  del violín) y nuestras obras lo disparan el doble o más que los maestros.
- `hueco grave`: más de dos octavas vacías entre el bajo y la nota siguiente durante un pulso o más (lento-chelo m24,
  c. 29–30). Es la textura del vals (Chopin, Brahms: 40–70 % de los compases): solo nombra sitios.

`comprobar(a)` añade los avisos y una tabla a un `analisis_musical.Analisis`: es la función que `analizar.py` podría
llamar (todavía **no** lo hace). Los umbrales (`UMBRALES`) son el P95 de la tasa por compás en los maestros del mismo
carácter; un detector sin umbral (None) no avisa: solo nombra los compases en la tabla.

    python herramientas/analisis_escritura.py <obra.ly> [--plan plan.toml] [--melodia cello] [--todos]
"""
from __future__ import annotations

import argparse
import sys
from bisect import bisect_left, bisect_right
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

EPS = 1e-6
GRAVE = 60                      # do central: por debajo, «registro grave» del piano
NEGRA = 0.25                    # en redondas
SOLAPE_MIN = 1 / 32             # solape mínimo entre dos notas para que «suenen juntas» (fusa)
SOLAPE_GRAVE = 1 / 8            # un intervalo grave cerrado cuenta si suena al menos una corchea

# Límite grave de cada intervalo (semitonos → la nota de abajo más grave recomendada, en MIDI). Tabla clásica de
# orquestación («low interval limits»): 2.ª m Mi3, 2.ª M Mi♭3, 3.ª m Do3, 3.ª M Si♭2, 4.ª J Si♭2, tritón Si2,
# 5.ª J Si♭1, 6.as y 7.as Fa2. La 8.ª y el unísono no tienen límite.
LIMITE_GRAVE = {1: 52, 2: 51, 3: 48, 4: 46, 5: 46, 6: 47, 7: 34, 8: 41, 9: 41, 10: 41, 11: 41}

DETECTORES = ("choque de manos", "grave cerrado", "séptima abandonada", "disonancia suelta", "aumentada suelta",
              "roce largo", "hueco grave")
HUECO = 24                      # semitonos entre el bajo y la nota siguiente por encima de los que hay un hueco

# Umbral de aviso: % de compases con algún caso por encima del cual se avisa: el P95 de los maestros del mismo carácter
# (75 lentos y 93 rápidos del corpus; `docs/investigacion/errores-escritura-g1.md`, `calibrar_escritura.py`), y al
# menos `MIN_AVISO` compases. None: el detector no separa a los maestros de nuestras obras (la 7.ª abandonada), es de
# un solo compás (la aumentada) o depende del género (el hueco, que es la textura del vals): solo se nombran sus
# compases en la tabla.
UMBRALES = {
    "lento": {"choque de manos": 2.5, "grave cerrado": 8.0, "séptima abandonada": None,
              "disonancia suelta": 4.1, "aumentada suelta": None, "roce largo": None, "hueco grave": None},
    "rapido": {"choque de manos": 2.0, "grave cerrado": 4.0, "séptima abandonada": None,
               "disonancia suelta": 4.1, "aumentada suelta": None, "roce largo": None, "hueco grave": None},
}
# El roce largo (P95 de los maestros: 9,6 % en lento y 14,0 % en rápido) va solo en la tabla hasta pasar el examen:
# no es un error en sí (el Preludio op. 28/4 de Chopin da el 32 %). Los demás sin umbral no separan como tasa.
MIN_AVISO = 2
# Errores de escritura que una licencia del plan no puede tapar: no hay razón musical para ellos.
NO_LICENCIABLES = {"choque de manos", "grave cerrado"}

LETRAS = "CDEFGAB"


@dataclass
class N:
    """Una nota con las ligaduras unidas."""
    t: float
    dur: float
    midi: int
    pent: str
    letra: int | None = None     # 0 = do … 6 = si (la grafía), o None

    @property
    def fin(self) -> float:
        return self.t + self.dur


@dataclass
class Caso:
    detector: str
    compas: int
    texto: str
    tipo: str = ""              # subtipo, para calibrar por separado (p. ej. «unísono», «cruce»)


@dataclass
class Medida:
    n_compases: int
    casos: dict[str, list[Caso]] = field(default_factory=dict)
    aplica: dict[str, bool] = field(default_factory=dict)

    def compases(self, d: str) -> list[int]:
        return sorted({c.compas for c in self.casos.get(d, [])})

    def tasa(self, d: str) -> float | None:
        """% de compases con algún caso; None si el detector no aplica (p. ej. sin piano)."""
        if not self.aplica.get(d) or not self.n_compases:
            return None
        return 100 * len(self.compases(d)) / self.n_compases


# --------------------------------------------------------------------------- notas

def _nombre(midi: int) -> str:
    return f"{['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'][midi % 12]}{midi // 12 - 1}"


def _letra(nota) -> int | None:
    nombre = getattr(nota, "nombre", "") or ""
    return LETRAS.index(nombre[0]) if nombre[:1] in LETRAS else None


def _unidas(notas) -> list[N]:
    """Notas de un pentagrama con las notas seguidas de la misma altura unidas (ligaduras y notas repetidas sin
    silencio: para la armonía, un acorde repetido es un acorde que dura)."""
    por_midi: dict[int, list] = defaultdict(list)
    for n in sorted(notas, key=lambda n: (n.t, n.midi)):
        por_midi[n.midi].append(n)
    res: list[N] = []
    for midi, ns in por_midi.items():
        actual: N | None = None
        for n in ns:
            if actual is not None and abs(n.t - actual.fin) < EPS:
                actual.dur = n.t + n.dur - actual.t
                continue
            if actual is not None and n.t < actual.fin - EPS:      # dos voces en la misma tecla: la más larga
                actual.dur = max(actual.fin, n.t + n.dur) - actual.t
                continue
            actual = N(n.t, n.dur, midi, n.pentagrama, _letra(n))
            res.append(actual)
    return sorted(res, key=lambda n: (n.t, n.midi))


def _es_piano(p) -> bool:
    return p.instrumento == "piano" or p.pentagrama.lower() in ("up", "down", "right", "left", "rh", "lh",
                                                                "der", "izq")


def manos(a) -> tuple[list, list] | None:
    """(partes de la m.d., partes de la m.i.) del piano, o None si no hay piano con dos manos."""
    pianos = [p for p in a.partes if p.notas and _es_piano(p)]
    der = [p for p in pianos if "m.d." in p.etiqueta or p.pentagrama.lower() in ("up", "right", "rh", "der")]
    izq = [p for p in pianos if "m.i." in p.etiqueta or p.pentagrama.lower() in ("down", "left", "lh", "izq")]
    if not der or not izq:
        return None
    return der, izq


class Indice:
    """Notas ordenadas por ataque, para buscar las que suenan en un intervalo de tiempo."""

    def __init__(self, notas: list[N]):
        self.notas = sorted(notas, key=lambda n: n.t)
        self.ts = [n.t for n in self.notas]
        self.maxdur = max((n.dur for n in self.notas), default=0.0)

    def en(self, t0: float, t1: float) -> list[N]:
        """Notas que suenan en algún momento de [t0, t1)."""
        i = bisect_left(self.ts, t0 - self.maxdur - EPS)
        j = bisect_left(self.ts, t1 - EPS)
        return [n for n in self.notas[i:j] if n.fin > t0 + EPS]

    def sonando(self, t: float) -> list[N]:
        """Notas que suenan en el instante t (las que atacan en t incluidas)."""
        i = bisect_left(self.ts, t - self.maxdur - EPS)
        j = bisect_right(self.ts, t + EPS)
        return [n for n in self.notas[i:j] if n.fin > t + EPS]


def _solape(x: N, y: N) -> float:
    return min(x.fin, y.fin) - max(x.t, y.t)


# --------------------------------------------------------------------------- armonía sin plan

def _ic(a: int, b: int) -> int:
    d = (a - b) % 12
    return min(d, 12 - d)


# (intervalos sobre la raíz, los que tienen que estar). Una sonoridad es un acorde si cabe en una de estas
# plantillas con sus notas obligatorias; si no tiene 2.as, 7.as ni tritones, siempre lo es.
PLANTILLAS = [
    ({0, 4, 7}, {0, 4}), ({0, 3, 7}, {0, 3}), ({0, 3, 6}, {0, 3, 6}),
    ({0, 4, 7, 10}, {0, 4, 10}), ({0, 4, 7, 10}, {0, 7, 10}),            # 7.ª de dominante (sin 5.ª o sin 3.ª)
    ({0, 4, 7, 11}, {0, 4, 11}), ({0, 4, 7, 11}, {0, 7, 11}),            # 7.ª mayor
    ({0, 3, 7, 10}, {0, 3, 10}), ({0, 3, 7, 10}, {0, 7, 10}),            # 7.ª menor
    ({0, 3, 6, 10}, {0, 3, 6, 10}), ({0, 3, 6, 10}, {0, 6, 10}),         # semidisminuido
    ({0, 3, 6, 9}, {0, 3, 6}), ({0, 3, 6, 9}, {0, 3, 9}),                # 7.ª disminuida (3 de 4)
    ({0, 4, 7, 10, 2}, {0, 4, 10, 2}), ({0, 4, 7, 10, 1}, {0, 4, 10, 1}),  # 9.ª de dominante
    ({0, 4, 6, 10}, {0, 4, 6, 10}),                                      # 6.ª francesa
]


def es_acorde(pcs: set[int]) -> bool:
    pcs = {p % 12 for p in pcs}
    if not any(_ic(x, y) in (1, 2, 6) for x in pcs for y in pcs if x < y):
        return True
    for raiz in pcs:
        rel = {(p - raiz) % 12 for p in pcs}
        for tpl, req in PLANTILLAS:
            if rel <= tpl and req <= rel:
                return True
    return False


# --------------------------------------------------------------------------- 1. choque de manos

def choques_de_manos(a, cruces: bool = False) -> list[Caso] | None:
    """Unísonos entre manos en el registro grave (y, con `cruces`, también la m.d. por debajo de la m.i.: los
    maestros cruzan las voces entre pentagramas a menudo, como el tenor de la Träumerei, así que no cuenta)."""
    m = manos(a)
    if m is None:
        return None
    der = [n for p in m[0] for n in _unidas(p.notas)]
    izq = Indice([n for p in m[1] for n in _unidas(p.notas)])
    casos = []
    for r in der:
        for l in izq.en(r.t, r.fin):
            if _solape(r, l) < SOLAPE_MIN or max(r.midi, l.midi) >= GRAVE:
                continue
            if r.midi == l.midi:
                tipo = "unísono entre manos"
            elif r.midi < l.midi and cruces:
                tipo = "cruce de manos"
            else:
                continue
            t = max(r.t, l.t)
            casos.append(Caso("choque de manos", a.compas_de(t),
                              f"{tipo}: m.d. {_nombre(r.midi)} y m.i. {_nombre(l.midi)}", tipo.split()[0]))
    return casos


# --------------------------------------------------------------------------- 2. grave cerrado

def graves_cerrados(a, solo_md: bool = True) -> list[Caso] | None:
    """Intervalos entre notas vecinas del piano por debajo de su límite grave. Con `solo_md`, solo cuando la nota de
    arriba es de la m.d. (si no, también los acordes de la m.i. sola)."""
    m = manos(a)
    if m is None:
        return None
    der_p = {p.pentagrama for p in m[0]}
    notas = [n for p in m[0] + m[1] for n in _unidas(p.notas)]
    ind = Indice(notas)
    casos, vistos = [], set()
    for t in sorted({round(n.t, 6) for n in notas}):
        suenan = ind.sonando(t)
        if len(suenan) < 2:
            continue
        por_midi: dict[int, N] = {}
        for n in suenan:
            if n.midi not in por_midi or n.pent in der_p:
                por_midi[n.midi] = n
        alturas = sorted(por_midi)
        for lo, hi in zip(alturas, alturas[1:]):
            i = hi - lo
            if i not in LIMITE_GRAVE or lo >= LIMITE_GRAVE[i]:
                continue
            x, y = por_midi[lo], por_midi[hi]
            if solo_md and y.pent not in der_p:
                continue
            tipo = "m.d." if y.pent in der_p else "m.i."
            if abs(x.t - t) > EPS and abs(y.t - t) > EPS:
                continue                       # ya contado en su ataque
            if _solape(x, y) < SOLAPE_GRAVE:
                continue
            clave = (round(x.t, 6), x.midi, round(y.t, 6), y.midi)
            if clave in vistos:
                continue
            vistos.add(clave)
            casos.append(Caso("grave cerrado", a.compas_de(t),
                              f"{_nombre(lo)}–{_nombre(hi)} ({i} semitonos; límite grave "
                              f"{_nombre(LIMITE_GRAVE[i])})", tipo))
    return casos


# --------------------------------------------------------------------------- 2b. hueco grave

def huecos(a) -> list[Caso]:
    """Más de dos octavas vacías entre el bajo y la nota siguiente, durante un pulso o más (todas las partes).
    Lento-chelo m24, c. 30: `A1` y `C#5` en el piano; lento-violin m24, c. 30: `F2` y `[C5 Eb5]`."""
    notas = [n for p in a.partes if p.notas for n in _unidas(p.notas)]
    ind = Indice(notas)
    pulso = _pulso(a)
    cortes = sorted({round(n.t, 6) for n in notas} | {round(n.fin, 6) for n in notas})
    casos, actual = [], None            # actual: (inicio, bajo, siguiente, duración acumulada)
    for t0, t1 in zip(cortes, cortes[1:]):
        suenan = sorted({n.midi for n in ind.sonando(t0)})
        hueco = len(suenan) >= 2 and suenan[1] - suenan[0] > HUECO
        if hueco and actual is not None and actual[1] == suenan[0] and abs(actual[4] - t0) < EPS:
            actual = (actual[0], actual[1], actual[2], actual[3] + t1 - t0, t1)
        else:
            if actual is not None and actual[3] >= pulso - EPS:
                casos.append(Caso("hueco grave", a.compas_de(actual[0]),
                                  f"{_nombre(actual[1])} y {_nombre(actual[2])}: {actual[2] - actual[1]} semitonos "
                                  f"vacíos durante {actual[3] / NEGRA:.1f} negras"))
            actual = (t0, suenan[0], suenan[1], t1 - t0, t1) if hueco else None
    if actual is not None and actual[3] >= pulso - EPS:
        casos.append(Caso("hueco grave", a.compas_de(actual[0]),
                          f"{_nombre(actual[1])} y {_nombre(actual[2])}: {actual[2] - actual[1]} semitonos vacíos "
                          f"durante {actual[3] / NEGRA:.1f} negras"))
    return casos


# --------------------------------------------------------------------------- melodía y acompañamiento

def melodia_y_resto(a, mel: list[str] | None = None) -> tuple[list[N], list[N]] | None:
    """(línea de la melodía, notas del acompañamiento): la melodía es la nota más aguda de cada ataque de su
    pentagrama (sin plan, el primero que no es de piano, o la m.d. en el piano solo); el acompañamiento, todo lo demás.
    None si la obra no tiene acompañamiento."""
    from herramientas import analisis_oficio as of
    mel_p, _, _ = of.pentagramas(a, mel, None)
    partes = [p for p in a.partes if p.notas]
    linea: list[N] = []
    resto: list[N] = []
    for p in partes:
        unidas = _unidas(p.notas)
        if p.pentagrama not in mel_p:
            resto += unidas
            continue
        por_t: dict[float, list[N]] = defaultdict(list)
        for n in unidas:
            por_t[round(n.t, 6)].append(n)
        arriba = []
        for k in sorted(por_t):
            g = sorted(por_t[k], key=lambda n: n.midi)
            arriba.append(g[-1])
            resto += g[:-1] if _es_piano(p) else []         # las dobles cuerdas son de la melodía
        # monofónica: una nota que se solapa con la siguiente acaba donde empieza la siguiente
        for x, y in zip(arriba, arriba[1:]):
            if x.fin > y.t + EPS:
                x.dur = y.t - x.t
        linea += arriba
    if not resto:
        return None
    linea.sort(key=lambda n: n.t)
    return linea, resto


def _pulso(a) -> float:
    return a.unidad


def _larga(a) -> float:
    """Duración a partir de la cual una disonancia es «larga»: un pulso, y nunca más de una negra."""
    return min(_pulso(a), NEGRA)


# --------------------------------------------------------------------------- 3. séptima abandonada

def septimas_abandonadas(a, mel: list[str] | None = None, por_grado: bool = False) -> list[Caso] | None:
    """Con `por_grado`, también la 7.ª que sube por grado o la sensible que baja (la de Sol7 → Si♭ de lento-violin
    m24, c. 22–23) cuando la armonía cambia: los maestros lo hacen a menudo (cadenas de dominantes)."""
    mr = melodia_y_resto(a, mel)
    if mr is None:
        return None
    linea, resto = mr
    ind = Indice(resto)
    pulso = _pulso(a)
    casos = []
    for i, x in enumerate(linea):
        if x.dur < pulso - EPS:
            continue
        # la armonía de la que se sale: lo que suena en el último pulso de la nota
        t0 = max(x.t, x.fin - pulso)
        otras = [n for n in ind.en(t0, x.fin) if min(n.fin, x.fin) - max(n.t, t0) >= (x.fin - t0) / 2 - EPS]
        pcs = {n.midi % 12 for n in otras}
        papel = None
        if (x.midi + 2) % 12 in pcs and (x.midi + 6) % 12 in pcs:
            # 7.ª: la raíz, una 7.ª menor por debajo; la 3.ª (sensible), un tritón por encima de la 7.ª
            papel, raiz_pc, otra_pc, grafia = "7.ª", (x.midi + 2) % 12, (x.midi + 6) % 12, (6, 2)
            objetivo = (-1, -2)
        elif (x.midi - 4) % 12 in pcs and (x.midi + 6) % 12 in pcs:
            papel, raiz_pc, otra_pc, grafia = "sensible", (x.midi - 4) % 12, (x.midi + 6) % 12, (2, 6)
            objetivo = (1,)
        if papel is None:
            continue
        # la grafía: la nota y la otra del tritón, a una 7.ª menor y una 3.ª de la raíz (si no, una 6.ª aumentada,
        # que resuelve hacia fuera, u otro acorde)
        raices = [n for n in otras if n.midi % 12 == raiz_pc and n.letra is not None]
        otra = [n for n in otras if n.midi % 12 == otra_pc and n.letra is not None]
        if raices and x.letra is not None and (x.letra - raices[0].letra) % 7 != grafia[0]:
            continue
        if raices and otra and (otra[0].letra - raices[0].letra) % 7 != grafia[1]:
            continue
        y = linea[i + 1] if i + 1 < len(linea) else None
        hueco = (y.t - x.fin) if y else float("inf")
        d = (y.midi - x.midi) if y else None
        if d is not None and (d in objetivo or d == 0) and hueco <= a.largo[a.compas_de(x.fin - EPS)] + EPS:
            continue                           # resuelve (aunque sea tras un silencio corto) o se mantiene
        # resolución transferida: otra voz ataca la nota de resolución en la misma octava al acabar
        destino = {x.midi + o for o in objetivo}
        if any(n.midi in destino for n in ind.en(x.fin - pulso / 2, x.fin + pulso)
               if x.fin - pulso / 2 - EPS <= n.t <= x.fin + pulso + EPS):
            continue
        if hueco >= pulso - EPS:
            modo, tipo = "en un silencio", "silencio"
        else:
            # por salto o por grado hacia el otro lado: solo si la armonía ya cambió (si no, es un arpegio o una
            # bordadura dentro del mismo acorde)
            ahora = {n.midi % 12 for n in ind.sonando(y.t)}
            if raiz_pc in ahora and (x.midi + 6) % 12 in ahora:
                continue
            if abs(d) >= 3:
                modo, tipo = f"por salto a {_nombre(y.midi)}", "salto"
            elif por_grado:
                modo, tipo = f"hacia el otro lado, a {_nombre(y.midi)}", "grado"
            else:
                continue
        casos.append(Caso("séptima abandonada", a.compas_de(x.t),
                          f"la {papel} {_nombre(x.midi)} (dominante sobre {_nombre(raiz_pc + 60)[:-1]}) se abandona "
                          f"{modo}", tipo))
    return casos


# --------------------------------------------------------------------------- 4. disonancia suelta / 5. aumentada

def _siguiente(n: N, indice: dict[str, Indice], pulso: float) -> N | None:
    """La nota más cercana en altura que ataca su pentagrama al acabar `n` (hasta un pulso después)."""
    cand = [m for m in indice[n.pent].en(n.fin - EPS, n.fin + pulso)
            if n.fin - EPS <= m.t <= n.fin + pulso + EPS and m is not n]
    return min(cand, key=lambda m: (abs(m.midi - n.midi), m.t)) if cand else None


def _resuelve(n: N, sig: N | None) -> bool:
    return sig is not None and 1 <= abs(sig.midi - n.midi) <= 2


def _pedales(a, resto: list[N]) -> set[int]:
    """Las notas del acompañamiento que son un pedal: la más grave al atacar y de un compás o más."""
    ind = Indice(resto)
    res = set()
    for n in resto:
        largo = a.largo[a.compas_de(n.t)]
        if n.dur < largo - EPS:
            continue
        if all(m.midi >= n.midi for m in ind.sonando(n.t)):
            res.add(id(n))
    return res


def disonancias(a, mel: list[str] | None = None) -> dict[str, list[Caso]] | None:
    """Disonancias sueltas, aumentadas sueltas y roces largos entre la melodía y el acompañamiento.

    El `roce largo` es el diagnóstico sin el filtro de la resolución: una 2.ª, 7.ª o 9.ª entre la melodía y el
    acompañamiento, fuera de acorde, de un pulso o más (como mucho una negra), resuelva o no. Sirve para ver si los
    «choques» del patrón del piano que nombra G1 (lento-violin m24, c. 1, 4, 15) separan algo."""
    mr = melodia_y_resto(a, mel)
    if mr is None:
        return None
    linea, resto = mr
    larga, pulso = _larga(a), _pulso(a)
    ind = Indice(resto)
    por_pent: dict[str, list[N]] = defaultdict(list)
    for n in resto:
        por_pent[n.pent].append(n)
    indice = {p: Indice(ns) for p, ns in por_pent.items()}
    linea_sig = {id(x): (linea[i + 1] if i + 1 < len(linea) and linea[i + 1].t - x.fin <= pulso + EPS else None)
                 for i, x in enumerate(linea)}
    pedal = _pedales(a, resto)
    sueltas, aumentadas, roces = [], [], []
    for m in linea:
        if m.dur < larga - EPS:
            continue
        acomp = [k for k in ind.en(m.t, m.fin)]
        if not acomp:
            continue
        cortes = sorted({m.t, m.fin} | {max(m.t, min(m.fin, x)) for k in acomp for x in (k.t, k.fin)})
        dis: dict[int, float] = defaultdict(float)        # id(k) → duración disonante con m
        primero: dict[int, float] = {}
        aum, aum_t = 0.0, None
        for t0, t1 in zip(cortes, cortes[1:]):
            if t1 - t0 < EPS:
                continue
            suenan = [k for k in acomp if k.t < t1 - EPS and k.fin > t0 + EPS]
            arriba = [k for k in suenan if id(k) not in pedal]
            pcs_acomp = {k.midi % 12 for k in arriba}
            pcs = pcs_acomp | {m.midi % 12}
            # tríada aumentada que pone la melodía (con el pedal: también suena)
            pc = m.midi % 12
            todas = {k.midi % 12 for k in suenan}
            if {(pc + 4) % 12, (pc + 8) % 12} <= todas and pc not in todas:
                aum += t1 - t0
                aum_t = t0 if aum_t is None else aum_t
            if es_acorde(pcs):
                continue
            for k in arriba:
                if _ic(k.midi, m.midi) in (1, 2, 6):
                    dis[id(k)] += t1 - t0
                    primero.setdefault(id(k), t0)
        if aum >= larga - EPS:
            otras = sorted({k.midi for k in acomp if (k.midi - m.midi) % 4 == 0
                            and k.midi % 12 != m.midi % 12})
            aumentadas.append(Caso("aumentada suelta", a.compas_de(aum_t),
                                   f"{_nombre(m.midi)} de la melodía con {' '.join(_nombre(x) for x in otras)} "
                                   f"del acompañamiento"))
        if not dis:
            continue
        roce = [k for k in acomp if dis.get(id(k), 0.0) >= larga - EPS and _ic(k.midi, m.midi) in (1, 2)]
        if roce:
            roces.append(Caso("roce largo", a.compas_de(primero[id(roce[0])]),
                              f"{_nombre(m.midi)} de la melodía contra {_nombre(roce[0].midi)} del acompañamiento"))
        sig = linea_sig[id(m)]
        if _resuelve(m, sig) and ind.sonando(sig.t):
            continue                               # apoyatura, retardo, nota de paso o bordadura de la melodía
                                                   # (que resuelva con el acompañamiento sonando, no en el vacío)
        for k in acomp:
            if dis.get(id(k), 0.0) < larga - EPS:
                continue
            if _resuelve(k, _siguiente(k, indice, pulso)):
                continue                           # la del acompañamiento es la que resuelve
            sueltas.append(Caso("disonancia suelta", a.compas_de(primero[id(k)]),
                                f"{_nombre(m.midi)} de la melodía contra {_nombre(k.midi)} del acompañamiento "
                                f"({dis[id(k)] / NEGRA:.1f} negras), sin resolver por grado"))
            break
    return {"disonancia suelta": sueltas, "aumentada suelta": aumentadas, "roce largo": roces}


# --------------------------------------------------------------------------- todo

def medir(a, mel: list[str] | None = None) -> Medida:
    med = Medida(n_compases=len(a.compases))
    for d, f in (("choque de manos", lambda: choques_de_manos(a)), ("grave cerrado", lambda: graves_cerrados(a)),
                 ("séptima abandonada", lambda: septimas_abandonadas(a, mel))):
        r = f()
        med.aplica[d] = r is not None
        med.casos[d] = r or []
    med.aplica["hueco grave"] = True
    med.casos["hueco grave"] = huecos(a)
    r = disonancias(a, mel)
    for d in ("disonancia suelta", "aumentada suelta", "roce largo"):
        med.aplica[d] = r is not None
        med.casos[d] = (r or {}).get(d, [])
    return med


def _caracter(a) -> str:
    from herramientas import analisis_global as gl
    return gl.caracter(gl.negras_por_minuto(a, None)[1])


def comprobar(a, caracter: str | None = None, mel: list[str] | None = None) -> Medida:
    """Añade los avisos de escritura y una tabla a `a` (analisis_musical.Analisis). Devuelve la medida."""
    from herramientas.analisis_global import _rango
    med = medir(a, mel)
    caracter = caracter or _caracter(a)
    umbrales = UMBRALES.get(caracter, UMBRALES["lento"])
    filas = []
    for d in DETECTORES:
        tasa = med.tasa(d)
        if tasa is None:
            continue
        cs = med.compases(d)
        u = umbrales.get(d)
        filas.append(f"| `[{d}]` | {tasa:.1f} % | {'—' if u is None else f'{u:.1f} %'} | "
                     f"{_rango(cs)} |")
        if u is not None and tasa > u and len(cs) >= MIN_AVISO:
            ejemplos = "; ".join(f"c. {c.compas}: {c.texto}" for c in med.casos[d][:4])
            a.aviso(d, f"{len(cs)} compases ({tasa:.0f} %) con «{d}» (P95 de los maestros "
                       f"{'rápidos' if caracter == 'rapido' else 'lentos'}: {u:.1f} %). {ejemplos}.", cs)
    if filas:
        a.tablas.append("## Escritura (G1)\n\n"
                        "Errores de escritura que nombró el juez G1 (`docs/investigacion/errores-escritura-g1.md`). "
                        "Tasa: % de compases con algún caso.\n\n"
                        "| Detector | Tasa | Umbral (P95 maestros) | Compases |\n|---|---:|---:|---|\n"
                        + "\n".join(filas) + "\n")
    return med


def cargar(ly: Path, plan: dict | None = None):
    """Un `Analisis` de la partitura (compila si hace falta). Con plan, solo se usa su pulso (`unidad_tempo`)."""
    from herramientas import analizar as az
    from herramientas import perfil_estilo as pe
    from herramientas.analisis_musical import Analisis
    ev = pe._eventos(Path(ly))
    obra = (plan or {}).get("obra", {})
    minimo = {"obra": {k: obra[k] for k in ("unidad_tempo", "estilo", "caracter") if k in obra}}
    return Analisis(az.construir_partes(ev), ev, minimo, az.Hallazgo)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ly", type=Path)
    ap.add_argument("--plan", type=Path, help="plan.toml (solo se usa el pulso)")
    ap.add_argument("--melodia", nargs="*", help="pentagramas de la melodía (por defecto, el primero que no es piano)")
    ap.add_argument("--todos", action="store_true", help="listar todos los casos, no solo los compases")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    plan = None
    if args.plan:
        import tomllib
        plan = tomllib.loads(args.plan.read_text(encoding="utf-8"))
    a = cargar(args.ly, plan)
    car = _caracter(a)
    med = comprobar(a, car, args.melodia)
    print(f"# Escritura (G1): {args.ly.name} · {med.n_compases} compases · carácter {car}\n")
    for d in DETECTORES:
        tasa = med.tasa(d)
        if tasa is None:
            print(f"- [{d}]: no aplica")
            continue
        print(f"- [{d}]: {tasa:.1f} % de los compases · c. {', '.join(map(str, med.compases(d))) or '—'}")
        if args.todos:
            for c in med.casos[d]:
                print(f"    c. {c.compas}: {c.texto}")
    avisos = [h for h in a.hallazgos if h.comprobacion in DETECTORES]
    print(f"\n{len(avisos)} aviso(s)" + ("" if not avisos else ":"))
    for h in avisos:
        print(f"- **[{h.comprobacion}]** {h.mensaje}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

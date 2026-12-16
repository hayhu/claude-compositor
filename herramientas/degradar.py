"""Degradaciones globales de una partitura, para el banco de discriminación por pares.

Lee los eventos que extrae LilyPond (`<slug>.eventos.tsv`, el mismo origen que
`partitura_texto.py`), los pasa a una partitura por compases y escribe la partitura en texto en
el MISMO formato que `partitura_texto.py`, sin plan. El original y su versión dañada salen por el
mismo camino, así que el formato no delata cuál es cuál. Al escribir se igualan las fuentes:

- pentagramas con nombre canónico y en el mismo orden (solista, Piano m.d., Piano m.i.);
- las dinámicas del piano dicen «Piano», sin repetir la misma indicación;
- solo los tempos que duran ≥ 8 compases (la agógica escrita como cambios de tempo breves,
  rit. o calderones medidos, se quita: unas fuentes la tienen y otras no);
- compases renumerados desde 1; un fragmento empieza con el tempo y la dinámica vigentes.

Degradaciones (cada una de un solo tipo y global, salvo el control local):

    sin-retorno   se corta la vuelta del tema (o se sustituye por otra sección)
    orden-roto    se intercambian dos secciones
    sin-cima      la nota culminante y su entorno, una 8.ª abajo; dinámica aplanada alrededor
    tonal-roto    una sección central, transportada un tritono (no prepara el regreso)
    repeticion    una frase repetida literalmente 2 veces de más
    cuadratura    se quitan los compases de extensión indicados (frases a 4 + 4)
    oompah        el piano de un tramo, como bajo + acorde («oom-pah») sobre la misma armonía
    local         el 10 % de las notas de la melodía, cambiadas por un grado vecino (control)

Uso:

    python herramientas/degradar.py <ly|tsv> --resumen [--compases a-b]
    python herramientas/degradar.py <ly|tsv> [--compases a-b] [--transportar 1:2] \\
        [--tipo sin-retorno --secciones "A=1-24,B=25-40,A2=41-64" --retorno A2] [-o x.md]

Las secciones y los compases de `--tipo` se cuentan dentro del fragmento (desde 1).
Opciones por tipo: --retorno ID [--sustituto ID] · --intercambiar X,Y · --seccion ID ·
--frase a-b [--veces 2] · --quitar "a-b,c-d" · --tramo a-b --metro 6/8 · --fraccion 0.1 --semilla N.
"""
from __future__ import annotations

import argparse
import copy
import random
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from herramientas.analizar import construir_partes, leer_eventos  # noqa: E402
from herramientas.partitura_texto import REGULADOR, _tiempo, texto_pentagrama  # noqa: E402

LETRAS = "CDEFGAB"
NATURAL = [0, 2, 4, 5, 7, 9, 11]
ALT = {-2: "bb", -1: "b", 0: "", 1: "#", 2: "x"}
EPS = 1e-6
TEMPO_MINIMO_COMPASES = 8
FUERTES = {"f", "ff", "fff", "ffff", "sf", "sfz", "fz", "rfz", "sff", "sffz", "fp", "sfp"}


# --------------------------------------------------------------------------- modelo

@dataclass
class Nota:
    pos: float
    dur: float
    midi: int
    letra: int            # 0 = C … 6 = B
    alt: int              # semitonos: -2 … 2
    octava: int           # científica (C4 = do central)
    liga: bool = False
    voz: str = ""         # voz del pentagrama (partitura_texto separa las de ritmo distinto)

    @property
    def nombre(self) -> str:
        return f"{LETRAS[self.letra]}{ALT.get(self.alt, '?')}{self.octava}"

    def transportada(self, pasos: int, semitonos: int) -> "Nota":
        n = copy.copy(self)
        total = self.letra + pasos
        n.letra = total % 7
        n.octava = self.octava + total // 7
        n.midi = self.midi + semitonos
        n.alt = n.midi - (12 * (n.octava + 1) + NATURAL[n.letra])
        if abs(n.alt) > 2:            # grafía imposible: se escribe con la letra más cercana
            n.letra, n.alt, n.octava = grafia(n.midi, sostenidos=n.alt > 0)
        return n


@dataclass
class Silencio:
    pos: float
    dur: float
    voz: str = ""


@dataclass
class Ind:
    tipo: str             # din | reg | tempo
    valor: str | float
    quien: str
    pos: float


@dataclass
class Compas:
    num: int
    long: float
    partes: dict[str, list] = field(default_factory=dict)
    ind: list[Ind] = field(default_factory=list)
    tempo_ini: float | None = None        # tempo vigente al empezar el compás (para empalmar)


@dataclass
class Pieza:
    partes: list[tuple[str, str]]            # (pentagrama, etiqueta), en orden de escritura
    solo: list[str]                          # pentagramas de la melodía
    der: str | None                          # piano, mano derecha
    izq: str | None                          # piano, mano izquierda
    compases: list[Compas]

    def copia(self) -> "Pieza":
        return copy.deepcopy(self)

    def notas(self, pent: str):
        for c in self.compases:
            for e in c.partes.get(pent, []):
                if isinstance(e, Nota):
                    yield c, e


def grafia(midi: int, sostenidos: bool = True) -> tuple[int, int, int]:
    """(letra, alteración, octava) de una altura sin contexto."""
    pc = midi % 12
    if pc in NATURAL:
        letra, alt = NATURAL.index(pc), 0
    elif sostenidos:
        letra, alt = NATURAL.index(pc - 1), 1
    else:
        letra, alt = NATURAL.index((pc + 1) % 12), -1
    octava = (midi - NATURAL[letra] - alt) // 12 - 1
    return letra, alt, octava


# --------------------------------------------------------------------------- lectura

def _etiqueta(parte, etiquetas: dict[str, str] | None) -> str:
    if etiquetas and parte.pentagrama in etiquetas:
        return etiquetas[parte.pentagrama]
    et = parte.etiqueta
    if " [" in et:
        et = et.split(" [")[0]
    return et


def cargar(tsv: Path, etiquetas: dict[str, str] | None = None, tempo: float | None = None) -> Pieza:
    """Pieza a partir de los eventos. `etiquetas`: pentagrama → «Violín», «Piano (m.d.)»…
    (para fuentes con nombres no canónicos). `tempo`: negras por minuto si la fuente no lo da."""
    eventos = leer_eventos(tsv, anacrusa=False)     # la anacrusa, dentro del c. 1 (posición negativa), como se reescribe
    partes = construir_partes(eventos)
    etiqueta = {p.pentagrama: _etiqueta(p, etiquetas) for p in partes}
    etiqueta = {k: v for k, v in etiqueta.items() if v}
    ligas = {(e.pentagrama, round(e.t, 6)) for e in eventos if e.tipo == "liga"}

    der = next((p for p, et in etiqueta.items() if et == "Piano (m.d.)"), None)
    izq = next((p for p, et in etiqueta.items() if et == "Piano (m.i.)"), None)
    solo = [p for p, et in etiqueta.items() if not et.startswith("Piano")]
    orden = solo + [p for p in (der, izq) if p]
    for p in etiqueta:                      # otros pentagramas (cuarteto…), al final
        if p not in orden:
            orden.append(p)

    compases: dict[int, Compas] = {}

    def compas(e) -> Compas:
        if e.compas not in compases:
            compases[e.compas] = Compas(e.compas, e.long_compas)
        return compases[e.compas]

    def quien(pent: str) -> str:
        return etiqueta[pent] if pent in solo else "Piano"

    for e in eventos:
        if e.gracia:
            continue
        if e.tipo == "nota" and e.pentagrama in etiqueta:
            midi, nom, alt, octv, dur = e.valores[:5]
            n = Nota(e.pos, float(dur), int(midi), int(nom), int(alt), int(octv) + 4,
                     (e.pentagrama, round(e.t, 6)) in ligas, e.voz)
            compas(e).partes.setdefault(e.pentagrama, []).append(n)
        elif e.tipo == "silencio" and e.pentagrama in etiqueta:
            compas(e).partes.setdefault(e.pentagrama, []).append(Silencio(e.pos, float(e.valores[0]), e.voz))
        elif e.tipo == "multi" and e.pentagrama in etiqueta:
            k = max(1, round(float(e.valores[0]) / e.long_compas)) if e.long_compas else 1
            for i in range(k):
                c = compases.setdefault(e.compas + i, Compas(e.compas + i, e.long_compas))
                c.partes.setdefault(e.pentagrama, []).append(Silencio(0.0, e.long_compas, e.voz))
        elif e.tipo == "dinamica":
            compas(e).ind.append(Ind("din", e.valores[0], quien(e.pentagrama), _pos(e)))
        elif (e.tipo, e.valores[0] if e.valores else "") in REGULADOR:
            simbolo = REGULADOR[(e.tipo, e.valores[0])]
            if not simbolo.endswith("!"):
                compas(e).ind.append(Ind("reg", simbolo, quien(e.pentagrama), _pos(e)))
        elif e.tipo == "tempo":
            bpm = round(float(e.valores[0]) * float(e.valores[1]) / 0.25)
            compas(e).ind.append(Ind("tempo", bpm, "", _pos(e)))

    ultimo = max(compases) if compases else 0
    lista, largo = [], 1.0
    for n in range(1, ultimo + 1):
        c = compases.get(n) or Compas(n, largo)
        largo = c.long or largo
        lista.append(c)
    pieza = Pieza([(p, etiqueta[p]) for p in orden], solo, der, izq, lista)
    if tempo and not any(i.tipo == "tempo" for c in lista for i in c.ind):
        lista[0].ind.insert(0, Ind("tempo", round(tempo), "", 0.0))
    anotar_tempos(lista)
    return pieza


def anotar_tempos(compases: list[Compas]) -> None:
    bpm = None
    for c in compases:
        c.tempo_ini = bpm
        for i in sorted((i for i in c.ind if i.tipo == "tempo"), key=lambda i: i.pos):
            bpm = i.valor


def reponer_tempos(compases: list[Compas]) -> None:
    """Tras cortar o reordenar: cada compás empieza con el tempo que tenía en la fuente."""
    vigente = None
    for c in compases:
        tiene = any(i.tipo == "tempo" and i.pos < EPS for i in c.ind)
        if not tiene and c.tempo_ini is not None and c.tempo_ini != vigente:
            c.ind.insert(0, Ind("tempo", c.tempo_ini, "", 0.0))
        tempos = sorted((i for i in c.ind if i.tipo == "tempo"), key=lambda i: i.pos)
        vigente = tempos[-1].valor if tempos else (c.tempo_ini if c.tempo_ini is not None else vigente)


def _pos(e) -> float:
    return e.pos + e.long_compas if e.pos < 0 and e.long_compas else e.pos


# --------------------------------------------------------------------------- escritura

def _tempos_estables(compases: list[Compas]) -> dict[int, list[Ind]]:
    """Índice de compás → tempos que se escriben: el primero y los que duran ≥ 8 compases."""
    cambios = [(i, ind) for i, c in enumerate(compases) for ind in c.ind if ind.tipo == "tempo"]
    if not cambios:
        return {}
    escritos = [cambios[0]]
    for k, (i, ind) in enumerate(cambios[1:], 1):
        fin = cambios[k + 1][0] if k + 1 < len(cambios) else len(compases)
        if fin - i >= TEMPO_MINIMO_COMPASES and ind.valor != escritos[-1][1].valor:
            escritos.append((i, ind))
    res: dict[int, list[Ind]] = defaultdict(list)
    for i, ind in escritos:
        res[i].append(ind)
    return res


def a_texto(p: Pieza, titulo: str = "") -> str:
    tempos = _tempos_estables(p.compases)
    lineas = [f"# Partitura en texto{': ' + titulo if titulo else ''}", "",
              "> Alturas absolutas (C4 = do central).",
              "> Tras cada nota, su duración en negras; `[...]` es un acorde; `—` un silencio;",
              "> `~` una nota ligada a la siguiente. «t.» es el tiempo del compás (1 = primero).",
              "> ` ‖ ` separa las voces de un mismo pentagrama (de la más aguda a la más grave): cada una suma el compás.",
              ""]
    for i, c in enumerate(p.compases):
        lineas.append(f"**c. {i + 1}**")
        for pent, et in p.partes:
            evs = []
            for e in c.partes.get(pent, []):
                if isinstance(e, Nota):
                    evs.append({"tipo": "nota", "pos": e.pos, "dur": e.dur, "midi": e.midi,
                                "nombre": e.nombre, "liga": e.liga, "voz": e.voz})
                else:
                    evs.append({"tipo": "silencio", "pos": e.pos, "dur": e.dur, "voz": e.voz})
            longitud = c.long if i < len(p.compases) - 1 else None
            lineas.append(f"- {et}: {texto_pentagrama(evs, i + 1, longitud)}")
        textos: list[str] = []
        for ind in tempos.get(i, []) + [x for x in c.ind if x.tipo != "tempo"]:
            if ind.tipo == "tempo":
                t = f"♩ = {ind.valor} (t. {_tiempo(ind.pos)})"
            else:
                t = f"{ind.valor} ({ind.quien}, t. {_tiempo(ind.pos)})"
            if t not in textos:
                textos.append(t)
        if textos:
            lineas.append(f"- Indicaciones: {'; '.join(textos)}")
        lineas.append("")
    return "\n".join(lineas)


# --------------------------------------------------------------------------- utilidades

def fragmento(p: Pieza, a: int, b: int) -> Pieza:
    """Compases a–b (numeración de la pieza), con el tempo y la dinámica vigentes al empezar."""
    q = p.copia()
    previos, q.compases = q.compases[:a - 1], q.compases[a - 1:b]
    tempo = next((i for c in reversed(previos) for i in reversed(c.ind) if i.tipo == "tempo"), None)
    primero = q.compases[0]
    if tempo and not any(i.tipo == "tempo" and i.pos < EPS for i in primero.ind):
        primero.ind.insert(0, Ind("tempo", tempo.valor, "", 0.0))
    # Dinámica vigente de cada parte, en su primera nota, si el fragmento no la trae antes.
    vigente: dict[str, str] = {}
    for c in previos:
        for i in c.ind:
            if i.tipo == "din":
                vigente[i.quien] = i.valor
    for quien, valor in vigente.items():
        pents = [pe for pe, et in q.partes if (et if pe in q.solo else "Piano") == quien]
        for k, c in enumerate(q.compases):
            notas = [e for pe in pents for e in c.partes.get(pe, []) if isinstance(e, Nota)]
            dins = [i for i in c.ind if i.tipo == "din" and i.quien == quien]
            if notas:
                pos = min(n.pos for n in notas)
                if not any(i.pos <= pos + EPS for i in dins):
                    c.ind.append(Ind("din", valor, quien, _pos_positiva(pos, c)))
                break
            if dins:
                break
    return q


def _pos_positiva(pos: float, c: Compas) -> float:
    return pos + c.long if pos < 0 else pos


def sin_ligas_al_final(c: Compas) -> None:
    for evs in c.partes.values():
        for e in evs:
            if isinstance(e, Nota) and e.pos + e.dur >= c.long - EPS:
                e.liga = False


def unir(bloques: list[list[Compas]]) -> list[Compas]:
    """Concatena bloques de compases (copias) y quita las ligaduras que cruzan cada empalme."""
    res: list[Compas] = []
    for k, bloque in enumerate(bloques):
        bloque = copy.deepcopy(bloque)
        if res and bloque:
            sin_ligas_al_final(res[-1])
        res.extend(bloque)
    reponer_tempos(res)
    return res


def parse_rango(texto: str) -> tuple[int, int]:
    a, _, b = texto.partition("-")
    return int(a), int(b or a)


def parse_secciones(texto: str) -> dict[str, tuple[int, int]]:
    res = {}
    for trozo in texto.split(","):
        nombre, _, rango = trozo.strip().partition("=")
        res[nombre.strip()] = parse_rango(rango.strip())
    return res


def transportar(p: Pieza, pasos: int, semitonos: int, compases: range | None = None) -> Pieza:
    q = p.copia()
    indices = compases if compases is not None else range(len(q.compases))
    for i in indices:
        c = q.compases[i]
        for pent, evs in c.partes.items():
            c.partes[pent] = [e.transportada(pasos, semitonos) if isinstance(e, Nota) else e for e in evs]
    return q


def _bloques(p: Pieza, secciones: dict[str, tuple[int, int]]):
    """Las secciones, en orden, y los tramos sin sección entre ellas (con nombre «_n»)."""
    orden = sorted(secciones.items(), key=lambda kv: kv[1][0])
    res, cursor = [], 1
    for nombre, (a, b) in orden:
        if a > cursor:
            res.append((f"_{cursor}", (cursor, a - 1)))
        res.append((nombre, (a, b)))
        cursor = b + 1
    if cursor <= len(p.compases):
        res.append((f"_{cursor}", (cursor, len(p.compases))))
    return res


# --------------------------------------------------------------------------- degradaciones

def sin_retorno(p: Pieza, secciones, retorno: str, sustituto: str | None = None) -> Pieza:
    q = p.copia()
    bloques = []
    for nombre, (a, b) in _bloques(p, secciones):
        if nombre == retorno:
            if sustituto:
                sa, sb = secciones[sustituto]
                largo = min(b - a + 1, sb - sa + 1)
                bloques.append(p.compases[sa - 1:sa - 1 + largo])
            continue
        bloques.append(p.compases[a - 1:b])
    q.compases = unir(bloques)
    return q


def orden_roto(p: Pieza, secciones, x: str, y: str) -> Pieza:
    q = p.copia()
    lista = _bloques(p, secciones)
    nombres = [n for n, _ in lista]
    i, j = nombres.index(x), nombres.index(y)
    lista[i], lista[j] = lista[j], lista[i]
    q.compases = unir([p.compases[a - 1:b] for _, (a, b) in lista])
    return q


def cima(p: Pieza) -> tuple[int, Nota]:
    """Compás (índice) y nota culminante de la melodía: la más aguda; si empata, la más larga."""
    pents = p.solo or [p.der]
    mejor = None
    for pent in pents:
        for i, c in enumerate(p.compases):
            for e in c.partes.get(pent, []):
                if isinstance(e, Nota):
                    clave = (e.midi, e.dur)
                    if mejor is None or clave > mejor[0]:
                        mejor = (clave, i, e)
    return mejor[1], mejor[2]


def sin_cima(p: Pieza, antes: int = 1, despues: int = 3, radio_dinamica: int = 6) -> Pieza:
    """La nota culminante (la más aguda de la melodía) y su entorno, una 8.ª abajo: cada compás
    donde suena, desde 1 compás antes hasta 3 después, si el compás entero cabe una 8.ª abajo en el
    ámbito de la melodía. Si la culminante vuelve (un da capo), se baja en cada vuelta. Alrededor
    (±6 compases), f y ff pasan a mf y se quitan los reguladores de crescendo."""
    q = p.copia()
    pents = q.solo or [q.der]
    _, nota = cima(p)
    minimo = min(e.midi for pe in pents for _, e in q.notas(pe))
    con_cima = [i for i, c in enumerate(q.compases)
                if any(isinstance(e, Nota) and e.midi == nota.midi for pe in pents for e in c.partes.get(pe, []))]
    bajar = {j for i in con_cima for j in range(max(0, i - antes), min(len(q.compases), i + despues + 1))}
    for j in sorted(bajar):
        c = q.compases[j]
        notas = [e for pe in pents for e in c.partes.get(pe, []) if isinstance(e, Nota)]
        if not notas:
            continue
        entero = min(n.midi for n in notas) - 12 >= minimo
        # Si el compás no cabe entero, solo bajan sus notas más agudas (≥ culminante − 6.ª M).
        bajar_nota = (lambda e: True) if entero else (lambda e: e.midi >= nota.midi - 9 and e.midi - 12 >= minimo)
        for pe in pents:
            c.partes[pe] = [e.transportada(-7, -12) if isinstance(e, Nota) and bajar_nota(e) else e
                            for e in c.partes.get(pe, [])]
    zona = {j for i in con_cima for j in range(max(0, i - radio_dinamica), min(len(q.compases), i + radio_dinamica + 1))}
    for j in zona:
        c = q.compases[j]
        nuevas = []
        for ind in c.ind:
            if ind.tipo == "reg" and ind.valor == "<":
                continue
            if ind.tipo == "din" and ind.valor in FUERTES:
                ind = Ind("din", "mf", ind.quien, ind.pos)
            nuevas.append(ind)
        c.ind = nuevas
    return q


def tonal_roto(p: Pieza, secciones, seccion: str) -> Pieza:
    """La sección, un tritono arriba o abajo (la dirección que deja la melodía en su ámbito),
    con la grafía que pide menos alteraciones."""
    a, b = secciones[seccion]
    pents = p.solo or [p.der]
    alturas = [e.midi for pe in pents for _, e in p.notas(pe)]
    lo, hi = min(alturas), max(alturas)
    sec = [e.midi for pe in pents for c in p.compases[a - 1:b] for e in c.partes.get(pe, [])
           if isinstance(e, Nota)]

    def fuera(s: int) -> int:
        return sum(1 for m in sec if not lo - 2 <= m + s <= hi + 2)

    s = 6 if fuera(6) <= fuera(-6) else -6
    mejor = None
    for pasos in ((3, 4) if s > 0 else (-3, -4)):
        q = transportar(p, pasos, s, range(a - 1, b))
        coste = sum(abs(e.alt) for pe, _ in q.partes for c in q.compases[a - 1:b]
                    for e in c.partes.get(pe, []) if isinstance(e, Nota))
        if mejor is None or coste < mejor[0]:
            mejor = (coste, q)
    q = mejor[1]
    sin_ligas_al_final(q.compases[a - 2]) if a >= 2 else None
    sin_ligas_al_final(q.compases[b - 1])
    return q


def repeticion(p: Pieza, a: int, b: int, veces: int = 2) -> Pieza:
    q = p.copia()
    frase = p.compases[a - 1:b]
    copias = []
    for _ in range(veces):
        bloque = copy.deepcopy(frase)
        for c in bloque:
            c.ind = [i for i in c.ind if i.tipo != "tempo"]
        copias.append(bloque)
    q.compases = unir([p.compases[:b]] + copias + [p.compases[b:]])
    # La última copia conserva las ligaduras de la frase original hacia el compás siguiente.
    for c_orig, c_copia in zip(frase[-1:], q.compases[b + (veces - 1) * len(frase) + len(frase) - 1:][:1]):
        for pent, evs in c_orig.partes.items():
            for e_o, e_c in zip(evs, c_copia.partes.get(pent, [])):
                if isinstance(e_o, Nota) and isinstance(e_c, Nota):
                    e_c.liga = e_o.liga
    return q


def cuadratura(p: Pieza, quitar: list[tuple[int, int]]) -> Pieza:
    q = p.copia()
    fuera = {i for a, b in quitar for i in range(a, b + 1)}
    bloques, actual = [], []
    for i, c in enumerate(p.compases, 1):
        if i in fuera:
            if actual:
                bloques.append(actual)
                actual = []
        else:
            actual.append(c)
    if actual:
        bloques.append(actual)
    q.compases = unir(bloques)
    return q


METROS = {  # (duración del pulso, figura del bajo y de cada acorde, plantilla por pulso)
    "2/4": (0.25, ["b", "a"]),
    "3/4": (0.25, None),
    "4/4": (0.25, None),
    "3/8": (0.375, ["b", "a", "a"]),
    "6/8": (0.375, ["b", "a", "a"]),
    "9/8": (0.375, ["b", "a", "a"]),
    "12/8": (0.375, ["b", "a", "a"]),
}


def _sonando(c: Compas, pents: list[str], ini: float, fin: float) -> list[Nota]:
    return [e for pe in pents for e in c.partes.get(pe, [])
            if isinstance(e, Nota) and e.pos < fin - EPS and e.pos + e.dur > ini + EPS]


def oompah(p: Pieza, a: int, b: int, metro: str) -> Pieza:
    """El piano de los compases a–b, como bajo en el pulso y acordes en las demás partes
    (vals «oom-pah-pah», 2/4 «oom-pah», 6/8 bajo–acorde–acorde por pulso). Misma armonía:
    en cada pulso, el bajo es la nota más grave del piano que suena y el acorde, las demás
    clases de altura, en posición cerrada en el registro medio de la mano derecha."""
    q = p.copia()
    piano = [x for x in (q.der, q.izq) if x]
    der_notas = [e.midi for i in range(a - 1, b) for e in q.compases[i].partes.get(q.der, [])
                 if isinstance(e, Nota)]
    centro = sorted(der_notas)[len(der_notas) // 2] if der_notas else 64
    centro = min(max(centro, 57), 69)
    previo: list[Nota] = []
    for i in range(a - 1, b):
        c = q.compases[i]
        pulso, plantilla = METROS[metro]
        npulsos = max(1, round(c.long / pulso))
        nueva_der, nueva_izq = [], []
        for k in range(npulsos):
            ini, fin = k * pulso, (k + 1) * pulso
            notas = _sonando(c, piano, ini, fin) or previo
            previo = notas
            if not notas:
                nueva_der.append(Silencio(ini, pulso))
                nueva_izq.append(Silencio(ini, pulso))
                continue
            en_ataque = [n for n in notas if n.pos <= ini + EPS] or notas
            bajo = min(en_ataque, key=lambda n: n.midi)
            grafias = {n.midi % 12: n for n in notas}
            # Las clases de altura que más suenan en el pulso (sin notas de paso breves): hasta 3,
            # sin la del bajo; si quedan menos de 3, se añade la del bajo (acorde completo).
            peso: Counter = Counter()
            for n in notas:
                peso[n.midi % 12] += min(fin, n.pos + n.dur) - max(ini, n.pos) + (0.01 if n in en_ataque else 0)
            otras = [pc for pc, _ in peso.most_common() if pc != bajo.midi % 12][:3]
            if len(otras) < 3:
                otras.append(bajo.midi % 12)
            pcs = otras
            acorde = []
            for pc in pcs:
                base = grafias[pc]
                m = centro - 6 + (pc - (centro - 6)) % 12
                acorde.append(base.transportada(7 * ((m - base.midi) // 12), m - base.midi))
            bajo_n = copy.copy(bajo)
            while bajo_n.midi >= 53:              # el bajo, por debajo de fa3
                bajo_n = bajo_n.transportada(-7, -12)
            bajo_n.liga = False
            if plantilla is None:                  # 3/4 y 4/4: un tiempo por figura
                fuerte = k == 0 or (metro == "4/4" and k == 2)
                partes = [("b", ini, pulso)] if fuerte else [("a", ini, pulso)]
            else:
                sub = pulso / len(plantilla)
                partes = [(f, ini + j * sub, sub) for j, f in enumerate(plantilla)]
            for f, pos, dur in partes:
                if f == "b":
                    n = copy.copy(bajo_n)
                    n.pos, n.dur, n.voz = pos, dur, ""      # la textura nueva es una sola voz
                    nueva_izq.append(n)
                    nueva_der.append(Silencio(pos, dur))
                else:
                    for n0 in acorde:
                        n = copy.copy(n0)
                        n.pos, n.dur, n.liga, n.voz = pos, dur, False, ""
                        nueva_der.append(n)
                    nueva_izq.append(Silencio(pos, dur))
        if q.der:
            c.partes[q.der] = nueva_der
        if q.izq:
            c.partes[q.izq] = nueva_izq
    if a >= 2:
        sin_ligas_al_final(q.compases[a - 2])
    return q


def local(p: Pieza, fraccion: float = 0.10, semilla: int = 1) -> Pieza:
    """El 10 % de las notas de la melodía (la más aguda de cada ataque; sin la primera ni las dos
    últimas medidas, ni notas ligadas), cambiadas por el grado vecino de arriba o de abajo de la
    escala local (las 7 clases de altura más largas en ±2 compases, en todas las partes)."""
    q = p.copia()
    rnd = random.Random(semilla)
    pents = q.solo or [q.der]
    candidatas = []
    for i, c in enumerate(q.compases):
        if i == 0 or i >= len(q.compases) - 2:
            continue
        for pe in pents:
            por_ataque = defaultdict(list)
            for e in c.partes.get(pe, []):
                if isinstance(e, Nota):
                    por_ataque[round(e.pos, 6)].append(e)
            for notas in por_ataque.values():
                n = max(notas, key=lambda x: x.midi)
                candidatas.append((i, n))
    # Fuera las ligadas y las que continúan una ligadura.
    ligadas = set()
    previo = {}
    for i, c in enumerate(q.compases):
        for pe in pents:
            for e in sorted((x for x in c.partes.get(pe, []) if isinstance(x, Nota)), key=lambda x: x.pos):
                ant = previo.get(pe)
                if ant is not None and ant.liga and ant.midi == e.midi:
                    ligadas.add(id(e))
                if e.liga:
                    ligadas.add(id(e))
                previo[pe] = e
    candidatas = [(i, n) for i, n in candidatas if id(n) not in ligadas]
    k = max(1, round(fraccion * len(candidatas)))
    for i, n in rnd.sample(candidatas, k):
        peso: Counter = Counter()
        for j in range(max(0, i - 2), min(len(q.compases), i + 3)):
            for evs in q.compases[j].partes.values():
                for e in evs:
                    if isinstance(e, Nota):
                        peso[e.midi % 12] += e.dur
        escala = sorted(pc for pc, _ in peso.most_common(7))
        sentido = rnd.choice((1, -1))
        m = n.midi + sentido
        while m % 12 not in escala and abs(m - n.midi) < 3:
            m += sentido
        if m % 12 not in escala:
            m = n.midi + 2 * sentido
        nueva = n.transportada(sentido, m - n.midi)
        if abs(nueva.alt) > 1:
            nueva = n.transportada(2 * sentido, m - n.midi) if abs(m - n.midi) > 2 else nueva
        n.midi, n.letra, n.alt, n.octava = nueva.midi, nueva.letra, nueva.alt, nueva.octava
    return q


# --------------------------------------------------------------------------- resumen

def duracion(p: Pieza) -> float:
    """Segundos al tempo escrito (con todos los cambios de tempo, también los breves)."""
    bpm, total = 60.0, 0.0
    for c in p.compases:
        cambios = sorted((i.pos, float(i.valor)) for i in c.ind if i.tipo == "tempo")
        t0 = 0.0
        for pos, nuevo in cambios:
            total += (pos - t0) * 4 * 60 / bpm
            t0, bpm = pos, nuevo
        total += (c.long - t0) * 4 * 60 / bpm
    return total


def resumen(p: Pieza) -> str:
    """Mapa compacto, un compás por línea: notas de la melodía, bajo del piano, dinámicas y
    «= c. N» cuando la melodía repite exactamente un compás anterior (para encontrar regresos)."""
    pents = p.solo or [p.der]
    vistos: dict[tuple, int] = {}
    lineas = []
    for i, c in enumerate(p.compases, 1):
        mel = sorted((e for pe in pents for e in c.partes.get(pe, []) if isinstance(e, Nota)),
                     key=lambda e: (e.pos, -e.midi))
        firma = tuple((round(e.pos, 4), round(e.dur, 4), e.midi) for e in mel)
        igual = f" = c.{vistos[firma]}" if firma and firma in vistos else ""
        if firma and firma not in vistos:
            vistos[firma] = i
        bajo = [e for pe in (p.izq, p.der) if pe for e in c.partes.get(pe, []) if isinstance(e, Nota)]
        b = min(bajo, key=lambda e: (e.pos, e.midi)).nombre if bajo else "-"
        dins = " ".join(str(x.valor) for x in c.ind if x.tipo in ("din", "tempo"))
        texto = " ".join(e.nombre for e in mel[:8]) + (" …" if len(mel) > 8 else "")
        lineas.append(f"{i:4d} | {texto:<44} | {b:<5} | {dins}{igual}")
    return "\n".join(lineas)


# --------------------------------------------------------------------------- CLI

def eventos_de(fuente: Path) -> Path:
    if fuente.suffix == ".tsv":
        return fuente
    from herramientas.compilar import carpeta_salida, compilar
    carpeta = carpeta_salida(fuente)
    tsv = carpeta / f"{fuente.stem}.eventos.tsv"
    if not tsv.exists() or tsv.stat().st_mtime < fuente.stat().st_mtime:
        compilar(fuente, eventos=True, audio=False, carpeta=carpeta)
    return tsv


def degradar(p: Pieza, tipo: str, **op) -> Pieza:
    sec = op.get("secciones") or {}
    if tipo == "sin-retorno":
        return sin_retorno(p, sec, op["retorno"], op.get("sustituto"))
    if tipo == "orden-roto":
        x, y = op["intercambiar"]
        return orden_roto(p, sec, x, y)
    if tipo == "sin-cima":
        return sin_cima(p)
    if tipo == "tonal-roto":
        return tonal_roto(p, sec, op["seccion"])
    if tipo == "repeticion":
        a, b = op["frase"]
        return repeticion(p, a, b, op.get("veces", 2))
    if tipo == "cuadratura":
        return cuadratura(p, op["quitar"])
    if tipo == "oompah":
        a, b = op["tramo"]
        return oompah(p, a, b, op["metro"])
    if tipo == "local":
        return local(p, op.get("fraccion", 0.10), op.get("semilla", 1))
    raise SystemExit(f"Tipo desconocido: {tipo}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("fuente", type=Path, help=".ly o .eventos.tsv")
    ap.add_argument("--compases", help="fragmento a-b (numeración de la fuente)")
    ap.add_argument("--transportar", help="pasos:semitonos, p. ej. 1:2 (una 2.ª mayor arriba)")
    ap.add_argument("--resumen", action="store_true")
    ap.add_argument("--tipo")
    ap.add_argument("--secciones")
    ap.add_argument("--retorno")
    ap.add_argument("--sustituto")
    ap.add_argument("--intercambiar")
    ap.add_argument("--seccion")
    ap.add_argument("--frase")
    ap.add_argument("--veces", type=int, default=2)
    ap.add_argument("--quitar")
    ap.add_argument("--tramo")
    ap.add_argument("--metro")
    ap.add_argument("--fraccion", type=float, default=0.10)
    ap.add_argument("--semilla", type=int, default=1)
    ap.add_argument("--tempo", type=float, help="negras por minuto si la fuente no da tempo")
    ap.add_argument("--etiquetas", help='pentagrama=etiqueta,…; p. ej. "up=Piano (m.d.),down=Piano (m.i.)"')
    ap.add_argument("-o", "--salida", type=Path)
    args = ap.parse_args(argv)

    etiquetas = dict(x.split("=", 1) for x in args.etiquetas.split(",")) if args.etiquetas else None
    p = cargar(eventos_de(args.fuente.resolve()), etiquetas, tempo=args.tempo)
    if args.compases:
        p = fragmento(p, *parse_rango(args.compases))
    if args.transportar:
        pasos, semis = (int(x) for x in args.transportar.split(":"))
        p = transportar(p, pasos, semis)
    if args.resumen:
        print(resumen(p))
        return 0
    if args.tipo:
        p = degradar(p, args.tipo, secciones=parse_secciones(args.secciones) if args.secciones else {},
                     retorno=args.retorno, sustituto=args.sustituto,
                     intercambiar=args.intercambiar.split(",") if args.intercambiar else None,
                     seccion=args.seccion, frase=parse_rango(args.frase) if args.frase else None,
                     veces=args.veces,
                     quitar=[parse_rango(x) for x in args.quitar.split(",")] if args.quitar else None,
                     tramo=parse_rango(args.tramo) if args.tramo else None, metro=args.metro,
                     fraccion=args.fraccion, semilla=args.semilla)
    texto = a_texto(p)
    if args.salida:
        args.salida.write_text(texto, encoding="utf-8")
        print(args.salida)
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(texto)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

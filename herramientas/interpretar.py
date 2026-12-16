"""Intérprete: convierte el MIDI «de organillo» de LilyPond en una interpretación humana.

El MIDI de LilyPond tiene el tempo rígido (solo los escalones de `\\tempoOculto`), las notas
pegadas a la rejilla y una velocidad plana por dinámica (en nuestras partituras, el piano a 90
de principio a fin: las dinámicas están en un contexto aparte y no le llegan). Este módulo lee
ese MIDI, y si los hay los eventos de la partitura (`<obra>.eventos.tsv`) y el plan, y escribe
un MIDI «interpretado» con:

1. dinámica de frase: arco hacia la culminante y relajación en la cadencia (Todd 1992; regla
   «phrase arch» de Director Musices), acento métrico leve, «agudo, más fuerte», notas largas
   de la melodía por encima y la melodía siempre 8–15 puntos sobre el acompañamiento, que además
   se recoge en f/ff y en la figuración densa (la melodía conserva su velocidad);
2. agógica: un mapa de tempo global (todas las pistas comparten el rubato) con el arco de
   tempo de cada frase, el ritardando de cadencia (curva de Friberg y Sundberg 1999, más honda
   en la final), el respiro antes de cada frase y la vuelta al pulso; el rubato «devuelve» el
   tiempo robado: el cuerpo de la obra dura lo mismo que el original;
3. articulación: legato con solape de unos milisegundos bajo ligadura, staccato corto y el
   resto entre el 85 y el 95 % de su valor;
4. microtiempo: la melodía unos ms por delante o por detrás del piano según el carácter, los
   acordes del piano arpegiados del grave al agudo (10–25 ms) y un jitter pequeño con semilla;
5. pedal: si la partitura lo trae, se «sincopa» (se suelta al tocar la armonía nueva y se
   vuelve a pisar ~150 ms después); si no, se genera por cambio de armonía del plan;
6. cuerda: expresión continua (CC11) con «messa di voce» y los reguladores dentro de las notas
   largas, y vibrato (CC1) que entra con retraso en las notas largas.

La interpretación sigue la forma (sección 10 del informe):
- cada frontera de frase tiene un **nivel**: 1 frase, 2 período (cadencia conclusiva dentro de la
  sección), 3 sección del plan, 4 final de obra; la hondura del ritardando, su largo y el respiro
  crecen con el nivel (Todd 1985; Penel y Drake 1998; Friberg 1995). Sin plan, las secciones salen
  de la segmentación por novedad de `analisis_forma.py` y las frases son de 4 compases;
- cada sección tiene un **perfil agógico** según su carácter: danza (pulso firme, sin rubato de
  frase y respiros solo en las cadencias), vals (el 1.er tiempo apoyado y el 2.º anticipado, sutil),
  normal, cantabile (más rubato de frase), rapsódico (cadencias del solista) y stretta (sin rubato y
  con un techo de tempo de +15 % sobre el tempo de la obra);
- el **clímax** del plan tiene su arco: crescendo desde su sección, empuje hacia él y un ensanche
  breve en la cima;
- encima del arco de cada frase, un arco suave de sección (el modelo jerárquico de Todd).

Uso:
    python herramientas/interpretar.py salida/<obra>/<obra>.mid [--plan obras/<obra>/plan.toml]
        [--eventos salida/<obra>/<obra>.eventos.tsv] [-o salida.mid] [--semilla 2026]

Si no se da --eventos, se busca `<nombre>.eventos.tsv` junto al MIDI. Sin eventos se usan las
velocidades del MIDI y se deducen las articulaciones de las duraciones; sin plan, las frases se
cortan cada 4 compases y la melodía es la cuerda. Las reglas y sus fuentes están en
docs/investigacion/interpretacion-y-sonido.md.
"""

from __future__ import annotations

import argparse
import bisect
import math
import random
import re
import struct
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# =========================================================================== MIDI: lectura y escritura


@dataclass
class EventoMidi:
    """Un evento con tiempo absoluto en ticks.

    `datos` es el mensaje completo: estado + datos para los de canal; FF tipo + carga para los
    meta (sin la longitud); F0/F7 + carga para los sysex (sin la longitud)."""
    tick: int
    datos: bytes

    @property
    def estado(self) -> int:
        return self.datos[0]

    @property
    def es_meta(self) -> bool:
        return self.datos[0] == 0xFF

    @property
    def tipo_meta(self) -> int | None:
        return self.datos[1] if self.es_meta else None

    @property
    def es_canal(self) -> bool:
        return self.datos[0] < 0xF0

    @property
    def canal(self) -> int:
        return self.datos[0] & 0x0F

    @property
    def tipo(self) -> int:
        """Nibble alto del estado (0x80 nota off, 0x90 nota on, 0xB0 CC, 0xC0 programa…)."""
        return self.datos[0] & 0xF0 if self.es_canal else self.datos[0]

    @property
    def es_nota_on(self) -> bool:
        return self.es_canal and self.tipo == 0x90 and self.datos[2] > 0

    @property
    def es_nota_off(self) -> bool:
        return self.es_canal and (self.tipo == 0x80 or (self.tipo == 0x90 and self.datos[2] == 0))


@dataclass
class Midi:
    formato: int
    division: int                       # ticks por negra
    pistas: list[list[EventoMidi]] = field(default_factory=list)


def _leer_vlq(d: bytes, p: int) -> tuple[int, int]:
    v = 0
    while True:
        b = d[p]
        p += 1
        v = (v << 7) | (b & 0x7F)
        if b < 0x80:
            return v, p


def _vlq(v: int) -> bytes:
    if v < 0:
        raise ValueError("tiempo delta negativo")
    partes = [v & 0x7F]
    v >>= 7
    while v:
        partes.append((v & 0x7F) | 0x80)
        v >>= 7
    return bytes(reversed(partes))


def leer_midi(origen: Path | bytes) -> Midi:
    d = origen if isinstance(origen, (bytes, bytearray)) else Path(origen).read_bytes()
    if d[:4] != b"MThd":
        raise ValueError("no es un fichero MIDI (falta MThd)")
    largo, formato, n, division = struct.unpack(">IHHH", d[4:14])
    if division & 0x8000:
        raise ValueError("división SMPTE no admitida")
    midi = Midi(formato, division)
    pos = 8 + largo
    while pos + 8 <= len(d) and len(midi.pistas) < n:
        etiqueta, ln = struct.unpack(">4sI", d[pos:pos + 8])
        pos += 8
        fin = pos + ln
        if etiqueta != b"MTrk":
            pos = fin
            continue
        p, t, corriente, eventos = pos, 0, None, []
        while p < fin:
            delta, p = _leer_vlq(d, p)
            t += delta
            st = d[p]
            if st < 0x80:
                if corriente is None:
                    raise ValueError("estado en curso sin estado previo")
                st = corriente
            else:
                p += 1
            if st == 0xFF:
                tipo = d[p]
                l, p = _leer_vlq(d, p + 1)
                eventos.append(EventoMidi(t, bytes([0xFF, tipo]) + d[p:p + l]))
                p += l
            elif st in (0xF0, 0xF7):
                l, p = _leer_vlq(d, p)
                eventos.append(EventoMidi(t, bytes([st]) + d[p:p + l]))
                p += l
            else:
                corriente = st
                nb = 1 if st & 0xF0 in (0xC0, 0xD0) else 2
                eventos.append(EventoMidi(t, bytes([st]) + d[p:p + nb]))
                p += nb
        midi.pistas.append(eventos)
        pos = fin
    return midi


def midi_a_bytes(midi: Midi) -> bytes:
    salida = bytearray(struct.pack(">4sIHHH", b"MThd", 6, midi.formato, len(midi.pistas), midi.division))
    for eventos in midi.pistas:
        cuerpo = bytearray()
        t = 0
        evs = sorted(eventos, key=lambda e: e.tick)            # estable: respeta el orden dado
        evs = [e for e in evs if e.datos != b"\xff\x2f"]
        fin = max((e.tick for e in eventos), default=0)
        for e in evs + [EventoMidi(fin, b"\xff\x2f")]:
            cuerpo += _vlq(e.tick - t)
            t = e.tick
            if e.es_meta:
                cuerpo += e.datos[:2] + _vlq(len(e.datos) - 2) + e.datos[2:]
            elif e.estado in (0xF0, 0xF7):
                cuerpo += e.datos[:1] + _vlq(len(e.datos) - 1) + e.datos[1:]
            else:
                cuerpo += e.datos
        salida += struct.pack(">4sI", b"MTrk", len(cuerpo)) + cuerpo
    return bytes(salida)


def escribir_midi(midi: Midi, ruta: Path) -> None:
    Path(ruta).write_bytes(midi_a_bytes(midi))


# =========================================================================== mapa de tempo


class MapaTempo:
    """Ticks ↔ segundos con cambios de tempo escalonados (µs por negra)."""

    def __init__(self, division: int, cambios: list[tuple[int, int]]):
        self.division = division
        limpio: dict[int, int] = {0: 500000}
        for tick, us in sorted(cambios, key=lambda c: c[0]):
            limpio[tick] = us
        self.ticks = sorted(limpio)
        self.us = [limpio[t] for t in self.ticks]
        self.seg = [0.0]
        for i in range(1, len(self.ticks)):
            self.seg.append(self.seg[-1] + (self.ticks[i] - self.ticks[i - 1]) * self.us[i - 1] / 1e6 / division)

    @classmethod
    def de_midi(cls, midi: Midi) -> "MapaTempo":
        cambios = [(e.tick, int.from_bytes(e.datos[2:5], "big"))
                   for pista in midi.pistas for e in pista if e.tipo_meta == 0x51 and len(e.datos) >= 5]
        return cls(midi.division, cambios)

    def us_en(self, tick: float) -> int:
        return self.us[max(0, bisect.bisect_right(self.ticks, tick) - 1)]

    def segundos(self, tick: float) -> float:
        i = max(0, bisect.bisect_right(self.ticks, tick) - 1)
        return self.seg[i] + (tick - self.ticks[i]) * self.us[i] / 1e6 / self.division

    def tick_de(self, segundos: float) -> float:
        i = max(0, bisect.bisect_right(self.seg, segundos) - 1)
        return self.ticks[i] + (segundos - self.seg[i]) * 1e6 * self.division / self.us[i]


# =========================================================================== notas y pistas

# La articulación de cada nota de la cuerda viaja en el MIDI interpretado como un CC sin uso en
# General MIDI (102), justo antes del note on: FluidSynth lo ignora y la preparación para sfizz
# (herramientas/sfz.py) elige con él el keyswitch (legato, staccato, marcato…).
CC_ARTICULACION = 102
CODIGO_ARTICULACION = {"normal": 0, "legato": 1, "staccato": 2, "staccatissimo": 3, "portato": 4, "tenuto": 5}
ACENTO_BIT = 16

CUERDA_PROGRAMAS = range(40, 48)
NOMBRES_CUERDA = ("violin", "viola", "cello", "contrabass", "contrabajo", "violonchelo")


@dataclass
class Nota:
    pista: int
    canal: int
    altura: int
    ini: int                 # ticks de la partitura (MIDI original)
    fin: int
    vel: int
    # Análisis
    notado: int = 0          # duración escrita (ticks), ligaduras de prolongación sumadas
    artic: str = "normal"    # legato | normal | staccato | staccatissimo | portato | tenuto
    acento: bool = False
    calderon: bool = False
    arpegio: bool = False
    rol: str = "acomp"       # melodia | contracanto | acomp
    compas: int = 0
    # Resultado (segundos de la interpretación)
    vel_nueva: int = 0
    vel_base: float = 0.0    # nivel de la dinámica escrita, sin el modelado expresivo
    contencion: float = 0.0  # puntos que el acompañamiento se recoge en forte (ver Opciones)
    on_s: float = 0.0
    off_s: float = 0.0


@dataclass
class Pista:
    indice: int
    nombre: str              # «violin», «piano-der»… (nombre de pentagrama de LilyPond)
    instrumento: str         # «violin», «acoustic grand»…
    programa: int | None
    canal: int | None
    tipo: str                # cuerda | piano | otro

    @property
    def es_cuerda(self) -> bool:
        return self.tipo == "cuerda"


def describir_pistas(midi: Midi) -> list[Pista]:
    res = []
    for i, evs in enumerate(midi.pistas):
        nombre = instrumento = ""
        programa = canal = None
        for e in evs:
            if e.tipo_meta == 0x03 and not nombre:
                nombre = e.datos[2:].decode("utf-8", "replace").rstrip(":").strip()
            elif e.tipo_meta == 0x04 and not instrumento:
                instrumento = e.datos[2:].decode("utf-8", "replace").strip()
            elif e.es_canal and e.tipo == 0xC0 and programa is None:
                programa, canal = e.datos[1], e.canal
            elif e.es_canal and canal is None:
                canal = e.canal
        texto = f"{nombre} {instrumento}".lower()
        if (programa is not None and programa in CUERDA_PROGRAMAS) or any(c in texto for c in NOMBRES_CUERDA):
            tipo = "cuerda"
        elif (programa is not None and programa < 8) or "piano" in texto or "grand" in texto:
            tipo = "piano"
        else:
            tipo = "otro"
        res.append(Pista(i, nombre, instrumento, programa, canal, tipo))
    return res


def extraer_notas(midi: Midi) -> list[Nota]:
    notas = []
    for i, evs in enumerate(midi.pistas):
        abiertas: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
        for e in sorted(evs, key=lambda e: e.tick):
            if e.es_nota_on:
                abiertas[(e.canal, e.datos[1])].append((e.tick, e.datos[2]))
            elif e.es_nota_off:
                pila = abiertas.get((e.canal, e.datos[1]))
                if pila:
                    t0, vel = pila.pop(0)
                    notas.append(Nota(i, e.canal, e.datos[1], t0, max(e.tick, t0 + 1), vel))
        fin = max((e.tick for e in evs), default=0)
        for (canal, altura), pila in abiertas.items():        # notas sin apagar: se cierran al final
            for t0, vel in pila:
                notas.append(Nota(i, canal, altura, t0, max(fin, t0 + 1), vel))
    notas.sort(key=lambda n: (n.ini, n.pista, n.altura))
    return notas


# =========================================================================== eventos de la partitura


@dataclass
class EventoLy:
    pentagrama: str
    compas: int
    pos: float
    long_compas: float
    t: float                 # redondas
    gracia: bool
    tipo: str
    valores: list[str]


def leer_eventos(tsv: Path) -> list[EventoLy]:
    res = []
    for linea in Path(tsv).read_text(encoding="utf-8", errors="replace").splitlines():
        c = linea.split("\t")
        if len(c) < 9:
            continue
        try:
            res.append(EventoLy(c[0], int(float(c[3])), float(c[4]), float(c[5]), float(c[6]),
                                c[7] == "1", c[8], c[9:]))
        except ValueError:
            continue
    return res


# Niveles de velocidad por dinámica, comprimidos como en una grabación (unos 11 dB de pp a ff).
DINAMICA_VEL = {"pppp": 40, "ppp": 46, "pp": 54, "p": 64, "mp": 73, "mf": 82, "f": 93, "ff": 104,
                "fff": 113, "ffff": 118}
ACENTOS_DINAMICA = {"sf": 12, "sfz": 12, "sff": 14, "rfz": 10, "rf": 10, "fz": 12, "sfp": 12}


@dataclass
class Compas:
    numero: int
    ini: int
    fin: int
    num: int                 # compás de la armadura en ese punto (numerador / denominador)
    den: int


def _compases_de_firma(midi: Midi, fin_total: int) -> list[tuple[int, int, int]]:
    firmas = sorted({(e.tick, e.datos[2], 2 ** e.datos[3]) for p in midi.pistas for e in p
                     if e.tipo_meta == 0x58 and len(e.datos) >= 4})
    return firmas or [(0, 4, 4)]


def construir_compases(midi: Midi, eventos: list[EventoLy] | None, fin_total: int) -> list[Compas]:
    firmas = _compases_de_firma(midi, fin_total)

    def firma_en(tick: int) -> tuple[int, int]:
        f = firmas[0]
        for x in firmas:
            if x[0] <= tick:
                f = x
        return f[1], f[2]

    q = midi.division
    res: dict[int, Compas] = {}
    if eventos:
        for e in eventos:
            if e.gracia or e.compas in res:
                continue
            ini = round((e.t - e.pos) * 4 * q)
            fin = ini + round(e.long_compas * 4 * q)
            if fin > ini:
                res[e.compas] = Compas(e.compas, ini, fin, *firma_en(ini))
    if res:
        lista = sorted(res.values(), key=lambda c: c.ini)
        for a, b in zip(lista, lista[1:]):
            a.fin = b.ini
        return lista
    lista, tick, numero = [], 0, 1
    while tick < max(fin_total, 1):
        num, den = firma_en(tick)
        largo = round(num * 4 * q / den)
        lista.append(Compas(numero, tick, tick + largo, num, den))
        tick += largo
        numero += 1
    return lista


def _pulso_ticks(c: Compas, q: int) -> int:
    """Ticks por pulso: negra en 2/4, 3/4, 4/4; negra con puntillo en 6/8, 9/8, 12/8."""
    if c.den == 8 and c.num % 3 == 0 and c.num > 3:
        return 3 * q // 2
    return round(4 * q / c.den)


# =========================================================================== frases y plan

PESO_CADENCIA = {"CAP": 1.0, "PL": 0.8, "CF": 0.8, "CAI": 0.8, "CR": 0.6, "SC": 0.65, "fin": 0.6}
RESPIRO_MS = {"CAP": 170, "PL": 150, "CF": 150, "CAI": 130, "CR": 110, "SC": 110, "fin": 120}
LIRICOS = ("romanza", "nocturno", "lamento", "elegia", "elegía", "cancion", "canción", "arioso",
           "largo", "adagio", "lento", "intermezzo", "berceuse", "andante", "lied", "aria")

# --------------------------------------------------------------------------- jerarquía y carácter
#
# Niveles de frontera: 1 frase, 2 período, 3 sección, 4 final de obra. Valores de partida (perfil
# «normal»); el perfil de la sección los escala. El alargamiento que resulta en la última parte
# antes de la frontera (rit. + respiro) se compara en la sección 10 del informe con lo medido en
# grabaciones: +14 % en los finales de frase de Mozart y Haydn (Todd 1985), +14…57 % según el nivel
# en *Träumerei* (Penel y Drake 1998), K = 26–40 % por nivel en las 28 grabaciones de Repp
# (Friberg 1995).
RIT_NIVEL = {1: 0.05, 2: 0.10, 3: 0.17}          # hondura del ritardando: 1 − w (tempo en la llegada)
RIT_LARGO = {1: 0.6, 2: 0.9, 3: 1.25}            # compases antes de la llegada…
RIT_LARGO_S = {1: 0.5, 2: 0.8, 3: 1.2}           # …y nunca menos de estos segundos
RESPIRO_NIVEL_MS = {1: 70, 2: 130, 3: 230}
RESPIRO_TOPE = {1: 0.35, 2: 0.45, 3: 0.7}        # fracción del pulso


@dataclass(frozen=True)
class PerfilAgogico:
    """Cómo frasea un carácter. `arco`, `rit`, `respiro` y `dinamica` multiplican los valores de
    partida; `nivel_rit` y `nivel_respiro` son el nivel mínimo de frontera que frena o respira;
    `final` es el tempo de la última nota (w de Friberg y Sundberg); `clima`, cuánto empuja y
    ensancha el clímax; `seccion`, la amplitud del arco de tempo de sección."""
    nombre: str
    arco: float
    rit: float
    nivel_rit: int
    nivel_respiro: int
    respiro: float
    final: float
    dinamica: float
    clima: float
    seccion: float


PERFILES = {
    # Danza rápida, rondó, tarantela, scherzo: pulso firme. Casi sin rubato de frase; frena solo en
    # las cadencias de período y de sección, y en las demás cadencias del plan, un respiro mínimo.
    "danza": PerfilAgogico("danza", 0.3, 0.6, 2, 1, 0.7, 0.50, 0.85, 0.6, 0.004),
    # Vals: rubato moderado y la rueda del compás (ver PESOS_VALS).
    "vals": PerfilAgogico("vals", 0.6, 0.85, 1, 1, 0.6, 0.48, 1.0, 0.8, 0.008),
    "normal": PerfilAgogico("normal", 1.0, 1.0, 1, 1, 1.0, 0.45, 1.0, 1.0, 0.012),
    # Lento cantabile: más rubato de frase, rit. más hondos y respiros más largos.
    "cantabile": PerfilAgogico("cantabile", 1.5, 1.3, 1, 1, 1.2, 0.42, 1.2, 1.2, 0.018),
    # Cadencia del solista, recitativo, lassú: el que más se aparta del pulso.
    "rapsodico": PerfilAgogico("rapsodico", 2.0, 1.6, 1, 1, 1.4, 0.42, 1.2, 1.2, 0.02),
    # Stretta: empuje sin rubato; solo frena la frontera de sección (techo de tempo en Opciones).
    "stretta": PerfilAgogico("stretta", 0.0, 0.4, 3, 3, 0.6, 0.50, 0.8, 0.5, 0.0),
}

# Vals vienés, sutil: el 1.er tiempo algo corto (el 2.º llega antes) y apoyado. En la Filarmónica de
# Viena, 1 : 1,37 : 1,28 (27 / 38 / 35 % del compás; Yang 2022, 34 grabaciones de *El Danubio azul*);
# Bengtsson y Gabrielsson (1983): el 1.º del 25–30 %, el 2.º del 34–42 %. Aquí, una quinta parte:
# 31,8 / 34,3 / 33,8 %.
PESOS_VALS = (0.955, 1.03, 1.015)

# La stretta (sin rubato, con techo de tempo) solo con una indicación explícita: «stretta» en cualquier
# sección, «accel.» en la última y «presto» o «più presto» en la coda (`perfil_de_seccion`). «Più mosso» o
# «animato» en una obra lenta no es una stretta: el tempo sube algo (MOSSO_LENTO) y el rubato sigue siendo el
# del perfil cantabile (el B del Nocturno de las dos orillas perdía el rubato: variabilidad 1,3 %).
CLAVES_STRETTA = ("stretta",)
CLAVES_ACCEL_FINAL = ("accel",)
CLAVES_PRESTO_CODA = ("più presto", "piu presto", "presto")
CLAVES_MOSSO = ("più mosso", "piu mosso", "più moto", "piu moto", "animato", "animando", "più animato",
                "piu animato", "più fluido", "piu fluido")
MOSSO_LENTO = 0.06          # +6 % de tempo en una sección «più mosso» de una obra lenta que no lo escribe
CLAVES_RAPSODICO = ("improvis", "ad lib", "cadenza", "rapsód", "rapsod", "recitativ", "lassú", "lassu")
CLAVES_CANTABILE = ("cantabile", "dolce", "dolente", "espressivo", "lírico", "lirico", "cantando", "tranquillo",
                    "meno mosso", "lento", "adagio", "sostenuto", "nostálg", "nostalg", "tierno", "amoroso",
                    "lamento", "sereno", "íntimo", "intimo")
CLAVES_DANZA = ("rondo", "rondó", "tarantela", "danza", "scherzo", "giga", "friss", "csárdás", "csardas",
                "polca", "galop", "saltarello", "bourrée", "gavota", "moto perpetuo", "presto", "vivace",
                "allegro", "brillante", "enérgico", "energico", "jocoso", "leggiero", "marcha",
                "alla turca", "martillo")
CLAVES_VALS = ("vals", "valse", "waltz", "ländler", "landler")
# La sección que enlaza con la siguiente sin cesura (el plan lo dice en la función o la dinámica).
CLAVES_ENLACE = ("sin frenazo", "sin respiro", "sin cesura", "attacca", "enlaza", "elide", "elisión", "elision")
CONCLUSIVAS = ("CAP", "CAI", "PL", "CF")


def _tiene(texto: str, claves: tuple[str, ...]) -> bool:
    return any(c in texto for c in claves)


def _texto_propio(seccion: dict) -> str:
    funcion = str(seccion.get("funcion", "")).lower()
    return " ".join([str(seccion.get("id", "")), str(seccion.get("caracter_seccion", "")),
                     str(seccion.get("caracter", "")), re.split(r"[:;]", funcion)[0]]).lower()


def obra_lenta(obra: dict, tempo_rel: float = 1.0, tempo_negra: float = 0.0) -> bool:
    """La obra es lenta: lo dice su carácter (nocturno, romanza, lento, cantabile…) o su tempo base va a
    menos de 80 pulsos por minuto (`tempo_negra / tempo_rel`, el tempo de la obra)."""
    de_obra = f"{obra.get('caracter', '')} {obra.get('estilo', '')}".lower()
    if _tiene(de_obra, LIRICOS) or _tiene(de_obra, CLAVES_CANTABILE):
        return True
    if _tiene(de_obra, CLAVES_DANZA) or _tiene(de_obra, CLAVES_VALS):
        return False
    return 0 < tempo_negra / max(tempo_rel, 1e-6) < 80


def es_stretta(seccion: dict, ultima: bool = False) -> bool:
    """La stretta solo con una indicación explícita: «stretta»; «accel.» en la última sección; «presto» o
    «più presto» en la coda (la última sección o la que se llama coda)."""
    propio = _texto_propio(seccion)
    coda = ultima or "coda" in str(seccion.get("id", "")).lower()
    return (_tiene(propio, CLAVES_STRETTA) or (ultima and _tiene(propio, CLAVES_ACCEL_FINAL))
            or (coda and _tiene(propio, CLAVES_PRESTO_CODA)))


def mosso_en_lento(seccion: dict, obra: dict, tempo_rel: float = 1.0, tempo_negra: float = 0.0,
                   ultima: bool = False) -> bool:
    """«Più mosso» o «animato» en una obra lenta (sin stretta explícita): sube algo el tempo y conserva el
    rubato del perfil cantabile."""
    return (_tiene(_texto_propio(seccion), CLAVES_MOSSO) and not es_stretta(seccion, ultima)
            and obra_lenta(obra, tempo_rel, tempo_negra))


def perfil_de_seccion(seccion: dict, obra: dict, tempo_rel: float = 1.0, tempo_negra: float = 0.0,
                      ultima: bool = False) -> str:
    """El perfil agógico de una sección del plan: primero lo que dice la sección (id, carácter y el
    arranque de su función); luego el carácter de la obra; al final, el tempo. `tempo_rel` es su
    tempo escrito frente al de la obra; `tempo_negra`, ese tempo en pulsos por minuto; `ultima`, si es
    la última sección (la stretta por «accel.» o «presto» solo vale al final)."""
    propio = _texto_propio(seccion)
    de_obra = f"{obra.get('caracter', '')} {obra.get('estilo', '')}".lower()
    if es_stretta(seccion, ultima):
        return "stretta"
    if _tiene(propio, CLAVES_RAPSODICO):
        return "rapsodico"
    if tempo_rel < 0.85:
        return "cantabile"
    if mosso_en_lento(seccion, obra, tempo_rel, tempo_negra, ultima):
        return "cantabile"
    if _tiene(propio, CLAVES_CANTABILE):
        # «cantabile, en tempo» dentro de una obra rápida: algo de rubato, no el de un lento
        return "normal" if tempo_negra >= 110 else "cantabile"
    if _tiene(de_obra, CLAVES_VALS):
        return "vals"
    if _tiene(propio, CLAVES_DANZA) or _tiene(de_obra, CLAVES_DANZA):
        return "danza"
    if _tiene(de_obra, LIRICOS) or _tiene(de_obra, CLAVES_CANTABILE):
        return "cantabile"
    if tempo_negra >= 120:
        return "danza"
    if 0 < tempo_negra < 80:
        return "cantabile"
    return "normal"


@dataclass
class Frase:
    ini: int                 # ticks
    fin: int
    llegada: int             # tick de la llegada cadencial (el acorde de la cadencia)
    cadencia: str            # CAP, CAI, SC, CR, PL, fin…
    final: bool = False
    tension: float = 4.0
    pico: int = 0            # tick de la culminante
    seccion: str = ""
    nivel: int = 1           # frontera al final: 1 frase, 2 período, 3 sección, 4 final de obra
    elidida: bool = False    # la sección sigue sin cadencia (cadencia_final = "-"): ni rit. ni respiro
    perfil: str = "normal"   # perfil agógico (PERFILES)


def _reparto(pulsos: int, n: int) -> list[float]:
    """Como analisis_musical._reparto: pulsos de cada acorde del compás."""
    if n <= pulsos and pulsos % n:
        base = pulsos // n
        return [pulsos - base * (n - 1)] + [base] * (n - 1)
    return [pulsos / n] * n


def _segmentos_armonia(texto: str) -> list[list[str]]:
    sin_notas = re.sub(r"\([^)]*\)", " ", texto or "")
    return [seg.split() for seg in sin_notas.split("|")]


def cambios_armonia(plan: dict, compases: list[Compas], q: int) -> list[tuple[int, str]]:
    """(tick, cifrado) de cada acorde del plan, en el orden de la obra."""
    por_numero = {c.numero: c for c in compases}
    res = []
    for s in plan.get("secciones", []):
        for i, tokens in enumerate(_segmentos_armonia(s.get("armonia", ""))):
            c = por_numero.get(int(s.get("inicio", 1)) + i)
            if c is None or not tokens:
                continue
            pulso = _pulso_ticks(c, q)
            pulsos = max(1, round((c.fin - c.ini) / pulso))
            t = c.ini
            for tok, dur in zip(tokens, _reparto(pulsos, len(tokens))):
                res.append((round(t), tok))
                t += dur * pulso
    return sorted(res)


def frases_del_plan(plan: dict, compases: list[Compas], q: int) -> list[Frase]:
    por_numero = {c.numero: c for c in compases}
    acordes = cambios_armonia(plan, compases, q)
    frases: list[Frase] = []
    for s in plan.get("secciones", []):
        ini_c, fin_c = int(s.get("inicio", 1)), int(s.get("fin", 1))
        tension = float(s.get("tension", 4))
        cortes = []                                    # (compás, tipo, tick de llegada)
        for tick, tok in acordes:
            pre = tok.split(":")[0]
            if ":" not in tok or pre not in PESO_CADENCIA:
                continue
            c = next((x for x in compases if x.ini <= tick < x.fin), None)
            if c and ini_c <= c.numero <= fin_c:
                cortes.append((c.numero, pre, tick))
        if not cortes or cortes[-1][0] != fin_c:
            c = por_numero.get(fin_c)
            if c:
                # sin cifrado de cadencia en el último compás: la de `cadencia_final`, si la hay
                cf = str(s.get("cadencia_final", "")).strip()
                cortes.append((fin_c, cf if cf in PESO_CADENCIA else "fin", c.ini))
        inicio = ini_c
        for numero, tipo, llegada in cortes:
            a, b = por_numero.get(inicio), por_numero.get(numero)
            if a is None or b is None or numero < inicio:
                continue
            frases.append(Frase(a.ini, b.fin, llegada, tipo, tension=tension, seccion=str(s.get("id", ""))))
            inicio = numero + 1
    frases.sort(key=lambda f: f.ini)
    # Fusionar frases de menos de 2 compases con la anterior (codetta de un compás, etc.).
    fusion: list[Frase] = []
    for f in frases:
        largo = sum(1 for c in compases if f.ini <= c.ini < f.fin)
        if fusion and largo < 2:
            prev = fusion[-1]
            prev.fin = f.fin
            if PESO_CADENCIA.get(f.cadencia, 0) >= PESO_CADENCIA.get(prev.cadencia, 0) or f.cadencia != "fin":
                prev.llegada, prev.cadencia = f.llegada, f.cadencia
        else:
            fusion.append(f)
    # Nivel de cada frontera. La que cierra una sección del plan con cadencia conclusiva, 3; con
    # semicadencia o cadencia rota (una sección que se abre a la siguiente: la puerta, la
    # retransición), 2, como un período; si la sección sigue sin cadencia («-») o el plan dice que
    # enlaza («sin frenazo», «attacca»…), elidida. Dentro de la sección, la cadencia conclusiva es
    # de período (2) y el resto, de frase (1).
    fin_seccion = {}
    for s in plan.get("secciones", []):
        c = por_numero.get(int(s.get("fin", 0)))
        if c:
            texto = f"{s.get('funcion', '')} {s.get('dinamica', '')}".lower()
            fin_seccion[c.fin] = (str(s.get("cadencia_final", "")).strip(), _tiene(texto, CLAVES_ENLACE))
    for f in fusion:
        if f.fin in fin_seccion:
            cf, enlaza = fin_seccion[f.fin]
            if f.cadencia in CONCLUSIVAS:
                f.nivel = 3
            elif cf in ("-", "", "—") or enlaza:
                f.nivel, f.elidida = 1, True
            else:
                f.nivel = 2
        elif f.cadencia in CONCLUSIVAS:
            f.nivel = 2
        else:
            f.nivel = 1
    return fusion


def _frases_en(compases: list[Compas], tipo_final: str, seccion: str) -> list[Frase]:
    """Frases de 4 compases dentro de un tramo: la 2.ª de cada par cierra un período (nivel 2) y la
    última, la sección (nivel 3)."""
    frases: list[Frase] = []
    for i in range(0, len(compases), 4):
        grupo = compases[i:i + 4]
        if len(grupo) < 2 and frases:
            frases[-1].fin = grupo[-1].fin
            continue
        par = len(frases) % 2 == 1
        frases.append(Frase(grupo[0].ini, grupo[-1].fin, grupo[-1].ini, "CAI" if par else "SC",
                            seccion=seccion, nivel=2 if par else 1))
    if frases:
        frases[-1].nivel = 3
        frases[-1].cadencia = tipo_final
    return frases


def frases_por_defecto(compases: list[Compas], secciones: list[tuple[int, int]] | None = None) -> list[Frase]:
    """Sin plan: frases de 4 compases; con `secciones` (números de compás de inicio y fin, de la
    segmentación por novedad), cada sección se fracciona aparte y su final es de nivel 3."""
    if not secciones:
        frases = _frases_en(compases, "CAP", "")
        if frases and len(compases) <= 16:                  # una obra corta: una sola sección
            for f in frases[:-1]:
                f.nivel = min(f.nivel, 2)
        return frases
    frases = []
    for k, (a, b) in enumerate(secciones):
        tramo = [c for c in compases if a <= c.numero <= b]
        frases += _frases_en(tramo, "CAP" if k % 2 else "CAI", f"S{k + 1}")
    return frases


def secciones_por_novedad(ruta_eventos: Path | None) -> list[tuple[int, int]]:
    """Secciones (compás de inicio, compás de fin) de la segmentación por novedad de material de
    `analisis_forma.py` (Foote 2000), sin plan. Lista vacía si no se puede (sin eventos, obra corta)."""
    if not ruta_eventos or not Path(ruta_eventos).exists():
        return []
    try:
        from herramientas import analisis_forma as af
        from herramientas.analisis_economia import Economia
        from herramientas.analisis_musical import Analisis
        from herramientas.analizar import Hallazgo, construir_partes
        from herramientas.analizar import leer_eventos as leer_eventos_analisis
        evs = leer_eventos_analisis(Path(ruta_eventos))
        a = Analisis(construir_partes(evs), evs, None, Hallazgo)
        if len(a.compases) < af.MIN_COMPASES:
            return []
        cs = af.compases(Economia(a))
        return [(s["inicio"], s["fin"]) for s in af.secciones(cs)]
    except Exception:                                    # noqa: BLE001 — sin segmentación, frases de 4
        return []


# =========================================================================== opciones


@dataclass
class Opciones:
    semilla: int = 2026
    # Agógica
    arco_tempo: float = 0.035          # +3,5 % en la culminante (tensión media)
    rit_cadencia: dict = field(default_factory=lambda: {"CAP": 0.86, "PL": 0.88, "CF": 0.88, "CAI": 0.88,
                                                        "CR": 0.90, "SC": 0.91, "fin": 0.93})
    rit_final: float | None = None     # tempo final de la última frase (fracción del pulso); None: el del perfil
    rit_escrito: float = 0.35          # si la partitura ya trae el rit., solo esta parte del nuestro
    respiro: bool = True
    # Forma y carácter (sección 10 del informe)
    jerarquia: bool = True             # rit. y respiro según el nivel de la frontera; False: como antes
    perfiles: bool = True              # agógica por carácter de sección; False: todo «normal»
    clima: bool = True                 # arco de dinámica y de tempo hacia el clímax del plan
    vals: bool = True                  # la rueda del compás en el vals (PESOS_VALS)
    techo_stretta: float | None = 0.15  # desde la stretta, el tempo no pasa de +15 % sobre el de la obra
    # Dinámica
    arco_vel: float = 6.0              # amplitud del arco de frase (puntos de velocidad)
    acento_metrico: float = 3.0
    margen_melodia: tuple[int, int] = (8, 15)
    # En f y ff el acompañamiento se recoge: pierde estos puntos por cada punto de dinámica
    # escrita por encima de mf (ff: −11) y la melodía conserva su velocidad. Con la textura llena
    # y el pedal, el piano se come el margen: medido con sonoridad K (EBU R128) por pistas, en
    # forte la melodía quedaba a +0…+1 dB del piano (docs/investigacion/interpretacion-y-sonido.md, 6).
    contencion_forte: float = 0.5
    # Y la figuración densa, más ligera: −8 puntos por cada doble de ataques del acompañamiento
    # por encima de 3 por pulso (en el clímax de «Primera luz», 8 por pulso con pedal: −11).
    contencion_densidad: float = 8.0
    densidad_libre: float = 3.0
    densidad_max: float = 12.0
    # Articulación (ms y fracciones)
    solape_legato_ms: tuple[float, float] = (20.0, 50.0)
    staccato: float = 0.45
    normal: tuple[float, float] = (0.85, 0.95)
    # Microtiempo (ms)
    melodia_ms: float | None = None    # None: según el carácter
    arpegio_ms: tuple[float, float] = (10.0, 25.0)
    jitter_ms: float = 4.0
    jitter_vel: float = 1.5
    # Pedal
    pedal_suelta_ms: float = 30.0
    pedal_pisa_ms: float = 150.0
    # Cuerda
    expresion: bool = True
    vibrato: bool = True
    # Cuerda, lo de la sección 8.5 del informe (vale para los dos motores, FluidSynth y sfizz):
    # portamento por pitch bend en los saltos ligados líricos, con moderación;
    portamento: bool = True
    portamento_ms: tuple[float, float] = (80.0, 180.0)
    portamento_por_frase: int = 2
    portamento_min: int = 3                # semitonos: desde una 3.ª menor
    # final de arco según la articulación (CC11): despegue del détaché, caída en el fin de frase,
    # arco pesado en el tenuto y una deriva lenta de la presión en las notas largas;
    despegue: bool = True
    # vibrato por CC21 para las muestras sin vibrato (Sonatina 4.0, violín 2 «Non-Vibrato» en sfizz:
    # el CC21 mueve la profundidad del LFO, ±40 cents a 127). FluidSynth lo ignora.
    vibrato_cc21: bool = True


# =========================================================================== el intérprete


@dataclass
class Resumen:
    notas: int = 0
    frases: list[Frase] = field(default_factory=list)
    duracion_original: float = 0.0
    duracion_nueva: float = 0.0
    duracion_cuerpo_original: float = 0.0
    duracion_cuerpo_nueva: float = 0.0
    margen_melodia: list[float] = field(default_factory=list)
    salto_max_melodia: int = 0
    colgadas: int = 0
    pedal: str = ""
    melodia_ms: float = 0.0
    contencion_max: float = 0.0
    portamentos: int = 0
    vibrato_cc21: int = 0                 # notas con vibrato por CC21
    despegues: int = 0                    # notas con final de arco (CC11)
    secciones: list = field(default_factory=list)   # (inicio, fin, id, tensión, perfil)
    techo: tuple | None = None            # (techo, máximo escrito) en negras por minuto
    avisos: list[str] = field(default_factory=list)

    @property
    def razon_tempo(self) -> float:
        return self.duracion_nueva / self.duracion_original if self.duracion_original else 1.0

    def texto(self) -> str:
        m = self.margen_melodia
        niveles = {k: sum(1 for f in self.frases if f.nivel == k and not f.elidida) for k in (1, 2, 3, 4)}
        perfiles: list[str] = []
        for x in self.secciones:
            if not perfiles or not perfiles[-1].endswith(x[4]):
                perfiles.append(f"{x[2]} {x[4]}")
        lineas = [
            f"   notas: {self.notas}; frases: {len(self.frases)} "
            f"({', '.join(f.cadencia + str(f.nivel) for f in self.frases)})",
            f"   fronteras por nivel: {niveles[1]} de frase, {niveles[2]} de período, {niveles[3]} de sección, "
            f"{niveles[4]} final; elididas: {sum(1 for f in self.frases if f.elidida)}",
            f"   perfiles (desde la sección): {', '.join(perfiles)}"
            + (" (todas)" if len(perfiles) == 1 and len(self.secciones) > 1 else ""),
            f"   duración: {self.duracion_original:.1f} s → {self.duracion_nueva:.1f} s "
            f"(×{self.razon_tempo:.3f}; sin el rit. final ×"
            f"{self.duracion_cuerpo_nueva / max(self.duracion_cuerpo_original, 1e-9):.3f})",
        ]
        if m:
            dentro = sum(1 for x in m if 8 <= x <= 15.5) / len(m)
            lineas.append(f"   melodía sobre el acompañamiento: media {sum(m) / len(m):+.1f}, "
                          f"mín {min(m):+.0f}, {dentro:.0%} de las notas entre +8 y +15")
        if self.contencion_max:
            lineas.append(f"   acompañamiento recogido en forte y en la figuración densa: hasta −{self.contencion_max:.0f} "
                          "(el margen de la melodía se mide antes)")
        lineas.append(f"   salto máximo de velocidad entre notas seguidas de la melodía: {self.salto_max_melodia}")
        lineas.append(f"   melodía frente al piano: {self.melodia_ms:+.0f} ms; pedal: {self.pedal}")
        if self.portamentos or self.vibrato_cc21 or self.despegues:
            lineas.append(f"   cuerda: {self.portamentos} portamentos; vibrato por CC21 en {self.vibrato_cc21} notas; "
                          f"final de arco en {self.despegues}")
        lineas.append(f"   notas colgadas: {self.colgadas}")
        if self.techo:
            lineas.append(f"   techo de la stretta: ♩ = {self.techo[0]:.0f} (la partitura llega a ♩ = {self.techo[1]:.0f})")
        for a in self.avisos:
            lineas.append(f"   aviso: {a}")
        return "\n".join(lineas)


def _sin2(x: float) -> float:
    return math.sin(math.pi / 2 * min(max(x, 0.0), 1.0)) ** 2


def arco(u: float, pico: float, inicio: float, fin: float) -> float:
    """Curva de frase: de `inicio` a 1 en la culminante y de 1 a `fin` al final (cosenos)."""
    if u <= pico:
        return inicio + (1 - inicio) * _sin2(u / max(pico, 1e-6))
    return 1 + (fin - 1) * _sin2((u - pico) / max(1 - pico, 1e-6))


def ritardando(x: float, w: float, q: float) -> float:
    """Friberg y Sundberg (1999): tempo v(x) = [1 + (w^q − 1)·x]^(1/q), x ∈ [0, 1]."""
    x = min(max(x, 0.0), 1.0)
    return (1 + (w ** q - 1) * x) ** (1 / q)


class Interprete:
    def __init__(self, midi: Midi, eventos: list[EventoLy] | None = None, plan: dict | None = None,
                 opciones: Opciones | None = None, ruta_eventos: Path | None = None):
        self.ruta_eventos = ruta_eventos
        self.midi = midi
        self.eventos = eventos or None
        self.plan = plan
        self.op = opciones or Opciones()
        self.rnd = random.Random(self.op.semilla)
        self.q = midi.division
        self.pistas = describir_pistas(midi)
        self.notas = extraer_notas(midi)
        self.mapa = MapaTempo.de_midi(midi)
        self.fin_total = max((e.tick for p in midi.pistas for e in p), default=0)
        self.compases = construir_compases(midi, self.eventos, self.fin_total)
        self.resumen = Resumen(notas=len(self.notas))
        self.ultimo_ataque = max((n.ini for n in self.notas), default=0)
        # Estilo: el barroco lleva la mitad de rubato de frase, menos vibrato y no se le
        # inventa pedal (si la partitura lo trae, se respeta).
        estilo = str((plan or {}).get("obra", {}).get("estilo", "")).lower()
        self.barroco = "barroc" in estilo
        # El neoclásico (estilos/neoclasico.md, `tempo.neo-sin-rubato`): pulso firme, secco, sin pedal inventado
        # ni portamento; el vibrato, algo menor que en lo romántico, no el barroco.
        self.neoclasico = "neoclas" in estilo
        self.seco = self.barroco or self.neoclasico
        self.k_rubato = 0.5 if self.seco else 1.0
        self.k_vibrato = 0.6 if self.barroco else 0.8 if self.neoclasico else 1.0

    # ------------------------------------------------------------------ análisis

    def compas_de(self, tick: float) -> Compas:
        inis = [c.ini for c in self.compases]
        return self.compases[max(0, bisect.bisect_right(inis, tick) - 1)]

    def _nombre_pentagrama(self, n: Nota) -> str:
        return self.pistas[n.pista].nombre

    def analizar_articulacion(self) -> None:
        """Duración escrita, articulación, acentos y arpegios de cada nota."""
        q = self.q
        por_clave: dict[tuple[str, int, int], float] = {}
        artic: dict[tuple[str, int], set[str]] = defaultdict(set)
        ligas: set[tuple[str, int]] = set()
        arpegios: set[tuple[str, int]] = set()
        if self.eventos:
            for e in self.eventos:
                if e.gracia:
                    continue
                tick = round(e.t * 4 * q)
                if e.tipo == "nota" and len(e.valores) >= 5:
                    por_clave[(e.pentagrama, tick, int(e.valores[0]))] = float(e.valores[4]) * 4 * q
                elif e.tipo == "articulacion" and e.valores:
                    artic[(e.pentagrama, tick)].add(e.valores[0])
                elif e.tipo == "liga":
                    ligas.add((e.pentagrama, tick))
                elif e.tipo == "arpegio":
                    arpegios.add((e.pentagrama, tick))
                elif e.tipo == "dinamica" and e.valores and e.valores[0] in ACENTOS_DINAMICA:
                    artic[(e.pentagrama, tick)].add("sf")

        def buscar(pent: str, tick: int, altura: int) -> float | None:
            for d in (0, -1, 1, -2, 2):
                v = por_clave.get((pent, tick + d, altura))
                if v is not None:
                    return v
            return None

        por_pista: dict[int, list[Nota]] = defaultdict(list)
        for n in self.notas:
            por_pista[n.pista].append(n)
        for pista, notas in por_pista.items():
            inis = sorted({n.ini for n in notas})
            for n in notas:
                pent = self.pistas[pista].nombre
                n.compas = self.compas_de(n.ini).numero
                escrito = buscar(pent, n.ini, n.altura)
                if escrito is not None:
                    total, t_nota, actual = escrito, n.ini, escrito
                    dur_midi = n.fin - n.ini
                    while total < dur_midi - 2 and any((pent, t_nota + d) in ligas for d in (-1, 0, 1)):
                        t_sig = round(t_nota + actual)
                        sig = buscar(pent, t_sig, n.altura)
                        if sig is None:
                            break
                        total += sig
                        t_nota, actual = t_sig, sig
                    n.notado = round(total)
                else:
                    k = bisect.bisect_right(inis, n.ini)
                    ioi = inis[k] - n.ini if k < len(inis) else None
                    dur = n.fin - n.ini
                    n.notado = ioi if ioi and dur >= 0.8 * ioi else round(dur / 0.875)
                marcas = set()
                for d in (0, -1, 1):
                    marcas |= artic.get((pent, n.ini + d), set())
                n.arpegio = any((pent, n.ini + d) in arpegios for d in (0, -1, 1))
                r = (n.fin - n.ini) / max(n.notado, 1)
                if "staccatissimo" in marcas:
                    n.artic = "staccatissimo"
                elif "staccato" in marcas:
                    n.artic = "portato" if r > 0.6 else "staccato"
                elif "portato" in marcas:
                    n.artic = "portato"
                elif "tenuto" in marcas or "fermata" in marcas:
                    n.artic = "tenuto"
                elif r >= 0.97:
                    n.artic = "legato"
                elif r <= 0.6:
                    n.artic = "staccato"
                else:
                    n.artic = "normal"
                n.acento = bool(marcas & {"accent", "marcato", "sf"})
                n.calderon = "fermata" in marcas

    def _pista_melodia(self, valor) -> int | None:
        if isinstance(valor, list):
            valor = valor[0] if valor else None
        if not valor:
            return None
        valor = str(valor).lower()
        if valor.startswith("piano"):
            pianos = [p for p in self.pistas if p.tipo == "piano"]
            if not pianos:
                return None
            der = [p for p in pianos if "der" in p.nombre or "right" in p.nombre or "rh" == p.nombre]
            if der:
                return der[0].indice
            medias = {p.indice: sum(n.altura for n in self.notas if n.pista == p.indice) /
                      max(1, sum(1 for n in self.notas if n.pista == p.indice)) for p in pianos}
            return max(medias, key=medias.get)
        for p in self.pistas:
            if p.nombre.lower() == valor or p.instrumento.lower().startswith(valor):
                return p.indice
        cuerdas = [p for p in self.pistas if p.es_cuerda]
        return cuerdas[0].indice if cuerdas else None

    def asignar_roles(self) -> None:
        """Melodía por compás (plan, sección a sección); si no, la primera cuerda."""
        por_compas: dict[int, int | None] = {}
        if self.plan:
            for s in self.plan.get("secciones", []):
                pista = self._pista_melodia(s.get("melodia"))
                for c in range(int(s.get("inicio", 1)), int(s.get("fin", 1)) + 1):
                    por_compas[c] = pista
        cuerdas = [p.indice for p in self.pistas if p.es_cuerda]
        por_defecto = cuerdas[0] if cuerdas else self._pista_melodia("piano")
        grupos: dict[tuple[int, int], list[Nota]] = defaultdict(list)
        for n in self.notas:
            grupos[(n.pista, n.ini)].append(n)
        for n in self.notas:
            mel = por_compas.get(n.compas, por_defecto)
            tipo = self.pistas[n.pista].tipo
            if n.pista == mel:
                if tipo == "cuerda":
                    n.rol = "melodia"
                else:                                   # piano: la voz superior
                    n.rol = "melodia" if n.altura == max(x.altura for x in grupos[(n.pista, n.ini)]) else "acomp"
            elif tipo == "cuerda":
                n.rol = "contracanto"
            else:
                n.rol = "acomp"

    # ------------------------------------------------------------------ forma y carácter

    def tempo_obra_negra(self) -> float:
        """Tempo de la obra en negras por minuto: el del plan (con su unidad) o el del comienzo."""
        obra = (self.plan or {}).get("obra", {})
        try:
            tempo = float(obra.get("tempo", 0) or 0)
        except (TypeError, ValueError):
            tempo = 0.0
        if tempo > 0:
            unidad = str(obra.get("unidad_tempo", "4")).strip()
            m = re.match(r"(\d+)(\.*)$", unidad)
            negras = 4 / int(m[1]) * (1.5 if m[2] else 1.0) if m and int(m[1]) > 0 else 1.0
            return tempo * negras
        return 60e6 / self.mapa.us_en(1)

    def _tempo_escrito(self, ini: int, fin: int) -> float:
        """Mediana del tempo escrito (negras por minuto) en los compases de un tramo."""
        vals = sorted(60e6 / self.mapa.us_en(c.ini + 1) for c in self.compases if ini <= c.ini < fin)
        return vals[len(vals) // 2] if vals else 60e6 / self.mapa.us_en(ini + 1)

    def construir_secciones(self) -> list[tuple[int, int, str, float, str]]:
        """(tick de inicio, tick de fin, id, tensión, perfil) de cada sección: las del plan o, sin
        plan, las de la segmentación por novedad (o la obra entera)."""
        por_numero = {c.numero: c for c in self.compases}
        base = self.tempo_obra_negra()
        obra = (self.plan or {}).get("obra", {})
        res = []
        self.mosso: list[tuple[int, int, float]] = []      # (inicio, fin, factor de tempo) de los «più mosso» lentos
        if self.plan and self.plan.get("secciones"):
            secs = self.plan["secciones"]
            for k, s in enumerate(secs):
                a, b = por_numero.get(int(s.get("inicio", 1))), por_numero.get(int(s.get("fin", 1)))
                if a is None or b is None:
                    continue
                tempo = self._tempo_escrito(a.ini, b.fin)
                pulso = _pulso_ticks(a, self.q) / self.q
                rel = tempo / base if base else 1.0
                ultima = k == len(secs) - 1
                perfil = perfil_de_seccion(s, obra, rel, tempo / pulso, ultima)
                if self.op.perfiles and mosso_en_lento(s, obra, rel, tempo / pulso, ultima) \
                        and rel < 1 + MOSSO_LENTO / 2:
                    # la partitura no lo escribe más rápido: el intérprete sube algo el tempo
                    self.mosso.append((a.ini, b.fin, 1 + MOSSO_LENTO))
                res.append((a.ini, b.fin, str(s.get("id", "")), float(s.get("tension", 4)), perfil))
        else:
            tramos = self.secciones_sin_plan or (
                [(self.compases[0].numero, self.compases[-1].numero)] if self.compases else [])
            for k, (x, y) in enumerate(tramos):
                a, b = por_numero.get(x), por_numero.get(y)
                if a is None or b is None:
                    continue
                tempo = self._tempo_escrito(a.ini, b.fin)
                pulso = _pulso_ticks(a, self.q) / self.q
                perfil = perfil_de_seccion({}, obra, tempo / base if base else 1.0, tempo / pulso)
                res.append((a.ini, b.fin, f"S{k + 1}", 4.0, perfil))
        if not self.op.perfiles:
            res = [(a, b, i, t, "normal") for a, b, i, t, _ in res]
        if res:
            a, b, i, t, p = res[-1]
            res[-1] = (a, max(b, self.fin_total), i, t, p)
        self.secciones = res
        return res

    def seccion_de(self, tick: float) -> tuple[int, int, str, float, str] | None:
        for s in self.secciones:
            if s[0] <= tick < s[1]:
                return s
        return self.secciones[-1] if self.secciones and tick >= self.secciones[-1][0] else None

    def perfil_en(self, tick: float) -> PerfilAgogico:
        s = self.seccion_de(tick)
        return PERFILES[s[4] if s else "normal"]

    def construir_frases(self) -> list[Frase]:
        frases = frases_del_plan(self.plan, self.compases, self.q) if self.plan else []
        self.secciones_sin_plan = []
        if not frases:
            self.secciones_sin_plan = secciones_por_novedad(self.ruta_eventos)
            frases = frases_por_defecto(self.compases, self.secciones_sin_plan)
        if frases:
            frases[-1].final = True
            frases[-1].nivel = 4
            frases[-1].elidida = False
            frases[-1].fin = max(frases[-1].fin, self.fin_total)
            # Una sección final corta (≤ 4 compases: la tónica tenida, una codetta) tras una frontera
            # abierta (semicadencia, cadencia rota) es la resolución de esa frase: sin respiro ni
            # vuelta al pulso en medio; el rit. final abarca las dos. (Un consecuente de 4 compases
            # dentro de la misma sección no: es un período.)
            if len(frases) > 1 and self.plan and self.op.jerarquia:
                prev, ult = frases[-2], frases[-1]
                largo = sum(1 for c in self.compases if ult.ini <= c.ini < ult.fin)
                if largo <= 4 and prev.cadencia not in CONCLUSIVAS and prev.seccion != ult.seccion:
                    ult.ini = prev.ini
                    frases.pop(-2)
        if not self.op.jerarquia:                            # como antes: todas las fronteras iguales
            for f in frases[:-1]:
                f.nivel, f.elidida = 1, False
        frases = self._subdividir(frases)
        self.construir_secciones()
        for f in frases:
            # el perfil de la frase es el de la sección de su llegada (la cadencia manda)
            s = self.seccion_de(max(f.ini, min(f.llegada, f.fin - 1)))
            f.perfil = s[4] if s else "normal"
        clima = None
        if self.plan and isinstance(self.plan.get("climax"), dict):
            clima = self.plan["climax"].get("compas")
        for f in frases:
            mel = [n for n in self.notas if n.rol == "melodia" and f.ini <= n.ini < f.llegada]
            if clima:
                en_clima = [n for n in mel if n.compas == int(clima)]
                if en_clima:
                    mel = en_clima
            if mel:
                alto = max(n.altura for n in mel)
                f.pico = min(n.ini for n in mel if n.altura == alto)
            else:
                f.pico = f.ini + round(0.6 * (f.fin - f.ini))
            u = (f.pico - f.ini) / max(1, f.fin - f.ini)
            u = min(max(u, 0.3), 0.85)
            f.pico = f.ini + round(u * (f.fin - f.ini))
        self.frases = frases
        self.resumen.frases = frases
        return frases

    def _subdividir(self, frases: list[Frase]) -> list[Frase]:
        """Las frases del plan de más de 12 compases (un tramo sin cadencia: desarrollo, pedal…) se
        parten en subfrases de 8 compases (de 4 si el compás dura más de 1,2 s), para el arco de
        dinámica y de tempo. La frontera de una subfrase no frena ni respira (elidida): solo la
        cadencia del plan lo hace."""
        res: list[Frase] = []
        for f in frases:
            cs = [c for c in self.compases if f.ini <= c.ini < f.fin]
            if len(cs) <= 12 or not self.op.jerarquia:
                res.append(f)
                continue
            dur_c = (self.mapa.segundos(cs[-1].fin) - self.mapa.segundos(cs[0].ini)) / len(cs)
            trozo = 4 if dur_c > 1.2 else 8
            n = max(2, round(len(cs) / trozo))
            cortes = [cs[round(k * len(cs) / n)].ini for k in range(1, n)]
            inis = [f.ini] + cortes
            fins = cortes + [f.fin]
            for k, (a, b) in enumerate(zip(inis, fins)):
                if k == len(inis) - 1:
                    res.append(Frase(a, b, f.llegada, f.cadencia, f.final, f.tension, 0, f.seccion, f.nivel,
                                     f.elidida, f.perfil))
                else:
                    ultimo = self.compas_de(b - 1)
                    res.append(Frase(a, b, ultimo.ini, "fin", False, f.tension, 0, f.seccion, 1, True, f.perfil))
        return res

    def frase_de(self, tick: float) -> Frase | None:
        for f in self.frases:
            if f.ini <= tick < f.fin:
                return f
        return self.frases[-1] if self.frases and tick >= self.frases[-1].ini else None

    # ------------------------------------------------------------------ agógica

    def factor_tempo(self, tick: float) -> float:
        f = self.frase_de(tick)
        if f is None:
            return 1.0
        op = self.op
        pf = PERFILES.get(f.perfil, PERFILES["normal"])
        u = (tick - f.ini) / max(1, f.fin - f.ini)
        up = (f.pico - f.ini) / max(1, f.fin - f.ini)
        # Arco de frase (Todd): más rubato con más tensión y en los perfiles líricos.
        amplitud = op.arco_tempo * self.k_rubato * (0.7 + 0.075 * f.tension) * pf.arco
        factor = 1 + amplitud * arco(u, up, -0.5, 0.0)
        factor *= self._arco_seccion(tick)
        factor *= self._clima_tempo(tick)
        # Ritardando de cadencia (Friberg y Sundberg 1999): hondo y largo según el nivel.
        c = self.compas_de(f.llegada)
        largo_compas = c.fin - c.ini
        if f.final:
            w = op.rit_final if op.rit_final is not None else pf.final
            qexp = 3.0
            # Friberg y Sundberg: el rit. final empieza al menos ~1,3 s antes de la última nota.
            largo = min(1.5 * largo_compas, max(largo_compas, 0.25 * (f.fin - f.ini)))
            largo = max(largo, self._ticks_de(1.3, f.llegada))
        elif f.elidida or f.nivel < pf.nivel_rit:
            w, qexp, largo = 1.0, 2.0, 0
        else:
            nivel = min(f.nivel, 3)
            hondura = RIT_NIVEL[nivel] * pf.rit * (0.75 + 0.25 * PESO_CADENCIA.get(f.cadencia, 0.6))
            w = 1 - hondura
            qexp = 2.0
            largo = max(RIT_LARGO[nivel] * largo_compas, self._ticks_de(RIT_LARGO_S[nivel], f.llegada))
        if self._rit_escrito(f):
            # La partitura ya frena: el intérprete pone lo que falte hasta su tempo terminal (sobre el
            # tempo escrito al empezar la frase) y, como mínimo, `rit_escrito` del suyo.
            razon = self.mapa.us_en(f.ini + 1) / max(1, self.mapa.us_en(max(f.ini, self.ultimo_ataque if f.final
                                                                          else f.llegada) - 1))
            objetivo = w + (1 - w) * 0.15           # algo menos hondo: la forma la ha escrito el compositor
            w = min(1 - (1 - w) * op.rit_escrito, max(w, min(1.0, objetivo / razon)))
        # En la frase final, el rit. termina en el último ataque: la nota final se sostiene a
        # ese tempo terminal (Friberg y Sundberg: w es el tempo de la última nota).
        llegada = max(f.llegada, self.ultimo_ataque) if f.final else f.llegada
        largo = min(largo, max(1, llegada - f.ini))
        a = llegada - largo
        if f.final:
            self.inicio_rit_final = a
        if largo <= 0 or w >= 1.0:
            return factor
        if a <= tick < llegada:
            factor *= ritardando((tick - a) / largo, w, qexp)
        elif tick >= llegada:
            if f.final:
                factor *= w
            else:                                                   # vuelta al pulso
                y = (tick - f.llegada) / max(1, f.fin - f.llegada)
                factor *= w + (1 - w) * y ** 0.7
        return factor

    def _ticks_de(self, segundos: float, hasta: int) -> int:
        """Ticks que ocupan `segundos` de tempo escrito justo antes de `hasta`."""
        t0 = self.mapa.segundos(hasta)
        return max(0, round(hasta - self.mapa.tick_de(max(0.0, t0 - segundos))))

    def _arco_seccion(self, tick: float) -> float:
        """Arco de tempo de sección, por encima del de la frase (modelo jerárquico de Todd 1985):
        algo más de movimiento hacia los dos tercios de la sección y reposo al final."""
        s = self.seccion_de(tick)
        if s is None or not self.op.jerarquia:
            return 1.0
        a, b, _, tension, perfil = s
        amp = PERFILES[perfil].seccion * self.k_rubato * (0.7 + 0.075 * tension)
        return 1 + amp * arco((tick - a) / max(1, b - a), 0.62, -0.4, -0.2)

    def _clima(self) -> tuple[int, int, int, int] | None:
        """(inicio de la subida, cima, fin de la cima, fin de la bajada) en ticks, del [climax] del plan."""
        if not self.op.clima or not self.plan or not isinstance(self.plan.get("climax"), dict):
            return None
        if hasattr(self, "_clima_cache"):
            return self._clima_cache
        res = None
        try:
            n = int(self.plan["climax"].get("compas", 0))
        except (TypeError, ValueError):
            n = 0
        por_numero = {c.numero: c for c in self.compases}
        c = por_numero.get(n)
        if c is not None:
            s = self.seccion_de(c.ini)
            antes = por_numero.get(max(self.compases[0].numero, n - 8))
            subida = max(antes.ini if antes else c.ini, s[0] if s else 0)
            fin_cima = por_numero.get(n + 1, c).fin if n + 1 in por_numero else c.fin
            bajada = por_numero.get(n + 5)
            res = (subida, c.ini, fin_cima, bajada.ini if bajada else self.fin_total)
        self._clima_cache = res
        return res

    def _clima_tempo(self, tick: float) -> float:
        """Empuje hacia el clímax (+2 % en los dos compases de antes) y un ensanche en la cima
        (−5 %, que se recupera en un compás), escalados por el perfil."""
        cl = self._clima()
        if cl is None:
            return 1.0
        _, cima, fin_cima, _ = cl
        k = self.perfil_en(cima).clima
        c = self.compas_de(cima)
        largo = c.fin - c.ini
        if cima - 2 * largo <= tick < cima:
            return 1 + 0.02 * k * _sin2((tick - (cima - 2 * largo)) / (2 * largo))
        if cima <= tick < fin_cima:
            return 1 - 0.05 * k * _sin2(min(1.0, (tick - cima) / max(1, 0.25 * largo)))
        if fin_cima <= tick < fin_cima + largo:
            return 1 - 0.05 * k * (1 - _sin2((tick - fin_cima) / largo))
        return 1.0

    def _clima_vel(self, tick: float) -> float:
        """Puntos de velocidad del arco de la obra: suben hasta +5 en la cima y bajan en 4 compases."""
        cl = self._clima()
        if cl is None:
            return 0.0
        subida, cima, fin_cima, bajada = cl
        if subida <= tick < cima:
            return 5.0 * _sin2((tick - subida) / max(1, cima - subida))
        if cima <= tick < fin_cima:
            return 5.0
        if fin_cima <= tick < bajada:
            return 5.0 * (1 - _sin2((tick - fin_cima) / max(1, bajada - fin_cima)))
        return 0.0

    def _rit_escrito(self, f: Frase) -> bool:
        """¿Trae ya la partitura un rit. (\\tempoOculto más lento) en la cadencia de la frase?"""
        base = self.mapa.us_en(f.ini + 1)
        antes = self.mapa.us_en(max(f.ini, f.llegada - 1))
        en = self.mapa.us_en(f.llegada + 1)
        fin = self.mapa.us_en(max(f.ini, f.fin - 1))
        return max(antes, en, fin) > base * 1.04

    def construir_tempo(self) -> None:
        """Rejilla de semicorcheas: duración original de cada celda (con los rit. escritos
        suavizados), dividida por el factor de rubato, más los respiros; el cuerpo se
        normaliza para durar lo mismo que el original (el rubato devuelve lo que roba)."""
        q = self.q
        paso = max(1, q // 4)
        fin = self.fin_total
        celdas = list(range(0, fin, paso))
        orig = [self.mapa.segundos(min(t + paso, fin)) - self.mapa.segundos(t) for t in celdas]
        largo = [min(t + paso, fin) - t for t in celdas]
        spq = [o / (l / q) for o, l in zip(orig, largo)]                  # segundos por negra
        # «Più mosso» en lo lento, sin tempo escrito: algo más de tempo, como si lo escribiera (no se devuelve
        # en la normalización del rubato).
        if getattr(self, "mosso", None):
            for i, t in enumerate(celdas):
                for a, b, f in self.mosso:
                    if a <= t < b:
                        spq[i] /= f
            orig = [x * l / q for x, l in zip(spq, largo)]
        # Techo de la stretta: desde la primera sección «stretta», el tempo escrito no pasa de
        # +techo sobre el de la obra (el oyente se pierde por encima de +10–15 %; perfil de gusto).
        self.techo = None
        stretta = next((sec for sec in self.secciones if sec[4] == "stretta"), None)
        if self.op.techo_stretta is not None and stretta is not None:
            # el tempo de referencia: el de la obra o, si es mayor, la mediana del de las secciones
            # movidas anteriores (en la Csárdás, el plan da un pulso medio con el lassú; la referencia
            # es el friss)
            movidas = sorted(self._tempo_escrito(a, b) for a, b, _, _, pf in self.secciones
                             if b <= stretta[0] and pf in ("danza", "normal", "vals"))
            base = max(self.tempo_obra_negra(), movidas[len(movidas) // 2] if movidas else 0.0)
            spq_min = 60 / (base * (1 + self.op.techo_stretta))
            topados = 0
            for i, t in enumerate(celdas):
                if t >= stretta[0] and spq[i] < spq_min * 0.999:
                    spq[i] = spq_min
                    topados += 1
            if topados:
                maximo = max(60 / (o / (l / q)) for o, l, t in zip(orig, largo, celdas) if t >= stretta[0])
                self.techo = (base * (1 + self.op.techo_stretta), maximo)
                orig = [x * l / q for x, l in zip(spq, largo)]
        # Suavizar los escalones que frenan (rit. escrito con \tempoOculto): rampa de un pulso.
        suave = spq[:]
        ventana = max(1, q // paso)
        for i in range(1, len(spq)):
            if spq[i] > spq[i - 1] * 1.03:
                a, b = spq[i - 1], spq[i]
                for k in range(-ventana, ventana):
                    j = i + k
                    if 0 <= j < len(spq):
                        suave[j] = a + (b - a) * (k + ventana + 0.5) / (2 * ventana)
        self.inicio_rit_final = fin
        nuevos = [s * l / q / self.factor_tempo(t + l / 2) for s, l, t in zip(suave, largo, celdas)]
        # Vals: la rueda del compás (el 1.er tiempo algo corto, el 2.º llega antes; PESOS_VALS).
        if self.op.vals:
            for i, t in enumerate(celdas):
                c = self.compas_de(t)
                if c.num == 3 and c.den == 4 and self.perfil_en(t).nombre == "vals":
                    pulso = (c.fin - c.ini) // 3
                    nuevos[i] *= PESOS_VALS[min(2, int((t - c.ini) // max(1, pulso)))]
        # Respiros antes de cada frase nueva (repartidos en la corchea previa), según el nivel de
        # la frontera y el perfil de la frase que acaba.
        self.respiros: dict[int, float] = {}
        if self.op.respiro:
            for prev, f in zip(self.frases, self.frases[1:]):
                pf = PERFILES.get(prev.perfil, PERFILES["normal"])
                if not self.op.jerarquia:
                    ms = RESPIRO_MS.get(prev.cadencia, 120) + (40 if prev.seccion != f.seccion else 0)
                    tope = 0.45
                elif prev.elidida or prev.nivel < pf.nivel_respiro:
                    continue
                else:
                    nivel = min(prev.nivel, 3)
                    ms = RESPIRO_NIVEL_MS[nivel] * pf.respiro * (0.8 + 0.2 * PESO_CADENCIA.get(prev.cadencia, 0.6))
                    tope = RESPIRO_TOPE[nivel]
                c = self.compas_de(f.ini - 1)
                pulso_s = self.mapa.us_en(f.ini - 1) / 1e6 * _pulso_ticks(c, q) / q
                ms = min(ms, tope * pulso_s * 1000)
                self.respiros[f.ini] = ms / 1000
                afectadas = [i for i, t in enumerate(celdas) if f.ini - q // 2 <= t < f.ini]
                for i in afectadas:
                    nuevos[i] += ms / 1000 / len(afectadas)
        # Normalización del cuerpo: todo salvo el ritardando final, que es el único tiempo que
        # no se devuelve.
        corte = min(self.inicio_rit_final, fin)
        cuerpo = [i for i, t in enumerate(celdas) if t < corte]
        so = sum(orig[i] for i in cuerpo)
        sn = sum(nuevos[i] for i in cuerpo)
        g = so / sn if sn else 1.0
        for i in cuerpo:
            nuevos[i] *= g
        if self.techo:                     # el rubato devuelto no puede saltarse el techo
            for i, t in enumerate(celdas):
                if t >= stretta[0]:
                    nuevos[i] = max(nuevos[i], spq_min * largo[i] / q)
        self.resumen.duracion_cuerpo_original = so
        self.resumen.duracion_cuerpo_nueva = sum(nuevos[i] for i in cuerpo)
        cambios = []
        ultimo = None
        for t, s, l in zip(celdas, nuevos, largo):
            us = max(1, round(s / (l / q) * 1e6))
            if ultimo is None or abs(us - ultimo) > ultimo * 0.001:
                cambios.append((t, us))
                ultimo = us
        self.mapa_nuevo = MapaTempo(q, cambios)

    # ------------------------------------------------------------------ dinámica

    def _flujos_dinamica(self) -> dict[str, list[tuple[float, str, str]]]:
        flujos: dict[str, list] = defaultdict(list)
        for e in self.eventos or []:
            if e.tipo in ("dinamica", "cresc", "decresc") and not e.gracia:
                flujos[e.pentagrama].append((round(e.t * 4 * self.q), e.tipo, e.valores[0] if e.valores else ""))
        for v in flujos.values():
            v.sort(key=lambda x: x[0])
        return flujos

    def _curva_dinamica(self, flujo: list[tuple[int, str, str]]):
        """Función tick → velocidad base: dinámicas absolutas en escalón y reguladores en rampa
        (hasta la dinámica de llegada; si no la hay o va en sentido contrario, ±10 puntos)."""
        puntos: list[tuple[int, float]] = []
        nivel = float(DINAMICA_VEL["mf"])
        abierto: tuple[int, float, int] | None = None            # (tick, nivel, dirección)

        def cerrar(t: int, destino: float | None) -> None:
            nonlocal nivel, abierto
            t0, v0, d = abierto
            libre = v0 + 10 * d
            if destino is None or (destino - v0) * d <= 0:
                destino_rampa = libre
            else:
                destino_rampa = destino
            puntos.append((t0, v0))
            puntos.append((max(t0 + 1, t - 1), destino_rampa))
            nivel = destino_rampa
            abierto = None

        for t, tipo, v in flujo:
            if tipo == "dinamica":
                if v not in DINAMICA_VEL and v != "fp":
                    continue
                nuevo = float(DINAMICA_VEL.get(v, DINAMICA_VEL["p"]))
                if abierto:
                    cerrar(t, nuevo)
                puntos.append((t - 1, nivel))
                puntos.append((t, nuevo))
                nivel = nuevo
            else:
                if abierto:
                    cerrar(t, None)
                    puntos.append((t, nivel))
                abierto = (t, nivel, 1 if tipo == "cresc" else -1)
        if abierto:
            cerrar(abierto[0] + 4 * self.q, None)
        if not puntos:
            return None
        puntos.sort(key=lambda p: p[0])
        ts = [p[0] for p in puntos]

        def base(tick: float) -> float:
            i = bisect.bisect_right(ts, tick) - 1
            if i < 0:
                return puntos[0][1]
            if i + 1 >= len(puntos):
                return puntos[-1][1]
            (t0, v0), (t1, v1) = puntos[i], puntos[i + 1]
            return v0 if t1 <= t0 else v0 + (v1 - v0) * (tick - t0) / (t1 - t0)

        return base

    def reguladores(self, pentagrama: str) -> list[tuple[int, int, int]]:
        """(ini, fin, dirección) de los reguladores de un pentagrama (para la expresión)."""
        flujo = self._flujos_dinamica().get(pentagrama, [])
        res = []
        for i, (t, tipo, v) in enumerate(flujo):
            if tipo in ("cresc", "decresc"):
                fin = next((x[0] for x in flujo[i + 1:]), t + 4 * self.q)
                res.append((t, max(fin, t + 1), 1 if tipo == "cresc" else -1))
        return res

    def dinamica(self) -> None:
        op = self.op
        flujos = self._flujos_dinamica()
        curvas = {}
        for p in self.pistas:
            flujo = flujos.get(p.nombre)
            if not flujo or not any(x[1] == "dinamica" for x in flujo):
                prefijo = p.nombre.split("-")[0]
                cand = [k for k in flujos if k != p.nombre and k.startswith(prefijo) and
                        not any(k == x.nombre for x in self.pistas)]
                flujo = flujos.get(cand[0]) if cand else None
            curvas[p.indice] = self._curva_dinamica(flujo) if flujo else None
        # Grupos de ataque simultáneo en cada pista (acordes).
        grupos: dict[tuple[int, int], list[Nota]] = defaultdict(list)
        for n in self.notas:
            grupos[(n.pista, n.ini)].append(n)
        # Densidad del acompañamiento: ataques por pulso alrededor de cada nota.
        ataques_acomp = sorted(n.ini for n in self.notas if n.rol == "acomp")
        mel_por_frase: dict[int, list[int]] = defaultdict(list)
        for n in self.notas:
            if n.rol == "melodia":
                f = self.frase_de(n.ini)
                mel_por_frase[id(f)].append(n.altura)
        for n in self.notas:
            curva = curvas.get(n.pista)
            v = curva(n.ini) if curva else float(n.vel)
            n.vel_base = v
            f = self.frase_de(n.ini)
            if f is not None:
                u = (n.ini - f.ini) / max(1, f.fin - f.ini)
                up = (f.pico - f.ini) / max(1, f.fin - f.ini)
                amp = op.arco_vel * (0.75 + 0.06 * f.tension)
                if op.perfiles:
                    amp *= PERFILES.get(f.perfil, PERFILES["normal"]).dinamica
                if n.rol == "acomp":
                    amp *= 0.7
                # la relajación del final, más honda cuanto más alta la frontera
                hondo = 1.0 + (0.12 * (min(f.nivel, 4) - 1) if op.jerarquia and not f.elidida else 0.0)
                v += amp * arco(u, up, -0.4, -hondo)
            if op.jerarquia:                                    # arco de sección (±2)
                sec = self.seccion_de(n.ini)
                if sec is not None:
                    v += 2.0 * arco((n.ini - sec[0]) / max(1, sec[1] - sec[0]), 0.62, -0.5, -0.5)
            v += self._clima_vel(n.ini)
            # Acento métrico leve
            c = self.compas_de(n.ini)
            pulso = _pulso_ticks(c, self.q)
            pos = n.ini - c.ini
            k = 0.5 if n.rol == "melodia" else 1.0
            if abs(pos) <= 2:
                v += op.acento_metrico * k
                if op.vals and c.num == 3 and c.den == 4 and n.rol == "acomp" and self.perfil_en(n.ini).nombre == "vals":
                    v += 2.0                                     # vals: el 1.er tiempo, apoyado
            elif pos % pulso <= 2 or pulso - pos % pulso <= 2:
                mitad = (c.fin - c.ini) / 2
                v += op.acento_metrico * k * (0.5 if abs(pos - mitad) <= 2 and c.num in (4, 12) else 0.2)
            else:
                v -= op.acento_metrico * k * 0.5
            if n.rol == "melodia":
                alturas = mel_por_frase.get(id(f)) or [n.altura]
                media = sum(alturas) / len(alturas)
                v += max(-4.0, min(4.0, 0.3 * (n.altura - media)))     # «agudo, más fuerte»
                dur_s = self.mapa.segundos(n.ini + n.notado) - self.mapa.segundos(n.ini)
                if n.notado >= 2 * self.q and dur_s >= 1.0:
                    v += 5
                elif n.notado >= self.q and dur_s >= 0.6:
                    v += 3
            else:
                g = grupos[(n.pista, n.ini)]
                if len(g) >= 3 and min(x.altura for x in g) < n.altura < max(x.altura for x in g):
                    v -= 3                                               # voces interiores
            if n.acento:
                v += 10
            if n.rol == "acomp":
                if curva is not None:                           # solo con dinámica escrita
                    n.contencion = op.contencion_forte * max(0.0, n.vel_base - DINAMICA_VEL["mf"])
                a = bisect.bisect_left(ataques_acomp, n.ini - pulso)
                b = bisect.bisect_left(ataques_acomp, n.ini + pulso)
                densidad = (b - a) / 2
                if densidad > op.densidad_libre:
                    n.contencion += min(op.densidad_max, op.contencion_densidad * math.log2(densidad / op.densidad_libre))
                v -= n.contencion
            v += self.rnd.gauss(0, op.jitter_vel)
            n.vel_nueva = int(round(min(127, max(1, v))))
        self._equilibrar()

    def _equilibrar(self) -> None:
        """La melodía, entre 8 y 15 puntos por encima del acompañamiento que suena con ella.

        El margen no es fijo: parte de 11,5 y se mueve con la mitad del modelado expresivo de
        la propia melodía (arco, culminante, notas largas, acentos), para que la línea conserve
        su forma dentro de la franja. El contracanto de la cuerda queda entre −2 y +5. El margen
        se mide frente al acompañamiento antes de su contención en forte: lo que el piano se
        recoge en f y ff se suma al margen, no se le quita a la melodía."""
        lo, hi = self.op.margen_melodia
        centro = (lo + hi) / 2
        acomp = sorted((n for n in self.notas if n.rol == "acomp"), key=lambda n: n.ini)
        inis = [n.ini for n in acomp]
        margenes = []

        def entorno(n: Nota) -> float | None:
            a = bisect.bisect_left(inis, n.ini - self.q)
            b = bisect.bisect_right(inis, n.ini + self.q)
            vs = [acomp[i].vel_nueva + acomp[i].contencion for i in range(a, b)]
            # y lo que sigue sonando (un acorde largo atacado antes)
            k = bisect.bisect_left(inis, n.ini - 8 * self.q)
            vs += [m.vel_nueva + m.contencion for m in acomp[k:a] if m.ini + m.notado > n.ini]
            return sum(vs) / len(vs) if vs else None

        for n in self.notas:
            if n.rol not in ("melodia", "contracanto"):
                continue
            ref = entorno(n)
            if ref is None:
                continue
            expresivo = n.vel_nueva - n.vel_base
            if n.rol == "melodia":
                margen = min(hi, max(lo, centro + 0.5 * expresivo))
                n.vel_nueva = int(min(127, math.ceil(ref + margen - 0.5) if margen <= lo else round(ref + margen)))
                n.vel_nueva = max(n.vel_nueva, math.ceil(ref + lo))
                margenes.append(n.vel_nueva - ref)
            else:
                margen = min(5.0, max(-2.0, 1.5 + 0.5 * expresivo))
                n.vel_nueva = int(round(min(127, ref + margen)))
        self.resumen.margen_melodia = margenes
        self.resumen.contencion_max = max((n.contencion for n in acomp), default=0.0)
        mel = sorted((n for n in self.notas if n.rol == "melodia"), key=lambda n: n.ini)
        self.resumen.salto_max_melodia = max((abs(a.vel_nueva - b.vel_nueva) for a, b in zip(mel, mel[1:])
                                             if b.ini - a.fin < 2 * self.q), default=0)

    # ------------------------------------------------------------------ tiempo de cada nota

    def caracter_ms(self) -> float:
        if self.op.melodia_ms is not None:
            return self.op.melodia_ms
        obra = (self.plan or {}).get("obra", {})
        texto = f"{obra.get('caracter', '')} {obra.get('estilo', '')}".lower()
        tempo = float(obra.get("tempo", 0) or 60e6 / self.mapa.us_en(0))
        if any(x in texto for x in LIRICOS) or tempo < 80:
            return 8.0                    # cantabile: la melodía, un poco por detrás («canta encima»)
        return -10.0                      # animado: por delante, tira del conjunto

    def tiempos(self) -> None:
        op = self.op
        mapa = self.mapa_nuevo
        s = mapa.segundos
        mel_ms = self.caracter_ms()
        self.resumen.melodia_ms = mel_ms
        # Ataques: grupos de acorde del piano (las dos manos juntas).
        grupos: dict[int, list[Nota]] = defaultdict(list)
        for n in self.notas:
            if self.pistas[n.pista].tipo != "cuerda":
                grupos[n.ini].append(n)
        desplaz: dict[int, float] = {}
        for tick, g in grupos.items():
            comun = self.rnd.gauss(0, op.jitter_ms) / 1000
            g = sorted(g, key=lambda n: n.altura)
            mel = [n for n in g if n.rol == "melodia"]
            resto = [n for n in g if n.rol != "melodia"]
            k = len(resto)
            if any(n.arpegio for n in g):
                tramo = min(250.0, 40.0 * (len(g) - 1))
                resto = g
                mel = []
                k = len(g)
            else:
                tramo = min(op.arpegio_ms[1], op.arpegio_ms[0] + 4.0 * max(0, k - 2)) if k >= 2 else 0.0
                if k >= 2 and min(n.notado for n in resto) < self.q:
                    tramo *= 0.6                                     # acordes repetidos y cortos
            for i, n in enumerate(resto):
                off = (tramo * i / (k - 1) if k >= 2 else 0.0) / 1000
                desplaz[id(n)] = comun + off + self.rnd.gauss(0, 1.0) / 1000
            for n in mel:                                            # la voz de arriba, adelantada
                desplaz[id(n)] = comun - 0.010 + self.rnd.gauss(0, 1.0) / 1000
        jitter_cuerda: dict[tuple[int, int], float] = {}
        for n in self.notas:
            if self.pistas[n.pista].tipo == "cuerda":
                base = mel_ms if n.rol == "melodia" else mel_ms * 0.5
                clave = (n.pista, n.ini)                      # las dobles cuerdas, juntas
                if clave not in jitter_cuerda:
                    jitter_cuerda[clave] = self.rnd.gauss(0, op.jitter_ms * 1.2)
                desplaz[id(n)] = (base + jitter_cuerda[clave]) / 1000
        # Siguiente ataque de cada nota en su pista (para el legato).
        por_pista: dict[int, list[int]] = defaultdict(list)
        for n in self.notas:
            por_pista[n.pista].append(n.ini)
        for k in por_pista:
            por_pista[k] = sorted(set(por_pista[k]))
        notas_por_ataque: dict[tuple[int, int], list[Nota]] = defaultdict(list)
        for n in self.notas:
            notas_por_ataque[(n.pista, n.ini)].append(n)
        inicios_frase = {f.ini for f in self.frases[1:]}
        for n in self.notas:
            n.on_s = max(0.0, s(n.ini) + desplaz.get(id(n), 0.0))
        for n in self.notas:
            fin_escrito = n.ini + max(n.notado, 1)
            dur_s = s(fin_escrito) - s(n.ini)
            inis = por_pista[n.pista]
            k = bisect.bisect_right(inis, n.ini)
            sig = inis[k] if k < len(inis) else None
            if n.artic == "legato" and sig is not None and sig <= fin_escrito + 2:
                siguientes = notas_por_ataque[(n.pista, sig)]
                on_sig = min(x.on_s for x in siguientes)
                if any(x.altura == n.altura for x in siguientes):
                    off = on_sig - 0.015
                else:
                    ioi = on_sig - n.on_s
                    solape = min(op.solape_legato_ms[1], max(op.solape_legato_ms[0], 0.08 * ioi * 1000))
                    off = on_sig + solape / 1000
            elif n.artic == "staccato":
                off = n.on_s + min(dur_s * op.staccato, 0.25)
            elif n.artic == "staccatissimo":
                off = n.on_s + min(dur_s * 0.25, 0.15)
            elif n.artic == "portato":
                off = n.on_s + dur_s * 0.75
            elif n.artic == "tenuto":
                off = n.on_s + dur_s * 0.98
            else:
                lo, hi = op.normal
                r = lo + (hi - lo) * min(1.0, max(0.0, (dur_s - 0.15) / 0.85))
                off = n.on_s + dur_s * r
            # Respiro: la cuerda despega el arco antes de la frase nueva.
            if self.pistas[n.pista].tipo == "cuerda" and fin_escrito in inicios_frase or \
                    (self.pistas[n.pista].tipo == "cuerda" and any(abs(fin_escrito - t) <= 2 for t in inicios_frase)):
                t_frase = min(inicios_frase, key=lambda t: abs(t - fin_escrito))
                off = min(off, s(t_frase) - 0.6 * self.respiros.get(t_frase, 0.1))
            n.off_s = max(n.on_s + 0.03, off)

    # ------------------------------------------------------------------ portamento

    def _culminante(self, f: Frase) -> Nota | None:
        mel = [n for n in self.notas if n.rol == "melodia" and f.ini <= n.ini < max(f.llegada, f.ini + 1)
               and self.pistas[n.pista].es_cuerda]
        return max(mel, key=lambda n: (n.altura, -n.ini)) if mel else None

    def portamentos(self) -> dict[int, list[tuple[float, int]]]:
        """Portamento «L» (Flesch 1924) en los saltos ligados líricos de la melodía de la cuerda:
        la nota nueva entra 1–2 semitonos por el lado de donde viene y llega con una curva
        logística (Yang, Rajab y Chew 2016) en 80–180 ms, que se roban al final de la nota anterior
        (la nueva se adelanta un 60 % del deslizamiento: llega a su altura cerca del tiempo).
        Solo bajo ligadura, desde una 3.ª menor, en carácter lírico, nunca en el barroco, y como
        mucho `portamento_por_frase` por frase: los que van a la culminante o caen a la cadencia.
        Devuelve (segundos, valor de 14 bits) de pitch bend por pista; vuelve a 8192 al llegar."""
        op = self.op
        res: dict[int, list[tuple[float, int]]] = {}
        if not op.portamento or self.seco or self.caracter_ms() <= 0:
            return res
        por_pista: dict[int, list[Nota]] = defaultdict(list)
        for n in self.notas:
            if self.pistas[n.pista].es_cuerda:
                por_pista[n.pista].append(n)
        for pista, notas in por_pista.items():
            notas.sort(key=lambda n: (n.ini, n.altura))
            ataques: dict[int, list[Nota]] = defaultdict(list)
            for n in notas:
                ataques[n.ini].append(n)
            inis = sorted(ataques)
            candidatos = []
            for a, b in zip(inis, inis[1:]):
                if len(ataques[a]) != 1 or len(ataques[b]) != 1:
                    continue                                   # dobles cuerdas: no
                n, m = ataques[a][0], ataques[b][0]
                salto = m.altura - n.altura
                if (n.rol != "melodia" or n.artic != "legato" or abs(salto) < op.portamento_min
                        or n.off_s <= m.on_s or m.on_s - n.on_s < 0.3 or m.notado < self.q // 2):
                    continue
                f = self.frase_de(m.ini)
                if f is None:
                    continue
                cul = self._culminante(f)
                puntos = abs(salto) / 12
                if cul is m:
                    puntos += 2                                # hacia la culminante
                elif salto < 0 and m.ini >= f.llegada - 2 * self.q:
                    puntos += 1.5                              # el suspiro de la cadencia
                else:
                    continue
                candidatos.append((puntos, id(f), n, m, salto))
            elegidos: dict[int, int] = defaultdict(int)
            lista: list[tuple[float, int]] = []
            for puntos, fid, n, m, salto in sorted(candidatos, key=lambda c: -c[0]):
                if elegidos[fid] >= op.portamento_por_frase:
                    continue
                elegidos[fid] += 1
                lo, hi = op.portamento_ms
                d = min(hi, max(lo, 0.25 * (m.on_s - n.on_s) * 1000)) / 1000
                adelanto = min(0.6 * d, 0.4 * (m.on_s - n.on_s))
                m.on_s -= adelanto
                n.off_s -= adelanto
                semitonos = (1 if abs(salto) <= 4 else 2) * (-1 if salto > 0 else 1)
                pasos = max(4, int(d / 0.01))
                for k in range(pasos + 1):
                    u = k / pasos
                    # logística normalizada: casi todo el cambio, cerca del final
                    lg = 1 / (1 + math.exp(-10 * (u - 0.6)))
                    lg0, lg1 = 1 / (1 + math.exp(6)), 1 / (1 + math.exp(-4))
                    resto = 1 - (lg - lg0) / (lg1 - lg0)
                    valor = 8192 + round(semitonos * resto / 2 * 8191)
                    lista.append((m.on_s - 0.002 + u * d if k else m.on_s - 0.002, max(0, min(16383, valor))))
                lista.append((m.on_s + d + 0.001, 8192))
                self.resumen.portamentos += 1
            if lista:
                res[pista] = sorted(lista)
        return res

    # ------------------------------------------------------------------ pedal

    def pedal(self) -> dict[int, list[tuple[float, int]]]:
        """(segundos, valor) de CC64 por pista de piano."""
        op = self.op
        s = self.mapa_nuevo.segundos
        res: dict[int, list[tuple[float, int]]] = {}
        pianos = [p for p in self.pistas if p.tipo == "piano"]
        trae = any(e.es_canal and e.tipo == 0xB0 and e.datos[1] == 64
                   for p in pianos for e in self.midi.pistas[p.indice])
        ataques = sorted({n.on_s for n in self.notas if self.pistas[n.pista].tipo == "piano"})

        def primer_ataque(t: float) -> float:
            i = bisect.bisect_left(ataques, t - 0.03)
            return ataques[i] if i < len(ataques) and ataques[i] - t < 0.08 else t

        if trae:
            self.resumen.pedal = "el de la partitura, sincopado"
            for p in pianos:
                evs = sorted((e for e in self.midi.pistas[p.indice]
                              if e.es_canal and e.tipo == 0xB0 and e.datos[1] == 64), key=lambda e: e.tick)
                lista = []
                for i, e in enumerate(evs):
                    t = s(e.tick)
                    pisado = e.datos[2] >= 64
                    cambio = any(abs(x.tick - e.tick) <= 2 and (x.datos[2] >= 64) != pisado for x in evs)
                    if pisado:
                        sig = next((s(x.tick) for x in evs[i + 1:] if x.datos[2] < 64 and x.tick > e.tick + 2), None)
                        retraso = op.pedal_pisa_ms / 1000 if cambio or e.tick == 0 else 0.0
                        if sig is not None:
                            retraso = min(retraso, 0.4 * (sig - t))
                        lista.append((primer_ataque(t) + retraso, e.datos[2]))
                    else:
                        lista.append((primer_ataque(t) + op.pedal_suelta_ms / 1000 if cambio else t, e.datos[2]))
                res[p.indice] = sorted(lista)
            return res
        if not pianos:
            return res
        if self.seco:
            self.resumen.pedal = f"sin pedal (estilo {'barroco' if self.barroco else 'neoclásico'})"
            return res
        # Generar el pedal: cambio en cada acorde del plan (o en cada compás y cambio de bajo).
        if self.plan:
            cambios = [t for t, _ in cambios_armonia(self.plan, self.compases, self.q)]
            self.resumen.pedal = "generado por cambio de armonía del plan"
        else:
            cambios = [c.ini for c in self.compases]
            self.resumen.pedal = "generado por compás"
        cambios = sorted(set(cambios))
        notas_piano = sorted((n for n in self.notas if self.pistas[n.pista].tipo == "piano"), key=lambda n: n.ini)
        lista: list[tuple[float, int]] = []
        pisado = False
        for i, t in enumerate(cambios):
            sonando = [n for n in notas_piano if n.ini <= t + 2 and n.ini + n.notado > t + 2]
            empieza = [n for n in notas_piano if abs(n.ini - t) <= 2]
            if not sonando and not empieza:
                if pisado:
                    lista.append((s(t), 0))
                    pisado = False
                continue
            t0 = primer_ataque(s(t))
            if pisado:
                lista.append((t0 + op.pedal_suelta_ms / 1000, 0))
            lista.append((t0 + op.pedal_pisa_ms / 1000, 127))
            pisado = True
        ultimo = max((n.off_s for n in notas_piano), default=0.0)
        if pisado:
            lista.append((ultimo + 0.3, 0))
        for p in pianos:
            res[p.indice] = sorted(lista)
        return res

    # ------------------------------------------------------------------ cuerda

    def expresion_cuerda(self) -> dict[int, list[tuple[float, int, int]]]:
        """(segundos, cc, valor) de CC11 y CC1 por pista de cuerda."""
        op = self.op
        res: dict[int, list[tuple[float, int, int]]] = {}
        for p in self.pistas:
            if not p.es_cuerda:
                continue
            notas = sorted((n for n in self.notas if n.pista == p.indice), key=lambda n: (n.on_s, -n.altura))
            if not notas:
                continue
            regs = self.reguladores(p.nombre)
            evs: list[tuple[float, int, int]] = [(0.0, 11, 112), (0.0, 1, 0)]
            if op.vibrato_cc21:
                evs.append((0.0, 21, 0))
            deriva = random.Random(op.semilla + 21 + p.indice)      # presión de arco: su propia semilla
            culminantes = {id(c) for c in (self._culminante(f) for f in self.frases) if c is not None}
            inicios_frase = [f.ini for f in self.frases[1:]]
            for i, n in enumerate(notas):
                fin = n.off_s
                siguiente = None
                for m in notas[i + 1:]:
                    if m.on_s > n.on_s + 0.005:
                        fin = min(fin, m.on_s)
                        siguiente = m.on_s
                        break
                dur = fin - n.on_s
                t0 = max(0.0, n.on_s - 0.004)
                # ¿Entra ligada (la anterior aún suena)? ¿Queda un hueco hasta la siguiente?
                entra_ligada = any(x.on_s < n.on_s - 0.005 and x.off_s > n.on_s + 0.001 for x in notas[max(0, i - 3):i])
                hueco = siguiente is None or n.off_s < siguiente - 0.01
                fin_escrito = n.ini + n.notado
                fin_frase = siguiente is None or any(abs(fin_escrito - t) <= 2 for t in inicios_frase)
                # Final de arco: despegue (détaché) o caída de fin de frase; el tenuto, sin despegue.
                caida = None                                # (segundos, puntos)
                if op.despegue and op.expresion and hueco and n.artic in ("normal", "portato", "legato"):
                    largo = n.off_s - n.on_s
                    if fin_frase and n.artic != "portato" and largo >= 0.3:
                        caida = (min(0.25, 0.4 * largo), 18)
                    elif n.artic != "legato":
                        caida = (min(0.08, 0.3 * largo), 10)
                if caida:
                    self.resumen.despegues += 1
                pesado = 3 if (op.despegue and n.artic == "tenuto") else 0

                def con_caida(t: float, val: float) -> int:
                    if caida and t > n.off_s - caida[0]:
                        val -= caida[1] * _sin2((t - (n.off_s - caida[0])) / caida[0])
                    return int(round(max(1, min(127, val))))

                if op.vibrato_cc21:
                    evs += self._vibrato_cc21(n, t0, dur, entra_ligada, id(n) in culminantes)
                if dur < 0.35 or not op.expresion:
                    if op.expresion:
                        evs.append((t0, 11, 112 + pesado))
                        if caida:
                            for k in range(1, 5):
                                t = n.off_s - caida[0] + k * caida[0] / 4
                                evs.append((t, 11, con_caida(t, 112)))
                    if op.vibrato:
                        evs.append((t0, 1, 18 if dur >= 0.2 else 8))
                    continue
                # Regulador que cubre la nota
                direccion = 0
                for a, b, d in regs:
                    if a <= n.ini + n.notado / 2 < b:
                        direccion = d
                hondura = min(1.0, (dur - 0.35) / 1.2)
                paso = 0.04
                pasos = max(2, int(dur / paso))
                f1, f2 = deriva.uniform(0.3, 1.0), deriva.uniform(0.3, 1.0)
                g1, g2 = deriva.uniform(0, 2 * math.pi), deriva.uniform(0, 2 * math.pi)
                for k in range(pasos + 1):
                    u = k / pasos
                    if direccion > 0:
                        val = 104 + 16 * hondura * _sin2(u)
                    elif direccion < 0:
                        val = 120 - 16 * hondura * _sin2(u)
                    else:                                  # messa di voce: crece y se posa
                        up = 0.6
                        forma = _sin2(u / up) if u <= up else 1 - 0.55 * _sin2((u - up) / (1 - up))
                        val = 106 + 18 * hondura * forma
                    tv = u * dur
                    if op.despegue:
                        if pesado and u < 0.3:
                            val += pesado * (1 - u / 0.3)
                        if dur > 1.0:                      # deriva lenta de la presión: ±4 (≈ ±0,6 dB)
                            val += 4 * min(1.0, (dur - 1.0) / 1.0) * (
                                0.6 * math.sin(2 * math.pi * f1 * tv + g1) + 0.4 * math.sin(2 * math.pi * f2 * tv + g2))
                    evs.append((t0 + tv, 11, con_caida(t0 + tv, val)))
                    if op.vibrato:
                        intensidad = 0.8 + 0.4 * min(1.0, max(0.0, (n.vel_nueva - 60) / 40))
                        objetivo = 38 * intensidad * self.k_vibrato
                        vib = 0.0 if tv < 0.12 else objetivo * min(1.0, (tv - 0.12) / 0.38)
                        evs.append((t0 + tv, 1, int(round(min(127, vib)))))
            # Quitar repeticiones del mismo valor
            limpio, ultimo = [], {}
            for t, cc, v in sorted(evs, key=lambda x: (x[0], x[1])):
                if ultimo.get(cc) == v:
                    continue
                limpio.append((t, cc, v))
                ultimo[cc] = v
            res[p.indice] = limpio
        return res

    def _vibrato_cc21(self, n: Nota, t0: float, dur: float, entra_ligada: bool,
                      culminante: bool) -> list[tuple[float, int, int]]:
        """Vibrato que crece en la nota (sección 8.5; Timmers y Desain 2000): 0 en las notas de
        menos de 0,25 s; en las medias (hasta 0,6 s), un 45 % tras 0,1 s; en las largas, 0 hasta
        0,2 s y en 0,6 s sube al 70 %, hasta el 100 % en forte y en la culminante. 100 % = CC21 100
        (unos ±30 cents con el LFO de Sonatina 4.0, que llega a ±40 con 127). En el barroco, el 40 %
        y más tarde. Si la nota entra ligada, el vibrato no vuelve a 0: arranca al 40 %."""
        if dur < 0.25:
            return [(t0, 21, 0)]
        forte = min(1.0, max(0.0, (n.vel_nueva - 75) / 25))
        if dur < 0.6:
            retardo, subida, objetivo = 0.1, 0.25, 45.0
        else:
            retardo, subida, objetivo = 0.2, 0.6, 70.0 + 30.0 * forte
            if culminante:
                objetivo = 100.0
        if self.barroco:
            objetivo *= 0.4
            retardo += 0.15
        inicial = 0.4 * objetivo if entra_ligada else 0.0
        self.resumen.vibrato_cc21 += 1
        evs = [(t0, 21, int(round(inicial)))]
        pasos = 8
        for k in range(1, pasos + 1):
            t = retardo + subida * k / pasos
            if t >= dur:
                break
            evs.append((t0 + t, 21, int(round(inicial + (objetivo - inicial) * _sin2(k / pasos)))))
        return evs

    # ------------------------------------------------------------------ ensamblaje

    def interpretar(self) -> Midi:
        self.analizar_articulacion()
        self.asignar_roles()
        self.construir_frases()
        self.construir_tempo()
        self.dinamica()
        self.tiempos()
        bends = self.portamentos()
        pedal = self.pedal()
        cuerda = self.expresion_cuerda()

        escala = 4 if self.q < 960 else 1
        q_out = self.q * escala
        mapa_out = MapaTempo(q_out, [(t * escala, us) for t, us in zip(self.mapa_nuevo.ticks, self.mapa_nuevo.us)])

        def tk(seg: float) -> int:
            return max(0, round(mapa_out.tick_de(seg)))

        conductor = next((i for i, p in enumerate(self.midi.pistas) if any(e.tipo_meta == 0x51 for e in p)), 0)
        salida = Midi(1 if len(self.midi.pistas) > 1 else self.midi.formato, q_out)
        # prioridad dentro del mismo tick: meta/programa, CC, nota off, nota on
        for i, evs in enumerate(self.midi.pistas):
            nuevos: list[tuple[int, int, int, EventoMidi]] = []
            orden = 0

            def poner(tick: int, prio: int, datos: bytes):
                nonlocal orden
                nuevos.append((tick, prio, orden, EventoMidi(tick, datos)))
                orden += 1

            for e in evs:
                if e.datos == b"\xff\x2f":
                    continue
                if e.tipo_meta == 0x51:
                    continue
                if e.es_canal and e.tipo in (0x80, 0x90):
                    continue
                if e.es_canal and e.tipo == 0xB0 and e.datos[1] == 64 and i in pedal:
                    continue
                if e.es_canal and e.tipo == 0xC0:
                    # el cambio de programa, un poco antes (por si la nota se adelanta)
                    t = max(0, tk(self.mapa_nuevo.segundos(e.tick) - 0.04))
                    poner(t, 0, e.datos)
                    continue
                poner(e.tick * escala, 0 if e.es_meta else 1, e.datos)
            if i == conductor:
                for t, us in zip(mapa_out.ticks, mapa_out.us):
                    poner(t, 0, bytes([0xFF, 0x51]) + us.to_bytes(3, "big"))
            canal = self.pistas[i].canal if self.pistas[i].canal is not None else 0
            for t, v in pedal.get(i, []):
                poner(tk(t), 1, bytes([0xB0 | canal, 64, v]))
            for t, cc, v in cuerda.get(i, []):
                poner(tk(t), 1, bytes([0xB0 | canal, cc, v]))
            for t, v in bends.get(i, []):
                poner(tk(t), 1, bytes([0xE0 | canal, v & 0x7F, v >> 7]))
            es_cuerda = self.pistas[i].es_cuerda
            for n in self.notas:
                if n.pista != i:
                    continue
                a, b = tk(n.on_s), tk(n.off_s)
                b = max(b, a + 1)
                if es_cuerda:                              # la articulación, para los motores que la usan
                    poner(a, 2, bytes([0xB0 | n.canal, CC_ARTICULACION, codigo_articulacion(n)]))
                poner(a, 3, bytes([0x90 | n.canal, n.altura, n.vel_nueva]))
                poner(b, 2, bytes([0x80 | n.canal, n.altura, 0]))
            nuevos.sort(key=lambda x: (x[0], x[1], x[2]))
            salida.pistas.append(self._sin_solapes_misma_nota([x[3] for x in nuevos]))
        self.mapa_salida = mapa_out
        r = self.resumen
        r.duracion_original = self.mapa.segundos(self.fin_total)
        r.duracion_nueva = self.mapa_nuevo.segundos(self.fin_total)
        r.colgadas = contar_colgadas(salida)
        r.secciones = list(self.secciones)
        r.techo = self.techo
        return salida

    @staticmethod
    def _sin_solapes_misma_nota(evs: list[EventoMidi]) -> list[EventoMidi]:
        """Si dos notas iguales del mismo canal se solapan, se apaga la primera antes."""
        abiertas: dict[tuple[int, int], int] = defaultdict(int)
        res = []
        pendientes_off: dict[tuple[int, int], int] = defaultdict(int)
        for e in evs:
            if e.es_nota_on:
                k = (e.canal, e.datos[1])
                if abiertas[k] > 0:
                    res.append(EventoMidi(e.tick, bytes([0x80 | e.canal, e.datos[1], 0])))
                    abiertas[k] -= 1
                    pendientes_off[k] += 1
                abiertas[k] += 1
                res.append(e)
            elif e.es_nota_off:
                k = (e.canal, e.datos[1])
                if pendientes_off[k] > 0:
                    pendientes_off[k] -= 1
                    continue
                if abiertas[k] > 0:
                    abiertas[k] -= 1
                    res.append(e)
            else:
                res.append(e)
        return res


def codigo_articulacion(n: "Nota") -> int:
    return CODIGO_ARTICULACION.get(n.artic, 0) + (ACENTO_BIT if n.acento else 0)


def contar_colgadas(midi: Midi) -> int:
    colgadas = 0
    for evs in midi.pistas:
        abiertas: dict[tuple[int, int], int] = defaultdict(int)
        for e in sorted(evs, key=lambda e: e.tick):
            if e.es_nota_on:
                abiertas[(e.canal, e.datos[1])] += 1
            elif e.es_nota_off and abiertas[(e.canal, e.datos[1])] > 0:
                abiertas[(e.canal, e.datos[1])] -= 1
        colgadas += sum(abiertas.values())
    return colgadas


# =========================================================================== API y línea de órdenes


def interpretar_fichero(mid: Path, salida: Path | None = None, *, eventos: Path | None = None,
                        plan: Path | dict | None = None, opciones: Opciones | None = None) -> tuple[Path, Resumen]:
    mid = Path(mid)
    midi = leer_midi(mid)
    if eventos is None:
        candidato = mid.with_suffix(".eventos.tsv")
        eventos = candidato if candidato.exists() else None
    evs = leer_eventos(eventos) if eventos and Path(eventos).exists() else None
    if isinstance(plan, (str, Path)):
        import tomllib
        plan = tomllib.loads(Path(plan).read_text(encoding="utf-8"))
    interprete = Interprete(midi, evs, plan, opciones, ruta_eventos=Path(eventos) if eventos else None)
    nuevo = interprete.interpretar()
    if evs is None:
        interprete.resumen.avisos.append("sin eventos de la partitura: velocidades del MIDI y articulación deducida")
    if plan is None:
        if interprete.secciones_sin_plan:
            interprete.resumen.avisos.append(f"sin plan: {len(interprete.secciones_sin_plan)} secciones por novedad "
                                             "(analisis_forma), frases de 4 compases y la cuerda como melodía")
        else:
            interprete.resumen.avisos.append("sin plan: frases de 4 compases y la cuerda como melodía")
    salida = Path(salida) if salida else mid.with_name(mid.stem + ".interpretado.mid")
    escribir_midi(nuevo, salida)
    return salida, interprete.resumen


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("midi", type=Path, help="MIDI de LilyPond")
    ap.add_argument("-o", "--salida", type=Path, help="MIDI interpretado (por defecto <nombre>.interpretado.mid)")
    ap.add_argument("--plan", type=Path, help="plan.toml de la obra (frases, cadencias, melodía, armonía)")
    ap.add_argument("--eventos", type=Path, help="<obra>.eventos.tsv (por defecto, junto al MIDI)")
    ap.add_argument("--semilla", type=int, default=2026, help="semilla del jitter (reproducible)")
    ap.add_argument("--melodia-ms", type=float, help="adelanto (−) o retraso (+) de la melodía, en ms")
    ap.add_argument("--sin-vibrato", action="store_true")
    ap.add_argument("--sin-respiro", action="store_true")
    ap.add_argument("--sin-portamento", action="store_true")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # consola cp1252 de Windows
    op = Opciones(semilla=args.semilla, melodia_ms=args.melodia_ms, vibrato=not args.sin_vibrato,
                  respiro=not args.sin_respiro, portamento=not args.sin_portamento)
    ruta, resumen = interpretar_fichero(args.midi, args.salida, eventos=args.eventos, plan=args.plan, opciones=op)
    print(f"== {ruta}")
    print(resumen.texto())
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Análisis automático de una partitura LilyPond (comprobaciones duras de H1 y musicales de H5).

Compila la partitura con el extractor de eventos y comprueba:
  - compilación sin errores ni avisos de LilyPond (incluidas las comprobaciones de compás);
  - que todas las partes terminan a la vez y que el número de compases es el esperado;
  - que los comentarios «% c. N» coinciden con el compás real;
  - registros de cada instrumento (absoluto = error, cómodo = aviso);
  - tocabilidad del piano (abertura y notas por mano);
  - dobles cuerdas y acordes posibles en la cuerda.
Y, como avisos (`analisis_musical.py`, H5; varias necesitan --plan):
  - paralelas de 5.ª y 8.ª entre las voces reales externas;
  - armonía real frente al plan, sensible duplicada o sin resolver, 7.ª que no baja y la regla
    de la nota de resolución de las apoyaturas;
  - curva de tensión medida frente a la del plan, culminante único, variedad rítmica de la
    melodía y cambios de dinámica por sección.

Uso:
    python herramientas/analizar.py obras/x/x.ly [--plan obras/x/plan.toml | --compases 32] [--json]

Escribe salida/<nombre>/informe-analisis.md (y analisis.json con --json). Para los .ly de
obras/<carpeta>/, salida/<carpeta>/ y una copia junto a la partitura; los .ly que no son la
partitura principal (bocetos.ly) escriben informe-analisis-<nombre>.md.
Código de salida: 0 sin errores, 1 si hay errores.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from herramientas.compilar import RAIZ, carpeta_salida, compilar  # noqa: E402
from herramientas.instrumentos import (  # noqa: E402
    INSTRUMENTOS, PIANO_ABERTURA_COMODA, PIANO_ABERTURA_MAXIMA, PIANO_NOTAS_MANO, Instrumento,
    nombre_intervalo, nombre_nota, resolver_instrumento,
)

EPS = 1e-6
RE_COMENTARIO_COMPAS = re.compile(r"%\s*c\.\s*(\d+)")


def _n(k: int, singular: str, plural: str) -> str:
    return f"{k} {singular if k == 1 else plural}"


# --------------------------------------------------------------------------- datos

@dataclass
class Evento:
    pentagrama: str
    voz: str
    midi_inst: str
    compas: int
    pos: float
    long_compas: float
    t: float
    gracia: bool
    tipo: str
    valores: list[str]


@dataclass
class Nota:
    pentagrama: str
    voz: str
    compas: int
    pos: float
    t: float
    dur: float
    midi: int
    nombre: str
    linea: int
    columna: int

    @property
    def fin(self) -> float:
        return self.t + self.dur


@dataclass
class Hallazgo:
    nivel: str            # error | aviso
    comprobacion: str
    mensaje: str
    compases: list[int] = field(default_factory=list)
    pentagrama: str | None = None
    lineas: list[int] = field(default_factory=list)


@dataclass
class Parte:
    pentagrama: str
    instrumento: str | None
    etiqueta: str
    notas: list[Nota] = field(default_factory=list)
    fin: float = 0.0
    arpegios: set[float] = field(default_factory=set)   # instantes con acorde \arpeggio


@dataclass
class Informe:
    ly: str
    compila: bool
    compases: int = 0
    duracion_seg: float = 0.0
    partes: list[dict] = field(default_factory=list)
    hallazgos: list[Hallazgo] = field(default_factory=list)
    tablas: list[str] = field(default_factory=list)      # secciones extra del informe (H5)

    @property
    def errores(self) -> list[Hallazgo]:
        return [h for h in self.hallazgos if h.nivel == "error"]

    @property
    def avisos(self) -> list[Hallazgo]:
        return [h for h in self.hallazgos if h.nivel == "aviso"]


# --------------------------------------------------------------------------- lectura

def leer_eventos(tsv: Path, anacrusa: bool = True) -> list[Evento]:
    """Los eventos del extractor. Con `anacrusa` (por defecto), la anacrusa es el c. 0 (`normalizar_anacrusa`);
    `anacrusa=False` deja la numeración cruda de LilyPond (la anacrusa dentro del c. 1, con posición negativa)."""
    eventos = []
    for linea in tsv.read_text(encoding="utf-8", errors="replace").splitlines():
        c = linea.split("\t")
        if len(c) < 9:
            continue
        eventos.append(Evento(c[0], c[1], c[2], int(float(c[3])), float(c[4]), float(c[5]),
                              float(c[6]), c[7] == "1", c[8], c[9:]))
    return normalizar_anacrusa(eventos) if anacrusa else eventos


def normalizar_anacrusa(eventos: list) -> list:
    """La anacrusa (`\\partial`) como c. 0, como la numeran `plan.toml` y `lilypond-convenciones.md`.

    LilyPond no cambia `currentBarNumber` al terminar el compás incompleto: la anacrusa sale con el número del
    primer compás entero y `measurePosition` negativa (−½ en una anacrusa de blanca en 4/4), y los eventos del
    primer instante que se oyen antes de que `\\partial` actúe (el `\\tempo` de `marcas`) salen con posición 0.
    Contar el inicio del compás como `t − pos` ponía el c. 0 y el c. 1 en el mismo sitio y corría el cifrado del
    plan (fricción del neoclásico de m29). Aquí, todo lo que suena antes del primer compás entero pasa al compás
    anterior, con la posición dentro de un compás completo (`inicio = t − (largo + pos)`): la anacrusa de blanca
    en 4/4 cae en los tiempos 3 y 4 de un c. 0 que empieza medio compás antes del primer evento.

    Solo la anacrusa del principio (la única que permite `\\partial` en LilyPond 2.24). Cambia los eventos en el
    sitio (cualquier objeto con `compas`, `pos`, `long_compas` y `t`) y los devuelve."""
    negativos = [e for e in eventos if e.pos < -EPS]
    if not negativos:
        return eventos
    primero = min(e.compas for e in eventos)
    propios = [e for e in negativos if e.compas == primero]
    if not propios:
        return eventos
    t1 = min(e.t - e.pos for e in propios)
    largo = propios[0].long_compas       # el del compás de verdad: el `\tempo` del primer instante aún ve el 4/4
    for e in eventos:
        if e.compas == primero and e.t < t1 - EPS:
            e.compas = primero - 1
            e.long_compas = largo
            e.pos = largo - (t1 - e.t)
    return eventos


def construir_partes(eventos: list[Evento]) -> list[Parte]:
    orden: list[str] = []
    midi_por_pentagrama: dict[str, list[str]] = defaultdict(list)
    notas: dict[str, list[Nota]] = defaultdict(list)
    fin: dict[str, float] = defaultdict(float)
    arpegios: dict[str, set[float]] = defaultdict(set)

    for e in eventos:
        if e.tipo == "arpegio":
            arpegios[e.pentagrama].add(round(e.t, 6))
        if e.pentagrama not in orden:
            orden.append(e.pentagrama)
        if e.midi_inst not in midi_por_pentagrama[e.pentagrama]:
            midi_por_pentagrama[e.pentagrama].append(e.midi_inst)
        if e.tipo == "nota" and not e.gracia:
            midi, nom, alt, octv, dur, lin, col = e.valores[:7]
            n = Nota(e.pentagrama, e.voz, e.compas, e.pos, e.t, float(dur), int(midi),
                     nombre_nota(int(midi), int(nom), int(alt), int(octv)), int(lin), int(col))
            notas[e.pentagrama].append(n)
            fin[e.pentagrama] = max(fin[e.pentagrama], n.fin)
        elif e.tipo in ("silencio", "multi") and not e.gracia:
            fin[e.pentagrama] = max(fin[e.pentagrama], e.t + float(e.valores[0]))

    partes = []
    pianos = 0
    for p in orden:
        if not notas[p] and fin[p] == 0:
            continue  # contextos sin música (p. ej. Dynamics)
        inst = resolver_instrumento(p, midi_por_pentagrama[p])
        if inst is None:
            etiqueta = p
        elif inst == "piano":
            pl = p.lower()
            if "izq" in pl or "left" in pl:
                mano = "m.i."
            elif "der" in pl or "right" in pl:
                mano = "m.d."
            else:
                mano = "m.d." if pianos == 0 else "m.i."
            pianos += 1
            etiqueta = f"Piano ({mano})"
        else:
            etiqueta = INSTRUMENTOS[inst].nombre
            if not p.startswith("anon-") and p.lower() not in (inst, INSTRUMENTOS[inst].nombre.lower()):
                etiqueta = f"{etiqueta} [{p}]"
        partes.append(Parte(p, inst, etiqueta, sorted(notas[p], key=lambda n: (n.t, n.midi)), fin[p],
                            arpegios[p]))
    return partes


# --------------------------------------------------------------------------- comprobaciones

def _resumir_compases(compases: list[int]) -> str:
    cs = sorted(set(compases))
    if not cs:
        return ""
    tramos, ini, prev = [], cs[0], cs[0]
    for c in cs[1:]:
        if c == prev + 1:
            prev = c
            continue
        tramos.append(f"{ini}" if ini == prev else f"{ini}–{prev}")
        ini = prev = c
    tramos.append(f"{ini}" if ini == prev else f"{ini}–{prev}")
    return ", ".join(tramos)


def comprobar_compilacion(res, informe: Informe) -> None:
    for m in res.mensajes:
        donde = [m.linea] if m.linea else []
        informe.hallazgos.append(Hallazgo(
            "error", "compilación",
            f"LilyPond ({m.nivel}): {m.texto}", lineas=donde))


def comprobar_longitudes(partes: list[Parte], eventos: list[Evento], esperados: int | None,
                         informe: Informe) -> None:
    con_musica = [e for e in eventos if e.tipo in ("nota", "silencio", "multi") and not e.gracia]
    if not con_musica:
        informe.hallazgos.append(Hallazgo("error", "longitud", "La partitura no contiene notas."))
        return
    # Compás en el que cae cada instante: a partir de los eventos (t -> compás, pos, longitud).
    marcas = sorted({(e.t, e.compas, e.pos, e.long_compas) for e in con_musica})

    def compas_de(t: float) -> int:
        candidato = marcas[0]
        for m in marcas:
            if m[0] <= t + 1e-9:
                candidato = m
            else:
                break
        t0, comp, pos, lon = candidato
        # Compases completos transcurridos desde el último evento conocido. El margen es
        # mucho menor que EPS: quien llama pasa «fin - EPS» para quedarse dentro del compás.
        extra = int((t - t0 + pos) / lon + 1e-9) if lon > 0 else 0
        return comp + extra

    fin_global = max(p.fin for p in partes)
    informe.compases = compas_de(fin_global - EPS)
    for p in partes:
        if abs(p.fin - fin_global) > EPS:
            informe.hallazgos.append(Hallazgo(
                "error", "longitud",
                f"{p.etiqueta} termina antes que el resto: en el compás {compas_de(p.fin - EPS)} "
                f"(las demás partes llegan al {informe.compases}). Faltan "
                f"{(fin_global - p.fin) / marcas[-1][3]:.2f} compases.",
                compases=[compas_de(p.fin - EPS)], pentagrama=p.pentagrama))
    if esperados is not None and informe.compases != esperados:
        informe.hallazgos.append(Hallazgo(
            "error", "longitud",
            f"La obra tiene {informe.compases} compases y el plan pide {esperados}."))
    # Indicaciones después del final de la música: un contexto sin notas (pianoDin, marcas…)
    # es más largo que las partes, así que sus dinámicas están desplazadas.
    sobrantes = sorted({(e.pentagrama, e.compas) for e in eventos
                        if e.tipo in ("dinamica", "cresc", "decresc", "texto")
                        and e.t > fin_global - EPS})
    for pentagrama in sorted({s[0] for s in sobrantes}):
        compases = [c for p_, c in sobrantes if p_ == pentagrama]
        informe.hallazgos.append(Hallazgo(
            "error", "longitud",
            f"«{pentagrama}» tiene indicaciones después del final de la música (compás "
            f"{', '.join(map(str, compases))}): ese contexto es más largo que las partes y sus "
            f"dinámicas o reguladores están desplazados. Cuenta sus compases.",
            compases=compases, pentagrama=pentagrama))
    primero = min(e.compas for e in con_musica)
    if primero < 0:
        informe.hallazgos.append(Hallazgo(
            "aviso", "longitud",
            f"La anacrusa cae en el c. {primero} y el primer compás entero en el c. {primero + 1}: con `\\partial`, "
            f"LilyPond ya cuenta la anacrusa antes del c. 1; no fijes `currentBarNumber` (el plan y los "
            f"comentarios `% c. N` la llaman c. 0).", compases=[primero]))
    ultimo = max(con_musica, key=lambda e: e.t + float(e.valores[0] if e.tipo != "nota" else e.valores[4]))
    dur = float(ultimo.valores[0] if ultimo.tipo != "nota" else ultimo.valores[4])
    # Con anacrusa, el último compás puede compensarla (lilypond-convenciones.md §5): no es incompleto.
    hueco = min(e.pos for e in con_musica if e.compas == primero)   # lo que le falta a la anacrusa
    if primero <= 0 and hueco > EPS and abs(ultimo.pos + dur - hueco) < EPS:
        return                         # el último compás y la anacrusa suman uno entero
    if abs(ultimo.pos + dur - ultimo.long_compas) > EPS and ultimo.pos + dur < ultimo.long_compas:
        informe.hallazgos.append(Hallazgo(
            "aviso", "longitud", "El último compás está incompleto.", compases=[informe.compases]))


def comprobar_comentarios_compas(ly: Path, partes: list[Parte], informe: Informe) -> None:
    lineas = ly.read_text(encoding="utf-8", errors="replace").splitlines()
    comentario = {}
    for i, texto in enumerate(lineas, start=1):
        m = RE_COMENTARIO_COMPAS.search(texto)
        if m:
            comentario[i] = int(m.group(1))
    if not comentario:
        return  # la partitura no sigue la convención: no se comprueba
    primera_por_linea: dict[int, Nota] = {}
    for p in partes:
        for n in p.notas:
            actual = primera_por_linea.get(n.linea)
            if actual is None or n.t < actual.t:
                primera_por_linea[n.linea] = n
    desfases, sin_comentario = [], []
    for linea, n in sorted(primera_por_linea.items()):
        if linea not in comentario:
            sin_comentario.append(linea)
        elif comentario[linea] != n.compas and not (n.compas == 0 and comentario[linea] == 1):
            # La anacrusa es el c. 0; antes del 16-12-2026 el analizador la contaba en el c. 1 y hay
            # partituras que la escriben en la línea del c. 1: se acepta también.
            desfases.append((linea, comentario[linea], n.compas))
    for linea, dice, es in desfases:
        informe.hallazgos.append(Hallazgo(
            "error", "comentario de compás",
            f"La línea {linea} dice «c. {dice}» pero su primera nota cae en el compás {es}: "
            f"el texto y la música están desfasados.", compases=[es], lineas=[linea]))
    if sin_comentario:
        informe.hallazgos.append(Hallazgo(
            "aviso", "comentario de compás",
            f"{_n(len(sin_comentario), 'línea', 'líneas')} con notas sin comentario «% c. N».",
            lineas=sin_comentario[:20]))


def comprobar_registros(partes: list[Parte], informe: Informe) -> None:
    for p in partes:
        if p.instrumento is None:
            informe.hallazgos.append(Hallazgo(
                "aviso", "instrumento",
                f"No reconozco el instrumento del pentagrama «{p.pentagrama}»: "
                f"nómbralo (\\new Staff = \"violin\" …) para comprobar su registro."))
            continue
        ins = INSTRUMENTOS[p.instrumento]
        fuera_abs = [n for n in p.notas if not ins.absoluto[0] <= n.midi <= ins.absoluto[1]]
        fuera_com = [n for n in p.notas
                     if ins.absoluto[0] <= n.midi <= ins.absoluto[1]
                     and not ins.comodo[0] <= n.midi <= ins.comodo[1]]
        rango_abs = f"{nombre_nota(ins.absoluto[0])}–{nombre_nota(ins.absoluto[1])}"
        rango_com = f"{nombre_nota(ins.comodo[0])}–{nombre_nota(ins.comodo[1])}"
        if fuera_abs:
            ext = sorted({n.nombre for n in fuera_abs})
            informe.hallazgos.append(Hallazgo(
                "error", "registro",
                f"{p.etiqueta}: {_n(len(fuera_abs), 'nota', 'notas')} fuera del registro del instrumento "
                f"({rango_abs}): {', '.join(ext)}.",
                compases=sorted({n.compas for n in fuera_abs}), pentagrama=p.pentagrama,
                lineas=sorted({n.linea for n in fuera_abs})))
        if fuera_com:
            ext = sorted({n.nombre for n in fuera_com})
            informe.hallazgos.append(Hallazgo(
                "aviso", "registro",
                f"{p.etiqueta}: {_n(len(fuera_com), 'nota', 'notas')} fuera del registro cómodo ({rango_com}): "
                f"{', '.join(ext)}. Justifícalo o bájalas.",
                compases=sorted({n.compas for n in fuera_com}), pentagrama=p.pentagrama,
                lineas=sorted({n.linea for n in fuera_com})))


def _sonando(notas: list[Nota]) -> list[tuple[float, list[Nota], list[Nota]]]:
    """Para cada ataque: (instante, notas que suenan, notas atacadas en ese instante)."""
    resultado = []
    ataques = sorted({n.t for n in notas})
    activas: list[Nota] = []
    i = 0
    for t in ataques:
        activas = [n for n in activas if n.fin > t + EPS]
        while i < len(notas) and notas[i].t <= t + EPS:
            activas.append(notas[i])
            i += 1
        atacadas = [n for n in activas if abs(n.t - t) <= EPS]
        resultado.append((t, sorted(activas, key=lambda n: n.midi), atacadas))
    return resultado


def comprobar_piano(partes: list[Parte], informe: Informe) -> None:
    for p in partes:
        if p.instrumento != "piano":
            continue
        problemas: dict[tuple[str, str], list[Nota]] = defaultdict(list)
        for t, sonando, atacadas in _sonando(p.notas):
            alturas = sorted({n.midi for n in sonando})
            if len(alturas) < 2:
                continue
            abertura = alturas[-1] - alturas[0]
            simultaneo = len({n.midi for n in atacadas}) == len(alturas)
            if len(alturas) > PIANO_NOTAS_MANO:
                problemas[("error", f"más de {PIANO_NOTAS_MANO} notas a la vez en una mano")].append(atacadas[0])
            if round(t, 6) in p.arpegios and simultaneo:
                continue  # acorde arpegiado (\arpeggio): la abertura se toca nota a nota
            if abertura > PIANO_ABERTURA_MAXIMA:
                nivel = "error" if simultaneo else "aviso"
                motivo = "abertura imposible para una mano" if simultaneo else \
                    "abertura imposible si no hay pedal (incluye notas mantenidas)"
                problemas[(nivel, f"{motivo} (> {nombre_intervalo(PIANO_ABERTURA_MAXIMA)})")].append(atacadas[0])
            elif abertura > PIANO_ABERTURA_COMODA and simultaneo:
                problemas[("aviso", "abertura de 9.ª: solo para manos grandes")].append(atacadas[0])
        for (nivel, motivo), ns in problemas.items():
            informe.hallazgos.append(Hallazgo(
                nivel, "tocabilidad piano", f"{p.etiqueta}: {motivo} — {_n(len(ns), 'caso', 'casos')}.",
                compases=sorted({n.compas for n in ns}), pentagrama=p.pentagrama,
                lineas=sorted({n.linea for n in ns})))


def _cuerdas_posibles(alturas: list[int], ins: Instrumento) -> tuple[bool, int]:
    """¿Se pueden tocar estas alturas (ordenadas) en cuerdas adyacentes?

    Prueba cada grupo de cuerdas adyacentes donde quepan las notas y se queda con el que
    exige menos abertura. Los pares en los que una nota es cuerda al aire no cuentan para la
    abertura (la mano solo pisa la otra). Devuelve (posible, peor intervalo pisado).
    """
    cuerdas = ins.cuerdas
    k = len(alturas)
    if k > len(cuerdas):
        return False, 0
    mejor: int | None = None
    for j in range(len(cuerdas) - k + 1):
        if not all(alturas[i] >= cuerdas[j + i] for i in range(k)):
            continue
        pisados = [alturas[i + 1] - alturas[i] for i in range(k - 1)
                   if alturas[i] != cuerdas[j + i] and alturas[i + 1] != cuerdas[j + i + 1]]
        peor = max(pisados, default=0)
        mejor = peor if mejor is None else min(mejor, peor)
    if mejor is None:
        return False, 0
    return mejor <= ins.doble_maximo, mejor


def comprobar_cuerdas(partes: list[Parte], informe: Informe) -> None:
    for p in partes:
        if p.instrumento is None or not INSTRUMENTOS[p.instrumento].es_cuerda:
            continue
        ins = INSTRUMENTOS[p.instrumento]
        problemas: dict[tuple[str, str], list[Nota]] = defaultdict(list)
        for _, sonando, atacadas in _sonando(p.notas):
            alturas = sorted(n.midi for n in sonando)
            if len(alturas) < 2:
                continue
            posible, peor = _cuerdas_posibles(alturas, ins)
            ref = (atacadas or sonando)[0]
            if not posible:
                if len(alturas) > len(ins.cuerdas):
                    motivo = f"{len(alturas)} notas simultáneas: imposible en {len(ins.cuerdas)} cuerdas"
                else:
                    motivo = (f"{'doble cuerda' if len(alturas) == 2 else 'acorde'} imposible "
                              f"({' '.join(nombre_nota(a) for a in alturas)})")
                problemas[("error", motivo)].append(ref)
            elif peor > ins.doble_comodo:
                problemas[("aviso", f"doble cuerda con extensión ({nombre_intervalo(peor)})")].append(ref)
        for (nivel, motivo), ns in problemas.items():
            informe.hallazgos.append(Hallazgo(
                nivel, "tocabilidad cuerda", f"{p.etiqueta}: {motivo} — {_n(len(ns), 'caso', 'casos')}.",
                compases=sorted({n.compas for n in ns}), pentagrama=p.pentagrama,
                lineas=sorted({n.linea for n in ns})))


def calcular_duracion(eventos: list[Evento], fin: float) -> float:
    tempos = sorted({(e.t, float(e.valores[0]) * float(e.valores[1])) for e in eventos if e.tipo == "tempo"})
    if not tempos or tempos[0][0] > EPS:
        tempos.insert(0, (0.0, 60 * 0.25))      # tempo MIDI por defecto: negra = 60
    segundos = 0.0
    for (t0, redondas_min), (t1, _) in zip(tempos, tempos[1:] + [(fin, 0)]):
        if t1 > t0:
            segundos += (min(t1, fin) - t0) / redondas_min * 60
    return segundos


# --------------------------------------------------------------------------- informe

def analizar(ly: Path, compases: int | None = None, reutilizar: bool = False,
             plan: dict | None = None) -> tuple[Informe, Path]:
    """plan: el plan.toml ya leído; activa las comprobaciones que dependen de él (H5)."""
    ly = ly.resolve()
    carpeta = carpeta_salida(ly)
    tsv = carpeta / f"{ly.stem}.eventos.tsv"
    informe = Informe(ly=str(ly), compila=True)
    if not (reutilizar and tsv.exists()):
        res = compilar(ly, eventos=True, audio=False)
        informe.compila = res.ok
        comprobar_compilacion(res, informe)
        if not res.ok or res.eventos is None:
            if not res.mensajes:
                informe.hallazgos.append(Hallazgo("error", "compilación", "La compilación ha fallado."))
            return informe, carpeta
    eventos = leer_eventos(tsv)
    partes = construir_partes(eventos)
    if not partes:
        informe.hallazgos.append(Hallazgo("error", "longitud", "La partitura no contiene notas."))
        return informe, carpeta
    comprobar_longitudes(partes, eventos, compases, informe)
    comprobar_comentarios_compas(ly, partes, informe)
    comprobar_registros(partes, informe)
    comprobar_piano(partes, informe)
    comprobar_cuerdas(partes, informe)
    from herramientas.analisis_musical import comprobar_musica   # importación tardía: evita el ciclo
    avisos, tablas = comprobar_musica(partes, eventos, plan, Hallazgo, ly=ly)
    informe.hallazgos += avisos
    informe.tablas = tablas
    informe.duracion_seg = calcular_duracion(eventos, max(p.fin for p in partes))
    for p in partes:
        if p.notas:
            lo = min(p.notas, key=lambda n: n.midi)
            hi = max(p.notas, key=lambda n: n.midi)
            ambito = f"{lo.nombre}–{hi.nombre}"
        else:
            ambito = "—"
        informe.partes.append({"pentagrama": p.pentagrama, "etiqueta": p.etiqueta,
                               "instrumento": p.instrumento, "notas": len(p.notas), "ambito": ambito})
    return informe, carpeta


def a_markdown(informe: Informe) -> str:
    ly = Path(informe.ly)
    try:
        ly_txt = ly.relative_to(RAIZ).as_posix()
    except ValueError:
        ly_txt = str(ly)
    minutos, seg = divmod(round(informe.duracion_seg), 60)
    out = [f"# Informe de análisis — {ly.stem}", "",
           f"- Fichero: `{ly_txt}`",
           f"- Compila: {'sí' if informe.compila else '**NO**'}",
           f"- Compases: {informe.compases}  ·  Duración aproximada: {minutos}:{seg:02d}",
           f"- **{_n(len(informe.errores), 'error', 'errores')}**, "
           f"{_n(len(informe.avisos), 'aviso', 'avisos')}", ""]
    for nivel, titulo in (("error", "Errores (bloquean la entrega)"), ("aviso", "Avisos (corregir o justificar)")):
        hs = [h for h in informe.hallazgos if h.nivel == nivel]
        out.append(f"## {titulo}")
        out.append("")
        if not hs:
            out.append("Ninguno.")
        for h in hs:
            extra = []
            if h.compases:
                extra.append(f"c. {_resumir_compases(h.compases)}")
            if h.lineas:
                extra.append(f"líneas {_resumir_compases(h.lineas)}")
            sufijo = f" _({'; '.join(extra)})_" if extra else ""
            out.append(f"- **[{h.comprobacion}]** {h.mensaje}{sufijo}")
        out.append("")
    for tabla in informe.tablas:
        out += [tabla.rstrip(), ""]
    if informe.partes:
        out += ["## Partes", "", "| Parte | Notas | Ámbito usado |", "|---|---:|---|"]
        out += [f"| {p['etiqueta']} | {p['notas']} | {p['ambito']} |" for p in informe.partes]
        out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ly", type=Path, help="partitura .ly")
    parser.add_argument("--compases", type=int, help="número de compases que exige el plan")
    parser.add_argument("--plan", type=Path, help="plan.toml de la obra (toma de ahí los compases)")
    parser.add_argument("--json", action="store_true", help="escribir también analisis.json")
    parser.add_argument("--reutilizar", action="store_true", help="no recompilar si ya hay eventos")
    args = parser.parse_args(argv)

    compases = args.compases
    plan = None
    if args.plan:
        import tomllib
        plan = tomllib.loads(args.plan.read_text(encoding="utf-8"))
        if compases is None:
            compases = int(plan["obra"]["compases_totales"])
    informe, carpeta = analizar(args.ly, compases, args.reutilizar, plan)
    md = a_markdown(informe)
    carpeta.mkdir(parents=True, exist_ok=True)
    # En una carpeta de obra, la partitura principal (<slug>.ly) da informe-analisis.md y los
    # demás .ly (bocetos) informe-analisis-<nombre>.md, para no pisarse.
    ly = args.ly.resolve()
    en_obra = ly.parent.parent == RAIZ / "obras"
    principal = not en_obra or ly.parent.name.endswith(f"-{ly.stem}")
    sufijo = "" if principal else f"-{ly.stem}"
    (carpeta / f"informe-analisis{sufijo}.md").write_text(md, encoding="utf-8")
    # Las obras guardan su informe junto a la partitura (salida/ no se versiona).
    if en_obra:
        (ly.parent / f"informe-analisis{sufijo}.md").write_text(md, encoding="utf-8")
    if args.json:
        datos = asdict(informe) | {"errores": len(informe.errores), "avisos": len(informe.avisos)}
        (carpeta / f"analisis{sufijo}.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2),
                                                         encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(md)
    return 1 if informe.errores else 0


if __name__ == "__main__":
    sys.exit(main())

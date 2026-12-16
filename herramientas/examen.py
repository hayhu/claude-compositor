# -*- coding: utf-8 -*-
"""El examen fijo de encargos (H2.4): prueba de regresión del método frente a obras reales.

Seis encargos fijos (`examen/encargos.toml`); cada versión del método los compone todos (`examen/obras.toml`) y J2
los juzga frente a referencias reales del mismo carácter (`examen/referencias.toml`), en los dos órdenes. Los
juicios van al registro común (`evaluacion/juicios.jsonl`, pregunta «examen») y la escala Bradley–Terry
(`herramientas/escala_bt.py`) da la posición de cada obra, con su intervalo, frente a las reales.

Subcomandos:
    python -m herramientas.examen estado                       # qué encargos tienen obra, juicios y rondas
    python -m herramientas.examen montar anclaje [--encargo E]  # referencias entre sí (una vez; sirve a todas)
    python -m herramientas.examen montar <version> [--encargo E] [--pares N]
                                                               # ronda 1: la obra frente a cada referencia lista
                                                               # (y a la versión anterior); rondas 2+: pares
                                                               # adaptativos (los que más estrechan el intervalo)
    python -m herramientas.examen recoger                      # respuestas → examen/respuestas/ y al registro
    python -m herramientas.examen informe [--salida examen/informe.md]
    python -m herramientas.examen coste [--sim 200]            # intervalos esperados según el nº de juicios
    python -m herramientas.examen independencia                # grep de cada referencia en lo que lee el compositor

Montaje (lo de `elegir-versiones.md` §4, paso 1–2):
- el texto de `partitura_texto.py` **sin --plan**, con la cabecera neutra;
- el fragmento de `compases` (tramos «1-18,42-65»), renumerado desde 1;
- **transportado a la tonalidad del encargo** (las instrucciones de J2 dicen «en la misma tonalidad»), con la
  grafía conservada (intervalo diatónico: un fa♯ pasa a re, no a mi♭♭);
- **grafía igualada**: solo el primer ♩ (las obras propias llevan los rit. como cambios de ♩ y las reales no) y
  las indicaciones sin el pentagrama al que se atribuyen (cada fuente lo nombra a su manera);
- **sin pistas de formato** (por defecto desde el 16-12-2026; `--sin-normalizar` para lo de antes): el solista,
  «Solista» y en el registro del instrumento del encargo; sin tempos; indicaciones sin repetir y ordenadas;
  dinámicas en cuatro grados; los pentagramas en el mismo orden (`normalizar_texto`;
  docs/investigacion/kit-sin-pistas.md). La clave dice `normalizado` y cómo se normalizó cada pieza;
- carpetas neutras `tools/kit-examen/<ficha aleatoria>/pNN/o1|o2` (los dos órdenes), fuera de git; la clave, en
  `examen/claves/<encargo>/<ronda>.json`, fuera de las carpetas del juez.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import random
import re
import secrets
import shutil
import subprocess
import sys
import tomllib
import unicodedata
from dataclasses import asdict
from fractions import Fraction
from pathlib import Path

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import escala_bt as BT  # noqa: E402
from herramientas import juicios as J  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
EXAMEN = RAIZ / "examen"
KITS = RAIZ / "tools" / "kit-examen"
INSTRUCCIONES_J2 = RAIZ / "docs" / "investigacion" / "evaluador-banda" / "juez" / "instrucciones-J2.md"
MODELO = "claude-opus-5-5"
Z80 = 1.281552


# ---------------------------------------------------------------------------------------------------------------
# Datos

class Examen:
    """Los tres manifiestos y las carpetas de trabajo (parametrizables para las pruebas)."""

    def __init__(self, base: Path = EXAMEN, kits: Path = KITS, registro: Path = J.FICHERO,
                 jueces: set[str] | None = None):
        self.base, self.kits, self.registro = base, kits, registro
        self.jueces = jueces          # None: todos; si no, solo los juicios de estos jueces (J2, G1…)
        self.encargos = {e["id"]: e for e in _toml(base / "encargos.toml").get("encargo", [])}
        self.referencias = _toml(base / "referencias.toml").get("referencia", [])
        self.obras = _toml(base / "obras.toml").get("obra", [])

    @property
    def claves(self) -> Path:
        return self.base / "claves"

    @property
    def respuestas(self) -> Path:
        return self.base / "respuestas"

    def refs(self, encargo: str, solo_listas: bool = True) -> list[dict]:
        return [r for r in self.referencias if r["encargo"] == encargo and (r["estado"] == "listo" or not solo_listas)]

    def papel(self, encargo: str, pieza: str) -> str:
        for r in self.refs(encargo, solo_listas=False):
            if r["id"] == pieza:
                return r["papel"]
        return "obra"

    def obra(self, version: str, encargo: str) -> dict | None:
        for o in self.obras:
            if o["version"] == version and o["encargo"] == encargo:
                return o
        return None

    def versiones(self) -> list[str]:
        vs = {o["version"]: o.get("orden", 0) for o in self.obras}
        return sorted(vs, key=lambda v: (vs[v], v))

    def anterior(self, version: str, encargo: str) -> dict | None:
        """La obra de la versión anterior (por `orden`) que cuenta, para el mismo encargo."""
        o = self.obra(version, encargo)
        if o is None:
            return None
        previas = [x for x in self.obras if x["encargo"] == encargo and x.get("cuenta", True)
                   and x.get("orden", 0) < o.get("orden", 0)]
        return max(previas, key=lambda x: x.get("orden", 0)) if previas else None

    def juicios(self, encargo: str | None = None) -> list[dict]:
        js = [j for j in J.leer(self.registro) if j["pregunta"] == "examen"]
        if self.jueces is not None:
            js = [j for j in js if j["juez"] in self.jueces]
        if encargo:
            js = [j for j in js if j["kit"].startswith(f"examen/{encargo}/")]
        return js

    def rondas(self, encargo: str) -> list[dict]:
        d = self.claves / encargo
        return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(d.glob("*.json"))] if d.exists() else []


def _toml(ruta: Path) -> dict:
    return tomllib.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}


def id_obra(encargo: str, version: str) -> str:
    return f"examen-{encargo}@{version}"


# ---------------------------------------------------------------------------------------------------------------
# Tonalidades y transporte (sobre el texto de partitura_texto.py)

LETRAS = "CDEFGAB"
PC_LETRA = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SILABAS = {"do": "C", "re": "D", "mi": "E", "fa": "F", "sol": "G", "la": "A", "si": "B"}
ALTER = {"": 0, "#": 1, "##": 2, "x": 2, "b": -1, "bb": -2}
RE_NOTA = re.compile(r"(?<![A-Za-z])([A-G])(##|#|bb|b|x)?(-?\d)(?!\d)")


def _sin_tildes(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


def tonica(tonalidad: str) -> tuple[str, int, str]:
    """«fa# menor», «si bemol mayor», «mi♭ mayor» → (letra, alteración, modo)."""
    t = _sin_tildes(tonalidad.lower()).replace("♯", "#").replace("♭", " bemol").strip()
    m = re.match(r"^(do|re|mi|fa|sol|la|si)\s*(#|sostenido|\s*bemol|b(?=\s))?\s*(mayor|menor)$", t)
    if not m:
        raise ValueError(f"tonalidad no reconocida: {tonalidad!r}")
    alt = m.group(2) or ""
    a = 1 if alt.strip() in ("#", "sostenido") else -1 if alt.strip() in ("bemol", "b") else 0
    return SILABAS[m.group(1)], a, m.group(3)


def intervalo(origen: str, destino: str) -> tuple[int, int]:
    """(pasos de letra, semitonos) para llevar la tónica de origen a la de destino por el camino más corto."""
    lo, ao, _ = tonica(origen)
    ld, ad, _ = tonica(destino)
    pasos = (LETRAS.index(ld) - LETRAS.index(lo)) % 7
    semis = ((PC_LETRA[ld] + ad) - (PC_LETRA[lo] + ao)) % 12
    if semis > 6 or (semis == 6 and pasos > 3):
        semis -= 12
        pasos -= 7
    return pasos, semis


def transportar_nota(letra: str, alt: str, octava: int, pasos: int, semis: int) -> str:
    midi = 12 * (octava + 1) + PC_LETRA[letra] + ALTER[alt]
    i = LETRAS.index(letra) + pasos
    nueva = LETRAS[i % 7]
    octn = octava + i // 7
    midin = midi + semis
    natural = 12 * (octn + 1) + PC_LETRA[nueva]
    d = midin - natural
    if d not in (-2, -1, 0, 1, 2):     # no debería pasar con un intervalo diatónico; por si acaso, enarmonía
        nombres = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
        return f"{nombres[midin % 12]}{midin // 12 - 1}"
    sufijo = {-2: "bb", -1: "b", 0: "", 1: "#", 2: "##"}[d]
    return f"{nueva}{sufijo}{octn}"


def transportar_texto(texto: str, pasos: int, semis: int) -> str:
    if pasos == 0 and semis == 0:
        return texto
    return RE_NOTA.sub(lambda m: transportar_nota(m.group(1), m.group(2) or "", int(m.group(3)), pasos, semis), texto)


# ---------------------------------------------------------------------------------------------------------------
# Texto neutro de una pieza

RE_COMPAS = re.compile(r"^\*\*c\. (\d+)\*\*\s*$")
CABECERA = """# Partitura en texto

> Alturas absolutas (C4 = do central).
> Tras cada nota, su duración en negras; `[...]` es un acorde; `—` un silencio;
> `~` una nota ligada a la siguiente. «t.» es el tiempo del compás (1 = primero).
> ` ‖ ` separa las voces de un mismo pentagrama (de la más aguda a la más grave): cada una suma el compás.
"""


def tramos(spec: str | None, n: int) -> list[int]:
    """«1-18,42-65» → [1..18, 42..65]; None → todos."""
    if not spec:
        return list(range(1, n + 1))
    out = []
    for parte in spec.split(","):
        a, _, b = parte.strip().partition("-")
        out.extend(range(int(a), int(b or a) + 1))
    return [c for c in out if 1 <= c <= n]


def partir_compases(texto: str) -> dict[int, list[str]]:
    """Cuerpo de cada compás (las líneas que siguen a «**c. N**»)."""
    compases: dict[int, list[str]] = {}
    actual = None
    for linea in texto.splitlines():
        m = RE_COMPAS.match(linea)
        if m:
            actual = int(m.group(1))
            compases[actual] = []
        elif actual is not None and linea.strip():
            compases[actual].append(linea)
    return compases


RE_ATRIB = re.compile(r" \((?:[^()]|\([^()]*\))*?, (t\. [^)]*)\)")
RE_TEMPO = re.compile(r"♩\.? = \d+(?: \(t\. [^)]*\))?")


def igualar_indicaciones(lineas: list[str], tempo_visto: bool) -> tuple[list[str], bool]:
    """Quita a quién se atribuye cada indicación y deja solo el primer ♩ del fragmento."""
    out = []
    for l in lineas:
        if l.startswith("- Indicaciones:"):
            items = [x.strip() for x in l[len("- Indicaciones:"):].split(";")]
            nuevos = []
            for x in items:
                x = RE_ATRIB.sub(r" (\1)", x)
                if RE_TEMPO.match(x):
                    if tempo_visto:
                        continue
                    tempo_visto = True
                nuevos.append(x)
            if nuevos:
                out.append("- Indicaciones: " + "; ".join(nuevos))
        else:
            out.append(l)
    return out, tempo_visto


def tempo_activo(compases: dict[int, list[str]], hasta: int) -> str | None:
    """El último ♩ indicado antes del compás `hasta` (para un fragmento que no empieza en el 1)."""
    ultimo = None
    for c in sorted(compases):
        if c >= hasta:
            break
        for l in compases[c]:
            for m in re.finditer(r"♩\.? = \d+", l):
                ultimo = m.group(0)
    return ultimo


def texto_neutro(texto: str, spec: str | None, origen: str | None, destino: str | None) -> str:
    compases = partir_compases(texto)
    elegidos = tramos(spec, max(compases) if compases else 0)
    pasos, semis = intervalo(origen, destino) if origen and destino else (0, 0)
    partes = [CABECERA]
    tempo_visto = False
    previo = tempo_activo(compases, elegidos[0]) if elegidos else None
    for k, c in enumerate(elegidos, 1):
        cuerpo, tempo_visto = igualar_indicaciones(compases.get(c, []), tempo_visto)
        if k == 1 and not tempo_visto and previo:
            cuerpo.append(f"- Indicaciones: {previo} (t. 1)")
            tempo_visto = True
        cuerpo = [transportar_texto(l, pasos, semis) if not l.startswith("- Indicaciones:") else l for l in cuerpo]
        partes.append(f"**c. {k}**\n" + "\n".join(cuerpo) + "\n")
    return "\n".join(partes)


def texto_de_partitura(ly: Path) -> str:
    """partitura_texto.py SIN --plan; devuelve el texto (lo escribe en salida/)."""
    r = subprocess.run([sys.executable, str(RAIZ / "herramientas" / "partitura_texto.py"), str(ly)], cwd=RAIZ,
                       capture_output=True, text=True, encoding="utf-8")
    lineas = [l for l in r.stdout.strip().splitlines() if l.strip().endswith(".texto.md")]
    if r.returncode != 0 or not lineas:
        raise RuntimeError(f"partitura_texto.py falló con {ly}:\n{r.stderr[-2000:]}")
    return Path(lineas[-1].strip()).read_text(encoding="utf-8")


def texto_pieza(ex: Examen, encargo: str, pieza: str, leer=texto_de_partitura) -> str:
    enc = ex.encargos[encargo]
    if pieza.startswith("real:"):
        ref = next(r for r in ex.refs(encargo, solo_listas=False) if r["id"] == pieza)
        ly, spec, ton = ref["ly"], ref.get("compases"), ref.get("tonalidad")
    else:
        version = pieza.split("@", 1)[1]
        enc_obra = pieza.split("@", 1)[0].removeprefix("examen-")
        o = ex.obra(version, enc_obra)
        if o is None:
            raise KeyError(f"no hay obra {pieza} en obras.toml")
        ly, spec, ton = o["ly"], o.get("compases"), o.get("tonalidad", enc["tonalidad"])
    return texto_neutro(leer(RAIZ / ly), spec, ton, enc["tonalidad"])


# ---------------------------------------------------------------------------------------------------------------
# Normalización del kit: que el formato no delate cuál es la nuestra (docs/investigacion/kit-sin-pistas.md)
#
# Sobre el texto de `texto_neutro`, a los dos lados de cada par:
# - el solista se llama «Solista» (las referencias son transcripciones de otra plantilla: en lento-chelo la voz de
#   las canciones sale como «Violín» y en el rápido una sonata de violonchelo como «Violonchelo»);
# - si el solista viene de otro instrumento que el del encargo, se lleva por octavas al registro del instrumento del
#   encargo, sin sacarlo de su registro absoluto y sin que cruce por debajo del bajo del piano más que antes;
# - sin marcas de metrónomo (las nuestras llevan el tempo exacto del encargo, en el tiempo 1; las reales, el suyo);
# - indicaciones sin repetir dentro del compás (las nuestras ponen cada dinámica en el solista y en el piano),
#   ordenadas por tiempo, y las dinámicas en cuatro grados (ver DINAMICA_GRUESA);
# - pentagramas siempre en el mismo orden (solista, m.d., m.i.; algunas fuentes ponen el piano antes);
# - un pentagrama vacío («(nada)», fuentes sin silencios escritos) sale como silencio del compás entero.

SOLISTA = "Solista"
PIANO_MD, PIANO_MI = "Piano (m.d.)", "Piano (m.i.)"
INSTRUMENTO_PLANTILLA = {"violin-piano": "violin", "violonchelo-piano": "cello", "viola-piano": "viola"}
INSTRUMENTO_ETIQUETA = {"violin": "violin", "viola": "viola", "violonchelo": "cello", "cello": "cello"}
CANTO = {"violin": 74, "viola": 67, "cello": 62}   # mediana orientativa de una línea cantable (MIDI)
CRUCE_MAX = 0.05                                   # notas del solista por debajo del bajo del piano, tolerables
                                                   # (las nuestras: 0–1 %; ver kit-sin-pistas.md)
RE_LINEA = re.compile(r"^- ([^:]+): (.*)$")
# Dinámicas en cuatro grados (pp, p, f, ff) y los acentos (sf, fp): las nuestras usan mp en casi todas las obras y
# las reales del examen casi nunca (mp: 31 de 33 textos nuestros frente a 1 de 24 reales). Se conserva el contorno
# (suave, fuerte, acentos, reguladores) y se quita el matiz intermedio que cada fuente escribe a su manera. Un grado
# igual al anterior (ya sin saber a qué pentagrama iba) sobra.
DINAMICA_GRUESA = {"ppp": "pp", "pp": "pp", "p": "p", "mp": "p", "mf": "f", "f": "f", "ff": "ff", "fff": "ff",
                   "sf": "sf", "sfz": "sf", "fz": "sf", "rf": "sf", "rfz": "sf", "sffz": "sf", "fp": "fp"}
NIVELES = ("pp", "p", "f", "ff")
RE_DINAMICA = re.compile(r"^(" + "|".join(sorted(DINAMICA_GRUESA, key=len, reverse=True)) + r")((?= |$).*)$")
RE_T = re.compile(r"\(t\. ([^)]*)\)\s*$")
CABECERA_NORMALIZADA = CABECERA + (
    "> «Solista» es el instrumento de cuerda que canta. No se indican tempos: el carácter lo da el encargo.\n")


def instrumento_encargo(enc: dict) -> str | None:
    return INSTRUMENTO_PLANTILLA.get(enc.get("plantilla", ""))


def _midi(m: re.Match) -> int:
    return 12 * (int(m.group(3)) + 1) + PC_LETRA[m.group(1)] + ALTER[m.group(2) or ""]


def _octavar(contenido: str, k: int) -> str:
    if k == 0:
        return contenido
    return RE_NOTA.sub(lambda m: f"{m.group(1)}{m.group(2) or ''}{int(m.group(3)) + k}", contenido)


def _eventos_linea(contenido: str) -> list[tuple]:
    """(inicio, fin, [midi…]) de cada ataque de una línea de pentagrama, en negras desde el principio del compás."""
    from herramientas import partitura_texto as PT
    out = []
    if contenido.strip() == "(nada)":
        return out
    for voz in contenido.split(PT.SEPARADOR_VOCES):
        t = Fraction(0)
        for trozo in voz.split(" · "):
            trozo = trozo.strip()
            if not trozo:
                continue
            veces = 1
            if " ×" in trozo:
                trozo, n = trozo.rsplit(" ×", 1)
                veces = int(n)
            cuerpo, _, dur = trozo.rpartition(" ")
            try:
                d = PT._leer_negras(dur)
            except (ValueError, ZeroDivisionError):
                continue
            alturas = [_midi(m) for m in RE_NOTA.finditer(cuerpo)]
            for _ in range(veces):
                if alturas:
                    out.append((t, t + d, alturas))
                t += d
    return out


def _duracion_compas(contenidos: list[str]) -> Fraction:
    from herramientas import partitura_texto as PT
    largos = [max(PT.duracion_texto(c), default=Fraction(0)) for c in contenidos if c.strip() != "(nada)"]
    return max(largos, default=Fraction(0))


def _cruces(compases: list[dict], k: int) -> tuple[int, int]:
    """(notas del solista que quedan por debajo de la nota más grave del piano que suena a la vez, notas del solista)
    con el solista desplazado k octavas."""
    cruzan = total = 0
    for c in compases:
        piano = [e for etq, cont in c["lineas"] if etq in (PIANO_MD, PIANO_MI) for e in _eventos_linea(cont)]
        for etq, cont in c["lineas"]:
            if etq in (PIANO_MD, PIANO_MI):
                continue
            for a, b, alturas in _eventos_linea(cont):
                total += 1
                suenan = [min(h) for (pa, pb, h) in piano if pa < b and pb > a]
                if suenan and min(alturas) + 12 * k < min(suenan):
                    cruzan += 1
    return cruzan, total


def octava_solista(compases: list[dict], origen: str | None, destino: str | None) -> tuple[int, str]:
    """Octavas que se desplaza el solista (y por qué) para llevarlo al registro del instrumento del encargo.

    Solo se mueve si viene escrito para otro instrumento (`origen` ≠ `destino`) o tiene notas fuera del registro
    absoluto del instrumento del encargo. Candidatos: −2…+2 octavas que no saquen más notas del registro absoluto que
    sin mover; se prefiere la mediana más cerca de `CANTO` (y, a igualdad, menos notas fuera y menos octavas). Si el
    elegido cruza por debajo del bajo del piano en más del `CRUCE_MAX` de las notas (y más que sin mover), se prueba
    el siguiente; 0 siempre vale."""
    from herramientas.instrumentos import INSTRUMENTOS
    if destino not in INSTRUMENTOS:
        return 0, ""
    alturas = [h for c in compases for etq, cont in c["lineas"] if etq not in (PIANO_MD, PIANO_MI)
               for _, _, hs in _eventos_linea(cont) for h in hs]
    if not alturas:
        return 0, ""
    lo, hi = INSTRUMENTOS[destino].absoluto

    def fuera(k: int) -> int:
        return sum(1 for h in alturas if not lo <= h + 12 * k <= hi)

    if (origen in (None, destino)) and fuera(0) == 0:
        return 0, ""
    mediana = sorted(alturas)[len(alturas) // 2]
    candidatos = sorted((k for k in range(-2, 3) if fuera(k) <= fuera(0)),
                        key=lambda k: (abs(mediana + 12 * k - CANTO[destino]), fuera(k), abs(k)))
    c0, n = _cruces(compases, 0)
    descartes = []
    for k in candidatos:
        if k == 0:
            break
        ck, _ = _cruces(compases, k)
        if ck <= max(CRUCE_MAX * n, c0):
            return k, f"{k:+d} 8.ª ({origen or '?'} → {destino}; cruza el bajo del piano en {ck} de {n} notas)"
        descartes.append(f"{k:+d} 8.ª cruzaría el bajo del piano en {ck} de {n} notas")
    return 0, "sin mover" + (": " + "; ".join(descartes) if descartes else "")


def _orden_t(item: str) -> tuple[Fraction, int]:
    """Por tiempo y, en el mismo tiempo, las dinámicas antes que los reguladores (cada fuente los da en su orden)."""
    from herramientas import partitura_texto as PT
    m = RE_T.search(item)
    clase = 0 if RE_DINAMICA.match(item) else 1 if item[:1] in "<>" else 2
    try:
        return (PT._leer_negras(m.group(1)) if m else Fraction(10 ** 6), clase)
    except (ValueError, ZeroDivisionError):
        return (Fraction(10 ** 6), clase)


def normalizar_texto(texto: str, instrumento: str | None) -> tuple[str, dict]:
    """El texto de `texto_neutro` sin las pistas de formato (ver arriba). Devuelve (texto, informe): las etiquetas
    originales del solista, las octavas que se movió y por qué, y lo que se quitó. Idempotente."""
    trozos = re.split(r"^(\*\*c\. \d+\*\*)\s*$", texto, flags=re.M)
    compases = []
    for i in range(1, len(trozos), 2):
        lineas, ind = [], []
        for l in trozos[i + 1].splitlines():
            if not l.strip():
                continue
            if l.startswith("- Indicaciones:"):
                ind += [x.strip() for x in l[len("- Indicaciones:"):].split(";") if x.strip()]
                continue
            m = RE_LINEA.match(l)
            lineas.append((m.group(1), m.group(2)) if m else (None, l))
        compases.append({"cabecera": trozos[i], "lineas": lineas, "ind": ind})
    solistas = list(dict.fromkeys(etq for c in compases for etq, _ in c["lineas"]
                                  if etq and etq not in (PIANO_MD, PIANO_MI)))
    origen = None
    if len(solistas) == 1:
        origen = INSTRUMENTO_ETIQUETA.get(_sin_tildes(solistas[0]).lower(), instrumento if solistas[0] == SOLISTA
                                          else None)
    k, motivo = octava_solista(compases, origen, instrumento) if len(solistas) == 1 else (0, "")
    nombre = {s: SOLISTA if len(solistas) == 1 else f"{SOLISTA} {i}" for i, s in enumerate(solistas, 1)}
    info = {"solista": solistas, "octavas": k, "motivo": motivo, "tempos": 0, "repetidas": 0, "vacias": 0,
            "dinamicas_agrupadas": 0, "dinamicas_redundantes": 0}
    ultima_dinamica = None
    partes = [CABECERA_NORMALIZADA]
    largo_previo = Fraction(0)
    for c in compases:
        largo = _duracion_compas([cont for _, cont in c["lineas"]]) or largo_previo
        largo_previo = largo
        sol, md, mi, otras = [], [], [], []
        for etq, cont in c["lineas"]:
            if etq is None:
                otras.append(cont)
                continue
            if cont.strip() == "(nada)" and largo:
                from herramientas import partitura_texto as PT
                cont = f"— {PT.negras(float(largo) / 4)}"
                info["vacias"] += 1
            if etq == PIANO_MD:
                md.append(f"- {etq}: {cont}")
            elif etq == PIANO_MI:
                mi.append(f"- {etq}: {cont}")
            else:
                sol.append(f"- {nombre[etq]}: {_octavar(cont, k)}")
        items = []
        for x in c["ind"]:
            if "♩" in x:
                info["tempos"] += 1
            elif x in items:
                info["repetidas"] += 1
            else:
                items.append(x)
        items.sort(key=_orden_t)
        quedan = []
        for x in items:
            m = RE_DINAMICA.match(x)
            if m:
                nivel = DINAMICA_GRUESA[m.group(1)]
                if nivel != m.group(1):
                    info["dinamicas_agrupadas"] += 1
                    x = nivel + m.group(2)
                if nivel in NIVELES:
                    if nivel == ultima_dinamica:
                        info["dinamicas_redundantes"] += 1
                        continue
                    ultima_dinamica = nivel
            quedan.append(x)
        items = quedan
        cuerpo = sol + md + mi + otras + (["- Indicaciones: " + "; ".join(items)] if items else [])
        partes.append(f"{c['cabecera']}\n" + "\n".join(cuerpo) + "\n")
    return "\n".join(partes), info


# ---------------------------------------------------------------------------------------------------------------
# Elección de pares

def pares_anclaje(maestros: list[str], menores: list[str]) -> list[tuple[str, str]]:
    """Las referencias entre sí: cada maestro con cada menor y los maestros en ciclo (con 2, un par)."""
    pares = [(m, n) for m in maestros for n in menores]
    if len(maestros) == 2:
        pares.append((maestros[0], maestros[1]))
    elif len(maestros) > 2:
        pares += [(maestros[i], maestros[(i + 1) % len(maestros)]) for i in range(len(maestros))]
    return pares


def contraste(aj: BT.Ajuste, pieza: str, contra: list[str]) -> np.ndarray:
    u = np.zeros(len(aj.piezas))
    u[aj.idx(pieza)] = 1.0
    for q in contra:
        u[aj.idx(q)] -= 1.0 / len(contra)
    return u


def elegir_adaptativos(aj: BT.Ajuste, obra: str, candidatos: list[str], objetivos: list[np.ndarray],
                       k: int) -> list[str]:
    """Elige k rivales (con repetición) que más reducen la suma de varianzas de los contrastes `objetivos`.

    Un juicio entre la obra y el rival j aporta información w = p(1−p) en la dirección x = e_obra − e_j. La
    covarianza de los contrastes se actualiza con Sherman–Morrison: Σ' = Σ − w Σx xᵀΣ / (1 + w xᵀΣx). (Para
    contrastes, la covarianza centrada de escala_bt da lo mismo que la completa.)"""
    S = aj.cov.copy()
    i = aj.idx(obra)
    elegidos = []
    for _ in range(k):
        mejor, ganancia, mejor_S = None, -1.0, None
        for c in candidatos:
            if c not in aj.piezas or c == obra:
                continue
            j = aj.idx(c)
            x = np.zeros(len(aj.piezas))
            x[i], x[j] = 1.0, -1.0
            p = BT.prob(aj.s[i] - aj.s[j])
            w = p * (1 - p)
            Sx = S @ x
            den = 1 + w * x @ Sx
            nueva = S - w * np.outer(Sx, Sx) / den
            g = sum(float(u @ S @ u - u @ nueva @ u) for u in objetivos)
            if g > ganancia:
                mejor, ganancia, mejor_S = c, g, nueva
        if mejor is None:
            break
        elegidos.append(mejor)
        S = mejor_S
    return elegidos


# ---------------------------------------------------------------------------------------------------------------
# Montaje

def _escribir_ronda(ex: Examen, encargo: str, nombre: str, pares: list[tuple[str, str]], version: str | None,
                    leer=texto_de_partitura, semilla: int | None = None, modelo: str = MODELO,
                    normalizar: bool = True) -> dict:
    """`normalizar`: quita las pistas de formato (`normalizar_texto`) a los dos lados; False reproduce los kits de
    antes del 16-12-2026. La clave lo registra (`normalizado`) para que G1 y montar_lote no lo repitan."""
    rnd = random.Random(semilla)
    ficha = secrets.token_hex(4) if semilla is None else f"{semilla:08x}"
    carpeta = ex.kits / ficha
    textos: dict[str, str] = {}
    normalizacion: dict[str, dict] = {}
    for a, b in pares:
        for p in (a, b):
            if p not in textos:
                textos[p] = texto_pieza(ex, encargo, p, leer)
                if normalizar:
                    textos[p], normalizacion[p] = normalizar_texto(textos[p], instrumento_encargo(ex.encargos[encargo]))
    orden = list(pares)
    rnd.shuffle(orden)
    clave = {"encargo": encargo, "ronda": nombre, "version": version, "kit": f"examen/{encargo}/{nombre}",
             "carpeta": carpeta.relative_to(RAIZ).as_posix() if carpeta.is_relative_to(RAIZ) else str(carpeta),
             "creado": dt.date.today().isoformat(), "modelo": modelo, "normalizado": normalizar, "pares": {}}
    if normalizar:
        clave["normalizacion"] = normalizacion
    for n, (x, y) in enumerate(orden, 1):
        a, b = (x, y) if rnd.random() < 0.5 else (y, x)
        for o, (pa, pb) in (("o1", (a, b)), ("o2", (b, a))):
            d = carpeta / f"p{n:02d}" / o
            d.mkdir(parents=True, exist_ok=True)
            (d / "A-completa.md").write_text(textos[pa], encoding="utf-8")
            (d / "B-completa.md").write_text(textos[pb], encoding="utf-8")
            clave["pares"][f"p{n:02d}/{o}"] = {"A": pa, "B": pb, "orden": 1 if o == "o1" else 2}
    destino = ex.claves / encargo / f"{nombre}.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    (ex.claves / encargo / f"{nombre}.prompts.md").write_text(prompts(ex, clave), encoding="utf-8")
    return clave


def prompts(ex: Examen, clave: dict) -> str:
    """El encargo de cada juez (uno nuevo por juicio). Va junto a la clave, fuera de la carpeta del kit."""
    enc = ex.encargos[clave["encargo"]]
    base = RAIZ / clave["carpeta"]
    lineas = [f"# Encargos de los jueces: {clave['kit']}", "",
              "Un subagente nuevo (general-purpose) por juicio, sin el plan ni el razonamiento del compositor.", ""]
    for k in clave["pares"]:
        carpeta = (base / k).as_posix().replace("/", "\\")
        lineas += [f"## {k}", "", "```",
                   f"Eres un juez musical. Lee y sigue {str(INSTRUCCIONES_J2)}.",
                   f"Carpeta: {carpeta}",
                   f"Encargo: {enc['juez']}. Las dos piezas están transportadas a la misma tonalidad"
                   + (" y escritas igual (el solista, «Solista»; sin tempos)" if clave.get("normalizado") else "")
                   + ". En la carpeta solo están A-completa.md y B-completa.md (no hay reducción).",
                   f"Escribe tu respuesta completa en {carpeta}\\respuesta.md y devuelve solo el bloque final.",
                   "```", ""]
    return "\n".join(lineas)


def _ya_juzgados(ex: Examen, encargo: str) -> set[frozenset]:
    out = set()
    for r in ex.rondas(encargo):
        for v in r["pares"].values():
            out.add(frozenset((v["A"], v["B"])))
    return out


def montar_anclaje(ex: Examen, encargo: str, leer=texto_de_partitura, semilla: int | None = None,
                   normalizar: bool = True) -> dict | None:
    refs = ex.refs(encargo)
    maestros = [r["id"] for r in refs if r["papel"] == "maestro"]
    menores = [r["id"] for r in refs if r["papel"] == "menor"]
    hechos = _ya_juzgados(ex, encargo)
    pares = [p for p in pares_anclaje(maestros, menores) if frozenset(p) not in hechos]
    if not pares:
        return None
    n = 1 + sum(1 for r in ex.rondas(encargo) if r["ronda"].startswith("anclaje"))
    return _escribir_ronda(ex, encargo, f"anclaje-r{n}", pares, None, leer, semilla, normalizar=normalizar)


def montar_version(ex: Examen, version: str, encargo: str, n_pares: int = 2, leer=texto_de_partitura,
                   semilla: int | None = None, rivales: list[str] | None = None,
                   normalizar: bool = True) -> dict | None:
    """`rivales` (ids de referencias, o «anterior» para la obra de la versión anterior): solo esos pares, una vez
    cada uno en los dos órdenes, en lugar de la ronda 1 completa o los adaptativos (las obras de sistemas externos:
    examen/obras/ext/)."""
    o = ex.obra(version, encargo)
    if o is None:
        return None
    obra = id_obra(encargo, version)
    refs = [r["id"] for r in ex.refs(encargo)]
    ant = ex.anterior(version, encargo)
    previa = id_obra(encargo, ant["version"]) if ant else None
    candidatos = refs + ([previa] if previa else [])
    rondas = [r for r in ex.rondas(encargo) if r.get("version") == version]
    if rivales is not None:
        hechos = _ya_juzgados(ex, encargo)
        pares = [(obra, c) for c in candidatos
                 if (c in rivales or (c == previa and "anterior" in rivales)) and frozenset((obra, c)) not in hechos]
        if not pares:
            return None
        return _escribir_ronda(ex, encargo, f"{version}-r{len(rondas) + 1}", pares, version, leer, semilla,
                               normalizar=normalizar)
    js = BT.filtrar(ex.juicios(encargo), pregunta="examen", estricto=True)
    if not rondas or not any(obra in (j["a"], j["b"]) for j in js):
        pares = [(obra, c) for c in candidatos]          # ronda 1: todos una vez (dos órdenes)
    else:
        aj = BT.ajustar(js)
        maestros = [r["id"] for r in ex.refs(encargo) if r["papel"] == "maestro" and r["id"] in aj.piezas]
        objetivos = [contraste(aj, obra, maestros)] if maestros else []
        if previa and previa in aj.piezas and aj.componente.get(previa) == aj.componente.get(obra):
            objetivos.append(contraste(aj, obra, [previa]))
        if not objetivos:
            pares = [(obra, c) for c in candidatos]
        else:
            pares = [(obra, c) for c in elegir_adaptativos(aj, obra, candidatos, objetivos, n_pares)]
    if not pares:
        return None
    return _escribir_ronda(ex, encargo, f"{version}-r{len(rondas) + 1}", pares, version, leer, semilla,
                           normalizar=normalizar)


# ---------------------------------------------------------------------------------------------------------------
# Recogida

def recoger(ex: Examen, hoy: str | None = None) -> tuple[list[dict], list[str]]:
    """Lee las respuestas de los kits, las copia a examen/respuestas/ y añade los juicios nuevos al registro."""
    hoy = hoy or dt.date.today().isoformat()
    registro = J.leer(ex.registro)
    vistos = {j["id"] for j in registro}
    nuevos, avisos = [], []
    for d in sorted(ex.claves.glob("*")) if ex.claves.exists() else []:
        for ruta in sorted(d.glob("*.json")):
            clave = json.loads(ruta.read_text(encoding="utf-8"))
            base = RAIZ / clave["carpeta"] if not Path(clave["carpeta"]).is_absolute() else Path(clave["carpeta"])
            for k, v in clave["pares"].items():
                jid = f"{clave['kit']}#{k}"
                if jid in vistos:
                    continue
                resp = base / k / "respuesta.md"
                copia = ex.respuestas / clave["encargo"] / clave["ronda"] / f"{k.replace('/', '-')}.md"
                if not resp.exists() and copia.exists():
                    resp = copia
                if not resp.exists():
                    avisos.append(f"falta {jid}")
                    continue
                copia.parent.mkdir(parents=True, exist_ok=True)
                if resp != copia:
                    shutil.copyfile(resp, copia)
                r = J.leer_respuesta(copia.read_text(encoding="utf-8", errors="replace"))
                valido, motivo = J._validez(r, v["A"], v["B"])
                ganador = v["A"] if r["mejor"] == "A" else v["B"] if r["mejor"] == "B" else "empate"
                try:
                    fuente = copia.resolve().relative_to(RAIZ).as_posix()
                except ValueError:
                    fuente = str(copia)
                j = J.Juicio(id=jid, fecha=hoy, juez="J2", familia="claude", modelo=clave.get("modelo"),
                             pregunta="examen", nivel="obra", kit=clave["kit"], orden=v["orden"], a=v["A"], b=v["B"],
                             ganador=ganador, confianza=r["confianza"], reconoce=r["reconoce"], valido=valido,
                             motivo=motivo, fuente=fuente, origen="directo")
                nuevos.append(asdict(j))
                vistos.add(jid)
    if nuevos:
        todos = registro + nuevos
        errores = J.validar(todos)
        if errores:
            raise ValueError("el registro no valida: " + "; ".join(errores[:5]))
        J.escribir(todos, ex.registro)
    return nuevos, avisos


# ---------------------------------------------------------------------------------------------------------------
# Informe y regla de aceptación

def posicion(aj: BT.Ajuste, pieza: str, contra: list[str], z: float = BT.Z95) -> tuple[float, float, float]:
    u = contraste(aj, pieza, contra)
    m = float(u @ aj.s)
    se = math.sqrt(max(float(u @ aj.cov @ u), 0.0))
    return m, m - z * se, m + z * se


def comparar(aj: BT.Ajuste, nueva: str, vieja: str) -> dict:
    d, lo, hi = aj.diferencia(nueva, vieja)
    se = (hi - lo) / (2 * BT.Z95)
    lo80, hi80 = d - Z80 * se, d + Z80 * se
    if hi < 0:
        v = "empeora"
    elif hi80 < 0:
        v = "alarma"
    elif lo > 0:
        v = "mejora"
    else:
        v = "sin decidir"
    return {"d": d, "lo": lo, "hi": hi, "lo80": lo80, "hi80": hi80, "veredicto": v}


def reconocidas(juicios: list[dict]) -> dict[str, int]:
    """Cuántas veces se descartó un juicio porque el juez nombró bien cada pieza real."""
    out: dict[str, int] = {}
    for j in juicios:
        if j["motivo"] != "reconoce una obra":
            continue
        for letra in J.letras_nombradas(j["reconoce"]) or set():
            pieza = j["a"] if letra == "A" else j["b"]
            comp = J._compositor(pieza)
            if pieza.startswith("real:") and comp and comp.lower() in (j["reconoce"] or "").lower():
                out[pieza] = out.get(pieza, 0) + 1
    return out


def analizar_encargo(ex: Examen, encargo: str, estricto: bool = True) -> dict | None:
    js = BT.filtrar(ex.juicios(encargo), pregunta="examen", estricto=estricto)
    if not js:
        return None
    aj = BT.ajustar(js)
    maestros = [r["id"] for r in ex.refs(encargo, False) if r["papel"] == "maestro" and r["id"] in aj.piezas]
    menores = [r["id"] for r in ex.refs(encargo, False) if r["papel"] == "menor" and r["id"] in aj.piezas]
    filas = []
    for p in aj.piezas:
        fila = {"pieza": p, "papel": ex.papel(encargo, p), "juicios": aj.n.get(p, 0), "ganados": aj.ganados.get(p, 0)}
        mismos = [m for m in maestros if aj.componente[m] == aj.componente[p] and m != p]
        if mismos:
            fila["frente_maestros"] = posicion(aj, p, mismos)
        mins = [m for m in menores if aj.componente[m] == aj.componente[p] and m != p]
        if mins:
            fila["frente_menores"] = posicion(aj, p, mins)
        filas.append(fila)
    comparaciones = []
    for o in ex.obras:
        if o["encargo"] != encargo:
            continue
        ant = ex.anterior(o["version"], encargo)
        a, b = id_obra(encargo, o["version"]), id_obra(encargo, ant["version"]) if ant else None
        if b and a in aj.piezas and b in aj.piezas and aj.componente[a] == aj.componente[b]:
            comparaciones.append({"nueva": a, "anterior": b, **comparar(aj, a, b)})
    todos = ex.juicios(encargo)
    rec = reconocidas(todos)
    for f in filas:
        f["participa"] = sum(1 for j in todos if f["pieza"] in (j["a"], j["b"]))
        f["reconocida"] = rec.get(f["pieza"], 0)
    return {"encargo": encargo, "ajuste": aj, "filas": filas, "comparaciones": comparaciones, "juicios": len(js),
            "registrados": len(todos), "estricto": estricto}


def regla(ex: Examen, version: str) -> dict:
    """Regla de aceptación de la versión `version` frente a la anterior, encargo por encargo (README §5)."""
    out = {"version": version, "encargos": {}, "veredicto": "aceptada"}
    for e in ex.encargos:
        o = ex.obra(version, e)
        if o is None:
            out["encargos"][e] = "sin obra"
            out["veredicto"] = "incompleta"
            continue
        ant = ex.anterior(version, e)
        if ant is None:
            out["encargos"][e] = "línea base (sin versión anterior)"
            continue
        a = analizar_encargo(ex, e)
        comp = next((c for c in (a or {}).get("comparaciones", []) if c["nueva"] == id_obra(e, version)), None)
        if comp is None:
            out["encargos"][e] = "sin juicios que unan las dos versiones"
            out["veredicto"] = "incompleta"
            continue
        out["encargos"][e] = comp["veredicto"]
        if comp["veredicto"] == "empeora":
            out["veredicto"] = "rechazada"
        elif comp["veredicto"] == "alarma" and out["veredicto"] == "aceptada":
            out["veredicto"] = "pendiente de confirmar (alarma)"
    return out


def _f(x: tuple[float, float, float] | None) -> str:
    return "—" if x is None else f"{x[0]:+.2f} ({x[1]:+.2f} a {x[2]:+.2f})"


def informe(ex: Examen, estricto: bool = True) -> str:
    L = ["# Informe del examen de encargos", "",
         f"Generado por `herramientas/examen.py informe` el {dt.date.today().isoformat()}. Escala Bradley–Terry "
         f"(`escala_bt.py`, {'modo estricto: sin los juicios que atribuyen un nombre falso' if estricto else 'modo laxo: con los juicios que atribuyen un nombre falso'}) con los juicios de pregunta «examen» de cada encargo. **Frente a los "
         "maestros**: la fuerza de la pieza menos la media de las referencias maestras de su componente, en logits, "
         "con el IC al 95 %; 0 = la media de los maestros, −1,1 ≈ pierde 3 de 4 juicios con ellos.", ""]
    for e, enc in ex.encargos.items():
        a = analizar_encargo(ex, e, estricto)
        listas = ex.refs(e)
        L += [f"## {enc['titulo']} (`{e}`)", "",
              f"Referencias listas: {len(listas)} de {len(ex.refs(e, False))} "
              f"({sum(r['papel'] == 'maestro' for r in listas)} maestros, {sum(r['papel'] == 'menor' for r in listas)} "
              f"menores; provisionales: {sum(bool(r.get('provisional')) for r in listas)})."]
        if a is None:
            L += ["", "Sin juicios todavía.", ""]
            continue
        L += [f"Juicios válidos en la escala: {a['juicios']} (registrados: {a['registrados']}). Ventaja de la "
              f"posición A: γ = {a['ajuste'].gamma:+.2f}.", "",
              "| Pieza | Papel | Juicios en la escala | Ganados | Reconocida (descartes) / juicios | "
              "Frente a los maestros | Frente a los menores |",
              "|---|---|---:|---:|---|---|---|"]
        for f in sorted(a["filas"], key=lambda f: -(f.get("frente_maestros") or (0,))[0]):
            L.append(f"| {f['pieza']} | {f['papel']} | {f['juicios']} | {f['ganados']} | "
                     f"{f['reconocida']} / {f['participa']} | "
                     f"{_f(f.get('frente_maestros'))} | {_f(f.get('frente_menores'))} |")
        rec = reconocidas(ex.juicios(e))
        fuera = [r["id"] for r in listas if r["id"] not in a["ajuste"].piezas]
        if fuera:
            L += ["", "Fuera de la escala (ningún juicio válido): " + ", ".join(
                f"{x} (reconocida en {rec.get(x, 0)} de "
                f"{sum(1 for j in ex.juicios(e) if x in (j['a'], j['b']))} juicios)" for x in fuera) + "."]
        if a["comparaciones"]:
            L += ["", "| Nueva | Anterior | Diferencia | IC 95 % | IC 80 % | Veredicto |", "|---|---|---:|---|---|---|"]
            for c in a["comparaciones"]:
                L.append(f"| {c['nueva']} | {c['anterior']} | {c['d']:+.2f} | {c['lo']:+.2f} a {c['hi']:+.2f} | "
                         f"{c['lo80']:+.2f} a {c['hi80']:+.2f} | {c['veredicto']} |")
        L.append("")
    reglas = [regla(ex, v) for v in ex.versiones()
              if any(o["version"] == v and o.get("cuenta", True) for o in ex.obras)]
    if reglas:
        L += ["## Regla de aceptación por versión del método", "", "| Versión | Veredicto | Por encargo |", "|---|---|---|"]
        for r in reglas:
            L.append(f"| {r['version']} | {r['veredicto']} | " +
                     "; ".join(f"{k}: {v}" for k, v in r["encargos"].items()) + " |")
        L.append("")
    return "\n".join(L)


def estado(ex: Examen) -> str:
    vs = ex.versiones()
    L = ["| Encargo | Refs listas / total | Anclaje (juicios) | " + " | ".join(vs) + " |",
         "|---|---|---|" + "---|" * len(vs)]
    for e in ex.encargos:
        js = ex.juicios(e)
        anc = sum(1 for j in js if "/anclaje" in j["kit"])
        celdas = []
        for v in vs:
            o = ex.obra(v, e)
            if o is None:
                celdas.append("—")
                continue
            ob = id_obra(e, v)
            n = sum(1 for j in js if ob in (j["a"], j["b"]))
            r = sum(1 for x in ex.rondas(e) if x.get("version") == v)
            celdas.append(f"obra; {r} rondas; {n} juicios")
        L.append(f"| {e} | {len(ex.refs(e))} / {len(ex.refs(e, False))} | {anc} | " + " | ".join(celdas) + " |")
    return "\n".join(L)


# ---------------------------------------------------------------------------------------------------------------
# Coste: intervalos esperados por simulación

def simular(n_obra: int, n_anclaje_por_par: int = 2, maestros: int = 3, menores: int = 1, n_directos: int = 0,
            delta: float = 0.0, sims: int = 200, semilla: int = 1) -> dict:
    """Simula el examen de un encargo con dos versiones (vieja y nueva, separadas por `delta` logits) y devuelve la
    semianchura media del IC 95 % de (nueva − maestros) y de (nueva − vieja), y la fracción de «empeora».

    Fuerzas verdaderas: maestros ~ N(0, 0,5), menores −1,5, vieja −0,5, nueva −0,5 + delta. Cada versión juega
    `n_obra` juicios repartidos entre las referencias (en pares de dos órdenes) y `n_directos` juicios con la otra
    versión."""
    rnd = random.Random(semilla)
    anchos_m, anchos_d, empeora = [], [], 0
    for s in range(sims):
        fuerzas = {f"real:m{i}": rnd.gauss(0, 0.5) for i in range(maestros)}
        fuerzas.update({f"real:n{i}": -1.5 for i in range(menores)})
        fuerzas["x@vieja"], fuerzas["x@nueva"] = -0.5, -0.5 + delta
        refs = [p for p in fuerzas if p.startswith("real:")]
        js = []

        def juzga(a, b):
            for o in (0, 1):
                x, y = (a, b) if o == 0 else (b, a)
                gana = x if rnd.random() < BT.prob(fuerzas[x] - fuerzas[y]) else y
                js.append({"a": x, "b": y, "ganador": gana})

        for a, b in pares_anclaje([r for r in refs if "m" in r], [r for r in refs if "n" in r]):
            for _ in range(n_anclaje_por_par // 2):
                juzga(a, b)
        for v in ("x@vieja", "x@nueva"):
            for k in range(n_obra // 2):
                juzga(v, refs[k % len(refs)])
        for _ in range(n_directos // 2):
            juzga("x@nueva", "x@vieja")
        aj = BT.ajustar(js)
        mas = [r for r in refs if "m" in r]
        _, lo, hi = posicion(aj, "x@nueva", mas)
        anchos_m.append((hi - lo) / 2)
        c = comparar(aj, "x@nueva", "x@vieja")
        anchos_d.append((c["hi"] - c["lo"]) / 2)
        empeora += c["veredicto"] == "empeora"
    return {"semiancho_maestros": float(np.mean(anchos_m)), "semiancho_diferencia": float(np.mean(anchos_d)),
            "p_empeora": empeora / sims}


def tabla_coste(sims: int = 200) -> str:
    L = ["| Juicios por versión y encargo (frente a refs + directos) | Semiancho IC 95 % frente a los maestros | "
         "Semiancho IC 95 % nueva − vieja | P(«empeora») sin cambio | P(«empeora») si cae 1 logit | "
         "P(«empeora») si cae 1,5 logits |", "|---|---:|---:|---:|---:|---:|"]
    for n_obra, n_dir in ((8, 0), (8, 8), (16, 0), (12, 8), (16, 8), (24, 8), (24, 16)):
        a = simular(n_obra, n_directos=n_dir, sims=sims)
        b = simular(n_obra, n_directos=n_dir, delta=-1.0, sims=sims, semilla=2)
        c = simular(n_obra, n_directos=n_dir, delta=-1.5, sims=sims, semilla=3)
        L.append(f"| {n_obra} + {n_dir} | ±{a['semiancho_maestros']:.2f} | ±{a['semiancho_diferencia']:.2f} | "
                 f"{a['p_empeora']:.2f} | {b['p_empeora']:.2f} | {c['p_empeora']:.2f} |")
    return "\n".join(L)


# ---------------------------------------------------------------------------------------------------------------
# Independencia (H1.5): que ninguna referencia esté en lo que lee el compositor ni en los ejemplos de J2

LEE_EL_COMPOSITOR = [RAIZ / ".claude" / "skills" / "compositor"]
# lo que también lee el compositor del examen (el README y sus encargos; claves/ y referencias.toml, no)
LEE_EL_COMPOSITOR_FICHEROS = [RAIZ / "examen" / "README.md", RAIZ / "examen" / "encargos.toml"]
EJEMPLOS_J2 = [INSTRUCCIONES_J2, RAIZ / "docs" / "calibracion-discriminacion" / "exp3" / "ejemplos-resueltos.md",
               RAIZ / "docs" / "investigacion" / "sencillez-justa" / "ejemplos-resueltos-v2.md"]


ROMANOS = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V", "6": "VI"}


def patrones(ref: dict) -> tuple[str, str | None]:
    """(apellido, patrón de la pieza) de una referencia, para buscarla línea a línea.

    El patrón es `buscar` si la referencia lo trae; si no, el número de catálogo del id, con el número dentro de la
    colección o el movimiento si lo hay (op. 9 n.º 1, op. 9/1, op9-1, op. 69, III): una mención de otra pieza del
    mismo opus no cuenta. Sin catálogo ni `buscar`, basta el apellido."""
    nombre = ref["compositor"].split("(")[0].split(",")[0].split(" o ")[0].strip().split()[-1]
    apellido = r"\b" + re.escape(_sin_tildes(nombre).lower()) + r"\b"
    if ref.get("buscar"):
        return apellido, ref["buscar"]
    base = ref["id"].removeprefix("real:")
    m = re.search(r"(op|k|d|bwv|hwv|hob[a-z]*|h)(\d+)(?:-(\d+))?", base)
    num = None
    if m:
        pref = {"op": r"op\.?\s?", "k": r"K\.?\s?V?\s?", "d": r"D\.?\s?", "bwv": r"BWV\s?", "hwv": r"HWV\s?",
                "h": r"H\.?\s?"}.get(m.group(1), m.group(1) + r"\W?")
        num = pref + m.group(2) + r"(?!\d)"
        if m.group(3):
            sub = m.group(3)
            num += (r"(?:\s*(?:,\s*)?n\.?\s*º?\s*|\s*/\s*|-|,\s*)" + f"(?:{sub}(?!\\d)|{ROMANOS.get(sub, sub)}\\b)")
    return apellido, num


def independencia(ex: Examen) -> list[str]:
    ficheros = [p for d in LEE_EL_COMPOSITOR for p in d.rglob("*") if p.is_file()
                and p.suffix in (".md", ".toml", ".ly", ".txt", ".py", ".json")] + [p for p in EJEMPLOS_J2 if p.exists()]         + [p for p in LEE_EL_COMPOSITOR_FICHEROS if p.exists()]
    textos = {p: _sin_tildes(p.read_text(encoding="utf-8", errors="replace")).lower() for p in ficheros}
    out = []
    for ref in ex.referencias:
        apellido, num = patrones(ref)
        hits = []
        for p, t in textos.items():
            for i, l in enumerate(t.splitlines(), 1):
                if re.search(apellido, l) and (num is None or re.search(num, l, re.I)):
                    hits.append(f"{p.relative_to(RAIZ).as_posix()}:{i}")
        estado_ = "LIMPIA" if not hits else f"{len(hits)} menciones: " + ", ".join(hits[:4])
        out.append(f"{ref['encargo']:17s} {ref['id']:32s} {estado_}")
    return out


# ---------------------------------------------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    sub.add_parser("estado")
    m = sub.add_parser("montar")
    m.add_argument("version", help="versión del método (o «anclaje»)")
    m.add_argument("--encargo", default=None)
    m.add_argument("--pares", type=int, default=2, help="pares adaptativos por ronda (cada uno, dos juicios)")
    m.add_argument("--rivales", default=None,
                   help="solo estos rivales, separados por comas (ids real:… o «anterior»); p. ej. las obras externas")
    m.add_argument("--sin-normalizar", action="store_true",
                   help="los textos como antes del 16-12-2026 (con nombre del solista, tempo y su registro): solo "
                        "para reproducir kits viejos; ver docs/investigacion/kit-sin-pistas.md")
    sub.add_parser("recoger")
    i = sub.add_parser("informe")
    i.add_argument("--salida", default=str(EXAMEN / "informe.md"))
    i.add_argument("--laxo", action="store_true", help="incluye los juicios que atribuyen un nombre falso")
    i.add_argument("--juez", default="J2",
                   help="jueces cuyos juicios entran, separados por comas (J2, G1…), o «todos». Por defecto J2: "
                        "cada juez tiene su propia escala (no se mezclan familias con criterios distintos)")
    c = sub.add_parser("coste")
    c.add_argument("--sim", type=int, default=200)
    sub.add_parser("independencia")
    a = ap.parse_args(argv)
    jueces = None if getattr(a, "juez", "todos") == "todos" else set(getattr(a, "juez").split(","))
    ex = Examen(jueces=jueces)
    if a.orden == "estado":
        print(estado(ex))
    elif a.orden == "montar":
        encargos = [a.encargo] if a.encargo else list(ex.encargos)
        for e in encargos:
            if a.version == "anclaje":
                clave = montar_anclaje(ex, e, normalizar=not a.sin_normalizar)
            else:
                clave = montar_version(ex, a.version, e, n_pares=a.pares,
                                       rivales=a.rivales.split(",") if a.rivales else None,
                                       normalizar=not a.sin_normalizar)
            if clave:
                print(f"{e}: {len(clave['pares'])} juicios en {clave['carpeta']} "
                      f"({'normalizado' if clave['normalizado'] else 'SIN normalizar'}; "
                      f"clave y encargos de los jueces en examen/claves/{e}/{clave['ronda']}.*)")
            else:
                print(f"{e}: nada que montar")
    elif a.orden == "recoger":
        nuevos, avisos = recoger(ex)
        for x in avisos:
            print("aviso:", x)
        print(f"{len(nuevos)} juicios nuevos en {ex.registro.relative_to(RAIZ).as_posix()}")
    elif a.orden == "informe":
        t = informe(ex, estricto=not a.laxo)
        t = t.replace("# Informe del examen de encargos", "# Informe del examen de encargos (jueces: "
                      + (a.juez if jueces is not None else "todos") + ")", 1)
        Path(a.salida).write_text(t + "\n", encoding="utf-8")
        print(t)
    elif a.orden == "coste":
        print(tabla_coste(a.sim))
    elif a.orden == "independencia":
        print("\n".join(independencia(ex)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

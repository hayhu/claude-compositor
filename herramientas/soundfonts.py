"""SoundFonts del proyecto: lector mínimo de SF2 y la pila de bancos con la que se renderiza.

Lector: recorre el RIFF `sfbk` saltando el chunk `sdta` (las muestras: 1,27 GB en el Salamander,
no se leen) y lee del chunk `pdta` los presets (PHDR) y, si se pide, sus zonas: instrumentos,
rangos de tecla y de velocidad, generadores y moduladores (PBAG/PGEN/PMOD, INST/IBAG/IGEN/IMOD).
Solo la biblioteca estándar.

Pila: `pila_sonido()` devuelve los SF2 que se cargan en FluidSynth (GeneralUser siempre; el
Salamander y Sonatina si están en tools/soundfonts/) y, para cada instrumento, el banco y el
preset con que debe sonar. `compilar.py` la usa para reescribir los cambios de programa del MIDI
(ver `preparar_midi`). Si falta un SF2, ese instrumento se queda con GeneralUser.

Uso:
    python herramientas/soundfonts.py tools/soundfonts/SonatinaSymphonicOrchestra.sf2 [--filtro violin]
    python herramientas/soundfonts.py <sf2> --zonas "Violin Solo"     # zonas y moduladores de un preset
    python herramientas/soundfonts.py --pila                         # la pila que usará compilar.py
"""

from __future__ import annotations

import argparse
import math
import os
import struct
import sys
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_SF2 = RAIZ / "tools" / "soundfonts"

# Generadores SF2 2.01 (los que interesan para leer un preset).
GEN = {0: "startAddrsOffset", 5: "modLfoToPitch", 6: "vibLfoToPitch", 8: "initialFilterFc",
       9: "initialFilterQ", 13: "modLfoToVolume", 15: "chorusEffectsSend", 16: "reverbEffectsSend",
       17: "pan", 21: "delayModLFO", 22: "freqModLFO", 23: "delayVibLFO", 24: "freqVibLFO",
       33: "delayVolEnv", 34: "attackVolEnv", 35: "holdVolEnv", 36: "decayVolEnv", 37: "sustainVolEnv",
       38: "releaseVolEnv", 41: "instrument", 43: "keyRange", 44: "velRange", 46: "keynum",
       47: "velocity", 48: "initialAttenuation", 51: "coarseTune", 52: "fineTune", 53: "sampleID",
       54: "sampleModes", 56: "scaleTuning", 57: "exclusiveClass", 58: "overridingRootKey"}


@dataclass
class Preset:
    nombre: str
    programa: int
    banco: int
    bag: int


@dataclass
class Zona:
    instrumento: str = ""
    teclas: tuple[int, int] = (0, 127)
    velocidades: tuple[int, int] = (0, 127)
    generadores: dict[str, int] = field(default_factory=dict)
    moduladores: list[tuple[int, int, int, int, int]] = field(default_factory=list)  # src, dest, amount, amtsrc, trans


@dataclass
class SF2:
    ruta: Path
    presets: list[Preset]
    chunks: dict[str, bytes]

    def zonas(self, preset: Preset) -> list[tuple[Zona, list[Zona]]]:
        """Zonas del preset, cada una con las zonas de su instrumento."""
        c = self.chunks
        pbag = [struct.unpack_from("<HH", c["pbag"], i) for i in range(0, len(c["pbag"]), 4)]
        pgen = [struct.unpack_from("<HH", c["pgen"], i) for i in range(0, len(c["pgen"]), 4)]
        pmod = [struct.unpack_from("<HHhHH", c["pmod"], i) for i in range(0, len(c["pmod"]), 10)]
        inst = [(c["inst"][i:i + 20].split(b"\0")[0].decode("latin-1"), struct.unpack_from("<H", c["inst"], i + 20)[0])
                for i in range(0, len(c["inst"]), 22)]
        ibag = [struct.unpack_from("<HH", c["ibag"], i) for i in range(0, len(c["ibag"]), 4)]
        igen = [struct.unpack_from("<HH", c["igen"], i) for i in range(0, len(c["igen"]), 4)]
        imod = [struct.unpack_from("<HHhHH", c["imod"], i) for i in range(0, len(c["imod"]), 10)]
        orden = sorted(self.presets, key=lambda p: p.bag)
        sig = {id(p): (orden[k + 1].bag if k + 1 < len(orden) else len(pbag) - 1) for k, p in enumerate(orden)}

        def zona(gens, mods) -> Zona:
            z = Zona(moduladores=list(mods))
            for oper, amount in gens:
                if oper in (43, 44):
                    lo, hi = amount & 0xFF, amount >> 8
                    if oper == 43:
                        z.teclas = (lo, hi)
                    else:
                        z.velocidades = (lo, hi)
                else:
                    z.generadores[GEN.get(oper, str(oper))] = amount - 65536 if amount >= 32768 and oper not in (41, 53) else amount
            return z

        res = []
        for b in range(preset.bag, sig[id(preset)]):
            g0, m0 = pbag[b]
            g1, m1 = pbag[b + 1]
            zp = zona(pgen[g0:g1], pmod[m0:m1])
            subzonas = []
            if "instrument" in zp.generadores:
                k = zp.generadores["instrument"]
                zp.instrumento = inst[k][0]
                for ib in range(inst[k][1], inst[k + 1][1]):
                    ig0, im0 = ibag[ib]
                    ig1, im1 = ibag[ib + 1]
                    subzonas.append(zona(igen[ig0:ig1], imod[im0:im1]))
            res.append((zp, subzonas))
        return res


def leer_sf2(ruta: Path, *, completo: bool = False) -> SF2:
    """Presets del SF2 (y, con completo=True, los chunks de `pdta` para leer zonas)."""
    ruta = Path(ruta)
    with open(ruta, "rb") as f:
        riff, _, forma = struct.unpack("<4sI4s", f.read(12))
        if riff != b"RIFF" or forma != b"sfbk":
            raise ValueError(f"{ruta.name}: no es un SoundFont 2 (RIFF sfbk)")
        pdta: dict[str, bytes] = {}
        while True:
            cab = f.read(12)
            if len(cab) < 8:
                break
            etiqueta, largo = struct.unpack("<4sI", cab[:8])
            tipo = cab[8:12]
            if etiqueta == b"LIST" and tipo == b"pdta":
                datos = f.read(largo - 4)
                p = 0
                while p + 8 <= len(datos):
                    sub, ln = struct.unpack_from("<4sI", datos, p)
                    pdta[sub.decode("latin-1")] = datos[p + 8:p + 8 + ln]
                    p += 8 + ln + (ln & 1)
                break
            f.seek(largo - 4 + (largo & 1), 1)          # INFO, sdta: saltar sin leer
    if "phdr" not in pdta:
        raise ValueError(f"{ruta.name}: sin chunk phdr")
    phdr = pdta["phdr"]
    presets = []
    for i in range(0, len(phdr) - 38, 38):              # el último registro es «EOP»
        nombre = phdr[i:i + 20].split(b"\0")[0].decode("latin-1").strip()
        programa, banco, bag = struct.unpack_from("<HHH", phdr, i + 20)
        presets.append(Preset(nombre, programa, banco, bag))
    return SF2(ruta, presets, pdta if completo else {"phdr": phdr})


# =========================================================================== la pila de sonido

GENERALUSER = CARPETA_SF2 / "GeneralUser-GS.sf2"
SALAMANDER = CARPETA_SF2 / "SalamanderGrandPiano.sf2"
SONATINA = CARPETA_SF2 / "SonatinaSymphonicOrchestra.sf2"


@dataclass
class Perfil:
    """Cómo hay que tocar un preset para que suene bien (medido en
    docs/investigacion/interpretacion-y-sonido.md, sección 6)."""
    reverb: int = 40                     # CC91 (envío a la reverberación) al empezar
    volumen: int | None = None           # CC7 (None: el 100 por defecto de FluidSynth; 127 ≈ +4,1 dB)
    sin_cc1: bool = False                # quitar el vibrato por CC1 (las muestras ya vibran)
    cambio_arco: bool = False            # muestras sin bucle: partir las notas más largas que la muestra
    inicio_corto: bool = False           # ataque lento: las notas cortas empiezan más adentro de la muestra
    curva: tuple[tuple[int, int], ...] = ()   # velocidad → velocidad (puntos de una recta a tramos)


# Para cada programa General MIDI (los que pone `midiInstrument` en LilyPond), el SF2 preferido,
# el nombre del preset dentro de él y su perfil. Banco y programa se leen del PHDR al cargar,
# para no depender de la numeración de cada versión del fichero.
PIANO = Perfil(reverb=96, curva=((0, 0), (80, 80), (127, 108)))
VIOLIN = Perfil(reverb=110, sin_cc1=True, cambio_arco=True, inicio_corto=True)
# El violonchelo, a CC7 = 110 (+1,7 dB sobre el 100 por defecto): con la misma velocidad da el RMS
# del violín, pero en sonoridad K (la del oído) queda 2–3 dB por debajo; frente al piano, la melodía
# no destacaba (+2,9 dB; con 127, +7,0).
CELLO = Perfil(reverb=110, volumen=110, sin_cc1=True, cambio_arco=True)
PREFERIDOS: dict[int, tuple[Path, str, Perfil]] = {
    0: (SALAMANDER, "Instrument", PIANO),            # acoustic grand
    1: (SALAMANDER, "Instrument", PIANO),            # bright acoustic
    40: (SONATINA, "Violin Solo", VIOLIN),           # violin
    42: (SONATINA, "Cello Solo", CELLO),             # cello
}
# Lo que se queda en GeneralUser: CC91 explícito, como recomienda la sección 5 del informe.
PERFIL_GU = {0: Perfil(reverb=40), 1: Perfil(reverb=40), 40: Perfil(reverb=55), 41: Perfil(reverb=55),
             42: Perfil(reverb=55, volumen=110), 43: Perfil(reverb=55)}
# Desplazamiento de banco de cada SF2 en FluidSynth (`load <sf2> 1 <desplazamiento>` en el fichero
# de órdenes): un bank select del MIDI elige la fuente sin ambigüedad. Bancos libres en
# GeneralUser (usa 0–26, 120 y 128) y que caben en CC0 (modo GS: banco = CC0, 0–127).
DESPLAZAMIENTO = {SALAMANDER: 80, SONATINA: 90}

INICIO_MAX = 8191            # muestras que se salta una nota corta (NRPN de startAddrsOffset, máx.)
ATAQUE_NRPN = 2614           # +5228 timecents sobre attackVolEnv (≈ 20 ms): sin clic al saltar
CORTA_S, LARGA_S = 0.45, 1.2     # inicio adelantado del todo por debajo; nada por encima
MARGEN_ARCO_S = 0.8          # la muestra se apaga en su último ~0,6–0,8 s
ARCO_MAX_S = 6.0


@dataclass
class Destino:
    sf2: Path
    banco: int               # banco dentro del SF2
    programa: int
    nombre: str
    perfil: Perfil = field(default_factory=Perfil)
    util: dict[int, float] = field(default_factory=dict)    # tecla → segundos útiles de muestra

    @property
    def banco_midi(self) -> int:
        """Banco que hay que pedir en el MIDI (con el desplazamiento de la fuente)."""
        return self.banco + DESPLAZAMIENTO.get(self.sf2, 0)


@dataclass
class Pila:
    fuentes: list[Path]                      # en el orden de carga (GeneralUser primero)
    mapa: dict[int, Destino]                 # programa GM → destino
    avisos: list[str] = field(default_factory=list)

    @property
    def frecuencia(self) -> int:
        """48 kHz con el Salamander (sus muestras son de 48 kHz); 44,1 kHz si no."""
        return 48000 if SALAMANDER in self.fuentes else 44100


def duracion_util(sf: SF2, preset: Preset) -> dict[int, float]:
    """Segundos que suena cada tecla antes de que la muestra (sin bucle) se apague."""
    shdr = sf.chunks["shdr"]
    util: dict[int, float] = {}
    for _, subzonas in sf.zonas(preset):
        for z in subzonas:
            if "sampleID" not in z.generadores:
                continue
            o = z.generadores["sampleID"] * 46
            ini, fin, _, _, frec, raiz = struct.unpack_from("<IIIIIB", shdr, o + 20)
            raiz = z.generadores.get("overridingRootKey", raiz)
            bucle = z.generadores.get("sampleModes", 0) & 1
            for k in range(z.teclas[0], z.teclas[1] + 1):
                d = ARCO_MAX_S if bucle else (fin - ini) / frec / 2 ** ((k - raiz) / 12) - MARGEN_ARCO_S
                util[k] = min(util.get(k, ARCO_MAX_S), max(1.5, min(ARCO_MAX_S, d)))
    return util


_CACHE_PILA: dict[tuple, Pila] = {}


def pila_sonido(preferidos: dict[int, tuple[Path, str, Perfil]] | None = None) -> Pila:
    """GeneralUser y, si están y contienen el preset, los SF2 preferidos de cada instrumento."""
    preferidos = PREFERIDOS if preferidos is None else preferidos
    clave = tuple(sorted((k, str(v[0]), v[1], v[0].exists()) for k, v in preferidos.items()))
    if clave in _CACHE_PILA:
        return _CACHE_PILA[clave]
    pila = Pila([GENERALUSER], {})
    cache: dict[Path, SF2 | None] = {}
    for programa, (sf2, nombre, perfil) in sorted(preferidos.items()):
        if sf2 not in cache:
            try:
                cache[sf2] = leer_sf2(sf2, completo=True) if sf2.exists() else None
            except (OSError, ValueError, struct.error) as e:
                pila.avisos.append(f"{sf2.name}: {e}")
                cache[sf2] = None
        fuente = cache[sf2]
        if fuente is None:
            pila.avisos.append(f"programa {programa}: falta {sf2.name}, suena con GeneralUser")
            continue
        p = next((x for x in fuente.presets if x.nombre.lower() == nombre.lower()), None)
        if p is None:
            pila.avisos.append(f"programa {programa}: {sf2.name} no tiene «{nombre}», suena con GeneralUser")
            continue
        util = duracion_util(fuente, p) if perfil.cambio_arco else {}
        pila.mapa[programa] = Destino(sf2, p.banco, p.programa, p.nombre, perfil, util)
        if sf2 not in pila.fuentes:
            pila.fuentes.append(sf2)
    _CACHE_PILA[clave] = pila
    return pila


def _curva(puntos: tuple[tuple[int, int], ...], v: int) -> int:
    if not puntos:
        return v
    for (x0, y0), (x1, y1) in zip(puntos, puntos[1:]):
        if v <= x1:
            return max(1, min(127, round(y0 + (y1 - y0) * (v - x0) / max(1, x1 - x0))))
    return max(1, min(127, puntos[-1][1]))


def _nrpn(canal: int, gen: int, valor: int) -> list[bytes]:
    d = max(0, min(16383, valor + 8192))
    return [bytes([0xB0 | canal, 99, 120]), bytes([0xB0 | canal, 98, gen]),
            bytes([0xB0 | canal, 6, d >> 7]), bytes([0xB0 | canal, 38, d & 0x7F])]


@dataclass
class Preparacion:
    datos: bytes
    partidas: int = 0                 # notas largas partidas con cambio de arco
    adelantadas: int = 0              # notas cortas con el inicio de la muestra adelantado
    cc1_quitados: int = 0

    def texto(self) -> str:
        return (f"cambios de arco: {self.partidas}; notas cortas con inicio adelantado: {self.adelantadas}; "
                f"CC1 quitados: {self.cc1_quitados}")


def preparar_midi(datos: bytes, pila: Pila, *, sin_reverb: bool = False) -> Preparacion:
    """Adapta un MIDI (de LilyPond o del intérprete) a la pila de SoundFonts.

    - Cada program change se reescribe con su bank select (CC0 = banco con desplazamiento,
      CC32 = 0) y el preset de destino, más el envío de reverberación (CC91) del perfil. Los
      programas sin destino reciben CC0 = 0, para no depender del estado del sintetizador.
    - Velocidades: la curva del perfil (el piano Salamander, más empinado que el de GeneralUser).
    - Presets con vibrato grabado: fuera el CC1.
    - Muestras sin bucle: las notas más largas que la muestra se parten en arcos iguales
      (la anterior se suelta y su cola se funde con el ataque de la nueva).
    - Ataque lento: las notas cortas arrancan hasta 186 ms dentro de la muestra (NRPN SF2 de
      startAddrsOffset, con 20 ms de ataque para que no haya clic); las largas, desde el
      principio, con su entrada de arco natural.
    El canal 10 (percusión) no se toca. Con `sin_reverb` (la sala la pone la convolución de
    `mezcla.py`), el CC91 de todos los canales queda a 0."""
    from herramientas.interpretar import EventoMidi, MapaTempo, leer_midi, midi_a_bytes
    midi = leer_midi(datos)
    mapa = MapaTempo.de_midi(midi)
    res = Preparacion(b"")
    for pista in midi.pistas:
        destino: dict[int, Destino | None] = {}
        evs = sorted(enumerate(pista), key=lambda x: (x[1].tick, x[0]))
        # Emparejar notas (FIFO por canal y tecla) para conocer su duración.
        abiertas: dict[tuple[int, int], list[int]] = {}
        fin_de: dict[int, int] = {}
        for k, (_, e) in enumerate(evs):
            if e.es_nota_on:
                abiertas.setdefault((e.canal, e.datos[1]), []).append(k)
            elif e.es_nota_off:
                pila_k = abiertas.get((e.canal, e.datos[1]))
                if pila_k:
                    fin_de[pila_k.pop(0)] = e.tick
        nuevos: list[tuple[int, int, int, bytes]] = []     # (tick, prioridad, orden, datos)
        orden = 0

        def poner(tick: int, prio: int, d: bytes) -> None:
            nonlocal orden
            nuevos.append((tick, prio, orden, d))
            orden += 1

        for k, (_, e) in enumerate(evs):
            if not e.es_canal or e.canal == 9:
                poner(e.tick, 0, e.datos)
                continue
            c = e.canal
            if e.tipo == 0xC0:
                d = pila.mapa.get(e.datos[1])
                destino[c] = d
                perfil = d.perfil if d else PERFIL_GU.get(e.datos[1], Perfil())
                for x in (bytes([0xB0 | c, 0, d.banco_midi if d else 0]), bytes([0xB0 | c, 32, 0]),
                          bytes([0xC0 | c, d.programa if d else e.datos[1]]),
                          bytes([0xB0 | c, 91, 0 if sin_reverb else perfil.reverb])):
                    poner(e.tick, 0, x)
                if perfil.volumen is not None:
                    poner(e.tick, 0, bytes([0xB0 | c, 7, perfil.volumen]))
                if d and d.perfil.inicio_corto:
                    for x in _nrpn(c, 0, 0) + _nrpn(c, 34, 0):
                        poner(e.tick, 0, x)
                continue
            d = destino.get(c)
            perfil = d.perfil if d else None
            if e.tipo == 0xB0 and e.datos[1] == 1 and perfil and perfil.sin_cc1:
                res.cc1_quitados += 1
                continue
            if e.tipo == 0xB0 and e.datos[1] == 91:
                continue                                   # manda el perfil
            if e.es_nota_off:
                poner(e.tick, 2, e.datos)
                continue
            if not e.es_nota_on or perfil is None:
                poner(e.tick, 1 if not e.es_nota_on else 3, e.datos)
                continue
            vel = _curva(perfil.curva, e.datos[2])
            fin = fin_de.get(k, e.tick + 1)
            dur = mapa.segundos(fin) - mapa.segundos(e.tick)
            if perfil.inicio_corto:
                u = min(1.0, max(0.0, (LARGA_S - dur) / (LARGA_S - CORTA_S)))
                inicio = round(INICIO_MAX * u)
                for x in _nrpn(c, 0, inicio) + _nrpn(c, 34, ATAQUE_NRPN if inicio else 0):
                    poner(e.tick, 1, x)
                res.adelantadas += inicio > 0
            limite = d.util.get(e.datos[1], ARCO_MAX_S) if perfil.cambio_arco else None
            if limite and dur > limite:
                arcos = math.ceil(dur / limite)
                t0 = mapa.segundos(e.tick)
                cortes = [round(mapa.tick_de(t0 + dur * i / arcos)) for i in range(1, arcos)]
                for t in cortes:
                    if perfil.inicio_corto:                # el arco nuevo, con su entrada natural
                        for x in _nrpn(c, 0, 0) + _nrpn(c, 34, 0):
                            poner(t, 1, x)
                    poner(t, 2, bytes([0x80 | c, e.datos[1], 0]))
                    poner(t, 3, bytes([0x90 | c, e.datos[1], max(1, vel - 4)]))
                res.partidas += 1
            poner(e.tick, 3, bytes([0x90 | c, e.datos[1], vel]))
        nuevos.sort(key=lambda x: (x[0], x[1], x[2]))
        pista[:] = [EventoMidi(t, d) for t, _, _, d in nuevos]
    res.datos = midi_a_bytes(midi)
    return res


def fichero_ordenes(pila: Pila) -> str:
    """Órdenes de FluidSynth (-f): cargar las fuentes extra con su desplazamiento de banco e
    interpolación de 7.º orden. Una orden fallida invalida el fichero entero: solo valores
    comprobados (interp admite 0, 1, 4 y 7)."""
    lineas = [f'load "{f.as_posix()}" 1 {DESPLAZAMIENTO.get(f, 0)}' for f in pila.fuentes[1:]]
    lineas.append("interp 7")
    return "\n".join(lineas) + "\n"


# Atribuciones que piden las licencias (texto completo: docs/creditos-sonido.md).
CREDITOS = {
    GENERALUSER: "GeneralUser GS v2.0.3, de S. Christian Collins (schristiancollins.com): licencia propia, "
                 "uso libre en la creación musical.",
    SALAMANDER: "Salamander Grand Piano V3 (Yamaha C5), de Alexander Holm; versión SF2 de FreePats "
                "(freepats.zenvoid.org). Licencia Creative Commons Reconocimiento 3.0 (CC BY 3.0): "
                "https://creativecommons.org/licenses/by/3.0/. Muestras sin modificar; aquí se tocan con "
                "una curva de velocidad propia.",
    SONATINA: "Sonatina Symphonic Orchestra, de Mattias Westlund (sso.mattiaswestlund.net); versión SF2 de "
              "«Symphony2» (musescore.org). Licencia Creative Commons Sampling Plus 1.0: "
              "https://creativecommons.org/licenses/sampling+/1.0/. Muestras sin modificar; aquí se tocan "
              "con cambios de arco y el inicio adelantado en las notas cortas. No se puede usar en publicidad.",
    # Sin SoundFont: la cuerda en SFZ (herramientas/sfz.py) y la sala (herramientas/mezcla.py).
    "sfizz": "sfizz 1.2.3 (sfztools, github.com/sfztools/sfizz): licencia BSD-2-Clause.",
    "sso-sfz": ("Sonatina Symphonic Orchestra 4.0 en SFZ, de Mattias Westlund (original, 2011) y la revisión de "
                "Peter Eastman (github.com/peastman/sso); solo la cuerda solista, variante «Strings - Notation». "
                "Licencia Creative Commons Sampling Plus 1.0: https://creativecommons.org/licenses/sampling+/1.0/. "
                "Muestras sin modificar; aquí se tocan con keyswitches, vibrato por CC21 y pitch bend. "
                "No se puede usar en publicidad."),
    "sala": ("Respuesta al impulso: Jack Lyons Concert Hall, University of York (butaca D22, «lp2», "
             "B-format), de OpenAIR (www.openairlib.net), Audiolab, University of York; medida por "
             "A. Duffell, A. Sridhar y Z. Li. Licencia Creative Commons Reconocimiento 4.0 (CC BY 4.0), "
             "según la ficha de OpenAIR: https://creativecommons.org/licenses/by/4.0/. Modificada: "
             "decodificada a estéreo, sin el sonido directo, con la cola acortada y remuestreada a 48 kHz."),
}


def atribucion(pila: Pila, *, sala: bool = False, extra: list[str] | tuple = ()) -> str:
    """Créditos de las fuentes de la pila, una por línea (más los de `extra`, p. ej. sfizz y Sonatina
    en SFZ, y los de la sala, si se usa)."""
    lineas = [f"- {CREDITOS[f]}" for f in pila.fuentes if f in CREDITOS] + [f"- {x}" for x in extra]
    if sala:
        lineas.append(f"- {CREDITOS['sala']}")
    return "\n".join(lineas)


def texto_creditos(pila: Pila, *, sala: bool = False, extra: list[str] | tuple = ()) -> str:
    motor = ("Sonido renderizado con FluidSynth (LGPL)" + (" y sfizz (BSD-2-Clause)" if extra else "") +
             ", mezclado con ffmpeg (LGPL) en una sala por convolución, con estos materiales:\n" if sala
             else "Sonido renderizado con FluidSynth (LGPL) y estos SoundFonts:\n")
    return motor + atribucion(pila, sala=sala, extra=extra) + "\n\nMás detalles: docs/creditos-sonido.md del proyecto.\n"


# Ajustes de FluidSynth (sección 5 del informe de sonido). Coro apagado: en la cuerda solista
# suena sintético. La cantidad de reverberación de cada canal la decide su CC91. Con la sala por
# convolución (mezcla.py) se añade AJUSTES_SIN_REVERB: si no, se sumarían dos salas.
AJUSTES_FLUIDSYNTH = {
    "synth.polyphony": "512",
    "synth.reverb.room-size": "0.65",
    "synth.reverb.damp": "0.35",
    "synth.reverb.width": "0.9",
    "synth.reverb.level": "0.75",
    "synth.chorus.active": "0",
    "synth.dynamic-sample-loading": "1",     # solo las muestras de los presets usados: −480 MiB
    "synth.cpu-cores": str(min(4, os.cpu_count() or 1)),   # 15,6 s → 6,6 s; mismo audio (±1 LSB)
    "audio.file.format": "float",            # sin recorte antes de normalizar
}
AJUSTES_SIN_REVERB = {"synth.reverb.active": "0"}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sf2", nargs="?", type=Path)
    ap.add_argument("--filtro", help="solo los presets cuyo nombre contenga este texto")
    ap.add_argument("--zonas", help="nombre exacto de un preset: muestra sus zonas y moduladores")
    ap.add_argument("--pila", action="store_true", help="la pila de SF2 y el mapa de programas de compilar.py")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if args.pila:
        pila = pila_sonido()
        for i, f in enumerate(pila.fuentes):
            print(f"sfont {i + 1}: {f.name} (desplazamiento de banco {DESPLAZAMIENTO.get(f, 0)})")
        for prog, d in sorted(pila.mapa.items()):
            print(f"programa GM {prog:3d} → {d.sf2.name}: «{d.nombre}» (banco {d.banco}, preset {d.programa}; "
                  f"banco MIDI {d.banco_midi})")
        for a in pila.avisos:
            print(f"aviso: {a}")
        return 0
    if not args.sf2:
        ap.error("falta el SF2")
    sf = leer_sf2(args.sf2, completo=bool(args.zonas))
    if args.zonas:
        p = next((x for x in sf.presets if x.nombre == args.zonas), None)
        if p is None:
            print(f"no hay ningún preset «{args.zonas}»")
            return 1
        print(f"{p.nombre}: banco {p.banco}, programa {p.programa}")
        for zp, subs in sf.zonas(p):
            print(f"  zona de preset: {zp.instrumento or '(global)'} teclas {zp.teclas} vel {zp.velocidades} "
                  f"{zp.generadores} mods {zp.moduladores}")
            for z in subs:
                print(f"    teclas {z.teclas[0]:3d}-{z.teclas[1]:3d} vel {z.velocidades[0]:3d}-{z.velocidades[1]:3d} "
                      f"{ {k: v for k, v in z.generadores.items() if k != 'sampleID'} } mods {z.moduladores}")
        return 0
    for p in sorted(sf.presets, key=lambda x: (x.banco, x.programa)):
        if args.filtro and args.filtro.lower() not in p.nombre.lower():
            continue
        print(f"banco {p.banco:3d}  programa {p.programa:3d}  {p.nombre}")
    return 0


if __name__ == "__main__":
    if __package__ in (None, ""):
        sys.path.insert(0, str(RAIZ))
    sys.exit(main())

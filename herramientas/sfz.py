"""Cuerda solista con sfizz y Sonatina Symphonic Orchestra 4.0 en SFZ (variante «Notation»).

Lo que hace (docs/investigacion/interpretacion-y-sonido.md, secciones 8.2, 8.5 y 9):
- `perfil_para(grupo)`: qué SFZ toca cada instrumento. Violín → «Violin Solo 2 KS» (muestras por
  semitonos; las de sin vibrato, con el vibrato del intérprete por CC21); violonchelo → «Cello Solo
  KS» (su vibrato va grabado: sin CC21). Con keyswitches: una sola pasada por instrumento.
- `preparar(datos, perfil)`: adapta el MIDI de la pista a sfizz:
  - el keyswitch de cada nota, por cómo empieza: ligada (la anterior aún suena) o principio de
    ligadura → Legato; staccato → Spiccato (si es rápido y el SFZ lo tiene) o Staccato; acento →
    Marcato, con el CC1 que dosifica el golpe; pizz. (programa 45 de LilyPond) → Pizzicato; dobles
    cuerdas → Sustain (el legato es monofónico); el resto (détaché, portato, tenuto) → Sustain;
  - la articulación la da el intérprete en el CC102 (`interpretar.CC_ARTICULACION`); sin él (el
    MIDI crudo de LilyPond) se deduce de las duraciones;
  - fuera los cambios de programa y de banco, el CC91, el CC1 del vibrato de FluidSynth y, en el
    violonchelo, el CC21. Se quedan el CC11 (sfizz lo lleva a la amplitud, con la misma curva que
    FluidSynth), el pitch bend (portamento) y el CC21 (vibrato);
  - en las notas de más de 5 s, un cambio de arco: un hueco de 40 ms en el CC11;
  - el registro, igualado: un CC7 por nota con la corrección de su tecla (`sfz_calibracion.json`,
    de `calibrar`), para que suene como la misma nota en Sonatina SF2.
- `comando(...)`: `sfizz_render` a 48 kHz (un SFZ por proceso: un MIDI por instrumento).

Si falta sfizz o el SFZ, `perfil_para` devuelve None y la pista se queda en FluidSynth.
"""

from __future__ import annotations

import bisect
from dataclasses import dataclass, field
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in __import__("sys").path:   # python -I herramientas/<este>.py
    __import__("sys").path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas.soundfonts import CREDITOS  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SFIZZ = RAIZ / "tools" / "sfizz" / "sfizz_render.exe"
SSO = RAIZ / "tools" / "sso" / "Sonatina Symphonic Orchestra"
NOTATION = SSO / "Strings - Notation"

CREDITO_SFIZZ = CREDITOS["sfizz"]       # los textos, en soundfonts.CREDITOS
CREDITO_SSO = CREDITOS["sso-sfz"]

PROGRAMA_PIZZ = 45               # «pizzicato strings»: lo que pone \pizz de compositor.ly


CALIBRACION = Path(__file__).with_name("sfz_calibracion.json")
CC7_BASE = 100                   # el valor por defecto de sfizz; la corrección por tecla, alrededor
CORRECCION_MAX_DB = 4.0          # con la curva (cc/127)², 100 → 127 son +4,2 dB


@dataclass
class PerfilSfz:
    clave: str
    nombre: str
    sfz: Path
    muestras: list[Path]                     # carpetas que tienen que existir
    ks: dict[str, int]                       # articulación → nota del keyswitch (SFZ: c4 = 60)
    cc21: bool = False                       # muestras sin vibrato: el vibrato lo pone el CC21
    marcato_cc1: int = 80                    # golpe del marcato (Notation: CC1; el SFZ trae 16)
    spiccato_ioi_s: float = 0.3              # staccato con la siguiente a menos de esto → spiccato
    ganancia_db: float = 0.0                 # si no hay calibración: nivel frente a Sonatina SF2
    eq: str = ""                             # ecualización extra de la pista (ffmpeg)
    notas_validas: tuple[int, int] = (0, 127)
    # El valle de la transición de legato (el fundido del propio SFZ, sección 10 del informe): la
    # nota ligada entra con un CC7 que lo rellena, (segundos desde el ataque, dB). Para tener margen,
    # el CC7 de la pista baja a `cc7_base` y la mezcla devuelve la diferencia (`ganancia`).
    cc7_base: int = 100
    valle_legato: tuple[tuple[float, float], ...] = ()
    extra_corrida: tuple[tuple[float, float], ...] = ()   # (IOI en s, dB de más) en las corridas ligadas

    def _calibracion(self) -> dict:
        import json
        try:
            return json.loads(CALIBRACION.read_text(encoding="utf-8")).get(self.clave, {})
        except (OSError, ValueError):
            return {}

    def ganancia(self) -> float:
        """dB de la pista para que suene como Sonatina SF2 a igual velocidad (mediana del registro),
        más lo que baja el CC7 de base (`cc7_base`, curva (cc/127)²)."""
        import math
        return float(self._calibracion().get("ganancia_db", self.ganancia_db)) + 40 * math.log10(CC7_BASE / self.cc7_base)

    def correccion(self) -> dict[int, float]:
        """dB por tecla, medidos con `calibrar`: lo que le falta a cada nota del SFZ para sonar como en
        Sonatina SF2, menos la mediana (que va en `ganancia_db`), acotado a ±CORRECCION_MAX_DB."""
        datos = self._calibracion()
        return {int(k): max(-CORRECCION_MAX_DB, min(CORRECCION_MAX_DB, float(v)))
                for k, v in datos.get("por_tecla", {}).items()}

    def disponible(self) -> bool:
        return SFIZZ.exists() and self.sfz.exists() and all(
            m.is_dir() and any(m.iterdir()) for m in self.muestras)


# Valle del legato del violín 2 sin vibrato, medido con sfizz (notas ligadas de 1 s, velocidad 85,
# 15 transiciones): −2,2 dB a los 40 ms, −6,3 a los 120 y −0,9 a los 400 (mediana). Es el fundido
# entre la nota que se apaga (off_by, off_time = 1 s) y la ligada (ampeg_attack = 0,2 s, offset).
# El violonchelo no tiene valle en la mediana (sube 2–4 dB): sin compensar.
VALLE_VIOLIN = ((0.0, 0.0), (0.03, 2.0), (0.06, 5.0), (0.09, 7.6), (0.13, 6.7), (0.17, 5.6), (0.21, 3.4),
                (0.25, 3.2), (0.29, 2.9), (0.33, 1.9), (0.37, 1.7), (0.41, 0.4), (0.47, 0.0))

# Las corridas ligadas rápidas, sin compensar, quedan 11,6 dB (notas de 0,12 s) y 5,9 dB (0,25 s) por debajo
# de una nota larga; con el valle relleno, 7,3 y 1,3. El extra fijo por nota, según el intervalo hasta la siguiente.
EXTRA_CORRIDA_VIOLIN = ((0.10, 4.5), (0.12, 4.5), (0.25, 1.2), (0.40, 0.0))


def _interpolar(tabla: tuple[tuple[float, float], ...], x: float) -> float:
    if not tabla:
        return 0.0
    if x <= tabla[0][0]:
        return tabla[0][1]
    for (x0, y0), (x1, y1) in zip(tabla, tabla[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return tabla[-1][1]


# Keyswitches leídos de los SFZ (sw_last): Violin Solo 2 KS.sfz va de c2 a b2; Cello Solo KS.sfz, de g6 a d7.
# El nivel (mediana del registro) y la corrección por tecla salen de sfz_calibracion.json, que escribe
# `python -I herramientas/sfz.py --calibrar --escribir` (14-12-2026; resultados en el informe, 9.2).
VIOLIN = PerfilSfz(
    "violin", "violín (Sonatina 4.0, Violin Solo 2 KS, sin vibrato + CC21)",
    NOTATION / "Violin Solo 2 KS.sfz",
    [SSO / "Samples" / "Violin 2", SSO / "Samples-looped" / "Violin 2"],
    {"sustain": 37, "legato": 39, "marcato": 41, "spiccato": 42, "pizz": 43, "staccato": 45},
    cc21=True, notas_validas=(55, 96), cc7_base=72, valle_legato=VALLE_VIOLIN, extra_corrida=EXTRA_CORRIDA_VIOLIN)
CELLO = PerfilSfz(
    "cello", "violonchelo (Sonatina 4.0, Cello Solo KS)",
    NOTATION / "Cello Solo KS.sfz",
    [SSO / "Samples" / "Cello", SSO / "Samples-looped" / "Cello"],
    {"sustain": 91, "legato": 92, "marcato": 93, "staccato": 95, "pizz": 96},
    cc21=False, notas_validas=(36, 84))
PERFILES = {40: VIOLIN, 42: CELLO}           # programa General MIDI → perfil


def perfil_para(programas: set[int]) -> PerfilSfz | None:
    """El perfil SFZ de un grupo de pistas (por su programa de arco), si sfizz y el SFZ están."""
    for prog in sorted(programas):
        p = PERFILES.get(prog)
        if p is not None:
            return p if p.disponible() else None
    return None


@dataclass
class PreparacionSfz:
    datos: bytes
    articulaciones: dict[str, int] = field(default_factory=dict)
    keyswitches: int = 0
    cambios_arco: int = 0
    quitados: int = 0
    valles: int = 0                           # transiciones de legato con el valle relleno (CC7)

    def texto(self) -> str:
        arts = ", ".join(f"{k} {v}" for k, v in sorted(self.articulaciones.items(), key=lambda x: -x[1]))
        return (f"articulaciones: {arts}; keyswitches: {self.keyswitches}; cambios de arco: {self.cambios_arco}"
                + (f"; valles de legato rellenos: {self.valles}" if self.valles else ""))


ARCO_MAX_S = 5.0


def preparar(datos: bytes, perfil: PerfilSfz) -> PreparacionSfz:
    import sys
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas.interpretar import (ACENTO_BIT, CC_ARTICULACION, CODIGO_ARTICULACION, EventoMidi, MapaTempo,
                                          leer_midi, midi_a_bytes)
    nombres = {v: k for k, v in CODIGO_ARTICULACION.items()}
    midi = leer_midi(datos)
    mapa = MapaTempo.de_midi(midi)
    res = PreparacionSfz(b"")
    seg = mapa.segundos
    margen = max(1, round(midi.division / 512))     # 1 tick a 1536 por negra (≈ 0,3 ms)
    for pista in midi.pistas:
        evs = sorted(enumerate(pista), key=lambda x: (x[1].tick, x[0]))
        if not any(e.es_nota_on for _, e in evs):
            continue
        # Notas (FIFO por canal y tecla), con su marca de articulación y el estado de pizz.
        notas = []                                   # [on, off, tecla, vel, código, pizz, índice del on]
        abiertas: dict[tuple[int, int], list[list]] = {}
        marcas: dict[int, list[int]] = {}
        pizz = False
        for k, (_, e) in enumerate(evs):
            if not e.es_canal:
                continue
            if e.tipo == 0xC0:
                pizz = e.datos[1] == PROGRAMA_PIZZ
            elif e.tipo == 0xB0 and e.datos[1] == CC_ARTICULACION:
                marcas.setdefault(e.canal, []).append(e.datos[2])
            elif e.es_nota_on:
                codigo = marcas[e.canal].pop(0) if marcas.get(e.canal) else None
                n = [e.tick, None, e.datos[1], e.datos[2], codigo, pizz, k]
                notas.append(n)
                abiertas.setdefault((e.canal, e.datos[1]), []).append(n)
            elif e.es_nota_off:
                lista = abiertas.get((e.canal, e.datos[1]))
                if lista:
                    lista.pop(0)[1] = e.tick
        fin_pista = max(e.tick for _, e in evs)
        for n in notas:
            if n[1] is None:
                n[1] = fin_pista
        notas.sort(key=lambda n: (n[0], n[2]))
        # Articulación de cada nota.
        articulacion: dict[int, str] = {}
        entra_ligada: dict[int, bool] = {}
        siguiente_on: dict[int, int | None] = {}
        for i, n in enumerate(notas):
            on, off, tecla, vel, codigo, es_pizz, k = n
            t_on = seg(on)
            acorde = any(abs(seg(m[0]) - t_on) < 0.015 for m in notas[max(0, i - 4):i] + notas[i + 1:i + 5])
            ligada = any(m[0] < on - margen and m[1] > on for m in notas[max(0, i - 4):i])
            siguiente = next((m[0] for m in notas[i + 1:] if m[0] > on + margen), None)
            ioi = seg(siguiente) - t_on if siguiente is not None else 9.9
            dur = seg(off) - t_on
            nombre = nombres.get(codigo & ~ACENTO_BIT) if codigo is not None else None
            if nombre is None:                       # sin marca: deducir (MIDI crudo de LilyPond)
                nombre = "staccato" if dur < 0.25 and dur <= 0.6 * ioi else ("legato" if ligada else "normal")
            acento = codigo is not None and bool(codigo & ACENTO_BIT)
            if es_pizz:
                art = "pizz"
            elif acorde:
                art = "sustain"
            elif ligada or nombre == "legato":
                art = "legato"
            elif nombre in ("staccato", "staccatissimo"):
                art = "spiccato" if "spiccato" in perfil.ks and ioi <= perfil.spiccato_ioi_s else "staccato"
            elif acento:
                art = "marcato"
            else:
                art = "sustain"
            articulacion[k] = art
            entra_ligada[k] = ligada
            siguiente_on[k] = siguiente
            res.articulaciones[art] = res.articulaciones.get(art, 0) + 1
        # Reescribir la pista.
        nuevos: list[tuple[int, int, int, bytes]] = []
        orden = 0

        def poner(tick: int, prio: int, d: bytes) -> None:
            nonlocal orden
            nuevos.append((max(0, tick), prio, orden, d))
            orden += 1

        actual = None
        cc11 = 112
        corr = perfil.correccion()
        cc7_actual = None
        por_tick: dict[int, list[int]] = {}
        for n in notas:
            por_tick.setdefault(n[0], []).append(n[2])
        for k, (_, e) in enumerate(evs):
            if not e.es_canal:
                poner(e.tick, 0, e.datos)
                continue
            if e.tipo == 0xC0 or (e.tipo == 0xB0 and e.datos[1] in (0, 32, 91, 93, 1, 7, CC_ARTICULACION, 98, 99, 6, 38)) \
                    or (e.tipo == 0xB0 and e.datos[1] == 21 and not perfil.cc21):
                res.quitados += e.tipo == 0xB0 and e.datos[1] not in (CC_ARTICULACION,)
                continue
            if e.tipo == 0xB0 and e.datos[1] == 11:
                cc11 = e.datos[2]
            if e.es_nota_on and k in articulacion:
                art = articulacion[k]
                c = e.canal
                if art != actual:                    # keyswitch: pulsado y soltado antes de la nota
                    poner(e.tick - 2 * margen, 1, bytes([0x90 | c, perfil.ks[art], 100]))
                    poner(e.tick - margen, 1, bytes([0x80 | c, perfil.ks[art], 0]))
                    actual = art
                    res.keyswitches += 1
                if art == "marcato":
                    poner(e.tick - margen, 1, bytes([0xB0 | c, 1, perfil.marcato_cc1]))
                base7 = perfil.cc7_base
                if (corr or base7 != CC7_BASE) and art != "pizz":     # igualar el registro: CC7 por tecla
                    teclas = por_tick.get(e.tick, [e.datos[1]])
                    g = sum(corr.get(t, 0.0) for t in teclas) / len(teclas)
                    v = max(1, min(127, round(base7 * 10 ** (g / 40))))
                    if v != cc7_actual:
                        poner(e.tick - margen, 1, bytes([0xB0 | c, 7, v]))
                        cc7_actual = v
                    # El valle de la transición de legato, relleno con el CC7 (hasta la nota siguiente).
                    if art == "legato" and entra_ligada.get(k) and perfil.valle_legato:
                        t_on = seg(e.tick)
                        tope = siguiente_on.get(k)
                        ioi = seg(tope) - t_on if tope is not None else 9.9
                        tope = tope - 2 * margen if tope is not None else None
                        # En las corridas ligadas la nota no llega a salir del valle: un extra fijo.
                        extra = _interpolar(perfil.extra_corrida, ioi)
                        if extra > 0:
                            w = max(1, min(127, round(v * 10 ** (extra / 40))))
                            poner(e.tick, 1, bytes([0xB0 | c, 7, w]))
                            cc7_actual = w
                        for dt, db in perfil.valle_legato[1:]:
                            tk = round(mapa.tick_de(t_on + dt))
                            if tope is not None and tk >= tope:
                                break
                            w = max(1, min(127, round(v * 10 ** ((db + extra) / 40))))
                            if w != cc7_actual:
                                poner(tk, 1, bytes([0xB0 | c, 7, w]))
                                cc7_actual = w
                        res.valles += 1
                elif art == "pizz" and cc7_actual not in (None, CC7_BASE):
                    poner(e.tick - margen, 1, bytes([0xB0 | c, 7, CC7_BASE]))
                    cc7_actual = CC7_BASE
                poner(e.tick, 3, e.datos)
                # Cambio de arco en las notas muy largas: un hueco de 40 ms en el CC11.
                n = next(x for x in notas if x[6] == k)
                t0, t1 = seg(n[0]), seg(n[1])
                if t1 - t0 > ARCO_MAX_S and art in ("sustain", "legato", "marcato"):
                    partes = int((t1 - t0) // (ARCO_MAX_S - 0.5))
                    for j in range(1, partes + 1):
                        t = t0 + j * (t1 - t0) / (partes + 1)
                        a, b = round(mapa.tick_de(t - 0.02)), round(mapa.tick_de(t + 0.02))
                        poner(a, 2, bytes([0xB0 | c, 11, max(1, cc11 - 28)]))
                        poner(b, 2, bytes([0xB0 | c, 11, cc11]))
                        res.cambios_arco += 1
                continue
            poner(e.tick, 2 if e.es_nota_off else 1, e.datos)
        nuevos.sort(key=lambda x: (x[0], x[1], x[2]))
        pista[:] = [EventoMidi(t, d) for t, _, _, d in nuevos]
    res.datos = midi_a_bytes(midi)
    return res


def partir_portamentos(datos: bytes, dummy_ms: float = 60.0) -> list[bytes]:
    """El pitch bend es de todo el instrumento en sfizz: en un portamento, la nota que se apaga
    (off_by, 1 s) también se desafinaba. Aquí la línea se reparte en dos voces que se alternan en
    cada portamento: la nota de llegada y lo que la sigue pasan a la otra voz, con su pitch bend; la
    nota de salida se queda en la suya, sin bend, y se apaga con su release. Para que la llegada
    entre ligada (trigger=legato), la voz nueva lleva una nota muda (velocidad 1, marca de legato)
    que empieza `dummy_ms` antes y acaba justo después. Cada voz se renderiza con su sfizz y se
    suman. Devuelve [datos] si no hay portamentos (o más de una pista con notas)."""
    import sys
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas.interpretar import CC_ARTICULACION, CODIGO_ARTICULACION, EventoMidi, MapaTempo, leer_midi, midi_a_bytes
    midi = leer_midi(datos)
    con_notas = [i for i, p in enumerate(midi.pistas) if any(e.es_nota_on for e in p)]
    if len(con_notas) != 1:
        return [datos]
    ip = con_notas[0]
    evs = sorted(enumerate(midi.pistas[ip]), key=lambda x: (x[1].tick, x[0]))
    evs = [e for _, e in evs if e.datos != bytes([0xFF, 0x2F])]
    # Portamentos: tramos de pitch bend ≠ 8192 que vuelven a 8192; la nota de llegada es la que
    # empieza dentro del tramo.
    ons = [e for e in evs if e.es_nota_on]
    llegadas: list[tuple[int, int, int]] = []           # (tick de la llegada, inicio del bend, fin del bend)
    inicio = None
    for e in evs:
        if e.es_canal and e.tipo == 0xE0:
            v = e.datos[1] | (e.datos[2] << 7)
            if v != 8192 and inicio is None:
                inicio = e.tick
            elif v == 8192 and inicio is not None:
                m = next((x for x in ons if inicio <= x.tick <= e.tick), None)
                if m is not None:
                    llegadas.append((m.tick, inicio, e.tick))
                inicio = None
    if not llegadas:
        return [datos]
    t_llegadas = [x[0] for x in llegadas]
    mapa = MapaTempo.de_midi(midi)

    def voz(tick: int) -> int:
        return bisect.bisect_right(t_llegadas, tick) % 2

    def tramo_bend(tick: int) -> int | None:
        for k, (_, a, b) in enumerate(llegadas):
            if a <= tick <= b:
                return k
        return None

    pistas: list[list] = [[], []]
    pendientes: list = []                               # marcas CC102 hasta su nota
    abiertas: dict[tuple[int, int], list[int]] = {}
    for e in evs:
        if not e.es_canal:
            pistas[0].append(e)
            pistas[1].append(e)
        elif e.tipo == 0xB0 and e.datos[1] == CC_ARTICULACION:
            pendientes.append(e)
        elif e.es_nota_on:
            v = voz(e.tick)
            pistas[v] += pendientes + [e]
            pendientes = []
            abiertas.setdefault((e.canal, e.datos[1]), []).append(v)
        elif e.es_nota_off:
            lista = abiertas.get((e.canal, e.datos[1]))
            v = lista.pop(0) if lista else voz(e.tick)
            pistas[v].append(e)
        elif e.tipo == 0xE0:
            k = tramo_bend(e.tick)
            v = voz(llegadas[k][0]) if k is not None else voz(e.tick)
            pistas[v].append(e)
        else:                                             # CC11, CC21, programa…: a las dos voces
            pistas[0].append(e)
            pistas[1].append(e)
    # La nota muda que deja entrar ligada la llegada.
    for t, _, _ in llegadas:
        v = voz(t)
        canal = next(e.canal for e in ons if e.tick == t)
        a = max(0, round(mapa.tick_de(max(0.0, mapa.segundos(t) - dummy_ms / 1000))))
        b = t + max(2, midi.division // 256)
        pistas[v] += [EventoMidi(a, bytes([0xB0 | canal, CC_ARTICULACION, CODIGO_ARTICULACION["legato"]])),
                      EventoMidi(a, bytes([0x90 | canal, 1, 1])), EventoMidi(b, bytes([0x80 | canal, 1, 0]))]
    res = []
    for pista in pistas:
        pista.sort(key=lambda e: e.tick)                 # estable: respeta el orden dado
        copia = [list(p) for p in midi.pistas]
        copia[ip] = pista
        res.append(midi_a_bytes(type(midi)(midi.formato, midi.division, copia)))
    return res


def comando(perfil: PerfilSfz, midi: Path, wav: Path, frecuencia: int = 48000) -> list[str]:
    return [str(SFIZZ), "--sfz", str(perfil.sfz), "--midi", str(midi), "--wav", str(wav),
            "-s", str(frecuencia), "-p", "128", "-q", "2"]


# --------------------------------------------------------------------------- calibración

def calibrar(programa: int, perfil: PerfilSfz, velocidades=(50, 80, 110), paso: int = 1,
             corregir: bool = True) -> dict:
    """Nivel del SFZ frente a FluidSynth con Sonatina SF2 (la cadena con la que se calibró el
    equilibrio del intérprete, sección 6.5): notas de 2 s en todo el registro, a varias
    velocidades, la misma tecla por los dos motores. Sonoridad K (BS.1770) de 0,3 a 1,8 s de cada
    nota. Devuelve la diferencia SF2 − SFZ (mediana y por velocidad): es la `ganancia_db` del perfil.
    También el brillo (energía por encima de 2 kHz) del p y del f."""
    import statistics
    import subprocess
    import sys
    import tempfile

    import numpy as np
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas.compilar import _cmd_fluidsynth
    from herramientas.interpretar import EventoMidi, Midi, midi_a_bytes
    from herramientas.medir_sonido import decodificar, ponderar_k
    from herramientas.soundfonts import GENERALUSER, Pila, pila_sonido, preparar_midi
    q = 480                                          # negra = 60: 480 ticks = 1 s
    lo, hi = perfil.notas_validas
    teclas = list(range(lo, hi + 1, paso))
    notas = [(t, v) for v in velocidades for t in teclas]
    pista = [EventoMidi(0, bytes([0xC0, programa]))]
    for k, (t, v) in enumerate(notas):
        pista += [EventoMidi((1 + 3 * k) * q, bytes([0x90, t, v])), EventoMidi((3 + 3 * k) * q, bytes([0x80, t, 0]))]
    datos = midi_a_bytes(Midi(1, q, [[EventoMidi(0, b"\xff\x51" + (1000000).to_bytes(3, "big"))], pista]))
    pila = pila_sonido()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "fs.mid").write_bytes(preparar_midi(datos, pila, sin_reverb=True).datos)
        sub = Pila([GENERALUSER] + [f for f in pila.fuentes[1:] if programa in pila.mapa and f == pila.mapa[programa].sf2],
                   pila.mapa)
        subprocess.run(_cmd_fluidsynth(sub, tmp / "fs.mid", tmp / "fs.wav", tmp / "o.txt", 48000, True),
                       capture_output=True, check=True)
        if not corregir:                             # medir el SFZ tal cual, sin la tabla
            from dataclasses import replace
            perfil = replace(perfil, clave="")
        (tmp / "sfz.mid").write_bytes(preparar(datos, perfil).datos)
        subprocess.run(comando(perfil, tmp / "sfz.mid", tmp / "sfz.wav"), capture_output=True, check=True)
        a, b = decodificar(tmp / "fs.wav"), decodificar(tmp / "sfz.wav")
    sr = 48000
    ka, kb = ponderar_k(a.astype(np.float64)), ponderar_k(b.astype(np.float64))

    def nivel(x, k):
        s = x[int((1 + 3 * k + 0.3) * sr):int((1 + 3 * k + 1.8) * sr)]
        return 10 * np.log10(max(1e-12, float((s ** 2).sum(axis=1).mean())))

    def brillo(x, k):
        s = x[int((1 + 3 * k + 0.3) * sr):int((1 + 3 * k + 1.8) * sr)].mean(axis=1)
        e = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
        f = np.fft.rfftfreq(len(s), 1 / sr)
        return 10 * np.log10(e[f > 2000].sum() / max(1e-12, e[f > 100].sum()))

    dif = {v: [] for v in velocidades}
    por_tecla: dict[int, list[float]] = {}
    br = {("sf2", v): [] for v in velocidades} | {("sfz", v): [] for v in velocidades}
    for k, (t, v) in enumerate(notas):
        dif[v].append(nivel(ka, k) - nivel(kb, k))
        por_tecla.setdefault(t, []).append(nivel(ka, k) - nivel(kb, k))
        br[("sf2", v)].append(brillo(a, k))
        br[("sfz", v)].append(brillo(b, k))
    todas = [d for x in dif.values() for d in x]
    return {"ganancia_db": round(float(statistics.median(todas)), 1),
            "por_velocidad": {v: round(statistics.median(x), 1) for v, x in dif.items()},
            "por_tecla": {t: round(statistics.median(x), 1) for t, x in por_tecla.items()},
            "brillo_2k_db": {f"{m} v{v}": round(statistics.median(x), 1) for (m, v), x in br.items()}}


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--calibrar" in sys.argv:
        # Sin la tabla: la diferencia de cada tecla con Sonatina SF2. Con --escribir, la guarda.
        import json
        tabla = {}
        for prog, perfil in PERFILES.items():
            if not perfil.disponible():
                continue
            r = calibrar(prog, perfil, corregir=False)
            print(f"{perfil.nombre}, sin corregir: {r}")
            tabla[perfil.clave] = {"ganancia_db": r["ganancia_db"],
                                   "por_tecla": {str(t): round(d - r["ganancia_db"], 1) for t, d in r["por_tecla"].items()}}
        if "--escribir" in sys.argv:
            CALIBRACION.write_text(json.dumps(tabla, indent=1), encoding="utf-8")
            print(f"escrita {CALIBRACION}")
        for prog, perfil in PERFILES.items():
            if perfil.disponible() and perfil.correccion():
                print(f"{perfil.nombre}, corregido: {calibrar(prog, perfil)}")

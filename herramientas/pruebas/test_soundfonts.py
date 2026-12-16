"""Pruebas de la pila de sonido (herramientas/soundfonts.py), sin necesitar los SF2.

    python -m herramientas.pruebas.test_soundfonts
"""

from __future__ import annotations

import sys
from pathlib import Path

from herramientas.interpretar import EventoMidi, MapaTempo, Midi, contar_colgadas, leer_midi, midi_a_bytes
from herramientas.soundfonts import (
    INICIO_MAX, SALAMANDER, SONATINA, Destino, Perfil, Pila, _curva, pila_sonido, preparar_midi,
)

Q = 480                                   # negra = 60: 1 tick = 1/480 s


def _midi() -> bytes:
    tempo = [EventoMidi(0, b"\xff\x51" + (1000000).to_bytes(3, "big"))]
    violin = [EventoMidi(0, bytes([0xC0, 40])), EventoMidi(0, bytes([0xB0, 1, 30]))]
    for ini, dur, h in ((0, Q // 3, 69), (Q, 2 * Q, 72), (4 * Q, 9 * Q, 76)):   # corta, media, 9 s
        violin += [EventoMidi(ini, bytes([0x90, h, 90])), EventoMidi(ini + dur, bytes([0x80, h, 0]))]
    piano = [EventoMidi(0, bytes([0xC1, 0]))]
    for v in (60, 100, 127):
        piano += [EventoMidi(v * 10, bytes([0x91, 60, v])), EventoMidi(v * 10 + Q, bytes([0x81, 60, 0]))]
    viola = [EventoMidi(0, bytes([0xC2, 41])), EventoMidi(0, bytes([0x92, 60, 80])), EventoMidi(Q, bytes([0x82, 60, 0]))]
    return midi_a_bytes(Midi(1, Q, [tempo, violin, piano, viola]))


def _pila() -> Pila:
    violin = Perfil(reverb=110, sin_cc1=True, cambio_arco=True, inicio_corto=True)
    piano = Perfil(reverb=96, curva=((0, 0), (80, 80), (127, 108)))
    return Pila([Path("GeneralUser-GS.sf2"), SALAMANDER, SONATINA], {
        0: Destino(SALAMANDER, 0, 0, "Instrument", piano),
        40: Destino(SONATINA, 0, 12, "Violin Solo", violin, {76: 4.0, 69: 4.0, 72: 4.0}),
    })


def prueba_preparar() -> list[str]:
    fallos = []
    prep = preparar_midi(_midi(), _pila())
    m = leer_midi(prep.datos)
    mapa = MapaTempo.de_midi(m)
    vl, pn, va = m.pistas[1], m.pistas[2], m.pistas[3]
    cc = lambda evs, n: [e.datos[2] for e in evs if e.es_canal and e.tipo == 0xB0 and e.datos[1] == n]
    if cc(vl, 0)[:1] != [90] or [e.datos[1] for e in vl if e.tipo == 0xC0] != [12]:
        fallos.append("violín: no apunta al banco 90, preset 12")
    if cc(pn, 0)[:1] != [80] or [e.datos[1] for e in pn if e.tipo == 0xC0] != [0]:
        fallos.append("piano: no apunta al banco 80, preset 0")
    if cc(va, 0)[:1] != [0] or [e.datos[1] for e in va if e.tipo == 0xC0] != [41]:
        fallos.append("viola (sin destino): debería quedarse en GeneralUser, banco 0, programa 41")
    if cc(vl, 1):
        fallos.append("violín: el CC1 debería haberse quitado")
    if cc(vl, 91)[:1] != [110]:
        fallos.append("violín: falta el CC91 del perfil")
    vels = [e.datos[2] for e in pn if e.es_nota_on]
    if vels != [60, 92, 108]:                   # 100 → 80 + 28·20/47
        fallos.append(f"piano: curva de velocidad inesperada {vels}")
    ons = [(round(mapa.segundos(e.tick), 2), e.datos[1]) for e in vl if e.es_nota_on]
    if [h for _, h in ons] != [69, 72, 76, 76, 76]:
        fallos.append(f"violín: la nota de 9 s debería partirse en 3 arcos: {ons}")
    elif abs(ons[3][0] - 7.0) > 0.01 or abs(ons[4][0] - 10.0) > 0.01:
        fallos.append(f"violín: arcos desiguales {ons}")
    # NRPN de inicio: la corta, al máximo; la de 2 s y los arcos, desde el principio.
    inicios, sel, msb = [], None, 0
    for e in vl:
        if e.es_canal and e.tipo == 0xB0:
            if e.datos[1] == 98:
                sel = e.datos[2]
            elif e.datos[1] == 6:
                msb = e.datos[2]
            elif e.datos[1] == 38 and sel == 0:
                inicios.append((e.tick, (msb << 7 | e.datos[2]) - 8192))
        elif e.es_nota_on:
            ultimo = [v for t, v in inicios if t == e.tick]
            if e.tick == 0 and ultimo[-1:] != [INICIO_MAX]:
                fallos.append(f"violín: la nota corta no adelanta el inicio ({ultimo})")
            if e.tick > 0 and ultimo[-1:] != [0]:
                fallos.append(f"violín: la nota de {e.tick / Q:.0f} s no debería adelantar el inicio ({ultimo})")
    if contar_colgadas(m):
        fallos.append(f"{contar_colgadas(m)} notas colgadas")
    if prep.partidas != 1 or prep.cc1_quitados != 1 or prep.adelantadas != 1:
        fallos.append(f"recuento inesperado: {prep.texto()}")
    return fallos


def prueba_sin_sf2() -> list[str]:
    falsos = {40: (Path("tools/soundfonts/no-existe.sf2"), "Violin Solo", Perfil())}
    pila = pila_sonido(falsos)
    fallos = []
    if pila.mapa or len(pila.fuentes) != 1 or not pila.avisos:
        fallos.append("sin el SF2, el violín debería quedarse en GeneralUser con un aviso")
    if pila.frecuencia != 44100:
        fallos.append("sin el Salamander, 44,1 kHz")
    return fallos


def prueba_curva() -> list[str]:
    puntos = ((0, 0), (80, 80), (127, 108))
    if [_curva(puntos, v) for v in (1, 40, 80, 104, 127)] != [1, 40, 80, 94, 108]:
        return [f"curva: {[_curva(puntos, v) for v in (1, 40, 80, 104, 127)]}"]
    return []


def main() -> int:
    fallos = 0
    for prueba in (prueba_preparar, prueba_sin_sf2, prueba_curva):
        f = prueba()
        print(f"   {prueba.__name__}: {'ok' if not f else '; '.join(f)}")
        fallos += bool(f)
    print("OK: todas las pruebas de la pila de sonido pasan" if not fallos else f"FALLAN {fallos} pruebas")
    return 1 if fallos else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())

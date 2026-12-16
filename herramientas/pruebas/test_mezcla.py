"""Pruebas de la sala y la mezcla (herramientas/mezcla.py y la ruta de compilar.py).

    python -m herramientas.pruebas.test_mezcla

Las de grafo, pistas y escenario no necesitan nada descargado. La de audio usa ffmpeg y, si existe,
la respuesta al impulso preparada (tools/ir/); si no, se salta.
"""

from __future__ import annotations

import math
import shutil
import struct
import sys
import tempfile
from pathlib import Path

from herramientas import compilar, mezcla
from herramientas.interpretar import EventoMidi, Midi, leer_midi, midi_a_bytes
from herramientas.soundfonts import SONATINA, Destino, Perfil, Pila, preparar_midi

Q = 480


def _midi() -> bytes:
    tempo = [EventoMidi(0, b"\xff\x51" + (1000000).to_bytes(3, "big")), EventoMidi(0, b"\xff\x03obra")]
    violin = [EventoMidi(0, b"\xff\x03violin"), EventoMidi(0, bytes([0xC0, 40])), EventoMidi(0, bytes([0xB0, 91, 40])),
              EventoMidi(0, bytes([0x90, 69, 80])), EventoMidi(Q, bytes([0x80, 69, 0]))]
    der = [EventoMidi(0, b"\xff\x03piano-der"), EventoMidi(0, bytes([0xC1, 0])),
           EventoMidi(0, bytes([0x91, 72, 70])), EventoMidi(Q, bytes([0x81, 72, 0]))]
    izq = [EventoMidi(0, b"\xff\x03piano-izq"), EventoMidi(0, bytes([0xC2, 0])),
           EventoMidi(0, bytes([0x92, 48, 70])), EventoMidi(2 * Q, bytes([0x82, 48, 0]))]
    return midi_a_bytes(Midi(1, Q, [tempo, violin, der, izq]))


def prueba_separar() -> list[str]:
    fallos = []
    grupos = mezcla.separar_pistas(_midi())
    claves = [g.clave for g in grupos]
    if claves != ["violin", "piano"]:
        return [f"grupos inesperados: {claves}"]
    for g in grupos:
        m = leer_midi(g.datos)
        if len(m.pistas) != 4:
            fallos.append(f"{g.clave}: debería conservar las 4 pistas (con sus metas)")
        if not any(e.tipo_meta == 0x51 for e in m.pistas[0]):
            fallos.append(f"{g.clave}: ha perdido el tempo")
        con_notas = [i for i, p in enumerate(m.pistas) if any(e.es_nota_on for e in p)]
        if con_notas != g.pistas:
            fallos.append(f"{g.clave}: notas en las pistas {con_notas}, se esperaban {g.pistas}")
    if grupos[1].pistas != [2, 3] or grupos[1].programas != {0}:
        fallos.append("el piano debería juntar sus dos pentagramas")
    return fallos


def prueba_escenario() -> list[str]:
    fallos = []
    # Panorama −0,2 y anchura 0,5: los coeficientes de la sección 8.4 (0,858, 0,286, 0,208, 0,624).
    pan = mezcla._pan_ancho(-0.2, 0.5)
    if pan != "pan=stereo|c0=0.8581*c0+0.2860*c1|c1=0.2078*c0+0.6234*c1":
        fallos.append(f"pan del violín: {pan}")
    if mezcla._pan_ancho(0.0, 1.0) != "pan=stereo|c0=1.0000*c0+0.0000*c1|c1=0.0000*c0+1.0000*c1":
        fallos.append("en el centro y con anchura 1, el pan debería ser la identidad")
    grupos = mezcla.separar_pistas(_midi())
    pu = mezcla.puestos_para(grupos)
    if not (pu["violin"].pan < 0 < pu["piano"].pan):
        fallos.append("el violín, a la izquierda; el piano, a la derecha")
    if not (pu["piano"].envio_db > pu["violin"].envio_db and pu["piano"].predelay_ms < pu["violin"].predelay_ms):
        fallos.append("el piano, más lejos: más envío y menos predelay")
    if mezcla.puesto_de("violonchelo", "cuerda") is not mezcla.PUESTOS["cello"]:
        fallos.append("«violonchelo» no es un violín")
    dos = [mezcla.Grupo("violin", "cuerda", "violin", [1], {40}), mezcla.Grupo("violin-2", "cuerda", "violin", [2], {40})]
    p2 = mezcla.puestos_para(dos)
    if abs(p2["violin-2"].pan - p2["violin"].pan - 0.25) > 1e-9:
        fallos.append("dos violines deberían separarse 0,25")
    perfil = [min(1.0, k / 400) for k in range(3000)]
    if not mezcla.c80_de(-10, 20, perfil) > mezcla.c80_de(-4, 20, perfil):
        fallos.append("C80: más envío debería dar menos claridad")
    return fallos


def prueba_grafo() -> list[str]:
    fallos = []
    pistas = [mezcla.PistaMezcla(Path("v.wav"), "violin", mezcla.PUESTOS["violin"]),
              mezcla.PistaMezcla(Path("p.wav"), "piano", mezcla.PUESTOS["piano"])]
    perfil = [min(1.0, k / 400) for k in range(3000)]
    grafo, info = mezcla.grafo_mezcla(pistas, perfil, sala_db=-2)
    for trozo in ("afir=gtype=none:irnorm=-1", "[2:a]", "amix=inputs=2:normalize=0", "amix=inputs=3:normalize=0",
                  "adelay=960S|960S", "adelay=480S|480S", "highpass=f=155"):
        if trozo not in grafo:
            fallos.append(f"falta «{trozo}» en el grafo")
    if grafo.count("afir") != 1:
        fallos.append("una sola convolución (bus de envío)")
    if [i["envio_db"] for i in info] != [-9.0, -6.0]:
        fallos.append(f"envíos con sala_db = −2: {[i['envio_db'] for i in info]}")
    if "atrim" in grafo:
        fallos.append("se recorta una pista sin adelanto")
    # El piano Salamander, adelantado: se le quitan sus 13 ms de silencio previo (624 muestras a 48 kHz).
    from dataclasses import replace
    pianos = [mezcla.PistaMezcla(Path("p.wav"), "piano",
                                 replace(mezcla.PUESTOS["piano"], adelanto_ms=mezcla.LATENCIA_SALAMANDER_MS))]
    grafo2, _ = mezcla.grafo_mezcla(pianos, perfil)
    muestras = round(mezcla.LATENCIA_SALAMANDER_MS * mezcla.FRECUENCIA / 1000)
    if f"atrim=start_sample={muestras},asetpts=PTS-STARTPTS" not in grafo2:
        fallos.append("el piano no se adelanta (atrim)")
    return fallos


def prueba_sin_reverb() -> list[str]:
    pila = Pila([Path("GeneralUser-GS.sf2"), SONATINA], {40: Destino(SONATINA, 0, 12, "Violin Solo", Perfil(reverb=110))})
    cc91 = lambda d: [e.datos[2] for p in leer_midi(d).pistas for e in p  # noqa: E731
                      if e.es_canal and e.tipo == 0xB0 and e.datos[1] == 91]
    fallos = []
    if set(cc91(preparar_midi(_midi(), pila).datos)) != {110, 40}:
        fallos.append(f"con reverberación: CC91 {cc91(preparar_midi(_midi(), pila).datos)}")
    if set(cc91(preparar_midi(_midi(), pila, sin_reverb=True).datos)) != {0}:
        fallos.append("sin reverberación, todo el CC91 a 0")
    return fallos


def prueba_recurso() -> list[str]:
    """Sin la respuesta al impulso, el render de siempre con un aviso; si la mezcla falla, igual."""
    fallos = []
    llamadas = []
    original = (mezcla.datos_ir, compilar._renderizar_fluidsynth, compilar._renderizar_sala)
    try:
        compilar._renderizar_fluidsynth = lambda *a, **k: (llamadas.append("fs") or (None, None, "", "resumen"))
        mezcla.datos_ir = lambda: None
        _, _, _, r = compilar._renderizar(Path("x.mid"), Path("x"), False)
        if llamadas != ["fs"] or "sin la respuesta al impulso" not in r:
            fallos.append(f"sin IR: {llamadas}, «{r}»")

        def falla(*a, **k):
            raise RuntimeError("prueba")
        compilar._renderizar_sala = falla
        _, _, _, r = compilar._renderizar(Path("x.mid"), Path("x"), False, sala=True)
        if "ha fallado" not in r:
            fallos.append(f"si la mezcla falla, debería avisar: «{r}»")
    finally:
        mezcla.datos_ir, compilar._renderizar_fluidsynth, compilar._renderizar_sala = original
    return fallos


def _seno(ruta: Path, f: float, amp: float, seg: float, sr: int = 48000) -> None:
    n = int(seg * sr)
    datos = b"".join(struct.pack("<hh", *(2 * [int(32767 * amp * math.sin(2 * math.pi * f * i / sr) *
                                                    min(1.0, i / 2000, (n - i) / 2000))])) for i in range(n))
    ruta.write_bytes(b"RIFF" + struct.pack("<I", 36 + len(datos)) + b"WAVEfmt " +
                     struct.pack("<IHHIIHH", 16, 1, 2, sr, sr * 4, 4, 16) + b"data" + struct.pack("<I", len(datos)) + datos)


def prueba_audio() -> list[str]:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg or mezcla.datos_ir() is None:
        print("      (sin ffmpeg o sin tools/ir/: se salta)")
        return []
    fallos = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        _seno(tmp / "violin.wav", 660, 0.3, 2.0)
        _seno(tmp / "piano.wav", 220, 0.6, 2.0)
        pistas = [mezcla.PistaMezcla(tmp / "violin.wav", "violin", mezcla.PUESTOS["violin"]),
                  mezcla.PistaMezcla(tmp / "piano.wav", "piano", mezcla.PUESTOS["piano"])]
        info = mezcla.mezclar(ffmpeg, pistas, tmp / "mezcla.wav")
        if not all(abs(i["igualacion_db"]) < 6 for i in info):
            fallos.append(f"igualación desmedida: {info}")
        # Cada pista, ya en la sala, con la sonoridad de su pista seca (±0,3 LU).
        for p, i in zip(pistas, info):
            mezcla.mezclar(ffmpeg, [p], tmp / "sola.wav")
            seca, sola = mezcla.medir(ffmpeg, p.wav)["lufs"], mezcla.medir(ffmpeg, tmp / "sola.wav")["lufs"]
            if abs(seca - sola) > 0.3:
                fallos.append(f"{p.nombre}: la sala cambia su sonoridad {seca:.1f} → {sola:.1f} LUFS")
        n = mezcla.normalizar(ffmpeg, tmp / "mezcla.wav", tmp / "final.wav")
        f = n["final"]
        if abs(f["lufs"] - mezcla.OBJETIVO_LUFS) > 0.5 or f["pico_dbtp"] > mezcla.PICO_MAX_DBTP + 0.2:
            fallos.append(f"entrega: {f}")
        dur = (tmp / "final.wav").stat().st_size / (48000 * 2 * 4)
        if not 4.0 < dur < 5.0:                         # 2 s + 2,5 s de cola
            fallos.append(f"duración de la mezcla: {dur:.2f} s (se esperaba la obra más la cola)")
    return fallos


def prueba_aplanar_tempo() -> list[str]:
    """compilar.aplanar_tempo: un solo tempo, cada nota en su segundo (±1/48000 s), sin perder eventos."""
    import random
    rnd = random.Random(3)
    tempo = [EventoMidi(0, bytes([0xFF, 0x03]) + b"obra")]
    notas = [EventoMidi(0, bytes([0xC0, 0]))]
    for k in range(300):
        tempo.append(EventoMidi(k * Q, bytes([0xFF, 0x51]) + rnd.randint(380000, 620000).to_bytes(3, "big")))
        notas += [EventoMidi(k * Q + 7, bytes([0x90, 60 + k % 12, 70])), EventoMidi(k * Q + 200, bytes([0x80, 60 + k % 12, 0]))]
    original = midi_a_bytes(Midi(1, Q, [tempo, notas]))
    plano = compilar.aplanar_tempo(original)

    def segundos(datos: bytes) -> list[float]:
        m = leer_midi(datos)
        cambios = sorted((e.tick, int.from_bytes(e.datos[2:5], "big")) for p in m.pistas for e in p
                         if e.datos[:2] == bytes([0xFF, 0x51]))
        out = []
        for p in m.pistas:
            for e in p:
                if e.datos[0] & 0xF0 == 0x90:
                    s, t0, us = 0.0, 0, 500000
                    for tt, u in cambios:
                        if tt > e.tick:
                            break
                        s += (tt - t0) * us / m.division / 1e6
                        t0, us = tt, u
                    out.append(s + (e.tick - t0) * us / m.division / 1e6)
        return out

    fallos = []
    a, b = segundos(original), segundos(plano)
    m = leer_midi(plano)
    n_tempo = sum(1 for p in m.pistas for e in p if e.datos[:2] == bytes([0xFF, 0x51]))
    if n_tempo != 1:
        fallos.append(f"quedan {n_tempo} eventos de tempo")
    if len(a) != len(b) or max(abs(x - y) for x, y in zip(a, b)) > 1 / 48000:
        fallos.append("las notas no caen en su segundo")
    sin_cambios = midi_a_bytes(Midi(1, Q, [[EventoMidi(0, bytes([0xFF, 0x51]) + (500000).to_bytes(3, "big"))], notas[:3]]))
    if compilar.aplanar_tempo(sin_cambios) != sin_cambios:
        fallos.append("un MIDI de un solo tempo no debe cambiar")
    return fallos


def main() -> int:
    fallos = 0
    for prueba in (prueba_separar, prueba_escenario, prueba_grafo, prueba_sin_reverb, prueba_recurso, prueba_aplanar_tempo,
                   prueba_audio):
        f = prueba()
        print(f"   {prueba.__name__}: {'ok' if not f else '; '.join(f)}")
        fallos += bool(f)
    print("OK: todas las pruebas de la mezcla pasan" if not fallos else f"FALLAN {fallos} pruebas")
    return 1 if fallos else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())

# -*- coding: utf-8 -*-
"""Renderiza un MIDI con un instrumento VST3, sin pantalla, con `pedalboard` (Spotify, GPLv3).

Se ejecuta con el Python de su entorno virtual (`tools/vst/venv`, como Audiobox), siempre con `-I`:

    tools/vst/venv/Scripts/python.exe -I herramientas/vst_render.py <plugin.vst3> <entrada.mid> <salida.wav>
        [--estado estado.bin | --preset x.vstpreset] [--parametro nombre=valor ...] [--canal N]
        [--frecuencia 48000] [--cola 3.0] [--info]

- Toma todas las pistas del MIDI (o solo el canal `--canal`, contando desde 1) y las manda al plugin con su tiempo
  en segundos: notas, CC, pitch bend y aftertouch; los cambios de programa y los meta, fuera.
- `--estado` carga un estado binario guardado antes (`plugin.raw_state`); `--preset`, un `.vstpreset`;
  `--parametro`, valores sueltos (`--info` lista los parámetros del plugin).
- Escribe un WAV estéreo de 32 bits en coma flotante, sin normalizar: la sala y el nivel los pone la mezcla.

Es la tubería para probar instrumentos modelados (SWAM) frente a la cuerda de muestras
(docs/investigacion/sonido-opciones-compra.md, sección 7).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import wave
from pathlib import Path

import mido
import numpy as np
from pedalboard import load_plugin

TIPOS = {"note_on", "note_off", "control_change", "pitchwheel", "aftertouch", "polytouch"}


def eventos(ruta: Path, canal: int | None = None) -> tuple[list[tuple[bytes, float]], float]:
    """(bytes, segundos) de todo el MIDI, con el tempo aplicado; y la duración en segundos."""
    mid = mido.MidiFile(str(ruta), clip=True)   # algún MIDI interpretado trae un byte de datos > 127
    t = 0.0
    out = []
    for msg in mid:                      # iterar el MidiFile da el tiempo en segundos, ya con los cambios de tempo
        t += msg.time
        if msg.is_meta or msg.type not in TIPOS:
            continue
        if canal is not None and msg.channel != canal - 1:
            continue
        out.append((bytes(msg.bytes()), t))
    return out, t


def _interp(x: float, xs: list[float], ys: list[float]) -> float:
    return float(np.interp(x, xs, ys))


def leer_opcion_swam(valor: str) -> tuple[str, str, float]:
    """«ruta:Instrumento[:rango]» → (ruta, instrumento, rango). La ruta puede llevar letra de unidad (D:\…)."""
    partes = valor.rsplit(":", 2)
    try:
        rango = float(partes[-1])
        ruta, inst = valor.rsplit(":", 2)[:2] if len(partes) == 3 else (None, None)
    except ValueError:
        rango, (ruta, inst) = 1.0, valor.rsplit(":", 1)
    if ruta is None:
        raise SystemExit(f"--swam: falta el instrumento en {valor!r}")
    return ruta, inst, rango


def a_swam(msgs: list[tuple[bytes, float]], curva: list[list[float]], rango: float = 1.0) -> list[tuple[bytes, float]]:
    """Traduce la pista de cuerda del intérprete a SWAM (docs/investigacion/sonido-opciones-compra.md, 7.2).

    - **Dinámica.** En nuestro MIDI va en la velocidad de cada nota y en el CC11; SWAM la toca solo con la
      expresión (CC11), que además cambia el color. El nivel que tendría la nota en la cadena de muestras,
      40·log10(vel/127) + 40·log10(cc11/127) dB (la curva (x/127)² de sfizz y FluidSynth en los dos), se lleva al
      CC11 que da ese mismo nivel en SWAM según su `curva` medida: [[cc11, dB], …]. `rango` multiplica esos dB:
      SWAM comprime algo la dinámica de la frase (su ataque y su arco), y se calibra para que el rango de
      sonoridad de la pista quede como el de la cadena de muestras (`prueba_cuerda.py`).
    - **Vibrato.** El del intérprete para muestras sin vibrato (CC21, 0–100) pasa al CC1, que es la profundidad
      del vibrato de SWAM (comprobado: con CC1 = 127, ±43 cents). El CC1 de FluidSynth se quita.
    - Fuera el CC102 (articulación del intérprete), el volumen, el panorama y los envíos: SWAM decide el legato
      por el solapamiento de las notas, y la velocidad da el ataque. Se quedan las notas, el pitch bend y el CC64.
    """
    ccs = [c for c, _ in curva]
    dbs = [d for _, d in curva]
    tope = dbs[-1]
    # para invertir: dB relativos (crecientes) → cc11
    rel = [d - tope for d in dbs]

    def expr(vel: int, cc11: int) -> int:
        objetivo = rango * (40 * math.log10(max(vel, 1) / 127) + 40 * math.log10(max(cc11, 1) / 127))
        return int(round(min(127, max(ccs[0], _interp(objetivo, rel, ccs)))))

    out: list[tuple[bytes, float]] = []
    vel, cc11, ultimo = 100, 127, None
    for b, t in msgs:
        st, canal = b[0] & 0xF0, b[0] & 0x0F
        if st == 0xB0:
            c, v = b[1], b[2]
            if c == 11:
                cc11 = v
            elif c == 21:
                out.append((bytes([0xB0 | canal, 1, min(127, v)]), t))
                continue
            elif c == 64:
                out.append((b, t))
                continue
            else:
                continue
        elif st == 0x90 and b[2] > 0:
            vel = b[2]
        else:
            out.append((b, t))
            continue
        e = expr(vel, cc11)
        if e != ultimo:
            out.append((bytes([0xB0 | canal, 11, e]), t))
            ultimo = e
        if st == 0x90:
            out.append((b, t))
    return out


def binario(plugin: Path) -> Path:
    """En Windows, pedalboard no escanea la carpeta del paquete VST3: hay que darle el binario de dentro."""
    if plugin.is_dir():
        dentro = sorted((plugin / "Contents" / "x86_64-win").glob("*.vst3"))
        if dentro:
            return dentro[0]
    return plugin


def escribir_wav(ruta: Path, audio: np.ndarray, sr: int) -> None:
    """WAV float32 (formato 3) a mano: el módulo `wave` solo escribe PCM entero."""
    x = np.asarray(audio, dtype=np.float32)
    if x.ndim == 1:
        x = x[None, :]
    canales, n = x.shape
    datos = x.T.astype("<f4").tobytes()
    import struct
    cab = b"RIFF" + struct.pack("<I", 36 + len(datos)) + b"WAVE"
    cab += b"fmt " + struct.pack("<IHHIIHH", 16, 3, canales, sr, sr * canales * 4, canales * 4, 32)
    cab += b"data" + struct.pack("<I", len(datos))
    ruta.write_bytes(cab + datos)


def _vigilar(segundos: float):
    """Aborta el proceso (código 124) si no se cancela antes de `segundos`."""
    import os
    import threading

    def abortar():
        print(f"vst_render: sin terminar en {segundos:.0f} s; se aborta", file=sys.stderr, flush=True)
        os._exit(124)
    v = threading.Timer(segundos, abortar)
    v.daemon = True
    v.start()
    return v


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plugin")
    ap.add_argument("entrada", nargs="?")
    ap.add_argument("salida", nargs="?")
    ap.add_argument("--estado")
    ap.add_argument("--preset")
    ap.add_argument("--parametro", action="append", default=[])
    ap.add_argument("--canal", type=int)
    ap.add_argument("--frecuencia", type=int, default=48000)
    ap.add_argument("--cola", type=float, default=3.0, help="segundos después del último evento")
    ap.add_argument("--bloque", type=int, default=512)
    ap.add_argument("--guardar-estado", help="guarda plugin.raw_state después de aplicar el preset y los parámetros")
    ap.add_argument("--info", action="store_true")
    ap.add_argument("--swam", help="curva de SWAM (JSON {instrumento: [[cc11, dB], …]}), instrumento y rango: ruta:Cello[:1.5]")
    ap.add_argument("--limite", type=float, default=120.0,
                    help="segundos de margen antes de abortar (código 124): un plugin con la licencia caducada puede "
                         "quedarse esperando una ventana que nadie ve; al render se le da además el doble de la música")
    a = ap.parse_args(argv)

    vigilante = _vigilar(a.limite)                 # la carga del plugin
    plugin = load_plugin(str(binario(Path(a.plugin))))
    if not plugin.is_instrument:
        print(f"{a.plugin} no es un instrumento", file=sys.stderr)
        return 2
    if a.estado:
        plugin.raw_state = Path(a.estado).read_bytes()
    if a.preset:
        plugin.load_preset(a.preset)
    for p in a.parametro:
        nombre, valor = p.split("=", 1)
        try:
            v: object = float(valor)
        except ValueError:
            v = {"true": True, "false": False}.get(valor.lower(), valor)
        if isinstance(v, str):               # SWAM escribe algunos valores con un espacio delante (« FIRENZE V3»)
            validos = getattr(plugin.parameters.get(nombre), "valid_values", None) or []
            v = next((x for x in validos if x.strip().casefold() == v.strip().casefold()), v)
        setattr(plugin, nombre, v)
    if a.guardar_estado:
        Path(a.guardar_estado).write_bytes(plugin.raw_state)
    if a.info:
        print(json.dumps({"nombre": plugin.name, "parametros": {k: str(v) for k, v in plugin.parameters.items()}},
                         ensure_ascii=False, indent=1))
        if not a.entrada:
            return 0
    if not (a.entrada and a.salida):
        ap.error("faltan la entrada y la salida")
    msgs, fin = eventos(Path(a.entrada), a.canal)
    if a.swam:
        ruta, inst, rango = leer_opcion_swam(a.swam)
        msgs = a_swam(msgs, json.loads(Path(ruta).read_text(encoding="utf-8"))[inst], rango)
    duracion = fin + a.cola
    vigilante.cancel()
    vigilante = _vigilar(a.limite + 2 * duracion)  # el render
    audio = plugin(msgs, duration=duracion, sample_rate=a.frecuencia, num_channels=2, buffer_size=a.bloque,
                   reset=True)
    vigilante.cancel()
    escribir_wav(Path(a.salida), audio, a.frecuencia)
    pico = float(np.max(np.abs(audio))) if audio.size else 0.0
    print(json.dumps({"plugin": plugin.name, "eventos": len(msgs), "duracion_s": round(duracion, 3),
                      "pico": round(pico, 4), "salida": a.salida}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

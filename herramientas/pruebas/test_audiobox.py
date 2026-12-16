"""Pruebas de herramientas/medir_audiobox.py.

    python -m herramientas.pruebas.test_audiobox

La de los umbrales no necesita nada. La de audio usa ffmpeg y el entorno de Audiobox
(`tools/audiobox/venv`); si falta, se salta. Fabrica un arpegio sintético de 20 s y una copia
recortada, con ruido y a 32 kbps: el limpio debe sacar más PQ.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from herramientas import medir_audiobox


def prueba_umbrales() -> list[str]:
    fallos = []
    m = medir_audiobox
    if not m.UMBRAL_PQ_DEFECTO < m.UMBRAL_PQ_SIN_DEFECTOS:
        fallos.append("el umbral de defecto debe quedar por debajo del de sin defectos")
    if m.veredicto(m.UMBRAL_PQ_SIN_DEFECTOS) != "sin defectos gruesos" or m.veredicto(m.UMBRAL_PQ_DEFECTO - 0.01) != "defecto grueso":
        fallos.append("veredicto mal en los bordes")
    if m.veredicto((m.UMBRAL_PQ_DEFECTO + m.UMBRAL_PQ_SIN_DEFECTOS) / 2) != "dudoso":
        fallos.append("veredicto mal entre los umbrales")
    if m.veredicto_delta(-0.30) != "defecto grueso" or not m.veredicto_delta(0.02).startswith("igual"):
        fallos.append("veredicto_delta mal")
    if not -m.DELTA_PQ_DEFECTO > m.DELTA_PQ_RUIDO:
        fallos.append("el umbral de defecto debe superar el ruido de medida")
    return fallos


def prueba_audio() -> list[str]:
    if not medir_audiobox.disponible() or not shutil.which("ffmpeg"):
        print("      (se salta: falta tools/audiobox/venv o ffmpeg)")
        return []
    fallos = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        limpio, sucio = tmp / "limpio.mp3", tmp / "sucio.mp3"
        # Arpegio de do mayor con armónicos y caída, 20 s.
        tonos = "+".join(f"{a}*sin(2*PI*{f}*t)*exp(-3*mod(t,0.5))" for f, a in
                         ((261.63, 0.3), (329.63, 0.2), (392.0, 0.2), (523.25, 0.1), (784.0, 0.05)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                        f"aevalsrc='{tonos}':s=48000:d=20", "-ac", "2", "-q:a", "2", str(limpio)], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(limpio), "-f", "lavfi", "-i",
                        "anoisesrc=color=white:amplitude=0.3:sample_rate=48000",
                        "-filter_complex", "[0:a]volume=18dB,asoftclip=type=hard[a];"
                        "[1:a]aformat=channel_layouts=stereo[n];[a][n]amix=inputs=2:duration=first:normalize=0",
                        "-b:a", "32k", str(sucio)], check=True)
        a, b = medir_audiobox.medir([limpio, sucio])
        if set(medir_audiobox.EJES) - set(a):
            fallos.append(f"faltan ejes: {a}")
        if not all(1.0 <= a[e] <= 10.0 for e in medir_audiobox.EJES):
            fallos.append(f"ejes fuera de 1–10: {a}")
        if not a["PQ"] > b["PQ"] + 0.5:
            fallos.append(f"PQ del limpio {a['PQ']:.2f} no supera al recortado con ruido {b['PQ']:.2f}")
        print(f"      limpio PQ {a['PQ']:.2f}; recortado con ruido PQ {b['PQ']:.2f}")
    return fallos


def main() -> int:
    fallos = 0
    for prueba in (prueba_umbrales, prueba_audio):
        f = prueba()
        print(f"   {prueba.__name__}: {'ok' if not f else '; '.join(f)}")
        fallos += bool(f)
    print("OK: todas las pruebas de Audiobox pasan" if not fallos else f"FALLAN {fallos} pruebas")
    return 1 if fallos else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())

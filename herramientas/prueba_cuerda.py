# -*- coding: utf-8 -*-
"""Prueba A/B de la cuerda: la cadena actual (sfizz + Sonatina) frente a un instrumento VST3 modelado (SWAM).

Todo lo demás queda igual: el MIDI interpretado, el piano, el puesto en la sala, la sala por convolución, el
equilibrio con el piano y −18 LUFS. Solo cambia la pista de la cuerda.

    python herramientas/prueba_cuerda.py <obra.interpretado.mid> <carpeta-salida> --instrumento Cello
        [--plan plan.toml] [--fragmento 0:40 --fragmento 95:130 ...]

1. **A:** la mezcla de `compilar._renderizar_sala` tal cual, guardando las pistas secas.
2. **B:** la pista de cuerda, con `vst_render.py --swam` en su entorno virtual (`tools/vst/venv`), sin la
   reverberación propia del plugin. Su sonoridad integrada en seco se iguala a la de la pista de A, y se mezcla
   con el mismo puesto (sin la ecualización propia del SFZ) y las mismas pistas de piano.
3. Fragmentos (`inicio:fin` en segundos) de las dos mezclas, con fundidos de 0,3 s, en WAV y MP3.

Ver docs/investigacion/sonido-opciones-compra.md, sección 7.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tomllib
from dataclasses import replace
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import compilar, mezcla  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
VENV_PY = RAIZ / "tools" / "vst" / "venv" / "Scripts" / "python.exe"
VST3 = Path(r"C:\Program Files\Common Files\VST3\SWAM\Strings")
CURVA = Path(__file__).with_name("swam_curva.json")
# transpose=0: el programa de fábrica del violonchelo trae −12 y suena una octava grave (medido, 15-12-2026)
PARAMETROS_SWAM = ["reverb_mix=OFF", "ambiente_room_simulator=false", "transpose=0"]


def rango_sonoridad(wav: Path) -> float:
    """p95 − p10 de la sonoridad momentánea (dB) donde la pista suena: el rango dinámico de la frase."""
    import numpy as np

    from herramientas.medir_sonido import decodificar, momentanea
    v = momentanea(decodificar(wav))
    v = v[v > -60]
    return float(np.percentile(v, 95) - np.percentile(v, 10)) if len(v) else 0.0


def desfase_ms(a: Path, b: Path, paso_ms: int = 5, max_ms: int = 60) -> int:
    """Cuánto llega tarde B respecto a A (ms): máximo de la correlación cruzada de las envolventes logarítmicas."""
    import numpy as np

    from herramientas.medir_sonido import decodificar

    def env(x):
        m = x.mean(axis=1) if x.ndim > 1 else x
        w = 48 * paso_ms
        k = len(m) // w
        e = np.log(np.sqrt((m[:k * w].reshape(k, w) ** 2).mean(axis=1)) + 1e-6)
        return e - e.mean()
    ea, eb = env(decodificar(a)), env(decodificar(b))
    k = min(len(ea), len(eb))
    ea, eb = ea[:k], eb[:k]
    lags = range(-max_ms // paso_ms, max_ms // paso_ms + 1)
    cc = [float(np.dot(ea[max(0, -l):k - max(0, l)], eb[max(0, l):k - max(0, -l)])) for l in lags]
    return paso_ms * list(lags)[int(np.argmax(cc))]


def _wav_a_mp3(ffmpeg: str, wav: Path, mp3: Path) -> None:
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(wav), "-codec:a", "libmp3lame", "-q:a", "2",
                    str(mp3)], check=True)


def _cortar(ffmpeg: str, wav: Path, inicio: float, fin: float, destino: Path) -> None:
    dur = fin - inicio
    filtro = f"afade=t=in:st=0:d=0.3,afade=t=out:st={max(0.0, dur - 0.3):.3f}:d=0.3"
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-ss", f"{inicio:.3f}", "-t", f"{dur:.3f}", "-i", str(wav),
                    "-af", filtro, "-c:a", "pcm_s24le", str(destino.with_suffix(".wav"))], check=True)
    _wav_a_mp3(ffmpeg, destino.with_suffix(".wav"), destino.with_suffix(".mp3"))


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("midi", type=Path)
    ap.add_argument("salida", type=Path)
    ap.add_argument("--instrumento", required=True, choices=["Cello", "Violin"])
    ap.add_argument("--plan", type=Path)
    ap.add_argument("--fragmento", action="append", default=[])
    ap.add_argument("--remezclar", action="store_true", help="reutiliza A y la pista de SWAM ya renderizadas")
    ap.add_argument("--nombre", default="B", help="nombre de la versión con SWAM (B, o una variante: V1…); "
                    "con --remezclar se reutiliza A y se renderiza solo esta")
    ap.add_argument("--parametro", action="append", default=[],
                    help="parámetro de SWAM para esta versión (nombre=valor), después de los fijos")
    ap.add_argument("--rango", type=float, default=None,
                    help="factor de rango de la expresión de SWAM; sin él, se calibra (dos pasadas) con el de A")
    a = ap.parse_args(argv)
    ffmpeg = shutil.which("ffmpeg")
    sal = a.salida
    sal.mkdir(parents=True, exist_ok=True)
    plan = tomllib.loads(a.plan.read_text(encoding="utf-8")) if a.plan else None

    # 1. A, con las pistas secas
    pistas_a = sal / "pistas-A"
    wav_a = sal / "A.wav"
    if not (a.remezclar and wav_a.exists()):
        _, wav_a, _, resumen = compilar._renderizar_sala(a.midi, sal / "A", True, carpeta_pistas=pistas_a, plan=plan)
        print("A:", resumen[:300])
    puestos = json.loads((pistas_a / "puestos.json").read_text(encoding="utf-8"))

    # 2. B: la cuerda con SWAM
    grupos = mezcla.separar_pistas(a.midi.read_bytes())
    cuerda = next(g for g in grupos if g.tipo == "cuerda")
    (sal / "cuerda.mid").write_bytes(cuerda.datos)
    nb = a.nombre
    seco_b = sal / (f"{cuerda.clave}.swam.wav" if nb == "B" else f"{cuerda.clave}.swam-{nb}.wav")
    plugin = VST3 / f"SWAM {a.instrumento} 3.vst3"
    seco_a = pistas_a / f"{cuerda.clave}.wav"
    rango_a = rango_sonoridad(seco_a)

    def render_b(rango: float) -> float:
        cmd = [str(VENV_PY), "-I", str(RAIZ / "herramientas" / "vst_render.py"), str(plugin), str(sal / "cuerda.mid"),
               str(seco_b), "--swam", f"{CURVA}:{a.instrumento}:{rango}", "--cola", "3"]
        for p in PARAMETROS_SWAM + a.parametro:
            cmd += ["--parametro", p]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise SystemExit(f"vst_render: {r.stderr[-1500:]}")
        rb = rango_sonoridad(seco_b)
        print(f"{nb} (rango {rango:.2f}): {r.stdout.strip()[:120]}; rango de sonoridad {rb:.1f} dB (A: {rango_a:.1f})")
        return rb

    if a.remezclar and seco_b.exists():
        pass
    elif a.rango is not None:
        render_b(a.rango)
    else:                                   # dos pasadas: el rango de B, como el de A
        k = 1.0
        rb = render_b(k)
        for _ in range(2):
            k = max(0.5, min(3.0, k * rango_a / max(rb, 1.0)))
            rb = render_b(k)
            if abs(rb - rango_a) < 0.8:
                break

    # igualar la sonoridad en seco a la de la pista de A
    la, lb = mezcla.medir(ffmpeg, seco_a)["lufs"], mezcla.medir(ffmpeg, seco_b)["lufs"]
    igualado = seco_b.with_suffix(".igualado.wav")
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(seco_b), "-af", f"volume={la - lb:.2f}dB",
                    "-c:a", "pcm_f32le", str(igualado)], check=True)
    print(f"sonoridad en seco: A {la:.1f} LUFS, {nb} {lb:.1f} → {la:.1f} LUFS")

    pistas = []
    for nombre, d in puestos.items():
        d = {k: v for k, v in d.items() if k != "motor"}
        pu = mezcla.Puesto(**d)
        wav = pistas_a / f"{nombre}.wav"
        if nombre == cuerda.clave:
            # el arco de SWAM tarda más en sonar que una muestra: se adelanta lo que llega tarde
            retraso = max(0, desfase_ms(seco_a, igualado))
            print(f"desfase de {nb} respecto a A: {retraso} ms (se adelanta)")
            pu = replace(pu, eq=mezcla.puesto_de(cuerda.clave, "cuerda", cuerda.instrumento).eq, adelanto_ms=retraso)
            wav = igualado
        pistas.append(mezcla.PistaMezcla(wav, nombre, pu))
    mezcla.mezclar(ffmpeg, pistas, sal / f"{nb}.mezcla.wav")
    norma = mezcla.normalizar(ffmpeg, sal / f"{nb}.mezcla.wav", sal / f"{nb}.wav")
    _wav_a_mp3(ffmpeg, sal / f"{nb}.wav", sal / f"{nb}.mp3")
    print(f"{nb} final:", norma["final"])

    # 3. fragmentos
    for k, f in enumerate(a.fragmento, 1):
        ini, fin = (float(x) for x in f.split(":"))
        for lado, wav in (("A", wav_a), (nb, sal / f"{nb}.wav")):
            _cortar(ffmpeg, wav, ini, fin, sal / f"frag{k}-{lado}")
    print("hecho:", sal)
    return 0


if __name__ == "__main__":
    sys.exit(main())

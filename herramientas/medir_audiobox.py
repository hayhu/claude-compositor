"""Meta Audiobox Aesthetics: cuatro ejes de 1 a 10 por audio (Claude no oye). Alarma de defectos gruesos
de sonido, **no** juez de gusto.

    python herramientas/medir_audiobox.py a.mp3 [b.mp3 ...] [--frente-a ref.mp3] [--json salida.json] [--ventanas]

- **PQ** (calidad de producción), **PC** (complejidad de producción), **CE** (disfrute del contenido) y
  **CU** (utilidad del contenido).
- Con `--frente-a`, la diferencia de PQ de cada audio frente a una referencia **de la misma obra**: es el uso
  validado. ΔPQ ≤ −0,08 es un defecto grueso (GeneralUser solo, ruido a 20–30 dB, MP3 de 32 kbps, recorte
  fuerte); |ΔPQ| < 0,05 es ruido de medida (lo que mueven el transporte o la grafía).

Lo que **no** mide (validado en `docs/investigacion/audiobox.md`):
- la preferencia del usuario entre cadenas buenas: puntúa más la cadena **sin** sala que la sala por
  convolución que él prefirió en A/B, y baja el PQ cuanta más sala hay (prefiere el sonido seco);
- la interpretación (crudo, intérprete anterior y nuevo: |ΔPQ| ≤ 0,03);
- la composición (las perturbaciones FLIP: |ΔPQ| ≤ 0,02, como las STAY).
Así que no sirve para elegir sala, mezcla ni intérprete, ni para comparar obras entre sí.

El modelo es de Meta (arXiv 2502.05139; código y pesos CC BY 4.0, partes MIT). Vive en su propio
entorno virtual, `tools/audiobox/venv`, con los pesos en `tools/audiobox/hf` (ver la tabla de
`tools/` en CLAUDE.md). Este fichero hace dos papeles:
- desde el Python del proyecto, lanza el del venv con `-I` y lee el JSON que devuelve;
- con `--trabajador` (dentro del venv), decodifica cada audio con ffmpeg a 16 kHz mono, lo parte en
  ventanas de 10 s (como `AesPredictor.forward`) y promedia cada eje ponderando por la duración.
Solo CPU: ~0,12 × tiempo real, más ~10 s de carga. Es determinista (dos pasadas dan lo mismo).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CARPETA = RAIZ / "tools" / "audiobox"
VENV_PY = CARPETA / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
HF_HOME = CARPETA / "hf"
EJES = ("PQ", "PC", "CE", "CU")
SR = 16000
VENTANA_S = 10

# Umbrales (docs/investigacion/audiobox.md, §6). No hay en el repositorio una grabación real con licencia
# libre: se anclan en nuestras cadenas. Las tres cadenas buenas (sala + SFZ, sin SFZ, sin sala), en el
# Rondó, la Tarantela, el Vals y la Humoresque, dan PQ 7,93–8,24; los defectos gruesos, 7,43–8,00.
UMBRAL_PQ_SIN_DEFECTOS = 7.9      # absoluto: por encima, ningún defecto grueso visible
UMBRAL_PQ_DEFECTO = 7.8           # absoluto: por debajo, defecto grueso seguro
DELTA_PQ_DEFECTO = -0.08          # frente a la misma obra con la cadena buena: defecto grueso (2 × el ruido)
DELTA_PQ_RUIDO = 0.05             # |Δ| menor: indistinguible (STAY: ≤ 0,04)


def disponible() -> bool:
    return VENV_PY.exists()


def _entorno() -> dict:
    env = dict(os.environ)
    env.update({"HF_HOME": str(HF_HOME), "HF_HUB_DISABLE_TELEMETRY": "1", "CUDA_VISIBLE_DEVICES": "",
                "TORCH_HOME": str(CARPETA / "torch"), "PYTHONIOENCODING": "utf-8"})
    if (HF_HOME / "hub" / "models--facebook--audiobox-aesthetics" / "snapshots").exists():
        env["HF_HUB_OFFLINE"] = "1"                    # los pesos ya están: nada de red
    return env


def medir(audios: list[Path], ventanas: bool = False) -> list[dict]:
    """Los cuatro ejes de cada audio (en el orden dado). Con `ventanas`, también la lista de PQ de cada
    ventana de 10 s (`PQ_ventanas`)."""
    if not disponible():
        raise RuntimeError(f"falta el entorno de Audiobox ({VENV_PY.relative_to(RAIZ)}); ver CLAUDE.md, Entorno")
    if not audios:
        return []
    cmd = [str(VENV_PY), "-I", str(Path(__file__).resolve()), "--trabajador",
           *(["--ventanas"] if ventanas else []), *[str(Path(a).resolve()) for a in audios]]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=_entorno())
    if r.returncode != 0:
        raise RuntimeError(f"Audiobox ha fallado:\n{r.stderr[-2000:]}")
    linea = [x for x in r.stdout.splitlines() if x.startswith("[")][-1]
    return json.loads(linea)


def veredicto(pq: float) -> str:
    """Absoluto (menos fiable que `veredicto_delta`: el PQ cambia con la plantilla y el carácter)."""
    if pq >= UMBRAL_PQ_SIN_DEFECTOS:
        return "sin defectos gruesos"
    if pq < UMBRAL_PQ_DEFECTO:
        return "defecto grueso"
    return "dudoso"


def veredicto_delta(delta: float) -> str:
    """ΔPQ frente a la misma obra con la cadena buena."""
    if delta <= DELTA_PQ_DEFECTO:
        return "defecto grueso"
    if abs(delta) < DELTA_PQ_RUIDO:
        return "igual (ruido de medida)"
    return "peor, leve" if delta < 0 else "mejor, leve (ojo: PQ premia el sonido seco)"


# --------------------------------------------------------------------------- dentro del venv

def _trabajador(audios: list[str], ventanas: bool) -> None:
    import logging
    import warnings
    warnings.filterwarnings("ignore")
    logging.disable(logging.WARNING)
    import numpy as np
    import torch
    from audiobox_aesthetics.infer import initialize_predictor

    torch.set_grad_enabled(False)
    pred = initialize_predictor()
    res = []
    for a in audios:
        dec = subprocess.run(["ffmpeg", "-v", "error", "-i", a, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True, check=True)
        x = torch.from_numpy(np.frombuffer(dec.stdout, dtype=np.float32).copy()).unsqueeze(0)
        n = VENTANA_S * SR
        trozos = [x[:, i:i + n] for i in range(0, x.shape[-1], n)]
        filas, pesos = [], []
        for i in range(0, len(trozos), 8):                       # 8 ventanas por pasada: memoria acotada
            lote = trozos[i:i + 8]
            filas += pred.forward([{"path": t, "sample_rate": SR} for t in lote])
            pesos += [t.shape[-1] / n for t in lote]
        fila = {e: round(sum(f[e] * w for f, w in zip(filas, pesos)) / sum(pesos), 3) for e in EJES}
        fila["audio"] = a
        fila["duracion_s"] = round(x.shape[-1] / SR, 1)
        if ventanas:
            fila["PQ_ventanas"] = [round(f["PQ"], 3) for f in filas]
        res.append(fila)
    sys.stdout.write(json.dumps(res) + "\n")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audios", nargs="+", type=Path)
    ap.add_argument("--frente-a", type=Path, help="referencia de la misma obra (la cadena buena): da ΔPQ")
    ap.add_argument("--json", type=Path, help="guardar los resultados en este JSON")
    ap.add_argument("--ventanas", action="store_true", help="dar también el PQ de cada ventana de 10 s")
    ap.add_argument("--trabajador", action="store_true", help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    if args.trabajador:
        _trabajador([str(a) for a in args.audios], args.ventanas)
        return 0
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    audios = list(args.audios) + ([args.frente_a] if args.frente_a else [])
    filas = medir(audios, ventanas=args.ventanas)
    ref = filas.pop() if args.frente_a else None
    print(f"{'audio':<56} {'PQ':>5} {'PC':>5} {'CE':>5} {'CU':>5}  " + ("ΔPQ" if ref else "sonido"))
    for f in filas:
        nombre = Path(f["audio"]).name
        if ref:
            d = f["PQ"] - ref["PQ"]
            f["delta_PQ"] = round(d, 3)
            cola = f"{d:+.2f}  {veredicto_delta(d)}"
        else:
            cola = veredicto(f["PQ"])
        print(f"{nombre[-56:]:<56} {f['PQ']:5.2f} {f['PC']:5.2f} {f['CE']:5.2f} {f['CU']:5.2f}  {cola}")
    if ref:
        print(f"(referencia: {Path(ref['audio']).name}, PQ {ref['PQ']:.2f}; ΔPQ ≤ {DELTA_PQ_DEFECTO}: defecto grueso; "
              f"|ΔPQ| < {DELTA_PQ_RUIDO}: igual)")
    else:
        print(f"(PQ ≥ {UMBRAL_PQ_SIN_DEFECTOS}: sin defectos gruesos; < {UMBRAL_PQ_DEFECTO}: defecto grueso. "
              "Mejor con --frente-a una versión buena de la misma obra. No mide gusto, interpretación ni composición)")
    if args.json:
        args.json.write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

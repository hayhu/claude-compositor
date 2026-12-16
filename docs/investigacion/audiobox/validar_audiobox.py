"""Validación de Audiobox Aesthetics con respuesta conocida (docs/investigacion/audiobox.md).

    python docs/investigacion/audiobox/validar_audiobox.py [--sin-render]

1. Cadenas de sonido (lo que el usuario prefirió en A/B): con el MIDI de cada obra, crudo e interpretado,
   cuatro renders: actual (sala + SFZ), sin SFZ (sala + Sonatina SF2), sin sala (FluidSynth con su
   reverberación: la cadena «antes») y GeneralUser solo, sin sala (el «organillo»).
2. Los MP3 del A/B que escuchó el usuario (Tarantela y Humoresque, «A antes» y «B después»).
3. Interpretación antes y después (Rondó, Tarantela, Vals v4).
4. Degradaciones controladas del MP3 actual interpretado: recorte, ruido rosa y MP3 de 64 y 32 kbps.
6. Cuánta sala: la cadena actual con el envío a la sala a −60 (seca), −12, −6 y +6 dB (Rondó y Tarantela).
5. FLIP/STAY del Vals (docs/investigacion/jueces-audio/flip-stay/): mismo sonido, composición peor (F)
   o igual (S1–S4); S5 y S6 cambian el sonido.

Audio en salida/audiobox/ (fuera de git); resultados en docs/investigacion/audiobox/resultados.json.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from herramientas import medir_audiobox  # noqa: E402

SAL = RAIZ / "salida"
DEST = SAL / "audiobox"
AQUI = Path(__file__).resolve().parent

OBRAS = {
    # nombre: (midi crudo, midi interpretado con el intérprete actual, plan)
    "rondo": ("2026-12-14-rondo-brillante/rondo-brillante.mid",
              "2026-12-14-rondo-brillante/rondo-brillante.interpretacion-despues.mid",
              "obras/2026-12-14-rondo-brillante/plan.toml"),
    "tarantela": ("2026-12-14-tarantela-en-mi/tarantela-en-mi.mid",
                  "2026-12-14-tarantela-en-mi/tarantela-en-mi.interpretacion-despues.mid",
                  "obras/2026-12-14-tarantela-en-mi/plan.toml"),
    "vals-v4": ("2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.mid",
                "2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.interpretado.mid",
                "obras/2026-12-15-vals-del-ultimo-baile/plan-v4.toml"),
}
CADENAS = ("actual", "sin-sfz", "sin-sala", "generaluser")

AB_USUARIO = {
    "tarantela": ("2026-12-14-tarantela-en-mi/Tarantela - A antes.mp3", "2026-12-14-tarantela-en-mi/Tarantela - B despues.mp3"),
    "humoresque": ("2026-12-14-humoresque-en-fa/Humoresque - A antes.mp3", "2026-12-14-humoresque-en-fa/Humoresque - B despues.mp3"),
}
INTERPRETACION = {
    "rondo": ("2026-12-14-rondo-brillante/rondo-brillante.interpretacion-antes.mp3",
              "2026-12-14-rondo-brillante/rondo-brillante.interpretacion-despues.mp3"),
    "tarantela": ("2026-12-14-tarantela-en-mi/tarantela-en-mi.interpretacion-antes.mp3",
                  "2026-12-14-tarantela-en-mi/tarantela-en-mi.interpretacion-despues.mp3"),
    "vals-v4": ("2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.interpretacion-antes.mp3",
                "2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.interpretado.mp3"),
}
DEGRADACIONES = {
    # nombre: filtro de ffmpeg y opciones del códec
    "recorte-12db": (["-af", "volume=12dB,asoftclip=type=hard,volume=-12dB"], ["-q:a", "2"]),   # ~1,4 % de muestras
    "recorte-24db": (["-af", "volume=24dB,asoftclip=type=hard,volume=-24dB"], ["-q:a", "2"]),
    "ruido-rosa-30db": (None, ["-q:a", "2"]),           # ruido a ~30 dB bajo la música (ver _ruido)
    "ruido-rosa-20db": (None, ["-q:a", "2"]),
    "mp3-64k": ([], ["-b:a", "64k"]),
    "mp3-32k": ([], ["-b:a", "32k"]),
}
FLIP = ["original", "F1-regresos-literales", "F2-climax-plano", "F3-bajo-clavado", "F4-b-ritmo-de-a",
        "F5-acomp-arpegiado", "S1-transporte", "S2-ligaduras-partidas", "S3-enarmonia", "S4-sin-expresion",
        "S5-sin-sala", "S6-sin-sfz"]
FLIP_LY = RAIZ / "docs/investigacion/jueces-audio/flip-stay/ly"


def render_cadenas() -> None:
    from herramientas.compilar import _renderizar
    from herramientas.soundfonts import pila_sonido
    for obra, (crudo, interp, plan) in OBRAS.items():
        plan_dict = tomllib.loads((RAIZ / plan).read_text(encoding="utf-8"))
        for cad in CADENAS:
            carpeta = DEST / "cadenas" / obra / cad
            carpeta.mkdir(parents=True, exist_ok=True)
            for tipo, midi in (("crudo", crudo), ("interpretado", interp)):
                base = carpeta / f"{obra}.{tipo}"
                if (carpeta / f"{obra}.{tipo}.mp3").exists():
                    continue
                kw = {"actual": dict(sala=True, cuerda_sfz=True), "sin-sfz": dict(sala=True, cuerda_sfz=False),
                      "sin-sala": dict(sala=False), "generaluser": dict(sala=False, pila=pila_sonido({}))}[cad]
                mp3, _, err, resumen = _renderizar(SAL / midi, base, False, plan=plan_dict, **kw)
                print(f"{obra}/{cad}/{tipo}: {'ERROR ' + err[-300:] if err else 'ok'}", flush=True)


SALA_DB = (-60.0, -12.0, -6.0, 6.0)
OBRAS_SALA = ("rondo", "tarantela")


def render_sala() -> None:
    from herramientas.compilar import _renderizar
    for obra in OBRAS_SALA:
        _, interp, plan = OBRAS[obra]
        plan_dict = tomllib.loads((RAIZ / plan).read_text(encoding="utf-8"))
        carpeta = DEST / "sala" / obra
        carpeta.mkdir(parents=True, exist_ok=True)
        for db in SALA_DB:
            if not (carpeta / f"{obra}.sala{db:+.0f}.mp3").exists():
                _renderizar(SAL / interp, carpeta / f"{obra}.sala{db:+.0f}", False, plan=plan_dict, sala=True,
                            cuerda_sfz=True, sala_db=db)
                print(f"{obra}/sala {db:+.0f} dB: ok", flush=True)


def _ruido(origen: Path, destino: Path, snr_db: float) -> None:
    """Ruido rosa a `snr_db` por debajo de la sonoridad integrada del MP3 (−18 LUFS)."""
    nivel = -18.0 - snr_db                       # dBFS RMS aproximado del ruido
    amp = 10 ** (nivel / 20) * 1.7               # anoisesrc da RMS ≈ amp/1.7 para el rosa
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(origen), "-f", "lavfi", "-i",
                    f"anoisesrc=color=pink:amplitude={amp:.5f}:sample_rate=48000",
                    "-filter_complex", "[1:a]aformat=channel_layouts=stereo[n];[0:a][n]amix=inputs=2:duration=first:normalize=0",
                    "-codec:a", "libmp3lame", "-q:a", "2", str(destino)], check=True)


def degradar() -> None:
    for obra in OBRAS:
        origen = DEST / "cadenas" / obra / "actual" / f"{obra}.interpretado.mp3"
        carpeta = DEST / "degradaciones" / obra
        carpeta.mkdir(parents=True, exist_ok=True)
        for nombre, (filtro, codec) in DEGRADACIONES.items():
            destino = carpeta / f"{obra}.{nombre}.mp3"
            if destino.exists():
                continue
            if nombre.startswith("ruido"):
                _ruido(origen, destino, float(nombre.split("-")[-1].removesuffix("db")))
                continue
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(origen), *(filtro or []),
                            "-codec:a", "libmp3lame", *codec, str(destino)], check=True)


def flip_mp3(nombre: str, tipo: str) -> Path:
    """El MP3 de la variante en salida/vals3-<nombre>/; si no está, se compila en salida/audiobox/flip/."""
    suf = ".interpretado.mp3" if tipo == "interpretado" else ".mp3"
    p = SAL / f"vals3-{nombre}" / f"vals3-{nombre}{suf}"
    if p.exists():
        return p
    carpeta = DEST / "flip" / f"vals3-{nombre}"
    q = carpeta / f"vals3-{nombre}{suf}"
    if not q.exists():
        from herramientas.compilar import compilar
        kw = {"S5-sin-sala": dict(sala=False), "S6-sin-sfz": dict(cuerda_sfz=False)}.get(nombre, {})
        compilar(FLIP_LY / f"vals3-{nombre}.ly", carpeta=carpeta, interpretar=True, **kw)   # sin plan, como las demás
    return q


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-render", action="store_true", help="medir solo (los audios ya están)")
    args = ap.parse_args()
    if not args.sin_render:
        render_cadenas()
        degradar()
        render_sala()
    lista: list[tuple[str, Path]] = []
    for obra in OBRAS:
        for cad in CADENAS:
            for tipo in ("crudo", "interpretado"):
                lista.append((f"cadena/{obra}/{cad}/{tipo}", DEST / "cadenas" / obra / cad / f"{obra}.{tipo}.mp3"))
        for nombre in DEGRADACIONES:
            lista.append((f"degradacion/{obra}/{nombre}", DEST / "degradaciones" / obra / f"{obra}.{nombre}.mp3"))
    for obra in OBRAS_SALA:
        for db in SALA_DB:
            lista.append((f"sala/{obra}/{db:+.0f}db", DEST / "sala" / obra / f"{obra}.sala{db:+.0f}.mp3"))
    for obra, (a, b) in AB_USUARIO.items():
        lista += [(f"ab/{obra}/A-antes", SAL / a), (f"ab/{obra}/B-despues", SAL / b)]
    for obra, (a, b) in INTERPRETACION.items():
        lista += [(f"interpretacion/{obra}/antes", SAL / a), (f"interpretacion/{obra}/despues", SAL / b)]
    for nombre in FLIP:
        for tipo in ("crudo", "interpretado"):
            lista.append((f"flip/{nombre}/{tipo}", flip_mp3(nombre, tipo)))
    faltan = [str(p) for _, p in lista if not p.exists()]
    if faltan:
        print("faltan:", *faltan, sep="\n  ")
        return 1
    filas = medir_audiobox.medir([p for _, p in lista], ventanas=True)
    res = {}
    for (clave, p), f in zip(lista, filas):
        f["audio"] = str(p.relative_to(RAIZ)).replace("\\", "/")
        res[clave] = f
        print(f"{clave:<48} PQ {f['PQ']:.2f}  PC {f['PC']:.2f}  CE {f['CE']:.2f}  CU {f['CU']:.2f}", flush=True)
    (AQUI / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

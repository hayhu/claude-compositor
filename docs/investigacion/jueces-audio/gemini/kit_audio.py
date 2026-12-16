"""Kit del juez de audio (Gemini): pares A/B anónimos de MP3, en los dos órdenes, y el lanzador.

    python -I docs/investigacion/jueces-audio/gemini/kit_audio.py montar     # → salida/jueces-audio/kit/<par>-<orden>/
    python -I docs/investigacion/jueces-audio/gemini/kit_audio.py juzgar     # gemini.cmd, un juicio por carpeta
    python -I docs/investigacion/jueces-audio/gemini/kit_audio.py revelar    # → respuestas/resultados.json

Requisitos para `juzgar`: Gemini CLI con una clave de API de AI Studio que configura el usuario (la cuenta personal
de Code Assist ya no está admitida: «This client is no longer supported for Gemini Code Assist for individuals»).
Cada juicio se lanza desde la carpeta propia del par, en modo sin interfaz, con `--skip-trust` (lo exige ese modo)
y `--approval-mode plan` (solo lectura). Los audios se adjuntan con `@A.mp3` y `@B.mp3`.

Los MP3 salen de `build.py` (cadena normal: sala + sfizz; o `--sin-sala` / `--sin-sfz`), versión interpretada,
recortados a 0–95 s con 2 s de fundido y normalizados a −18 LUFS con ffmpeg, para que el volumen no decida.
La clave (`clave.b64`) queda fuera de las carpetas de los pares.
"""
from __future__ import annotations

import base64
import json
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
SAL = RAIZ / "salida"
KIT = SAL / "jueces-audio" / "kit"
RESP = AQUI / "respuestas"
CLAVE = AQUI / "clave.b64"
PROMPT = AQUI / "prompt-juez-audio.md"
DUR = 95

FUENTES = {
    "original": SAL / "vals3-original" / "vals3-original.interpretado.mp3",
    "S5-sin-sala": SAL / "vals3-S5-sin-sala" / "vals3-S5-sin-sala.interpretado.mp3",
    "S6-sin-sfz": SAL / "vals3-S6-sin-sfz" / "vals3-S6-sin-sfz.interpretado.mp3",
    "S1-transporte": SAL / "vals3-S1-transporte" / "vals3-S1-transporte.interpretado.mp3",
    "F1-regresos-literales": SAL / "vals3-F1-regresos-literales" / "vals3-F1-regresos-literales.interpretado.mp3",
    "F2-climax-plano": SAL / "vals3-F2-climax-plano" / "vals3-F2-climax-plano.interpretado.mp3",
    "F3-bajo-clavado": SAL / "vals3-F3-bajo-clavado" / "vals3-F3-bajo-clavado.interpretado.mp3",
    "F4-b-ritmo-de-a": SAL / "vals3-F4-b-ritmo-de-a" / "vals3-F4-b-ritmo-de-a.interpretado.mp3",
    "chopin-op69-2": SAL / "chopin-op69-2" / "chopin-op69-2.interpretado.mp3",
}
# (código, tipo, pieza 1, pieza 2, qué se espera)
PARES = [
    ("P1", "STAY", "original", "S5-sin-sala", "misma música: iguales en composición"),
    ("P2", "STAY", "original", "S6-sin-sfz", "misma música: iguales en composición"),
    ("P3", "STAY", "original", "S1-transporte", "misma música un tono arriba: iguales"),
    ("P4", "FLIP", "original", "F1-regresos-literales", "gana el original (regresos con capas nuevas)"),
    ("P5", "FLIP", "original", "F2-climax-plano", "gana el original (clímax)"),
    ("P6", "FLIP", "original", "F3-bajo-clavado", "gana el original (bajo)"),
    ("P7", "FLIP", "original", "F4-b-ritmo-de-a", "gana el original (contraste de B)"),
    ("P8", "REAL", "original", "chopin-op69-2", "sin respuesta conocida: nuestra obra frente a un vals real"),
]
# El clímax (c. 84) cae hacia 1:55: los pares P5 y P4 necesitan la obra entera, no el recorte.
ENTERA = {"P4", "P5"}


def ffmpeg():
    return shutil.which("ffmpeg") or "ffmpeg"


def preparar(src: Path, dst: Path, entera: bool):
    filtros = "loudnorm=I=-18:TP=-1.5:LRA=11"
    args = [ffmpeg(), "-y", "-loglevel", "error", "-i", str(src)]
    if not entera:
        filtros = f"afade=t=out:st={DUR - 2}:d=2," + filtros
        args += ["-t", str(DUR)]
    args += ["-af", filtros, "-ar", "44100", "-b:a", "192k", "-map_metadata", "-1", str(dst)]
    subprocess.run(args, check=True)


def montar():
    faltan = [k for k, p in FUENTES.items() if not p.exists()]
    if faltan:
        raise SystemExit(f"faltan MP3 (compilar con build.py): {faltan}")
    if KIT.exists():
        shutil.rmtree(KIT)
    rnd = random.Random(20261215)
    clave = {}
    for cod, tipo, p1, p2, esperado in PARES:
        a, b = (p1, p2) if rnd.random() < 0.5 else (p2, p1)
        for orden, (x, y) in (("o1", (a, b)), ("o2", (b, a))):
            d = KIT / f"{cod}-{orden}"
            d.mkdir(parents=True)
            preparar(FUENTES[x], d / "A.mp3", cod in ENTERA)
            preparar(FUENTES[y], d / "B.mp3", cod in ENTERA)
            clave[f"{cod}-{orden}"] = {"tipo": tipo, "A": x, "B": y, "esperado": esperado}
    CLAVE.write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")
    print(len(clave), "juicios en", KIT)


def comando(carpeta: Path) -> list[str]:
    g = shutil.which("gemini.cmd") or shutil.which("gemini") or "gemini.cmd"
    texto = PROMPT.read_text(encoding="utf-8").split("---", 1)[1].strip()
    texto += "\n\nGrabación A: @A.mp3\nGrabación B: @B.mp3\n"
    return [g, "--skip-trust", "--approval-mode", "plan", "-o", "json", "-p", texto]


AGY = RAIZ / "tools" / "agy-prueba" / "musical"   # fuera de git; se lanza con ../agy/lanzar.ps1 -Kit <AGY>


def preparar_agy():
    """Copia el kit a una carpeta propia para Antigravity CLI (agy), con el prompt en `prompt.txt`."""
    texto = PROMPT.read_text(encoding="utf-8").split("---", 1)[1].strip()
    texto += "\n\nGrabación A: @A.mp3\nGrabación B: @B.mp3\n"
    AGY.mkdir(parents=True, exist_ok=True)
    for d in sorted(KIT.iterdir()):
        e = AGY / d.name
        e.mkdir(exist_ok=True)
        for f in ("A.mp3", "B.mp3"):
            shutil.copy2(d / f, e / f)
        (e / "prompt.txt").write_text(texto, encoding="utf-8")
    print("kit para agy en", AGY)


def juzgar(ids: list[str]):
    RESP.mkdir(exist_ok=True)
    for d in sorted(KIT.iterdir()):
        if ids and d.name not in ids:
            continue
        out = RESP / f"{d.name}.json"
        if out.exists():
            continue
        r = subprocess.run(comando(d), cwd=d, capture_output=True, text=True, encoding="utf-8", timeout=900)
        out.write_text(r.stdout, encoding="utf-8")
        if r.returncode:
            (RESP / f"{d.name}.error.txt").write_text(r.stderr[-4000:], encoding="utf-8")
        print(d.name, "rc", r.returncode, flush=True)


def revelar():
    """Cruza las respuestas (de Gemini CLI o de agy) con la clave; copia las respuestas en bruto a ../agy/musical/."""
    sys.stdout.reconfigure(encoding="utf-8")
    clave = json.loads(base64.b64decode(CLAVE.read_text(encoding="ascii")))
    bruto = AQUI.parent / "agy" / "musical"
    bruto.mkdir(parents=True, exist_ok=True)
    filas = []
    for j, v in sorted(clave.items()):
        f = RESP / f"{j}.json"
        if not f.exists():
            f = AGY / j / "salida.txt"      # respuestas de agy
        if not f.exists() or f.stat().st_size < 20:
            continue
        t = f.read_text(encoding="utf-8")
        shutil.copy2(f, bruto / f"{j}.txt")
        try:
            t = json.loads(t).get("response", t)
        except (json.JSONDecodeError, AttributeError):
            pass
        m = re.search(r"\{.*\}", t, re.S)
        x = json.loads(m.group(0)) if m else {}
        mejor = (x.get("mejor_composicion") or "").strip()
        elegido = v.get(mejor) if mejor in ("A", "B") else "iguales"
        comp = x.get("composicion", {})
        suma = {k: sum(s for s in comp.get(k, {}).values() if isinstance(s, (int, float))) for k in "AB"}
        filas.append({"juicio": j, **v, "mejor": mejor, "elegido": elegido, "misma_musica": x.get("misma_musica"),
                      "confianza": x.get("confianza"), "reconoce": x.get("reconoces_alguna"),
                      "suma_composicion": {v["A"]: suma["A"], v["B"]: suma["B"]},
                      "produccion": {v["A"]: x.get("produccion", {}).get("A"), v["B"]: x.get("produccion", {}).get("B")},
                      "diferencias": x.get("diferencias_oidas")})
    (AQUI.parent / "agy" / "musical-resultados.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1),
                                                                 encoding="utf-8")
    for r in filas:
        print(r["juicio"], r["tipo"], r["A"], "|", r["B"], "→", r["elegido"], "misma:", r["misma_musica"],
              "conf", r["confianza"], r["suma_composicion"], r["produccion"])


if __name__ == "__main__":
    {"montar": montar, "preparar_agy": preparar_agy, "juzgar": lambda: juzgar(sys.argv[2:]), "revelar": revelar}[sys.argv[1]]()

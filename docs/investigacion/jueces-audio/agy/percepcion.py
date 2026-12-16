"""Prueba de percepción básica del juez de audio (Antigravity CLI): 12 pruebas sintéticas con respuesta conocida.

    python -I docs/investigacion/jueces-audio/agy/percepcion.py montar    # audios + prompts en kit-audio/percepcion/
    (lanzar con lanzar.ps1)
    python -I docs/investigacion/jueces-audio/agy/percepcion.py revelar   # → agy/percepcion-resultados.json

Cuatro tareas, tres pruebas cada una, con la respuesta al azar (semilla fija) y nombres neutros (`s1.mp3`, `s2.mp3`):
- contorno (un fichero): sube, baja o arco (azar 1/3);
- modo (un fichero): arpegio y acorde mayor o menor (azar 1/2);
- tempo (dos ficheros): la misma melodía, una 1,6 veces más rápida; ¿cuál va más rápido? (azar 1/2);
- igual o distinto (dos ficheros): la misma melodía, o con una nota movida un tono (azar 1/2).

Para que no se pueda acertar sin oír: los dos ficheros de un par duran lo mismo (relleno de silencio), no llevan
metadatos y nunca son idénticos byte a byte (un ruido de −70 dBFS distinto en cada uno). Criterio fijado antes de
mirar: **10 de 12** o más (p ≈ 0,02 frente al azar mixto) para seguir con el piloto musical.
"""
from __future__ import annotations

import base64
import json
import random
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
KIT = AQUI.parent / "kit-audio" / "percepcion"
CLAVE = AQUI / "percepcion-clave.b64"
SR = 44100


def tono(midi: int, dur: float, rnd: np.random.Generator) -> np.ndarray:
    f = 440.0 * 2 ** ((midi - 69) / 12)
    t = np.arange(int(SR * dur)) / SR
    s = sum((0.6 ** k) * np.sin(2 * np.pi * f * (k + 1) * t) for k in range(6))
    env = np.exp(-3.0 * t) * np.minimum(1, t / 0.01)
    env[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    return s * env


def secuencia(notas, dur, rnd, acorde=None) -> np.ndarray:
    partes = [tono(n, dur, rnd) for n in notas]
    if acorde:
        partes.append(sum(tono(n, 1.6, rnd) for n in acorde) / len(acorde) * 1.5)
    return np.concatenate(partes)


def guardar(x: np.ndarray, dst: Path, total: float, rnd: np.random.Generator):
    n = int(SR * total)
    y = np.zeros(n)
    ini = int(0.3 * SR)
    y[ini:ini + len(x)] = x[: n - ini]
    y = y / (np.abs(y).max() + 1e-9) * 0.5 + rnd.normal(0, 10 ** (-70 / 20), n)
    wav = dst.with_suffix(".wav")
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-map_metadata", "-1", "-b:a", "128k",
                    str(dst)], check=True)
    wav.unlink()


PREGUNTA = {
    "contorno": ("Escucha el audio @s1.mp3 . Es una sola línea de notas. ¿Cómo es su contorno de altura: "
                 "«sube» (cada nota más aguda), «baja» (cada nota más grave) o «arco» (sube y luego baja)?",
                 ["sube", "baja", "arco"]),
    "modo": ("Escucha el audio @s1.mp3 . Es un arpegio seguido de un acorde. ¿El acorde es «mayor» o «menor»?",
             ["mayor", "menor"]),
    "tempo": ("Escucha los dos audios, @s1.mp3 y @s2.mp3 . Tocan la misma melodía. ¿Cuál la toca más rápido: "
              "«s1» o «s2»?", ["s1", "s2"]),
    "igual": ("Escucha los dos audios, @s1.mp3 y @s2.mp3 . ¿Son la misma melodía nota por nota («igual») o hay "
              "alguna nota distinta («distinto»)?", ["igual", "distinto"]),
}
PIE = ("\n\nResponde solo con una línea JSON: {\"respuesta\": \"<una de las opciones>\", \"como_lo_sabes\": "
       "\"<una frase>\", \"pude_oir_el_audio\": true|false}. Si no puedes oír el audio de verdad, dilo con "
       "pude_oir_el_audio = false y no adivines.")


def montar():
    rnd = random.Random(20261215)
    g = np.random.default_rng(20261215)
    if KIT.exists():
        for f in KIT.rglob("*"):
            if f.is_file():
                f.unlink()
    pruebas = []
    for tarea, opciones in (("contorno", ["sube", "baja", "arco"]), ("modo", ["mayor", "menor", rnd.choice(["mayor", "menor"])]),
                            ("tempo", ["s1", "s2", rnd.choice(["s1", "s2"])]),
                            ("igual", ["igual", "distinto", rnd.choice(["igual", "distinto"])])):
        rnd.shuffle(opciones)
        pruebas += [(tarea, r) for r in opciones]
    rnd.shuffle(pruebas)
    clave = {}
    for i, (tarea, resp) in enumerate(pruebas, 1):
        d = KIT / f"t{i:02d}"
        d.mkdir(parents=True, exist_ok=True)
        base = rnd.choice(range(57, 67))
        if tarea == "contorno":
            pasos = [2, 2, 1, 2, 2, 1]
            if resp == "sube":
                notas = list(np.cumsum([base] + pasos))
            elif resp == "baja":
                notas = list(np.cumsum([base + 10] + [-p for p in pasos]))
            else:
                notas = list(np.cumsum([base, 2, 2, 3, -3, -2, -2]))
            guardar(secuencia(notas, 0.45, g), d / "s1.mp3", 4.0, g)
        elif tarea == "modo":
            ter = 4 if resp == "mayor" else 3
            ac = [base, base + ter, base + 7]
            guardar(secuencia(ac + [base + 12], 0.4, g, acorde=ac), d / "s1.mp3", 4.0, g)
        else:
            mel = [base + x for x in rnd.choice([[0, 2, 4, 5, 7, 5, 4, 2], [0, 4, 2, 5, 4, 7, 5, 9],
                                                 [7, 5, 4, 2, 4, 5, 2, 0]])]
            if tarea == "tempo":
                rap, len_ = (0.22, 0.36)
                d1, d2 = (rap, len_) if resp == "s1" else (len_, rap)
                guardar(secuencia(mel, d1, g), d / "s1.mp3", 3.6, g)
                guardar(secuencia(mel, d2, g), d / "s2.mp3", 3.6, g)
            else:
                otra = list(mel)
                if resp == "distinto":
                    k = rnd.choice([3, 4, 5])
                    otra[k] += rnd.choice([-2, 2])
                orden = rnd.random() < 0.5
                guardar(secuencia(mel if orden else otra, 0.35, g), d / "s1.mp3", 3.6, g)
                guardar(secuencia(otra if orden else mel, 0.35, g), d / "s2.mp3", 3.6, g)
        (d / "prompt.txt").write_text(PREGUNTA[tarea][0] + PIE, encoding="utf-8")
        clave[d.name] = {"tarea": tarea, "respuesta": resp}
    CLAVE.write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")
    print(len(clave), "pruebas en", KIT)


def revelar():
    sys.stdout.reconfigure(encoding="utf-8")
    clave = json.loads(base64.b64decode(CLAVE.read_text(encoding="ascii")))
    filas = []
    for t, v in sorted(clave.items()):
        f = KIT / t / "salida.txt"
        txt = f.read_text(encoding="utf-8", errors="replace") if f.exists() else ""
        m = re.findall(r"\{[^{}]*\"respuesta\"[^{}]*\}", txt)
        x = {}
        if m:
            try:
                x = json.loads(m[-1])
            except json.JSONDecodeError:
                pass
        r = str(x.get("respuesta", "")).strip().lower()
        filas.append({"prueba": t, **v, "dice": r, "acierta": r == v["respuesta"],
                      "pude_oir": x.get("pude_oir_el_audio"), "como": x.get("como_lo_sabes", txt[-200:])})
    ac = sum(f["acierta"] for f in filas)
    por = {}
    for f in filas:
        por.setdefault(f["tarea"], [0, 0])
        por[f["tarea"]][0] += f["acierta"]
        por[f["tarea"]][1] += 1
    res = {"aciertos": [ac, len(filas)], "por_tarea": por, "pruebas": filas}
    (AQUI / "percepcion-resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in filas:
        print(f["prueba"], f["tarea"], f["respuesta"], "→", f["dice"], "ok" if f["acierta"] else "MAL", f["pude_oir"])
    print("aciertos", ac, "de", len(filas), por)


if __name__ == "__main__":
    {"montar": montar, "revelar": revelar}[sys.argv[1]]()

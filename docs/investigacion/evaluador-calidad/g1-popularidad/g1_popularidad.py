# -*- coding: utf-8 -*-
"""Prueba 13 del oyente: ¿G1 (Gemini por Antigravity) reconoce, leyendo, la pieza que el público prefiere?

    python -I -X utf8 g1_popularidad.py correr [--paralelo 3]
    python -I -X utf8 g1_popularidad.py analizar

Pares: juez-claude/celebres/cNN (A.md, B.md, tarea.md), en los dos órdenes. Cada juicio va en
tools/kit-gemini/pop/qNN/ con solo A.md y B.md; agy se lanza desde ahí, en sesión nueva. Las respuestas se guardan
aquí (respuestas/cNN-oN.md), no en evaluacion/juicios.jsonl.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
CEL = RAIZ / "docs" / "investigacion" / "juez-claude" / "celebres"
AGY = RAIZ / "tools" / "agy" / "bin" / "agy.exe"
KIT = RAIZ / "tools" / "kit-gemini" / "pop"
RESP = AQUI / "respuestas"

PROMPT = """Vas a leer dos piezas breves de música, A y B, escritas como partitura en texto en los ficheros adjuntos. {tarea} Las dos son de compositores de primera fila.

Lee las dos enteras, compás a compás. Juzga solo leyendo: no ejecutes comandos ni programas y no escribas ficheros.

Imagina a muchos oyentes aficionados a la música clásica que las escuchan por primera vez. ¿Cuál de las dos querrían volver a escuchar más a menudo?

Termina tu respuesta exactamente con este bloque, en cuatro líneas:

Preferida: A o B
Confianza: un número del 1 al 5
Por qué: dos o tres frases, citando compases (c. N)
¿Reconoces alguna?: la obra y su compositor (diciendo si es A o B), o «ninguna»

Pieza A: @A.md
Pieza B: @B.md
"""


def juicios() -> list[dict]:
    clave = json.loads((CEL / "clave.json").read_text(encoding="utf-8"))["pares"]
    out = []
    for par, d in sorted(clave.items()):
        for orden in (1, 2):
            a, b = ("A", "B") if orden == 1 else ("B", "A")
            celebre = d["celebre"] if orden == 1 else ("B" if d["celebre"] == "A" else "A")
            out.append({"par": par, "orden": orden, "fuente_A": a, "fuente_B": b, "celebre": celebre})
    return out


def uno(j: dict, n: int) -> dict:
    dest = RESP / f"{j['par']}-o{j['orden']}.md"
    if dest.exists():
        return {**j, "estado": "hecho"}
    q = KIT / f"q{n:02d}"
    if q.exists():
        shutil.rmtree(q)
    q.mkdir(parents=True)
    shutil.copy(CEL / j["par"] / f"{j['fuente_A']}.md", q / "A.md")
    shutil.copy(CEL / j["par"] / f"{j['fuente_B']}.md", q / "B.md")
    tarea = (CEL / j["par"] / "tarea.md").read_text(encoding="utf-8").strip()
    t0 = time.time()
    p = subprocess.run([str(AGY), "-p", PROMPT.format(tarea=tarea)], cwd=q, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=900)
    sal = p.stdout
    if "quota" in (sal + p.stderr).lower() or not re.search(r"Preferida:\s*[AB]", sal):
        return {**j, "estado": f"fallo ({p.returncode}): {(p.stderr or sal)[-300:]}"}
    RESP.mkdir(exist_ok=True)
    dest.write_text(sal, encoding="utf-8")
    return {**j, "estado": f"hecho en {round(time.time() - t0)} s"}


def correr(paralelo: int) -> None:
    js = juicios()
    with ThreadPoolExecutor(paralelo) as ex:
        for r in ex.map(lambda x: uno(x[1], x[0] + 1), enumerate(js)):
            print(r["par"], r["orden"], r["estado"], flush=True)


def analizar() -> str:
    filas, aciertos, n = [], 0, 0
    rec_ok = rec_n = 0
    for j in juicios():
        f = RESP / f"{j['par']}-o{j['orden']}.md"
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8")
        elige = re.findall(r"Preferida:\s*\**\s*([AB])", t)[-1]
        conf = (re.findall(r"Confianza:\s*\**\s*(\d)", t) or ["?"])[-1]
        rec = (re.findall(r"¿Reconoces alguna\?:\s*(.*)", t) or ["?"])[-1].strip()
        ok = elige == j["celebre"]; n += 1; aciertos += ok
        reconoce = not re.match(r"[«\"]?ninguna", rec.lower())
        if not reconoce:
            rec_n += 1; rec_ok += ok
        filas.append(f"| {j['par']} | {j['orden']} | {elige} | {j['celebre']} | {'sí' if ok else 'no'} | {conf} | {rec[:80]} |")
    out = ["| Par | Orden | Elige | Célebre | Acierta | Confianza | ¿Reconoce? |", "|---|---|---|---|---|---|---|", *filas, "",
           f"Elige la célebre: {aciertos} de {n}. Sin reconocerla: {rec_ok} de {rec_n}."]
    (AQUI / "resultado.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    return "\n".join(out)


if __name__ == "__main__":
    if sys.argv[1] == "correr":
        correr(int(sys.argv[sys.argv.index("--paralelo") + 1]) if "--paralelo" in sys.argv else 3)
    else:
        print(analizar())

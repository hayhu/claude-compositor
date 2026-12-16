# -*- coding: utf-8 -*-
"""Juez de texto G2: el mismo prompt neutro que G1, pero con un modelo Gemini por la API de AI Studio (nivel gratuito).

    python -I docs/investigacion/juez-gemini/g2.py correr <fase> [--modelo gemini-3.8-flash] [--paralelo 2] [--max N]
    python -I docs/investigacion/juez-gemini/g2.py analizar               # fase 2 (maestro frente a menor) de G2

- Por qué: la cuota semanal de Gemini en Antigravity (G1) se agotó el 16-12-2026 hasta el 22-12; la clave gratuita de
  AI Studio del usuario da otros modelos (Flash; los Pro no entran en el nivel gratuito). G2 es otro juez: no hereda la
  validez de G1 y tiene que pasar la fase 2 (maestro frente a menor, `lote-anclaje.json`) antes de usarse.
- Nivel gratuito: 20 peticiones al día por modelo y proyecto en los Flash (`GenerateRequestsPerDayPerProjectPerModel-
  FreeTier`); los 429 de ese tipo paran el lote. G3 = Gemma 4 31B (`--modelo gemma-4-31b-it --juez G3`), otro juez.
- La clave se lee de la variable `GEMINI_API_KEY` (entorno o registro del usuario); nunca se imprime ni se escribe.
- Mismo prompt que G1 (`prompt.md`), con las piezas dentro del mensaje en vez de adjuntas; mismo kit (A-completa.md y
  B-completa.md del examen, normalizado si la clave lo dice), mismo lote (`lote-<fase>.json` de G1).
- Respuestas en `respuestas-g2/<modelo>/<encargo>/<ronda>/pNN-oN.md`; registro común con juez `G2`, familia gemini,
  modelo = el de la API.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import g1  # noqa: E402

RAIZ = g1.RAIZ
J = g1.J
JUEZ = "G2"   # se cambia con --juez (G3: Gemma 4 31B)
_lock = threading.Lock()
_parar = threading.Event()


def _clave() -> str:
    k = os.environ.get("GEMINI_API_KEY")
    if not k:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
            k = winreg.QueryValueEx(h, "GEMINI_API_KEY")[0]
    return k.strip()


def prompt(enc: str, a: str, b: str) -> str:
    t = g1.texto_prompt(1, enc)
    t = t.replace("escritas como partitura en texto en los\nficheros adjuntos", "escritas como partitura en texto más abajo")
    t = t.replace("en los ficheros adjuntos", "más abajo")
    t = t.split("Pieza A: @A.md")[0].rstrip()
    return f"{t}\n\n===== Pieza A =====\n{a}\n\n===== Pieza B =====\n{b}\n"


def llamar(modelo: str, texto: str, segundos: int = 600) -> tuple[str, str]:
    body = json.dumps({"contents": [{"role": "user", "parts": [{"text": texto}]}],
                       "generationConfig": {"temperature": 1.0}}).encode()
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent", data=body,
        headers={"x-goog-api-key": _clave(), "Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=segundos))
    except urllib.error.HTTPError as e:
        return "", f"HTTP {e.code} " + " ".join(e.read().decode(errors="replace").split())[:2000]
    except Exception as e:  # tiempo, red
        return "", f"{type(e).__name__}"
    partes = d.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    return "".join(p.get("text", "") for p in partes if not p.get("thought")), ""


def ruta_respuesta(j: dict, modelo: str) -> Path:
    p, o = j["par"].split("/")
    return AQUI / "respuestas-g2" / modelo / j["encargo"] / j["ronda"] / f"{p}-{o}.md"


def registrado(j: dict) -> bool:
    global JUEZ
    jid = f"{j['kit']}#orden{j['orden']}/{JUEZ}-{j['par'].split('/')[0]}"
    return any(x["id"] == jid for x in J.leer())


def uno(j: dict, modelo: str) -> dict:
    if _parar.is_set():
        return {**j, "estado": "pendiente (cuota)"}
    if registrado(j):
        return {**j, "estado": "ya registrado"}
    src = Path(j["src"])
    texto = prompt(j["encargo"], (src / "A-completa.md").read_text(encoding="utf-8"),
                   (src / "B-completa.md").read_text(encoding="utf-8"))
    r = {"mejor": None}
    sal = ""
    for intento in range(4):
        if _parar.is_set():
            return {**j, "estado": "pendiente (cuota)"}
        t0 = time.time()
        sal, err = llamar(modelo, texto)
        if err.startswith("HTTP 429"):
            if "PerDay" in err or "per day" in err.lower():
                _parar.set()
                print(j["q"], "CUOTA DIARIA:", err[:300], flush=True)
                return {**j, "estado": "pendiente (cuota)"}
            print(j["q"], "429, espero 65 s", flush=True)
            time.sleep(65)
            continue
        if err:
            print(j["q"], "error:", err[:200], flush=True)
            time.sleep(10)
            continue
        r = J.leer_respuesta(sal)
        print(j["q"], j["encargo"], j["par"], f"{round(time.time() - t0)} s", r["mejor"], r["confianza"], flush=True)
        if r["mejor"]:
            break
    if not sal:
        return {**j, "estado": "sin respuesta"}
    dst = ruta_respuesta(j, modelo)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(sal, encoding="utf-8")
    if not r["mejor"]:
        return {**j, "estado": "sin respuesta"}
    with _lock:
        cmd = [sys.executable, "-m", "herramientas.juicios", "anotar", "--kit", j["kit"], "--juez", JUEZ,
               "--familia", "gemini", "--modelo", modelo, "--pregunta", "examen", "--nivel", "obra",
               "--orden", str(j["orden"]), "--a", j["A"], "--b", j["B"], "--respuesta", str(dst),
               "--fecha", time.strftime("%Y-%m-%d"), "--sufijo", f"{JUEZ}-{j['par'].split('/')[0]}"]
        p = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        if p.returncode:
            print("ERROR al anotar", j["q"], p.stdout, p.stderr, flush=True)
            return {**j, "estado": "error al anotar"}
    return {**j, "estado": "registrado", "mejor": r["mejor"]}


def correr(fase: str, modelo: str, paralelo: int, maximo: int | None) -> None:
    js = json.loads(g1.ruta_lote(fase).read_text(encoding="utf-8"))
    if maximo:
        js = js[:maximo]
    print(len(js), "juicios de", fase, "con", modelo, flush=True)
    with ThreadPoolExecutor(paralelo) as ex:
        res = list(ex.map(lambda j: uno(j, modelo), js))
    from collections import Counter
    print(dict(Counter(r["estado"] for r in res)))
    (AQUI / f"estado-g2-{fase}.json").write_text(
        json.dumps([{k: r[k] for k in ("q", "encargo", "ronda", "par", "A", "B", "estado")} for r in res],
                   ensure_ascii=False, indent=1), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="orden", required=True)
    c = sub.add_parser("correr")
    c.add_argument("fase")
    c.add_argument("--modelo", default="gemini-3.8-flash")
    c.add_argument("--paralelo", type=int, default=2)
    c.add_argument("--max", type=int)
    c.add_argument("--juez", default="G2")
    an = sub.add_parser("analizar")
    an.add_argument("--juez", default="G2")
    a = ap.parse_args()
    global JUEZ
    JUEZ = a.juez
    if a.orden == "correr":
        correr(a.fase, a.modelo, a.paralelo, a.max)
    else:
        print(g1.fase2(JUEZ))


if __name__ == "__main__":
    main()

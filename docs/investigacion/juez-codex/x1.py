# -*- coding: utf-8 -*-
"""Juez de texto X1 (Codex CLI, familia OpenAI) con el prompt neutro de G1: prueba pequeña de validez.

    python docs/investigacion/juez-codex/x1.py lote                     # escribe lote.json (12 juicios)
    python docs/investigacion/juez-codex/x1.py correr --orden 1 [--paralelo 3]
    python docs/investigacion/juez-codex/x1.py normalizar               # «obra (A)» → «A es obra» y reanota
    python docs/investigacion/juez-codex/x1.py analizar                 # → resultados.json (juez-codex-neutro.md)

- 6 pares maestro–menor del anclaje del examen (uno por encargo), tomados de los que G1 ya juzgó
  (`../juez-gemini/lote-anclaje.json`), en los dos órdenes.
- Cada juicio va en `tools/kit-codex/<hash>/qNN/` con solo `A.md` y `B.md` (copias de `A-completa.md` y
  `B-completa.md` del kit del examen). Ninguna ruta lleva «examen», «anclaje» ni nombres.
- Prompt: el de `../juez-gemini/prompt.md` tal cual, con el encargo y una frase añadida («No busques en internet ni
  ejecutes comandos; lee únicamente A.md y B.md»). Como Codex no tiene la sintaxis `@fichero` de agy, el texto de
  A.md y de B.md va en el prompt en lugar de `@A.md` y `@B.md` (lo mismo que hace agy al adjuntarlos).
- `codex exec -s read-only --ephemeral --skip-git-repo-check --json -c web_search=disabled -C <carpeta> -o <resp> -`:
  sin búsqueda web (verificado en los eventos), sin tocar `~/.codex/config.toml`.
- Respuesta en bruto en `respuestas/<encargo>/<ronda>/pNN-oN.md` y eventos en `eventos/…jsonl`; se anota con
  `herramientas.juicios anotar` (juez X1, familia openai, modelo codex, pregunta examen).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(AQUI.parent / "juez-gemini"))
from herramientas import juicios as J  # noqa: E402
import g1  # noqa: E402  (refs, encargo_juez)

KITS = RAIZ / "tools" / "kit-codex"
BASE = KITS / hashlib.sha1(b"x1-neutro-v1").hexdigest()[:8]
LOTE_G1 = AQUI.parent / "juez-gemini" / "lote-anclaje.json"
PROMPT_G1 = AQUI.parent / "juez-gemini" / "prompt.md"
JUEZ = "X1"
# Un par por encargo, de los que G1 juzgó coherentes y sin nombrar obra; el maestro va en A en orden 1 en
# tres de ellos y en B en los otros tres (para leer la primacía en la primera mitad).
PARES = [("lento-chelo", "anclaje-r2", "p05"), ("lento-violin", "anclaje-r1", "p02"),
         ("danza-compuesta", "anclaje-r2", "p02"), ("vals", "anclaje-r1", "p05"),
         ("rapido-brillante", "anclaje-r1", "p06"), ("neoclasico", "anclaje-r1", "p03")]
FRASE = "No busques en internet ni ejecutes comandos; lee únicamente A.md y B.md."
_lock = threading.Lock()


def lote() -> list[dict]:
    g = json.loads(LOTE_G1.read_text(encoding="utf-8"))
    out = []
    for enc, ronda, p in PARES:
        for o in (1, 2):
            x = next(j for j in g if j["encargo"] == enc and j["ronda"] == ronda and j["par"] == f"{p}/o{o}")
            out.append({k: x[k] for k in ("encargo", "ronda", "kit", "par", "orden", "A", "B", "src")} |
                       {"q_g1": x["q"]})
    for i, j in enumerate(out, 1):
        j["q"] = f"q{i:02d}"
    (AQUI / "lote.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def texto_prompt(enc: str, a: str, b: str) -> str:
    t = PROMPT_G1.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    t = t.replace("{encargo}", g1.encargo_juez(enc))
    viejo = "Juzga solo leyendo: no ejecutes comandos ni programas y no escribas ficheros."
    assert viejo in t
    t = t.replace(viejo, viejo + " " + FRASE)
    fin = "Pieza A: @A.md\nPieza B: @B.md"
    assert t.endswith(fin), t[-80:]
    return t[: -len(fin)] + f"Pieza A (A.md):\n\n{a.strip()}\n\nPieza B (B.md):\n\n{b.strip()}\n"


def codex() -> str:
    c = shutil.which("codex") or shutil.which("codex.cmd")
    assert c, "no encuentro codex"
    return c


def auditar(eventos: str) -> dict:
    """Busca en los eventos JSONL: búsquedas web, órdenes ejecutadas, ficheros, tokens."""
    web = cmds = otros = 0
    uso = {}
    for l in eventos.splitlines():
        try:
            e = json.loads(l)
        except json.JSONDecodeError:
            continue
        it = e.get("item") or {}
        tipo = it.get("type", "")
        if e.get("type") == "item.completed":
            if tipo == "web_search":
                web += 1
            elif tipo == "command_execution":
                cmds += 1
            elif tipo not in ("agent_message", "reasoning"):
                otros += 1
        if e.get("type") == "turn.completed":
            for k, v in (e.get("usage") or {}).items():
                uso[k] = uso.get(k, 0) + v
    return {"web_search": web, "ordenes": cmds, "otros_items": otros, "web_en_texto": "web_search" in eventos,
            "uso": uso}


def ruta_resp(j: dict) -> Path:
    p, o = j["par"].split("/")
    return AQUI / "respuestas" / j["encargo"] / j["ronda"] / f"{p}-{o}.md"


def registrado(j: dict) -> bool:
    jid = f"{j['kit']}#orden{j['orden']}/{JUEZ}-{j['par'].split('/')[0]}"
    return any(x["id"] == jid for x in J.leer())


def uno(j: dict, segundos: int) -> dict:
    if registrado(j):
        return {**j, "estado": "ya registrado"}
    d = BASE / j["q"]
    d.mkdir(parents=True, exist_ok=True)
    for f in d.iterdir():
        f.unlink()
    shutil.copyfile(Path(j["src"]) / "A-completa.md", d / "A.md")
    shutil.copyfile(Path(j["src"]) / "B-completa.md", d / "B.md")
    prompt = texto_prompt(j["encargo"], (d / "A.md").read_text(encoding="utf-8"),
                          (d / "B.md").read_text(encoding="utf-8"))
    out = KITS / "salidas" / f"{j['q']}.md"   # fuera de la carpeta del juez
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    cmd = [codex(), "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check", "--color", "never",
           "--json", "-c", "web_search=disabled", "-C", str(d), "-o", str(out), "-"]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=segundos)
        rc, ev, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        rc, ev, err = "tiempo", (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (
            e.stdout or ""), ""
    s = round(time.time() - t0)
    evd = AQUI / "eventos" / j["encargo"] / j["ronda"]
    evd.mkdir(parents=True, exist_ok=True)
    p, o = j["par"].split("/")
    (evd / f"{p}-{o}.jsonl").write_text(ev, encoding="utf-8")
    if err.strip():
        (evd / f"{p}-{o}.stderr.txt").write_text(err[-5000:], encoding="utf-8")
    au = auditar(ev)
    dst = ruta_resp(j)
    dst.parent.mkdir(parents=True, exist_ok=True)
    texto = out.read_text(encoding="utf-8", errors="replace") if out.exists() else ""
    dst.write_text(texto, encoding="utf-8")
    res = J.leer_respuesta(texto)
    info = {**j, "rc": rc, "segundos": s, **au, "mejor": res["mejor"], "confianza": res["confianza"]}
    print(j["q"], j["encargo"], j["par"], rc, f"{s} s", res["mejor"], res["confianza"],
          f"web={au['web_search']} ordenes={au['ordenes']}", flush=True)
    if not res["mejor"]:
        return {**info, "estado": "sin respuesta"}
    with _lock:
        cmd = [sys.executable, "-m", "herramientas.juicios", "anotar", "--kit", j["kit"], "--juez", JUEZ,
               "--familia", "openai", "--modelo", "codex", "--pregunta", "examen", "--nivel", "obra",
               "--orden", str(j["orden"]), "--a", j["A"], "--b", j["B"], "--respuesta", str(dst),
               "--fecha", time.strftime("%Y-%m-%d"), "--sufijo", f"{JUEZ}-{p}"]
        pr = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        if pr.returncode:
            print("ERROR al anotar", j["q"], pr.stdout, pr.stderr, flush=True)
            return {**info, "estado": "error al anotar"}
    return {**info, "estado": "registrado"}


def correr(orden: int, paralelo: int, segundos: int) -> None:
    js = [j for j in json.loads((AQUI / "lote.json").read_text(encoding="utf-8")) if j["orden"] == orden]
    print(len(js), "juicios en", BASE, flush=True)
    with ThreadPoolExecutor(paralelo) as ex:
        res = list(ex.map(lambda j: uno(j, segundos), js))
    est = AQUI / "estado.json"
    viejo = json.loads(est.read_text(encoding="utf-8")) if est.exists() else []
    nuevo = {r["q"]: r for r in viejo}
    for r in res:
        if r["estado"] != "ya registrado":
            nuevo[r["q"]] = {k: v for k, v in r.items() if k != "src"}
    est.write_text(json.dumps(sorted(nuevo.values(), key=lambda r: r["q"]), ensure_ascii=False, indent=1),
                   encoding="utf-8")


_RE_LETRA_FIN = re.compile(r"^(\W*¿?\s*Reconoces alguna\s*\??\W*:\s*)(.+?)\s*\(([AB])\)\s*\.?\s*$", re.M | re.I)


def normalizar() -> None:
    """Codex escribe «¿Reconoces alguna?: obra, compositor (A)»; el parser de juicios.py busca la letra delante
    («A es …») y lo marca como «reconocimiento dudoso». Se guarda el bruto en pNN-oN.bruto.md y la línea se
    reescribe como «A es obra, compositor». Luego se quitan las entradas X1 del registro y se vuelven a anotar."""
    lot = json.loads((AQUI / "lote.json").read_text(encoding="utf-8"))
    todos = [x for x in J.leer() if x["juez"] != JUEZ]
    J.escribir(todos)
    for j in lot:
        dst = ruta_resp(j)
        bruto = dst.with_suffix(".bruto.md")
        if not bruto.exists():
            shutil.copyfile(dst, bruto)
        t = bruto.read_text(encoding="utf-8")
        n = _RE_LETRA_FIN.sub(lambda m: f"{m.group(1)}{m.group(3)} es {m.group(2)}", t)
        dst.write_text(n, encoding="utf-8")
        p = j["par"].split("/")[0]
        cmd = [sys.executable, "-m", "herramientas.juicios", "anotar", "--kit", j["kit"], "--juez", JUEZ,
               "--familia", "openai", "--modelo", "codex", "--pregunta", "examen", "--nivel", "obra",
               "--orden", str(j["orden"]), "--a", j["A"], "--b", j["B"], "--respuesta", str(dst),
               "--fecha", time.strftime("%Y-%m-%d"), "--sufijo", f"{JUEZ}-{p}"]
        pr = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        print(j["q"], "cambiada" if n != t else "igual", pr.returncode, pr.stdout.strip()[:160], pr.stderr.strip()[-200:])


def analizar() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    R = g1.refs()
    reg = {x["id"]: x for x in J.leer()}
    est = {r["q"]: r for r in json.loads((AQUI / "estado.json").read_text(encoding="utf-8"))}
    filas = []
    for j in json.loads((AQUI / "lote.json").read_text(encoding="utf-8")):
        p = j["par"].split("/")[0]
        x = reg.get(f"{j['kit']}#orden{j['orden']}/{JUEZ}-{p}")
        g = reg.get(f"{j['kit']}#orden{j['orden']}/G1-{p}")
        if not x:
            continue
        papel = lambda pid: R[(j["encargo"], pid)]["papel"]  # noqa: E731
        e = est.get(j["q"], {})
        filas.append({"q": j["q"], "encargo": j["encargo"], "par": j["par"], "A": j["A"], "B": j["B"],
                      "maestro_en": "A" if papel(j["A"]) == "maestro" else "B",
                      "x1": "A" if x["ganador"] == j["A"] else "B", "x1_maestro": papel(x["ganador"]) == "maestro",
                      "conf": x["confianza"], "reconoce": x["reconoce"], "motivo": x["motivo"],
                      "g1": "A" if g["ganador"] == j["A"] else "B", "g1_maestro": papel(g["ganador"]) == "maestro",
                      "segundos": e.get("segundos"), "uso": e.get("uso"), "web": e.get("web_search"),
                      "ordenes": e.get("ordenes")})
    print(json.dumps(filas, ensure_ascii=False, indent=1))
    n = len(filas)
    print("juicios", n, "maestro", sum(f["x1_maestro"] for f in filas), "elige A", sum(f["x1"] == "A" for f in filas),
          "acuerdo G1", sum(f["x1_maestro"] == f["g1_maestro"] for f in filas))
    por = {}
    for f in filas:
        por.setdefault((f["encargo"], f["par"].split("/")[0]), []).append(f)
    dob = [v for v in por.values() if len(v) == 2]
    coh = [v for v in dob if v[0]["x1_maestro"] == v[1]["x1_maestro"]]
    print("pares", len(dob), "coherentes", len(coh), "coherentes con el maestro", sum(v[0]["x1_maestro"] for v in coh))
    tok = {}
    for f in filas:
        for k, v in (f["uso"] or {}).items():
            tok[k] = tok.get(k, 0) + v
    print("tokens", tok, "minutos", round(sum(f["segundos"] or 0 for f in filas) / 60, 1),
          "web", sum(f["web"] or 0 for f in filas), "ordenes", sum(f["ordenes"] or 0 for f in filas))
    (AQUI / "resultados.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="accion", required=True)
    sub.add_parser("lote")
    c = sub.add_parser("correr")
    c.add_argument("--orden", type=int, required=True)
    c.add_argument("--paralelo", type=int, default=3)
    c.add_argument("--segundos", type=int, default=1500)
    sub.add_parser("analizar")
    sub.add_parser("normalizar")
    a = ap.parse_args()
    if a.accion == "lote":
        for j in lote():
            print(j["q"], j["encargo"], j["par"], j["A"], j["B"])
    elif a.accion == "correr":
        correr(a.orden, a.paralelo, a.segundos)
    elif a.accion == "normalizar":
        normalizar()
    else:
        analizar()

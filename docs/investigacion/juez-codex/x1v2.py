# -*- coding: utf-8 -*-
"""Juez X1 (Codex CLI), segunda prueba: prompt variante 2 (`prompt-x1-v2.md`) y pares difíciles.

    python docs/investigacion/juez-codex/x1v2.py lote                   # escribe lote-v2.json (12 juicios)
    python docs/investigacion/juez-codex/x1v2.py correr [--paralelo 3]  # lanza los que falten, normaliza y anota
    python docs/investigacion/juez-codex/x1v2.py analizar               # → resultados-v2.json

- 2 juicios: el par p04 de lento-chelo del anclaje (Müller, menor, frente a Viardot), que G1 falló en o2.
- 10 juicios: 5 pares de m24-r1 (nuestra obra frente a una referencia real) que G1 juzgó en los dos órdenes; los cinco
  son pares en que G1 y J2 no coinciden, y dos son contra el menor.
- Mismo montaje que `x1.py` (carpetas neutras `tools/kit-codex/<hash>/qNN/`, `codex exec` de solo lectura, efímero,
  `-c web_search=disabled`, texto de A y B dentro del prompt). Solo cambia la línea «¿Reconoces alguna?».
- La respuesta en bruto se guarda en `respuestas/v2/…/pNN-oN.bruto.md`; la registrada, con «(A)» al final
  reescrito como «A es …» (la misma normalización de `x1.py`), en `pNN-oN.md`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import x1  # noqa: E402  (auditar, codex, _RE_LETRA_FIN, J, g1, RAIZ)

J, g1, RAIZ = x1.J, x1.g1, x1.RAIZ
BASE = x1.KITS / hashlib.sha1(b"x1-neutro-v2").hexdigest()[:8]
PROMPT = AQUI / "prompt-x1-v2.md"
LOTE = AQUI / "lote-v2.json"
ESTADO = AQUI / "estado-v2.json"
JUEZ = "X1"
LOTE_M24 = AQUI.parent / "juez-gemini" / "lote-m24.json"
# (encargo, ronda, par, fichero de G1)
PARES = [("lento-chelo", "anclaje-r2", "p04", x1.LOTE_G1),        # el fallo de G1 (Müller frente a Viardot)
         ("lento-chelo", "m24-r1", "p01", LOTE_M24),              # Brahms op. 7/3
         ("lento-chelo", "m24-r1", "p03", LOTE_M24),              # Viardot
         ("lento-violin", "m24-r1", "p02", LOTE_M24),             # Claribel (menor)
         ("lento-violin", "m24-r1", "p03", LOTE_M24),             # Brahms op. 6/5
         ("danza-compuesta", "m24-r1", "p03", LOTE_M24)]          # Burgmüller (menor)
_lock = threading.Lock()


def texto_prompt(enc: str, a: str, b: str) -> str:
    t = PROMPT.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    t = t.replace("{encargo}", g1.encargo_juez(enc))
    t = t.replace("{A}", a.strip()).replace("{B}", b.strip()) + "\n"
    # Comprobación: idéntico al de la variante 1 salvo la línea «¿Reconoces alguna?»
    v1 = x1.texto_prompt(enc, a, b)
    d1 = [l for l in v1.splitlines() if l not in t.splitlines()]
    d2 = [l for l in t.splitlines() if l not in v1.splitlines()]
    assert len(d1) == len(d2) == 1 and d1[0].startswith("¿Reconoces") and d2[0].startswith("¿Reconoces"), (d1, d2)
    return t


def lote() -> list[dict]:
    out = []
    for enc, ronda, p, fich in PARES:
        g = json.loads(fich.read_text(encoding="utf-8"))
        for o in (1, 2):
            x = next(j for j in g if j["encargo"] == enc and j["ronda"] == ronda and j["par"] == f"{p}/o{o}")
            out.append({k: x[k] for k in ("encargo", "ronda", "kit", "par", "orden", "A", "B", "src")} |
                       {"q_g1": x["q"]})
    for i, j in enumerate(out, 1):
        j["q"] = f"q{i:02d}"
    LOTE.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def ruta_resp(j: dict) -> Path:
    p, o = j["par"].split("/")
    return AQUI / "respuestas" / "v2" / j["encargo"] / j["ronda"] / f"{p}-{o}.md"


def jid(j: dict, juez: str = JUEZ) -> str:
    return f"{j['kit']}#orden{j['orden']}/{juez}-{j['par'].split('/')[0]}"


def uno(j: dict, segundos: int) -> dict:
    if any(x["id"] == jid(j) for x in J.leer()):
        return {**j, "estado": "ya registrado"}
    d = BASE / j["q"]
    d.mkdir(parents=True, exist_ok=True)
    for f in d.iterdir():
        f.unlink()
    shutil.copyfile(Path(j["src"]) / "A-completa.md", d / "A.md")
    shutil.copyfile(Path(j["src"]) / "B-completa.md", d / "B.md")
    prompt = texto_prompt(j["encargo"], (d / "A.md").read_text(encoding="utf-8"),
                          (d / "B.md").read_text(encoding="utf-8"))
    out = x1.KITS / "salidas" / f"v2-{j['q']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    cmd = [x1.codex(), "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check", "--color", "never",
           "--json", "-c", "web_search=disabled", "-C", str(d), "-o", str(out), "-"]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=segundos)
        rc, ev, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        rc, ev, err = "tiempo", (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (
            e.stdout or ""), ""
    s = round(time.time() - t0)
    p, o = j["par"].split("/")
    evd = AQUI / "eventos" / "v2" / j["encargo"] / j["ronda"]
    evd.mkdir(parents=True, exist_ok=True)
    (evd / f"{p}-{o}.jsonl").write_text(ev, encoding="utf-8")
    if err.strip():
        (evd / f"{p}-{o}.stderr.txt").write_text(err[-5000:], encoding="utf-8")
    au = x1.auditar(ev)
    dst = ruta_resp(j)
    dst.parent.mkdir(parents=True, exist_ok=True)
    bruto = out.read_text(encoding="utf-8", errors="replace") if out.exists() else ""
    dst.with_suffix(".bruto.md").write_text(bruto, encoding="utf-8")
    norm = x1._RE_LETRA_FIN.sub(lambda m: f"{m.group(1)}{m.group(3)} es {m.group(2)}", bruto)
    dst.write_text(norm, encoding="utf-8")
    res = J.leer_respuesta(norm)
    info = {**j, "rc": rc, "segundos": s, **au, "mejor": res["mejor"], "confianza": res["confianza"],
            "reconoce": res["reconoce"], "normalizada": norm != bruto}
    print(j["q"], j["encargo"], j["par"], rc, f"{s} s", res["mejor"], res["confianza"], res["reconoce"],
          f"web={au['web_search']} ordenes={au['ordenes']}", flush=True)
    if not res["mejor"]:
        return {**info, "estado": "sin respuesta"}
    with _lock:
        c = [sys.executable, "-m", "herramientas.juicios", "anotar", "--kit", j["kit"], "--juez", JUEZ,
             "--familia", "openai", "--modelo", "codex", "--pregunta", "examen", "--nivel", "obra",
             "--orden", str(j["orden"]), "--a", j["A"], "--b", j["B"], "--respuesta", str(dst),
             "--fecha", time.strftime("%Y-%m-%d"), "--sufijo", f"{JUEZ}-{p}"]
        pr = subprocess.run(c, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        if pr.returncode:
            print("ERROR al anotar", j["q"], pr.stdout, pr.stderr, flush=True)
            return {**info, "estado": "error al anotar"}
    return {**info, "estado": "registrado"}


def correr(paralelo: int, segundos: int) -> None:
    js = json.loads(LOTE.read_text(encoding="utf-8"))
    print(len(js), "juicios en", BASE, flush=True)
    with ThreadPoolExecutor(paralelo) as ex:
        res = list(ex.map(lambda j: uno(j, segundos), js))
    viejo = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else []
    nuevo = {r["q"]: r for r in viejo}
    for r in res:
        if r["estado"] != "ya registrado":
            nuevo[r["q"]] = {k: v for k, v in r.items() if k != "src"}
    ESTADO.write_text(json.dumps(sorted(nuevo.values(), key=lambda r: r["q"]), ensure_ascii=False, indent=1),
                      encoding="utf-8")


def analizar() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    R = g1.refs()
    todos = J.leer()
    reg = {x["id"]: x for x in todos}
    j2 = {x["id"]: x for x in todos if x["juez"] == "J2"}
    est = {r["q"]: r for r in json.loads(ESTADO.read_text(encoding="utf-8"))}
    filas = []
    for j in json.loads(LOTE.read_text(encoding="utf-8")):
        p = j["par"].split("/")[0]
        x, g = reg.get(jid(j)), reg.get(jid(j, "G1"))
        if not x:
            continue
        z = j2.get(f"{j['kit']}#{j['par']}")
        papel = lambda pid: R[(j["encargo"], pid)]["papel"] if pid.startswith("real:") else "nuestra"  # noqa: E731
        lado = lambda gan: None if gan is None else ("A" if gan == j["A"] else "B")  # noqa: E731
        e = est.get(j["q"], {})
        filas.append({"q": j["q"], "encargo": j["encargo"], "ronda": j["ronda"], "par": j["par"], "A": j["A"],
                      "B": j["B"], "x1": lado(x["ganador"]), "x1_gana": x["ganador"],
                      "x1_papel": papel(x["ganador"]), "conf": x["confianza"], "reconoce": x["reconoce"],
                      "motivo": x["motivo"], "valido": x["valido"], "g1": lado(g["ganador"]),
                      "g1_gana": g["ganador"], "g1_motivo": g["motivo"],
                      "j2_gana": z["ganador"] if z else None,
                      "segundos": e.get("segundos"), "uso": e.get("uso"), "web": e.get("web_search"),
                      "ordenes": e.get("ordenes"), "otros": e.get("otros_items")})
    print(json.dumps(filas, ensure_ascii=False, indent=1))
    n = len(filas)
    print("juicios", n, "elige A", sum(f["x1"] == "A" for f in filas),
          "acuerdo G1", sum(f["x1_gana"] == f["g1_gana"] for f in filas),
          "nombra", sum(bool(f["motivo"]) for f in filas))
    por = {}
    for f in filas:
        por.setdefault((f["encargo"], f["ronda"], f["par"].split("/")[0]), []).append(f)
    for k, v in por.items():
        print(k, [f["x1_gana"] for f in v], "coherente" if len({f["x1_gana"] for f in v}) == 1 else "INCOHERENTE",
              "| G1", [f["g1_gana"] for f in v], "| J2", [f["j2_gana"] for f in v])
    m24 = [f for f in filas if f["ronda"].startswith("m24")]
    print("m24: nuestra obra gana", sum(f["x1_papel"] == "nuestra" for f in m24), "de", len(m24),
          "| estricto:", sum(f["x1_papel"] == "nuestra" for f in m24 if f["motivo"] != "atribuye una obra"), "de",
          sum(f["motivo"] != "atribuye una obra" for f in m24),
          "| G1:", sum(f["g1_gana"].endswith("@m24") for f in m24),
          "| J2:", sum((f["j2_gana"] or "").endswith("@m24") for f in m24))
    tok = {}
    for f in filas:
        for k, v in (f["uso"] or {}).items():
            tok[k] = tok.get(k, 0) + v
    print("tokens", tok, "minutos", round(sum(f["segundos"] or 0 for f in filas) / 60, 1),
          "seg", [f["segundos"] for f in filas],
          "web", sum(f["web"] or 0 for f in filas), "ordenes", sum(f["ordenes"] or 0 for f in filas),
          "otros", sum(f["otros"] or 0 for f in filas))
    (AQUI / "resultados-v2.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="accion", required=True)
    sub.add_parser("lote")
    c = sub.add_parser("correr")
    c.add_argument("--paralelo", type=int, default=3)
    c.add_argument("--segundos", type=int, default=1500)
    sub.add_parser("analizar")
    a = ap.parse_args()
    if a.accion == "lote":
        for j in lote():
            print(j["q"], j["encargo"], j["ronda"], j["par"], j["A"], j["B"])
    elif a.accion == "correr":
        correr(a.paralelo, a.segundos)
    else:
        analizar()

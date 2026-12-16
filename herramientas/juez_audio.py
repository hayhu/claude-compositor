"""Juez de audio reutilizable: Antigravity CLI (Gemini) compara dos grabaciones A/B, a ciegas, solo escuchando.

    python herramientas/juez_audio.py lote <lote.json> [--paralelo 3] [--segundos 240]
    python herramientas/juez_audio.py par <x.mp3> <y.mp3> --salida <res.json> [--juicios 2]
    python herramientas/juez_audio.py resumen <resultados.json>

Un lote es una lista JSON de juicios {"id", "A", "B", "clave": {"A": nombre, "B": nombre}, …} (lo genera, por
ejemplo, `banco_flip_stay.py kit-audio`). Cada juicio:
- va en su carpeta neutra `tools/agy-k/<lote>/<id>/` (sin nombres de obra ni de variante), con `A.mp3` y `B.mp3`
  normalizados a −18 LUFS y sin metadatos (ffmpeg), enteros;
- se lanza con `tools/agy/bin/agy.exe -p "<prompt> … @A.mp3 … @B.mp3"` desde esa carpeta, en una sesión nueva,
  con un límite de 4 minutos; el prompt es el de `docs/investigacion/jueces-audio/gemini/prompt-juez-audio.md`
  («juzga solo escuchando: no ejecutes comandos»), sin plan ni títulos;
- deja `salida.txt` y `error.txt`; la respuesta (JSON) se cruza con la clave en `<lote>-resultados.json`, junto
  al lote (la clave nunca entra en la carpeta del juicio).
No toca la configuración ni la sesión de agy. Validación y límites: `docs/investigacion/panel-jueces.md`
(oye forma, regresos, contraste y cima; no oye el bajo; prefiere la producción sin sala: su veredicto solo vale
entre versiones con la MISMA producción; sus marcas de tiempo no localizan compases).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
AGY = RAIZ / "tools" / "agy" / "bin" / "agy.exe"
KITS = RAIZ / "tools" / "agy-k"
PROMPT = RAIZ / "docs" / "investigacion" / "jueces-audio" / "gemini" / "prompt-juez-audio.md"


def texto_prompt() -> str:
    t = PROMPT.read_text(encoding="utf-8").split("---", 1)[1].strip()
    return t + "\n\nGrabación A: @A.mp3\nGrabación B: @B.mp3\n"


def preparar(src: Path, dst: Path):
    if dst.exists():
        return
    ff = shutil.which("ffmpeg") or "ffmpeg"
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(src), "-af", "loudnorm=I=-18:TP=-1.5:LRA=11",
                    "-ar", "44100", "-b:a", "192k", "-map_metadata", "-1", str(dst)], check=True)


def lanzar(carpeta: Path, segundos: int = 240) -> dict:
    sal = carpeta / "salida.txt"
    if sal.exists() and sal.stat().st_size > 20:
        return {"carpeta": str(carpeta), "rc": 0, "segundos": 0, "previo": True}
    t0 = time.time()
    with open(sal, "w", encoding="utf-8") as fo, open(carpeta / "error.txt", "w", encoding="utf-8") as fe:
        p = subprocess.Popen([str(AGY), "-p", texto_prompt()], cwd=carpeta, stdout=fo, stderr=fe,
                             stdin=subprocess.DEVNULL)
        try:
            rc = p.wait(timeout=segundos)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
            rc = "tiempo"
            fe.write(f"\nTIEMPO AGOTADO ({segundos} s)\n")
    return {"carpeta": str(carpeta), "rc": rc, "segundos": round(time.time() - t0)}


def leer(carpeta: Path) -> dict:
    f = carpeta / "salida.txt"
    t = f.read_text(encoding="utf-8", errors="replace") if f.exists() else ""
    for m in re.finditer(r"\{", t):              # el primer objeto completo que tenga el veredicto
        frag = t[m.start():]
        fin = frag.rfind("}")
        while fin > 0:
            try:
                x = json.loads(frag[:fin + 1])
                if isinstance(x, dict) and "mejor_composicion" in x:
                    return x
                break
            except json.JSONDecodeError:
                fin = frag.rfind("}", 0, fin)
    return {}


def resultado(j: dict, x: dict) -> dict:
    mejor = str(x.get("mejor_composicion") or "").strip()
    elegido = j["clave"].get(mejor) if mejor in ("A", "B") else ("iguales" if x else None)
    comp = x.get("composicion") or {}
    suma = {k: sum(s for s in (comp.get(k) or {}).values() if isinstance(s, (int, float))) for k in "AB"}
    prod = x.get("produccion") or {}
    return {**{k: v for k, v in j.items() if k not in ("A", "B")}, "valido": bool(x), "mejor": mejor,
            "elegido": elegido, "misma_musica": x.get("misma_musica"), "confianza": x.get("confianza"),
            "reconoce": x.get("reconoces_alguna"),
            "suma_composicion": {j["clave"]["A"]: suma["A"], j["clave"]["B"]: suma["B"]},
            "produccion": {j["clave"]["A"]: prod.get("A"), j["clave"]["B"]: prod.get("B")},
            "diferencias": x.get("diferencias_oidas")}


def lote(ruta: Path, paralelo: int = 3, segundos: int = 240, reintentos: int = 1) -> Path:
    js = json.loads(ruta.read_text(encoding="utf-8"))
    base = KITS / ("k-" + hashlib.sha1(str(ruta.resolve()).encode()).hexdigest()[:6])
    for j in js:
        d = base / j["id"]
        d.mkdir(parents=True, exist_ok=True)
        preparar(Path(j["A"]), d / "A.mp3")
        preparar(Path(j["B"]), d / "B.mp3")
    print(len(js), "juicios en", base, flush=True)

    def uno(j):
        d = base / j["id"]
        for k in range(reintentos + 1):
            info = lanzar(d, segundos)
            if leer(d):
                break
            (d / "salida.txt").replace(d / f"salida-fallida-{k}.txt")
        print(j["id"], info.get("rc"), f"{info.get('segundos')} s", "ok" if leer(d) else "SIN RESPUESTA", flush=True)
        return info

    with ThreadPoolExecutor(paralelo) as ex:
        infos = list(ex.map(uno, js))
    res = [{**resultado(j, leer(base / j["id"])), **{"rc": i.get("rc"), "segundos": i.get("segundos")}}
           for j, i in zip(js, infos)]
    sal = ruta.with_name(ruta.stem + "-resultados.json")
    sal.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    bruto = ruta.parent / "respuestas"
    bruto.mkdir(exist_ok=True)
    for j in js:
        f = base / j["id"] / "salida.txt"
        if f.exists():
            shutil.copy2(f, bruto / f"{j['id']}.txt")
    print("resultados en", sal)
    return sal


def par(x: Path, y: Path, salida: Path, juicios: int = 2, paralelo: int = 2, segundos: int = 240) -> Path:
    """Dos grabaciones, `juicios` juicios alternando el orden (A = x en los pares)."""
    js = [{"id": f"q{k + 1:02d}", "A": str(x if k % 2 == 0 else y), "B": str(y if k % 2 == 0 else x),
           "clave": {"A": "x" if k % 2 == 0 else "y", "B": "y" if k % 2 == 0 else "x"}} for k in range(juicios)]
    salida.parent.mkdir(parents=True, exist_ok=True)
    ruta = salida.with_suffix(".lote.json")
    ruta.write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
    return lote(ruta, paralelo, segundos)


def resumen(ruta: Path):
    rs = json.loads(ruta.read_text(encoding="utf-8"))
    por = {}
    for r in rs:
        por.setdefault(r.get("par", "x/y"), []).append(r)
    for p, v in por.items():
        el = [r["elegido"] for r in v]
        print(p, el, "conf", [r["confianza"] for r in v])


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    a1 = sub.add_parser("lote")
    a1.add_argument("lote", type=Path)
    a1.add_argument("--paralelo", type=int, default=3)
    a1.add_argument("--segundos", type=int, default=240)
    a2 = sub.add_parser("par")
    a2.add_argument("x", type=Path)
    a2.add_argument("y", type=Path)
    a2.add_argument("--salida", type=Path, required=True)
    a2.add_argument("--juicios", type=int, default=2)
    a3 = sub.add_parser("resumen")
    a3.add_argument("resultados", type=Path)
    a = ap.parse_args(argv)
    if a.orden == "lote":
        lote(a.lote, a.paralelo, a.segundos)
    elif a.orden == "par":
        par(a.x, a.y, a.salida, a.juicios)
    else:
        resumen(a.resultados)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

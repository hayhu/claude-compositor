# -*- coding: utf-8 -*-
"""Prueba 17: idiolecto (y eventos para el AMT) de los pares de revisiones de autor de Bach.

    python -I -X utf8 revisiones-autor/medir.py      # escribe prueba17-idiolecto.json y ../amt/eventos-autor.json
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "amt"))
import eventos as ev  # noqa: E402
sys.path.insert(0, str(ev.RAIZ))
from herramientas import expectativa as e, idiolecto as I  # noqa: E402
sys.path.insert(0, str(AQUI.parent / "oyente"))
from oyente import tonalidad  # noqa: E402


def linea(notas, alta=True):
    """Voz extrema en cada ataque; dura hasta el ataque siguiente."""
    por_t = {}
    for t, d, h in notas:
        por_t.setdefault(t, []).append(h)
    ts = sorted(por_t)
    out = []
    for k, t in enumerate(ts):
        h = (max if alta else min)(por_t[t])
        fin = ts[k + 1] if k + 1 < len(ts) else t + 1
        out.append(e.Nota(t / 4, (fin - t) / 4, h))
    return out


def pares():
    for d in sorted(AQUI.iterdir()):
        if not d.is_dir() or not d.name.startswith("bach"):
            continue
        filas = [l for l in (d / "fuente.md").read_text(encoding="utf-8").splitlines() if l.startswith("| `BWV") and ".zip" in l]
        sel = {}
        for l in filas:
            f = re.search(r"`([^`]+)`", l).group(1); papel = l.split("|")[2].strip()
            m = re.search(r"cc\. (\d+)[–-](\d+)", l.split("|")[-2])
            if papel.startswith(("primera", "versión definitiva")):
                sel["primera" if papel.startswith("primera") else "definitiva"] = (d / f, *(map(int, m.groups()) if m else (None, None)))
        yield d.name, sel


def main():
    ltm_m = e.Modelo(e.ORDEN_MAX).entrenar(e.cargar_corpus(avisar=lambda *a: None)[0])
    ltm_b = e.Modelo(e.ORDEN_MAX).entrenar(I._bajos_corpus())
    res, eventos = {}, {}
    for nombre, sel in pares():
        r = {}
        for papel, (zipf, a, b) in sel.items():
            notas = ev.de_musicxml(zipf, a, b)
            ton, may = tonalidad([h for _, _, h in notas])
            mel = e.Melodia(f"{nombre}-{papel}", linea(notas, True), ton, may)
            baj = e.Melodia(f"{nombre}-{papel}-b", linea(notas, False), ton, may)
            r[papel] = {"mel": I.idiolecto(mel, ltm_m), "bajo": I.idiolecto(baj, ltm_b),
                        "compases": (b - a + 1) if a else None, "negras": max(t + d for t, d, _ in notas) - notas[0][0]}
            eventos[f"{nombre}|{papel}"] = ev.a_eventos(notas)
        res[nombre] = r
        print(nombre, {k: (round(v["mel"], 3), round(v["bajo"], 3), v["negras"]) for k, v in r.items()}, flush=True)
    (AQUI / "prueba17-idiolecto.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (AQUI.parent / "amt" / "eventos-autor.json").write_text(json.dumps(eventos), encoding="utf-8")


if __name__ == "__main__":
    main()

"""Monta un lote para juez_claude.py a partir de las claves del examen (solo lectura del kit).

Copia A-completa.md y B-completa.md de cada par a una carpeta de trabajo (fuera del repositorio) como A.md y B.md,
con un tarea.md que lleva el encargo tal como lo recibieron J2 y G1. Con --normalizar, quita las fugas de forma
(nombre y octava del solista en lento-chelo, marcas de metrónomo), como intruso.py; si la clave dice
`normalizado = true` (kits montados por `examen.py montar` desde el 16-12-2026, ya sin pistas:
docs/investigacion/kit-sin-pistas.md), el texto se copia tal cual, sin normalizar dos veces.

Uso:
  python -I -X utf8 docs/investigacion/juez-claude/montar_lote.py <nombre> <ronda...> [--normalizar] [--un-orden]
      [--encargos lento-chelo,vals] --destino <carpeta de trabajo>
  ronda: m24-r1, m25-r1, ext-mbd-r1… (se busca en todos los encargos que la tengan)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
from intruso import normalizar  # noqa: E402


def encargo_texto(prompts: Path) -> str:
    t = prompts.read_text(encoding="utf-8")
    m = re.search(r"Encargo: (.*?)\. Las dos piezas", t)
    return m.group(1) if m else "una pieza breve"


def main(a: list[str]) -> None:
    nombre, resto = a[0], a[1:]
    norm = "--normalizar" in resto
    un_orden = "--un-orden" in resto
    destino = Path(resto[resto.index("--destino") + 1])
    solo = resto[resto.index("--encargos") + 1].split(",") if "--encargos" in resto else None
    rondas = [r for i, r in enumerate(resto) if not r.startswith("--")
              and (i == 0 or resto[i - 1] not in ("--destino", "--encargos"))]
    lote = []
    for clave in sorted((RAIZ / "examen" / "claves").glob("*/*.json")):
        enc, ronda = clave.parent.name, clave.stem
        if ronda not in rondas or (solo and enc not in solo):
            continue
        d = json.loads(clave.read_text(encoding="utf-8"))
        ya = bool(d.get("normalizado", False))
        texto_enc = encargo_texto(clave.with_suffix(".prompts.md"))
        for par, p in sorted(d["pares"].items()):
            if un_orden and p["orden"] != 1:
                continue
            src = RAIZ / d["carpeta"] / par
            q = f"q{len(lote) + 1:02d}"
            carpeta = destino / nombre / q
            carpeta.mkdir(parents=True, exist_ok=True)
            for lado in "AB":
                t = (src / f"{lado}-completa.md").read_text(encoding="utf-8")
                if norm and not ya:
                    t = normalizar(t, enc, p[lado])
                (carpeta / f"{lado}.md").write_text(t, encoding="utf-8")
            (carpeta / "tarea.md").write_text(
                f"Las dos responden al mismo encargo: {texto_enc}. Están transportadas a la misma tonalidad.\n",
                encoding="utf-8")
            lote.append({"encargo": enc, "ronda": ronda, "kit": d["kit"], "par": par, "orden": p["orden"],
                         "A": p["A"], "B": p["B"], "src": str(src), "q": q, "carpeta": str(carpeta),
                         "normalizado": "kit" if ya else "intruso" if norm else "no"})
    (AQUI / f"lote-{nombre}.json").write_text(json.dumps(lote, ensure_ascii=False, indent=1), encoding="utf-8")
    print(nombre, len(lote), "juicios")


if __name__ == "__main__":
    main(sys.argv[1:])

"""Resultados del experimento 3 (ver ../resultados.md, Experimento 3).

    python -I -X utf8 docs/calibracion-discriminacion/exp3/evaluar_exp3.py

Lee `respuestas/<código>-<condición>[-inv].md` (bloque «Mejor:» u «Original:», y «¿Reconoces
alguna?»), devuelve la elección a las letras del kit (las `-inv` se leyeron con A y B cambiadas) y
la compara con la clave. Un juicio que dice reconocer una de las dos obras se descarta.
"""
from __future__ import annotations

import base64
import json
import re
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CONDICIONES = ["base", "prof", "ej", "de", "aut", "abc", "abc-aut", "png"]
NOMBRE = {"base": "A, base", "prof": "D, lectura profunda", "ej": "E, ejemplos resueltos", "de": "D+E",
          "aut": "F, autenticidad", "abc": "G, ABC", "abc-aut": "G+F, ABC y autenticidad", "png": "R, imagen"}


# Revisadas a mano (ver ../resultados.md, Experimento 3): juicios que nombran la obra correcta y la
# señalan en la letra del original. Solo estos usan la memoria. Los que nombran la obra pero señalan
# la imitación, o nombran otra obra, se cuentan como juicios normales.
IDENTIFICADAS = {
    "Q10-abc", "Q10-aut-inv", "Q10-base", "Q10-de-inv", "Q10-de", "Q10-ej-inv", "Q10-ej", "Q10-png-inv",
    "Q10-png", "Q10-prof-inv", "Q16-ej", "Q28-png-inv", "Q38-aut", "Q40-abc", "Q40-aut", "Q40-base-inv",
    "Q40-de-inv", "Q40-de", "Q40-ej-inv", "Q40-ej", "Q40-prof-inv", "Q40-prof",
}
# Pares cuya obra casi todos los jueces reconocen (op. 19 n.º 6 de Mendelssohn y op. 6 n.º 1 de Chopin).
MUY_CONOCIDOS = {"Q10", "Q40"}


def clave() -> dict:
    return json.loads(base64.b64decode((AQUI / "clave.b64").read_text()))


def leer(f: Path) -> dict | None:
    t = f.read_text(encoding="utf-8")
    m = re.search(r"^\s*\**(?:Mejor|Original)\**\s*:\s*\**\s*([AB])\b", t, re.M)
    if not m:
        return None
    rec = re.search(r"¿Reconoces alguna\?\**\s*:\s*\**\s*(.*)", t)
    texto_rec = rec.group(1).strip() if rec else ""
    conf = re.search(r"Confianza\**\s*:\s*\**\s*(\d)", t)
    return {"eleccion": m.group(1), "reconocida": bool(texto_rec) and not texto_rec.lower().startswith("ninguna"),
            "rec": texto_rec, "confianza": int(conf.group(1)) if conf else None}


def main() -> int:
    k = clave()
    prueba = sorted((c for c, v in k.items() if v["grupo"] == "prueba"), key=lambda c: int(k[c]["id"][2:]))
    tabla = defaultdict(dict)
    for cond in CONDICIONES:
        for c in prueba:
            for orden in ("", "-inv"):
                f = AQUI / "respuestas" / f"{c}-{cond}{orden}.md"
                if not f.exists():
                    continue
                r = leer(f)
                if r is None:
                    print("sin elección:", f.name)
                    continue
                e = r["eleccion"]
                if orden:
                    e = "B" if e == "A" else "A"
                r["kit"] = e
                r["identificada"] = f.stem in IDENTIFICADAS
                r["acierto"] = e == k[c]["esperado"]
                tabla[cond][(c, orden)] = r
    print(f"{'condición':28s} {'aciertos':>9s} {'sin recon.':>11s} {'sin ident.':>11s} {'4 pares':>9s} {'estables':>9s} {'recon.':>7s}")
    for cond in CONDICIONES:
        rs = tabla[cond]
        if not rs:
            continue
        n = len(rs)
        ok = sum(r["acierto"] for r in rs.values())
        limpios = [r for r in rs.values() if not r["reconocida"]]
        okl = sum(r["acierto"] for r in limpios)
        est = sum(1 for c in prueba if (c, "") in rs and (c, "-inv") in rs and rs[(c, "")]["kit"] == rs[(c, "-inv")]["kit"])
        pares = sum(1 for c in prueba if (c, "") in rs and (c, "-inv") in rs)
        sid = [r for r in rs.values() if not r["identificada"]]
        cuatro = [r for (c, _), r in rs.items() if c not in MUY_CONOCIDOS and not r["identificada"]]
        print(f"{NOMBRE[cond]:28s} {ok:>4d}/{n:<4d} {okl:>5d}/{len(limpios):<5d} "
              f"{sum(r['acierto'] for r in sid):>5d}/{len(sid):<5d} {sum(r['acierto'] for r in cuatro):>4d}/{len(cuatro):<4d} "
              f"{est:>4d}/{pares:<4d} {n - len(limpios):>5d}")
    print()
    print("Por par (letra elegida en el kit; * = acierto; r = dice reconocerla):")
    print(f"{'par':14s}" + "".join(f"{c:>10s}" for c in CONDICIONES if tabla[c]))
    for c in prueba:
        fila = f"{c} {k[c]['id']:5s} {k[c]['esperado']}   "
        for cond in CONDICIONES:
            if not tabla[cond]:
                continue
            s = ""
            for orden in ("", "-inv"):
                r = tabla[cond].get((c, orden))
                s += "-" if r is None else r["kit"] + ("*" if r["acierto"] else "") + ("r" if r["reconocida"] else "")
                s += " "
            fila += f"{s:>10s}"
        print(fila)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

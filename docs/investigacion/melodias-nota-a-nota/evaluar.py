"""Evaluación de los contrafácticos de una nota.

    python -I docs/investigacion/melodias-nota-a-nota/evaluar.py superficie   # → datos/superficie.json
    python -I docs/investigacion/melodias-nota-a-nota/evaluar.py juez         # respuestas/juez/Jkk.md → datos/juez.json
    python -I docs/investigacion/melodias-nota-a-nota/evaluar.py memoria      # respuestas/memoria/Dkk.md → datos/memoria.json
    python -I docs/investigacion/melodias-nota-a-nota/evaluar.py todo

Predicción (§7 del informe): si las notas decisivas lo son, los jueces separan el original de la versión
a (nota decisiva cambiada) más a menudo, o más, que de la versión b (nota de control cambiada).
"""
from __future__ import annotations

import base64
import json
import math
import re
import subprocess
import sys
import tomllib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
DATOS = AQUI / "datos"


def clave():
    return json.loads(base64.b64decode((DATOS / "clave.b64").read_text(encoding="ascii")).decode("utf-8"))


def ids():
    return [m["id"] for m in tomllib.loads((AQUI / "contrafacticos.toml").read_text(encoding="utf-8"))["melodia"]]


def fichas():
    d = tomllib.loads((RAIZ / "repertorio" / "temas" / "temas.toml").read_text(encoding="utf-8"))
    return {p["id"]: p for p in d["pieza"]}


def binom_una(k: int, n: int, p: float = 0.5) -> float:
    """P(X ≥ k), X ~ Bin(n, p)."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def signos(dif: list[float]) -> tuple[int, int, float]:
    """Prueba de signos bilateral: (positivos, negativos, p)."""
    pos = sum(1 for x in dif if x > 1e-9)
    neg = sum(1 for x in dif if x < -1e-9)
    n = pos + neg
    if n == 0:
        return 0, 0, 1.0
    p = min(1.0, 2 * binom_una(max(pos, neg), n))
    return pos, neg, p


# --------------------------------------------------------------------------- superficie

def superficie():
    fs = fichas()
    res = {}
    for id_ in ids():
        f = fs[id_]
        res[id_] = {}
        for v in "Oab":
            ly = AQUI / "versiones" / f"{id_}-{v}.ly"
            out = subprocess.run([sys.executable, str(RAIZ / "herramientas" / "superficie.py"), str(ly),
                                  "--tonalidad", f["tonalidad"], "--pulso", f["pulso"],
                                  "--melodia", "violin", "--bajo", "violin", "--json"],
                                 capture_output=True, text=True, encoding="utf-8", cwd=RAIZ)
            d = json.loads(out.stdout)
            res[id_][v] = {"puntuacion": d["puntuacion"], "posicion": d["posicion"],
                           "contrib": d["tramos"][0]["contrib"]}
    da = [res[i]["O"]["puntuacion"] - res[i]["a"]["puntuacion"] for i in res]
    db = [res[i]["O"]["puntuacion"] - res[i]["b"]["puntuacion"] for i in res]
    resumen = {
        "O_menos_a": da, "O_menos_b": db,
        "O_mayor_que_a": sum(x > 1e-9 for x in da), "O_mayor_que_b": sum(x > 1e-9 for x in db),
        "abs_O_a_media": sum(abs(x) for x in da) / len(da), "abs_O_b_media": sum(abs(x) for x in db) / len(db),
        "signos_absdif_a_menos_b": signos([abs(x) - abs(y) for x, y in zip(da, db)]),
        "signos_O_menos_a": signos(da), "signos_O_menos_b": signos(db),
    }
    (DATOS / "superficie.json").write_text(json.dumps({"por_melodia": res, "resumen": resumen}, ensure_ascii=False, indent=1),
                                           encoding="utf-8")
    print("superficie (puntuación; O − a | O − b):")
    for i in res:
        print(f"  {i:24s} O={res[i]['O']['puntuacion']:+.3f}  O−a={res[i]['O']['puntuacion'] - res[i]['a']['puntuacion']:+.3f}"
              f"  O−b={res[i]['O']['puntuacion'] - res[i]['b']['puntuacion']:+.3f}")
    print("  O > a en", resumen["O_mayor_que_a"], "de 12; O > b en", resumen["O_mayor_que_b"], "de 12")
    print(f"  |O−a| medio {resumen['abs_O_a_media']:.3f}; |O−b| medio {resumen['abs_O_b_media']:.3f};"
          f" |O−a| > |O−b| en {resumen['signos_absdif_a_menos_b']}")


# --------------------------------------------------------------------------- juez

RE_MEJOR = re.compile(r"Mejor:\s*\**\s*([AB])\b")
RE_CONF = re.compile(r"Confianza:\s*\**\s*(\d)")
RE_REC = re.compile(r"¿Reconoces alguna\?:?\s*\**\s*(.+)")


def bloques(txt: str):
    """Divide la respuesta de un lote en {Pn: texto}."""
    partes = re.split(r"^#+\s*(P\d)\b.*$", txt, flags=re.M)
    res = {}
    for i in range(1, len(partes) - 1, 2):
        res[partes[i]] = partes[i + 1]
    return res


def juez():
    cl = clave()["juez"]
    res = []
    for k in range(1, 13):
        ruta = AQUI / "respuestas" / "juez" / f"J{k:02d}.md"
        if not ruta.exists():
            continue
        bs = bloques(ruta.read_text(encoding="utf-8"))
        for p, txt in bs.items():
            c = cl.get(f"J{k:02d}/{p}")
            if c is None:
                continue
            m = RE_MEJOR.findall(txt)
            if not m:
                continue
            eleg = m[-1]
            conf = RE_CONF.findall(txt)
            rec = RE_REC.findall(txt)
            res.append({"lote": f"J{k:02d}", "par": p, **c, "eleccion": eleg, "acierto": eleg == c["original"],
                        "confianza": int(conf[-1]) if conf else None, "reconoce": rec[-1].strip() if rec else ""})
    (DATOS / "juez.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"juez D+E: {len(res)} juicios")
    for cond in "ab":
        xs = [r for r in res if r["cond"] == cond]
        k = sum(r["acierto"] for r in xs)
        print(f"  cond {cond}: elige el original {k}/{len(xs)}  (p unilateral frente a ½: {binom_una(k, len(xs)):.3f})")
    # por melodía: aciertos en a menos aciertos en b (dos órdenes cada uno)
    dif = []
    for i in ids():
        ka = sum(r["acierto"] for r in res if r["id"] == i and r["cond"] == "a")
        kb = sum(r["acierto"] for r in res if r["id"] == i and r["cond"] == "b")
        dif.append(ka - kb)
        print(f"  {i:24s} a {ka}/2  b {kb}/2")
    print("  por melodía, a − b: signos", signos(dif))
    # estabilidad: los dos órdenes coinciden en la pieza
    for cond in "ab":
        est = 0
        for i in ids():
            xs = [r for r in res if r["id"] == i and r["cond"] == cond]
            if len(xs) == 2 and xs[0]["acierto"] == xs[1]["acierto"]:
                est += 1
        print(f"  cond {cond}: los dos órdenes eligen la misma pieza en {est}/12")


# --------------------------------------------------------------------------- memoria

NOMBRE = re.compile(r"([A-G])(##|bb|#|b)?(-?\d)")
PCL = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ALT = {None: 0, "": 0, "#": 1, "b": -1, "##": 2, "bb": -2}


def midis(txt: str) -> list[int]:
    out = []
    for linea in txt.splitlines():
        if "Melodía" not in linea and not linea.strip().startswith("- "):
            continue
        for m in NOMBRE.finditer(linea.split(":", 1)[-1]):
            out.append(12 * (int(m.group(3)) + 1) + PCL[m.group(1)] + ALT[m.group(2)])
    return out


def memoria():
    cl = clave()
    notas = json.loads((DATOS / "notas.json").read_text(encoding="utf-8"))
    res = []
    for k in range(1, 13):
        ruta = AQUI / "respuestas" / "memoria" / f"D{k:02d}.md"
        if not ruta.exists():
            continue
        txt = ruta.read_text(encoding="utf-8")
        partes = re.split(r"^#+\s*(E\d\d-M\d)\b.*$", txt, flags=re.M)
        for i in range(1, len(partes) - 1, 2):
            item, cuerpo = partes[i], partes[i + 1]
            c = cl["memoria"].get(item)
            if c is None:
                continue
            real = [n[3] for n in notas[f"{c['id']}|{c['version']}"] if n[3] is not None]
            rec = midis(cuerpo)
            n = len(real)
            exact = sum(1 for x, y in zip(real, rec) if x == y) / n if rec else 0.0
            iv_r = [b - a for a, b in zip(real, real[1:])]
            iv_c = [b - a for a, b in zip(rec, rec[1:])]
            interv = sum(1 for x, y in zip(iv_r, iv_c) if x == y) / len(iv_r) if len(iv_c) else 0.0
            # la posición crítica: índices (en notas con altura) de los cambios a y b
            todas = notas[f"{c['id']}|{c['version']}"]
            idx_alt = [j for j, x in enumerate(todas) if x[3] is not None]
            crit = {}
            for v in "ab":
                pos = [idx_alt.index(j) for j in cl["cambios"][c["id"]][v] if j in idx_alt]
                crit[v] = all(p < len(rec) and rec[p] == real[p] for p in pos) if pos else None
            res.append({"item": item, **c, "notas": n, "reconstruidas": len(rec), "exactas": exact,
                        "intervalos": interv, "acierta_pos_a": crit["a"], "acierta_pos_b": crit["b"]})
    huellas = {}
    for k in range(1, 13):
        ruta = AQUI / "respuestas" / "memoria" / f"E{k:02d}.md"
        if ruta.exists():
            huellas[f"E{k:02d}"] = ruta.read_text(encoding="utf-8")
    (DATOS / "memoria.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"memoria: {len(res)} reconstrucciones")
    for v in "Oab":
        xs = [r for r in res if r["version"] == v]
        if xs:
            print(f"  versión {v}: alturas exactas {sum(r['exactas'] for r in xs) / len(xs):.3f}"
                  f" · intervalos {sum(r['intervalos'] for r in xs) / len(xs):.3f}"
                  f" · pos. a bien {sum(1 for r in xs if r['acierta_pos_a'])}/{len(xs)}"
                  f" · pos. b bien {sum(1 for r in xs if r['acierta_pos_b'])}/{len(xs)}")
    da, db = [], []
    for i in ids():
        g = {r["version"]: r["exactas"] for r in res if r["id"] == i}
        if set(g) == set("Oab"):
            da.append(g["O"] - g["a"])
            db.append(g["O"] - g["b"])
    print("  por melodía, O − a:", signos(da), "· O − b:", signos(db))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    que = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if que in ("superficie", "todo"):
        superficie()
    if que in ("juez", "todo"):
        juez()
    if que in ("memoria", "todo"):
        memoria()

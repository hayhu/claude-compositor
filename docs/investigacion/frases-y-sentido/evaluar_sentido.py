"""Partes 2 y 3b: consistencia entre los dos equipos de analistas y comparación real / nuestra.

    python docs/investigacion/frases-y-sentido/evaluar_sentido.py

Lee datos/sentido/respuestas/{X,Y}-Sn.json y la clave (datos/sentido/clave.b64). Empareja las frases
de X y de Y por solapamiento (IoU >= 0,5 en compases) y mide:
- acuerdo en los límites (F1, tolerancia de medio compás);
- acuerdo en función, gesto y relación (porcentaje y kappa de Cohen);
- diferencia media y correlación de valencia, activación, tensión y claridad;
- por grupo (reales / nuestras): claridad media, proporción de `repite`, de `ninguna_clara` y
  variedad de funciones y gestos.
Escribe datos/resultados-sentido.json.
"""
from __future__ import annotations

import base64
import json
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DIR = AQUI / "datos" / "sentido"


def pos(p, B):
    return float(p["compas"]) + (float(p["tiempo"]) - 1) / B


def cargar(eq, s):
    d = json.loads((DIR / "respuestas" / f"{eq}-{s}.json").read_text(encoding="utf-8"))
    return d


def kappa(a, b):
    n = len(a)
    if not n:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def pearson(x, y):
    if len(x) < 3 or statistics.pstdev(x) == 0 or statistics.pstdev(y) == 0:
        return float("nan")
    return statistics.correlation(x, y)


def entropia(c):
    n = sum(c.values())
    return -sum(v / n * math.log2(v / n) for v in c.values() if v)


def main():
    clave = json.loads(base64.b64decode((DIR / "clave.b64").read_text()))
    res = {"piezas": {}, "grupos": {}}
    acumulado = defaultdict(lambda: defaultdict(list))
    for s in sorted(clave, key=lambda k: int(k[1:])):
        X, Y = cargar("X", s), cargar("Y", s)
        todos = X["frases"] + Y["frases"]
        B = max(4, math.ceil(max(float(f[k]["tiempo"]) for f in todos for k in ("inicio", "fin"))))
        def tramos(d):
            out = []
            fr = d["frases"]
            for i, f in enumerate(fr):
                a = pos(f["inicio"], B)
                b = pos(fr[i + 1]["inicio"], B) if i + 1 < len(fr) else pos(f["fin"], B) + 1 / B
                out.append((a, max(b, a + 1 / B), f))
            return out
        tx, ty = tramos(X), tramos(Y)
        # límites
        lx = [a for a, _, _ in tx[1:]]
        ly = [a for a, _, _ in ty[1:]]
        usados, tp = set(), 0
        for a in lx:
            cand = [(abs(a - b), j) for j, b in enumerate(ly) if j not in usados and abs(a - b) <= 0.5]
            if cand:
                usados.add(min(cand)[1])
                tp += 1
        f1 = 2 * tp / (len(lx) + len(ly)) if lx or ly else 1.0
        # emparejar frases
        pares = []
        for a, b, f in tx:
            mejor = None
            for c, d, g in ty:
                inter = max(0.0, min(b, d) - max(a, c))
                union = max(b, d) - min(a, c)
                iou = inter / union if union else 0
                if mejor is None or iou > mejor[0]:
                    mejor = (iou, g)
            if mejor and mejor[0] >= 0.5:
                pares.append((f, mejor[1]))
        tipo = clave[s]["tipo"]
        fila = dict(obra=clave[s]["obra"], tipo=tipo, frases_X=len(tx), frases_Y=len(ty), f1_limites=round(f1, 2),
                    emparejadas=len(pares))
        for campo in ("funcion", "gesto", "relacion"):
            a = [p[0].get(campo) for p in pares]
            b = [p[1].get(campo) for p in pares]
            fila[f"acuerdo_{campo}"] = round(sum(x == y for x, y in zip(a, b)) / len(pares), 2) if pares else None
            acumulado[tipo][campo + "_a"] += a
            acumulado[tipo][campo + "_b"] += b
            acumulado["todas"][campo + "_a"] += a
            acumulado["todas"][campo + "_b"] += b
        for campo in ("valencia", "activacion", "tension", "claridad"):
            a = [float(p[0].get(campo, 0)) for p in pares]
            b = [float(p[1].get(campo, 0)) for p in pares]
            fila[f"dif_{campo}"] = round(statistics.mean(abs(x - y) for x, y in zip(a, b)), 2) if pares else None
            acumulado[tipo][campo + "_a"] += a
            acumulado[tipo][campo + "_b"] += b
            acumulado["todas"][campo + "_a"] += a
            acumulado["todas"][campo + "_b"] += b
        fr_all = [f for _, _, f in tx] + [f for _, _, f in ty]
        fila["claridad_media"] = round(statistics.mean(float(f["claridad"]) for f in fr_all), 2)
        fila["repite"] = round(sum(f.get("relacion") == "repite" for f in fr_all) / len(fr_all), 2)
        fila["ninguna_clara"] = round(sum(f.get("funcion") == "ninguna_clara" for f in fr_all) / len(fr_all), 2)
        fila["compases_por_frase"] = round((tx[-1][1] - tx[0][0] + ty[-1][1] - ty[0][0]) / (len(tx) + len(ty)), 2)
        res["piezas"][s] = fila
        for k in ("f1_limites", "claridad_media", "repite", "ninguna_clara", "compases_por_frase"):
            acumulado[tipo]["_" + k].append(fila[k])
        acumulado[tipo]["_funciones"] += [f["funcion"] for f in fr_all]
        acumulado[tipo]["_gestos"] += [f["gesto"] for f in fr_all]
        acumulado[tipo]["_claridades"] += [float(f["claridad"]) for f in fr_all]
    for tipo, d in acumulado.items():
        g = {}
        for campo in ("funcion", "gesto", "relacion"):
            a, b = d[campo + "_a"], d[campo + "_b"]
            g[f"acuerdo_{campo}"] = round(sum(x == y for x, y in zip(a, b)) / len(a), 2)
            g[f"kappa_{campo}"] = round(kappa(a, b), 2)
        for campo in ("valencia", "activacion", "tension", "claridad"):
            a, b = d[campo + "_a"], d[campo + "_b"]
            g[f"r_{campo}"] = round(pearson(a, b), 2)
            g[f"dif_{campo}"] = round(statistics.mean(abs(x - y) for x, y in zip(a, b)), 2)
        g["pares"] = len(d["funcion_a"])
        for k in ("f1_limites", "claridad_media", "repite", "ninguna_clara", "compases_por_frase"):
            if d.get("_" + k):
                g[k] = round(statistics.mean(d["_" + k]), 2)
        if d.get("_funciones"):
            g["funciones"] = dict(Counter(d["_funciones"]).most_common())
            g["gestos"] = dict(Counter(d["_gestos"]).most_common())
            g["entropia_funciones"] = round(entropia(Counter(d["_funciones"])), 2)
            g["entropia_gestos"] = round(entropia(Counter(d["_gestos"])), 2)
            g["claridad_<=2"] = round(sum(c <= 2 for c in d["_claridades"]) / len(d["_claridades"]), 2)
        res["grupos"][tipo] = g
    (AQUI / "datos" / "resultados-sentido.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for s, f in res["piezas"].items():
        print(s, json.dumps(f, ensure_ascii=False))
    for t, g in res["grupos"].items():
        print("\n==", t, json.dumps(g, ensure_ascii=False))


if __name__ == "__main__":
    main()

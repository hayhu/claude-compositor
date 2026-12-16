"""Parte 1: precisión y exhaustividad de los límites de frase frente al fraseo editorial.

    python -I docs/investigacion/frases-y-sentido/evaluar_segmentacion.py [--detalle]

Compara, con la verdad de datos/verdad.json (de fragmentos.py):
- el segmentador LLM (datos/segmentacion/Fnn.json), con solo `frase` y con `frase` + `inciso`;
- dos segmentadores de reglas hechos a mano: LBDM (Cambouropoulos 2001) y uno del estilo de
  Grouper (Temperley 2001): huecos + longitud ideal de 10 notas + paralelismo métrico, por
  programación dinámica;
- dos rejillas: un límite cada 2 y cada 4 compases (en la parte fuerte).
Tolerancias: medio compás (principal) y una negra. Emparejamiento uno a uno, por cercanía.
Escribe datos/resultados-segmentacion.json.
"""
from __future__ import annotations

import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from verdad import leer  # noqa: E402

DATOS = AQUI / "datos"


# ------------------------------------------------------------------ melodía (línea superior)
def melodia(v):
    _, notas, compases = leer(v["pieza"])
    t0 = compases[v["desde"]][0]
    t1 = t0 + v["duracion"]
    por_ataque = {}
    for n in notas:
        if n["st"] == v["pentagrama"] and t0 - 1e-9 <= n["t"] < t1 - 1e-9:
            if n["t"] not in por_ataque or n["midi"] > por_ataque[n["t"]]["midi"]:
                por_ataque[n["t"]] = n
    mel = [dict(t=round(n["t"] - t0, 6), dur=n["dur"], midi=n["midi"]) for _, n in sorted(por_ataque.items())]
    return mel


# ------------------------------------------------------------------ LBDM
def lbdm(mel, k=1.0):
    if len(mel) < 3:
        return []
    ioi = [mel[i + 1]["t"] - mel[i]["t"] for i in range(len(mel) - 1)]
    inter = [abs(mel[i + 1]["midi"] - mel[i]["midi"]) for i in range(len(mel) - 1)]
    resto = [max(0.0, mel[i + 1]["t"] - (mel[i]["t"] + mel[i]["dur"])) for i in range(len(mel) - 1)]

    def perfil(x):
        def r(a, b):
            return abs(a - b) / (a + b) if a + b > 0 else 0.0
        s = []
        for i in range(len(x)):
            izq = r(x[i - 1], x[i]) if i > 0 else 0.0
            der = r(x[i], x[i + 1]) if i + 1 < len(x) else 0.0
            s.append(x[i] * (izq + der))
        m = max(s) or 1.0
        return [v / m for v in s]

    p, o, rr = perfil(inter), perfil(ioi), perfil(resto)
    s = [0.25 * p[i] + 0.5 * o[i] + 0.25 * rr[i] for i in range(len(ioi))]
    umbral = statistics.mean(s) + k * statistics.pstdev(s)
    lim = []
    for i in range(len(s)):
        if s[i] > umbral and (i == 0 or s[i] >= s[i - 1]) and (i + 1 == len(s) or s[i] >= s[i + 1]):
            lim.append(mel[i + 1]["t"])
    return lim


# ------------------------------------------------------------------ Grouper (simplificado)
def grouper(mel, long_compas, ideal=10, peso_long=1.0, peso_par=0.5):
    n = len(mel)
    if n < 4:
        return []
    ioi = [mel[i + 1]["t"] - mel[i]["t"] for i in range(n - 1)]
    ooi = [max(0.0, mel[i + 1]["t"] - (mel[i]["t"] + mel[i]["dur"])) for i in range(n - 1)]
    media = statistics.mean(ioi) or 1.0
    # hueco antes de la nota j (j >= 1): IOI + silencio, relativo a la media, menos 1 (un hueco normal no suma)
    hueco = [0.0] + [(ioi[j - 1] + ooi[j - 1]) / media - 1.0 for j in range(1, n)]
    pos = [round(m["t"] % long_compas, 6) for m in mel]
    # mejor[j] = (puntuación, inicio anterior) de una segmentación cuyo último grupo empieza en j
    mejor = {0: (0.0, None)}
    for j in range(1, n + 1):  # j = n: final
        cand = []
        for i, (pi, _) in mejor.items():
            if i >= j:
                continue
            largo = j - i
            pen = peso_long * abs(math.log2(largo / ideal))
            g = hueco[j] if j < n else 0.0
            par = 0.0
            if j < n and i > 0 and pos[i] == pos[j]:
                par = peso_par
            cand.append((pi + g - pen + par, i))
        if cand:
            mejor[j] = max(cand)
    # reconstruir
    lim, j = [], n
    while j is not None and j > 0:
        i = mejor[j][1]
        if i is not None and i > 0:
            lim.append(mel[i]["t"])
        j = i
    return sorted(lim)


def rejilla(v, cada):
    ini = v["inicio_compas"]
    return [ini[str(c)] for c in range(1 + cada, max(map(int, ini)) + 1, cada)]


# ------------------------------------------------------------------ evaluación
def emparejar(pred, verdad, tol):
    pares = sorted((abs(p - g), i, j) for i, p in enumerate(pred) for j, g in enumerate(verdad) if abs(p - g) <= tol + 1e-9)
    usados_p, usados_g, aciertos = set(), set(), []
    for _, i, j in pares:
        if i not in usados_p and j not in usados_g:
            usados_p.add(i)
            usados_g.add(j)
            aciertos.append((i, j))
    return aciertos


def prf(tp, np_, ng):
    p = tp / np_ if np_ else 0.0
    r = tp / ng if ng else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return round(p, 3), round(r, 3), round(f, 3)


def momento(v, compas, tiempo):
    ini = v["inicio_compas"].get(str(int(compas)))
    if ini is None:
        return None
    return ini + (float(tiempo) - 1) * 0.25


def main():
    detalle = "--detalle" in sys.argv
    verdad = json.loads((DATOS / "verdad.json").read_text(encoding="utf-8"))
    sistemas = ["llm-frase", "llm-todo", "lbdm", "grouper", "cada-2", "cada-4"]
    tols = {"medio-compas": None, "negra": 0.25}
    tot = {(s, t): Counter() for s in sistemas for t in tols}
    por_frag = defaultdict(dict)
    errores = Counter()
    fallos_verdad = Counter()
    razones_fp = Counter()
    razones_tp = Counter()
    for cod, v in verdad.items():
        g = [d["t"] for d in v["limites"]]
        seg = json.loads((DATOS / "segmentacion" / f"{cod}.json").read_text(encoding="utf-8"))
        llm = []
        for l in seg["limites"]:
            t = momento(v, l["compas"], l["tiempo"])
            if t is not None and 0.125 < t < v["duracion"] - 0.125:
                llm.append((t, l))
        mel = melodia(v)
        pred = {
            "llm-frase": [t for t, l in llm if l.get("nivel") == "frase"],
            "llm-todo": [t for t, _ in llm],
            "lbdm": lbdm(mel),
            "grouper": grouper(mel, v["long_compas"]),
            "cada-2": rejilla(v, 2),
            "cada-4": rejilla(v, 4),
        }
        for tn, tol in tols.items():
            tol = v["long_compas"] / 2 if tol is None else tol
            for s in sistemas:
                ac = emparejar(pred[s], g, tol)
                tot[(s, tn)].update(tp=len(ac), np=len(pred[s]), ng=len(g))
                if tn == "medio-compas":
                    por_frag[cod][s] = dict(pred=len(pred[s]), verdad=len(g), f1=prf(len(ac), len(pred[s]), len(g))[2])
                    if s == "llm-todo":
                        acp = {i for i, _ in ac}
                        acg = {j for _, j in ac}
                        for i, (t, l) in enumerate(llm):
                            (razones_tp if i in acp else razones_fp).update(l.get("razones", []))
                        for j, d in enumerate(v["limites"]):
                            if j not in acg:
                                fallos_verdad.update(d["tipos"])
                        errores.update(fp=len(llm) - len(acp), fn=len(g) - len(acg))
    res = {"total": {}, "por_fragmento": por_frag}
    print(f"{'sistema':12} {'tolerancia':13} {'P':>6} {'R':>6} {'F1':>6}  (pred / verdad)")
    for (s, tn), c in tot.items():
        p, r, f = prf(c["tp"], c["np"], c["ng"])
        res["total"][f"{s}|{tn}"] = dict(P=p, R=r, F1=f, pred=c["np"], verdad=c["ng"], tp=c["tp"])
        print(f"{s:12} {tn:13} {p:6.2f} {r:6.2f} {f:6.2f}  ({c['np']} / {c['ng']})")
    res["errores_llm_todo"] = dict(errores)
    res["verdad_no_encontrada_por_tipo"] = dict(fallos_verdad)
    res["razones_aciertos"] = dict(razones_tp)
    res["razones_falsos"] = dict(razones_fp)
    print("\nLLM (frase + inciso), medio compás:", dict(errores))
    print("límites de la verdad que no ve, por tipo de marca:", dict(fallos_verdad))
    print("razones de los aciertos:", dict(razones_tp))
    print("razones de los falsos positivos:", dict(razones_fp))
    if detalle:
        print("\nPor fragmento (F1 a medio compás; pred/verdad):")
        for cod, d in por_frag.items():
            print(cod, verdad[cod]["pieza"], " ".join(f"{s}={x['f1']:.2f}({x['pred']}/{x['verdad']})" for s, x in d.items()))
    (DATOS / "resultados-segmentacion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__" and "--rejilla" not in sys.argv:
    main()


def fuera_de_rejilla():
    """Recall de cada sistema en los límites de la verdad que caen en la rejilla de 2 compases y en los que no."""
    verdad = json.loads((DATOS / "verdad.json").read_text(encoding="utf-8"))
    cuenta = defaultdict(Counter)
    for cod, v in verdad.items():
        tol = v["long_compas"] / 2
        g = [d["t"] for d in v["limites"]]
        r2 = rejilla(v, 2)
        seg = json.loads((DATOS / "segmentacion" / f"{cod}.json").read_text(encoding="utf-8"))
        llm = [momento(v, l["compas"], l["tiempo"]) for l in seg["limites"]]
        llm = [t for t in llm if t is not None and 0.125 < t < v["duracion"] - 0.125]
        mel = melodia(v)
        pred = {"llm-todo": llm, "lbdm": lbdm(mel), "grouper": grouper(mel, v["long_compas"]), "cada-2": r2}
        for s, p in pred.items():
            acg = {j for _, j in emparejar(p, g, tol)}
            for j, t in enumerate(g):
                clase = "en-rejilla" if any(abs(t - x) <= tol + 1e-9 for x in r2) else "fuera"
                cuenta[(s, clase)]["ng"] += 1
                cuenta[(s, clase)]["tp"] += j in acg
            # precisión de las predicciones fuera de la rejilla
            fuera = [x for x in p if not any(abs(x - y) <= tol + 1e-9 for y in r2)]
            acp = {i for i, _ in emparejar(fuera, g, tol)}
            cuenta[(s, "pred-fuera")]["np"] += len(fuera)
            cuenta[(s, "pred-fuera")]["tp"] += len(acp)
    out = {}
    for (s, clase), c in sorted(cuenta.items()):
        if clase == "pred-fuera":
            out[f"{s}|precision-fuera"] = (c["tp"], c["np"])
            print(f"{s:10} predicciones fuera de la rejilla: {c['tp']}/{c['np']} aciertan")
        else:
            out[f"{s}|recall-{clase}"] = (c["tp"], c["ng"])
            print(f"{s:10} recall {clase:10}: {c['tp']}/{c['ng']} = {c['tp'] / c['ng']:.2f}")
    return out


if __name__ == "__main__" and "--rejilla" in sys.argv:
    r = fuera_de_rejilla()
    (DATOS / "resultados-rejilla.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")

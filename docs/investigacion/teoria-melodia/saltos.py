"""Tipología de los saltos y control de las medidas nuevas frente a los rasgos del discriminador.

    python -I docs/investigacion/teoria-melodia/saltos.py     # (tras modelos.py) → datos/saltos.json

1. Cada salto ≥ 5 st dentro de una frase se clasifica por lo que hay antes y después, por su sentido
   respecto al centro de la tesitura, por su posición métrica, por la duración y la estabilidad de la
   nota de llegada. ¿Qué es el salto del maestro, si no es un arpegio ni una melodía compuesta?
2. Control: cada medida nueva se predice con los rasgos de superficie del discriminador (arpegio,
   saltos, saltos grandes, nota repetida, grados) en los maestros *sin par*; en los pares se compara
   lo que sobra (el residuo). Si el residuo sigue separando, la teoría ve algo nuevo.
"""
from __future__ import annotations

import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelos as MO  # noqa: E402

DATOS = MO.DATOS
EPS = MO.EPS


def fuerte(f: MO.Frag, i: int) -> bool:
    _, ini, lar = f.comp[f.bar[i]]
    pos = (f.t[i] - ini)
    nb = round(lar / f.u)
    return abs(pos) < EPS or (nb >= 4 and nb % 2 == 0 and abs(pos - lar / 2) < EPS)


def en_pulso(f: MO.Frag, i: int) -> bool:
    _, ini, _ = f.comp[f.bar[i]]
    x = (f.t[i] - ini) / f.u
    return abs(x - round(x)) < 1e-4


def mov(d: int) -> str:
    if d == 0:
        return "rep"
    if abs(d) <= 2:
        return "grado"
    if abs(d) <= 4:
        return "3a"
    return "salto"


def tipologia(f: MO.Frag) -> list[dict]:
    p, n = f.p, f.n
    centro = statistics.median(p)
    res = []
    for i in range(1, n):
        if f.corte[i]:
            continue
        d = p[i] - p[i - 1]
        if abs(d) < 5:
            continue
        s = 1 if d > 0 else -1
        # después
        if i + 1 >= n or f.corte[i + 1]:
            desp = "respira"
        else:
            e = p[i + 1] - p[i]
            m = mov(e)
            desp = "repite" if m == "rep" else f"{m}-{'vuelve' if e * s < 0 else 'sigue'}"
        if i - 1 == 0 or f.corte[i - 1]:
            antes = "inicio"
        else:
            e = p[i - 1] - p[i - 2]
            m = mov(e)
            antes = "repite" if m == "rep" else f"{m}-{'igual' if e * s > 0 else 'contrario'}"
        res.append({
            "id": f.id, "i": i, "iv": d,
            "sentido": "sube" if d > 0 else "baja",
            "centro": "hacia" if abs(p[i] - centro) < abs(p[i - 1] - centro) else "lejos",
            "despues": desp, "antes": antes,
            "llegada_fuerte": fuerte(f, i), "llegada_en_pulso": en_pulso(f, i),
            "salida_fuerte": fuerte(f, i - 1),
            "llegada_larga": f.dur[i] >= f.dur[i - 1] + EPS,
            "llegada_estable": f.nivel(i) == 0,
            "salida_estable": f.nivel(i - 1) == 0,
            "octava": abs(d) == 12,
            "tras_rep": i >= 2 and not f.corte[i - 1] and p[i - 1] == p[i - 2],
        })
    return res


CATS = {
    "sube": lambda s: s["sentido"] == "sube",
    "hacia el centro": lambda s: s["centro"] == "hacia",
    "baja hacia el centro": lambda s: s["sentido"] == "baja" and s["centro"] == "hacia",
    "sube hacia el centro": lambda s: s["sentido"] == "sube" and s["centro"] == "hacia",
    "sube y vuelve por grado": lambda s: s["sentido"] == "sube" and s["despues"] == "grado-vuelve",
    "después: vuelve por grado": lambda s: s["despues"] == "grado-vuelve",
    "después: sigue por grado": lambda s: s["despues"] == "grado-sigue",
    "después: repite la nota": lambda s: s["despues"] == "repite",
    "después: respira": lambda s: s["despues"] == "respira",
    "después: otro salto o 3.ª": lambda s: s["despues"].startswith(("salto", "3a")),
    "antes: grado en el mismo sentido (escala que salta)": lambda s: s["antes"] == "grado-igual",
    "antes: nota repetida": lambda s: s["antes"] == "repite",
    "antes: inicio de frase": lambda s: s["antes"] == "inicio",
    "llega a parte fuerte": lambda s: s["llegada_fuerte"],
    "sale de parte fuerte": lambda s: s["salida_fuerte"],
    "llega fuera del pulso": lambda s: not s["llegada_en_pulso"],
    "llega a nota más larga": lambda s: s["llegada_larga"],
    "llega a la tríada de tónica": lambda s: s["llegada_estable"],
    "sale de la tríada de tónica": lambda s: s["salida_estable"],
    "octava": lambda s: s["octava"],
}


def main() -> int:
    filas = json.loads((DATOS / "melodias.json").read_text(encoding="utf-8"))
    frags = {d["id"]: MO.Frag(d) for d in filas if len(d["notas"]) >= 8}
    grupo = {d["id"]: (d["grupo"] if d["grupo"] != "pastiche" else ("pastiche-val" if d.get("tipo") == "PV" else "pastiche"))
             for d in filas}
    res = json.loads((DATOS / "resultados.json").read_text(encoding="utf-8"))
    maestro_de = {}
    for d in filas:
        if d["grupo"] == "maestro":
            for c in d.get("pares", []):
                maestro_de[c] = d["id"]
    pares = res["pares_entrenamiento"] + res["pares_validacion"]
    tipos = {k: tipologia(f) for k, f in frags.items()}
    # ---- frecuencias por fragmento y comparación por pares
    def frac(k, cat):
        ss = tipos[k]
        return sum(CATS[cat](s) for s in ss) / len(ss) if ss else float("nan")

    def por_nota(k, cat):
        return sum(CATS[cat](s) for s in tipos[k]) / max(1, frags[k].n - 1)

    out = {"categorias": {}}
    print(f"{'categoría de salto ≥ 5 st':52} {'M':>6} {'P':>6} {'M>P':>4} {'M<P':>4} {'p':>6} | por nota: M  P  M>P M<P p")
    for cat in CATS:
        filas_cat = {}
        for nombre, fn in (("frac", frac), ("por_nota", por_nota)):
            difs, mm, pp = [], [], []
            for c in pares:
                a, b = fn(maestro_de[c], cat), fn(c, cat)
                if math.isnan(a) or math.isnan(b):
                    continue
                difs.append(a - b)
                mm.append(a)
                pp.append(b)
            filas_cat[nombre] = {"med_M": statistics.median(mm), "med_P": statistics.median(pp),
                                 "M>P": sum(x > 1e-9 for x in difs), "M<P": sum(x < -1e-9 for x in difs),
                                 "p": MO.perm_signos(difs), "n": len(difs)}
        out["categorias"][cat] = filas_cat
        a, b = filas_cat["frac"], filas_cat["por_nota"]
        print(f"{cat:52} {a['med_M']:6.2f} {a['med_P']:6.2f} {a['M>P']:4} {a['M<P']:4} {a['p']:6.3f} | "
              f"{b['med_M']:.3f} {b['med_P']:.3f} {b['M>P']:3} {b['M<P']:3} {b['p']:.3f}")
    # ---- control por residuo, con la regresión aprendida en los maestros sin par
    rasgos = {x["id"]: x["rasgos"] for x in json.loads((MO.DISC / "datos" / "rasgos.json").read_text(encoding="utf-8"))}
    med = json.loads((DATOS / "medidas.json").read_text(encoding="utf-8"))
    base = ["arpegio_frac", "saltos_grandes", "repeticion_nota", "saltos", "grados_conjuntos", "notas_por_pulso",
            "ambito"]
    con_par = set(maestro_de.values())
    libres = [d["id"] for d in filas if d["grupo"] == "maestro" and d["id"] not in con_par and d["id"] in rasgos
              and d["id"] in med]
    pares_r = [c for c in res["pares_entrenamiento"] if c in rasgos and maestro_de[c] in rasgos]
    pares_v = [c for c in res["pares_validacion"] if c in med]
    out["control"] = {}
    print("\ncontrol por residuo (regresión en", len(libres), "maestros sin par; base:", ", ".join(base), ")")
    print(f"{'medida':30} {'R2':>5} | ent M>P M<P p     ")
    for key in ["saltos_hacia_la_media", "inversion_tras_salto_hacia", "fuertes_por_grado", "cimas_por_compas",
                "corrientes_por_grado", "salto_anclado", "salto_anclado_delante", "hueco_rellenado", "inercia",
                "magnetismo", "valles_por_grado", "cambios_corriente_por_nota", "ganancia_dos_corrientes",
                "fuerzas_ganancia", "bits_larson+proximidad", "largas_por_grado", "dur_triada_tonica",
                "entropia_clases_dur", "saltos10_por_nota", "fuertes_por_grado_octava"]:
        xs = [k for k in libres if not math.isnan(med[k][key])]
        A = np.array([[rasgos[k][b] for b in base] + [1.0] for k in xs])
        y = np.array([med[k][key] for k in xs])
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        r2 = 1 - ((y - A @ coef) ** 2).sum() / max(1e-12, ((y - y.mean()) ** 2).sum())

        def resid(k):
            if k not in rasgos or math.isnan(med[k][key]):
                return float("nan")
            return med[k][key] - float(np.array([rasgos[k][b] for b in base] + [1.0]) @ coef)
        difs = [resid(maestro_de[c]) - resid(c) for c in pares_r]
        difs = [x for x in difs if not math.isnan(x)]
        o = {"R2_maestros": round(float(r2), 3), "M>P": sum(x > 0 for x in difs), "M<P": sum(x < 0 for x in difs),
             "p": MO.perm_signos(difs)}
        out["control"][key] = o
        print(f"{key:30} {r2:5.2f} | {o['M>P']:3} {o['M<P']:3} {o['p']:.4f}")
    # ---- medianas por grupo de las categorías clave (por nota)
    grupos = defaultdict(list)
    for k in frags:
        grupos[grupo[k]].append(k)
    out["grupos"] = {}
    print("\npor grupo (saltos ≥ 5 por nota y fracción):")
    for cat in ["hacia el centro", "sube y vuelve por grado", "después: repite la nota", "antes: nota repetida",
                "después: respira", "llega a parte fuerte", "sale de parte fuerte", "llega a nota más larga",
                "octava"]:
        out["grupos"][cat] = {g: statistics.median([frac(k, cat) for k in ks if tipos[k]]) for g, ks in grupos.items()}
        print(f"  {cat:40}", "  ".join(f"{g}={v:.2f}" for g, v in out["grupos"][cat].items()))
    (DATOS / "saltos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

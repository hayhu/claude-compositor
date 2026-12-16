"""Núcleo del evaluador de banda: el modelo congelado (JSON) y la puntuación de un fragmento ya medido.

    python -I docs/investigacion/evaluador-banda/banda.py exportar   # datos/modelo.pkl → repertorio/perfiles/

El modelo se elige y se ajusta en `modelos.py` (validación cruzada por compositor, solo con el entrenamiento).
Aquí se congela en JSON, sin pickle, para que `herramientas/evaluador.py` no dependa de las clases del estudio:
- por familia, dos multinomiales (tres clases: maestro, menor, LLM): «puntuacion» (el elegido por AUC) y
  «clases» (el elegido por exactitud en tres clases);
- la escala de cada familia (mediana y desviación de los maestros fuera de pliegue): z = 0 es el maestro
  típico, z < 0 es fuera de la banda (hacia el menor o hacia el LLM, según las probabilidades);
- la banda de cada rasgo: P10, P25, P50, P75 y P90 de los maestros del entrenamiento;
- el modelo de expectativa (LTM) entrenado solo con los maestros del entrenamiento.
"""
from __future__ import annotations

import gzip
import json
import math
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
MODELO = RAIZ / "repertorio" / "perfiles" / "evaluador-banda-modelo.json"
LTM = RAIZ / "repertorio" / "perfiles" / "evaluador-banda-ltm.json.gz"
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))
CLASES = ["maestro", "menor", "llm"]
AJUSTES = {"melodia": ["superficie", "bajo", "forma"], "textura": ["bajo", "capas"],
           "todas": ["superficie", "bajo", "capas", "forma"]}


# --------------------------------------------------------------------------- exportar

def exportar() -> None:
    import pickle
    sys.path.insert(0, str(AQUI))
    import modelos

    class _Despickle(pickle.Unpickler):     # modelos.py se ejecutó como __main__ al guardar
        def find_class(self, modulo, nombre):
            return getattr(modelos, nombre) if modulo == "__main__" else super().find_class(modulo, nombre)

    with open(AQUI / "datos" / "modelo.pkl", "rb") as fh:
        fin = _Despickle(fh).load()
    out = {"familias": {}, "banda": fin["banda"], "claves": fin["claves"], "valida": fin["valida"],
           "clases": CLASES, "ajustes": AJUSTES}
    for fam, usos in fin["familias"].items():
        out["familias"][fam] = {}
        for uso, x in usos.items():
            m = x["modelo"]
            assert m.tipo in ("b", "c1"), m.tipo
            claves = [c for c, s in zip(fin["claves"][fam], m.cols) if s]
            p = m.prep
            out["familias"][fam][uso] = {
                "nombre": x["nombre"], "tipo": m.tipo, "claves": claves,
                "med": p.med.tolist(), "c": p.c.tolist(), "s": p.s.tolist(), "lo": p.lo.tolist(), "hi": p.hi.tolist(),
                "usar": p.usar.tolist(), "W": m.W.tolist(), "escala": {"sd": x["escala"][0], "mediana": x["escala"][1]}}
    # medianas de cada grupo del entrenamiento (para decir a quién se parece un rasgo fuera de banda)
    filas = [f for f in json.loads((AQUI / "datos" / "rasgos.json").read_text(encoding="utf-8"))["filas"]
             if f.get("prueba") is False and f["grupo"] in CLASES]
    out["medianas"] = {}
    for c in {c for cl in fin["claves"].values() for c in cl}:
        out["medianas"][c] = {}
        for g in CLASES:
            v = [f["rasgos"][c] for f in filas if f["grupo"] == g and isinstance(f["rasgos"].get(c), (int, float))
                 and f["rasgos"][c] == f["rasgos"][c]]
            out["medianas"][c][g] = float(np.median(v)) if v else None
    gp = AQUI / "datos" / "guardia-percentiles.json"
    if gp.exists():
        g = json.loads(gp.read_text(encoding="utf-8"))
        out["guardia"] = {"lambda": g["lambda"], "escala": g["escala"], "percentiles": g["percentiles"],
                          "claves": g["claves"], "tope": 5.0}
    MODELO.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    ltms = pickle.loads((AQUI / "salida" / "_cache" / "ltm.pkl").read_bytes())
    LTM.write_bytes(gzip.compress(json.dumps(ltms["todos"].a_dict()).encode("utf-8")))
    print("->", MODELO, "y", LTM)


# --------------------------------------------------------------------------- cargar y puntuar

def cargar():
    from herramientas.expectativa import Modelo
    mod = json.loads(MODELO.read_text(encoding="utf-8"))
    ltm = Modelo.de_dict(json.loads(gzip.decompress(LTM.read_bytes()).decode("utf-8")))
    return mod, ltm


def _softmax(z):
    z = z - z.max()
    e = np.exp(z)
    return e / e.sum()


def _valor(r: dict, k: str) -> float:
    v = r.get(k)
    return np.nan if v is None or (isinstance(v, float) and math.isnan(v)) else float(v)


def recortado(r: dict, mod: dict, familia: str) -> dict:
    """Los rasgos de la familia recortados a P1–P99 del entrenamiento (la guardia: no extrapolar)."""
    g = mod.get("guardia")
    if not g:
        return r
    pc = g["percentiles"][familia]
    out = dict(r)
    for k, lo, hi in zip(g["claves"][familia], pc["lo"], pc["hi"]):
        v = _valor(r, k)
        if not math.isnan(v):
            out[k] = min(max(v, lo), hi)
    return out


def distancia_banda(r: dict, mod: dict, familia: str) -> float:
    """Σ de cuánto sale cada rasgo de P5–P95 de los maestros, en rangos intercuartílicos (tope 5 por rasgo)."""
    g = mod.get("guardia")
    if not g:
        return 0.0
    pc = g["percentiles"][familia]
    d = 0.0
    for k, p5, p95, iqr in zip(g["claves"][familia], pc["p5"], pc["p95"], pc["iqr"]):
        v = _valor(r, k)
        if not math.isnan(v):
            d += min(g["tope"], max(0.0, p5 - v, v - p95) / iqr)
    return d


def _prob(r: dict, m: dict) -> np.ndarray:
    x = np.array([_valor(r, k) for k in m["claves"]], float)
    med, c, s, lo, hi = (np.array(m[k]) for k in ("med", "c", "s", "lo", "hi"))
    usar = np.array(m["usar"], bool)
    xi = np.where(np.isnan(x), med, x)
    z = ((xi - c) / s)[usar]
    if m["tipo"] == "c1":
        b_lo = (np.maximum(0, lo - xi) / s)[usar]
        b_hi = (np.maximum(0, xi - hi) / s)[usar]
        z = np.concatenate([z, b_lo, b_hi])
    W = np.array(m["W"])
    return _softmax(np.concatenate([[1.0], z]) @ W)


def puntuar(r: dict, mod: dict, familias: list[str] | None = None) -> dict:
    """Por familia: z (0 = maestro típico; negativo = fuera de la banda), lado (hacia el menor o el LLM) y las
    probabilidades de las tres clases. Y por ajuste: la suma de z y la clase por producto de expertos."""
    res = {"familias": {}, "ajustes": {}}
    g = mod.get("guardia")
    lam = g["lambda"] if g else 0.0
    for fam in familias or list(mod["familias"]):
        u = mod["familias"][fam]
        rr = recortado(r, mod, fam)
        d = distancia_banda(r, mod, fam)
        p = _prob(rr, u["puntuacion"])
        lg = math.log(max(p[0], 1e-9) / max(1 - p[0], 1e-9)) - lam * d
        med, sd = (g["escala"][fam] if g else (u["puntuacion"]["escala"]["mediana"], u["puntuacion"]["escala"]["sd"]))
        z = (lg - med) / sd
        pc = _prob(rr, u["clases"])
        lpc = np.log(np.clip(pc, 1e-9, 1))
        lpc[0] -= lam * d
        res["familias"][fam] = {"z": z, "p_puntuacion": p.tolist(), "p_clases": pc.tolist(), "logp_clases": lpc.tolist(),
                                "distancia_banda": d, "lado": "menor" if p[1] >= p[2] else "llm"}
    for aj, fams in mod["ajustes"].items():
        if not all(f in res["familias"] for f in fams):
            continue
        lp = sum(np.array(res["familias"][f]["logp_clases"]) for f in fams)
        res["ajustes"][aj] = {"z": sum(res["familias"][f]["z"] for f in fams),
                              "clase": CLASES[int(np.argmax(lp))], "logp": lp.tolist()}
    return res


def fuera_de_banda(r: dict, mod: dict, familia: str, umbral: str = "P10-P90") -> list[dict]:
    """Rasgos de la familia fuera de P10–P90 de los maestros, con el lado y la distancia en IQR."""
    res = []
    for k in mod["claves"][familia]:
        v = r.get(k)
        if v is None or k not in mod["banda"]:
            continue
        p10, p25, p50, p75, p90 = mod["banda"][k]
        iqr = (p75 - p25) or (p90 - p10) or 1.0
        if v < p10:
            res.append({"rasgo": k, "valor": v, "banda": [p10, p50, p90], "lado": "por debajo",
                        "distancia": (p10 - v) / iqr})
        elif v > p90:
            res.append({"rasgo": k, "valor": v, "banda": [p10, p50, p90], "lado": "por encima",
                        "distancia": (v - p90) / iqr})
        else:
            continue
        md = mod.get("medianas", {}).get(k, {})
        mm, ml = md.get("menor"), md.get("llm")
        if mm is not None and ml is not None and mm != ml:   # hacia qué grupo se sale (si el menor y el LLM difieren)
            res[-1]["hacia"] = "menor" if abs(v - mm) < abs(v - ml) else "llm"
            res[-1]["medianas"] = {"menor": mm, "maestro": md.get("maestro"), "llm": ml}
    return sorted(res, key=lambda x: -x["distancia"])


if __name__ == "__main__":
    if sys.argv[1:] == ["exportar"]:
        exportar()

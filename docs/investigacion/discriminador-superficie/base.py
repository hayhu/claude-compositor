"""Piezas del corpus, LTM por pliegues y medida de un fragmento, compartidos por validacion.py y lesiones.py.

Reproduce exactamente rasgos.py: los mismos maestros, el mismo reparto en 5 pliegues (random.Random(7))
y el mismo cálculo de los rasgos de expectativa. Las piezas y los LTM se guardan en salida/ (pickle) para
no recompilar.
"""
from __future__ import annotations

import json
import pickle
import random
import statistics
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

CACHE = C.AQUI / "salida" / "_cache"
MODELO = C.RAIZ / "repertorio" / "perfiles" / "superficie-modelo.json"
LTM_JSON = C.RAIZ / "repertorio" / "perfiles" / "superficie-ltm.json.gz"   # el LTM del pliegue 0, para la herramienta


def piezas() -> tuple[dict, dict]:
    CACHE.mkdir(parents=True, exist_ok=True)
    ruta = CACHE / "piezas.pkl"
    if ruta.exists():
        return pickle.loads(ruta.read_bytes())
    cfgs = PR.corpus_cfgs()
    res = {}
    for pid, c in cfgs.items():
        try:
            p = PR.cargar_cfg(c)
        except SystemExit:
            continue
        if not p.armonia or set(c["melodia"]) & set(c["bajo"]):
            continue
        res[pid] = p
    ruta.write_bytes(pickle.dumps((res, cfgs)))
    return res, cfgs


def ltms(pzs: dict):
    """Los 5 LTM de rasgos.py y el pliegue de cada pieza."""
    from herramientas.expectativa import ORDEN_MAX, Modelo
    ids = sorted(pzs)
    rnd = random.Random(7)
    rnd.shuffle(ids)
    pliegue = {pid: i % 5 for i, pid in enumerate(ids)}
    ruta = CACHE / "ltm.pkl"
    if ruta.exists():
        return pickle.loads(ruta.read_bytes()), pliegue
    mels = {pid: R.melodia_exp(p, pid) for pid, p in pzs.items()}
    modelos = [Modelo(ORDEN_MAX).entrenar([m for pid, m in mels.items() if pliegue[pid] != k]) for k in range(5)]
    ruta.write_bytes(pickle.dumps(modelos))
    if not LTM_JSON.exists():
        import gzip
        LTM_JSON.write_bytes(gzip.compress(json.dumps(modelos[0].a_dict(), ensure_ascii=False).encode("utf-8"), 9))
    return modelos, pliegue


def expectativa(f: C.Pieza, modelo) -> dict:
    from herramientas.expectativa import predecir, validas
    pr = validas(predecir(R.melodia_exp(f, f.id), modelo))
    ics = [x.ic for x in pr]
    return {"ic_medio": statistics.mean(ics) if ics else 0.0,
            "ic_stm": statistics.mean([x.ic_stm for x in pr]) if pr else 0.0,
            "entropia_prediccion": statistics.mean([x.h for x in pr]) if pr else 0.0,
            "ic_de": statistics.pstdev(ics) if len(ics) > 1 else 0.0}


def medir(f: C.Pieza, acs, claves, modelo) -> dict:
    r = R.rasgos(f, acs, claves)
    if r:
        r.update(expectativa(f, modelo))
    return r


def cargar_modelo(ruta: Path = MODELO) -> dict:
    return json.loads(ruta.read_text(encoding="utf-8"))


def puntuar(r: dict, mod: dict) -> tuple[float, dict]:
    x = np.array([r[k] for k in mod["rasgos"]], dtype=float)
    z = (x - np.array(mod["media"])) / np.array(mod["de"])
    c = z * np.array(mod["pesos"])
    return float(c.sum() + mod["intercepto"]), dict(zip(mod["rasgos"], c.tolist()))

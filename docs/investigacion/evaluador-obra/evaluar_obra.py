"""Validación del modelo congelado de la familia «obra» (`datos/modelo.json`).

    python -I docs/investigacion/evaluador-obra/evaluar_obra.py nuestras   # obras, versiones, particellas, J2, gusto
    python -I docs/investigacion/evaluador-obra/evaluar_obra.py prueba     # la prueba apartada (una vez, al final)

Salida en `datos/evaluacion-nuestras.json` y `datos/evaluacion-prueba.json`.
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import forma as F  # noqa: E402
import modelo_obra as MO  # noqa: E402

DATOS = AQUI / "datos"
RAIZ = F.RAIZ


def modelo() -> MO.Modelo:
    j = json.loads((DATOS / "modelo.json").read_text(encoding="utf-8"))
    ambito, conj, clase, lam, q, son, kg, qg = j["variante"].split("/")
    m = MO.Modelo(MO.cargar(ambito == "nl"), MO.CONJUNTOS[conj], clase, float(lam[3:]), float(q[1:]), float(son[1:]),
                  float(kg[2:]), float(qg[2:]))
    assert abs(m.b - j["b"]) < 1e-9 and np.allclose(m.beta, j["beta"]), "el modelo no reproduce el congelado"
    return m


def pct_maestros(m: MO.Modelo) -> list[float]:
    filas = MO.cargar(True)
    return sorted(m.z(f["rasgos"]) for f in filas if f["tipo"] == "obra" and f["grupo"] == "maestro")


def percentil(zs: list[float], z: float) -> int:
    return round(100 * sum(x <= z for x in zs) / len(zs))


def explicar(m: MO.Modelo, r: dict, n=4) -> list[str]:
    cs = sorted((c for c in m.contribuciones(r) if c[1] != "banda" or abs(c[2]) > 0.15), key=lambda c: c[2])
    out = []
    for k, s, c, v in cs[:n]:
        if c >= 0:
            break
        out.append(f"{k} {s} ({v:.2f}; banda {m.prep.lo[k]:.2f}–{m.prep.hi[k]:.2f}) {c:+.2f}")
    return out


SONDAS_EVAL = {
    "bucle8": lambda p: F.sonda_bucle(p, 8), "todo": lambda p: F.sonda_todo_cambia(p, 0),
    "sin": lambda p: F.sonda_sin_identidad(p, 0), "bmel": lambda p: F.sonda_bucle_melodia(p, 8, 0),
    "doble": F.sonda_doble, "secuencia": lambda p: F.sonda_bucle_secuencia(p, 8),
    "baraja": lambda p: F.sonda_bloques_barajados(p, 8, 0),
}
LADO_ESPERADO = {"bucle8": "repetitivo", "todo": "sin identidad", "sin": "sin identidad", "bmel": "repetitivo",
                 "doble": "repetitivo", "secuencia": "repetitivo", "baraja": None}


# --------------------------------------------------------------------------- nuestras

PARES = [  # (descripción, mejor, peor, fuente del juicio)
    ("Scherzo v2 > v1 (crítica 1; el crítico se queda en 3,0)", "scherzo-v2", "scherzo-v1", "crítica, sin mejora clara"),
    ("Scherzo v3 > v2 (método 2.1; J2 prefiere la v3)", "scherzo-v3", "scherzo-v2", "J2"),
    ("Rondó > Scherzo v2 (J2, dos órdenes)", "rondo-brillante", "scherzo-v2", "J2"),
    ("Rondó > Scherzo v3 (J2 3–1, con un empate en el kit limpio)", "rondo-brillante", "scherzo-v3", "J2"),
    ("variante b > a (J2, dos órdenes)", "variante-b", "variante-a", "J2"),
    ("variante c > a (J2, dos órdenes)", "variante-c", "variante-a", "J2"),
    ("variante c > b (J2, dos órdenes)", "variante-c", "variante-b", "J2"),
    ("particella b > a (J2)", "particella-b", "particella-a", "J2"),
    ("particella c > a (J2)", "particella-c", "particella-a", "J2"),
    ("particella c > b (J2)", "particella-c", "particella-b", "J2"),
    ("Rondó > Tarantela (gusto del usuario)", "rondo-brillante", "tarantela-en-mi", "usuario"),
    ("Tarantela > Humoresque (gusto del usuario)", "tarantela-en-mi", "humoresque-en-fa", "usuario"),
    ("Rondó > Humoresque (gusto del usuario)", "rondo-brillante", "humoresque-en-fa", "usuario"),
    ("Rondó > Csárdás (gusto del usuario)", "rondo-brillante", "csardas", "usuario"),
    ("Primera luz, crítica 1 aplicada (3,4 → 3,5)", "intermezzo-primera-luz@63e3d23", "intermezzo-primera-luz@c1c8911", "revisión"),
    ("Primera luz, crítica 2 aplicada", "intermezzo-primera-luz@06a23c9", "intermezzo-primera-luz@63e3d23", "revisión"),
    ("Largo, crítica 3 aplicada (v5 → v6) [lento]", "largo-en-do", "largo-en-do-v5", "revisión"),
    ("Romanza, crítica 3 aplicada (v7 → v8) [lento]", "romanza-en-sol-v8", "romanza-en-sol-v7", "revisión"),
    ("Largo, escucha h8 → h8b (v3.1 → v6) [lento]", "largo-en-do", "largo-en-do-v3-1", "escucha"),
    ("Romanza, escucha h8 → h8b (v2.1 → v10) [lento]", "romanza-en-sol", "romanza-en-sol-v2-1", "escucha"),
]
LENTAS = {"arioso", "largo", "romanza", "lamento"}


def nuestras() -> dict:
    sys.stdout.reconfigure(encoding="utf-8")
    m = modelo()
    zs = pct_maestros(m)
    nu = json.loads((DATOS / "nuestras.json").read_text(encoding="utf-8"))
    res = {"obras": {}, "pares": [], "sondas": {}}
    print(f"maestros de entrenamiento (sin lentos): z P10 {np.quantile(zs, .1):+.2f} · P50 {np.quantile(zs, .5):+.2f} · "
          f"P90 {np.quantile(zs, .9):+.2f}\n")
    for k, o in nu.items():
        r = o["rasgos"]
        z = m.z(r)
        lado, s = m.lado(r)
        fuera = o["caracter_plan"] in LENTAS
        res["obras"][k] = {"z": z, "pct": percentil(zs, z), "lado": lado, "lado_suma": s, "serie": o["serie"],
                           "lenta": fuera, "porque": explicar(m, r)}
        print(f"{k:34} z {z:+.2f} (pct {percentil(zs, z):3}) {lado:14}{' [lenta: fuera de ámbito]' if fuera else ''}  "
              + " · ".join(explicar(m, r, 3)))
    print()
    acuerdo = {}
    for desc, a, b, fuente in PARES:
        if a not in res["obras"] or b not in res["obras"]:
            continue
        dz = res["obras"][a]["z"] - res["obras"][b]["z"]
        ok = dz > 0
        res["pares"].append({"par": desc, "mejor": a, "peor": b, "dz": dz, "acierta": ok, "fuente": fuente})
        acuerdo.setdefault(fuente, []).append(ok)
        print(f"{'✓' if ok else '✗'} {desc:62} Δz {dz:+.2f}")
    print("\nacuerdo:", {k: f"{sum(v)}/{len(v)}" for k, v in acuerdo.items()})
    # Goodhart en nuestras obras rápidas y moderadas
    print()
    for k in ("rondo-brillante", "tarantela-en-mi", "humoresque-en-fa", "csardas", "scherzo-v3", "intermezzo-primera-luz"):
        o = nu[k]
        mel, pulso, _ = (["violin", "cello", "viola"], o["pulso"], None)
        p = F.Pieza.de_ly(RAIZ / o["ly"], mel, ["piano-izq"], pulso, id=k)
        z0 = m.z(F.rasgos(p))
        fila = {}
        for nom, f in SONDAS_EVAL.items():
            r = F.rasgos(f(p))
            fila[nom] = {"dz": m.z(r) - z0, "lado": m.lado(r)[0]}
        res["sondas"][k] = fila
        print(f"sondas {k:24} " + "  ".join(f"{n} {v['dz']:+.1f} ({v['lado'][:3]})" for n, v in fila.items()))
    (DATOS / "evaluacion-nuestras.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


# --------------------------------------------------------------------------- prueba apartada

def prueba() -> dict:
    sys.stdout.reconfigure(encoding="utf-8")
    m = modelo()
    zs = pct_maestros(m)
    p10 = float(np.quantile(zs, 0.10))
    filas = json.loads((DATOS / "rasgos-prueba.json").read_text(encoding="utf-8"))["filas"]
    nl = [f for f in filas if f["caracter"] != "lento"]
    z = {f["id"]: m.z(f["rasgos"]) for f in filas}
    M = [z[f["id"]] for f in nl if f["grupo"] == "maestro"]
    mm = [z[f["id"]] for f in nl if f["grupo"] == "menor"]
    res = {"n": {"maestro": len(M), "menor": len(mm)}, "auc": MO.auc(M, mm)}
    for car in ("rapido", "moderado"):
        a = [z[f["id"]] for f in nl if f["grupo"] == "maestro" and f["caracter"] == car]
        b = [z[f["id"]] for f in nl if f["grupo"] == "menor" and f["caracter"] == car]
        res[f"auc_{car}"] = MO.auc(a, b)
        res[f"n_{car}"] = [len(a), len(b)]
    lentos = [z[f["id"]] for f in filas if f["caracter"] == "lento" and f["grupo"] == "maestro"]
    res["z_maestros_lentos_mediana"] = float(np.median(lentos)) if lentos else None
    res["z"] = {f["id"]: {"z": z[f["id"]], "grupo": f["grupo"], "caracter": f["caracter"], "compositor": f["compositor"],
                          "lado": m.lado(f["rasgos"])[0]} for f in filas}
    print(f"prueba apartada (sin lentos): {len(M)} maestros, {len(mm)} menores; AUC {res['auc']:.3f} · "
          f"rápido {res['auc_rapido']:.3f} {res['n_rapido']} · moderado {res['auc_moderado']:.3f} {res['n_moderado']}")
    print(f"  z maestros: mediana {np.median(M):+.2f}; menores: mediana {np.median(mm):+.2f}; maestros lentos (fuera de "
          f"ámbito): mediana {res['z_maestros_lentos_mediana']:+.2f}")
    for f in sorted(nl, key=lambda f: z[f["id"]]):
        if f["grupo"] == "menor":
            print(f"  menor {f['id']:28} z {z[f['id']]:+.2f}  {m.lado(f['rasgos'])[0]}")
    # sondas sobre las obras de la prueba
    son = {}
    for f in nl:
        p = F.Pieza.de_id(f["id"])
        z0 = z[f["id"]]
        for nom, g in SONDAS_EVAL.items():
            r = F.rasgos(g(p))
            z1 = m.z(r)
            son.setdefault(nom, []).append((f["grupo"], z1 - z0, m.lado(r)[0], z1 < p10))
    res["sondas"] = {}
    for nom, v in son.items():
        for g in ("maestro", "menor"):
            w = [x for x in v if x[0] == g]
            e = LADO_ESPERADO[nom]
            res["sondas"][f"{nom}/{g}"] = {"n": len(w), "bajan": sum(d < 0 for _, d, _, _ in w),
                                           "media_dz": float(np.mean([d for _, d, _, _ in w])),
                                           "lado_ok": None if e is None else sum(l == e for _, _, l, _ in w),
                                           "bajo_p10": sum(b for *_, b in w)}
            s = res["sondas"][f"{nom}/{g}"]
            print(f"  sonda {nom:9} {g:8} bajan {s['bajan']}/{s['n']}  Δz {s['media_dz']:+.2f}  lado {s['lado_ok']}  "
                  f"< P10 {s['bajo_p10']}")
    (DATOS / "evaluacion-prueba.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


if __name__ == "__main__":
    {"nuestras": nuestras, "prueba": prueba}[sys.argv[1]]()

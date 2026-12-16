"""Resultados de los pares maestro–menor: exactitud de cada evaluador, rasgos que separan y clasificador.

    python -I docs/investigacion/bueno-frente-a-simple/analizar.py     # → datos/analisis.json y la tabla en pantalla

Necesita `datos/medidas.json` (medir.py) y `datos/juez.json` (juez.py revelar).

- **Exactitud por pares**: en cuántos pares el evaluador puntúa más al maestro que al menor (prueba de
  signos bilateral). Los avisos de economía cuentan al revés: gana la pieza con menos avisos (empates fuera).
- **Rasgos que separan**: los 71 de superficie del fragmento, los de economía y piano de la obra entera
  y unos pocos de armonía, forma y textura calculados aquí (ver `rasgos_extra`). Para cada uno, la
  fracción de pares con maestro > menor, la prueba de signos y su q de Benjamini–Hochberg.
- **Clasificador interpretable**: diferencias por pares (maestro − menor), estandarizadas, regresión
  logística sin término independiente (cada par, en los dos sentidos), L2; selección de k rasgos dentro
  de cada pliegue; validación dejando fuera un par (= una obra de cada nivel) cada vez.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import bfs as C  # noqa: E402


# --------------------------------------------------------------------------- rasgos extra

def rasgos_extra(f) -> dict:
    S = C.S
    acs = S.acordes(f)
    n_c = max(1, len(f.compases))
    escala = {(f.tonica + i) % 12 for i in (S.MAYOR if f.mayor else S.MENOR)}
    if not f.mayor:
        escala |= {(f.tonica + 11) % 12, (f.tonica + 9) % 12}
    dur = sum(a.fin - a.t for a in acs) or 1.0
    t_dom = (f.tonica + 7) % 12
    r = {
        "h_acordes_por_compas": len(acs) / n_c,
        "h_vocabulario": len({(a.raiz, a.calidad) for a in acs}) / n_c,
        "h_no_diatonico": sum(a.fin - a.t for a in acs if not a.pcs <= escala) / dur,
        "h_tonica_dominante": sum(a.fin - a.t for a in acs if a.raiz in (f.tonica, t_dom)) / dur,
        "h_septima_o_dism": sum(a.fin - a.t for a in acs if a.calidad not in ("M", "m")) / dur,
    }
    todas = f.mel + f.armonia
    r["cromatismo_textura"] = sum(n.dur for n in todas if n.midi % 12 not in escala) / max(1e-9, sum(n.dur for n in todas))
    b = [n.midi for n in f.bajo]
    ivs = [abs(y - x) for x, y in zip(b, b[1:]) if y != x]
    r["bajo_semitonos"] = sum(1 for i in ivs if i == 1) / max(1, len(ivs))
    r["bajo_por_grados"] = sum(1 for i in ivs if i <= 2) / max(1, len(ivs))
    r["bajo_ambito"] = (max(b) - min(b)) if b else 0
    try:
        cl = S.claves_locales(f, acs)
        r["claves_distintas"] = len(set(cl.values()))
        r["compases_fuera_de_tono"] = sum(1 for v in cl.values() if v != (f.tonica, f.mayor)) / n_c
    except Exception:  # noqa: BLE001
        r["claves_distintas"] = r["compases_fuera_de_tono"] = float("nan")
    firmas = [C._firma(f, c) for c in f.compases]
    r["textura_compas_literal"] = sum(1 for i, x in enumerate(firmas) if x in firmas[:i]) / n_c
    pulsos = sum(f.largo[c] for c in f.compases) / f.u
    r["densidad_acomp"] = len(f.armonia) / max(1, pulsos)
    alturas = [n.midi for n in f.mel]
    r["mel_ambito"] = (max(alturas) - min(alturas)) if alturas else 0
    return r


# --------------------------------------------------------------------------- utilidades

def signos(g: int, n: int) -> float:
    """p bilateral de la prueba de signos (g éxitos de n)."""
    if n == 0:
        return 1.0
    k = min(g, n - g)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def bh(ps: list[float]) -> list[float]:
    m = len(ps)
    orden = sorted(range(m), key=lambda i: ps[i])
    q = [0.0] * m
    prev = 1.0
    for rank, i in reversed(list(enumerate(orden, 1))):
        prev = min(prev, ps[i] * m / rank)
        q[i] = prev
    return q


def logistica(X, y, lam=1.0, iters=300):
    w = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ w))
        g = X.T @ (p - y) + lam * w
        H = X.T @ (X * (p * (1 - p))[:, None]) + lam * np.eye(X.shape[1])
        w -= np.linalg.solve(H, g)
    return w


def lopo(D: np.ndarray, k: int, lam=1.0):
    """D: pares × rasgos, diferencias maestro − menor. Devuelve aciertos por par (dejando uno fuera) y
    los rasgos elegidos en cada pliegue."""
    n = len(D)
    ok, elegidos = [], []
    for i in range(n):
        tr = np.delete(D, i, 0)
        sd = tr.std(0) + 1e-9
        t = tr.mean(0) / sd
        sel = np.argsort(-np.abs(t))[:k]
        Xtr = np.vstack([tr[:, sel] / sd[sel], -tr[:, sel] / sd[sel]])
        ytr = np.r_[np.ones(len(tr)), np.zeros(len(tr))]
        w = logistica(Xtr, ytr, lam)
        ok.append(float((D[i, sel] / sd[sel]) @ w > 0))
        elegidos.append(sel.tolist())
    return ok, elegidos


# --------------------------------------------------------------------------- principal

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    med = C.leer_json("medidas.json")
    juez = C.leer_json("juez.json")
    pares = C.pares()
    out = {"evaluadores": {}, "rasgos": {}, "clasificador": {}}

    # rasgos extra en los fragmentos plegados
    extra_ruta = C.DATOS / "rasgos-extra.json"
    if extra_ruta.exists():
        extra = json.loads(extra_ruta.read_text(encoding="utf-8"))
    else:
        extra = {}
        for par in pares:
            for rol in ("maestro", "menor"):
                f, _ = C.fragmento(par[rol], par)
                extra[par[rol]] = rasgos_extra(f)
        C.guardar_json("rasgos-extra.json", extra)

    def tabla(nombre, valor, subconj=None, menos_es_mejor=False):
        g = n = 0
        detalle = {}
        for par in pares:
            if subconj and par["id"] not in subconj:
                continue
            a, b = valor(par["maestro"]), valor(par["menor"])
            if a is None or b is None or (isinstance(a, float) and math.isnan(a)) or a == b:
                continue
            gana = (a < b) if menos_es_mejor else (a > b)
            g += gana
            n += 1
            detalle[par["id"]] = bool(gana)
        out["evaluadores"][nombre] = {"aciertos": g, "n": n, "p": signos(g, n), "por_par": detalle}
        return g, n

    con_juez = {p["id"] for p in pares if p.get("juez")}
    for m in ("A", "A*", "B", "B*"):
        for modo in ("plegado", "desplegado"):
            tabla(f"{m} ({modo})", lambda pid, m=m, modo=modo: med[pid][modo][m])
            tabla(f"{m} ({modo}, pares del juez)", lambda pid, m=m, modo=modo: med[pid][modo][m], con_juez)
    tabla("avisos de economía (menos)", lambda pid: len(med[pid]["obra"].get("avisos", [])), menos_es_mejor=True)
    tabla("piano socio % (obra)", lambda pid: (med[pid]["obra"].get("piano") or {}).get("socio_pct"))
    tabla("piano fórmula % (obra, menos)", lambda pid: (med[pid]["obra"].get("piano") or {}).get("formula_pct"),
          menos_es_mejor=True)
    tabla("piano socio % (fragmento)", lambda pid: med[pid]["piano_fragmento"].get("socio_pct"))

    # jueces
    for cond in ("J", "J0"):
        for filtro in ("todos", "sin_reconocer", "estricto"):
            xs = [j for j in juez["juicios"] if j["cond"] == cond]
            if filtro != "todos":
                xs = [j for j in xs if not j["reconoce"]]
            if filtro == "estricto":
                xs = [j for j in xs if not j["nombra_compositor"]]
            g = sum(j["acierta"] for j in xs)
            out["evaluadores"][f"{cond} ({filtro})"] = {"aciertos": g, "n": len(xs), "p": signos(g, len(xs))}
    # J por par (media de los dos órdenes, todos los juicios)
    j_par = {}
    for j in juez["juicios"]:
        if j["cond"] == "J":
            j_par.setdefault(j["par"], []).append(j["acierta"])
    out["J_por_par"] = {k: sum(v) / len(v) for k, v in j_par.items()}

    # ¿J y A* se equivocan en los mismos pares?
    dA = {p["id"]: med[p["maestro"]]["plegado"]["A*"] - med[p["menor"]]["plegado"]["A*"] for p in pares}
    xs = [(dA[k], v) for k, v in out["J_por_par"].items()]
    out["corr_J_Aestrella"] = float(np.corrcoef([a for a, _ in xs], [b for _, b in xs])[0, 1])

    # ------------------------------------------------------------------- rasgos
    def vector(pid):
        r = dict(med[pid]["plegado"]["rasgos"])
        r.update({f"x_{k}": v for k, v in extra[pid].items()})
        ob = med[pid]["obra"]
        for k in ("lit", "var", "nuevo", "tirada", "ret4", "tema", "fig", "ideas_tir", "n6080"):
            v = ob.get(k)
            r[f"eco_{k}"] = float("nan") if v is None else float(v)
        pn = ob.get("piano") or {}
        for k in ("socio_pct", "formula_pct", "oompah_pct"):
            r[f"piano_{k}"] = float(pn.get(k, float("nan")))
        return r
    vs = {pid: vector(pid) for p in pares for pid in (p["maestro"], p["menor"])}
    claves = sorted(set.intersection(*[set(v) for v in vs.values()]))
    filas = []
    for k in claves:
        g = n = 0
        difs = []
        for p in pares:
            a, b = vs[p["maestro"]][k], vs[p["menor"]][k]
            if any(isinstance(x, float) and math.isnan(x) for x in (a, b)):
                continue
            difs.append(a - b)
            if a != b:
                n += 1
                g += a > b
        if n < 16:
            continue
        filas.append({"rasgo": k, "maestro_mayor": g, "n": n, "frac": g / n, "p": signos(g, n),
                      "dif_mediana": float(np.median(difs)),
                      "med_maestro": float(np.median([vs[p["maestro"]][k] for p in pares])),
                      "med_menor": float(np.median([vs[p["menor"]][k] for p in pares]))})
    for f_, q in zip(filas, bh([f_["p"] for f_ in filas])):
        f_["q"] = q
    filas.sort(key=lambda f_: f_["p"])
    out["rasgos"] = filas

    # ------------------------------------------------------------------- clasificador
    usables = [k for k in claves if all(not (isinstance(vs[pid][k], float) and math.isnan(vs[pid][k])) for pid in vs)]
    conjuntos = {
        "superficie (71)": [k for k in usables if not k.startswith(("x_", "eco_", "piano_"))],
        "armonía/forma/textura (extra)": [k for k in usables if k.startswith("x_")],
        "economía y piano (obra)": [k for k in usables if k.startswith(("eco_", "piano_"))],
        "todos": usables,
    }
    for nombre, ks in conjuntos.items():
        D = np.array([[vs[p["maestro"]][k] - vs[p["menor"]][k] for k in ks] for p in pares], dtype=float)
        res = {}
        for k in (1, 3, 5):
            if k > len(ks):
                continue
            ok, sel = lopo(D, k)
            cuenta = {}
            for s in sel:
                for i in s:
                    cuenta[ks[i]] = cuenta.get(ks[i], 0) + 1
            res[f"k={k}"] = {"aciertos": int(sum(ok)), "n": len(ok), "p": signos(int(sum(ok)), len(ok)),
                             "rasgos_mas_elegidos": sorted(cuenta.items(), key=lambda x: -x[1])[:6]}
        out["clasificador"][nombre] = res

    C.guardar_json("analisis.json", out)

    # ------------------------------------------------------------------- pantalla
    print("EVALUADORES (pares con el maestro por delante)")
    for k, v in out["evaluadores"].items():
        print(f"  {k:42} {v['aciertos']:>2}/{v['n']:<2}  {100 * v['aciertos'] / max(1, v['n']):5.1f} %  p={v['p']:.3f}")
    print(f"  correlación por par entre J (aciertos) y A* (maestro − menor): {out['corr_J_Aestrella']:+.2f}")
    print("\nRASGOS (los 20 de menor p)")
    for f_ in filas[:20]:
        print(f"  {f_['rasgo']:34} {f_['maestro_mayor']:>2}/{f_['n']:<2} maestro > menor  p={f_['p']:.4f} q={f_['q']:.3f}  "
              f"mediana maestro {f_['med_maestro']:.3g} · menor {f_['med_menor']:.3g}")
    print("\nCLASIFICADOR (dejando un par fuera)")
    for nombre, res in out["clasificador"].items():
        for k, v in res.items():
            print(f"  {nombre:32} {k}: {v['aciertos']}/{v['n']} (p={v['p']:.3f})  {[r for r, _ in v['rasgos_mas_elegidos'][:4]]}")


if __name__ == "__main__":
    main()

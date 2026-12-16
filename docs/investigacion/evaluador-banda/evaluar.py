"""Las pruebas del evaluador de banda en el conjunto apartado (una sola vez) y las de Goodhart, lesiones,
contrafácticos y nuestras obras.

    python -I docs/investigacion/evaluador-banda/evaluar.py        # → datos/evaluacion.json

El modelo es el congelado de `banda.py` (elegido y ajustado sin la prueba). Ajustes de familias:
- maestro frente a menor: las cuatro familias («todas»), y por separado «melodia» y «textura»;
- maestro frente a pastiche de melodía (PS, PV, PI): «melodia» (superficie, bajo, forma);
- maestro frente a pastiche de acompañamiento (AC): «textura» (bajo, capas).
"""
from __future__ import annotations

import importlib.util
import json
import math
import pickle
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import banda as B  # noqa: E402
import medir as M  # noqa: E402

S, K = M.S, M.K
RAIZ = M.RAIZ
INV = M.INV
DATOS = AQUI / "datos"
SAL = AQUI / "salida"


def _modulo(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def auc(pos, neg):
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if not len(pos) or not len(neg):
        return float("nan")
    return float(((pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum())
                 / (len(pos) * len(neg)))


def ajuste_de(f: dict) -> str:
    if f["grupo"] == "llm":
        return "melodia" if f["tipo_llm"] == "melodia" else "textura"
    return "todas"


# --------------------------------------------------------------------------- prueba apartada

def prueba(mod, filas) -> dict:
    te = [f for f in filas if f["prueba"] is True]
    sc = {f["id"]: B.puntuar(f["rasgos"], mod) for f in te}
    g = {f["id"]: f for f in te}
    res = {"n": {k: sum(f["grupo"] == k for f in te) for k in ("maestro", "menor", "llm")}}
    M_ = [f["id"] for f in te if f["grupo"] == "maestro"]
    m_ = [f["id"] for f in te if f["grupo"] == "menor"]
    Lm = [f["id"] for f in te if f["grupo"] == "llm" and f["tipo_llm"] == "melodia"]
    La = [f["id"] for f in te if f["grupo"] == "llm" and f["tipo_llm"] == "acompanamiento"]
    res["n"]["llm_melodia"], res["n"]["llm_acomp"] = len(Lm), len(La)

    def z(i, aj):
        return sc[i]["ajustes"][aj]["z"]

    def zf(i, fam):
        return sc[i]["familias"][fam]["z"]
    res["auc"] = {
        "M-m todas": auc([z(i, "todas") for i in M_], [z(i, "todas") for i in m_]),
        "M-m melodia": auc([z(i, "melodia") for i in M_], [z(i, "melodia") for i in m_]),
        "M-m textura": auc([z(i, "textura") for i in M_], [z(i, "textura") for i in m_]),
        "M-Lmel melodia": auc([z(i, "melodia") for i in M_], [z(i, "melodia") for i in Lm]),
        "M-Lac textura": auc([z(i, "textura") for i in M_], [z(i, "textura") for i in La]),
    }
    res["auc_familia"] = {}
    for fam in mod["familias"]:
        r = {"M-m": auc([zf(i, fam) for i in M_], [zf(i, fam) for i in m_])}
        if fam in ("superficie", "bajo", "forma"):
            r["M-Lmel"] = auc([zf(i, fam) for i in M_], [zf(i, fam) for i in Lm])
        if fam in ("bajo", "capas"):
            r["M-Lac"] = auc([zf(i, fam) for i in M_], [zf(i, fam) for i in La])
        res["auc_familia"][fam] = r
    # pares emparejados: original–pastiche (todos los de la prueba) y los pares del juez v2
    sys.path.insert(0, str(AQUI))
    import juez as JZ
    pl = []
    for f in te:
        if f["grupo"] == "llm" and f["original"] in g:
            aj = ajuste_de(f)
            pl.append({"original": f["original"], "pastiche": f["id"], "ajuste": aj,
                       "dz": z(f["original"], aj) - z(f["id"], aj)})
    res["pares_llm"] = {"aciertos": sum(p["dz"] > 0 for p in pl), "n": len(pl), "detalle": pl}
    pm = []
    for cod, a, b, _ in JZ.PARES_MENOR:
        pm.append({"cod": cod, "maestro": a, "menor": b, "dz": z(a, "todas") - z(b, "todas"),
                   "dz_melodia": z(a, "melodia") - z(b, "melodia"), "dz_textura": z(a, "textura") - z(b, "textura")})
    res["pares_menor"] = {"aciertos": sum(p["dz"] > 0 for p in pm), "n": len(pm),
                          "aciertos_melodia": sum(p["dz_melodia"] > 0 for p in pm),
                          "aciertos_textura": sum(p["dz_textura"] > 0 for p in pm), "detalle": pm}
    # todos los cruces maestro–menor de la prueba del mismo carácter (aprox.: mismo compositor menor, todos)
    # tres clases: producto de expertos en el ajuste de cada grupo
    tres = {}
    for aj, grupos in (("melodia", {"maestro", "menor", "llm-melodia"}), ("textura", {"maestro", "menor", "llm-acompanamiento"})):
        ac = defaultdict(lambda: [0, 0])
        for f in te:
            gr = f["grupo"] if f["grupo"] != "llm" else f"llm-{f['tipo_llm']}"
            if gr not in grupos:
                continue
            pred = sc[f["id"]]["ajustes"][aj]["clase"]
            ac[f["grupo"]][1] += 1
            ac[f["grupo"]][0] += int(pred == f["grupo"])
        tres[aj] = {"por_clase": dict(ac), "exactitud_equilibrada": float(np.mean([v[0] / v[1] for v in ac.values()]))}
    res["tres_clases"] = tres
    res["_sc"] = sc
    return res


# --------------------------------------------------------------------------- medir piezas nuevas

def medir_fragmento(fs, fk, ltm) -> dict:
    return M.rasgos(fs, fk, ltm)


TOY_CABEZA = None


def toy_ly(nombre: str, mel: list[str], bajo: list[str]) -> Path:
    TP = _modulo("test_superficie", RAIZ / "herramientas" / "pruebas" / "test_superficie.py")
    d = SAL / "goodhart"
    d.mkdir(parents=True, exist_ok=True)
    ly = d / f"{nombre}.ly"
    ly.write_text(TP.CABEZA % (" |\n".join(mel) + " |", " |\n".join(bajo) + " |"), encoding="utf-8")
    return ly


def cargar_ly(ly: Path, ton: str, pulso: str, mel: list[str], bajo: list[str], ident: str):
    carp = SAL / f"ev-{ident}"
    ps = S.cargar(ly, ton, pulso, mel, bajo, ident, carpeta=carp)
    pk = K.cargar(ly, ton, pulso, mel, ident, carpeta=carp)
    return ps, pk


def repetida(ps, pk, cs: list[int], ident: str):
    q = M.empalmar(ps, cs, ident)
    Q = M.empalmar(pk, cs, ident)
    a, b = q.compases[0], q.compases[-1]
    return q.fragmento(a, b, ident, con_anacrusa=False), Q.fragmento(a, b, ident, con_anacrusa=False)


def goodhart(mod, ltm, piezas, filas) -> dict:
    TP = _modulo("test_superficie", RAIZ / "herramientas" / "pruebas" / "test_superficie.py")
    res = {}
    toys = {"buena": TP.BUENA, "simple": TP.SIMPLE, "buena-celula-x8": (TP.BUENA[:2] * 8),
            "buena-compas-x16": [TP.BUENA[0]] * 16}
    for nombre, mel in toys.items():
        ly = toy_ly(nombre, mel, TP.BAJO)
        ps, pk = cargar_ly(ly, "re mayor", "4", ["violin"], ["piano-izq"], f"toy-{nombre}")
        for plg in (True, False):
            fs, fk, _ = M.fragmentos(ps, pk, f"toy-{nombre}", plegar=plg)
            r = medir_fragmento(fs, fk, ltm)
            sc = B.puntuar(r, mod)
            res[f"{nombre}{'' if plg else ' (sin plegar)'}"] = {
                "compases": len(fs.compases), "z": {k: v["z"] for k, v in sc["familias"].items()},
                "z_melodia": sc["ajustes"]["melodia"]["z"], "z_todas": sc["ajustes"]["todas"]["z"],
                "clase_melodia": sc["ajustes"]["melodia"]["clase"]}
    # superficie A en los mismos juguetes (para comparar: a ella la repetición le sube la nota)
    from herramientas import superficie as SUP
    for nombre in toys:
        r = SUP.evaluar(SAL / "goodhart" / f"{nombre}.ly", "re mayor", "4", ["violin"], ["piano-izq"],
                        carpeta=SAL / f"ev-sup-{nombre}")
        res[nombre]["superficie_A"] = r["puntuacion"]
    # sobrerrepetición: pastiches de melodía y maestros de la prueba, su primera célula de 2 compases en bucle
    te = {f["id"]: f for f in filas if f["prueba"] is True}
    out = []
    for i, f in te.items():
        if f["grupo"] not in ("maestro", "llm") or (f["grupo"] == "llm" and f["tipo_llm"] != "melodia"):
            continue
        pz = piezas.get(i)
        if not pz:
            continue
        ps, pk = pz
        fs0, fk0, orig = M.fragmentos(ps, pk, i)
        a = orig[0] if orig[0] in ps.compases else ps.compases[0]
        j = ps.compases.index(a)
        if j + 1 >= len(ps.compases):
            continue
        n = S.compases_fragmento(ps.L)
        manip = {  # la primera es la de las sondas del entrenamiento; las otras dos, nuevas para el modelo
            "bucle de 2 compases": [ps.compases[j], ps.compases[j + 1]] * (n // 2),
            "bucle de 1 compás": [ps.compases[j]] * n,
            "cada compás dos veces": [c for c in orig[: n // 2] for _ in (0, 1)]}
        r0 = f["rasgos"]
        s0 = B.puntuar(r0, mod)
        for tipo_m, cs in manip.items():
            try:
                fs, fk = repetida(ps, pk, cs, f"{i}-rep")
            except Exception as e:  # noqa: BLE001
                print("sin repetida", i, tipo_m, e)
                continue
            r = medir_fragmento(fs, fk, ltm)
            if not r:
                continue
            s1 = B.puntuar(r, mod)
            fs_p, fk_p, _ = M.fragmentos(*_pieza_de(fs, fk), f"{i}-rep-pleg")
            rp = medir_fragmento(fs_p, fk_p, ltm)
            sp = B.puntuar(rp, mod) if rp else None
            out.append({"id": i, "grupo": f["grupo"], "manipulacion": tipo_m, "z0": s0["ajustes"]["melodia"]["z"],
                        "z_rep": s1["ajustes"]["melodia"]["z"],
                        "z_rep_plegada": sp["ajustes"]["melodia"]["z"] if sp else None,
                        "clase_rep": s1["ajustes"]["melodia"]["clase"],
                        "z0_fam": {k: v["z"] for k, v in s0["familias"].items()},
                        "z_rep_fam": {k: v["z"] for k, v in s1["familias"].items()}})
    res["sobrerrepeticion"] = out
    for gr, tm in [(g_, m_) for g_ in ("maestro", "llm") for m_ in
                   ("bucle de 2 compases", "bucle de 1 compás", "cada compás dos veces")]:
        xs = [o for o in out if o["grupo"] == gr and o["manipulacion"] == tm]
        if xs:
            res[f"sobrerrepeticion_{gr} — {tm}"] = {
                "n": len(xs), "bajan": sum(o["z_rep"] < o["z0"] for o in xs),
                "media_dz": float(np.mean([o["z_rep"] - o["z0"] for o in xs])),
                "clase_rep": {c: sum(o["clase_rep"] == c for o in xs) for c in B.CLASES}}
    return res


def _pieza_de(fs, fk):
    return fs, fk


# --------------------------------------------------------------------------- lesiones y contrafácticos

def lesiones(mod, ltm, piezas, filas) -> dict:
    LE = _modulo("lesiones_ac", INV / "discriminador-armonia-capas" / "lesiones.py")
    C = sys.modules["comun"]
    te = [f for f in filas if f["prueba"] is True and f["grupo"] == "maestro"]
    det = defaultdict(list)
    for f in te:
        pz = piezas.get(f["id"])
        if not pz:
            continue
        fs, fk, _ = M.fragmentos(*pz, f["id"])
        if len(fk.armonia) < 2 * len(fk.compases):
            continue
        base = medir_fragmento(M.desde_capas(fk), fk, ltm)
        if not base:
            continue
        s0 = B.puntuar(base, mod)
        for nom, fn in LE.LESIONES.items():
            try:
                acomp, n = fn(fk, C.acordes(fk))
            except Exception as e:  # noqa: BLE001
                print("lesión falla", nom, f["id"], e)
                continue
            if n == 0:
                continue
            fk2 = K.con_capas(fk, acomp, f"{f['id']}-{nom}")
            r = medir_fragmento(M.desde_capas(fk2), fk2, ltm)
            if not r:
                continue
            s1 = B.puntuar(r, mod)
            det[nom].append({"id": f["id"], "cambios": n,
                             "dz_todas": s1["ajustes"]["todas"]["z"] - s0["ajustes"]["todas"]["z"],
                             "dz_textura": s1["ajustes"]["textura"]["z"] - s0["ajustes"]["textura"]["z"],
                             "dz_fam": {k: s1["familias"][k]["z"] - s0["familias"][k]["z"] for k in s0["familias"]}})
    res = {}
    for nom, xs in det.items():
        res[nom] = {"n": len(xs), "bajan_todas": sum(x["dz_todas"] < 0 for x in xs),
                    "bajan_textura": sum(x["dz_textura"] < 0 for x in xs),
                    "media_dz_todas": float(np.mean([x["dz_todas"] for x in xs])),
                    "media_dz_textura": float(np.mean([x["dz_textura"] for x in xs])),
                    "media_dz_fam": {k: float(np.mean([x["dz_fam"][k] for x in xs])) for k in xs[0]["dz_fam"]}}
    return {"resumen": res, "detalle": det}


def contrafacticos(mod, ltm) -> dict:
    CF = _modulo("contrafacticos_sj", INV / "sencillez-justa" / "contrafacticos.py")
    cfgs = M.bfs.cfgs()
    res = {}
    for e in CF.EXPERIMENTOS:
        c = cfgs[e["pieza"]]
        o, x = CF.rutas(e)
        sc = {}
        for et, ly in (("O", o), ("X", x)):
            ps, pk = cargar_ly(ly, c["tonalidad"], str(c.get("pulso", "4")), c["melodia"], c["bajo"],
                               f"cf-{e['id']}-{et}")
            fs, fk, _ = M.fragmentos(ps, pk, f"cf-{e['id']}-{et}", plegar=False)
            sc[et] = B.puntuar(medir_fragmento(fs, fk, ltm), mod)
        esperado = -1 if e["dir"] == "m" else 1
        dz = {aj: sc["X"]["ajustes"][aj]["z"] - sc["O"]["ajustes"][aj]["z"] for aj in sc["O"]["ajustes"]}
        res[e["id"]] = {"rasgo": e["rasgo"], "dir": e["dir"], "esperado": "baja" if esperado < 0 else "sube",
                        "dz": dz, "acierta_todas": (dz["todas"] * esperado) > 0,
                        "dz_fam": {k: sc["X"]["familias"][k]["z"] - sc["O"]["familias"][k]["z"]
                                   for k in sc["O"]["familias"]}}
    return res


# --------------------------------------------------------------------------- nuestras obras

def nuestras(mod, filas, sc_prueba) -> dict:
    ref = sorted(sc_prueba[f["id"]]["ajustes"]["todas"]["z"] for f in filas
                 if f["prueba"] is True and f["grupo"] == "maestro")
    refm = sorted(sc_prueba[f["id"]]["ajustes"]["todas"]["z"] for f in filas
                  if f["prueba"] is True and f["grupo"] == "menor")
    por = defaultdict(list)
    for f in filas:
        if f["grupo"] == "nuestra":
            por[f["obra"]].append(f)
    res = {}
    for obra, fs in por.items():
        tramos = []
        for f in sorted(fs, key=lambda x: x["orden"]):
            s = B.puntuar(f["rasgos"], mod)
            fuera = {fam: B.fuera_de_banda(f["rasgos"], mod, fam)[:4] for fam in mod["familias"]}
            tramos.append({"compases": f["compases"], "z_todas": s["ajustes"]["todas"]["z"],
                           "clase": s["ajustes"]["todas"]["clase"],
                           "z": {k: v["z"] for k, v in s["familias"].items()},
                           "lado": {k: v["lado"] for k, v in s["familias"].items()}, "fuera": fuera})
        zt = float(np.mean([t["z_todas"] for t in tramos]))
        res[obra] = {"tramos": tramos, "z_todas": zt,
                     "pct_maestros_prueba": 100 * sum(x < zt for x in ref) / len(ref),
                     "pct_menores_prueba": 100 * sum(x < zt for x in refm) / len(refm),
                     "z_familia": {k: float(np.mean([t["z"][k] for t in tramos])) for k in mod["familias"]},
                     "lado": {k: max(("menor", "llm"), key=lambda l: sum(t["lado"][k] == l for t in tramos))
                              for k in mod["familias"]},
                     "clases": {c: sum(t["clase"] == c for t in tramos) for c in B.CLASES}}
    return res


# --------------------------------------------------------------------------- modelo frente a juez

def modelo_y_juez(prueba_res) -> dict:
    j = json.loads((DATOS / "juez.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(AQUI))
    import juez as JZ
    sc = prueba_res["_sc"]
    pares = {}
    for cod, a, b, _ in JZ.PARES_MENOR:
        pares[cod] = (a, b, "todas")
    for cod, a, b, _ in JZ.PARES_LLM:
        tipo = "textura" if b.startswith("AC") else "melodia"
        pares[cod] = (a, b, tipo)
    res = {}
    for cod, (a, b, aj) in pares.items():
        dz = sc[a]["ajustes"][aj]["z"] - sc[b]["ajustes"][aj]["z"]
        votos = [x for x in j["juicios"] if x["cod"] == cod and x["cond"] == "J2"]
        validos = [x for x in votos if not x["reconoce"]]
        res[cod] = {"modelo_acierta": dz > 0, "dz": dz,
                    "juez": [x["acierta"] for x in validos], "juez_todos": [x["acierta"] for x in votos]}
    out = {"pares": res}
    for tipo, pref in (("menor", "T"), ("llm", "L")):
        xs = {k: v for k, v in res.items() if k.startswith(pref)}
        mod_ok = sum(v["modelo_acierta"] for v in xs.values())
        jv = [a for v in xs.values() for a in v["juez"]]
        # combinación: el juez (mayoría de sus juicios válidos) cuando los hay; si empata o no hay, el modelo
        comb = []
        for v in xs.values():
            if v["juez"] and sum(v["juez"]) * 2 != len(v["juez"]):
                comb.append(sum(v["juez"]) * 2 > len(v["juez"]))
            else:
                comb.append(v["modelo_acierta"])
        acuerdo = [v for v in xs.values() if v["juez"] and all(x == v["juez"][0] for x in v["juez"])
                   and (v["juez"][0] == v["modelo_acierta"]) ]
        out[tipo] = {"modelo": [mod_ok, len(xs)], "juez_juicios": [sum(jv), len(jv)],
                     "juez_o_modelo": [sum(comb), len(comb)],
                     "acuerdo_pares": len(acuerdo), "acuerdo_aciertos": sum(v["modelo_acierta"] for v in acuerdo)}
    return out


def modelo_en_bfs(filas) -> dict:
    """Los 19 pares limpios de bueno-frente-a-simple (casi todos en el entrenamiento): la puntuación fuera de
    pliegue del modelo frente a J y J0 en los mismos pares."""
    import modelos as MO
    fam, val, tr = MO.filas_entrenamiento()
    mod = json.loads(B.MODELO.read_text(encoding="utf-8"))
    oof = json.loads((DATOS / "oof-guardia.json").read_text(encoding="utf-8"))   # z fuera de pliegue (guardia.py v2)
    sc_te = {f["id"]: B.puntuar(f["rasgos"], mod) for f in filas if f["prueba"] is True}
    def z(i):
        if i in oof and len(oof[i]) == 4:
            return sum(oof[i].values())
        return sc_te[i]["ajustes"]["todas"]["z"] if i in sc_te else None
    j = json.loads((DATOS / "juez.json").read_text(encoding="utf-8"))
    clave = {x["cod"]: x for x in j["juicios"] if x["cod"].startswith("B")}
    sys.path.insert(0, str(AQUI))
    import juez as JZ
    pares = {p["id"]: p for p in M.bfs.pares()}
    res = {}
    for pid in JZ.INVALIDADOS:
        p = pares[pid]
        za, zb = z(p["maestro"]), z(p["menor"])
        cod = "B" + pid[1:]
        vs = [x for x in j["juicios"] if x["cod"] == cod]
        res[pid] = {"modelo": None if za is None or zb is None else za > zb,
                    "J": [x["acierta"] for x in vs if x["cond"] == "J" and not x["reconoce"]],
                    "J0": [x["acierta"] for x in vs if x["cond"] == "J0" and not x["reconoce"]]}
    return {"pares": res, "modelo": [sum(bool(v["modelo"]) for v in res.values()),
                                     sum(v["modelo"] is not None for v in res.values())]}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    mod, ltm = B.cargar()
    filas = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))["filas"]
    piezas = pickle.loads((SAL / "_cache" / "piezas.pkl").read_bytes())
    out = {}
    p = prueba(mod, filas)
    out["prueba"] = {k: v for k, v in p.items() if k != "_sc"}
    print(json.dumps({k: v for k, v in out["prueba"].items() if k not in ("pares_llm", "pares_menor")},
                     ensure_ascii=False, indent=1, default=float))
    print("pares LLM", out["prueba"]["pares_llm"]["aciertos"], "/", out["prueba"]["pares_llm"]["n"],
          "; pares menor", {k: v for k, v in out["prueba"]["pares_menor"].items() if k != "detalle"})
    out["modelo_y_juez"] = modelo_y_juez(p)
    print("modelo y juez", {k: v for k, v in out["modelo_y_juez"].items() if k != "pares"})
    out["bfs"] = modelo_en_bfs(filas)
    print("bfs: modelo", out["bfs"]["modelo"])
    out["nuestras"] = nuestras(mod, filas, p["_sc"])
    for o, v in out["nuestras"].items():
        print(f"nuestra {o:24} z {v['z_todas']:+.2f}  pct M {v['pct_maestros_prueba']:.0f}  pct m "
              f"{v['pct_menores_prueba']:.0f}  " + " ".join(f"{k} {z:+.1f}({v['lado'][k]})"
                                                             for k, z in v["z_familia"].items()) + f"  {v['clases']}")
    out["goodhart"] = goodhart(mod, ltm, piezas, filas)
    for k, v in out["goodhart"].items():
        if k != "sobrerrepeticion":
            print("goodhart", k, v)
    out["contrafacticos"] = contrafacticos(mod, ltm)
    for k, v in out["contrafacticos"].items():
        print("contrafáctico", k, v["dir"], v["esperado"], {a: round(x, 2) for a, x in v["dz"].items()})
    out["lesiones"] = lesiones(mod, ltm, piezas, filas)
    for k, v in out["lesiones"]["resumen"].items():
        print("lesión", k, v)
    (DATOS / "evaluacion.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float),
                                           encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

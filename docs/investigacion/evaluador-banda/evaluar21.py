"""v2 frente a v2.1 (por carácter) en la prueba apartada, Goodhart, lesiones, contrafácticos y versiones de obras.

    python -I docs/investigacion/evaluador-banda/evaluar21.py medir     # rasgos de manipulaciones y obras → caché
    python -I docs/investigacion/evaluador-banda/evaluar21.py           # → datos/evaluacion21.json

Los modelos v2.1 son los de `caracter21.py final` (ajustados sin la prueba). La elección entre ellos ya está hecha
con la validación cruzada (`datos/cv21.json`); aquí solo se miden. Las manipulaciones son las de `evaluar.py`
(mismas piezas y mismos cortes); sus rasgos se miden una vez y se guardan en `datos/manip21.json` y
`datos/obras21.json`, y cada modelo puntúa los mismos rasgos.
"""
from __future__ import annotations

import json
import pickle
import statistics
import subprocess
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import banda as B  # noqa: E402
import caracter21 as C  # noqa: E402
import evaluar as EV  # noqa: E402
import medir as M  # noqa: E402

S, K = M.S, M.K
RAIZ = M.RAIZ
DATOS = AQUI / "datos"
SAL = AQUI / "salida"
CANDIDATOS = ["caracter/Ge", "caracter/C", "caracter/Cs", "caracter/Cd", "rapido/C", "rapido/Cs", "lento/Gd", "metro/C"]
GRUPOS = {x["id"]: x for x in json.loads((DATOS / "grupos.json").read_text(encoding="utf-8"))}


def modelos() -> dict:
    out = {"v2": json.loads(B.MODELO.read_text(encoding="utf-8"))}
    for c in CANDIDATOS:
        d, v = c.split("/")
        out[c] = json.loads((DATOS / f"modelo21-{d}-{v}.json").read_text(encoding="utf-8"))
    return out


def punt(nombre: str, mod: dict, r: dict, car: str | None, pulso: str = "4") -> dict:
    return B.puntuar(r, mod) if nombre == "v2" else C.puntuar21(r, mod, car, pulso)


def pulso_de(i: str) -> str:
    return str(GRUPOS.get(i, {}).get("pulso", "4"))


# --------------------------------------------------------------------------- fuera de banda

CLAVES = None


def fuera(nombre: str, mod: dict, r: dict, car: str | None, pulso: str = "4") -> int:
    """Rasgos (de las cuatro familias) fuera de P10–P90 de los maestros del entrenamiento de su grupo."""
    if nombre == "v2":
        banda = mod["banda"]
    else:
        gr = C.grupo_de_caracter(car, mod["division"], pulso)
        banda = {**mod["banda"]["*"], **mod["banda"].get(gr, {})}
    n = 0
    for k, b in banda.items():
        v = r.get(k)
        if v is None or v != v:
            continue
        n += v < b[0] - 1e-12 or v > b[4] + 1e-12
    return int(n)


# --------------------------------------------------------------------------- prueba apartada

def prueba(nombre, mod, filas) -> dict:
    JZ = EV._modulo("juez_eb", AQUI / "juez.py")
    te = [f for f in filas if f["prueba"] is True]
    sc = {f["id"]: punt(nombre, mod, f["rasgos"], f["caracter"], pulso_de(f["id"])) for f in te}
    g = {f["id"]: f for f in te}

    def z(i, aj):
        return sc[i]["ajustes"][aj]["z"]
    Mi = [f["id"] for f in te if f["grupo"] == "maestro"]
    mi = [f["id"] for f in te if f["grupo"] == "menor"]
    Lm = [f["id"] for f in te if f["grupo"] == "llm" and f["tipo_llm"] == "melodia"]
    La = [f["id"] for f in te if f["grupo"] == "llm" and f["tipo_llm"] == "acompanamiento"]
    r = {"auc": {"M-m todas": EV.auc([z(i, "todas") for i in Mi], [z(i, "todas") for i in mi]),
                 "M-m textura": EV.auc([z(i, "textura") for i in Mi], [z(i, "textura") for i in mi]),
                 "M-m melodia": EV.auc([z(i, "melodia") for i in Mi], [z(i, "melodia") for i in mi]),
                 "M-Lmel melodia": EV.auc([z(i, "melodia") for i in Mi], [z(i, "melodia") for i in Lm]),
                 "M-Lac textura": EV.auc([z(i, "textura") for i in Mi], [z(i, "textura") for i in La])}}
    num = den = 0.0
    for car in ("lento", "moderado", "rapido"):
        a = [z(i, "todas") for i in Mi if g[i]["caracter"] == car]
        b = [z(i, "todas") for i in mi if g[i]["caracter"] == car]
        if a and b:
            num += EV.auc(a, b) * len(a) * len(b)
            den += len(a) * len(b)
    r["auc"]["M-m todas, mismo carácter"] = num / den
    pm = [(cod, a, b) for cod, a, b, _ in JZ.PARES_MENOR]
    r["pares_menor"] = {aj: int(sum(z(a, aj) > z(b, aj) for _, a, b in pm)) for aj in ("todas", "melodia", "textura")}
    r["pares_menor"]["n"] = len(pm)
    r["pares_menor"]["detalle"] = {cod: round(z(a, "todas") - z(b, "todas"), 2) for cod, a, b in pm}
    pl = [(f["original"], f["id"], EV.ajuste_de(f)) for f in te if f["grupo"] == "llm" and f["original"] in g]
    r["pares_llm"] = [int(sum(z(a, aj) > z(b, aj) for a, b, aj in pl)), len(pl)]
    tres = {}
    for aj, tl in (("melodia", "melodia"), ("textura", "acompanamiento")):
        ac = defaultdict(lambda: [0, 0])
        for f in te:
            if f["grupo"] == "llm" and f["tipo_llm"] != tl:
                continue
            ac[f["grupo"]][1] += 1
            ac[f["grupo"]][0] += int(sc[f["id"]]["ajustes"][aj]["clase"] == f["grupo"])
        tres[aj] = {"por_clase": dict(ac), "exactitud_equilibrada": float(np.mean([v[0] / v[1] for v in ac.values()]))}
    r["tres_clases"] = tres
    # rasgos fuera de banda de los maestros de la prueba (y del op. 69)
    nf = {i: fuera(nombre, mod, g[i]["rasgos"], g[i]["caracter"], pulso_de(i)) for i in Mi}
    r["fuera_de_banda"] = {"media": float(np.mean(list(nf.values()))), "mediana": float(np.median(list(nf.values()))),
                           "por_caracter": {c: float(np.mean([v for i, v in nf.items() if g[i]["caracter"] == c]))
                                            for c in ("lento", "moderado", "rapido")},
                           "op69": {i: v for i, v in nf.items() if "op69" in i},
                           "n_rasgos": len(mod["banda"] if nombre == "v2" else mod["banda"]["*"])}
    # z de los maestros de la prueba por carácter (¿castiga al rápido?)
    r["z_maestros_por_caracter"] = {c: float(np.median([z(i, "todas") for i in Mi if g[i]["caracter"] == c]))
                                    for c in ("lento", "moderado", "rapido")}
    r["z_op69"] = {i: round(z(i, "todas"), 2) for i in Mi if "op69" in i}
    return r


# --------------------------------------------------------------------------- manipulaciones (rasgos en caché)

def medir_manip() -> list[dict]:
    mod, ltm = B.cargar()
    filas = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))["filas"]
    piezas = pickle.loads((SAL / "_cache" / "piezas.pkl").read_bytes())
    te = {f["id"]: f for f in filas if f["prueba"] is True}
    out = []
    # juguetes de test_superficie (sin carácter: moderado)
    TP = EV._modulo("test_superficie", RAIZ / "herramientas" / "pruebas" / "test_superficie.py")
    toys = {"buena": TP.BUENA, "simple": TP.SIMPLE, "buena-celula-x8": TP.BUENA[:2] * 8,
            "buena-compas-x16": [TP.BUENA[0]] * 16}
    for nombre, mel in toys.items():
        ly = EV.toy_ly(nombre, mel, TP.BAJO)
        ps, pk = EV.cargar_ly(ly, "re mayor", "4", ["violin"], ["piano-izq"], f"toy-{nombre}")
        fs, fk, _ = M.fragmentos(ps, pk, f"toy-{nombre}")
        out.append({"tipo": "juguete", "id": nombre, "caracter": "moderado", "rasgos": M.rasgos(fs, fk, ltm)})
    # sobrerrepetición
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
        manip = {"bucle de 2 compases": [ps.compases[j], ps.compases[j + 1]] * (n // 2),
                 "bucle de 1 compás": [ps.compases[j]] * n,
                 "cada compás dos veces": [c for c in orig[: n // 2] for _ in (0, 1)]}
        for tm, cs in manip.items():
            try:
                fs, fk = EV.repetida(ps, pk, cs, f"{i}-rep")
                r = M.rasgos(fs, fk, ltm)
            except Exception as e:  # noqa: BLE001
                print("sin repetida", i, tm, e)
                continue
            if r:
                out.append({"tipo": "sobrerrepeticion", "id": i, "grupo": f["grupo"], "manip": tm,
                            "caracter": f["caracter"], "rasgos": r})
        print("sobrerrepetición", i, flush=True)
    # lesiones
    LE = EV._modulo("lesiones_ac", EV.INV / "discriminador-armonia-capas" / "lesiones.py")
    Cm = sys.modules["comun"]
    for i, f in te.items():
        if f["grupo"] != "maestro" or not piezas.get(i):
            continue
        fs, fk, _ = M.fragmentos(*piezas[i], i)
        if len(fk.armonia) < 2 * len(fk.compases):
            continue
        base = M.rasgos(M.desde_capas(fk), fk, ltm)
        if not base:
            continue
        out.append({"tipo": "lesion", "id": i, "manip": "base", "caracter": f["caracter"], "rasgos": base})
        for nom, fn in LE.LESIONES.items():
            try:
                acomp, n = fn(fk, Cm.acordes(fk))
            except Exception as e:  # noqa: BLE001
                print("lesión falla", nom, i, e)
                continue
            if n == 0:
                continue
            fk2 = K.con_capas(fk, acomp, f"{i}-{nom}")
            r = M.rasgos(M.desde_capas(fk2), fk2, ltm)
            if r:
                out.append({"tipo": "lesion", "id": i, "manip": nom, "caracter": f["caracter"], "rasgos": r})
        print("lesiones", i, flush=True)
    # contrafácticos de sencillez-justa
    CF = EV._modulo("contrafacticos_sj", EV.INV / "sencillez-justa" / "contrafacticos.py")
    cfgs = M.bfs.cfgs()
    for e in CF.EXPERIMENTOS:
        c = cfgs[e["pieza"]]
        o, x = CF.rutas(e)
        for et, ly in (("O", o), ("X", x)):
            ps, pk = EV.cargar_ly(ly, c["tonalidad"], str(c.get("pulso", "4")), c["melodia"], c["bajo"],
                                  f"cf-{e['id']}-{et}")
            fs, fk, _ = M.fragmentos(ps, pk, f"cf-{e['id']}-{et}", plegar=False)
            out.append({"tipo": "contrafactico", "id": e["id"], "manip": et, "dir": e["dir"],
                        "caracter": c.get("caracter") or GRUPOS.get(e["pieza"], {}).get("caracter"),
                        "pulso": str(c.get("pulso", "4")), "rasgos": M.rasgos(fs, fk, ltm)})
    (DATOS / "manip21.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return out


# --------------------------------------------------------------------------- obras y versiones (rasgos por tramo)

def _plan_args(plan: dict) -> tuple:
    obra, estilo = plan.get("obra", {}), plan.get("estilo", {})
    mel = estilo.get("melodia") or ["violin", "cello", "viola"]
    baj = estilo.get("bajo") or ["piano-izq"]
    return (obra.get("tonalidad"), str(obra.get("unidad_tempo", "4")), [mel] if isinstance(mel, str) else mel,
            [baj] if isinstance(baj, str) else baj)


def _git(rev: str, ruta: str) -> str | None:
    p = subprocess.run(["git", "show", f"{rev}:{ruta}"], cwd=RAIZ, capture_output=True)
    return p.stdout.decode("utf-8") if p.returncode == 0 else None


def obras_a_medir() -> list[dict]:
    """(clave, ly, plan, carácter, serie, orden) de las particellas, las versiones del Scherzo y del Rondó, y las
    versiones de git de las obras con historial."""
    o = []
    P = RAIZ / "docs" / "investigacion" / "metodo-2-1" / "particellas"
    sch = RAIZ / "obras" / "2026-12-15-scherzo-del-reloj"
    ron = RAIZ / "obras" / "2026-12-14-rondo-brillante"
    for x in "abc":
        o.append({"clave": f"variante-{x}", "ly": P / f"variante-{x}.ly", "plan": P / f"plan-{x}.toml", "serie": "particellas (obra)"})
        o.append({"clave": f"particella-{x}", "ly": P / f"particella-{x}.ly", "plan": P / f"plan-{x}.toml", "serie": "particellas"})
    o.append({"clave": "scherzo-v1", "ly": sch / "candidatos" / "version-1.ly", "plan": sch / "plan.toml", "serie": "scherzo"})
    o.append({"clave": "scherzo-v2", "ly": sch / "scherzo-del-reloj.ly", "plan": sch / "plan.toml", "serie": "scherzo"})
    o.append({"clave": "scherzo-v3", "ly": sch / "scherzo-del-reloj-v3.ly", "plan": sch / "plan-v3.toml", "serie": "scherzo"})
    o.append({"clave": "rondo", "ly": ron / "rondo-brillante.ly", "plan": ron / "plan.toml", "serie": "scherzo"})
    o.append({"clave": "rondo-ref-plan-scherzo", "ly": sch / "referencias" / "referencia-rondo.ly", "plan": sch / "plan.toml",
              "serie": "scherzo"})
    if (ron / "rondo-brillante-v1.ly").exists():
        o.append({"clave": "rondo-v1", "ly": ron / "rondo-brillante-v1.ly", "plan": ron / "plan-v1.toml", "serie": "rondo"})
    # versiones de git
    dest = SAL / "versiones21"
    dest.mkdir(parents=True, exist_ok=True)
    for carpeta, slug in (("2026-12-13-intermezzo-primera-luz", "intermezzo-primera-luz"),
                          ("2026-12-13-largo-en-do", "largo-en-do"), ("2026-12-13-romanza-en-sol", "romanza-en-sol")):
        revs = subprocess.run(["git", "log", "--format=%h", "--reverse", "--", f"obras/{carpeta}/{slug}.ly"], cwd=RAIZ,
                              capture_output=True, text=True).stdout.split()
        for k, rev in enumerate(revs):
            txt = _git(rev, f"obras/{carpeta}/{slug}.ly")
            plan = _git(rev, f"obras/{carpeta}/plan.toml")
            if not txt:
                continue
            ly = dest / f"{slug}@{rev}.ly"
            ly.write_text(txt, encoding="utf-8")
            pp = dest / f"{slug}@{rev}.toml"
            pp.write_text(plan or (RAIZ / "obras" / carpeta / "plan.toml").read_text(encoding="utf-8"), encoding="utf-8")
            o.append({"clave": f"{slug}@{rev}", "ly": ly, "plan": pp, "serie": slug, "orden": k, "rev": rev})
    return o


def medir_obras() -> dict:
    sys.path.insert(0, str(RAIZ))
    from herramientas import evaluador as HE
    _, _, _, ltm = HE._modulos()
    res = {}
    for x in obras_a_medir():
        plan = tomllib.loads(Path(x["plan"]).read_text(encoding="utf-8"))
        ton, pulso, mel, baj = _plan_args(plan)
        try:
            vs, quitados = HE.tramos(Path(x["ly"]).resolve(), ton, pulso, mel, baj)
        except Exception as e:  # noqa: BLE001
            print("no se mide", x["clave"], e)
            continue
        tr = []
        for fs, fk, (a, b) in vs:
            r = M.rasgos(fs, fk, ltm)
            if r:
                tr.append({"compases": [a, b], "rasgos": r})
        res[x["clave"]] = {**{k: str(v) for k, v in x.items() if k in ("ly", "plan", "serie", "rev")},
                           "orden": x.get("orden"), "pulso": pulso, "caracter_plan": plan.get("obra", {}).get("caracter"),
                           "tempo": plan.get("obra", {}).get("tempo"), "tramos": tr, "plegados": len(quitados)}
        print("obra", x["clave"], len(tr), "tramos", flush=True)
    (DATOS / "obras21.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    return res


def caracter_obra(o: dict) -> str:
    sys.path.insert(0, str(RAIZ))
    from herramientas import evaluador as HE
    return HE.deducir_caracter(o.get("caracter_plan"), o.get("tempo"), o.get("pulso"))[0] \
        if hasattr(HE, "deducir_caracter") else _caracter_simple(o)


def _caracter_simple(o: dict) -> str:
    gen = (o.get("caracter_plan") or "").lower()
    if gen in ("scherzo", "rondo", "tarantela", "csardas"):
        return "rapido"
    if gen in ("largo", "arioso", "lamento"):
        return "lento"
    return "moderado"


def puntuar_obra(nombre, mod, o: dict, car: str) -> dict:
    sc = [punt(nombre, mod, t["rasgos"], car, o["pulso"]) for t in o["tramos"]]
    return {"todas": statistics.median(s["ajustes"]["todas"]["z"] for s in sc),
            "familias": {f: statistics.median(s["familias"][f]["z"] for s in sc) for f in C.T4},
            "fuera": statistics.median(fuera(nombre, mod, t["rasgos"], car, o["pulso"]) for t in o["tramos"])}


# --------------------------------------------------------------------------- principal

def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["medir"]:
        medir_manip()
        medir_obras()
        return 0
    if sys.argv[1:] == ["obras"]:
        medir_obras()
        return 0
    mods = modelos()
    filas = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))["filas"]
    man = json.loads((DATOS / "manip21.json").read_text(encoding="utf-8"))
    obras = json.loads((DATOS / "obras21.json").read_text(encoding="utf-8"))
    te = {f["id"]: f for f in filas if f["prueba"] is True}
    out = {}
    for nombre, mod in mods.items():
        r = {"prueba": prueba(nombre, mod, filas)}
        p = r["prueba"]
        # Goodhart
        toys = {x["id"]: punt(nombre, mod, x["rasgos"], "moderado")["ajustes"]["melodia"]["z"]
                for x in man if x["tipo"] == "juguete"}
        g = {}
        for x in man:
            if x["tipo"] != "sobrerrepeticion":
                continue
            z0 = punt(nombre, mod, te[x["id"]]["rasgos"], x["caracter"], pulso_de(x["id"]))["ajustes"]["melodia"]["z"]
            s1 = punt(nombre, mod, x["rasgos"], x["caracter"], pulso_de(x["id"]))
            g.setdefault((x["grupo"], x["manip"]), []).append((s1["ajustes"]["melodia"]["z"] - z0, s1["ajustes"]["melodia"]["clase"]))
        r["goodhart"] = {"juguetes": toys, **{f"{gr} — {tm}": {"n": len(v), "bajan": sum(d < 0 for d, _ in v),
                                                              "media_dz": float(np.mean([d for d, _ in v])),
                                                              "clase_menor": sum(c == "menor" for _, c in v)}
                                             for (gr, tm), v in g.items()}}
        # lesiones (ajuste todas)
        base = {x["id"]: punt(nombre, mod, x["rasgos"], x["caracter"], pulso_de(x["id"]))
                for x in man if x["tipo"] == "lesion" and x["manip"] == "base"}
        les = defaultdict(list)
        for x in man:
            if x["tipo"] == "lesion" and x["manip"] != "base":
                s1 = punt(nombre, mod, x["rasgos"], x["caracter"], pulso_de(x["id"]))
                les[x["manip"]].append(s1["ajustes"]["todas"]["z"] - base[x["id"]]["ajustes"]["todas"]["z"])
        r["lesiones"] = {k: {"n": len(v), "bajan": int(sum(d < 0 for d in v)), "media_dz": float(np.mean(v))}
                         for k, v in les.items()}
        # contrafácticos
        cf = defaultdict(dict)
        for x in man:
            if x["tipo"] == "contrafactico":
                cf[x["id"]][x["manip"]] = (punt(nombre, mod, x["rasgos"], x["caracter"], x.get("pulso", "4"))
                                           ["ajustes"]["todas"]["z"], x["dir"])
        r["contrafacticos"] = {k: {"dz": v["X"][0] - v["O"][0],
                                   "acierta": (v["X"][0] - v["O"][0]) * (-1 if v["O"][1] == "m" else 1) > 0}
                               for k, v in cf.items()}
        # obras y versiones
        r["obras"] = {k: {**puntuar_obra(nombre, mod, o, caracter_obra(o)), "caracter": caracter_obra(o)}
                      for k, o in obras.items() if o["tramos"]}
        out[nombre] = r
        pr = p
        print(f"\n== {nombre}")
        print(f"  AUC M–m todas {pr['auc']['M-m todas']:.3f} (mismo carácter {pr['auc']['M-m todas, mismo carácter']:.3f}) · "
              f"textura {pr['auc']['M-m textura']:.3f} · M–Lmel {pr['auc']['M-Lmel melodia']:.3f} · "
              f"M–Lac {pr['auc']['M-Lac textura']:.3f}")
        print(f"  pares menor {pr['pares_menor']['todas']}/{pr['pares_menor']['n']} (textura {pr['pares_menor']['textura']}),"
              f" pares LLM {pr['pares_llm']}, tres clases mel {pr['tres_clases']['melodia']['exactitud_equilibrada']:.3f}"
              f" tex {pr['tres_clases']['textura']['exactitud_equilibrada']:.3f}")
        print(f"  fuera de banda (maestros de la prueba): media {pr['fuera_de_banda']['media']:.1f} de "
              f"{pr['fuera_de_banda']['n_rasgos']}; op69 {pr['fuera_de_banda']['op69']}; z maestros por carácter "
              + str({k: round(v, 2) for k, v in pr['z_maestros_por_caracter'].items()}) + f"; z op69 {pr['z_op69']}")
        print("  juguetes", {k: round(v, 2) for k, v in toys.items()})
        for k, v in r["goodhart"].items():
            if k != "juguetes":
                print("  goodhart", k, v)
        print("  lesiones", {k: (v["bajan"], v["n"], round(v["media_dz"], 2)) for k, v in r["lesiones"].items()})
        print("  contrafácticos", sum(v["acierta"] for v in r["contrafacticos"].values()), "/", len(r["contrafacticos"]),
              {k: round(v["dz"], 2) for k, v in r["contrafacticos"].items()})
        print("  obras", {k: (round(v["todas"], 2), v["caracter"]) for k, v in r["obras"].items()})
    (DATOS / "evaluacion21.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

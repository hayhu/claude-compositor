# Copia de medir.py del estudio «perfil fuera de banda» (docs/investigacion/perfil-fuera-de-banda.md, apéndice),
# sin cambios: aquí solo se usa medir(p) para situar los rellenos del AMT frente a los maestros lentos.
"""Perfil fuera de banda: todas las medidas calibradas, con el mismo código, en los maestros y en nuestras obras.

    python -I medir.py [--solo-nuestras] [--procesos 5]   →  medidas.jsonl (una pieza por línea)

Cada pieza se mide «como el corpus»: sin plan (solo el pulso, el estilo y el carácter), con la melodía y el bajo
dados (en las nuestras: el solista y piano-izq) y la tonalidad de la ficha o del plan. Así las nuestras y los
maestros pasan exactamente por el mismo camino (el plan cambiaría los segmentos armónicos y el bajo).
"""
from __future__ import annotations

import json
import math
import sys
import time
import tomllib
import traceback
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
AQUI = Path(__file__).resolve().parent

ESTILO_COMPOSITOR = {"romantico": "F. Chopin", "neoclasico": None, "clasico": "W. A. Mozart"}


def nuestras() -> list[dict]:
    res = []
    lys = []
    for m in ("m24", "m25", "m26", "m27", "m28", "m29", "m30", "m31"):
        for e in ("lento-chelo", "lento-violin", "vals", "rapido-brillante", "danza-compuesta", "neoclasico"):
            ly = RAIZ / f"examen/obras/{m}/{e}/{e}.ly"
            if ly.exists():
                lys.append((f"{m} {e}", ly, ly.parent / "plan.toml", e))
    base = RAIZ / "obras"
    lys += [("Vals v4", base / "2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.ly",
             base / "2026-12-15-vals-del-ultimo-baile/plan-v4.toml", "vals"),
            ("Rondó", base / "2026-12-14-rondo-brillante/rondo-brillante.ly",
             base / "2026-12-14-rondo-brillante/plan.toml", "rapido-brillante"),
            ("Tarantela", base / "2026-12-14-tarantela-en-mi/tarantela-en-mi.ly",
             base / "2026-12-14-tarantela-en-mi/plan.toml", "danza-compuesta"),
            ("Humoresque", base / "2026-12-14-humoresque-en-fa/humoresque-en-fa.ly",
             base / "2026-12-14-humoresque-en-fa/plan.toml", "humoresque"),
            ("Nocturno v2", base / "2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas-v2.ly",
             base / "2026-12-15-nocturno-dos-orillas/plan-v2.toml", "lento-chelo")]
    car_encargo = {"lento-chelo": "lento", "lento-violin": "lento", "vals": "moderado", "neoclasico": "moderado",
                   "rapido-brillante": "rapido", "danza-compuesta": "rapido", "humoresque": "moderado"}
    for nombre, ly, plan_p, enc in lys:
        plan = tomllib.loads(plan_p.read_text(encoding="utf-8"))
        o = plan.get("obra", {})
        texto = ly.read_text(encoding="utf-8")
        solista = "cello" if 'Staff = "cello"' in texto else "violin"
        res.append({"id": nombre, "grupo": "nuestra", "ly": str(ly.relative_to(RAIZ).as_posix()),
                    "melodia": [solista], "bajo": ["piano-izq"], "pulso": str(o.get("unidad_tempo", "4")),
                    "tempo_negra": None, "tonalidad": o.get("tonalidad"), "tipo": o.get("caracter"),
                    "estilo_plan": o.get("estilo"), "compositor": None, "etiqueta": car_encargo[enc]})
    return res


def maestros() -> list[dict]:
    res = []
    for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]:
        if p.get("melodia") and p.get("bajo") and set(p["melodia"]) & set(p["bajo"]):
            continue                                   # cuerda sola: sin melodía acompañada
        res.append({"id": p["id"], "grupo": "maestro", "ly": p["ly"], "melodia": p.get("melodia"),
                    "bajo": p.get("bajo", ["piano-izq"]), "pulso": str(p.get("pulso", "4")),
                    "tempo_negra": p.get("tempo_negra"), "tonalidad": p.get("tonalidad"), "tipo": p.get("tipo"),
                    "compositor": p.get("compositor"), "etiqueta": p.get("caracter"),
                    "grupos_corpus": p.get("grupos", [])})
    return res


def pedagogicos() -> list[dict]:
    res = []
    for p in tomllib.loads((RAIZ / "repertorio/corpus-pedagogico.toml").read_text(encoding="utf-8"))["pieza"]:
        res.append({"id": p["id"], "grupo": "menor" if p.get("nivel") == "menor" else "ped_maestro", "ly": p["ly"],
                    "melodia": p.get("melodia"), "bajo": p.get("bajo", ["piano-izq"]), "pulso": str(p.get("pulso", "4")),
                    "tempo_negra": p.get("tempo_negra"), "tonalidad": p.get("tonalidad"), "tipo": p.get("tipo"),
                    "compositor": p.get("compositor"), "etiqueta": p.get("caracter"), "grupos_corpus": p.get("grupos", [])})
    return res


def _num(x):
    if isinstance(x, bool):
        return float(x)
    if isinstance(x, (int, float)) and not (isinstance(x, float) and math.isnan(x)):
        return float(x)
    return None


def _plano(prefijo: str, d: dict, out: dict, claves=None) -> None:
    for k, v in d.items():
        if claves is not None and k not in claves:
            continue
        x = _num(v)
        if x is not None:
            out[f"{prefijo}.{k}"] = x


def medir(p: dict) -> dict:
    import io, contextlib
    from herramientas import analisis_bajo as ab
    from herramientas import analisis_forma as af
    from herramientas import analisis_gramatica as ag
    from herramientas import analisis_oficio as of
    from herramientas import analisis_repeticion as ar
    from herramientas import analisis_global as gl
    from herramientas import perfil_estilo as pe
    from herramientas import calibrar_paralelas as cpar
    from herramientas import calibrar_figura as cfig
    from herramientas import calibrar_escritura as cesc
    from herramientas import calibrar_global as cglo
    from herramientas import calibrar_economia as ceco
    from herramientas import calibrar_caracter as ccar
    from herramientas import calibrar_repeticion as crep
    from herramientas.analisis_musical import Analisis
    from herramientas.analizar import Hallazgo, construir_partes
    t0 = time.time()
    r = {"id": p["id"], "grupo": p["grupo"], "etiqueta": p.get("etiqueta"), "tipo": p.get("tipo"),
         "compositor": p.get("compositor"), "grupos_corpus": p.get("grupos_corpus", []), "m": {}, "errores": {},
         "extra": {}}
    m = r["m"]
    ly = RAIZ / p["ly"]
    mel, baj, pulso, tn, ton = p["melodia"], p["bajo"], p["pulso"], p.get("tempo_negra"), p.get("tonalidad")
    sink = io.StringIO()

    def paso(nombre, f):
        try:
            with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
                f()
        except BaseException as e:  # noqa: BLE001
            r["errores"][nombre] = f"{type(e).__name__}: {e}"[:300]

    try:
        ev = pe._eventos(ly)
    except BaseException as e:  # noqa: BLE001
        r["errores"]["eventos"] = str(e)
        return r
    a = Analisis(construir_partes(ev), ev, {"obra": {"unidad_tempo": pulso}}, Hallazgo)
    largo = sum(a.largo[c] for c in a.compases)
    minutos = 4 * largo / tn if tn else None
    negras = crep.negras_por_minuto(ev, tn) if tn else gl.negras_por_minuto(a, None)[1]
    r["negras"] = round(negras, 1)
    r["car_tempo"] = gl.caracter(negras)
    r["n_compases"] = len(a.compases)

    def bajo():
        x = ab.medir(a, mel, baj)
        _plano("bajo", x, m, set(__import__("herramientas.calibrar_bajo", fromlist=["x"]).ESCALARES))
        for k in ("clavado", "saltarin"):
            if isinstance(x.get(k), dict):
                _plano(f"bajo.{k}", x[k], m)
    paso("bajo", bajo)

    def forma():
        x = af.medir(a, mel, minutos, tn, pulso)
        from herramientas.calibrar_forma import ESCALARES
        _plano("forma", x, m, set(ESCALARES))
        r["extra"]["forma_secciones"] = [f"{s['letra']}{s['inicio']}-{s['fin']}" for s in x["secciones"]]
    paso("forma", forma)

    def gram():
        x = ag.medir(a, mel, baj, ton)
        from herramientas.calibrar_gramatica import ESCALARES
        _plano("gram", x, m, set(ESCALARES))
        r["extra"]["formulas"] = [c["formula"] for c in x["cadencias"] if not c["repite"]]
    paso("gram", gram)

    def paral():
        x = cpar.medir(a)
        n = max(1, x["compases"])
        for k in ("nota", "pulso", "pulso_salto", "pulso_2"):
            m[f"paral.{k}_100c"] = 100 * x[k] / n
    paso("paral", paral)

    def figura():
        x = cfig.medir(ev, mel, pe.unidad_pulso(pulso))
        _plano("figura", x, m, {"acent_10c", "todas_10c", "compases_pct", "acent_pct_ajenas"})
    paso("figura", figura)

    def rep():
        x = ar.medir(ev, mel, baj, pe.unidad_pulso(pulso))
        _plano("rep", ar.planas(x), m)
        conf = ar.configuraciones(x)
        r["extra"]["rep_config"] = conf
        for k, cs in conf.items():
            if cs:
                for c in ar.CONFIGURACIONES:
                    m[f"rep.config_{k}_{c}"] = 100 * sum(1 for y in cs if y == c) / len(cs)
    paso("rep", rep)

    def escr():
        ae_a = Analisis(construir_partes(ev), ev, {"obra": {"unidad_tempo": pulso}}, Hallazgo)
        x = cesc.resumen(ae_a, mel)
        n = max(1, x["n_compases"])
        for d, cs in x["casos"].items():
            if x["aplica"].get(d, True):
                m[f"escr.{d}"] = 100 * len({c for c, _ in cs}) / n
        r["extra"]["textura"] = x["textura"]
    paso("escr", escr)

    def oficio():
        mm, acomp, bb = of.pentagramas(a, mel, baj)
        n0 = max(1, len(a.compases))
        figs = of.figuras(a, acomp)
        m["oficio.figura_pct"] = max((100 * sum(len(x) for x in rs if len(x) >= 4) / n0 for rs in figs.values()),
                                     default=0)
        reg = of.regresos(a, mm, bb)
        m["oficio.regreso_bajo"] = 100 * sum(len(t) for t, _, _ in reg) / n0
        m["oficio.regreso_igual"] = 100 * sum(len(t) for t, _, igual in reg if igual) / n0
        m["oficio.encima"] = float(of.encima_del_solista(a, mm)[0])
        _plano("oficio", of.melodia_huella(a, mm), m)
        m["oficio.par_int_100"] = 100 * len(of.paralelas_interiores(a)) / n0
        m["oficio.escalera"] = float(max((len(x) for x in of.escaleras(a, mm)), default=0))
        graves = [x.midi for q in bb for x in of._notas(a, q)]
        if graves:
            m["oficio.bajo_min"] = float(min(graves))
        m["oficio.redundantes_100c"] = 100 * len(of.dinamicas_redundantes(a)) / n0
    paso("oficio", oficio)

    def glob():
        x = cglo.medir(ly, None, mel, baj, tn, tonalidad=ton, pulso=pulso)
        x.pop("_detalle", None)
        x.pop("_piano", None)
        _plano("global", x, m)
        if x.get("frases"):
            for k in ("sin_cambio", "sec_fr", "sin_culm"):
                if k in x:
                    m[f"global.{k}_pct"] = 100 * x[k] / x["frases"]
    paso("global", glob)

    def eco():
        x = ceco.medir(ly, None, mel, tn, pulso)
        _plano("eco", {k: v for k, v in x.items() if not k.startswith("_")}, m)
    paso("eco", eco)

    def carac():
        q = {"id": p["id"], "ly": p["ly"], "melodia": mel, "bajo": baj, "pulso": pulso, "tempo_negra": tn,
             "tipo": p.get("tipo"), "compositor": p.get("compositor") or ESTILO_COMPOSITOR.get(p.get("estilo_plan"))}
        x = ccar.medir_pieza(q)
        if x is None:
            raise RuntimeError("medir_pieza: None")
        for k in ("figura_racha", "bajo_racha", "bajo_comun", "calco_pct", "linea_larga", "nuevo_60_80"):
            v = _num(x.get(k))
            if v is not None:
                m[f"car.{k}"] = v
        if x.get("voz"):
            m["car.voz_pct"] = 100 * x["voz"]["pct"]
            r["extra"]["voz_textura"] = x["voz"]["textura"]
        r["extra"]["avisos"] = x["avisos"]
        r["extra"]["familia"] = x["familia"]
    paso("car", carac)

    def estilo():
        if not ton:
            raise RuntimeError("sin tonalidad")
        x = pe.Medidor(ly, ton, pulso, mel, baj).medir()
        _plano("estilo", x, m)
    paso("estilo", estilo)
    r["segundos"] = round(time.time() - t0, 1)
    return r


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo-nuestras", action="store_true")
    ap.add_argument("--procesos", type=int, default=5)
    ap.add_argument("--salida", default=str(AQUI / "medidas.jsonl"))
    ap.add_argument("--limite", type=int)
    ap.add_argument("--pedagogico", action="store_true")
    args = ap.parse_args()
    piezas = pedagogicos() if args.pedagogico else nuestras() + ([] if args.solo_nuestras else maestros())
    if args.limite:
        piezas = piezas[:args.limite]
    hechas = set()
    sal = Path(args.salida)
    if sal.exists():
        hechas = {json.loads(l)["id"] for l in sal.read_text(encoding="utf-8").splitlines() if l.strip()}
    piezas = [p for p in piezas if p["id"] not in hechas]
    print(len(piezas), "piezas", flush=True)
    with ProcessPoolExecutor(max_workers=args.procesos) as ex, sal.open("a", encoding="utf-8") as f:
        for r in ex.map(medir, piezas):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            f.flush()
            print(r["id"], r.get("segundos"), len(r["m"]), "errores:", list(r["errores"]), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

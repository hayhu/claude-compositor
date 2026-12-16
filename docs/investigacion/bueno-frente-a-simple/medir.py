"""Evaluadores A y B, avisos de economía y de piano en los pares maestro–menor.

    python -I docs/investigacion/bueno-frente-a-simple/medir.py        # → datos/medidas.json

- **A** (modelo de superficie congelado, `repertorio/perfiles/superficie-modelo.json`) y **B** (el modelo
  ciego a la guía, `discriminador-superficie/datos/modelo-ciego-guia.json`), tal cual.
- **A\\*** y **B\\***: el mismo ajuste (λ = 10, clases equilibradas, los mismos rasgos) sin los maestros de
  la prueba que estaban en el entrenamiento (13 del corpus), para que ningún maestro se puntúe dentro de
  muestra. Es la cifra principal; A y B tal cual, como control.
- El LTM de los rasgos de expectativa: el del pliegue que no vio la pieza (las del corpus) o el del
  pliegue 0, el de la herramienta (las nuevas).
- Fragmento plegado (principal) y desplegado (control): ver bfs.py.
- Economía (`calibrar_economia.medir` y sus avisos) y piano (`analisis_piano.medir`) en la obra entera.
  En el piano solo, `analisis_piano` se usa adaptado: la m.d. hace de «cuerda» (el canto) y la m.i. de
  piano (el acompañamiento); así sale qué compases del acompañamiento son fórmula (Alberti, «oom-pah»,
  acorde repetido, figura repetida) y cuáles línea propia. El doblaje y el enmascaramiento no significan
  nada ahí y no se usan.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import bfs as C  # noqa: E402

DISC = C.RAIZ / "docs" / "investigacion" / "discriminador-superficie"
sys.path.insert(0, str(DISC))


def modelos():
    import base as B  # noqa: F401  (carga del estudio)
    import congelar as K
    import modelo as M
    import validacion as V
    ruta = C.DATOS / "modelos-sin-prueba.json"
    cf = C.cfgs()
    en_corpus = sorted({p[r] for p in C.pares() for r in ("maestro", "menor")
                        if cf[p[r]]["_manifiesto"] == "corpus.toml"})
    if ruta.exists():
        mods = json.loads(ruta.read_text(encoding="utf-8"))
        if mods.get("fuera") == en_corpus:
            return mods, en_corpus
    filas, claves = M.cargar()
    ks = K.rasgos_congelados(claves)
    datos = [f for f in filas if f["grupo"] == "pastiche" or (f["grupo"] == "maestro" and f["obra"] not in set(en_corpus))]
    mA = K.ajustar(datos, ks)
    mB = K.ajustar(datos, [k for k in ks if k not in V.GUIA])
    mods = {"fuera": en_corpus, "A*": mA, "B*": mB,
            "A": json.loads((C.RAIZ / "repertorio/perfiles/superficie-modelo.json").read_text(encoding="utf-8")),
            "B": json.loads((DISC / "datos/modelo-ciego-guia.json").read_text(encoding="utf-8"))}
    C.guardar_json("modelos-sin-prueba.json", mods)
    print(f"A* sin {len(en_corpus)} maestros: {mA['n_maestros']} maestros, AUC CV {mA['auc_cv']:.3f}; "
          f"B*: {len(mB['rasgos'])} rasgos, AUC CV {mB['auc_cv']:.3f}")
    return mods, en_corpus


def ltms():
    import base as B
    pzs, _ = B.piezas()
    return B.ltms(pzs)


def puntuar(r: dict, mod: dict) -> tuple[float, float]:
    s = mod["intercepto"] + sum((r[k] - mu) / sd * w for k, mu, sd, w in
                                zip(mod["rasgos"], mod["media"], mod["de"], mod["pesos"]))
    return s, (s - mod["mediana_pastiches"]) / (mod["mediana_maestros"] - mod["mediana_pastiches"])


def rasgos_superficie(f, ltm) -> dict:
    from herramientas import superficie as SUP
    acs = C.S.acordes(f)
    r = C.S.rasgos(f, acs, C.S.claves_locales(f, acs))
    if r:
        r.update(SUP.expectativa(f, ltm))
    return r


def economia_y_piano(pid: str, c: dict) -> dict:
    from herramientas import analisis_piano as AP
    from herramientas import calibrar_economia as CE
    ly = C.RAIZ / c["ly"]
    try:
        r = CE.medir(ly, None, c.get("melodia"), c.get("tempo_negra"), c.get("pulso"), carpeta=C.SALIDA / ly.stem)
    except SystemExit as e:
        return {"error": str(e)}
    corto = r["comp"] < CE.ae.MIN_COMPASES
    res = {k: (None if isinstance(v, float) and math.isnan(v) else v) for k, v in r.items() if not k.startswith("_")}
    res["avisos"] = CE.avisos(r, not corto)
    a = r["_a"]
    if c.get("instrumentacion", "piano solo") == "piano solo" or c["melodia"] == ["piano-der"]:
        pm = AP.medir(a, cuerda=["piano-der"], der=["piano-izq"], izq=["piano-izq"])
        res["piano_modo"] = "piano solo (m.d. = canto, m.i. = acompañamiento)"
    else:
        pm = AP.medir(a)
        res["piano_modo"] = "dúo"
    if pm:
        res["piano"] = {"socio_pct": pm["socio_pct"], "formula_pct": pm["formula_pct"], "oompah_pct": pm["oompah_pct"],
                        "clase": {str(k): v for k, v in pm["clase"].items()},
                        "motivo": {str(k): v for k, v in pm["motivo"].items()}}
    return res


def piano_en(res_obra: dict, compases: list[int]) -> dict:
    cl = (res_obra.get("piano") or {}).get("clase", {})
    xs = [cl.get(str(c)) for c in compases if str(c) in cl]
    if not xs:
        return {}
    return {"socio_pct": 100 * xs.count("socio") / len(xs), "formula_pct": 100 * xs.count("formula") / len(xs)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    mods, en_corpus = modelos()
    modelos_ltm, pliegue = ltms()
    cf = C.cfgs()
    piezas = {}
    for par in C.pares():
        for rol in ("maestro", "menor"):
            pid = par[rol]
            if pid in piezas:
                continue
            ltm = modelos_ltm[pliegue[pid]] if pid in pliegue else modelos_ltm[0]
            fila = {"id": pid, "nivel": cf[pid]["nivel"], "compositor": cf[pid]["compositor"], "par": par["id"],
                    "rol": rol, "en_entrenamiento_A": pid in en_corpus}
            for plegado in (True, False):
                f, orig = C.fragmento(pid, par, plegado=plegado)
                r = rasgos_superficie(f, ltm)
                d = {"compases": len(f.compases), "origen": orig, "rasgos": r}
                for m in ("A", "B", "A*", "B*"):
                    d[m], d[m + "_pos"] = puntuar(r, mods[m])
                fila["plegado" if plegado else "desplegado"] = d
            fila["obra"] = economia_y_piano(pid, cf[pid])
            fila["piano_fragmento"] = piano_en(fila["obra"], fila["plegado"]["origen"])
            piezas[pid] = fila
            P = fila["plegado"]
            print(f"{par['id']} {rol:7} {pid:24} A {P['A']:+.2f} A* {P['A*']:+.2f} ({P['A*_pos']:+.2f})  "
                  f"B* {P['B*']:+.2f}  avisos {fila['obra'].get('avisos')}", flush=True)
    C.guardar_json("medidas.json", piezas)


if __name__ == "__main__":
    main()

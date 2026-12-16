"""Validación limpia y prueba de Goodhart con el modelo congelado.

    python -I docs/investigacion/discriminador-superficie/validacion.py    # → datos/validacion.json

- PV01–PV12: pastiches nuevos (mismo procedimiento) sobre 12 originales que no se usaron; PI01–PI08:
  pastiches «informados» (plan + guía de superficie) sobre 8 de esos originales.
- Cada pastiche se mide con los acordes y tonos de su original, y el original y el pastiche con el LTM
  del pliegue que no vio el original (como en rasgos.py).
- Modelo A: el congelado sin esos 12 originales (datos/modelo-validacion.json), sin reentrenar.
  También se da la puntuación con el modelo congelado completo (repertorio/perfiles/superficie-modelo.json).
- Modelo B («ciego a la guía»): logística maestros frente a pastiches de entrenamiento con solo los rasgos
  que la guía no nombra ni empuja (contorno, cadencia, ritmo métrico). Se ajusta con los datos de
  entrenamiento (sin los 12 originales) y luego se congela igual. Si el informado sube en A pero no en B,
  cumple los números.
"""
from __future__ import annotations

import json
import statistics as st
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import base as B  # noqa: E402
import comun as C  # noqa: E402
import congelar as K  # noqa: E402
import modelo as M  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

# Rasgos que la guía nombra o empuja directamente (repetición, nota repetida, arpegio, saltos, respirar,
# sorpresa/expectativa, densidad) y los que miden lo mismo por otra vía (compresión, LZ).
GUIA = {"motivo_literal", "motivo_variado", "compas_transportado", "ritmo_compas_repetido", "ritmo_compases_distintos",
        "lz_complejidad", "lz_contorno", "zlib_razon", "repeticion_nota", "grados_conjuntos", "saltos",
        "saltos_grandes", "intervalo_medio", "entropia_intervalos", "ambito", "frases_por_compas", "frase_pulsos",
        "largas_frac", "ic_medio", "ic_stm", "ic_de", "entropia_prediccion", "notas_por_pulso", "arpegio_frac"}


def medir_validacion():
    pzs, cfgs = B.piezas()
    modelos, pliegue = B.ltms(pzs)
    clave = json.loads((M.DATOS / "clave-validacion.json").read_text(encoding="utf-8"))
    filas = {}
    for cod, v in sorted(clave.items()):
        orig = v["original"]
        p = pzs[orig]
        fo = p.fragmento(*v["compases"])
        ltm = modelos[pliegue[orig]]
        if orig not in filas:
            acs = C.acordes(fo)
            filas[orig] = {"id": orig, "grupo": "maestro", "obra": orig,
                           "rasgos": B.medir(fo, acs, R.claves_locales(fo, acs), ltm)}
        ly = C.AQUI / "pastiches" / cod / f"{cod}.ly"
        pp = C.cargar(ly, v["tonalidad"], v["pulso"], ["melodia"], ["bajo"], cod, carpeta=C.AQUI / "salida" / cod)
        fp = pp.fragmento(pp.compases[0], pp.compases[-1], cod)
        acs, cl = R.alinear(fp, fo)
        filas[cod] = {"id": cod, "grupo": "informado" if v["informado"] else "pastiche", "obra": orig,
                      "rasgos": B.medir(fp, acs, cl, ltm)}
        print("medido", cod, orig)
    return list(filas.values()), clave


def main():
    ruta = M.DATOS / "validacion-rasgos.json"
    if ruta.exists() and "--remedir" not in sys.argv:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        filas, clave = datos["filas"], datos["clave"]
    else:
        filas, clave = medir_validacion()
        ruta.write_text(json.dumps({"filas": filas, "clave": clave}, ensure_ascii=False), encoding="utf-8")
    por_id = {f["id"]: f for f in filas}
    modA = json.loads((M.DATOS / "modelo-validacion.json").read_text(encoding="utf-8"))
    modT = B.cargar_modelo()
    # modelo B, ciego a la guía, con los datos de entrenamiento sin los 12 originales
    entren, claves = M.cargar()
    entren = [f for f in entren if f["grupo"] in ("maestro", "pastiche") and f["obra"] not in set(PR.VALIDACION)]
    ksB = [k for k in K.rasgos_congelados(claves) if k not in GUIA]
    modB = K.ajustar(entren, ksB)
    (M.DATOS / "modelo-ciego-guia.json").write_text(json.dumps(modB, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Modelo B (ciego a la guía): {len(ksB)} rasgos {ksB}\n  AUC CV en entrenamiento {modB['auc_cv']:.3f}")

    def pos(s, mod):          # 0 = mediana de los pastiches de entrenamiento, 1 = mediana de los maestros
        return (s - mod["mediana_pastiches"]) / (mod["mediana_maestros"] - mod["mediana_pastiches"])

    res = {"modelo_B_rasgos": ksB, "modelo_B_auc_cv": modB["auc_cv"], "piezas": {}}
    for f in filas:
        sa, ca = B.puntuar(f["rasgos"], modA)
        st_, _ = B.puntuar(f["rasgos"], modT)
        sb, cb = B.puntuar(f["rasgos"], modB)
        res["piezas"][f["id"]] = {"grupo": f["grupo"], "obra": f["obra"], "A": sa, "A_pos": pos(sa, modA),
                                  "A_completo": st_, "B": sb, "B_pos": pos(sb, modB), "contrib_A": ca}
    P = res["piezas"]
    print("\nPares maestro / pastiche normal (PV), modelo A congelado, sin reentrenar")
    acA = acB = acT = 0
    pv = sorted(k for k in clave if not clave[k]["informado"])
    for k in pv:
        o = clave[k]["original"]
        a, b_, t = P[o]["A"] > P[k]["A"], P[o]["B"] > P[k]["B"], P[o]["A_completo"] > P[k]["A_completo"]
        acA += a
        acB += b_
        acT += t
        print(f"  {k} {o:22} maestro {P[o]['A']:+6.2f}  pastiche {P[k]['A']:+6.2f}  {'✓' if a else '✗'}   "
              f"B: {P[o]['B']:+5.2f} / {P[k]['B']:+5.2f} {'✓' if b_ else '✗'}")
    res["pares_A"], res["pares_B"], res["pares_completo"] = acA, acB, acT
    print(f"  aciertos: A {acA}/{len(pv)}, modelo completo {acT}/{len(pv)}, B {acB}/{len(pv)}")
    m_ent = modA["ref_maestros"]
    res["maestros_val_pct_ref"] = {o: 100 * sum(r < P[o]["A"] for r in m_ent) / len(m_ent)
                                   for o in {clave[k]["original"] for k in clave}}
    print("\nGoodhart: informado (PI) frente a normal (PV) y maestro, mismo original")
    trip = []
    for k in sorted(c for c in clave if clave[c]["informado"]):
        o = clave[k]["original"]
        n = next(c for c in pv if clave[c]["original"] == o)
        t = {"PI": k, "PV": n, "orig": o}
        for m in ("A", "B"):
            t[m] = [P[o][m], P[n][m], P[k][m]]
        trip.append(t)
        print(f"  {k}/{n} {o:22} A: maestro {P[o]['A']:+6.2f} normal {P[n]['A']:+6.2f} informado {P[k]['A']:+6.2f}"
              f"   B: {P[o]['B']:+5.2f} {P[n]['B']:+5.2f} {P[k]['B']:+5.2f}")
    res["tripletes"] = trip
    for m in ("A", "B"):
        sube = sum(t[m][2] > t[m][1] for t in trip)
        supera = sum(t[m][2] > t[m][0] for t in trip)
        d = [t[m][2] - t[m][1] for t in trip]
        res[f"goodhart_{m}"] = {"sube": sube, "supera_maestro": supera, "dif_media": st.mean(d)}
        print(f"  modelo {m}: el informado sube en {sube}/{len(trip)}, supera al maestro en {supera}/{len(trip)},"
              f" diferencia media {st.mean(d):+.2f}")
    # en qué rasgos se mueve el informado (z de la diferencia con su normal, en unidades del modelo A)
    sd = dict(zip(modA["rasgos"], modA["de"]))
    mov = {}
    for k in modA["rasgos"]:
        d = [(por_id[t["PI"]]["rasgos"][k] - por_id[t["PV"]]["rasgos"][k]) / sd[k] for t in trip]
        dm = [(por_id[t["orig"]]["rasgos"][k] - por_id[t["PV"]]["rasgos"][k]) / sd[k] for t in trip]
        mov[k] = {"informado_menos_normal": st.mean(d), "maestro_menos_normal": st.mean(dm),
                  "guia": k in GUIA}
    res["movimiento_rasgos"] = mov
    print("\nRasgos que más mueve la guía (z medio informado − normal; maestro − normal):")
    for k, v in sorted(mov.items(), key=lambda kv: -abs(kv[1]["informado_menos_normal"]))[:14]:
        print(f"  {k:24} {v['informado_menos_normal']:+.2f}   {v['maestro_menos_normal']:+.2f}   {'guía' if v['guia'] else ''}")
    (M.DATOS / "validacion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

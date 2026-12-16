"""El juez por frentes y por familias, y su sesgo del movimiento del bajo (encargo de bajo-como-linea.md).

    python -I docs/investigacion/evaluador-banda/juez_familias.py      # → datos/juez-familias.json

1. Precisión de cada juez (J, J0, J2) por frente (maestro–menor, maestro–LLM) y por la familia que el propio juez
   dice que decide («Qué la decide» / «Rasgo global decisivo» y «Por qué»): bajo, melodía, forma, capas. Una
   razón puede caer en varias familias; se clasifica por palabras clave (aproximado, se declara).
2. El sesgo del movimiento, medido sin palabras: en cada par, ¿elige el juez la pieza cuyo bajo se mueve más
   (menos `bl_b_repite`, la nota repetida en el pulso, de medidas_bajo.py)? Se cuenta por frente y se cruza con
   el acierto. El maestro mueve el bajo más que el menor y menos que el LLM: un juez que premia el movimiento
   acierta en un frente y falla en el otro.
3. La regla «en la quietud del bajo manda el modelo»: si la razón del juez invoca la quietud o el movimiento del
   bajo (pedal, nota repetida, clavado, estático, fundamentales, sin dirección…), el veredicto pasa a la familia
   del bajo del modelo de banda (z de la familia `bajo`, fuera de pliegue en los pares de entrenamiento).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import banda as B  # noqa: E402

DATOS = AQUI / "datos"
RESP = AQUI / "juez" / "respuestas"

FAMILIAS = {
    "bajo": r"\bbajo|pedal|fundamental|bordón|m\.\s?i\.|mano izquierda",
    "melodia": r"melod|canto|célula|celula|tema\b|cima|contorno|frase|cantable|línea melódica",
    "forma": r"forma|retorno|vuelve|reexpos|periodo|período|arco|mapa|cadencia|final|secuencia|insist",
    "capas": r"capa|textura|relleno|acompañ|arpeg|figuraci|acordes placados|voces interiores",
}
QUIETUD_ESTRICTA = r"pedal|clavad|estátic|estatic|quiet|inmóvil|nota repetida|repite la nota|bordón"
QUIETUD = r"pedal|clavad|estátic|estatic|quiet|inmóvil|nota repetida|repite la nota|fundamental(es)? de cada|" \
          r"sin dirección|sin meta|da (la|las) fundamental|bajo de fundamentales|bordón|camina|caminar"


def razon(cod: str, cond: str, orden: str) -> str:
    inv = "-inv" if orden.endswith("invertido") else ""
    f = RESP / f"{cod}-{cond}{inv}.md"
    if not f.exists():
        return ""
    t = f.read_text(encoding="utf-8")
    cola = t[-2500:]
    m = re.search(r"(Por qué:.*?)(¿Reconoces|\Z)", cola, re.S)
    return (m.group(1) if m else cola).lower()


def decide(texto: str) -> str:
    m = re.search(r"(qué la decide|rasgo global decisivo):(.*)", texto)
    return m.group(2) if m else texto


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    J = json.loads((DATOS / "juez.json").read_text(encoding="utf-8"))["juicios"]
    filas = {f["id"]: f for f in json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))["filas"]}
    mod, _ = B.cargar()
    import juez as JZ
    import medir as M
    MAESTRO = {cod: a for cod, a, _b, _ in JZ.PARES_MENOR + JZ.PARES_LLM}
    pares = {p["id"]: p for p in M.bfs.pares()}
    MAESTRO.update({"B" + pid[1:]: pares[pid]["maestro"] for pid in JZ.INVALIDADOS})
    oof = json.loads((DATOS / "oof-guardia.json").read_text(encoding="utf-8"))

    def z_bajo(i):
        if i in oof and "bajo" in oof[i]:
            return oof[i]["bajo"]
        return B.puntuar(filas[i]["rasgos"], mod, ["bajo"])["familias"]["bajo"]["z"]

    def repite(i):
        return filas[i]["rasgos"].get("bl_b_repite")
    casos = []
    for j in J:
        if j["reconoce"]:
            continue
        t = razon(j["cod"], j["cond"], j["orden"])
        d = decide(t)
        maestro, rival = MAESTRO[j["cod"]], j["otro"]     # en juez.json, «otro» es siempre el rival del maestro
        assert rival != maestro and j["elegido"] in (maestro, rival), j
        no_elegido = rival if j["elegido"] == maestro else maestro
        ra, rb = repite(j["elegido"]), repite(no_elegido)
        mueve = None if ra is None or rb is None or abs(ra - rb) < 0.03 else ra < rb
        casos.append({
            "cod": j["cod"], "cond": j["cond"], "frente": j["tipo"], "acierta": j["acierta"],
            "fam_decide": [k for k, rx in FAMILIAS.items() if re.search(rx, d)],
            "fam_razon": [k for k, rx in FAMILIAS.items() if re.search(rx, t)],
            "quietud": bool(re.search(QUIETUD, t)),
            "quietud_estricta": bool(re.search(QUIETUD_ESTRICTA, t)),
            "elige_bajo_que_mas_se_mueve": mueve,
            "maestro_mueve_mas": None if repite(maestro) is None or repite(rival) is None
            else repite(maestro) < repite(rival),
            "modelo_bajo_acierta": z_bajo(maestro) > z_bajo(rival)})
    res = {"casos": casos}

    def cuenta(xs):
        return [int(sum(x["acierta"] for x in xs)), len(xs)]
    tab = {}
    for cond in ("J", "J0", "J2", "todos"):
        for fr in ("menor", "llm"):
            xs = [c for c in casos if c["frente"] == fr and (cond == "todos" or c["cond"] == cond)]
            if not xs:
                continue
            e = {"total": cuenta(xs)}
            for fam in FAMILIAS:
                e[f"decide {fam}"] = cuenta([c for c in xs if fam in c["fam_decide"]])
            m = [c for c in xs if c["elige_bajo_que_mas_se_mueve"] is not None]
            e["elige el bajo que más se mueve"] = [int(sum(c["elige_bajo_que_mas_se_mueve"] for c in m)), len(m)]
            e["el maestro mueve más el bajo"] = [int(sum(bool(c["maestro_mueve_mas"]) for c in m)), len(m)]
            e["acierta si el maestro mueve más"] = cuenta([c for c in m if c["maestro_mueve_mas"]])
            e["acierta si el maestro mueve menos"] = cuenta([c for c in m if not c["maestro_mueve_mas"]])
            e["razón de quietud del bajo"] = cuenta([c for c in xs if c["quietud"]])
            e["razón de quietud (estricta)"] = cuenta([c for c in xs if c["quietud_estricta"]])
            e["modelo (bajo) en la estricta"] = [int(sum(c["modelo_bajo_acierta"] for c in xs if c["quietud_estricta"])),
                                                 sum(c["quietud_estricta"] for c in xs)]
            e["modelo (bajo) en todos"] = [int(sum(c["modelo_bajo_acierta"] for c in xs)), len(xs)]
            e["modelo (familia bajo) en los mismos"] = [int(sum(c["modelo_bajo_acierta"] for c in xs if c["quietud"])),
                                                        sum(c["quietud"] for c in xs)]
            # la regla: en la quietud del bajo manda el modelo
            regla = [c["modelo_bajo_acierta"] if c["quietud"] else c["acierta"] for c in xs]
            e["juez con la regla"] = [int(sum(regla)), len(regla)]
            regla2 = [c["modelo_bajo_acierta"] if c["quietud_estricta"] else c["acierta"] for c in xs]
            e["juez con la regla (estricta)"] = [int(sum(regla2)), len(regla2)]
            tab[f"{cond} · {fr}"] = e
    res["tabla"] = tab
    (DATOS / "juez-familias.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, e in tab.items():
        print(k)
        for kk, v in e.items():
            print(f"   {kk:38} {v[0]}/{v[1]}" + (f"  ({v[0] / v[1]:.0%})" if v[1] else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

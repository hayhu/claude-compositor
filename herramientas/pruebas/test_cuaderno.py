"""Pruebas del cuaderno de bocetos (`herramientas/cuaderno.py`).

    python -m herramientas.pruebas.test_cuaderno

Unas pruebas de las piezas sueltas (sin LilyPond) y una prueba sembrada con LilyPond:
`cuaderno-sembrado.ly`, 6 candidatos de tema sobre la armonía de `cuaderno-sembrado.toml`:
  1. copia la «Oda a la alegría» (Beethoven), con su ritmo  → filtro de copia;
  2. arpegio puro                                          → filtro de arpegio;
  3. sin células que vuelvan                               → filtro de células;
  4–6. correctos y distintos                               → pasan, y son los finalistas.
Tarda en torno a un minuto (compila los bocetos y cada candidato). Sin los rasgos de
memorabilidad, que no filtran.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

from herramientas import cuaderno as cu
from herramientas import expectativa as ex

AQUI = Path(__file__).resolve().parent
BOCETOS = AQUI / "cuaderno-sembrado.ly"
PLAN = AQUI / "cuaderno-sembrado.toml"


def _notas(alturas, duraciones=None):
    duraciones = duraciones or [0.25] * len(alturas)
    res, t = [], 0.0
    for a, d in zip(alturas, duraciones):
        res.append(ex.Nota(t, d, a))
        t += d
    return res


def piezas_sueltas(fallos: list[str]) -> None:
    # 1. Candidatos por marcas de ensayo: el compás del «% c. N» de la línea siguiente.
    texto = ("marcas = {\n  \\mark \\default\n  s1*8 |   % c. 1   uno\n  \\mark \\default\n"
             "  s1*4 |   % c. 9   dos\n}\n")
    cs = cu.candidatos_por_marcas(texto, 12)
    if [(c.desde, c.hasta, c.nombre) for c in cs] != [(1, 8, "uno"), (9, 12, "dos")]:
        fallos.append(f"candidatos por marcas: {[(c.desde, c.hasta, c.nombre) for c in cs]}")

    # 2. Plan propio: armonía de una sección, o explícita; con otra longitud, error.
    plan = {"obra": {"tonalidad": "do mayor", "compases_totales": 12},
            "secciones": [{"id": "A", "inicio": 1, "fin": 4, "tonalidad": "do mayor", "armonia": "I | IV | V | CAP:I",
                           "melodia": "violin"},
                          {"id": "B", "inicio": 5, "fin": 12, "armonia": "I|I|I|I|I|I|I|I", "melodia": "piano"}]}
    sub, pent, _ = cu.plan_del_candidato(cu.Candidato("c01", 9, 12), plan, {}, None, None)
    if sub["secciones"][0]["armonia"] != "I | IV | V | CAP:I" or pent != "violin" or sub["obra"]["compases_totales"] != 4:
        fallos.append(f"plan por defecto (la sección de la misma longitud): {sub['secciones']} {pent}")
    sub, pent, _ = cu.plan_del_candidato(cu.Candidato("c01", 1, 2), plan, {"plan_compases": "3-4"}, None, None)
    if sub["secciones"][0]["armonia"] != "V | CAP:I":
        fallos.append(f"plan_compases: {sub['secciones'][0]['armonia']}")
    try:
        cu.plan_del_candidato(cu.Candidato("c01", 1, 3), plan, {"armonia": "I | V"}, None, None)
        fallos.append("una armonía con otra longitud debería dar error")
    except SystemExit:
        pass

    # 3. Huella de tema: arpegio (todo 3.as) y células que vuelven por contorno y ritmo.
    arp = cu.huella_tema(_notas([60, 64, 67, 64, 60, 64, 67, 64, 60, 64, 67, 64, 60]), 0.25)
    if arp["terceras"] < 99:
        fallos.append(f"arpegio: {arp['terceras']} % de 3.as")
    # el mismo contorno y ritmo con otros intervalos: vuelve por forma aunque no por intervalos
    var = cu.huella_tema(_notas([60, 62, 64, 60, 65, 67, 71, 65, 62, 63, 66, 62, 60]), 0.25)
    if var.get("celulas", 0) <= var.get("celulas_exactas", 0):
        fallos.append(f"las células variadas deberían contar: {var}")

    # 4. Diversidad: igual consigo mismo; simétrica; entre 0 y 1.
    a = {"melodia": [[n.t, n.dur, n.midi] for n in _notas([60, 62, 64, 65, 67, 65, 64, 62, 60])], "u": 0.25}
    b = {"melodia": [[n.t, n.dur, n.midi] for n in _notas([72, 71, 69, 67, 65, 64, 62, 60, 59],
                                                          [0.5, 0.25, 0.25, 0.375, 0.125, 0.5, 0.5, 0.25, 0.25])],
         "u": 0.25}
    if cu.distancias(a, a)["total"] != 0:
        fallos.append(f"distancia consigo mismo: {cu.distancias(a, a)}")
    dab, dba = cu.distancias(a, b), cu.distancias(b, a)
    if dab != dba or not 0 < dab["total"] <= 1:
        fallos.append(f"distancia no simétrica o fuera de rango: {dab} {dba}")

    # 5. Elegir: los que pasan y, entre ellos, los más distintos.
    meds = [{"id": x, "pasa": x != "d"} for x in "abcde"]
    dist = {cu._par(x, y): {"total": 0.1} for x in "abcde" for y in "abcde" if x < y}
    dist[cu._par("a", "c")] = dist[cu._par("a", "e")] = dist[cu._par("c", "e")] = {"total": 0.9}
    fin, _ = cu.elegir(meds, dist)
    if sorted(fin) != ["a", "c", "e"]:
        fallos.append(f"elegir: {fin}")
    dist[cu._par("a", "d")] = dist[cu._par("c", "d")] = {"total": 1.0}
    if "d" in cu.elegir(meds, dist)[0]:
        fallos.append("elegir no debe proponer un candidato que no pasa los filtros")


def prueba_sembrada(fallos: list[str]) -> None:
    trabajo = cu.carpeta_trabajo(BOCETOS, None)
    shutil.rmtree(trabajo, ignore_errors=True)
    d = cu.medir(BOCETOS, PLAN, anomalias=False, avisar=lambda *x: None)
    m = {c["id"]: c for c in d["candidatos"]}
    if sorted(m) != [f"c0{i}" for i in range(1, 7)] or m["c04"]["desde"] != 25 or m["c04"]["hasta"] != 32:
        fallos.append(f"candidatos: {[(c['id'], c['desde'], c['hasta']) for c in d['candidatos']]}")
        return
    for c in m.values():
        if c["errores"]:
            fallos.append(f"{c['id']}: errores inesperados {c['errores']}")
        if not (trabajo / f"cuaderno-sembrado-{c['id']}.ly").exists():
            fallos.append(f"{c['id']}: no se generó su .ly")
    # 1. copia
    if not m["c01"]["copia"]["copia"] or "beethoven-oda-alegria" not in {x["modelo"] for x in m["c01"]["copia"]["coincidencias"]}:
        fallos.append(f"c01 debería ser copia de la Oda a la alegría: {m['c01']['copia']}")
    # 2. arpegio
    if not any(x.startswith("[arpegio]") for x in m["c02"]["avisos_melodia"]):
        fallos.append(f"c02 debería ser melodía de arpegio: {m['c02']['avisos_melodia']} ({m['c02']['terceras']} %)")
    # 3. sin células que vuelvan
    if not any(x.startswith("[células]") for x in m["c03"]["avisos_melodia"]):
        fallos.append(f"c03 debería no tener células que vuelven: {m['c03']['avisos_melodia']} ({m['c03']['celulas']} %)")
    # cada filtro solo donde toca
    for k in ("c02", "c03", "c04", "c05", "c06"):
        if m[k]["copia"]["copia"]:
            fallos.append(f"{k}: copia inesperada {m[k]['copia']}")
    for k in ("c01", "c04", "c05", "c06"):
        if any(x.startswith("[arpegio]") for x in m[k]["avisos_melodia"]):
            fallos.append(f"{k}: arpegio inesperado ({m[k]['terceras']} %)")
    for k in ("c01", "c02", "c04", "c05", "c06"):
        if any(x.startswith("[células]") for x in m[k]["avisos_melodia"]):
            fallos.append(f"{k}: células inesperadas ({m[k]['celulas']} %)")
    for k in ("c01", "c02", "c03"):
        if m[k]["pasa"]:
            fallos.append(f"{k} no debería pasar los filtros")
    for k in ("c04", "c05", "c06"):
        if not m[k]["pasa"]:
            fallos.append(f"{k} debería pasar los filtros: {m[k]['motivos']}")
    # la cadencia final de los correctos cierra; la copia es muy previsible (z del STM muy bajo)
    for k in ("c04", "c05", "c06"):
        fin = [c for c in m[k]["cadencias"] if c["cadencia"].startswith("CAP")]
        if not fin or fin[0]["abierta"] or fin[0]["nota"] != "Mi♭5":
            fallos.append(f"{k}: cadencia final {fin}")
    if not m["c01"]["z_stm"] < -1:
        fallos.append(f"c01 (copia de un tema que se repite mucho) debería tener z STM < −1: {m['c01']['z_stm']}")
    # elegir
    fin, _ = cu.elegir(d["candidatos"], d["distancias"])
    if sorted(fin) != ["c04", "c05", "c06"]:
        fallos.append(f"finalistas: {fin}")
    print("prueba sembrada: " + "; ".join(f"{c['id']} {'pasa' if c['pasa'] else 'no: ' + ', '.join(c['motivos'])}"
                                          for c in d["candidatos"]))


def main() -> int:
    fallos: list[str] = []
    piezas_sueltas(fallos)
    prueba_sembrada(fallos)
    if fallos:
        print(f"{len(fallos)} fallos:")
        for x in fallos:
            print(" -", x)
        return 1
    print("test_cuaderno: todas las pruebas pasan.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

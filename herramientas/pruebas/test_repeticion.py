"""Pruebas de las medidas de repetición frente a los maestros (`analisis_repeticion.py`) y de la corrección del
regreso del tema de `analisis_economia.Economia.tema` (medido en 8 compases desde su vuelta).

    python -m herramientas.pruebas.test_repeticion
"""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path

from herramientas import analisis_repeticion as ar
from herramientas.analizar import Hallazgo, analizar, construir_partes
from herramientas.analisis_musical import Analisis
from herramientas.perfil_estilo import _eventos

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]


def _analisis(ly: Path, plan: Path | None) -> Analisis:
    ev = _eventos(ly)
    datos = tomllib.loads(plan.read_text(encoding="utf-8")) if plan else None
    return Analisis(construir_partes(ev), ev, datos, Hallazgo)


def _cerca(x, y) -> bool:
    return x is not None and abs(x - y) < 1e-9


def probar_clases() -> list[str]:
    """La clase de un compás frente a otro (posición, duración, midi en 1/48 de redonda)."""
    a = [(0, 12, 62), (12, 6, 66), (18, 6, 69), (24, 24, 74)]
    casos = [
        (a, a, "lit"),
        ([(p, d, m + 12) for p, d, m in a], a, "oct"),
        ([(p, d, m + 2) for p, d, m in a], a, "tra"),
        ([(0, 12, 62), (12, 6, 67), (18, 6, 71), (24, 24, 76)], a, "var"),       # mismo ritmo y contorno
        ([(0, 12, 74), (12, 6, 69), (18, 6, 66), (24, 24, 62)], a, "rit"),       # solo el ritmo
        ([(0, 48, 50)], a, "nue"),
        ([], a, None),
    ]
    return [f"clase: {x} frente a {y} da {ar.clase(x, y)}, no {k}" for x, y, k in casos if ar.clase(x, y) != k]


def probar_configuraciones() -> list[str]:
    base = {"mel_lit": 1.0, "bajo_pulso": 1.0, "armonia": 1.0, "textura": 1.0, "registro": 0.0}
    casos = [(base, "copia"), (base | {"textura": 0.0}, "literal-nuevo"), (base | {"registro": 12.0}, "literal-nuevo"),
             (base | {"mel_lit": 0.5}, "variada-quieta"), (base | {"mel_lit": 0.5, "bajo_pulso": 0.2}, "variada-nuevo"),
             (base | {"mel_lit": 0.5, "armonia": 0.0}, "variada-quieta")]
    return [f"configuración de {r}: {ar.configuracion(r)}, no {k}" for r, k in casos if ar.configuracion(r) != k]


def probar_norma() -> list[str]:
    """repeticion-norma.ly: la 2.ª frase repite la cabeza y recompone la continuación sobre el mismo
    acompañamiento; el regreso del tema, lo mismo."""
    fallos = []
    a = _analisis(AQUI / "repeticion-norma.ly", AQUI / "repeticion-norma.toml")
    m = ar.medir(a.eventos, ["violin"], ["piano-izq"], 0.25)
    pl = ar.planas(m)
    esperado = {"frase2_lit": 0.5, "frase2_lit_1_4": 1.0, "frase2_lit_5_8": 0.0, "frase2_patron": 1.0,
                "tema_n": 1, "tema_lit": 0.5, "tema_lit_1_4": 1.0, "tema_lit_5_8": 0.0, "tema_patron": 1.0}
    fallos += [f"repeticion-norma.ly: {k} = {pl[k]}, no {v}" for k, v in esperado.items() if not _cerca(pl[k], v)]
    if m["tema"] and (m["tema"][0]["c"], m["tema"][0]["config"]) != (25, "variada-quieta"):
        fallos.append(f"repeticion-norma.ly: el regreso del tema es {m['tema'][0]['c']} "
                      f"«{m['tema'][0]['config']}», no c. 25 «variada-quieta»")
    f2 = m["frase2"].get(8)
    if not f2 or f2["config"] != "variada-quieta":
        fallos.append(f"repeticion-norma.ly: la 2.ª frase no es «variada-quieta»: {f2 and f2['config']}")
    # sin avisos: la tabla se añade y no hay hallazgos nuevos
    ar.comprobar(a)
    if a.hallazgos:
        fallos.append(f"analisis_repeticion añade hallazgos (debe ser solo información): {a.hallazgos}")
    tabla = next((t for t in a.tablas if t.startswith("## Repetición frente a los maestros")), "")
    for linea in ("| **2.ª frase** (c. 9–16 frente a c. 1–8): melodía literal | 50 % |",
                  "regreso del tema (8 c.): c. 25–32 (de c. 1–8)", "melodía variada sobre lo mismo"):
        if linea not in tabla:
            fallos.append(f"repeticion-norma.ly: la tabla no dice «{linea}»")
    if ar.distribuciones() and "| P |" not in tabla:
        fallos.append("repeticion-norma.ly: hay distribuciones y la tabla no da percentiles")
    return fallos


def probar_control_literal() -> list[str]:
    """economia-buena.ly: la 2.ª frase repite el tema entero con el piano en corcheas («melodía literal y algo
    nuevo debajo»); el tema vuelve literal en el c. 25."""
    fallos = []
    a = _analisis(AQUI / "economia-buena.ly", AQUI / "economia-buena.toml")
    m = ar.medir(a.eventos, ["violin"], ["piano-izq"], 0.25)
    pl = ar.planas(m)
    for k, v in {"frase2_lit": 1.0, "frase2_lit_1_4": 1.0, "frase2_lit_5_8": 1.0, "tema_lit_1_4": 1.0}.items():
        if not _cerca(pl[k], v):
            fallos.append(f"economia-buena.ly: {k} = {pl[k]}, no {v}")
    f2 = m["frase2"].get(8)
    if not f2 or f2["config"] != "literal-nuevo":
        fallos.append(f"economia-buena.ly: la 2.ª frase no es «literal-nuevo»: {f2 and f2['config']}")
    if not any(r["c"] == 25 for r in m["tema"]):
        fallos.append(f"economia-buena.ly: no encuentra el regreso del tema en el c. 25: {[r['c'] for r in m['tema']]}")
    return fallos


def probar_regreso_economia() -> list[str]:
    """`Economia.tema`: el regreso es literal según los 8 compases desde su vuelta, no solo el tramo que coincide
    (repeticion-norma.ly: c. 25–28 = c. 1–4 y c. 29–32 nuevos → 4 de 8, «literal» por la mitad, con la medida
    antigua en `compases_literales_tramo`)."""
    from herramientas.analisis_economia import Economia
    fallos = []
    a = _analisis(AQUI / "repeticion-norma.ly", AQUI / "repeticion-norma.toml")
    t = Economia(a).tema()
    r = next((x for x in t["regresos"] if x["inicio"] == 25), None)
    if r is None:
        return [f"Economia.tema: no encuentra el regreso del c. 25 en repeticion-norma.ly: {t['regresos']}"]
    if (r["ventana"], r["compases_literales"], r["compases_literales_tramo"]) != (8, 4, 4):
        fallos.append(f"Economia.tema: el regreso del c. 25 da {r['compases_literales']} de {r['ventana']} "
                      f"(tramo {r['compases_literales_tramo']}), no 4 de 8 (tramo 4)")
    if not r["literal"]:
        fallos.append("Economia.tema: 4 de 8 compases literales es «literal» (la mitad)")
    return fallos


def probar_m29_m31() -> list[str]:
    """Las cifras del estudio: el violín de m29 repite su 1.ª frase entera (100 %); el de m31, el 38 %."""
    fallos = []
    for obra, esperado in (("m29", 1.0), ("m31", 0.375)):
        ly = RAIZ / "examen" / "obras" / obra / "lento-violin" / "lento-violin.ly"
        if not ly.exists():
            continue
        m = ar.medir(_eventos(ly), ["violin"], ["piano-izq"], 0.25)
        v = ar.planas(m)["frase2_lit"]
        if not _cerca(v, esperado):
            fallos.append(f"{obra} lento-violin: 2.ª frase literal {v}, no {esperado}")
    return fallos


def probar_en_el_informe() -> list[str]:
    """La tabla sale en el informe del analizador y no cuenta avisos."""
    plan = tomllib.loads((AQUI / "repeticion-norma.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "repeticion-norma.ly", None, False, plan)
    fallos = []
    if not any(t.startswith("## Repetición frente a los maestros") for t in informe.tablas):
        fallos.append("el informe no tiene la tabla «Repetición frente a los maestros»")
    if any("maestros" in h.comprobacion and "repetición" in h.comprobacion.lower() for h in informe.hallazgos):
        fallos.append("la repetición frente a los maestros da avisos")
    return fallos


def main() -> int:
    fallos = (probar_clases() + probar_configuraciones() + probar_norma() + probar_control_literal()
              + probar_regreso_economia() + probar_m29_m31() + probar_en_el_informe())
    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())

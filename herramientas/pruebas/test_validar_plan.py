"""Pruebas del validador de planes: se estropea el plan de ejemplo de formas conocidas.

    python -m herramientas.pruebas.test_validar_plan
"""

from __future__ import annotations

import copy
import sys
import tomllib
from pathlib import Path

from herramientas.validar_plan import altura, pulsos_por_compas, validar

EJEMPLO = Path(__file__).resolve().parents[2] / ".claude" / "skills" / "compositor" / "artefactos" / "plan.toml"


def _plan() -> dict:
    return tomllib.loads(EJEMPLO.read_text(encoding="utf-8"))


def _sec(plan: dict, ident: str) -> dict:
    return next(s for s in plan["secciones"] if s["id"] == ident)


def caso(nombre: str, mutar, nivel: str, texto: str) -> str | None:
    plan = copy.deepcopy(_plan())
    mutar(plan)
    r = validar(plan)
    lista = r.errores if nivel == "error" else r.avisos
    if not any(texto in m for m in lista):
        return f"{nombre}: no aparece {nivel} con «{texto}». Errores: {r.errores} Avisos: {r.avisos}"
    return None


def main() -> int:
    fallos: list[str] = []

    r = validar(_plan())
    if r.errores or r.avisos:
        fallos.append(f"el ejemplo debería validar limpio: {r.errores} {r.avisos}")

    for compas, unidad, esperado in (("4/4", "4", 4), ("3/4", "4", 3), ("6/8", "4.", 2),
                                     ("3/4", "2.", 1), ("12/8", "4.", 4)):
        if pulsos_por_compas(compas, unidad) != esperado:
            fallos.append(f"pulsos_por_compas({compas}, {unidad}) != {esperado}")

    casos = [
        ("compases frente a duración", lambda p: p["obra"].update(compases_totales=90), "error", "no cuadran"),
        ("hueco entre secciones", lambda p: _sec(p, "B").update(inicio=14), "error", "huecos o solapes"),
        ("armonía con compases de menos", lambda p: _sec(p, "A").update(armonia="i | iv V"), "error", "plan armónico tiene 2"),
        ("compás vacío en la armonía", lambda p: _sec(p, "Intro").update(armonia="i |"), "error", "sin acorde"),
        ("cadencia inválida", lambda p: _sec(p, "A").update(cadencia_final="PAC"), "error", "no válida"),
        ("clímax fuera de la sección de máxima tensión", lambda p: p["climax"].update(compas=15), "error", "no en la de tensión máxima"),
        ("plantilla inexistente", lambda p: p["obra"].update(plantilla="arpa-flauta"), "error", "no existe"),
        ("falta un campo", lambda p: p["obra"].pop("tonalidad"), "error", "falta «tonalidad»"),
        ("cifrado Unicode", lambda p: _sec(p, "B").update(armonia=_sec(p, "B")["armonia"].replace("bVI", "♭VI")), "aviso", "no reconocidos"),
        ("tensión máxima repetida", lambda p: _sec(p, "Retrans").update(tension=9), "aviso", "se repite"),
        ("clímax demasiado pronto", lambda p: (_sec(p, "A").update(tension=10), p["climax"].update(compas=6)), "aviso", "orientativo"),
        ("melodía siempre en el mismo instrumento", lambda p: [s.update(melodia="cello") for s in p["secciones"]], "aviso", "siempre el mismo"),
        ("sin sorpresas", lambda p: [s.pop("sorpresa", None) for s in p["secciones"]], "aviso", "ninguna sorpresa"),
        ("final no conclusivo", lambda p: _sec(p, "Coda").update(cadencia_final="SC"), "aviso", "no termina en CAP ni PL"),
    ]
    # El bajo como línea ([secciones.bajo], método 2).
    for texto, midi in (("re3", 50), ("fa#2", 42), ("sib1", 34), ("Do4", 60), ("mi♭2", 39), ("la-1", 9)):
        if altura(texto) != midi:
            fallos.append(f"altura({texto!r}) = {altura(texto)} y debería ser {midi}")
    for texto in ("re", "h3", "do#", "3re", ""):
        if altura(texto) is not None:
            fallos.append(f"altura({texto!r}) debería ser None")

    def _bajo(p, ident):
        return _sec(p, ident)["bajo"]

    def _textura_A_en_A2(p):
        _sec(p, "A2")["textura"] = _sec(p, "A")["textura"]

    casos += [
        ("bajo: altura no válida", lambda p: _bajo(p, "A").update(salida="re"), "error", "no es una altura"),
        ("bajo: fuera del registro del piano", lambda p: _bajo(p, "A").update(grave="do0"), "error", "fuera del registro de piano"),
        ("bajo: fuera del registro cómodo", lambda p: _bajo(p, "A").update(meta="sol4"), "aviso", "registro cómodo"),
        ("bajo: grave por encima de la salida", lambda p: _bajo(p, "A").update(grave="mi2"), "error", "punto más grave"),
        ("bajo: tipo no válido", lambda p: _bajo(p, "A").update(tipo="walking"), "error", "no válido"),
        ("bajo: campo desconocido", lambda p: _bajo(p, "A").update(sorpresa="x"), "aviso", "campos desconocidos"),
        ("bajo: repite_de inexistente", lambda p: _bajo(p, "A2").update(repite_de="Z"), "error", "no hay ninguna sección"),
        ("bajo: repite_de posterior", lambda p: _bajo(p, "A").update(repite_de="A2"), "error", "va después"),
        ("bajo: todas con el mismo tipo", lambda p: [s["bajo"].update(tipo="grados") for s in p["secciones"]],
         "aviso", "mismo tipo de bajo"),
        ("bajo: falta en el método 2", lambda p: _sec(p, "B").pop("bajo"), "aviso", "faltan [secciones.bajo] en B"),
        ("version_metodo no válida", lambda p: p["obra"].update(version_metodo=7), "error", "version_metodo"),
        ("bajo: cuarteto, por debajo del violonchelo",
         lambda p: (p["obra"].update(plantilla="cuarteto-cuerda"), _bajo(p, "A").update(grave="la1")),
         "error", "fuera del registro de violonchelo"),
        ("textura literal sin repite_de", _textura_A_en_A2, "aviso", "misma textura literal (A y A2)"),
    ]
    # Una sección que repite el bloque de otra puede repetir su textura; un plan viejo (sin
    # version_metodo ni bajo) no recibe avisos del bajo.
    plan = copy.deepcopy(_plan())
    _textura_A_en_A2(plan)
    _sec(plan, "A2")["bajo"]["repite_de"] = "A"
    r = validar(plan)
    if r.errores or r.avisos:
        fallos.append(f"repite_de = «A» con la textura de A debería validar limpio: {r.errores} {r.avisos}")
    plan = copy.deepcopy(_plan())
    plan["obra"].pop("version_metodo")
    for s in plan["secciones"]:
        s.pop("bajo")
    r = validar(plan)
    if r.errores or r.avisos:
        fallos.append(f"un plan viejo, sin bajo, debería validar limpio: {r.errores} {r.avisos}")

    # El clímax según el carácter (método 2.3): en lo lento, en B (40–60 %) o en el regreso hasta el 85 % con una
    # coda de ≥ 10 %; en lo rápido, 60–75 %. El ejemplo es un nocturno a ♩ = 60 con el clímax al 69 % y coda del 16 %.
    from herramientas.validar_plan import plan_lento
    for obra, esperado in (({"tempo": 52, "unidad_tempo": "4."}, True), ({"tempo": 138, "unidad_tempo": "4."}, False),
                           ({"tempo": 60, "unidad_tempo": "4"}, True), ({"caracter": "nocturno"}, True),
                           ({"caracter": "tarantela"}, False)):
        if plan_lento(obra) != esperado:
            fallos.append(f"plan_lento({obra}) debería ser {esperado}")

    def _climax_en_B(p):
        _sec(p, "B")["tension"] = 10
        p["climax"]["compas"] = 22                      # 49 %

    def _rapido(p):                                     # ♩ = 140, con la duración que le toca
        p["obra"]["duracion_min"] = p["obra"]["duracion_min"] * p["obra"]["tempo"] / 140
        p["obra"]["tempo"] = 140

    def _sin_coda(p):
        _sec(p, "Coda").update(id="Cierre", funcion="cierre")

    for nombre, mutar, aviso in (("lento, clímax en B (49 %)", _climax_en_B, False),
                                 ("lento, clímax en el regreso (69 %) con coda", lambda p: None, False),
                                 ("lento, clímax en el regreso (69 %) sin coda", _sin_coda, True),
                                 ("rápido, clímax al 49 %", lambda p: (_climax_en_B(p), _rapido(p)), True),
                                 ("rápido, clímax al 69 %", _rapido, False)):
        plan = copy.deepcopy(_plan())
        mutar(plan)
        r = validar(plan)
        hay = any(m.startswith("[climax] está al") for m in r.avisos)
        if r.errores:
            fallos.append(f"clímax por carácter, {nombre}: errores inesperados {r.errores}")
        if hay != aviso:
            fallos.append(f"clímax por carácter, {nombre}: {'falta' if aviso else 'sobra'} el aviso ({r.avisos})")

    for nombre, mutar, nivel, texto in casos:
        f = caso(nombre, mutar, nivel, texto)
        if f:
            fallos.append(f)

    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas del validador pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())

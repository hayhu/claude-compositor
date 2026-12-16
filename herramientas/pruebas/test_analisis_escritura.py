"""Pruebas de los detectores de escritura (`analisis_escritura.py`) con casos sembrados mínimos.

    python -m herramientas.pruebas.test_analisis_escritura

Cada caso se construye con eventos sintéticos (sin LilyPond): un error sembrado en el c. 1 y su versión correcta en
otra obra, para comprobar que el detector lo ve y que no salta sin él.
"""
from __future__ import annotations

import sys

from herramientas import analisis_escritura as ae
from herramientas.analisis_musical import Analisis
from herramientas.analizar import Evento, Hallazgo, construir_partes

INST = {"violin": "violin", "cello": "cello", "piano-der": "acoustic grand", "piano-izq": "acoustic grand"}
LETRA = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}
BASE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def _midi(nombre: str) -> tuple[int, int, int, int]:
    """«C#4» → (midi, letra, alteración, octava de LilyPond)."""
    letra, resto = nombre[0], nombre[1:]
    alt = resto.count("#") - resto.count("b")
    octava = int(resto.lstrip("#b"))
    return 12 * (octava + 1) + BASE[letra] + alt, LETRA[letra], alt, octava - 4


def obra(notas: list[tuple[str, int, float, float, str]], compases: int = 2, unidad: str = "4") -> Analisis:
    """notas: (pentagrama, compás, posición en negras, duración en negras, nombre) en 4/4."""
    eventos = []
    for pent, c, pos, dur, nombre in notas:
        midi, letra, alt, octv = _midi(nombre)
        t = (c - 1) * 1.0 + pos / 4
        eventos.append(Evento(pent, "-", INST[pent], c, pos / 4, 1.0, t, False, "nota",
                              [str(midi), str(letra), str(alt), str(octv), str(dur / 4), "1", "1"]))
    for c in range(1, compases + 1):          # un silencio por compás, para que existan todos
        eventos.append(Evento("violin", "-", "violin", c, 0.0, 1.0, c - 1.0, False, "silencio", ["0.0"]))
    eventos.sort(key=lambda e: e.t)
    return Analisis(construir_partes(eventos), eventos, {"obra": {"unidad_tempo": unidad}}, Hallazgo)


def _compases(casos) -> set[int]:
    return {c.compas for c in (casos or [])}


def probar_es_acorde() -> list[str]:
    fallos = []
    casos = [({9, 1, 4, 7}, True, "La7"), ({2, 9, 0, 7}, False, "Re–La–Do + Sol"), ({0, 2}, False, "2.ª sola"),
             ({0, 4, 7}, True, "Do"), ({11, 2, 5, 8}, True, "7.ª disminuida"), ({7, 11, 2, 5, 8}, True, "V7♭9"),
             ({0, 4, 8}, True, "aumentada (sin 2.as)")]
    for pcs, esperado, nombre in casos:
        if ae.es_acorde(pcs) != esperado:
            fallos.append(f"es_acorde({nombre}) debería ser {esperado}")
    return fallos


def probar_choque_de_manos() -> list[str]:
    malo = obra([("violin", 1, 0, 4, "D4"), ("piano-der", 1, 0, 4, "D3"), ("piano-der", 1, 0, 4, "F3"),
                 ("piano-izq", 1, 0, 4, "D3"), ("piano-izq", 1, 0, 4, "D2")], compases=1)
    bueno = obra([("violin", 1, 0, 4, "D4"), ("piano-der", 1, 0, 4, "D4"), ("piano-der", 1, 0, 4, "F4"),
                  ("piano-izq", 1, 0, 4, "D3"), ("piano-izq", 1, 0, 4, "D2")], compases=1)
    fallos = []
    if 1 not in _compases(ae.choques_de_manos(malo)):
        fallos.append("choque de manos: no ve m.d. [D3 F3] con m.i. D3")
    if _compases(ae.choques_de_manos(bueno)):
        fallos.append("choque de manos: salta con m.d. [D4 F4] sobre m.i. D3")
    return fallos


def probar_grave_cerrado() -> list[str]:
    malo = obra([("violin", 1, 0, 4, "E4"), ("piano-der", 1, 0, 4, "C#3"), ("piano-der", 1, 0, 4, "A3"),
                 ("piano-izq", 1, 0, 4, "A2")], compases=1)
    bueno = obra([("violin", 1, 0, 4, "E5"), ("piano-der", 1, 0, 4, "C#4"), ("piano-der", 1, 0, 4, "A4"),
                  ("piano-izq", 1, 0, 4, "A2")], compases=1)
    fallos = []
    if 1 not in _compases(ae.graves_cerrados(malo)):
        fallos.append("grave cerrado: no ve [C#3 A3] sobre A2 (3.ª M La2–Do♯3)")
    if _compases(ae.graves_cerrados(bueno)):
        fallos.append("grave cerrado: salta con [C#4 A4] sobre A2")
    return fallos


def probar_septima_abandonada() -> list[str]:
    # c. 1: Sol4 sobre La7; c. 2: el violín calla (malo) o baja a Fa4 (bueno); el piano, en re menor sin Fa4
    piano = [("piano-izq", 1, 0, 4, "A2"), ("piano-der", 1, 0, 4, "C#4"), ("piano-der", 1, 0, 4, "E4"),
             ("piano-izq", 2, 0, 4, "D3"), ("piano-der", 2, 0, 4, "D4"), ("piano-der", 2, 0, 4, "A4")]
    malo = obra([("violin", 1, 0, 4, "G4")] + piano)
    bueno = obra([("violin", 1, 0, 4, "G4"), ("violin", 2, 0, 4, "F4")] + piano)
    salto = obra([("violin", 1, 0, 4, "G4"), ("violin", 2, 0, 4, "D5")] + piano)
    fallos = []
    if 1 not in _compases(ae.septimas_abandonadas(malo)):
        fallos.append("séptima abandonada: no ve el Sol4 de La7 que acaba en silencio")
    if 1 not in _compases(ae.septimas_abandonadas(salto)):
        fallos.append("séptima abandonada: no ve el Sol4 de La7 que salta a Re5")
    if _compases(ae.septimas_abandonadas(bueno)):
        fallos.append("séptima abandonada: salta con el Sol4 que resuelve a Fa4")
    return fallos


def probar_disonancia_suelta() -> list[str]:
    # c. 1: Sol5 del violín sobre Re2 + [La3 Do4] (Re7 sin 3.ª) media nota; resuelve a Fa♯5 en el c. 2 con el piano callado
    # (malo) o con el piano sonando (bueno: es una apoyatura)
    comun = [("violin", 1, 0, 4, "G5"), ("violin", 2, 0, 4, "F#5"),
             ("piano-izq", 1, 0, 2, "D2"), ("piano-der", 1, 0, 2, "A3"), ("piano-der", 1, 0, 2, "C4")]
    malo = obra(comun)
    bueno = obra(comun + [("piano-izq", 2, 0, 4, "D2"), ("piano-der", 2, 0, 4, "A3"), ("piano-der", 2, 0, 4, "C4")])
    fallos = []
    r_malo, r_bueno = ae.disonancias(malo), ae.disonancias(bueno)
    if 1 not in _compases(r_malo["disonancia suelta"]):
        fallos.append("disonancia suelta: no ve el Sol5 sobre Re7 que resuelve con el piano callado")
    if _compases(r_bueno["disonancia suelta"]):
        fallos.append("disonancia suelta: salta con la apoyatura Sol5–Fa♯5 sobre Re7")
    if 1 not in _compases(r_bueno["roce largo"]):
        fallos.append("roce largo: no cuenta la apoyatura larga Sol5 contra La3 (el diagnóstico no filtra)")
    return fallos


def probar_aumentada_suelta() -> list[str]:
    # el violonchelo pone Si♭3 (una negra) sobre [Re4 Fa♯4] y Re2
    malo = obra([("cello", 1, 0, 2, "A3"), ("cello", 1, 2, 1, "Bb3"), ("cello", 1, 3, 1, "A3"),
                 ("piano-izq", 1, 0, 4, "D2"), ("piano-der", 1, 2, 2, "D4"), ("piano-der", 1, 2, 2, "F#4"),
                 ("piano-der", 1, 0, 2, "D4"), ("piano-der", 1, 0, 2, "F4")], compases=1)
    bueno = obra([("cello", 1, 0, 2, "A3"), ("cello", 1, 2, 1, "Bb3"), ("cello", 1, 3, 1, "A3"),
                  ("piano-izq", 1, 0, 4, "D2"), ("piano-der", 1, 0, 4, "D4"), ("piano-der", 1, 0, 4, "F4")],
                 compases=1)
    fallos = []
    if 1 not in _compases(ae.disonancias(malo)["aumentada suelta"]):
        fallos.append("aumentada suelta: no ve Si♭3 sobre [Re4 Fa♯4]")
    if _compases(ae.disonancias(bueno)["aumentada suelta"]):
        fallos.append("aumentada suelta: salta con Si♭3 sobre [Re4 Fa4] (re menor)")
    return fallos


def probar_hueco() -> list[str]:
    malo = obra([("violin", 1, 0, 4, "E5"), ("piano-izq", 1, 0, 4, "A1"), ("piano-der", 1, 0, 4, "C#5")],
                compases=1)
    bueno = obra([("violin", 1, 0, 4, "E5"), ("piano-izq", 1, 0, 4, "A2"), ("piano-der", 1, 0, 4, "C#4"),
                  ("piano-der", 1, 0, 4, "A3")], compases=1)
    fallos = []
    if 1 not in _compases(ae.huecos(malo)):
        fallos.append("hueco grave: no ve La1 con Do♯5 encima")
    if _compases(ae.huecos(bueno)):
        fallos.append("hueco grave: salta con La2 y [La3 Do♯4]")
    return fallos


def probar_comprobar() -> list[str]:
    """`comprobar` añade la tabla y, por encima del umbral, el aviso (aquí: 2 compases de 2 con choque de manos)."""
    notas = []
    for c, (x, y, z) in ((1, ("D3", "F3", "D2")), (2, ("E3", "G3", "E2"))):
        notas += [("violin", c, 0, 4, "D4"), ("piano-der", c, 0, 4, x), ("piano-der", c, 0, 4, y),
                  ("piano-izq", c, 0, 4, x), ("piano-izq", c, 0, 4, z)]
    a = obra(notas)
    ae.comprobar(a, "lento")
    fallos = []
    if not any(h.comprobacion == "choque de manos" for h in a.hallazgos):
        fallos.append("comprobar: no avisa de 2 compases de 2 con choque de manos")
    if not any("Escritura (G1)" in t for t in a.tablas):
        fallos.append("comprobar: falta la tabla de escritura")
    return fallos


def main() -> int:
    fallos = (probar_es_acorde() + probar_choque_de_manos() + probar_grave_cerrado() + probar_septima_abandonada()
              + probar_disonancia_suelta() + probar_aumentada_suelta() + probar_hueco() + probar_comprobar())
    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())

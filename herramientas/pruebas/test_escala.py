"""Pruebas del registro de juicios, la escala Bradley–Terry y el ruido de los jueces.

    python -m herramientas.pruebas.test_escala
"""

from __future__ import annotations

import random
import sys

from herramientas import escala_bt as BT
from herramientas import juicios as J
from herramientas import ruido_jueces as R

FALLOS: list[str] = []


def comprobar(cond: bool, texto: str) -> None:
    print(("ok   " if cond else "FALLA") + " " + texto)
    if not cond:
        FALLOS.append(texto)


def jz(a: str, b: str, ganador: str, i: int, *, kit: str = "k", orden: int = 1, conf: int | None = 3,
       pregunta: str = "mejor", nivel: str = "obra", juez: str = "J2", motivo: str = "", valido: bool = True) -> dict:
    return dict(id=f"{kit}#{i}", fecha="2026-12-15", juez=juez, familia="claude", modelo=None, pregunta=pregunta,
                nivel=nivel, kit=kit, orden=orden, a=a, b=b, ganador=ganador, confianza=conf, reconoce=None,
                valido=valido, motivo=motivo, fuente="x", origen="directo")


def pruebas_respuesta() -> None:
    r = J.leer_respuesta("…\nMejor: B\nConfianza: 4\n¿Reconoces alguna?: ninguna\n")
    comprobar(r == {"mejor": "B", "confianza": 4, "reconoce": "ninguna"}, "leer_respuesta: bloque final")
    r = J.leer_respuesta("Mejor: A\nConfianza: 2\n(borrador)\nMejor: B\nConfianza: 5\n")
    comprobar(r["mejor"] == "B" and r["confianza"] == 5, "leer_respuesta: se queda con el último bloque")
    comprobar(J.leer_respuesta("sin formato")["mejor"] is None, "leer_respuesta: sin respuesta → None")


def pruebas_reconocimiento() -> None:
    a, b = "vals@v4", "real:brahms-op39-15"
    comprobar(J.tipo_reconocimiento("ninguna", a, b) is None, "«ninguna» no reconoce")
    comprobar(J.tipo_reconocimiento("ninguna (A suena a Chopin, sin identificarla)", a, b) is None,
              "«ninguna (A suena a…)»: estilo, no obra")
    comprobar(J.tipo_reconocimiento("B: Brahms, Vals op. 39 n.º 15", a, b) == "correcta",
              "nombra bien la obra real → correcta (se descarta)")
    comprobar(J.tipo_reconocimiento("A, quizá Chopin, op. 64 n.º 2", a, b) == "atribuye",
              "pone nombre a la pieza propia → atribuye")
    comprobar(J.tipo_reconocimiento("B, con dudas: Schubert, un Ländler", a, b) == "atribuye",
              "nombra mal el compositor de la real → atribuye")
    v, m = J._validez({"mejor": "A", "confianza": 3, "reconoce": "B: Brahms op. 39/15"}, a, b)
    comprobar(not v and m == "reconoce una obra", "_validez: reconocer la real invalida el juicio")
    v, m = J._validez({"mejor": None, "confianza": None, "reconoce": None}, a, b)
    comprobar(not v and m == "sin respuesta", "_validez: sin respuesta")


def pruebas_validar() -> None:
    bueno = [jz("vals@v4", "real:brahms-op39-15", "vals@v4", 1)]
    comprobar(J.validar(bueno) == [], "validar: un juicio correcto pasa")
    malo = [jz("vals@v4", "vals@v4", "vals@v4", 1), jz("Vals v4", "real:x", "real:x", 2),
            jz("vals@v4", "real:x", "real:y", 3), jz("vals@v4", "real:x", "real:x", 3)]
    errores = " | ".join(J.validar(malo))
    for texto in ("misma pieza", "mal formado", "ganador no es", "id repetido"):
        comprobar(texto in errores, f"validar detecta «{texto}»")


def pruebas_escala() -> None:
    # Recuperación: fuerzas conocidas, 40 juicios por par con sesgo de A conocido
    random.seed(7)
    verdad = {"real:x": 0.0, "real:y": 0.0, "obra@v1": -1.0, "obra@v2": 1.0}
    gamma = 0.4
    piezas = list(verdad)
    js = []
    i = 0
    for p in piezas:
        for q in piezas:
            if p == q:
                continue
            for _ in range(40):
                pa = BT.prob(verdad[p] - verdad[q] + gamma)
                js.append(jz(p, q, p if random.random() < pa else q, i))
                i += 1
    aj = BT.ajustar(js, tau=10)
    for p, s in verdad.items():
        comprobar(abs(aj.intervalo(p)[0] - s) < 0.35, f"BT recupera la fuerza de {p} ({aj.intervalo(p)[0]:+.2f} ≈ {s:+.1f})")
    comprobar(abs(aj.gamma - gamma) < 3 * aj.gamma_se, f"BT recupera la ventaja de A ({aj.gamma:+.2f} ≈ {gamma}, a menos de 3 EE)")
    _, lo, _ = aj.diferencia("obra@v2", "obra@v1")
    comprobar(lo > 0, "con muchos juicios, v2 > v1 es «mejor»")

    # Pocos juicios: un 2–0 no basta
    pocos = [jz("obra@v2", "real:x", "obra@v2", 1), jz("real:x", "obra@v2", "obra@v2", 2, orden=2)]
    aj = BT.ajustar(pocos)
    _, lo, hi = aj.diferencia("obra@v2", "real:x")
    comprobar(BT.veredicto(lo, hi) == "sin decidir", "un 2–0 solo queda «sin decidir»")

    # Componentes: piezas sin cadena de juicios no se comparan
    sueltos = pocos + [jz("otra@v1", "real:z", "otra@v1", 3)]
    aj = BT.ajustar(sueltos)
    comprobar(aj.componente["otra@v1"] != aj.componente["obra@v2"], "componentes separados")
    try:
        aj.diferencia("otra@v1", "obra@v2")
        comprobar(False, "comparar piezas de componentes distintos da error")
    except ValueError:
        comprobar(True, "comparar piezas de componentes distintos da error")
    comprobar(abs(aj.intervalo("real:x")[0]) < 1e-9, "el cero de cada componente es la media de sus reales")

    # Filtro: inválidos, empates y (con --estricto) atribuciones fuera
    mezcla = [jz("a@v1", "real:x", "a@v1", 1), jz("a@v1", "real:x", "empate", 2),
              jz("a@v1", "real:x", "a@v1", 3, valido=False, motivo="reconoce una obra"),
              jz("a@v1", "real:x", "a@v1", 4, motivo="atribuye una obra")]
    comprobar(len(BT.filtrar(mezcla)) == 2 and len(BT.filtrar(mezcla, estricto=True)) == 1,
              "filtrar quita inválidos y empates; --estricto quita las atribuciones")


def pruebas_ruido() -> None:
    js = [jz("p@v1", "p@v2", "p@v1", 1, kit="k1", orden=1, conf=5),
          jz("p@v2", "p@v1", "p@v1", 2, kit="k1", orden=2, conf=4),
          jz("q@v1", "q@v2", "q@v1", 3, kit="k2", orden=1, conf=2),
          jz("q@v2", "q@v1", "q@v2", 4, kit="k2", orden=2, conf=2)]
    c = R.coherencia(js)
    comprobar(c["pares"] == 2 and c["unanimes"] == 1 and c["partidos"] == 1 and c["partidos_por_a"] == 1,
              "coherencia: un par unánime, uno partido por la posición A")
    cc = R.coherencia_por_confianza(js)
    comprobar(cc["alta (4–5)"] == [2, 2] and cc["baja (1–3)"] == [0, 2], "coherencia por confianza")
    banco = [jz("banco:v:original", "banco:v:F1-x", "banco:v:original", 5, pregunta="banco", nivel="variante"),
             jz("banco:v:F1-x", "banco:v:original", "empate", 6, pregunta="banco", nivel="variante"),
             jz("banco:v:S1-y", "banco:v:original", "empate", 7, pregunta="banco", nivel="variante"),
             jz("banco:v:S1-y", "banco:v:original", "banco:v:S1-y", 8, pregunta="banco", nivel="variante")]
    b = R.banco(banco)
    comprobar(b["F"] == [1, 1, 0, 2] and b["S"] == [1, 1, 2], "banco: aciertos, «iguales» e inversiones")
    lo, hi = R.wilson(5, 10)
    comprobar(0.2 < lo < 0.25 and 0.75 < hi < 0.8, "intervalo de Wilson de 5/10")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    pruebas_respuesta()
    pruebas_reconocimiento()
    pruebas_validar()
    pruebas_escala()
    pruebas_ruido()
    errores = J.validar(J.leer()) if J.FICHERO.exists() else []
    comprobar(not errores, f"el registro real valida ({len(errores)} errores)")
    print(f"\n{len(FALLOS)} fallos" if FALLOS else "\nTodas las pruebas pasan.")
    return 1 if FALLOS else 0


if __name__ == "__main__":
    sys.exit(main())

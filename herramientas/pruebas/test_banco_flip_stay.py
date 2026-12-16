"""Pruebas de herramientas/banco_flip_stay.py (sin LilyPond: solo el texto de las variantes).

    python -m herramientas.pruebas.test_banco_flip_stay

1. F4 perturba la voz que lleva el tema de B: en el Rondó, el tenor del piano (m.d.) en c. 39–42, y no el
   bariolaje del violín; fuera de ese tramo, el violín. Las indicaciones de texto del tema no viajan a B.
2. Los FLIP enmascarados aplican las dos cosas: F2 + transporte cambia la cima y transporta; F3 + ligaduras parte
   las notas largas del violín y clava el bajo.
3. El original copiado por `explicitar` y los STAY simbólicos no tocan las alturas de la m.i.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "herramientas"))

import banco_flip_stay as B  # noqa: E402


def _variante(obra: str, nombre: str) -> tuple[B.Partitura, B.Partitura]:
    cfg, plan = B.OBRAS[obra], B.plan_de(obra)
    orig = B.explicitar((RAIZ / cfg["ly"]).read_text(encoding="utf-8"))
    pt = B.Partitura(orig)
    B.aplicar(nombre, pt, cfg, plan)
    return B.Partitura(orig), pt


def _cambia(o: B.Partitura, v: B.Partitura, voz: str, c: int) -> bool:
    return o.cont(o.voz(voz)[c][0]) != v.cont(v.voz(voz)[c][0])


def prueba_f4_portador():
    o, v = _variante("rondo", "F4-b-ritmo-de-a")
    for c in range(39, 43):
        assert _cambia(o, v, "pianoDer", c), f"F4 no toca el tema de B en el tenor (c. {c})"
        assert not _cambia(o, v, "violin", c), f"F4 toca el bariolaje del violín (c. {c})"
    for c in (31, 35, 49):
        assert _cambia(o, v, "violin", c), f"F4 no toca el violín en c. {c}"
    assert not _cambia(o, v, "pianoDer", 47), "F4 toca la falsa entrada del estribillo (c. 47)"
    b = "\n".join(v.cont(v.voz("violin")[c][0]) for c in range(31, 55))
    assert "sul G" not in b and "leggiero" not in b, "una indicación de texto del tema viajó a B"
    # en el Vals y la Tarantela, B lo canta el violín: el piano no cambia
    for obra in ("vals4", "tarantela"):
        o, v = _variante(obra, "F4-b-ritmo-de-a")
        b0, b1 = B.OBRAS[obra]["contraste"]
        assert not any(_cambia(o, v, "pianoDer", c) for c in range(b0, b1 + 1) if c in o.voz("pianoDer"))
    print("ok F4: perturba la voz que lleva el tema de B")


def prueba_compuestas():
    o, v = _variante("rondo", "F2-climax-plano+S1-transporte")
    assert any("\\transpose c d" in l for l in v.L), "falta el transporte"
    assert _cambia(o, v, "violin", 112), "falta la cima rebajada"
    o, v = _variante("tarantela", "F3-bajo-clavado+S2-ligaduras-partidas")
    assert sum(_cambia(o, v, "pianoIzq", c) for c in o.voz("pianoIzq")) > 50, "falta el bajo clavado"
    assert sum(_cambia(o, v, "violin", c) for c in o.voz("violin")) > 30, "faltan las ligaduras partidas"
    print("ok compuestas: FLIP + STAY")


def prueba_stay_no_toca_bajo():
    for nombre in ("S2-ligaduras-partidas", "S3-enarmonia"):
        o, v = _variante("rondo", nombre)
        assert not any(_cambia(o, v, "pianoIzq", c) for c in o.voz("pianoIzq")), nombre
    print("ok STAY: la m.i. no cambia")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    prueba_f4_portador()
    prueba_compuestas()
    prueba_stay_no_toca_bajo()
    print("todas las pruebas pasan")

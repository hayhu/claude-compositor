"""Tubería de las anclas del tema: la de corpus ampliado (tuberia.py) con otra lista y otro manifiesto.

    python -I repertorio/corpus/anclas.py todo [id ...]      # bajar, sondear, envolver, reparar, comprobar, toml
    python -I repertorio/corpus/anclas.py sondear <id>

Lista de partida: `repertorio/corpus/anclas-lista.toml`. Manifiesto: `repertorio/corpus-anclas.toml`
(apartado de `corpus.toml`: las calibraciones no lo leen). Estado: `repertorio/fuentes/_estado-anclas.json`.
Los envoltorios van, como los del corpus, a `repertorio/corpus/<id>.ly` (con el prefijo `ancla-`).

Las fuentes que ya estaban (p. ej. `haydn-op76`) no se vuelven a bajar ni a convertir: su copia
convertida la usa también el corpus. Mismas normas de seguridad que tuberia.py: lo descargado se lee como
texto, se revisa el Scheme (si hay algo peligroso, la obra se descarta) y este script corre con `-I`.
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for p in (str(RAIZ), str(AQUI)):
    if p not in sys.path:
        sys.path.insert(0, p)

import mutopia  # noqa: E402
import tuberia as tb  # noqa: E402

tb.LISTA = AQUI / "anclas-lista.toml"
tb.CORPUS_TOML = RAIZ / "repertorio" / "corpus-anclas.toml"
tb.ESTADO = RAIZ / "repertorio" / "fuentes" / "_estado-anclas.json"
tb.MARCA_INI = "# >>> anclas del tema: sección generada por repertorio/corpus/anclas.py (no editar a mano)"
tb.MARCA_FIN = "# <<< fin de las anclas"
tb.GRUPO_INST = {k: v.replace("ampliado-", "anclas-") for k, v in tb.GRUPO_INST.items()}

_bajar_original = tb.bajar


def bajar(o: dict, est: dict) -> None:
    """Las carpetas del corpus que ya están convertidas no se tocan (otro proceso puede estar leyéndolas)."""
    carpeta = o["carpeta"]
    if not carpeta.startswith("ancla-") and (tb.CONVERTIDAS / carpeta).exists():
        hall = [h for h in mutopia.revisar(carpeta) if "(define, revisar a mano)" not in h]
        e = est.setdefault(carpeta, {})
        e["peligros"], e["compartida"] = hall, True
        return
    _bajar_original(o, est)


def escribir_toml(entradas: list[str]) -> None:
    texto = ("# Anclas del tema (docs/investigacion/ancla-tema.md, «Control y temas de cámara»): temas reales de\n"
             "# cámara y de danza de Mutopia para comparar los candidatos de F5. Apartado de corpus.toml a propósito:\n"
             "# las calibraciones no lo leen. Lista de partida: repertorio/corpus/anclas-lista.toml; envoltorios:\n"
             "# repertorio/corpus/<id>.ly. Ninguna pieza de la prueba apartada (particion.json) ni de temas.toml.\n\n"
             + tb.MARCA_INI + "\n\n" + "\n\n".join(e.replace('"ampliado-', '"anclas-') for e in entradas)
             + "\n\n" + tb.MARCA_FIN + "\n")
    tb.CORPUS_TOML.write_text(texto, encoding="utf-8")


tb.bajar = bajar
tb.escribir_toml = escribir_toml

if __name__ == "__main__":
    sys.exit(tb.main(sys.argv[1:]))

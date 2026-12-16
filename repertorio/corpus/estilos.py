"""Tubería de las lecturas de estilo: la del corpus ampliado (tuberia.py) con otra lista y otro manifiesto.

    python -I repertorio/corpus/estilos.py todo [id ...]      # bajar, sondear, envolver, reparar, comprobar, toml
    python -I repertorio/corpus/estilos.py sondear <id>

Lista de partida: `repertorio/corpus/estilos-lista.toml`. Manifiesto: `repertorio/corpus-estilos.toml`
(apartado de `corpus.toml` y de las anclas: las calibraciones no lo leen). Estado:
`repertorio/fuentes/_estado-estilos.json`. Los envoltorios van a `repertorio/corpus/<id>.ly` (prefijo `estilo-`).

Mismas normas de seguridad que tuberia.py: lo descargado se lee como texto, se revisa el Scheme (si hay algo
peligroso, la obra se descarta) y este script corre con `-I`.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for p in (str(RAIZ), str(AQUI)):
    if p not in sys.path:
        sys.path.insert(0, p)

import tuberia as tb  # noqa: E402

tb.LISTA = AQUI / "estilos-lista.toml"
tb.CORPUS_TOML = RAIZ / "repertorio" / "corpus-estilos.toml"
tb.ESTADO = RAIZ / "repertorio" / "fuentes" / "_estado-estilos.json"
tb.MARCA_INI = "# >>> lecturas de estilo: sección generada por repertorio/corpus/estilos.py (no editar a mano)"
tb.MARCA_FIN = "# <<< fin de las lecturas de estilo"
tb.GRUPO_INST = {k: v.replace("ampliado-", "estilos-") for k, v in tb.GRUPO_INST.items()}

_bajar_original = tb.bajar
# Par de Scheme con variables de la sintaxis anterior a 2.18 (`#($vert . $horiz)`, en las funciones de las
# sonatas de Reger; convert-ly le quita los `$` y deja un par que Guile 2 no acepta): `#(cons vert horiz)`.
RE_PAR_ANTIGUO = re.compile(r"#\(\$?([a-z][\w-]*)\s+\.\s+\$?([a-z][\w-]*)\)")


def bajar(o: dict, est: dict) -> None:
    _bajar_original(o, est)
    for f in (tb.CONVERTIDAS / o["carpeta"]).rglob("*.ly"):
        texto = f.read_text(encoding="utf-8", errors="replace")
        nuevo = RE_PAR_ANTIGUO.sub(r"#(cons \1 \2)", texto)
        if nuevo != texto:
            f.write_text(nuevo, encoding="utf-8")


def escribir_toml(entradas: list[str]) -> None:
    texto = ("# Lecturas de estilo (docs/investigacion/estilo-neoclasico.md): obras reales leídas para las fichas de\n"
             "# .claude/skills/compositor/references/estilos/. Apartado de corpus.toml y de corpus-anclas.toml a\n"
             "# propósito: las calibraciones no lo leen. Lista de partida: repertorio/corpus/estilos-lista.toml;\n"
             "# envoltorios: repertorio/corpus/<id>.ly. Ninguna pieza de examen/referencias.toml.\n\n"
             + tb.MARCA_INI + "\n\n" + "\n\n".join(e.replace('"ampliado-', '"estilos-') for e in entradas)
             + "\n\n" + tb.MARCA_FIN + "\n")
    tb.CORPUS_TOML.write_text(texto, encoding="utf-8")


tb.bajar = bajar
tb.escribir_toml = escribir_toml

if __name__ == "__main__":
    sys.exit(tb.main(sys.argv[1:]))

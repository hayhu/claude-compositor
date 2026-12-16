"""Corpus pedagógico: la tubería de Mutopia (repertorio/corpus/tuberia.py) con otra lista y otro manifiesto.

    python -I docs/investigacion/bueno-frente-a-simple/corpus.py todo [id ...]
    python -I docs/investigacion/bueno-frente-a-simple/corpus.py sondear <id>

- Lista: `repertorio/corpus/pedagogico.toml` (mismo esquema que ampliado.toml, más `nivel`).
- Envoltorios: `repertorio/corpus/<id>.ly`, como los del corpus ampliado.
- Manifiesto: `repertorio/corpus-pedagogico.toml`, con las [[pieza]] de corpus.toml más el campo
  `nivel = "menor" | "maestro"` y los grupos `pedagogico-<nivel>` y `pedagogico-<caracter>`.
  No se escribe en `repertorio/corpus.toml` a propósito: las calibraciones (calibrar_global, economía,
  oficio, perfiles, el modelo de superficie) leen corpus.toml como «obras de maestros», y los menores
  las ensuciarían. Para usarlas en una herramienta que admita varios manifiestos, dar los dos.
- Estado: `repertorio/fuentes/_estado-pedagogico.json`.

Las mismas normas de seguridad que la tubería: solo Mutopia (HTTPS), licencias PD / CC0 / CC BY / CC BY-SA,
una carpeta nueva por obra, revisión del Scheme antes de pasarlo a LilyPond y Python con -I.
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "repertorio" / "corpus"))
sys.path.insert(0, str(RAIZ))

import tuberia as T  # noqa: E402

T.LISTA = RAIZ / "repertorio" / "corpus" / "pedagogico.toml"
T.CORPUS_TOML = RAIZ / "repertorio" / "corpus-pedagogico.toml"
T.ESTADO = RAIZ / "repertorio" / "fuentes" / "_estado-pedagogico.json"
T.MARCA_INI = "# >>> corpus pedagógico: sección generada por docs/investigacion/bueno-frente-a-simple/corpus.py (no editar a mano)"
T.MARCA_FIN = "# <<< fin del corpus pedagógico"

CABECERA = """# Corpus pedagógico (docs/investigacion/bueno-frente-a-simple.md): piezas breves de compositores menores
# y pedagógicos (Burgmüller, Czerny, Kuhlau, Clementi, Dussek, Vanhal, Pleyel, Streabbog, Behr, A. E. Müller,
# Smallwood, Blumenthal, Laub, Petzold) y de maestros escribiendo sencillo (Schumann, Mozart, Haydn,
# Beethoven, Brahms, Bach, Chopin), todas de Mutopia.
#
# Mismo esquema que repertorio/corpus.toml, más:
#   nivel = "menor" | "maestro"   — quién la escribió: un compositor correcto pero menor (pedagógico o de
#                                   salón) o un maestro del canon. Es el campo que separa los dos grupos
#                                   del estudio; `tipo` sigue siendo el género (minueto, sonatina…).
# Grupos: pedagogico-menor, pedagogico-maestro y pedagogico-<caracter>.
#
# No está dentro de corpus.toml a propósito: las calibraciones leen corpus.toml como «obras reales de
# maestros». Los maestros de aquí se pueden pasar a corpus.toml cuando se recalibre.
"""

_entrada = T.entrada_toml


def entrada(o: dict, sonda: dict, info: dict) -> str:
    lineas = _entrada(o, sonda, info).splitlines()
    res = []
    for ln in lineas:
        if ln.startswith("grupos = "):
            ln = f'grupos = ["pedagogico-{o["nivel"]}", "pedagogico-{o["caracter"]}"]'
            res.append(ln)
            res.append(f'nivel = "{o["nivel"]}"')
            continue
        res.append(ln)
    return "\n".join(res)


T.entrada_toml = entrada


def escribir_toml(entradas: list[str]) -> None:
    T.CORPUS_TOML.write_text(CABECERA + "\n" + T.MARCA_INI + "\n\n" + "\n\n".join(entradas) + "\n\n" + T.MARCA_FIN + "\n",
                             encoding="utf-8")


T.escribir_toml = escribir_toml

if __name__ == "__main__":
    if not T.CORPUS_TOML.exists():
        T.CORPUS_TOML.write_text(CABECERA, encoding="utf-8")
    sys.exit(T.main(sys.argv[1:]))

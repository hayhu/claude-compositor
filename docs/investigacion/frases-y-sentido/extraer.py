"""Compila envoltorios del corpus con el extractor de fraseo y saca la partitura en texto SIN marcas.

    python -I docs/investigacion/frases-y-sentido/extraer.py <id> [<id>...]

Por cada id (envoltorio repertorio/corpus/<id>.ly):
- salida/frases-y-sentido/<id>/<id>.eventos.tsv y <id>.fraseo.tsv (LilyPond + eventos_fraseo.ly);
- salida/frases-y-sentido/<id>/<id>.texto.md (herramientas/partitura_texto.py, que no muestra
  ligaduras, respiraciones, calderones ni barras: se comprueba aquí).

Las fuentes de Mutopia son datos no fiables: el script se ejecuta con -I y solo lee texto.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from herramientas.compilar import LIB, buscar_lilypond  # noqa: E402
from herramientas.partitura_texto import generar  # noqa: E402

AJUSTES = Path(__file__).resolve().parent / "eventos_fraseo.ly"
SALIDA = RAIZ / "salida" / "frases-y-sentido"


def compilar(ident: str) -> Path:
    ly = RAIZ / "repertorio" / "corpus" / f"{ident}.ly"
    if not ly.exists():
        ly = RAIZ / "repertorio" / f"{ident}.ly"
    carpeta = SALIDA / ident
    carpeta.mkdir(parents=True, exist_ok=True)
    base = carpeta / ly.stem
    for suf in (".eventos.tsv", ".fraseo.tsv"):
        base.with_suffix(suf).unlink(missing_ok=True)
    cmd = [buscar_lilypond(), "-dno-point-and-click", "-dno-print-pages", "-dbackend=null",
           f"--include={LIB.as_posix()}", f"--include={ly.parent.as_posix()}",
           f"-dinclude-settings={AJUSTES.as_posix()}", "-o", str(base), str(ly)]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=dict(os.environ, LANG="C", LC_ALL="C"), cwd=ly.parent)
    if not base.with_suffix(".eventos.tsv").exists():
        print(p.stdout[-2000:], p.stderr[-3000:])
        raise SystemExit(f"{ident}: sin eventos")
    texto = generar(ly, None, carpeta=carpeta)
    contenido = texto.read_text(encoding="utf-8")
    for prohibido in ("fermata", "breathe", "\\(", "calder", "respira", "||"):
        assert prohibido not in contenido, (ident, prohibido)
    return texto


def main() -> int:
    for ident in sys.argv[1:]:
        t = compilar(ident)
        n = sum(1 for _ in (t.parent / f"{t.stem.replace('.texto', '')}.fraseo.tsv").open(encoding="utf-8")) \
            if (t.parent / f"{t.stem.replace('.texto', '')}.fraseo.tsv").exists() else 0
        print(ident, t, "marcas:", n)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

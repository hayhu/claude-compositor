"""Cuenta marcas editoriales de fraseo en las fuentes de Mutopia.

Las fuentes son datos no fiables: ejecutar con `python -I`.
    python -I docs/investigacion/frases-y-sentido/contar_marcas.py repertorio/fuentes
Columnas: ligaduras de fraseo \\( , \\breathe, \\fermata, dobles barras, carpeta.
"""
import pathlib
import re
import sys

PAT = {
    "fraseo": re.compile(r"\\\("),
    "respira": re.compile(r"\\breathe"),
    "calderon": re.compile(r"\\fermata"),
    "doble": re.compile(r'\\bar\s*"(\|\||\|\.|\.\|)"'),
}


def main():
    raiz = pathlib.Path(sys.argv[1])
    filas = []
    for d in sorted(p for p in raiz.iterdir() if p.is_dir()):
        txt = ""
        for f in d.rglob("*.ly"):
            txt += f.read_text(encoding="utf-8", errors="replace")
        txt = re.sub(r"%.*", "", txt)
        filas.append(tuple(len(p.findall(txt)) for p in PAT.values()) + (d.name,))
    for f in sorted(filas, reverse=True):
        print(*f)


if __name__ == "__main__":
    main()

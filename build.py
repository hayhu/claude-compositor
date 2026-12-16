"""Atajo: compila partituras (PDF + MIDI + MP3). Detalles en herramientas/compilar.py.

    python build.py                      # todo partituras/*.ly
    python build.py obras/x/x.ly --png   # una obra, con imágenes PNG
    python build.py obras/x/x.ly --sin-interpretar   # solo el MP3 crudo

Por defecto genera también la versión interpretada (<nombre>.interpretado.mp3), además del
MP3 crudo (<nombre>.mp3): ver herramientas/interpretar.py.
"""

import sys

from herramientas.compilar import main

if __name__ == "__main__":
    sys.exit(main(["--interpretar", *sys.argv[1:]]))

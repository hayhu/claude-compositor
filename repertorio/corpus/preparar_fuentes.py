"""Prepara las fuentes del corpus H8 que no compilan tal cual con LilyPond 2.24.

Copia cada carpeta de `repertorio/fuentes/` que lo necesita a
`repertorio/corpus/fuentes-convertidas/<carpeta>/`, pasa `convert-ly` a la copia y, en los
ficheros indicados, quita los bloques `\\score` / `\\book` de primer nivel (para que el
envoltorio pueda incluir solo las variables) o, si la fuente escribe la música dentro del
`\\score`, lo convierte en una variable (SCORE_A_VARIABLE). Nunca toca `repertorio/fuentes/`.

Las fuentes son descargas no confiables: antes de compilar se revisaron en busca de Scheme
peligroso (system, open-file, getenv, eval-string, load…); no había nada.

    python repertorio/corpus/preparar_fuentes.py                 # todas las carpetas
    python repertorio/corpus/preparar_fuentes.py kreutzer-presto # solo las indicadas
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = RAIZ / "repertorio" / "fuentes"
DESTINO = RAIZ / "repertorio" / "corpus" / "fuentes-convertidas"

# carpeta de fuentes → ficheros (relativos a ella) a los que quitar \score / \book
CARPETAS = {
    "air-bach": [],
    "brandenburgo1-adagio": [],
    "cara-sposa": ["CaraSposa.ly"],
    "vivaldi-primavera": [],
    "vivaldi-verano": [],
    "vivaldi-otono": [],
    "vivaldi-invierno": [],
    "dvorak-sinf9": [],
    "dvorak-op96": [],
    # Obras rápidas o brillantes (anclas del tempo rápido): ver corpus.toml, grupo «rapido-*».
    "kreutzer-presto": [],
    "beethoven-op30-2-finale": [],
    "beethoven-op69-scherzo": [],
    "mozart-alla-turca": [],
    "beethoven-patetica-rondo": ["pathetique-3.ly"],
    "beethoven-op10-2-presto": [],
    "beethoven-op79-vivace": [],
    "mendelssohn-scherzo-op16-2": ["mendelssohn-scherzo-eminor.ly"],
    "schubert-ungarische": ["Ungarische.ly"],
    "rieding-op35": [],
}

# carpeta → {fichero: variable}: fuentes que escriben la música dentro del \score (sin
# variables). El primer \score de primer nivel pasa a ser `variable = { … }` (sin sus bloques
# \layout, \midi y \header), y el envoltorio la usa como una partitura entera.
SCORE_A_VARIABLE = {
    "beethoven-op10-2-presto": {"lvb_sonate_10no2_3.ly": "partituraFuente"},
    "beethoven-op79-vivace": {"LVB_Sonate_79_3.ly": "partituraFuente"},
}


def _cierre(texto: str, abre: int) -> int:
    """Índice de la llave que cierra la que está en `abre` (cuenta llaves; salta comentarios %)."""
    prof, j = 0, abre
    while j < len(texto):
        c = texto[j]
        if c == "%":
            fin = texto.find("\n", j)
            j = len(texto) if fin < 0 else fin
            continue
        if c == "{":
            prof += 1
        elif c == "}":
            prof -= 1
            if prof == 0:
                return j
        j += 1
    raise ValueError("llave sin cerrar")


def score_a_variable(texto: str, nombre: str) -> str:
    """Convierte el primer \\score { … } de primer nivel en `nombre = { … }`, sin sus bloques
    \\layout, \\midi ni \\header. Quita los demás \\score / \\book."""
    m = re.search(r"\\score\s*\{", texto)
    if not m:
        raise ValueError("no hay \\score")
    fin = _cierre(texto, m.end() - 1)
    cuerpo = texto[m.end():fin]
    for bloque in ("layout", "midi", "header"):
        while (b := re.search(r"\\" + bloque + r"\s*\{", cuerpo)):
            cuerpo = cuerpo[:b.start()] + cuerpo[_cierre(cuerpo, b.end() - 1) + 1:]
    return (texto[:m.start()] + f"% (\\score convertido en la variable {nombre} por preparar_fuentes.py)\n"
            + f"{nombre} = {{{cuerpo}}}\n" + quitar_bloques(texto[fin + 1:]))


def convert_ly() -> list[str]:
    exe = shutil.which("convert-ly")
    if exe:
        return [exe]
    paquetes = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    for bin_ in sorted(paquetes.glob("LilyPond.LilyPond_*/lilypond-*/bin")):
        return [str(bin_ / "python.exe"), str(bin_ / "convert-ly.py")]
    sys.exit("No encuentro convert-ly (ni en el PATH ni en el LilyPond de winget).")


def quitar_bloques(texto: str) -> str:
    """Quita los bloques \\score { … } y \\book { … } de primer nivel (cuenta llaves)."""
    salida, i = [], 0
    patron = re.compile(r"\\(score|book)\s*\{")
    while True:
        m = patron.search(texto, i)
        if not m:
            salida.append(texto[i:])
            return "".join(salida)
        salida.append(texto[i:m.start()])
        prof, j = 0, m.end() - 1
        while j < len(texto):
            if texto[j] == "{":
                prof += 1
            elif texto[j] == "}":
                prof -= 1
                if prof == 0:
                    break
            j += 1
        salida.append("% (bloque \\score/\\book quitado por preparar_fuentes.py)\n")
        i = j + 1


def quitar_auto_beam(texto: str) -> str:
    """Quita cada `#(override-auto-beam-setting …)` (su paréntesis completo, no el resto de la línea,
    que puede cerrar una llave)."""
    salida, i = [], 0
    patron = re.compile(r"#\((override|revert)-auto-beam-setting")
    while (m := patron.search(texto, i)):
        salida.append(texto[i:m.start()])
        prof, j = 0, m.start() + 1
        while j < len(texto):
            if texto[j] == "(":
                prof += 1
            elif texto[j] == ")":
                prof -= 1
                if prof == 0:
                    break
            j += 1
        salida.append(" % (barrado antiguo quitado)\n" if texto[j + 1:j + 2] == "\n" else " ")
        i = j + 1
    salida.append(texto[i:])
    return "".join(salida)


def convertir_carpeta(carpeta: str, sin_score=(), a_variable=None, cmd: list[str] | None = None,
                      heredar_version: bool = False) -> bool:
    """Copia `repertorio/fuentes/<carpeta>` a `fuentes-convertidas/<carpeta>` y la convierte a 2.24.
    Con `heredar_version`, los ficheros sin \\version se convierten desde la versión de la carpeta."""
    cmd = cmd or convert_ly()
    origen, dest = FUENTES / carpeta, DESTINO / carpeta
    if not origen.exists():
        print(f"falta {origen}: se omite")
        return False
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(origen, dest, ignore=shutil.ignore_patterns(
        "*.pdf", "*.mid", "*.midi", "*.zip", "*.png", "*.svg", "*.ps", "*.gz", "_mutopia.json"))
    version_comun = None
    if heredar_version:
        for f in sorted(dest.rglob("*.ly")):
            m = re.search(r'\\version\s+"([\d.]+)"', f.read_text(encoding="utf-8", errors="replace"))
            if m:
                version_comun = m.group(1)
                break
    for f in sorted(list(dest.rglob("*.ly")) + list(dest.rglob("*.ily")) + list(dest.rglob("*.lyi"))):
        # `old-relative` ya no existe y convert-ly se detiene en él. Solo cambiaba el
        # \relative dentro de << >>: se quita, y se avisa si el fichero tiene << >>.
        texto = f.read_text(encoding="utf-8", errors="replace")
        if "'old-relative" in texto:
            texto = re.sub(r"#\(ly:set-option 'old-relative\)", "% (old-relative quitado)", texto)
            f.write_text(texto, encoding="utf-8")
            if "<<" in texto:
                print(f"aviso: {f.name} usaba old-relative y tiene << >>: revisar octavas")
        # Ajustes de barrado de 2.12 que convert-ly no traduce (solo afectan al grabado).
        if re.search(r"#\((override|revert)-auto-beam-setting", texto):
            texto = quitar_auto_beam(texto)
            f.write_text(texto, encoding="utf-8")
        desde = []
        if version_comun and not re.search(r"\\version", texto):
            # Ficheros incluidos sin \version (partes, definiciones): la de la carpeta.
            desde = ["-f", version_comun]
        r = subprocess.run(cmd + ["-e", "-l", "WARNING", *desde, str(f)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print(f"convert-ly falló en {f}:\n{r.stderr[-800:]}")
        # convert-ly cambia `#(set-octavation 0)|` por `\ottava #0|`, y Guile lee `0|` como
        # un símbolo: se separa la barra.
        texto = f.read_text(encoding="utf-8", errors="replace")
        if re.search(r"#-?\d+\|", texto):
            texto = re.sub(r"(#-?\d+)\|", r"\1 |", texto)
            f.write_text(texto, encoding="utf-8")
        if heredar_version:
            # Restos que convert-ly no traduce cuando la fuente declara una versión posterior a la
            # regla: `#(set-octavation n)` (hoy \ottava) y cabeceras que concatenan cadenas con +.
            nuevo = re.sub(r"#\(set-octavation\s+(-?\d+)\s*\)", r"\\ottava #\1 ", texto)
            nuevo = re.sub(r'(?m)^(\s*\w+\s*=\s*".*"\s*\+\s*\\.*)$', r"% (cabecera antigua quitada) \1", nuevo)
            if nuevo != texto:
                f.write_text(nuevo, encoding="utf-8")
    for resto in dest.rglob("*~"):
        resto.unlink()
    for rel in sin_score:
        f = dest / rel
        f.write_text(quitar_bloques(f.read_text(encoding="utf-8")), encoding="utf-8")
    for rel, variable in (a_variable or {}).items():
        f = dest / rel
        f.write_text(score_a_variable(f.read_text(encoding="utf-8"), variable), encoding="utf-8")
    return True


def main() -> int:
    cmd = convert_ly()
    pedidas = sys.argv[1:]
    for nombre in pedidas:
        if nombre not in CARPETAS:
            sys.exit(f"carpeta desconocida: {nombre} (las del corpus ampliado se convierten con tuberia.py)")
    for carpeta, sin_score in CARPETAS.items():
        if pedidas and carpeta not in pedidas:
            continue
        if convertir_carpeta(carpeta, sin_score, SCORE_A_VARIABLE.get(carpeta, {}), cmd):
            print(f"{carpeta}: copiada y convertida")
    return 0


if __name__ == "__main__":
    sys.exit(main())

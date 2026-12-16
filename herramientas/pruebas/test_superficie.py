"""Pruebas de herramientas/superficie.py (modelo de superficie melódica congelado).

    python -m herramientas.pruebas.test_superficie

1. El modelo y el LTM se cargan, con sus 42 rasgos y la escala en orden (pastiches < maestros).
2. Dos melodías sintéticas sobre la misma armonía: una que repite su célula, usa la nota repetida, va por
   grados con algún salto amplio y respira; otra que dibuja cada acorde por terceras, cambia de figura en
   cada compás y no respira. La primera debe puntuar más y salir más cerca de los maestros.
3. Coherencia con el estudio: el Arioso en re de git (HEAD) debe dar la misma puntuación que en
   docs/investigacion/discriminador-superficie/datos/robustez.json (si está y la obra no ha cambiado).
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from herramientas import superficie as SUP

RAIZ = Path(__file__).resolve().parents[2]

CABEZA = r"""\version "2.24.4"
global = { \key d \major \time 4/4 }
violin = \fixed c' { \clef treble \global
%s
}
pianoIzq = \fixed c { \clef bass \global
%s
}
\score { <<
  \new Staff = "violin" \violin
  \new Staff = "piano-izq" \pianoIzq
>> \layout { } }
"""
# I–V–I–IV–V–I… en re mayor, 16 compases, bajo en negras
BAJO = ["d4 a,4 d4 a,4", "a,4 e4 a,4 e4", "d4 a,4 d4 a,4", "g,4 d4 g,4 d4",
        "a,4 e4 a,4 e4", "d4 a,4 d4 a,4", "g,4 d4 a,4 e4", "d4 a,4 d2",
        "d4 a,4 d4 a,4", "a,4 e4 a,4 e4", "d4 a,4 d4 a,4", "g,4 d4 g,4 d4",
        "a,4 e4 a,4 e4", "d4 a,4 d4 a,4", "g,4 d4 a,4 e4", "d4 a,4 d2"]
# célula repetida (fis fis g a | g fis e2), nota repetida, grados, un salto de 6.ª y respiraciones
BUENA = ["fis'4 fis'8 g'8 a'4 a'4", "g'4 fis'8 e'8 e'2", "fis'4 fis'8 g'8 a'4 a'4", "b'4 a'8 g'8 g'4 r4",
         "e'4 e'8 fis'8 g'4 g'4", "fis'4 e'8 d'8 d'2", "a4 fis'4 e'4 cis'4", "d'2 r2",
         "fis'4 fis'8 g'8 a'4 a'4", "g'4 fis'8 e'8 e'2", "fis'4 fis'8 g'8 a'4 a'4", "b'4 a'8 g'8 g'4 r4",
         "e'4 e'8 fis'8 g'4 g'4", "fis'4 e'8 d'8 d'2", "a4 fis'4 e'4 cis'4", "d'2 r2"]
# el acorde por terceras, una figura distinta en cada compás, sin respirar
SIMPLE = ["d'8 fis'8 a'8 fis'8 d''8 a'8 fis'8 a'8", "e'8 a'8 cis''8 a'8 e'4 cis'4", "fis'4 a'8 d''8 a'8 fis'8 d'4",
          "g'8 b'8 d''8 b'8 g'2", "cis''4 e''4 a'8 cis''8 e'4", "d''8 a'8 fis'8 d'8 a4 d'4",
          "b'8 g'8 d'8 g'8 cis''8 a'8 e'8 a'8", "fis'8 a'8 d''2.", "a'8 fis'8 d'8 fis'8 a'4 d''4",
          "e''8 cis''8 a'8 cis''8 e''4 a'4", "d''4 fis''8 d''8 a'4 fis'4", "b'4 g'8 b'8 d''8 b'8 g'4",
          "a'8 cis''8 e''8 cis''8 a'4 e'4", "fis'8 d'8 a8 d'8 fis'4 a'4", "g'8 b'8 e'8 cis''8 a'8 e'8 cis'8 e'8",
          "d'1"]


def _ly(dir_: Path, nombre: str, mel: list[str]) -> Path:
    ly = dir_ / f"{nombre}.ly"
    ly.write_text(CABEZA % (" |\n".join(mel) + " |", " |\n".join(BAJO) + " |"), encoding="utf-8")
    return ly


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fallos = []
    mod, ltm = SUP.cargar_modelo()
    if len(mod["rasgos"]) != 42:
        fallos.append(f"el modelo tiene {len(mod['rasgos'])} rasgos, no 42")
    if not mod["mediana_pastiches"] < mod["mediana_maestros"]:
        fallos.append("la escala del modelo está al revés")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        res = {}
        for nombre, mel in (("buena", BUENA), ("simple", SIMPLE)):
            res[nombre] = SUP.evaluar(_ly(tmp, nombre, mel), "re mayor", "4", ["violin"], ["piano-izq"],
                                      carpeta=tmp / f"salida-{nombre}")
        b, s = res["buena"]["puntuacion"], res["simple"]["puntuacion"]
        print(f"melodía repetida y por grados {b:+.2f} (posición {res['buena']['posicion']:.2f});"
              f" arpegiada y sin repetir {s:+.2f} (posición {res['simple']['posicion']:.2f})")
        if not b > s + 1.0:
            fallos.append(f"la melodía buena ({b:+.2f}) no supera con margen a la simple ({s:+.2f})")
        rasgos_bajos = {x["rasgo"] for x in res["simple"]["tiran_abajo"]}
        if not rasgos_bajos & {"motivo_literal", "lz_complejidad", "lz_contorno", "compas_transportado", "saltos",
                               "repeticion_nota", "ic_de"}:
            fallos.append(f"lo que tira abajo de la simple no es repetición ni saltos: {sorted(rasgos_bajos)}")
    # coherencia con el estudio
    rob = RAIZ / "docs" / "investigacion" / "discriminador-superficie" / "datos" / "robustez.json"
    ly = RAIZ / "obras" / "2026-12-13-arioso-en-re" / "arioso-en-re.ly"
    if rob.exists() and ly.exists():
        head = subprocess.run(["git", "show", "HEAD:obras/2026-12-13-arioso-en-re/arioso-en-re.ly"], cwd=RAIZ,
                              capture_output=True, text=True, encoding="utf-8").stdout
        if head and head == ly.read_text(encoding="utf-8"):
            esperado = json.loads(rob.read_text(encoding="utf-8"))["sin_etiquetas"]["nuestras"]["arioso-en-re"]["puntuacion"]
            r = SUP.evaluar(ly, "re mayor", "4", SUP.SOLISTAS, ["piano-izq"],
                            carpeta=RAIZ / "salida" / "arioso-en-re" / "superficie")
            print(f"Arioso en re: {r['puntuacion']:+.3f} (estudio {esperado:+.3f})")
            if abs(r["puntuacion"] - esperado) > 1e-3:
                fallos.append(f"el Arioso puntúa {r['puntuacion']:+.3f} y en el estudio {esperado:+.3f}")
        else:
            print("Arioso cambiado respecto a HEAD: se omite la comprobación de coherencia")
    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas de superficie pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())

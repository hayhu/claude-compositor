"""Crea la carpeta de una obra nueva con sus artefactos de partida (fase F0).

    python herramientas/nueva_obra.py <slug> --plantilla violonchelo-piano --titulo "Nocturno en re menor"

Crea obras/<AAAA-MM-DD>-<slug>/ con:
  encargo.md, investigacion.md, tematico.md, escucha.md   (plantillas de artefactos)
  plan.toml        esqueleto (el modelo completo está en artefactos/plan.toml)
  <slug>.ly        copia de la plantilla instrumental, con el título
  bocetos.ly       copia de la plantilla, para los candidatos de tema (F5)
No sobrescribe nada: si la carpeta existe, se detiene.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / ".claude" / "skills" / "compositor"
PLANTILLAS = SKILL / "plantillas"
ARTEFACTOS = SKILL / "artefactos"
OBRAS = RAIZ / "obras"

ESQUELETO_PLAN = '''# Plan de «{titulo}». Modelo completo y comentado: .claude/skills/compositor/artefactos/plan.toml
# Validar:  python herramientas/validar_plan.py {ruta}

[obra]
titulo = "{titulo}"
slug = "{slug}"
plantilla = "{plantilla}"
estilo = "romantico"
caracter = ""
tonalidad = ""
compas = ""
tempo = 0
unidad_tempo = "4"
anacrusa = false
duracion_min = 0.0
compases_totales = 0
recurso_firma = ""
modo = "{modo}"
version_metodo = 2                   # «dúo primero»: cada sección lleva [secciones.bajo] (ver el modelo)

[concepto]
imagen = ""
narrativa = """
"""

[motivo]
descripcion = ""
ritmo = ""

[climax]
compas = 0
descripcion = ""

# [[secciones]] … (una tabla por sección, ver el modelo)
'''


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slug", help="identificador en minúsculas con guiones, p. ej. nocturno-en-re")
    parser.add_argument("--plantilla", required=True,
                        choices=sorted(p.stem for p in PLANTILLAS.glob("*.ly")))
    parser.add_argument("--titulo", required=True)
    parser.add_argument("--modo", default="colaborativo", choices=["colaborativo", "autonomo"])
    parser.add_argument("--fecha", default=dt.date.today().isoformat(), help="AAAA-MM-DD (por defecto, hoy)")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.slug):
        print("El slug debe ir en minúsculas, sin tildes, con guiones: nocturno-en-re")
        return 2
    carpeta = OBRAS / f"{args.fecha}-{args.slug}"
    if carpeta.exists():
        print(f"Ya existe {carpeta.relative_to(RAIZ).as_posix()}: no se toca nada.")
        return 1
    carpeta.mkdir(parents=True)

    for nombre in ("encargo.md", "investigacion.md", "tematico.md", "escucha.md"):
        texto = (ARTEFACTOS / nombre).read_text(encoding="utf-8").replace("{titulo provisional}", args.titulo)
        (carpeta / nombre).write_text(texto.replace("{titulo}", args.titulo), encoding="utf-8")

    ruta_plan = (carpeta / "plan.toml").relative_to(RAIZ).as_posix()
    (carpeta / "plan.toml").write_text(
        ESQUELETO_PLAN.format(titulo=args.titulo, slug=args.slug, plantilla=args.plantilla,
                              modo=args.modo, ruta=ruta_plan), encoding="utf-8")

    plantilla = (PLANTILLAS / f"{args.plantilla}.ly").read_text(encoding="utf-8")
    for destino, titulo in ((f"{args.slug}.ly", args.titulo), ("bocetos.ly", f"Bocetos: {args.titulo}")):
        texto = plantilla.replace('title = "Título"', f'title = "{titulo}"')
        texto = texto.replace('composer = "Compositor"', 'composer = "Claude (skill compositor)"')
        (carpeta / destino).write_text(texto, encoding="utf-8")

    print(f"Creada {carpeta.relative_to(RAIZ).as_posix()}/")
    for p in sorted(carpeta.iterdir()):
        print(f"  {p.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

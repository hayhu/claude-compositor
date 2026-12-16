"""Evaluación a ciegas (H6): monta un kit de escucha anónimo y, con las respuestas, revela.

    python herramientas/evaluacion_ciegas.py montar <nombre> linea-base/lb01.ly obras/x/x.ly ...
    python herramientas/evaluacion_ciegas.py montar <nombre> --autenticidad obras/x/x.ly repertorio/y.ly ...
    python herramientas/evaluacion_ciegas.py revelar <nombre>

montar
    Compila cada partitura con el mismo renderizado y copia su audio en
    salida/evaluacion-<nombre>/pieza-<letra>.mp3. Antes:
      - iguala el volumen percibido (loudnorm, -18 LUFS), para que no gane la que suena más fuerte;
      - quita los metadatos (el título delataría la pieza);
      - reparte las letras al azar.
    Escribe docs/evaluacion-<nombre>/cuestionario.md, que es la hoja de respuestas, y la clave
    en clave.b64: codificada para que no se lea sin querer; solo `revelar` la descodifica.
    Una partitura cuenta como «línea base» si está en linea-base/, como «real» (una obra del
    repertorio) si está en repertorio/ y, si no, como «skill».
    Con --autenticidad (H8: imitaciones frente a sus modelos), la pregunta de grupo pasa a ser
    «¿Auténtica o imitación?» (`real` / `imit`).

revelar
    Lee las respuestas de cuestionario.md, descubre qué pieza es cada letra y escribe
    resultados.md con la media de cada pieza y de cada grupo, y los aciertos al adivinar el grupo.
"""

from __future__ import annotations

import argparse
import base64
import json
import random
import re
import shutil
import statistics
import string
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from herramientas.compilar import compilar  # noqa: E402

PREGUNTAS = [
    ("engancha", "¿Te ha enganchado?"),
    ("tema", "¿Recuerdas el tema?"),
    ("emocion", "¿Te ha emocionado?"),
    ("duracion", "¿Se te ha hecho larga? (5 = nada larga)"),
    ("calidad", "¿Suena «a buena música»?"),
]
GRUPOS = {"lb": "línea base", "skill": "skill", "real": "real (repertorio)"}
# Respuesta de la columna de grupo → grupo. En modo autenticidad, «imit» es una obra de la skill.
RESPUESTAS = {"lb": "lb", "skill": "skill", "real": "real", "imit": "skill"}


def carpetas(nombre: str) -> tuple[Path, Path]:
    return RAIZ / "salida" / f"evaluacion-{nombre}", RAIZ / "docs" / f"evaluacion-{nombre}"


def grupo_de(ly: Path) -> str:
    partes = ly.resolve().relative_to(RAIZ).parts
    return "lb" if "linea-base" in partes else "real" if "repertorio" in partes else "skill"


TEXTO_GRUPO = {
    False: ("¿Línea base o skill?",
            "En «¿Línea base o skill?» escribe `lb` si crees que se\ncompuso sin la skill o `skill` "
            "si crees que se compuso con ella (o `?`)."),
    True: ("¿Auténtica o imitación?",
           "En «¿Auténtica o imitación?» escribe `real` si crees que es\nla obra auténtica de un "
           "compositor histórico (Bach, Vivaldi, Dvořák…), o `imit` si crees que\nes una obra nueva "
           "que ha compuesto Claude a su manera (o `?`). Hay de las dos clases, no necesariamente tantas de una como de otra."),
}


def cuestionario(letras: list[str], duraciones: dict[str, float], autenticidad: bool = False) -> str:
    col, instruccion = TEXTO_GRUPO[autenticidad]
    cab = "| Pieza | Duración | " + " | ".join(p for _, p in PREGUNTAS) + \
          f" | {col} | ¿La reconoces? |"
    sep = "|---|---|" + "---:|" * len(PREGUNTAS) + "---|---|"
    filas = [f"| {x} | {int(duraciones[x] // 60)}:{int(duraciones[x] % 60):02d} |"
             + "  |" * len(PREGUNTAS) + "  |  |" for x in letras]
    momentos = "\n".join(f"- **{x}**. Favorito: … · Más flojo: … · Comentario: …" for x in letras)
    return f"""# Escucha a ciegas

Escucha las piezas en `salida/{{carpeta}}/` (pieza-A.mp3, pieza-B.mp3…) en el orden que quieras.
Todas tienen el volumen igualado y se han renderizado igual.

Puntúa cada pregunta del 1 al 5. {instruccion} Si reconoces una
pieza que ya has oído, escribe `sí` en la última columna: no anula su nota, pero se tiene en
cuenta al leer el resultado.

Rellena esta tabla aquí mismo (o dímelas en el chat) y no abras `clave.b64`.

{cab}
{sep}
{chr(10).join(filas)}

## Momentos

{momentos}
"""


def montar(nombre: str, partituras: list[Path], autenticidad: bool = False) -> None:
    ffmpeg = shutil.which("ffmpeg") or sys.exit("Falta ffmpeg.")
    kit, docs = carpetas(nombre)
    if (docs / "clave.b64").exists():
        sys.exit(f"Ya hay un kit «{nombre}» montado: {docs}. Usa otro nombre.")
    kit.mkdir(parents=True, exist_ok=True)
    docs.mkdir(parents=True, exist_ok=True)
    letras = list(string.ascii_uppercase[:len(partituras)])
    orden = partituras[:]
    random.SystemRandom().shuffle(orden)
    clave, duraciones = {}, {}
    for letra, ly in zip(letras, orden):
        res = compilar(ly)
        if not res.ok or res.mp3 is None:
            sys.exit(f"No compila o no hay MP3: {ly}")
        destino = kit / f"pieza-{letra}.mp3"
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(res.mp3), "-map_metadata", "-1",
                        "-af", "loudnorm=I=-18:TP=-1.5:LRA=11", "-ar", "44100",
                        "-codec:a", "libmp3lame", "-q:a", "2", str(destino)], check=True)
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                              "csv=p=0", str(destino)], capture_output=True, text=True, check=True)
        duraciones[letra] = float(dur.stdout)
        clave[letra] = {"partitura": ly.resolve().relative_to(RAIZ).as_posix(), "grupo": grupo_de(ly)}
    from herramientas.soundfonts import pila_sonido, texto_creditos     # atribución de los SoundFonts
    (kit / "CREDITOS-SONIDO.txt").write_text(texto_creditos(pila_sonido()), encoding="utf-8")
    (docs / "clave.b64").write_text(
        base64.b64encode(json.dumps(clave, ensure_ascii=False).encode()).decode() + "\n", encoding="utf-8")
    texto = cuestionario(letras, duraciones, autenticidad).replace("{carpeta}", kit.name)
    (docs / "cuestionario.md").write_text(texto, encoding="utf-8")
    print(f"Kit: {kit} ({len(letras)} piezas)\nCuestionario: {docs / 'cuestionario.md'}")


def leer_respuestas(texto: str, letras: set[str]) -> dict[str, dict]:
    respuestas = {}
    for linea in texto.splitlines():
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 2 + len(PREGUNTAS) or celdas[0] not in letras:
            continue
        notas = {}
        for (clave, _), celda in zip(PREGUNTAS, celdas[2:2 + len(PREGUNTAS)]):
            m = re.fullmatch(r"([1-5](?:[.,]5)?)", celda)
            if m:
                notas[clave] = float(m.group(1).replace(",", "."))
        resto = celdas[2 + len(PREGUNTAS):] + ["", ""]
        respuestas[celdas[0]] = {"notas": notas, "adivina": resto[0].lower(),
                                 "reconoce": resto[1].lower().startswith("s")}
    return respuestas


def revelar(nombre: str) -> None:
    _, docs = carpetas(nombre)
    clave = json.loads(base64.b64decode((docs / "clave.b64").read_text(encoding="utf-8")))
    resp = leer_respuestas((docs / "cuestionario.md").read_text(encoding="utf-8"), set(clave))
    sin = [x for x in clave if not resp.get(x, {}).get("notas")]
    if sin:
        sys.exit(f"Faltan las notas de: {', '.join(sin)}")
    filas, por_grupo, aciertos, intentos = [], {g: [] for g in GRUPOS}, 0, 0
    for x in sorted(clave):
        k, r = clave[x], resp[x]
        media = statistics.mean(r["notas"].values())
        por_grupo[k["grupo"]].append(media)
        if r["adivina"] in RESPUESTAS:
            intentos += 1
            aciertos += RESPUESTAS[r["adivina"]] == k["grupo"]
        notas = " | ".join(f"{r['notas'].get(c, '—'):g}" if c in r["notas"] else "—" for c, _ in PREGUNTAS)
        filas.append(f"| {x} | `{k['partitura']}` | {GRUPOS[k['grupo']]} | {notas} | **{media:.2f}** | "
                     f"{r['adivina'] or '—'} | {'sí' if r['reconoce'] else ''} |")
    cab = "| Pieza | Partitura | Grupo | " + " | ".join(c for c, _ in PREGUNTAS) + \
          " | Media | Adivinó | Reconocida |"
    sep = "|---|---|---|" + "---:|" * (len(PREGUNTAS) + 1) + "---|---|"
    grupos = "\n".join(f"- **{GRUPOS[g]}**: {statistics.mean(v):.2f} ({len(v)} piezas)"
                       for g, v in por_grupo.items() if v)
    otro = "lb" if por_grupo["lb"] else "real"
    diferencia = (statistics.mean(por_grupo["skill"]) - statistics.mean(por_grupo[otro])
                  if por_grupo["skill"] and por_grupo[otro] else None)
    texto = f"""# Resultados de la escucha a ciegas «{nombre}»

{cab}
{sep}
{chr(10).join(filas)}

## Por grupo

{grupos}
""" + (f"\nDiferencia skill − {GRUPOS[otro]}: **{diferencia:+.2f}** puntos.\n" if diferencia is not None else "") + \
        f"\nGrupo adivinado: {aciertos} de {intentos} intentos.\n"
    (docs / "resultados.md").write_text(texto, encoding="utf-8")
    print(texto)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    m = sub.add_parser("montar")
    m.add_argument("nombre")
    m.add_argument("partituras", nargs="+", type=Path)
    m.add_argument("--autenticidad", action="store_true",
                   help="preguntar «¿auténtica o imitación?» en vez de «¿línea base o skill?»")
    r = sub.add_parser("revelar")
    r.add_argument("nombre")
    a = ap.parse_args(argv)
    if a.orden == "montar":
        montar(a.nombre, a.partituras, a.autenticidad)
    else:
        revelar(a.nombre)
    return 0


if __name__ == "__main__":
    sys.exit(main())

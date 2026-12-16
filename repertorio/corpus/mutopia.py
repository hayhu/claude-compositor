"""Tubería del corpus ampliado: catálogo, descarga y revisión de seguridad de fuentes de Mutopia.

Las páginas y los ficheros descargados son datos no fiables: este script se ejecuta con `-I` y
nunca ejecuta nada de lo descargado (solo lo lee como texto).

    python -I repertorio/corpus/mutopia.py catalogo [Compositor ...]   # → repertorio/fuentes/_catalogo-mutopia.json
    python -I repertorio/corpus/mutopia.py buscar <regex> [--for <regex>] [--compositor X]
    python -I repertorio/corpus/mutopia.py descargar <id-mutopia> <carpeta>
    python -I repertorio/corpus/mutopia.py revisar <carpeta> [...]     # busca Scheme peligroso

`descargar` crea `repertorio/fuentes/<carpeta>/` (nueva), baja el `.ly` o el `-lys.zip` (y lo
descomprime sin rutas absolutas ni `..`) y el `.rdf` de la obra, y anota la licencia. Solo acepta
licencias de dominio público, CC0, CC BY y CC BY-SA; nunca NC ni ND.
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = RAIZ / "repertorio" / "fuentes"
CATALOGO = FUENTES / "_catalogo-mutopia.json"
BASE = "https://www.mutopiaproject.org"

COMPOSITORES = [
    "BeethovenLv", "MozartWA", "SchubertF", "SchumannR", "Mendelssohn-BartholdyF", "BrahmsJ", "DvorakA",
    "GriegE", "FaureG", "ElgarE", "Saint-SaensC", "ChopinFF", "TchaikovskyPI", "HaydnFJ", "HandelGF",
    "CorelliA", "VivaldiA", "BachJS", "BruchM", "TelemannGP", "ScarlattiD", "FieldJ",
]

# Peligros en el Scheme de una fuente (descartar la obra si aparece alguno).
PELIGROS = [
    r"\(\s*system\b", r"ly:system", r"open-file", r"open-output", r"open-input", r"delete-file",
    r"getenv", r"\(\s*load\b", r"primitive-load", r"eval-string", r"\(\s*eval\b", r"ly:parser-include-string",
    r"set-current-output-port", r"chdir", r"rename-file", r"mkdir", r"\bpopen\b", r"open-pipe",
    r"\(\s*exit\b", r"ly:gulp-file", r"read-line", r"ly:get-option",
]


def licencia_valida(texto: str) -> bool:
    t = texto.lower()
    if "noncommercial" in t or "non-commercial" in t or "noderiv" in t or "no deriv" in t:
        return False
    return ("public domain" in t or "cc0" in t or "creative commons attribution" in t)


def bajar(url: str, destino: Path | None = None) -> bytes:
    if not url.startswith(BASE + "/"):
        raise ValueError(f"solo Mutopia: {url}")
    cmd = ["curl", "-s", "-f", "-L", "--max-time", "120", "--proto", "=https", url]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl {r.returncode}: {url}")
    if destino:
        destino.write_bytes(r.stdout)
    time.sleep(0.3)                       # sin prisa: es un servidor de voluntarios
    return r.stdout


def _texto(celda: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", celda)).replace("\xa0", " ").strip()


def leer_tabla(pagina: str) -> list[dict]:
    obras = []
    for bloque in re.findall(r'<table class="table-bordered result-table">(.*?)</table>', pagina, re.S):
        celdas = re.findall(r"<td>(.*?)</td>", bloque, re.S)
        if len(celdas) < 12:
            continue
        m = re.search(r"piece-info\.cgi\?id=(\d+)", bloque)
        ly = re.search(r'href="(https://www\.mutopiaproject\.org/ftp/[^"]+?(?:-lys\.zip|\.ly))"', bloque)
        ftp = re.search(r'href="(https://www\.mutopiaproject\.org/ftp/[^"]+/)"', bloque)
        obras.append({
            "id": int(m.group(1)) if m else None,
            "titulo": _texto(celdas[0]), "compositor": _texto(celdas[1]).removeprefix("by "),
            "opus": _texto(celdas[2]), "letra": _texto(celdas[3]),
            "para": _texto(celdas[4]).removeprefix("for "), "fecha": _texto(celdas[5]),
            "estilo": _texto(celdas[6]), "arreglista": _texto(celdas[7]),
            "fuente": _texto(celdas[8]), "licencia": _texto(celdas[9]),
            "ly": ly.group(1) if ly else None, "ftp": ftp.group(1) if ftp else None,
        })
    return obras


def catalogo(compositores: list[str]) -> None:
    """Cada argumento es una clave de compositor de Mutopia (BeethovenLv) o `Instrument=Cello`."""
    datos = json.loads(CATALOGO.read_text(encoding="utf-8")) if CATALOGO.exists() else {}
    for c in compositores:
        obras, inicio = [], 0
        consulta = c if "=" in c else f"Composer={c}"
        while True:
            url = f"{BASE}/cgibin/make-table.cgi?startat={inicio}&{consulta}"
            nuevas = leer_tabla(bajar(url).decode("utf-8", errors="replace"))
            obras += nuevas
            if len(nuevas) < 10:
                break
            inicio += 10
        datos[c] = obras
        print(f"{c}: {len(obras)} obras", flush=True)
    FUENTES.mkdir(parents=True, exist_ok=True)
    CATALOGO.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")


def todas() -> list[dict]:
    datos = json.loads(CATALOGO.read_text(encoding="utf-8"))
    vistas, salida = set(), []
    for c, obras in datos.items():
        for o in obras:
            if o["id"] in vistas:
                continue
            vistas.add(o["id"])
            clave = c if "=" not in c else (o["ly"] or "/ftp/?/").split("/ftp/")[1].split("/")[0]
            salida.append(o | {"clave": clave})
    return salida


def buscar(args: list[str]) -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("patron", nargs="?", default=".")
    ap.add_argument("--para")
    ap.add_argument("--compositor")
    a = ap.parse_args(args)
    for o in todas():
        if a.compositor and a.compositor != o["clave"]:
            continue
        if a.para and not re.search(a.para, o["para"], re.I):
            continue
        if not re.search(a.patron, f"{o['titulo']} {o['opus']}", re.I):
            continue
        lic = "ok" if licencia_valida(o["licencia"]) else "NO"
        print(f"{o['id']:5} [{lic}] {o['clave']}: {o['titulo']} | {o['opus']} | {o['para']} | {o['licencia']}")


def _extraer_zip(zipf: Path, dest: Path) -> None:
    with zipfile.ZipFile(zipf) as z:
        for info in z.infolist():
            nombre = info.filename.replace("\\", "/")
            if nombre.startswith("/") or ".." in nombre.split("/") or ":" in nombre:
                raise ValueError(f"ruta peligrosa en el zip: {nombre}")
            if not re.search(r"\.(ly|ily|lyi)$", nombre, re.I) and not nombre.endswith("/"):
                continue                  # solo fuentes de LilyPond
            destino = dest / nombre
            destino.parent.mkdir(parents=True, exist_ok=True)
            if not nombre.endswith("/"):
                destino.write_bytes(z.read(info))


def descargar(ident: int, carpeta: str) -> None:
    o = next((x for x in todas() if x["id"] == ident), None)
    if o is None:
        sys.exit(f"no está en el catálogo: {ident}")
    if not licencia_valida(o["licencia"]):
        sys.exit(f"licencia no válida ({o['licencia']}): {o['titulo']}")
    dest = FUENTES / carpeta
    if dest.exists():
        sys.exit(f"ya existe {dest}")
    dest.mkdir(parents=True)
    nombre = o["ly"].rsplit("/", 1)[1]
    bajar(o["ly"], dest / nombre)
    if nombre.endswith(".zip"):
        _extraer_zip(dest / nombre, dest / nombre.removesuffix(".zip"))
    base = o["ly"].rsplit("/", 1)[0]
    rdf = nombre.removesuffix("-lys.zip").removesuffix(".ly") + ".rdf"
    try:
        bajar(f"{base}/{rdf}", dest / rdf)
    except RuntimeError:
        pass
    (dest / "_mutopia.json").write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{carpeta}: {o['titulo']} ({o['licencia']})")


def revisar(carpeta: str) -> list[str]:
    hallazgos = []
    for f in sorted((FUENTES / carpeta).rglob("*")):
        if f.suffix.lower() not in (".ly", ".ily", ".lyi"):
            continue
        t = f.read_text(encoding="utf-8", errors="replace")
        for p in PELIGROS:
            for m in re.finditer(p, t):
                linea = t.count("\n", 0, m.start()) + 1
                hallazgos.append(f"{f.relative_to(FUENTES)}:{linea}: {m.group(0)}")
        raiz = (FUENTES / carpeta).resolve()
        for m in re.finditer(r'\\include\s+"([^"]*)"', t):
            ruta = m.group(1)
            linea = t.count("\n", 0, m.start()) + 1
            absoluta = re.match(r"([A-Za-z]:|/|\\)", ruta) is not None
            # Un "../defs.ily" que no sale de la carpeta de la obra es inofensivo (y busca primero
            # junto al fichero); uno que sale, o una ruta absoluta, no.
            if absoluta or (".." in ruta and not (f.parent / ruta).resolve().is_relative_to(raiz)):
                hallazgos.append(f"{f.relative_to(FUENTES)}:{linea}: include de ruta absoluta o fuera de la carpeta: {ruta}")
        for m in re.finditer(r"#\(define[^\n]*", t):
            linea = t.count("\n", 0, m.start()) + 1
            hallazgos.append(f"{f.relative_to(FUENTES)}:{linea}: (define, revisar a mano) {m.group(0)[:80]}")
    return hallazgos


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not argv:
        print(__doc__)
        return 1
    orden, resto = argv[0], argv[1:]
    if orden == "catalogo":
        catalogo(resto or COMPOSITORES)
    elif orden == "buscar":
        buscar(resto)
    elif orden == "descargar":
        descargar(int(resto[0]), resto[1])
    elif orden == "revisar":
        for c in resto:
            h = revisar(c)
            print(f"{c}: {'limpia' if not h else str(len(h)) + ' hallazgos'}")
            for x in h:
                print("   " + x)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

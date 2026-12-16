"""Genera docs/CREDITOS-PARTITURAS.md: las ediciones de terceros que usa el repositorio y su licencia.

Lee los identificadores de Mutopia citados en el repositorio (campos `mutopia = N` y enlaces
`piece-info.cgi?id=N`) y los cruza con el catálogo y las cabeceras de las fuentes locales
(`repertorio/fuentes/`, sin versionar: se descargan con los scripts de `repertorio/corpus/`).

    python -I repertorio/corpus/creditos.py
"""
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = RAIZ / "repertorio" / "fuentes"
SALIDA = RAIZ / "docs" / "CREDITOS-PARTITURAS.md"


def ids_citados() -> set[int]:
    txt = subprocess.run(["git", "-C", str(RAIZ), "grep", "-hoE",
                          r"mutopia *= *[0-9]+|piece-info\.cgi\?id=[0-9]+"],
                         capture_output=True, text=True, encoding="utf-8").stdout
    return {int(m) for m in re.findall(r"([0-9]+)\s*$", txt, flags=re.M)}


def catalogo() -> dict[int, dict]:
    d = json.loads((FUENTES / "_catalogo-mutopia.json").read_text(encoding="utf-8"))
    return {p["id"]: p for lista in d.values() for p in lista}


def cabeceras() -> dict[int, dict]:
    """id de Mutopia -> {licencia, tipografo} leídos de las cabeceras .ly locales."""
    out: dict[int, dict] = {}
    for ly in [*FUENTES.rglob("*.ly"), *FUENTES.rglob("*.ily")]:
        try:
            t = ly.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        m = re.search(r'Mutopia-[0-9/]+-([0-9]+)', t)
        if not m:
            continue
        info = out.setdefault(int(m.group(1)), {})
        for campo, clave in (("maintainer", "tipografo"), ("license", "licencia")):
            c = re.search(campo + r'\s*=\s*"([^"]*)"', t)
            if c and c.group(1).strip():
                info.setdefault(clave, c.group(1).strip())
    for js in FUENTES.rglob("_mutopia.json"):
        try:
            p = json.loads(js.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for q in (p if isinstance(p, list) else [p]):
            if isinstance(q, dict) and isinstance(q.get("id"), int):
                info = out.setdefault(q["id"], {})
                if q.get("licencia"):
                    info.setdefault("licencia", q["licencia"])
    return out


def corto(lic: str) -> str:
    lic = lic.strip()
    if re.search(r"public domain|dominio", lic, re.I):
        return "Dominio público"
    m = re.search(r"Attribution(-ShareAlike)?\s*([0-9.]+)?", lic)
    if m:
        return ("CC BY-SA " if m.group(1) else "CC BY ") + (m.group(2) or "")
    return lic


def main() -> None:
    cat, cab = catalogo(), cabeceras()
    grupos: dict[str, list[str]] = defaultdict(list)
    sin_datos = []
    for i in sorted(ids_citados() | set(cab)):
        p, h = cat.get(i, {}), cab.get(i, {})
        lic = corto(h.get("licencia") or p.get("licencia") or "")
        if not lic:
            sin_datos.append(i)
            continue
        if lic == "Dominio público":
            grupos[lic].append(str(i))
            continue
        tit = p.get("titulo", "(título no disponible)")
        comp = re.sub(r"\s*\(.*\)$", "", p.get("compositor", ""))
        tip = h.get("tipografo", "")
        enlace = f"https://www.mutopiaproject.org/cgibin/piece-info.cgi?id={i}"
        grupos[lic].append(f"| {comp} | {tit} | {tip} | [Mutopia {i}]({enlace}) |")

    lineas = [
        "# Créditos de las partituras de terceros",
        "",
        "El repositorio no incluye las ediciones completas de las obras del corpus: los ficheros de",
        "`repertorio/corpus/` son envoltorios que leen las fuentes descargadas en `repertorio/fuentes/`",
        "(sin versionar). Sí incluye **extractos** (temas, fragmentos en texto o LilyPond para los kits de",
        "los jueces) y **datos derivados** (rasgos y eventos) de esas ediciones.",
        "",
        "Todas las obras son de dominio público. Las **ediciones digitales** son del",
        "[Mutopia Project](https://www.mutopiaproject.org) y conservan su licencia: los extractos de",
        "ediciones CC BY-SA siguen bajo CC BY-SA, y los de CC BY piden la atribución que sigue. Cambios",
        "hechos: extracto, transcripción al formato del proyecto (LilyPond con `\\fixed`) o a texto.",
        "",
        "Otras fuentes:",
        "",
        "- [OpenScore Lieder Corpus](https://github.com/OpenScore/Lieder), CC0 (sin obligación; gracias).",
        "- Transcripciones propias de escaneos de dominio público de [IMSLP](https://imslp.org)",
        "  (Fauré, *Sicilienne* y *Berceuse*; Vivaldi/Nachéz, *Largo*).",
        "- «Oda a la alegría» (tema), contrastada con Wikipedia, «Ode to Joy», CC BY-SA 4.0.",
        "- Sonido: ver [creditos-sonido.md](creditos-sonido.md).",
        "",
        "Generado con `python -I repertorio/corpus/creditos.py`.",
        "",
    ]
    for lic in sorted(k for k in grupos if k != "Dominio público"):
        lineas += [f"## {lic}", "", "| Compositor | Obra | Tipografía | Fuente |", "|---|---|---|---|"]
        lineas += grupos[lic] + [""]
    if grupos.get("Dominio público"):
        lineas += ["## Dominio público", "",
                   f"{len(grupos['Dominio público'])} ediciones de Mutopia en dominio público (ids: "
                   + ", ".join(grupos["Dominio público"]) + ").", ""]
    if sin_datos:
        lineas += ["## Sin datos de licencia en local", "",
                   "Ids de Mutopia citados cuya licencia no está en el catálogo local: "
                   + ", ".join(map(str, sin_datos)) + ". Consultar su ficha en Mutopia.", ""]
    SALIDA.write_text("\n".join(lineas), encoding="utf-8")
    print(SALIDA, {k: len(v) for k, v in grupos.items()}, "sin datos:", len(sin_datos))


if __name__ == "__main__":
    main()

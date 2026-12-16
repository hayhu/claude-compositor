# -*- coding: utf-8 -*-
"""Kit de escucha a ciegas por pares de audios (sonido: la misma música con dos cadenas distintas).

    python herramientas/kit_pares.py montar <nombre> --pregunta "¿Cuál suena más a cuerda de verdad?" \\
        --par "nocturno-1|A.mp3|B.mp3" --par "vals-1|A.mp3|B.mp3" ... [--nombre-a X --nombre-b Y] [--semilla N]
    (cada par puede llevar sus propias cadenas: --par "nocturno-1|A.mp3|B.mp3|afinado|saint-saens")
    python herramientas/kit_pares.py revelar <nombre>

`montar`:
- copia cada par a `salida/kit-<nombre>/par-NN-1.mp3` y `par-NN-2.mp3`, con el orden al azar dentro de cada par
  (la cadena «A» de la orden no es siempre la 1) y los pares barajados;
- quita los metadatos e iguala la sonoridad (−18 LUFS, loudnorm de dos pasadas), para que no gane la que suena
  más fuerte;
- escribe `cuestionario.md` (la hoja de respuestas) y `clave.b64` (codificada para no leerla sin querer).

`revelar` lee el cuestionario y cuenta, por cadena (y por enfrentamiento, si los pares tienen cadenas propias), cuántos pares gana, con la confianza media; y lo escribe en
`resultados.md`. Las respuestas se anotan también en el registro común de juicios (`evaluacion/juicios.jsonl`)
con juez «usuario» y pregunta «sonido».
"""
from __future__ import annotations

import argparse
import base64
import json
import random
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _carpeta(nombre: str) -> Path:
    return RAIZ / "salida" / f"kit-{nombre}"


def _igualar(ffmpeg: str, origen: Path, destino: Path) -> None:
    r = subprocess.run([ffmpeg, "-hide_banner", "-i", str(origen), "-af", "loudnorm=I=-18:TP=-1.5:LRA=20:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    filtro = (f"loudnorm=I=-18:TP=-1.5:LRA=20:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(origen), "-map_metadata", "-1", "-af", filtro,
                    "-ar", "48000", "-codec:a", "libmp3lame", "-q:a", "2", str(destino)], check=True)


def _id(kit: str, cadena: str, etiqueta: str) -> str:
    """Id de pieza del registro: <kit>@<cadena>:<fragmento> (p. ej. cuerda@swam:nocturno-1)."""
    limpio = lambda s: re.sub(r"[^a-z0-9.-]+", "-", s.lower()).strip("-")  # noqa: E731
    return f"{limpio(kit)}@{limpio(cadena)}:{limpio(etiqueta)}"


def montar(a) -> int:
    ffmpeg = shutil.which("ffmpeg")
    car = _carpeta(a.nombre)
    if car.exists() and any(car.iterdir()):
        sys.exit(f"{car} ya existe: bórrala o usa otro nombre")
    car.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(a.semilla)
    pares = []
    for p in a.par:
        campos = p.split("|") if "|" in p else p.split(":", 2)
        etiqueta, x, y = campos[:3]
        cad = {"A": campos[3], "B": campos[4]} if len(campos) == 5 else dict(a.cadenas)
        pares.append((etiqueta, Path(x), Path(y), cad))
    rnd.shuffle(pares)
    clave = {"pregunta": a.pregunta, "cadenas": a.cadenas, "pares": {}}
    for k, (etiqueta, x, y, cad) in enumerate(pares, 1):
        orden = [("A", x), ("B", y)]
        rnd.shuffle(orden)
        for j, (cadena, ruta) in enumerate(orden, 1):
            _igualar(ffmpeg, ruta, car / f"par-{k:02d}-{j}.mp3")
        clave["pares"][f"{k:02d}"] = {"etiqueta": etiqueta, "1": orden[0][0], "2": orden[1][0],
                                      "rutas": {c: str(r) for c, r in orden}, "cadenas": cad}
    (car / "clave.b64").write_text(base64.b64encode(json.dumps(clave, ensure_ascii=False).encode("utf-8")).decode(),
                                   encoding="ascii")
    lineas = [f"# Escucha a ciegas: {a.nombre}", "",
              f"**Pregunta:** {a.pregunta}", "",
              "En cada par suena la misma música dos veces; solo cambia el sonido. Escucha `par-NN-1.mp3` y "
              "`par-NN-2.mp3` (en `salida/kit-" + a.nombre + "/`), en el orden que quieras y las veces que quieras. "
              "Escribe 1 o 2 en «Mejor», la seguridad de 1 (a ojo) a 5 (sin duda) y, si quieres, un comentario.", ""]
    for k in clave["pares"]:
        lineas += [f"## Par {k}", "", "- Mejor: ", "- Seguridad (1–5): ", "- Comentario: ", ""]
    (car / "cuestionario.md").write_text("\n".join(lineas), encoding="utf-8")
    print(f"Kit en {car}: {len(pares)} pares; cuestionario: {car / 'cuestionario.md'}")
    return 0


def revelar(a) -> int:
    car = _carpeta(a.nombre)
    clave = json.loads(base64.b64decode((car / "clave.b64").read_text(encoding="ascii")).decode("utf-8"))
    texto = (car / "cuestionario.md").read_text(encoding="utf-8")
    bloques = re.split(r"^## Par (\d+)\s*$", texto, flags=re.M)
    resp = {}
    for i in range(1, len(bloques), 2):
        b = bloques[i + 1]
        m = re.search(r"Mejor:\s*([12])", b)
        c = re.search(r"Seguridad[^:]*:\s*([1-5])", b)
        com = re.search(r"Comentario:\s*(.*)", b)
        resp[bloques[i].zfill(2)] = (m.group(1) if m else None, int(c.group(1)) if c else None,
                                     com.group(1).strip() if com else "")
    gana: dict[str, list[int]] = {}       # cadena → seguridades de los pares que gana
    juega: dict[str, int] = {}            # cadena → pares decididos en que aparece
    enfrent: dict[tuple[str, str], list[int]] = {}   # (A, B) → [gana A, gana B]
    filas = ["| Par | Fragmento | Enfrentamiento | Elegida | Seguridad | Comentario |", "|---|---|---|---|---:|---|"]
    juicios = []
    for k, info in clave["pares"].items():
        cads = info.get("cadenas", clave["cadenas"])
        m, c, com = resp.get(k, (None, None, ""))
        cadena = info.get(m) if m else None
        e = enfrent.setdefault((cads["A"], cads["B"]), [0, 0])
        if cadena:
            gana.setdefault(cads[cadena], []).append(c or 0)
            for x in cads.values():
                juega[x] = juega.get(x, 0) + 1
            e[0 if cadena == "A" else 1] += 1
        nombre = cads[cadena] if cadena else "—"
        filas.append(f"| {k} | {info['etiqueta']} | {cads['A']} – {cads['B']} | {nombre} | {c or '—'} | {com} |")
        if cadena:
            juicios.append((k, info, cadena, c, com))
    res = [f"# Resultados: {a.nombre}", "", f"Pregunta: {clave['pregunta']}", ""]
    for cad in sorted(juega, key=lambda x: -len(gana.get(x, []))):
        v = gana.get(cad, [])
        conf = [c for c in v if c]
        res.append(f"- **{cad}**: gana {len(v)} de {juega[cad]} pares"
                   + (f" (seguridad media {sum(conf) / len(conf):.1f})" if conf else ""))
    if len(enfrent) > 1:
        res += ["", "Por enfrentamiento:"]
        res += [f"- {x} {ga} – {gb} {y}" for (x, y), (ga, gb) in enfrent.items()]
    iguales = [k for k in clave["pares"] if resp.get(k, (None,))[0] is None]
    if iguales:
        res.append(f"- sin elegir («iguales» o en blanco): {len(iguales)} par(es)")
    res += ["", *filas, ""]
    (car / "resultados.md").write_text("\n".join(res), encoding="utf-8")
    print("\n".join(res))
    if juicios and not a.sin_registro:
        sys.path.insert(0, str(RAIZ))
        from herramientas import juicios as J
        todos = J.leer() if J.FICHERO.exists() else []
        ids = {j["id"] for j in todos}
        for k, info, cadena, c, com in juicios:
            cads = info.get("cadenas", clave["cadenas"])
            ida = _id(a.nombre, cads["A"], info["etiqueta"])
            idb = _id(a.nombre, cads["B"], info["etiqueta"])
            prim = info["1"]
            pa, pb = (ida, idb) if prim == "A" else (idb, ida)
            j = J.Juicio(id=f"kit-{a.nombre}#par-{k}", fecha=date.today().isoformat(), juez="usuario", familia="humano",
                         modelo=None, pregunta="sonido", nivel="pasaje", kit=f"kit-{a.nombre}", orden=1, a=pa, b=pb,
                         ganador=ida if cadena == "A" else idb, confianza=c, reconoce=None, valido=True,
                         motivo="", fuente=str((car / "cuestionario.md").relative_to(RAIZ).as_posix()), origen="directo")
            if j.id not in ids:
                todos.append(json.loads(j.linea()))
        J.escribir(todos)
        print(f"{len(juicios)} juicios anotados en {J.FICHERO.relative_to(RAIZ)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    m = sub.add_parser("montar")
    m.add_argument("nombre")
    m.add_argument("--pregunta", required=True)
    m.add_argument("--par", action="append", required=True, help="etiqueta|audio-A|audio-B[|cadena-A|cadena-B]")
    m.add_argument("--nombre-a", default="A")
    m.add_argument("--nombre-b", default="B")
    m.add_argument("--semilla", type=int)
    r = sub.add_parser("revelar")
    r.add_argument("nombre")
    r.add_argument("--sin-registro", action="store_true")
    a = ap.parse_args(argv)
    if a.orden == "montar":
        a.cadenas = {"A": a.nombre_a, "B": a.nombre_b}
        return montar(a)
    return revelar(a)


if __name__ == "__main__":
    sys.exit(main())

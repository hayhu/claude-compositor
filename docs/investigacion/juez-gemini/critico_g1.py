# -*- coding: utf-8 -*-
"""Crítico G1 (Gemini por agy) para el bucle de composición: el borrador frente a una obra real del corpus.

    python docs/investigacion/juez-gemini/critico_g1.py <borrador.ly> --encargo lento-chelo \
        --contra repertorio/corpus/mendelssohn-op19-6.ly --tonalidad-contra "sol menor" [--compases 1-40] \
        --salida examen/obras/m26/lento-chelo/critica-g1-1.md

- La obra de contraste no puede estar en `examen/referencias.toml` (ni lista, ni reserva, ni retirada): se
  comprueba por la ruta del .ly y se para si coincide.
- A y B al azar (semilla: nombre de la salida). Carpeta neutra `tools/kit-gemini/critico/<hash>/` con solo A.md y
  B.md (texto del examen: `examen.texto_neutro`, transportado a la tonalidad del encargo); `agy -p` en sesión nueva.
- La salida dice qué pieza es el borrador y copia la respuesta de G1. La respuesta en bruto queda también en
  `docs/investigacion/juez-gemini/critico/` y el veredicto en `critico/registro.jsonl` (no cuenta en el examen).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
import time
import tomllib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(AQUI))
from herramientas import examen as E  # noqa: E402
from herramientas import juicios as J  # noqa: E402
import g1  # noqa: E402

PROMPT = AQUI / "prompt-critico.md"
KITS = RAIZ / "tools" / "kit-gemini" / "critico"
CRITICAS = AQUI / "critico"


def en_examen(ly: Path) -> bool:
    refs = tomllib.loads((RAIZ / "examen" / "referencias.toml").read_text(encoding="utf-8"))["referencia"]
    nombre = ly.resolve().name
    return any(r.get("ly") and Path(r["ly"]).name == nombre for r in refs)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("borrador")
    ap.add_argument("--encargo", required=True)
    ap.add_argument("--contra", required=True, help="obra real del corpus (fuera del examen)")
    ap.add_argument("--tonalidad-contra", required=True)
    ap.add_argument("--compases", default=None, help="tramos de la obra de contraste, p. ej. 1-40")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--segundos", type=int, default=1200)
    a = ap.parse_args(argv)

    borrador, contra, salida = (RAIZ / a.borrador).resolve(), (RAIZ / a.contra).resolve(), (RAIZ / a.salida)
    if en_examen(contra) or "examen" in contra.parts:
        print("ALTO: la obra de contraste está en el examen; elige otra del corpus.", file=sys.stderr)
        return 2
    ex = E.Examen()
    enc = ex.encargos[a.encargo]
    t_borr = E.texto_neutro(E.texto_de_partitura(borrador), None, enc["tonalidad"], enc["tonalidad"])
    t_contra = E.texto_neutro(E.texto_de_partitura(contra), a.compases, a.tonalidad_contra, enc["tonalidad"])

    rnd = random.Random(salida.name + borrador.as_posix())
    letra = rnd.choice("AB")
    otra = "B" if letra == "A" else "A"
    clave = hashlib.sha1(f"{borrador}|{contra}|{salida}".encode()).hexdigest()[:8]
    d = KITS / clave
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{letra}.md").write_text(t_borr, encoding="utf-8")
    (d / f"{otra}.md").write_text(t_contra, encoding="utf-8")

    prompt = PROMPT.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip().replace("{encargo}", enc["juez"])
    r = {"mejor": None}
    if not g1.AGY.exists():
        print("G1 no disponible: falta", g1.AGY.relative_to(g1.RAIZ), "(se pasa al crítico de respaldo)", file=sys.stderr)
        return 3
    for intento in range(2):
        sal, err, rc, s = g1.lanzar(d, prompt, a.segundos)
        if re.search(r"quota|RESOURCE_EXHAUSTED", sal + err, re.I):
            print("CUOTA:", (sal + err).strip()[-300:], file=sys.stderr)
            return 3
        r = J.leer_respuesta(sal)
        print(f"G1 {rc} {s} s: mejor={r['mejor']} confianza={r['confianza']}", flush=True)
        if r["mejor"]:
            break
    if not r["mejor"]:
        print("G1 no dio veredicto; respuesta en", d / "salida.txt", file=sys.stderr)
        return 4

    CRITICAS.mkdir(exist_ok=True)
    crudo = CRITICAS / f"{salida.parent.parent.name}-{salida.parent.name}-{salida.stem}.md"
    crudo.write_text(sal, encoding="utf-8")
    gana = "el borrador" if r["mejor"] == letra else "la obra real"
    cabecera = (f"# Crítica G1 (Gemini, a ciegas): {salida.stem}\n\n"
                f"- **Tu borrador es la pieza {letra}.** La pieza {otra} es una obra real del corpus "
                f"(transportada a {enc['tonalidad']}); no está en el examen.\n"
                f"- Veredicto de G1: mejor {r['mejor']} ({gana}), confianza {r['confianza']}.\n"
                f"- Lee la sección «Pieza {letra}»: son tus pasajes flojos y lo que conservar. Los compases citados "
                f"son los de tu .ly (c. 1 = el primero).\n"
                f"- Juzga cada punto leyendo tu partitura: G1 también se equivoca (cita mal compases o notas).\n\n"
                f"---\n\n")
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(cabecera + sal.strip() + "\n", encoding="utf-8")
    with open(CRITICAS / "registro.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"fecha": time.strftime("%Y-%m-%d %H:%M"), "borrador": borrador.relative_to(RAIZ).as_posix(),
                            "contra": contra.relative_to(RAIZ).as_posix(), "borrador_es": letra,
                            "mejor": r["mejor"], "confianza": r["confianza"], "gana": gana,
                            "segundos": s}, ensure_ascii=False) + "\n")
    print("Crítica en", salida.relative_to(RAIZ).as_posix(), "| gana", gana)
    return 0


if __name__ == "__main__":
    sys.exit(main())

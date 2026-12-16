"""Prueba del falsificador (H8): ¿distingue un crítico, a ciegas, al maestro de la imitación?

Cada par enfrenta la obra propia con una pieza auténtica del corpus. Para que la prueba mida la
composición y no la presentación, de las dos piezas se da SOLO el armazón de una sonata con continuo:
la melodía (la nota más aguda de sus pentagramas) y el bajo (la más grave), compás a compás, con los
compases renumerados desde 1, sin título, sin instrumentos, sin tempo y sin dinámicas. El orden A/B
se sortea y la clave se guarda en base64 (para no verla sin querer).

    python herramientas/falsificador.py montar <nombre> --obra obras/.../x.ly --melodia cello \
        --bajo piano-izq --tonalidad "re mayor" --contra bach-brandenburgo1-adagio:1-20 vivaldi-rv519-largo ...
    python herramientas/falsificador.py revelar <nombre>      # lee salida/falsificador/<nombre>/respuestas.json

respuestas.json: {"par-1": {"autentico": "A", "confianza": 70, "reconocida": false}, ...}
Criterio de éxito (docs/h8-componer-desde-modelos.md): acierto ≤ 60 % en ≥ 5 pares no reconocidos.

En cada par, la obra propia se transporta a la tonalidad de la pieza auténtica (o a su relativa, si
el modo no coincide), a menos de media octava. Así la tonalidad no delata a la imitación: los jueces
son subagentes y cargan CLAUDE.md, que nombra las obras propias con su tonalidad. Con
--sin-transportar se conserva la tonalidad original.
"""
from __future__ import annotations

import argparse
import base64
import json
import random
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from herramientas.perfil_estilo import EPS, Medidor  # noqa: E402

NOMBRES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
SALIDA = RAIZ / "salida" / "falsificador"


LETRAS = "CDEFGAB"
PC_LETRA = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ES_LETRA = {"do": "C", "re": "D", "mi": "E", "fa": "F", "sol": "G", "la": "A", "si": "B"}
MAYOR, MENOR = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]


def ortografia(tonalidad: str) -> list[str]:
    """Nombre de cada clase de altura según la tonalidad: las notas de la escala con su letra
    (en menor, también la 6.ª y la 7.ª elevadas); las cromáticas, con sostenido en las tonalidades
    de sostenidos y con bemol en las de bemoles. Evita escribir «Bb» por la♯ o «Eb» por re♯."""
    pal = tonalidad.lower().split("#")[0].split()
    letra = ES_LETRA[pal[0]]
    alt = 1 if "sostenido" in pal else -1 if "bemol" in pal else 0
    menor = "menor" in pal
    tonica = (PC_LETRA[letra] + alt) % 12
    i0 = LETRAS.index(letra)
    nombres: list[str | None] = [None] * 12

    def poner(grado: int, semis: int) -> None:
        l = LETRAS[(i0 + grado) % 7]
        pc = (tonica + semis) % 12
        d = (pc - PC_LETRA[l] + 6) % 12 - 6
        if abs(d) <= 1 and nombres[pc] is None:
            nombres[pc] = l + {-1: "b", 0: "", 1: "#"}[d]

    escala = MENOR if menor else MAYOR
    for g, s in enumerate(escala):
        poner(g, s)
    if menor:
        poner(5, 9)
        poner(6, 11)
    # armadura: ¿la tonalidad (o su relativa mayor) usa bemoles?
    rel = (tonica + 3) % 12 if menor else tonica
    bemoles = rel in (5, 10, 3, 8, 1, 6) and not (rel == 6 and alt > 0)
    if menor and alt > 0:
        bemoles = False
    for pc in range(12):
        if nombres[pc] is None:
            nombres[pc] = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"][pc] if bemoles                 else NOMBRES_SOST[pc]
    return nombres  # type: ignore[return-value]


NOMBRES_SOST = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def tonica_y_modo(tonalidad: str) -> tuple[int, bool]:
    pal = tonalidad.lower().split("#")[0].split()
    alt = 1 if "sostenido" in pal else -1 if "bemol" in pal else 0
    return (PC_LETRA[ES_LETRA[pal[0]]] + alt) % 12, "menor" in pal


LETRA_ES = {v: k for k, v in ES_LETRA.items()}


def transporte(propia: str, autentica: str) -> tuple[int, str]:
    """Semitonos (entre -6 y +5) que llevan la obra propia a la tonalidad de la auténtica, o a su
    relativa si el modo no coincide; y el nombre de la tonalidad resultante, para la ortografía."""
    tp, menor_p = tonica_y_modo(propia)
    ta, menor_a = tonica_y_modo(autentica)
    destino = ta if menor_p == menor_a else (ta + 3) % 12 if menor_p is False else (ta - 3) % 12
    semis = (destino - tp + 6) % 12 - 6
    nom = ortografia(autentica)[destino]
    nombre = LETRA_ES[nom[0]] + {"#": " sostenido", "b": " bemol"}.get(nom[1:], "")
    return semis, nombre + (" menor" if menor_p else " mayor")


def _nota(midi: int, nombres: list[str] | None = None) -> str:
    nom = (nombres or NOMBRES)[midi % 12]
    octava = midi // 12 - 1
    if nom == "B#":
        octava -= 1
    elif nom == "Cb":
        octava += 1
    return f"{nom}{octava}"


def _dur(q: float) -> str:
    """Duración en negras, en fracciones legibles."""
    for txt, v in [("4", 4), ("3", 3), ("2", 2), ("1½", 1.5), ("1", 1), ("¾", .75), ("½", .5),
                   ("⅜", .375), ("¼", .25), ("⅛", .125), ("1¾", 1.75), ("2½", 2.5), ("3½", 3.5),
                   ("⅙", 1 / 6), ("⅓", 1 / 3), ("⅔", 2 / 3), ("1¼", 1.25), ("2¼", 2.25), ("⅝", .625),
                   ("1⅛", 1.125), ("⅞", .875), ("1⅜", 1.375), ("1⅝", 1.625), ("1⅞", 1.875)]:
        if abs(q - v) < 1e-3:
            return txt
    return f"{q:.3g}"


def armazon(ly: Path, tonalidad: str, pulso: str, melodia: list[str], bajo: list[str],
            compases: tuple[int, int] | None, semitonos: int = 0, escribir_en: str | None = None) -> str:
    m = Medidor(ly, tonalidad, pulso, melodia, bajo, compases)
    nombres = ortografia(escribir_en or tonalidad)
    cs = [c for c in m.compases_lista if m.largo[c] > 0]
    filas = []
    for k, c in enumerate(cs, 1):
        t0 = m.inicio[c]
        t1 = t0 + m.largo[c]
        negras = m.largo[c] * 4
        # 4½ negras es 9/8, no 4/4: si el compás no es un número entero de negras, en corcheas
        compas = f"{round(negras)}/4" if abs(negras - round(negras)) < EPS else f"{round(negras * 2)}/8"
        linea = {}
        for nombre, notas in (("Melodía", m.mel), ("Bajo", m.bajo)):
            trozos, t = [], t0
            for n in notas:
                if n.fin <= t0 + EPS or n.t >= t1 - EPS:
                    continue
                a, b = max(n.t, t0), min(n.fin, t1)
                if a > t + EPS:
                    trozos.append(f"— {_dur((a - t) * 4)}")
                ligada = "~" if n.fin > t1 + EPS else ""
                previa = "(lig.) " if n.t < t0 - EPS else ""
                trozos.append(f"{previa}{_nota(n.midi + semitonos, nombres)}{ligada} {_dur((b - a) * 4)}")
                t = b
            if t < t1 - EPS:
                trozos.append(f"— {_dur((t1 - t) * 4)}")
            linea[nombre] = " · ".join(trozos)
        filas.append(f"**c. {k}** ({compas})\n- Melodía: {linea['Melodía']}\n- Bajo: {linea['Bajo']}\n")
    return "\n".join(filas)


CABECERA = """# Fragmento {letra}

Solo la melodía y el bajo, compás a compás. Alturas absolutas (C4 = do central); tras cada nota,
su duración en negras; `—` es un silencio; `~` una nota que sigue en el compás siguiente, donde
aparece como «(lig.)». Sin tempo, sin dinámicas, sin instrumentos.

"""


def _rango(txt: str | None):
    if not txt:
        return None
    a, b = txt.split("-")
    return int(a), int(b)


def montar(args) -> None:
    corpus = {p["id"]: p for p in tomllib.loads((RAIZ / "repertorio" / "corpus.toml").read_text(encoding="utf-8"))["pieza"]}
    dest = SALIDA / args.nombre
    dest.mkdir(parents=True, exist_ok=True)
    def propia_en(tonalidad_aut: str) -> str:
        semis, nombre = (0, None) if args.sin_transportar else transporte(args.tonalidad, tonalidad_aut)
        return armazon(Path(args.obra), args.tonalidad, args.pulso, args.melodia.split(","),
                       args.bajo.split(","), _rango(args.compases), semis, nombre)
    rng = random.Random(args.semilla)
    clave = {}
    for i, espec in enumerate(args.contra, 1):
        pid, _, rango = espec.partition(":")
        p = corpus[pid]
        rango = rango or p.get("compases")
        aut = armazon(RAIZ / p["ly"], p["tonalidad"], str(p.get("pulso", "4")), p["melodia"], p["bajo"],
                      _rango(rango))
        par = dest / f"par-{i}"
        par.mkdir(exist_ok=True)
        letra_aut = rng.choice("AB")
        for letra in "AB":
            texto = aut if letra == letra_aut else propia_en(p["tonalidad"])
            (par / f"{letra}.md").write_text(CABECERA.format(letra=letra) + texto, encoding="utf-8")
        clave[f"par-{i}"] = {"autentico": letra_aut, "pieza": pid, "compases": rango}
    (dest / "clave.b64").write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="utf-8")
    print(f"{len(clave)} pares en {dest}")


def revelar(args) -> None:
    dest = SALIDA / args.nombre
    clave = json.loads(base64.b64decode((dest / "clave.b64").read_text(encoding="utf-8")))
    resp = json.loads((dest / "respuestas.json").read_text(encoding="utf-8"))
    validos = aciertos = 0
    filas = ["| Par | Pieza auténtica | Respuesta | Confianza | Acierto |", "|---|---|---|---:|---|"]
    for par, c in clave.items():
        r = resp.get(par)
        if not r:
            continue
        ok = r["autentico"] == c["autentico"]
        nota = "reconocida (descartada)" if r.get("reconocida") else ("sí" if ok else "no")
        filas.append(f"| {par} | {c['pieza']} | {r['autentico']} | {r.get('confianza', '')} | {nota} |")
        if not r.get("reconocida"):
            validos += 1
            aciertos += ok
    pct = 100 * aciertos / validos if validos else 0
    filas.append(f"\nPares válidos: {validos}. Acierto del crítico: **{pct:.0f} %** "
                 f"(éxito del falsificador si ≤ 60 % con ≥ 5 pares).")
    texto = "\n".join(filas)
    (dest / "resultado.md").write_text(texto + "\n", encoding="utf-8")
    print(texto)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    m = sub.add_parser("montar")
    m.add_argument("nombre")
    m.add_argument("--obra", required=True)
    m.add_argument("--tonalidad", required=True)
    m.add_argument("--pulso", default="4")
    m.add_argument("--melodia", required=True)
    m.add_argument("--bajo", required=True)
    m.add_argument("--compases")
    m.add_argument("--contra", nargs="+", required=True, help="id[:a-b] del corpus")
    m.add_argument("--semilla", type=int)
    m.add_argument("--sin-transportar", action="store_true",
                   help="no transportar la obra propia a la tonalidad de cada pieza auténtica")
    m.set_defaults(f=montar)
    r = sub.add_parser("revelar")
    r.add_argument("nombre")
    r.set_defaults(f=revelar)
    args = ap.parse_args()
    args.f(args)


if __name__ == "__main__":
    main()

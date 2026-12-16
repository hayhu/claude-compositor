"""Juez LLM de autenticidad (condición D+E del experimento 3) sobre el lote de validación.

    python -I docs/investigacion/discriminador-superficie/juez.py montar     # → juez/Jnn/{A,B}.md
    python -I docs/investigacion/discriminador-superficie/juez.py revelar    # → datos/juez.json

Tres clases de par, sobre los mismos originales (sin mendelssohn-op85-1, que está en los ejemplos
resueltos del experimento 3):
- MN: original frente a pastiche normal (PV): mide al juez en datos que no ha visto nadie;
- NI: pastiche normal frente a informado (PI): ¿mejora de verdad el informado?;
- MI: original frente a informado: ¿engaña el informado?
Las tres piezas se reducen a melodía y bajo (el pastiche no tiene más), en el mismo formato de texto.
La clave va en datos/clave-juez.b64.
"""
from __future__ import annotations

import base64
import json
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import base as B  # noqa: E402
import comun as C  # noqa: E402
import modelo as M  # noqa: E402
import preparar as PR  # noqa: E402

KIT = C.AQUI / "juez"
EXCLUIR = {"mendelssohn-op85-1"}
CLAVE = M.DATOS / "clave-juez.b64"


def frac(x: float) -> str:
    f = Fraction(x * 4).limit_denominator(48)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def linea_txt(notas, p: C.Pieza, c: int, orto) -> str:
    t0 = p.inicio[c]
    t1 = t0 + p.largo[c]
    ns = [n for n in notas if t0 - C.EPS <= n.t < t1 - C.EPS]
    out, t = [], t0
    for n in ns:
        if n.t - t > 1 / 64:
            out.append(f"— {frac(n.t - t)}")
        out.append(f"{C.nombre_nota(n.midi, orto)} {frac(min(n.dur, t1 - n.t))}" + (" ~" if n.fin > t1 + C.EPS else ""))
        t = n.t + n.dur
    if t1 - t > 1 / 64 and c == p.compases[-1]:
        out.append(f"— {frac(t1 - t)}")
    return " · ".join(out) if out else "—"


def texto(p: C.Pieza, letra: str, ton: str) -> str:
    orto = C.ortografia(p.tonica, p.mayor)
    compas = PR.compas_txt(p.L, p.u)
    s = [f"# Partitura en texto: {letra}", "",
         f"> Tonalidad: {ton}. Compás: {compas}. Reducción a dos voces: la melodía (la línea más aguda) y el bajo.",
         "> Alturas absolutas (C4 = do central). Tras cada nota, su duración en negras; `—` es un silencio;",
         "> `~` una nota que sigue sonando en el compás siguiente.", ""]
    cs = list(p.compases)
    if p.t0 < p.inicio[cs[0]] - C.EPS:       # anacrusa como c. 0
        orto_ = orto
        ns = [n for n in p.mel if n.t < p.inicio[cs[0]] - C.EPS]
        nb = [n for n in p.bajo if n.t < p.inicio[cs[0]] - C.EPS]
        s += ["**c. 0 (anacrusa)**",
              "- Melodía: " + (" · ".join(f"{C.nombre_nota(n.midi, orto_)} {frac(n.dur)}" for n in ns) or "—"),
              "- Bajo: " + (" · ".join(f"{C.nombre_nota(n.midi, orto_)} {frac(n.dur)}" for n in nb) or "—"), ""]
    for i, c in enumerate(cs, 1):
        s += [f"**c. {i}**", "- Melodía: " + linea_txt(p.mel, p, c, orto), "- Bajo: " + linea_txt(p.bajo, p, c, orto), ""]
    return "\n".join(s)


INSTR = """# Instrucciones del juez (D+E, reducción a dos voces)

Las dos partituras están en texto y reducidas a dos voces: la melodía y el bajo (alturas absolutas,
C4 = do central; duraciones en negras). Las dos tienen el mismo plan: la misma forma, la misma armonía
compás a compás y el mismo carácter.

Antes de juzgar, lee `docs\\calibracion-discriminacion\\exp3\\ejemplos-resueltos.md`:
cinco pares de entrenamiento ya resueltos. En cada uno, la mejor pieza era el original de un gran
compositor y la otra, una imitación correcta sobre su mismo plan. Puedes abrir los ficheros .abc de esos
pares que cita, si quieres ver las notas. Los rasgos de los ejemplos son pistas, no reglas. En el par que
vas a juzgar no sabes si hay un original: pueden ser dos imitaciones.

Eres un músico experto (compositor e intérprete). Lee estas dos partituras como leerías dos obras en un
concurso. ¿Cuál es mejor música, la que un músico querría tocar y un público querría volver a oír?

Antes de decidir, haz dos cosas por escrito en el fichero de respuesta, para cada una de las dos piezas:

1. **Una ficha breve** (dos a cuatro líneas por apartado, con números de compás): mapa (secciones y
   función); el tema (la frase, la célula, la cima); qué vuelve y cómo; tensión y cima; final; y lo bueno
   frente a lo correcto: en tres a cinco puntos de decisión, qué hace la pieza y qué habría hecho un
   compositor correcto pero mediocre.
2. **Canta mentalmente la melodía**, frase a frase: su contorno, dónde respira, la nota meta de cada frase
   y si la recordarías al día siguiente.

Solo después, decide. Al final del fichero de respuesta, escribe este bloque (y devuélvelo también,
solo él, como informe final):

Mejor: A | B
Confianza: 1–5
Por qué: tres frases, con números de compás.
Qué la decide: una línea.
¿Reconoces alguna?: A / B / ninguna (y cuál)
"""


def montar():
    pzs, _ = B.piezas()
    clave_v = json.loads((M.DATOS / "clave-validacion.json").read_text(encoding="utf-8"))
    frag = {}
    for cod, v in clave_v.items():
        o = v["original"]
        if o in EXCLUIR:
            continue
        frag.setdefault(o, (pzs[o].fragmento(*v["compases"]), v["tonalidad"]))
        pp = C.cargar(C.AQUI / "pastiches" / cod / f"{cod}.ly", v["tonalidad"], v["pulso"], ["melodia"], ["bajo"], cod,
                      carpeta=C.AQUI / "salida" / cod)
        frag[cod] = (pp.fragmento(pp.compases[0], pp.compases[-1], cod), v["tonalidad"])
    pares = []
    for cod, v in sorted(clave_v.items()):
        o = v["original"]
        if o in EXCLUIR:
            continue
        if not v["informado"]:
            pares.append(("MN", o, cod))
        else:
            n = next(k for k, w in clave_v.items() if w["original"] == o and not w["informado"])
            pares += [("NI", n, cod), ("MI", o, cod)]
    rnd = random.Random(1214)
    rnd.shuffle(pares)
    KIT.mkdir(exist_ok=True)
    (KIT / "instrucciones.md").write_text(INSTR, encoding="utf-8")
    clave = {}
    for i, (tipo, x, y) in enumerate(pares, 1):
        j = f"J{i:02d}"
        a, b = (x, y) if rnd.random() < 0.5 else (y, x)
        d = KIT / j
        d.mkdir(exist_ok=True)
        for letra, k in (("A", a), ("B", b)):
            (d / f"{letra}.md").write_text(texto(frag[k][0], letra, frag[k][1]), encoding="utf-8")
        clave[j] = {"tipo": tipo, "A": a, "B": b, "primero": x}
    CLAVE.write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")
    print(len(clave), "pares en", KIT)


def revelar():
    clave = json.loads(base64.b64decode(CLAVE.read_text(encoding="ascii")))
    res = {"pares": {}, "resumen": {}}
    for j, v in sorted(clave.items()):
        r = KIT / j / "respuesta.md"
        if not r.exists():
            continue
        txt = r.read_text(encoding="utf-8")
        m = re.findall(r"Mejor:\s*\**\s*([AB])\b", txt)
        cf = re.findall(r"Confianza:\s*\**\s*([1-5])", txt)
        if not m:
            continue
        elegido = v[m[-1]]
        res["pares"][j] = dict(v, elegido=elegido, confianza=int(cf[-1]) if cf else None,
                               primero_gana=elegido == v["primero"])
    for tipo in ("MN", "NI", "MI"):
        xs = [p for p in res["pares"].values() if p["tipo"] == tipo]
        res["resumen"][tipo] = {"n": len(xs), "gana_primero": sum(p["primero_gana"] for p in xs),
                                "detalle": {p["primero"] + "/" + (p["B"] if p["A"] == p["primero"] else p["A"]):
                                            p["elegido"] for p in xs}}
        print(f"{tipo}: {sum(p['primero_gana'] for p in xs)}/{len(xs)} para el primero "
              f"({'original' if tipo != 'NI' else 'normal'})")
    (M.DATOS / "juez.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    {"montar": montar, "revelar": revelar}[sys.argv[1]]()

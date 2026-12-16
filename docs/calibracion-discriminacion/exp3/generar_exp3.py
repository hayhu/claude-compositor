"""Experimento 3: banco nuevo de pares «sin alma» (ver ../resultados.md, Experimento 3).

    python -I -X utf8 docs/calibracion-discriminacion/exp3/generar_exp3.py [--sin-png]

Cada par: un fragmento de una obra real del corpus ampliado (`repertorio/corpus/<id>.ly`) frente a
una pieza nueva escrita sobre su mismo plan (`sin-alma/SBn/SBn.ly`, compuesta sin ver el original).
Para cada par escribe, en `kit/<código>/`:
  - `A.md`, `B.md`: la partitura en texto (formato de `partitura_texto.py`), sin título ni tempo;
  - `A.abc`, `B.abc`: la voz principal (la línea más aguda) y el bajo (el más grave de cada pulso)
    en notación ABC, con compás y tonalidad (condición G);
  - `A-<n>.png`, `B-<n>.png`: la partitura grabada con LilyPond, sin títulos, nombres de
    instrumento, tempo, digitaciones, pedal ni letras de ensayo (condición R).
`kit-invertido/` tiene A y B cambiadas. La clave va en `clave.b64` (JSON en base64), con el grupo
(entrenamiento o prueba). No toca `repertorio/` ni `obras/`: compila en una carpeta temporal.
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
import tempfile
import tomllib
from fractions import Fraction
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from herramientas import degradar as D  # noqa: E402
from herramientas.compilar import buscar_lilypond, compilar  # noqa: E402

AQUI = Path(__file__).resolve().parent
CORPUS = RAIZ / "repertorio" / "corpus"
SA = AQUI / "sin-alma"

# (id del par, obra real, fragmento, tramos quitados, corchetes que se conservan del último compás, grupo)
PARES = [
    ("SB1", "schumann-op68-6", (1, 20), [], Fraction(3, 2), "entrenamiento"),
    ("SB2", "mozart-k331-menuetto", (1, 18), [], None, "entrenamiento"),
    ("SB3", "mendelssohn-op85-1", (1, 17), [], None, "entrenamiento"),
    ("SB4", "handel-hwv370-3", (1, 22), [], None, "entrenamiento"),
    ("SB5", "chaikovski-op37-1", (1, 27), [], None, "entrenamiento"),
    ("SB6", "chopin-op72-1", (1, 22), [], None, "prueba"),
    ("SB7", "schubert-d935-2", (1, 16), [], Fraction(5, 2), "prueba"),
    ("SB8", "mozart-k379-tema", (1, 32), [(9, 16), (25, 32)], None, "prueba"),
    ("SB9", "mendelssohn-op19-6", (1, 17), [], None, "prueba"),
    ("SB10", "chopin-op6-1", (1, 16), [], None, "prueba"),
    ("SB11", "field-nocturno-h37", (1, 22), [], None, "prueba"),
]
OBRA = {
    "schumann-op68-6": "Schumann, op. 68 n.º 6", "mozart-k331-menuetto": "Mozart, K. 331, Menuetto",
    "mendelssohn-op85-1": "Mendelssohn, op. 85 n.º 1", "handel-hwv370-3": "Händel (atr.), HWV 370, III",
    "chaikovski-op37-1": "Chaikovski, op. 37a n.º 1", "chopin-op72-1": "Chopin, Nocturno op. 72 n.º 1",
    "schubert-d935-2": "Schubert, D 935 n.º 2", "mozart-k379-tema": "Mozart, K. 379, tema",
    "mendelssohn-op19-6": "Mendelssohn, op. 19 n.º 6", "chopin-op6-1": "Chopin, Mazurca op. 6 n.º 1",
    "field-nocturno-h37": "Field, Nocturno H. 37",
}


# --------------------------------------------------------------------------- piezas

def recortar_final(p: D.Pieza, conservar: Fraction | None) -> None:
    """Quita lo que suena tras `conservar` negras en el último compás (la anacrusa de la sección siguiente)."""
    if conservar is None:
        return
    c = p.compases[-1]
    lim = float(conservar) / 4          # los eventos van en redondas
    for pent, evs in c.partes.items():
        nuevos = []
        for e in evs:
            if e.pos >= lim - D.EPS:
                continue
            if e.pos + e.dur > lim + D.EPS:
                e.dur = lim - e.pos
            nuevos.append(e)
        c.partes[pent] = nuevos
    c.ind = [i for i in c.ind if i.pos < lim - D.EPS]


def pieza_real(obra: str, a: int, b: int, quitar, conservar) -> D.Pieza:
    p = D.cargar(D.eventos_de(CORPUS / f"{obra}.ly"))
    p = D.fragmento(p, a, b)
    if quitar:
        p = D.cuadratura(p, [(x - a + 1, y - a + 1) for x, y in quitar])
    recortar_final(p, conservar)
    return p


def pieza_sa(clave: str, tmp: Path) -> D.Pieza:
    carpeta = tmp / clave
    carpeta.mkdir(parents=True, exist_ok=True)
    ly = carpeta / f"{clave}.ly"
    shutil.copy(SA / clave / f"{clave}.ly", ly)
    res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
    if not res.ok:
        print(res.log[-2000:])
        raise SystemExit(f"No compila {clave}")
    p = D.cargar(carpeta / f"{clave}.eventos.tsv")
    return D.fragmento(p, 1, len(p.compases))


def texto(p: D.Pieza, letra: str) -> str:
    """Partitura en texto sin indicaciones de tempo (las fuentes de Mutopia casi nunca lo dan)."""
    lineas = []
    for ln in D.a_texto(p, letra).splitlines():
        if ln.startswith("- Indicaciones:"):
            partes = [x for x in ln[len("- Indicaciones: "):].split("; ") if not x.startswith("♩")]
            if not partes:
                continue
            ln = "- Indicaciones: " + "; ".join(partes)
        lineas.append(ln)
    return "\n".join(lineas) + "\n"


# --------------------------------------------------------------------------- ABC

NOMBRE = {"do": "C", "re": "D", "mi": "E", "fa": "F", "sol": "G", "la": "A", "si": "B"}
ORDEN_SOST = "FCGDAEB"


def tonalidad_abc(ton: str) -> tuple[str, dict[int, int]]:
    """«fa sostenido menor» → ('F#m', {letra: alteración de la armadura})."""
    pal = ton.lower().split()
    tonica = NOMBRE[pal[0]]
    alt = 1 if "sostenido" in pal else -1 if "bemol" in pal else 0
    menor = "menor" in pal
    abc = tonica + ("#" if alt > 0 else "b" if alt < 0 else "") + ("m" if menor else "")
    # número de alteraciones: quintas desde do (mayor) o la (menor)
    quintas = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F": -1}[tonica] + 7 * alt
    if menor:
        quintas -= 3
    letras = "CDEFGAB"
    arm: dict[int, int] = {}
    if quintas > 0:
        for l in ORDEN_SOST[:quintas]:
            arm[letras.index(l)] = 1
    elif quintas < 0:
        for l in ORDEN_SOST[::-1][:-quintas]:
            arm[letras.index(l)] = -1
    return abc, arm


def nota_abc(n: D.Nota, estado: dict, arm: dict[int, int]) -> str:
    letra = "CDEFGAB"[n.letra]
    clave = (n.letra, n.octava)
    vigente = estado.get(clave, arm.get(n.letra, 0))
    acc = ""
    if n.alt != vigente:
        acc = {2: "^^", 1: "^", 0: "=", -1: "_", -2: "__"}[n.alt]
        estado[clave] = n.alt
    if n.octava >= 5:
        s = letra.lower() + "'" * (n.octava - 5)
    else:
        s = letra + "," * (4 - n.octava)
    return acc + s


def largo_abc(dur: Fraction) -> str:
    """Duración en negras → longitud ABC con L:1/8."""
    x = dur * 2
    if x == 1:
        return ""
    if x.denominator == 1:
        return str(x.numerator)
    if x.numerator == 1:
        return "/" * {2: 1, 4: 2}.get(x.denominator, 0) if x.denominator in (2, 4) else f"/{x.denominator}"
    return f"{x.numerator}/{x.denominator}"


def q(x: float) -> Fraction:
    """Posición o duración interna (en redondas) → negras, como fracción."""
    return (Fraction(x) * 4).limit_denominator(96)


def eventos_linea(c: D.Compas, pents: list[str], aguda: bool) -> list[tuple[Fraction, Fraction, D.Nota | None]]:
    """Línea más aguda (skyline): en cada ataque, la nota más aguda que suena, si se ataca ahí."""
    notas = [e for pe in pents for e in c.partes.get(pe, []) if isinstance(e, D.Nota)]
    if not notas:
        return [(Fraction(0), q(c.long), None)]
    ini = min(Fraction(0), min(q(n.pos) for n in notas))
    fin = q(c.long) + ini if ini < 0 else q(c.long)
    ataques = sorted({q(n.pos) for n in notas})
    sel = []
    for t in ataques:
        sonando = [n for n in notas if q(n.pos) <= t < q(n.pos) + q(n.dur)]
        top = max(sonando, key=lambda n: (n.midi, q(n.pos) == t))   # a igual altura, la que se ataca ahora
        if q(top.pos) == t and (not sel or sel[-1][1] is not top):
            sel.append((t, top))
    res: list[tuple[Fraction, Fraction, D.Nota | None]] = []
    cursor = ini
    for i, (t, n) in enumerate(sel):
        if t > cursor:
            res.append((cursor, t - cursor, None))
        sig = sel[i + 1][0] if i + 1 < len(sel) else fin
        dur = min(q(n.dur), sig - t)
        if dur <= 0:
            continue
        res.append((t, dur, n))
        cursor = t + dur
    if cursor < fin:
        res.append((cursor, fin - cursor, None))
    return res


def eventos_bajo(c: D.Compas, pents: list[str], pulso: Fraction) -> list[tuple[Fraction, Fraction, D.Nota | None]]:
    """El bajo, pulso a pulso: la nota más grave que suena al empezar cada pulso (o que se ataca en él)."""
    notas = [e for pe in pents for e in c.partes.get(pe, []) if isinstance(e, D.Nota)]
    largo = q(c.long)
    res = []
    t = Fraction(0)
    previa = None
    while t < largo:
        d = min(pulso, largo - t)
        cand = [n for n in notas if q(n.pos) <= t < q(n.pos) + q(n.dur)] or \
               [n for n in notas if t <= q(n.pos) < t + d]
        n = min(cand, key=lambda n: n.midi) if cand else None
        if n is not None and previa is not None and n is previa and res:
            t0, d0, _ = res[-1]
            res[-1] = (t0, d0 + d, n)          # la misma nota tenida: se alarga
        else:
            res.append((t, d, n))
        previa = n
        t += d
    return res


def grupo_abc(evs, arm, ligar_ultimo: bool) -> str:
    estado: dict = {}
    trozos = []
    i = 0
    while i < len(evs):
        t, d, n = evs[i]
        x = d * 2
        if x.denominator % 3 == 0 and i + 2 < len(evs) and all((e[1] * 2) == x for e in evs[i:i + 3]):
            notas = []
            for _, d2, n2 in evs[i:i + 3]:
                escrito = largo_abc(d2 * Fraction(3, 2))
                notas.append(("z" if n2 is None else nota_abc(n2, estado, arm)) + escrito)
            trozos.append("(3" + "".join(notas))
            i += 3
            continue
        s = ("z" if n is None else nota_abc(n, estado, arm)) + largo_abc(d)
        if n is not None and n.liga and i == len(evs) - 1 and ligar_ultimo:
            s += "-"
        trozos.append(s)
        i += 1
    return " ".join(trozos)


def a_abc(p: D.Pieza, letra: str, ton: str, compas: str) -> str:
    abc_ton, arm = tonalidad_abc(ton)
    num, den = (int(x) for x in compas.split("/"))
    pulso = Fraction(3, 2) if den == 8 and num % 3 == 0 and num > 3 else Fraction(4, den)
    altas = [pe for pe, _ in p.partes if pe != p.izq]
    bajas = [p.izq] if p.izq else []
    v1, v2 = [], []
    for c in p.compases:
        v1.append(grupo_abc(eventos_linea(c, altas, True), arm, True))
        v2.append(grupo_abc(eventos_bajo(c, bajas, pulso), arm, False))

    def lineas(v):
        out = []
        for k in range(0, len(v), 4):
            out.append(" | ".join(v[k:k + 4]) + (" |]" if k + 4 >= len(v) else " |") + f"  % c. {k + 1}–{min(k + 4, len(v))}")
        return out
    cab = [f"X:1", f"T:{letra}", f"M:{compas}", "L:1/8", f"K:{abc_ton}",
           "V:1 name=\"melodía\"", "V:2 name=\"bajo\" clef=bass"]
    return "\n".join(cab + ["[V:1]"] + lineas(v1) + ["[V:2]"] + lineas(v2)) + "\n"


# --------------------------------------------------------------------------- PNG

CAPAS = r"""
\paper { bookTitleMarkup = ##f scoreTitleMarkup = ##f oddHeaderMarkup = ##f evenHeaderMarkup = ##f
         oddFooterMarkup = ##f evenFooterMarkup = ##f }
% Sin textos de expresión ni rótulos (la partitura en texto tampoco los lleva; en algunas fuentes
% son digitaciones o rótulos como «Var. I.» mal situados al desplegar las repeticiones).
quitarTextos = #(define-music-function (m) (ly:music?)
  (music-map (lambda (x)
               (if (eq? (ly:music-property x 'name) 'TextScriptEvent)
                   (ly:music-set-property! x 'text (markup "")))
               x) m))
"""
# Va dentro del \layout de cada \score (un \layout de nivel superior no llega a los que parten de
# \numerosDeCompas ni a los envoltorios del corpus).
MODS = r"""
  \context { \Score \remove "Metronome_mark_engraver" \remove "Mark_engraver"
             barNumberVisibility = #all-bar-numbers-visible
             \override BarNumber.break-visibility = ##(#f #t #t)
             \revert SpacingSpanner.base-shortest-duration
             \revert SpacingSpanner.common-shortest-duration }
  \context { \PianoStaff \remove "Instrument_name_engraver" }
  \context { \GrandStaff \remove "Instrument_name_engraver" }
  \context { \StaffGroup \remove "Instrument_name_engraver" }
  \context { \Staff \remove "Instrument_name_engraver" \remove "Piano_pedal_engraver" }
  \context { \Dynamics \remove "Piano_pedal_engraver" }
  \context { \Voice \remove "Fingering_engraver" \remove "New_fingering_engraver" }
"""


def dur_ly(x: Fraction) -> str:
    return f"s4*{x.numerator}/{x.denominator}" if x.denominator != 1 else f"s4*{x.numerator}"


def ly_real(obra: str, p_entera: D.Pieza, a: int, b: int, quitar, conservar) -> str:
    """Envoltorio del corpus con el fragmento: skipTypesetting fuera de los compases elegidos."""
    largos = [q(c.long) for c in p_entera.compases]
    inicio = [sum(largos[:k], Fraction(0)) for k in range(len(largos) + 1)]
    dentro = [k for k in range(a, b + 1) if not any(x <= k <= y for x, y in quitar)]
    tramos = []          # (desde, hasta) en compases de la fuente, consecutivos
    for k in dentro:
        if tramos and tramos[-1][1] == k - 1:
            tramos[-1][1] = k
        else:
            tramos.append([k, k])
    cortes, t, num = [], Fraction(0), 1
    for x, y in tramos:
        ini, fin = inicio[x - 1], inicio[y]
        if y == b and conservar is not None:
            fin = inicio[y - 1] + conservar
        if ini > t:
            cortes.append(r"\set Score.skipTypesetting = ##t " + dur_ly(ini - t))
        numero = r"\set Score.currentBarNumber = #%d " % num if ini > 0 else ""
        cortes.append(r"\set Score.skipTypesetting = ##f " + numero + dur_ly(fin - ini))
        num += y - x + 1
        t = fin
    cortes.append(r'\bar "|." \set Score.skipTypesetting = ##t')
    texto = (CORPUS / f"{obra}.ly").read_text(encoding="utf-8")
    texto = re.sub(r"\\score\s*\{\s*\\fuente.*", "", texto, flags=re.S)
    return (texto + CAPAS + "\\score { << \\quitarTextos \\unfoldRepeats \\quitarTempos \\fuente \\new Devnull { " + " ".join(cortes) + " } >> \\layout { "
            + MODS + " } }\n")


def ly_sa(clave: str) -> str:
    texto = (SA / clave / f"{clave}.ly").read_text(encoding="utf-8")
    viejo = "\\layout { \\numerosDeCompas }"
    assert viejo in texto, clave
    texto = texto.replace(viejo, "\\layout { \\numerosDeCompas " + MODS + " }")
    texto = texto.replace("\\score { \\partitura", "\\score { \\quitarTextos \\partitura", 1)
    i = texto.find("\\score")
    return texto[:i] + CAPAS + texto[i:]


def grabar_png(ly_texto: str, nombre: str, tmp: Path, destino: Path, letra: str) -> list[Path]:
    carpeta = tmp / "png" / nombre
    carpeta.mkdir(parents=True, exist_ok=True)
    ly = carpeta / f"{nombre}.ly"
    ly.write_text(ly_texto, encoding="utf-8")
    lib = RAIZ / "herramientas" / "lib"
    cmd = [buscar_lilypond(), "-dno-point-and-click", "--png", "-dresolution=110",
           f"--include={lib.as_posix()}", f"--include={CORPUS.as_posix()}", "-o", str(carpeta / "out"), str(ly)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    pngs = sorted(carpeta.glob("out*.png"), key=lambda f: (len(f.name), f.name))
    if not pngs:
        print(r.stderr[-3000:])
        raise SystemExit(f"No se grabó {nombre}")
    res = []
    for k, f in enumerate(pngs, 1):
        dst = destino / f"{letra}-{k}.png"
        shutil.copy(f, dst)
        res.append(dst)
    return res


# --------------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sin-png", action="store_true")
    args = ap.parse_args()
    kit, inv = AQUI / "kit", AQUI / "kit-invertido"
    if kit.exists() or (AQUI / "clave.b64").exists():
        sys.exit("Ya hay un kit: borra kit/, kit-invertido/ y clave.b64 para rehacerlo.")
    tmp = Path(tempfile.mkdtemp(prefix="exp3-"))
    random.seed()
    codigos = random.sample(range(10, 100), len(PARES))
    clave_kit = {}
    for cod, (sb, obra, (a, b), quitar, conservar, grupo) in zip(codigos, PARES):
        plan = tomllib.loads((SA / sb / "plan.toml").read_text(encoding="utf-8"))["obra"]
        real = pieza_real(obra, a, b, quitar, conservar)
        nueva = pieza_sa(sb, tmp)
        piezas = {"maestro": real, "sin-alma": nueva}
        orden = list(piezas)
        random.shuffle(orden)
        codigo = f"Q{cod}"
        info = {"id": sb, "grupo": grupo, "tipo": "sin-alma", "obra": OBRA[obra], "fuente": obra,
                "compases": [a, b], "quitar": quitar}
        for carpeta, letras in ((kit / codigo, "AB"), (inv / codigo, "BA")):
            carpeta.mkdir(parents=True)
            for letra, k in zip(letras, orden):
                (carpeta / f"{letra}.md").write_text(texto(piezas[k], letra), encoding="utf-8")
                (carpeta / f"{letra}.abc").write_text(a_abc(piezas[k], letra, plan["tonalidad"], plan["compas"]),
                                                      encoding="utf-8")
        for letra, k in zip("AB", orden):
            info[letra] = {"papel": k, "obra": OBRA[obra] if k == "maestro" else f"{sb} (sin alma)",
                           "compases": len(piezas[k].compases)}
        if not args.sin_png:
            entera = D.cargar(D.eventos_de(CORPUS / f"{obra}.ly"))
            fuentes = {"maestro": ly_real(obra, entera, a, b, quitar, conservar), "sin-alma": ly_sa(sb)}
            for letra, k in zip("AB", orden):
                pngs = grabar_png(fuentes[k], f"{codigo}-{letra}", tmp, kit / codigo, letra)
                otra = "B" if letra == "A" else "A"
                for f in pngs:
                    shutil.copy(f, inv / codigo / f.name.replace(f"{letra}-", f"{otra}-", 1))
                info[letra]["paginas"] = len(pngs)
        info["esperado"] = "AB"[orden.index("maestro")]
        clave_kit[codigo] = info
        print(codigo, sb, grupo, info["A"]["compases"], info["B"]["compases"])
    (AQUI / "clave.b64").write_text(base64.b64encode(json.dumps(clave_kit, ensure_ascii=False).encode()).decode() + "\n",
                                    encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

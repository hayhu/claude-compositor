"""Fragmento de una pieza del corpus → LilyPond, con los cambios de un contrafáctico.

Los contrafácticos se definen en `contrafacticos.py` como «el fragmento original, con estos compases de
este pentagrama reescritos». Las notas salen del fragmento plegado de `bfs.fragmento` (ataques y
duraciones exactos, no del texto, que no distingue las voces de un pentagrama) y se escriben en un `.ly`
en `\\fixed c'`, con los pentagramas canónicos (`violin`, `piano-der`, `piano-izq`). Ese `.ly` lo compila
`build.py` y lo miden `superficie.py` y las medidas de capas; de él sale también el texto a ciegas.

Las voces de un pentagrama se reparten solas: cada grupo de notas con el mismo ataque y la misma duración
va a la primera voz libre, y las voces secundarias se rellenan con `s`.
"""
from __future__ import annotations

import re
from fractions import Fraction as F

CLAVE = {"violin": "treble", "piano-der": "treble", "piano-izq": "bass", "cello": "bass"}
VAR = {"violin": "violin", "cello": "cello", "piano-der": "pianoDer", "piano-izq": "pianoIzq"}
LETRA_LY = {"C": "c", "D": "d", "E": "e", "F": "f", "G": "g", "A": "a", "B": "b"}
KEY_LY = ["c", "des", "d", "ees", "e", "f", "fis", "g", "aes", "a", "bes", "b"]
KEY_LY_MENOR = ["c", "cis", "d", "ees", "e", "f", "fis", "g", "gis", "a", "bes", "b"]
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def q(x: float) -> F:
    return F(x).limit_denominator(96)


def nota_ly(nom: str) -> str:
    m = re.fullmatch(r"([A-G])(bb|##|b|#)?(-?\d)", nom)
    letra, alt, octava = m.group(1), m.group(2) or "", int(m.group(3))
    s = LETRA_LY[letra] + {"": "", "#": "is", "##": "isis", "b": "es", "bb": "eses"}[alt]
    d = octava - 4                                    # \fixed c' : c' = C4
    return s + ("'" * d if d > 0 else "," * (-d))


def midi_de(nom: str) -> int:
    m = re.fullmatch(r"([A-G])(bb|##|b|#)?(-?\d)", nom)
    alt = {"": 0, "#": 1, "##": 2, "b": -1, "bb": -2}[m.group(2) or ""]
    return 12 * (int(m.group(3)) + 1) + PC[m.group(1)] + alt


def extraer(p, a: int, b: int, S) -> dict:
    """Las notas de los compases a..b del fragmento, por pentagrama, con nombre (ortografía de la pieza)."""
    orto = S.ortografia(p.tonica % 12, p.mayor)
    t0 = p.inicio[a]
    fin = p.inicio[b] + p.largo[b]
    L = q(4 * p.largo[a])                             # en negras
    vistas = set()
    pents: dict[str, list] = {}
    for n in p.mel + p.armonia:
        if not (t0 - 1e-6 <= n.t < fin - 1e-6):
            continue
        clave = (round(n.t, 5), n.midi, n.pent)
        if clave in vistas:
            continue
        vistas.add(clave)
        pents.setdefault(n.pent, []).append({"t": q(4 * (n.t - t0)), "d": min(q(4 * n.dur), q(4 * (fin - n.t))),
                                             "nom": S.nombre_nota(n.midi, orto)})
    return {"pents": pents, "L": L, "n": b - a + 1, "tonica": p.tonica % 12, "mayor": p.mayor, "u": p.u}


def reemplazar(d: dict, pent: str, compas: int, notas: list[tuple]) -> None:
    """Sustituye las notas que atacan en el compás (1 = primero del fragmento) de ese pentagrama por
    `notas`: (ataque en negras desde la barra, duración en negras, nombre o lista de nombres)."""
    L = d["L"]
    t0, t1 = L * (compas - 1), L * compas
    d["pents"][pent] = [e for e in d["pents"].get(pent, []) if not (t0 <= e["t"] < t1)]
    for ataque, dur, noms in notas:
        for nom in ([noms] if isinstance(noms, str) else noms):
            d["pents"][pent].append({"t": t0 + F(ataque), "d": F(dur), "nom": nom})


DUR = [(F(4), "1"), (F(3), "2."), (F(2), "2"), (F(3, 2), "4."), (F(1), "4"), (F(3, 4), "8."), (F(1, 2), "8"),
       (F(3, 8), "16."), (F(1, 4), "16"), (F(3, 16), "32."), (F(1, 8), "32"), (F(1, 16), "64")]


def trozos(t: F, d: F, L: F) -> list[F]:
    out = []
    while d > 0:
        seg = min(d, L - (t % L))
        resto = seg
        while resto > 0:
            for v, _ in DUR:
                if v <= resto:
                    out.append(v)
                    resto -= v
                    break
            else:
                raise SystemExit(f"duración no escribible: {seg}")
        t += seg
        d -= seg
    return out


def voces(evs: list[dict]) -> list[list[tuple]]:
    grupos: dict[tuple, list[str]] = {}
    for e in evs:
        grupos.setdefault((e["t"], e["d"]), []).append(e["nom"])
    vs: list[list[tuple]] = []
    for (t, d), noms in sorted(grupos.items(), key=lambda x: (x[0][0], -x[0][1])):
        noms = sorted(set(noms), key=midi_de)
        for v in vs:
            if v[-1][0] + v[-1][1] <= t:
                v.append((t, d, noms))
                break
        else:
            vs.append([(t, d, noms)])
    return vs


def voz_ly(v, L, total, relleno: str) -> str:
    out, t = [], F(0)
    for (t0, d, noms) in v:
        if t0 > t:
            out += [f"{relleno}{dict(DUR)[x]}" for x in trozos(t, t0 - t, L)]
        cuerpo = nota_ly(noms[0]) if len(noms) == 1 else "<" + " ".join(nota_ly(n) for n in noms) + ">"
        out.append(" ~ ".join(f"{cuerpo}{dict(DUR)[x]}" for x in trozos(t0, d, L)))
        t = t0 + d
    if total > t:
        out += [f"{relleno}{dict(DUR)[x]}" for x in trozos(t, total - t, L)]
    return " ".join(out)


def compas_ly(L: F, u: float) -> str:
    if abs(u - 0.375) < 1e-6 or abs(u - 1.5) < 1e-6:     # pulso con puntillo
        return f"{int(L * 2)}/8"
    return f"{int(L)}/4"


def escribir(d: dict, titulo: str, tempo: int) -> str:
    L = d["L"]
    total = L * d["n"]
    key = (KEY_LY if d["mayor"] else KEY_LY_MENOR)[d["tonica"]]
    s = ['\\version "2.24.4"', f"% {titulo}", "% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.", "",
         "global = {", f"  \\key {key} \\{'major' if d['mayor'] else 'minor'}", f"  \\time {compas_ly(L, d['u'])}", "}", ""]
    orden = [p for p in ("violin", "cello", "piano-der", "piano-izq") if p in d["pents"]]
    for i, p in enumerate(orden):
        vs = voces(d["pents"][p])
        if not vs:
            cuerpo = " ".join(f"r{dict(DUR)[x]}" for x in trozos(F(0), total, L))
        elif len(vs) == 1:
            cuerpo = voz_ly(vs[0], L, total, "r")
        else:
            cuerpo = "<< { " + voz_ly(vs[0], L, total, "r") + " } " + " ".join(
                "\\\\ { " + voz_ly(v, L, total, "s") + " }" for v in vs[1:]) + " >>"
        tempo_txt = f" \\tempo 4 = {tempo}" if i == 0 else ""
        s += [f"{VAR[p]} = \\fixed c' {{", f"  \\clef {CLAVE[p]} \\global{tempo_txt}", f"  {cuerpo}", '  \\bar "|."', "}", ""]
    s += ["\\score {", "  <<"]
    for p in orden:
        inst = "violin" if p == "violin" else "acoustic grand"
        s.append(f'    \\new Staff = "{p}" \\with {{ midiInstrument = "{inst}" }} \\{VAR[p]}')
    s += ["  >>", "  \\layout { }", "  \\midi { }", "}", ""]
    return "\n".join(s)

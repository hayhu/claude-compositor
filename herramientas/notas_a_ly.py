"""Notas cuantizadas (JSON o MIDI) → LilyPond con nuestras convenciones.

Sirve para meter en nuestras herramientas (partitura_texto.py, analizar.py, el examen) obras que NO compuso nuestro
sistema: las de otros sistemas de composición (docs/investigacion/repos-externos/). Escribe el .ly como la plantilla:
`\\fixed`, un compás por línea con `% c. N`, pentagramas `violin` / `cello` / `piano-der` / `piano-izq`.

Entrada JSON:
    {"titulo": "...", "plantilla": "violin-piano" | "violonchelo-piano",
     "tonalidad": "la menor", "compas": "3/4", "tempo": 144, "unidad": "4", "indicacion": "Tempo di valse",
     "anacrusa": 0,                                   # en negras
     "partes": {"violin": [[midi, inicio, duracion], ...], "piano-der": [...], "piano-izq": [...]},
     "dinamicas": {"violin": [[inicio, "p"], ...]}}  # opcional; inicio y duración en negras desde el 1.er compás

Entrada MIDI (lector propio, sin dependencias): `--parte violin=<pista>` por pentagrama, donde <pista> es el índice
de la pista o un trozo de su nombre; `--parte piano=<pista>` reparte una sola pista de piano entre las dos manos por
altura (`--corte`, do central por defecto). Se cuantiza a `--rejilla` negras (¼ = semicorchea). Con
`--dinamicas-velocidad`, la mediana de la velocidad de cada compás se vuelve una dinámica (pp…ff) cuando cambia.

    python herramientas/notas_a_ly.py notas.json -o obra.ly
    python herramientas/notas_a_ly.py obra.mid -o obra.ly --plantilla violin-piano --tonalidad "la menor" \\
        --parte violin=1 --parte piano=2 --dinamicas-velocidad

Límites: sin tresillos (lo que no cae en la rejilla se redondea), hasta 3 voces por pentagrama (el resto se funde
en acordes), sin articulaciones ni ligaduras de expresión (no las hay en las notas cuantizadas).
"""
from __future__ import annotations

import argparse
import json
import struct
import sys
from fractions import Fraction as F
from pathlib import Path

LETRAS = "cdefgab"
PC_LETRA = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
NOMBRE_TONICA = {"do": "c", "re": "d", "mi": "e", "fa": "f", "sol": "g", "la": "a", "si": "b"}
ALT_TEXTO = {"": 0, "#": 1, "♯": 1, "b": -1, "♭": -1, "sostenido": 1, "bemol": -1}
SUFIJO = {-2: "eses", -1: "es", 0: "", 1: "is", 2: "isis"}
VOCAL = {"e", "a"}                       # es, as (no ees, aes)
NIVELES = [(40, "pp"), (56, "p"), (72, "mp"), (88, "mf"), (104, "f"), (999, "ff")]

PLANTILLAS = {
    "violin-piano": [("violin", "Violín", "Vl.", "violin", "treble", "c'")],
    "violonchelo-piano": [("cello", "Violonchelo", "Vc.", "cello", "bass", "c")],
}
PIANO = [("piano-der", "treble", "c'"), ("piano-izq", "bass", "c")]


# ---------------------------------------------------------------------------------------------------------------
# Tonalidad y nombres de las notas

def leer_tonalidad(texto: str) -> tuple[str, int, bool]:
    """«la menor», «mi♭ mayor», «fa# menor» → (letra, alteración, menor)."""
    t = texto.strip().lower().replace("mayor", " mayor").replace("menor", " menor").split()
    raiz, modo = t[0], t[-1]
    for nombre, letra in sorted(NOMBRE_TONICA.items(), key=lambda x: -len(x[0])):
        if raiz.startswith(nombre):
            resto = raiz[len(nombre):] or (t[1] if len(t) > 2 else "")
            return letra, ALT_TEXTO.get(resto, 0), modo.startswith("men")
    raise ValueError(f"tonalidad no reconocida: {texto}")


def escala(letra: str, alt: int, menor: bool) -> list[tuple[str, int]]:
    pasos = [0, 2, 3, 5, 7, 8, 10] if menor else [0, 2, 4, 5, 7, 9, 11]
    i0, pc0 = LETRAS.index(letra), (PC_LETRA[letra] + alt) % 12
    out = []
    for k in range(7):
        l = LETRAS[(i0 + k) % 7]
        a = (pc0 + pasos[k] - PC_LETRA[l] + 6) % 12 - 6
        out.append((l, a))
    return out


# Cromáticas por grado (semitonos sobre la tónica → grado alterado, 0 = I): en mayor, ♯I, ♭III, ♯IV, ♭VI y ♭VII (las
# sensibles de las secundarias y los préstamos del menor); en menor, ♭II (napolitana), ♯III (la 3.ª de picardía) y
# ♯IV; la 6.ª y la 7.ª elevadas del menor, aparte.
CROMATICAS = {False: {1: (0, 1), 3: (2, -1), 6: (3, 1), 8: (5, -1), 10: (6, -1)},
              True: {1: (1, -1), 4: (2, 1), 6: (3, 1), 9: (5, 1), 11: (6, 1)}}


def tabla_nombres(letra: str, alt: int, menor: bool) -> dict[int, tuple[str, int]]:
    """Nombre (letra, alteración) de cada clase de altura en la tonalidad: las diatónicas, tal cual; las cromáticas,
    como el grado alterado de `CROMATICAS` (en re mayor, do natural y si♭; en la menor, sol♯, fa♯, si♭ y do♯)."""
    esc = escala(letra, alt, menor)
    tabla = {(PC_LETRA[l] + a) % 12: (l, a) for l, a in esc}
    pc0 = (PC_LETRA[letra] + alt) % 12
    for rel, (grado, d) in CROMATICAS[menor].items():
        pc = (pc0 + rel) % 12
        if pc not in tabla:
            l, a = esc[grado]
            tabla[pc] = (l, a + d)
    if not menor:                    # ♭VI o ♯V: la de alteración menor (en mi♭ mayor, si natural y no do♭)
        l5, a5 = esc[4]
        pc = (pc0 + 8) % 12
        if abs(a5 + 1) < abs(tabla[pc][1]):
            tabla[pc] = (l5, a5 + 1)
    return tabla


def nombre(midi: int, tabla: dict[int, tuple[str, int]], base: int) -> str:
    """Nombre LilyPond en \\fixed (base: octava de la letra sin marcas; 4 para c', 3 para c)."""
    l, a = tabla[midi % 12]
    octava = (midi - a) // 12 - 1
    d = octava - base
    suf = SUFIJO[a][1:] if l in VOCAL and a < 0 else SUFIJO[a]
    return l + suf + ("'" * d if d > 0 else "," * -d)


# ---------------------------------------------------------------------------------------------------------------
# Duraciones

VALORES = [(F(6), "1."), (F(4), "1"), (F(3), "2."), (F(2), "2"), (F(3, 2), "4."), (F(1), "4"), (F(3, 4), "8."),
           (F(1, 2), "8"), (F(3, 8), "16."), (F(1, 4), "16"), (F(1, 8), "32")]


def _pot2(v: F) -> F:
    p = F(1, 8)
    while p * 2 <= v:
        p *= 2
    return p


def trocear(pos: F, dur: F, pulso: F) -> list[tuple[F, str]]:
    """Parte una duración que no cruza la barra en valores escribibles (pos: dentro del compás). Un valor con
    puntillo, solo alineado a su valor sin puntillo o al pulso; uno sin puntillo, alineado a sí mismo, al pulso, o
    hasta la negra en cualquier semicorchea (la síncopa corta: 16 8 16)."""
    out = []
    while dur > 0:
        for v, txt in VALORES:
            if v > dur:
                continue
            al_pulso = pos % pulso == 0 and v % pulso == 0
            if txt.endswith("."):
                ok = pos % _pot2(v) == 0 or al_pulso
            else:
                ok = pos % v == 0 or al_pulso or (v <= 1 and pos % F(1, 4) == 0)
            if ok:
                out.append((v, txt))
                pos += v
                dur -= v
                break
        else:                                               # fuera de la rejilla de semicorcheas
            v = min(dur, F(1, 8))
            out.append((v, "32"))
            pos += v
            dur -= v
    return out


# ---------------------------------------------------------------------------------------------------------------
# Voces

def capas(notas: list[tuple[int, F, F]], max_capas: int = 3) -> list[list[tuple[F, F, list[int]]]]:
    """Reparte las notas en voces sin solapes: cada voz, una lista de acordes (inicio, duración, alturas)."""
    voces: list[list[tuple[F, F, list[int]]]] = []
    for m, ini, dur in sorted(notas, key=lambda x: (x[1], -x[0])):
        hecho = False
        for v in voces:                                     # mismo ataque y misma duración: acorde
            if v and v[-1][0] == ini and v[-1][1] == dur:
                v[-1][2].append(m)
                hecho = True
                break
        if hecho:
            continue
        for v in voces:
            if not v or v[-1][0] + v[-1][1] <= ini:
                v.append((ini, dur, [m]))
                hecho = True
                break
        if hecho:
            continue
        if len(voces) < max_capas:
            voces.append([(ini, dur, [m])])
        else:                                               # se funde en el acorde que suena
            v = min(voces, key=lambda v: abs(v[-1][0] - ini))
            v[-1][2].append(m)
    return voces


def escribir_voz(voz, compases: list[tuple[F, F]], tabla, base: int, pulso: F, espaciador: bool,
                 dinamicas: dict[F, str]) -> list[str]:
    """Una línea por compás. `compases`: (inicio, longitud) de cada compás."""
    eventos = []                                            # (inicio, dur, alturas|None)
    t = compases[0][0]
    for ini, dur, alt in voz:
        if ini > t:
            eventos.append((t, ini - t, None))
        eventos.append((ini, dur, alt))
        t = ini + dur
    fin = compases[-1][0] + compases[-1][1]
    if t < fin:
        eventos.append((t, fin - t, None))
    lineas = []
    for n, (c0, largo) in enumerate(compases, 1):
        trozos = []
        for ini, dur, alt in eventos:
            a, b = max(ini, c0), min(ini + dur, c0 + largo)
            if a >= b:
                continue
            piezas = trocear(a - c0, b - a, pulso)
            for k, (v, txt) in enumerate(piezas):
                if alt is None:
                    tok = ("s" if espaciador else "r") + txt
                else:
                    ns = [nombre(m, tabla, base) for m in sorted(set(alt))]
                    tok = (ns[0] if len(ns) == 1 else "<" + " ".join(ns) + ">") + txt
                    if k == 0 and a == ini and ini in dinamicas:
                        tok += "\\" + dinamicas[ini]
                    ligada = k < len(piezas) - 1 or b < ini + dur
                    if ligada:
                        tok += "~"
                trozos.append(tok)
        lineas.append(f"  {' '.join(trozos)} |".ljust(58) + f"% c. {n}")
    return lineas


# ---------------------------------------------------------------------------------------------------------------
# Lector de MIDI (formato 0 y 1)

def _vlq(d: bytes, i: int) -> tuple[int, int]:
    v = 0
    while True:
        b = d[i]
        i += 1
        v = (v << 7) | (b & 0x7F)
        if not b & 0x80:
            return v, i


def leer_midi(ruta: Path) -> dict:
    d = ruta.read_bytes()
    if d[:4] != b"MThd":
        raise ValueError("no es un MIDI")
    _, ntr, ppq = struct.unpack(">HHH", d[8:14])
    i, pistas, info = 14, [], {"tempo": None, "compas": None, "ppq": ppq}
    for _ in range(ntr):
        assert d[i:i + 4] == b"MTrk"
        largo = struct.unpack(">I", d[i + 4:i + 8])[0]
        j, fin, t, estado = i + 8, i + 8 + largo, 0, 0
        abiertas: dict[tuple[int, int], list[tuple[int, int]]] = {}
        p = {"nombre": "", "programa": None, "notas": []}
        while j < fin:
            dt, j = _vlq(d, j)
            t += dt
            b = d[j]
            if b == 0xFF:
                tipo, (n, j2) = d[j + 1], _vlq(d, j + 2)
                datos = d[j2:j2 + n]
                if tipo == 0x03:
                    p["nombre"] = datos.decode("latin-1")
                elif tipo == 0x51 and info["tempo"] is None:
                    info["tempo"] = 60_000_000 / int.from_bytes(datos, "big")
                elif tipo == 0x58 and info["compas"] is None:
                    info["compas"] = f"{datos[0]}/{2 ** datos[1]}"
                j = j2 + n
                continue
            if b in (0xF0, 0xF7):
                n, j2 = _vlq(d, j + 1)
                j = j2 + n
                continue
            if b & 0x80:
                estado = b
                j += 1
            tipo, canal = estado & 0xF0, estado & 0x0F
            if tipo in (0xC0, 0xD0):
                if tipo == 0xC0 and p["programa"] is None:
                    p["programa"] = d[j]
                j += 1
                continue
            a1, a2 = d[j], d[j + 1]
            j += 2
            if tipo == 0x90 and a2 > 0:
                abiertas.setdefault((canal, a1), []).append((t, a2))
            elif tipo == 0x80 or (tipo == 0x90 and a2 == 0):
                pila = abiertas.get((canal, a1))
                if pila:
                    t0, vel = pila.pop(0)
                    p["notas"].append((a1, t0, t - t0, vel))
        pistas.append(p)
        i = fin
    info["pistas"] = pistas
    return info


def elegir_pista(pistas: list[dict], clave: str) -> dict:
    if clave.isdigit():
        return pistas[int(clave)]
    for p in pistas:
        if clave.lower() in p["nombre"].lower():
            return p
    raise KeyError(f"no hay pista «{clave}»: {[p['nombre'] for p in pistas]}")


def midi_a_json(ruta: Path, partes: list[str], rejilla: F, corte: int, por_velocidad: bool, compas: str | None,
                largo_compas: F | None = None, legato: bool = True) -> dict:
    info = leer_midi(ruta)
    ppq = info["ppq"]

    def q(ticks: int) -> F:
        return F(round(F(ticks, ppq) / rejilla)) * rejilla

    out: dict = {"partes": {}, "dinamicas": {}, "compas": compas or info["compas"] or "4/4",
                 "tempo": round(info["tempo"] or 100)}
    num, den = (int(x) for x in out["compas"].split("/"))
    lc = largo_compas or F(num * 4, den)
    for spec in partes:
        nombre_parte, clave = spec.split("=", 1)
        p = elegir_pista(info["pistas"], clave)
        notas = []
        for m, t0, dt, vel in p["notas"]:
            ini, dur = q(t0), max(q(t0 + dt) - q(t0), rejilla)
            notas.append((m, ini, dur, vel))
        if legato:                       # la interpretación acorta las notas: se rellena el hueco pequeño
            import bisect                # hasta el ataque siguiente o el pulso siguiente, lo que llegue antes
            ataques = sorted({n[1] for n in notas})
            pulso = F(3, 2) if den == 8 and num % 3 == 0 else F(4, den)
            rellenas = []
            for m, ini, dur, vel in notas:
                fin = ini + dur
                k = bisect.bisect_right(ataques, ini)
                sig = ataques[k] if k < len(ataques) else None
                tope = -(-fin // pulso) * pulso
                if sig is not None and sig < tope:
                    tope = sig
                if 0 < tope - fin <= max(rejilla, dur / 5):
                    dur = tope - ini
                rellenas.append((m, ini, dur, vel))
            notas = rellenas
        destinos = ({"piano-der": [n for n in notas if n[0] >= corte], "piano-izq": [n for n in notas if n[0] < corte]}
                    if nombre_parte == "piano" else {nombre_parte: notas})
        for k, ns in destinos.items():
            out["partes"].setdefault(k, []).extend([[m, str(i), str(d)] for m, i, d, _ in ns])
            if por_velocidad and ns:
                dyn, previa = [], None
                por_compas: dict[int, list[tuple[F, int]]] = {}
                for m, i, d, v in ns:
                    por_compas.setdefault(int(i // lc), []).append((i, v))
                for c in sorted(por_compas):
                    vs = sorted(v for _, v in por_compas[c])
                    med = vs[len(vs) // 2]
                    nivel = next(nv for lim, nv in NIVELES if med < lim)
                    if nivel != previa:
                        dyn.append([str(min(i for i, _ in por_compas[c])), nivel])
                        previa = nivel
                out["dinamicas"][k] = dyn
    return out


# ---------------------------------------------------------------------------------------------------------------
# Ensamblaje

def a_ly(datos: dict) -> str:
    plantilla = datos.get("plantilla", "violin-piano")
    letra, alt, menor = leer_tonalidad(datos["tonalidad"])
    tabla = tabla_nombres(letra, alt, menor)
    num, den = (int(x) for x in datos["compas"].split("/"))
    largo = F(num * 4, den)
    pulso = F(3, 2) if den == 8 and num % 3 == 0 else F(4, den)
    anac = F(str(datos.get("anacrusa", 0)))
    partes = {k: [(int(m), F(str(i)), F(str(d))) for m, i, d in v] for k, v in datos["partes"].items()}
    fin = max(i + d for v in partes.values() for _, i, d in v)
    compases = [(F(0), anac)] if anac else []
    t = anac
    while t < fin:
        compases.append((t, largo))
        t += largo
    dinam = {k: {F(str(i)): nv for i, nv in v} for k, v in datos.get("dinamicas", {}).items()}

    def bloque(var: str, notas, base_txt: str) -> list[str]:
        base = 4 if base_txt == "c'" else 3
        voces = capas(notas) or [[]]
        lineas = []
        nombres = []
        for k, voz in enumerate(voces):
            v = f"{var}{'Uno Dos Tres'.split()[k]}"
            nombres.append(v)
            lineas.append(f"{v} = \\fixed {base_txt} {{")
            lineas += escribir_voz(voz, compases, tabla, base, pulso, espaciador=k > 0,
                                   dinamicas=dinam.get(var_parte[var], {}) if k == 0 else {})
            lineas.append("}")
            lineas.append("")
        return lineas, nombres

    clave_ly = letra + (SUFIJO[alt][1:] if letra in VOCAL and alt < 0 else SUFIJO[alt])
    global_ = ["global = {", f"  \\key {clave_ly} \\{'minor' if menor else 'major'}", f"  \\time {num}/{den}"]
    if anac:
        global_.append(f"  \\partial {trocear(F(0), anac, pulso)[0][1]}")
    global_.append("}")
    total = sum((c[1] for c in compases), F(0)) / 4
    marcas = ["marcas = {", f"  \\tempo \"{datos.get('indicacion', '')}\" {datos.get('unidad', '4')} = {datos.get('tempo', 100)}",
              f"  s1*{total.numerator}/{total.denominator}", "  \\bar \"|.\"", "}"]
    cuerda = PLANTILLAS[plantilla][0]
    var_parte = {"cuerda": cuerda[0], "pianoDer": "piano-der", "pianoIzq": "piano-izq"}
    cuerpo = []
    vars_staff = {}
    for var, parte, base in (("cuerda", cuerda[0], cuerda[5]), ("pianoDer", "piano-der", "c'"),
                             ("pianoIzq", "piano-izq", "c")):
        lineas, nombres = bloque(var, partes.get(parte, []), base)
        cuerpo += [f"% --- {parte} " + "-" * 60] + lineas
        vars_staff[var] = nombres
    nombre_cuerda = "violin" if cuerda[0] == "violin" else "cello"

    def ensamblar(var: str, clef: str) -> str:
        ns = vars_staff[var]
        musica = " \\\\ ".join(f"\\{n}" for n in ns)
        return f"{{ \\clef {clef} \\global " + (f"<< {musica} >>" if len(ns) > 1 else musica) + " }"

    titulo = datos.get("titulo", "Sin título")
    sub = "para violín y piano" if nombre_cuerda == "violin" else "para violonchelo y piano"
    texto = [
        '\\version "2.24.4"', '\\include "compositor.ly"', "",
        "% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).", "",
        "\\header {", f'  title = "{titulo}"', f'  subtitle = "{sub}"', '  composer = ""', "  tagline = ##f", "}", "",
        "\\paper { #(set-paper-size \"a4\") }", "", *global_, "", *marcas, "", *cuerpo,
        f"{nombre_cuerda} = {ensamblar('cuerda', cuerda[4])}",
        f"pianoDer = {ensamblar('pianoDer', 'treble')}",
        f"pianoIzq = {ensamblar('pianoIzq', 'bass')}", "",
        "partitura = <<",
        f'  \\new Staff = "{nombre_cuerda}" \\with {{ instrumentName = "{cuerda[1]}" shortInstrumentName = "{cuerda[2]}" '
        f'midiInstrument = "{cuerda[3]}" }} << \\marcas \\{nombre_cuerda} >>',
        '  \\new PianoStaff = "piano" \\with { instrumentName = "Piano" shortInstrumentName = "Pno." } <<',
        '    \\new Staff = "piano-der" \\with { midiInstrument = "acoustic grand" } \\pianoDer',
        '    \\new Staff = "piano-izq" \\with { midiInstrument = "acoustic grand" } \\pianoIzq',
        "  >>", ">>", "",
        "audio = <<",
        f'  \\new Staff = "{nombre_cuerda}" \\with {{ midiInstrument = "{cuerda[3]}" }} << \\marcas \\{nombre_cuerda} >>',
        '  \\new Staff = "piano-der" \\with { midiInstrument = "acoustic grand" } \\pianoDer',
        '  \\new Staff = "piano-izq" \\with { midiInstrument = "acoustic grand" } \\pianoIzq',
        ">>", "",
        "\\score { \\partitura \\layout { \\numerosDeCompas } }",
        "\\score { \\articulate \\audio \\midi { } }", ""]
    return "\n".join(texto)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", help=".json de notas o .mid")
    ap.add_argument("-o", "--salida", required=True)
    ap.add_argument("--plantilla", choices=sorted(PLANTILLAS))
    ap.add_argument("--tonalidad")
    ap.add_argument("--compas")
    ap.add_argument("--tempo", type=int)
    ap.add_argument("--indicacion")
    ap.add_argument("--titulo")
    ap.add_argument("--anacrusa", default=None, help="en negras")
    ap.add_argument("--parte", action="append", default=[], help="MIDI: pentagrama=pista (violin=1, piano=2…)")
    ap.add_argument("--rejilla", default="1/4", help="MIDI: rejilla de cuantización en negras")
    ap.add_argument("--corte", type=int, default=60, help="MIDI: altura que separa las dos manos del piano")
    ap.add_argument("--dinamicas-velocidad", action="store_true")
    ap.add_argument("--sin-legato", action="store_true", help="MIDI: no rellenar los huecos pequeños entre notas")
    ap.add_argument("--json", help="MIDI: guarda también las notas cuantizadas en este .json")
    a = ap.parse_args(argv)
    ent = Path(a.entrada)
    if ent.suffix.lower() in (".mid", ".midi"):
        if not a.parte:
            info = leer_midi(ent)
            for k, p in enumerate(info["pistas"]):
                print(f"pista {k}: «{p['nombre']}» programa {p['programa']} · {len(p['notas'])} notas")
            print("Indica las pistas con --parte.")
            return 2
        datos = midi_a_json(ent, a.parte, F(a.rejilla), a.corte, a.dinamicas_velocidad, a.compas,
                            legato=not a.sin_legato)
    else:
        datos = json.loads(ent.read_text(encoding="utf-8"))
    for campo in ("plantilla", "tonalidad", "compas", "tempo", "indicacion", "titulo", "anacrusa"):
        v = getattr(a, campo)
        if v is not None:
            datos[campo] = v
    if "tonalidad" not in datos:
        ap.error("falta la tonalidad (--tonalidad «la menor»)")
    if a.json:
        Path(a.json).write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    Path(a.salida).write_text(a_ly(datos), encoding="utf-8")
    print(a.salida)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Prepara los pastiches de acompañamiento («armonización sin alma»): elige los fragmentos, saca la
melodía real del maestro y escribe, por pieza, el plan (carácter, tempo, instrumentos) y la plantilla
LilyPond con la melodía ya escrita y los pentagramas del acompañamiento vacíos.

    python -I docs/investigacion/discriminador-armonia-capas/preparar.py --revisar      # candidatos
    python -I docs/investigacion/discriminador-armonia-capas/preparar.py               # escribe pastiches/ACnn/

La clave (qué original hay detrás de cada ACnn) va en datos/clave.json: el compositor no la lee.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import tomllib
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capas as K  # noqa: E402
import comun as C  # noqa: E402

EPS = C.EPS

# Originales: del corpus, con melodía acompañada; ninguno con ficha en references/lecturas/ ni usado por el
# discriminador de superficie (datos/clave*.json de su carpeta). Ver el informe, §1.
SELECCION = [
    # lentos
    "chopin-op9-1", "chopin-op27-2", "chopin-op28-15", "schubert-d899-3", "beethoven-op13-2", "mozart-k545-2",
    "mozart-k331-tema", "schumann-op15-4", "haydn-op76-3-2", "schumann-op68-3", "grieg-op46-2-pf",
    "handel-hwv370-3", "chaikovski-op39-1",
    # moderados
    "mozart-k421-1", "mozart-k387-2", "schubert-d935-3", "chaikovski-op59", "schumann-op15-2", "schubert-d899-1",
    # rápidos
    "beethoven-op18-4-1", "beethoven-op18-4-4", "haydn-op76-2-4", "mozart-k387-1", "schumann-op68-16",
    "chopin-op28-24", "beethoven-op2-1-4", "beethoven-op129", "mozart-k457-3", "schubert-d935-4",
    "mendelssohn-op19-5",
]

ERA = {"J. S. Bach": "barroco", "G. F. Händel": "barroco", "A. Vivaldi": "barroco",
       "J. Haydn": "clásico", "W. A. Mozart": "clásico", "L. van Beethoven": "clásico (Beethoven temprano y medio)",
       "F. Schubert": "romántico temprano", "F. Mendelssohn": "romántico", "R. Schumann": "romántico",
       "F. Chopin": "romántico", "J. Field": "romántico temprano", "J. Brahms": "romántico tardío",
       "P. I. Chaikovski": "romántico", "E. Grieg": "romántico", "A. Dvořák": "romántico"}

LILY_NOTA = {"C": "c", "D": "d", "E": "e", "F": "f", "G": "g", "A": "a", "B": "b"}


def corpus_cfgs() -> dict[str, dict]:
    datos = tomllib.loads((C.RAIZ / "repertorio" / "corpus.toml").read_text(encoding="utf-8"))
    cfg = {c["id"]: dict(c) for c in datos["pieza"]}
    amp = tomllib.loads((C.RAIZ / "repertorio" / "corpus" / "ampliado.toml").read_text(encoding="utf-8"))
    for o in amp.get("obra", []):
        if o["id"] in cfg:
            for k in ("tipo", "tempo", "compositor", "titulo", "inst"):
                cfg[o["id"]].setdefault(k, o.get(k))
    return cfg


def cargar_cfg(c: dict) -> C.Pieza:
    return K.cargar(C.RAIZ / c["ly"], c["tonalidad"], str(c.get("pulso", "4")), list(c["melodia"]), c["id"],
                    meta={"cfg": c["id"]})


def tipo_textura(c: dict) -> str:
    inst = c.get("inst") or ""
    if inst == "cuarteto":
        return "cuarteto"
    if inst in ("vn-pf", "vc-pf", "cuarteto-pf"):
        return "solista-piano"
    return "piano"


def elegir_fragmento(p: C.Pieza) -> tuple[int, int]:
    a = C.primer_compas_con_melodia(p)
    n = max(16, C.compases_fragmento(p.L))
    if p.largo[a] < p.L - EPS:          # el primero es una anacrusa: no cuenta
        n += 1
    b = C.fin_de_frase(p, min(a + n - 1, p.compases[-1]), holgura=4)
    b = min(b, p.compases[-1], a + 33)
    return a, b


# --------------------------------------------------------------------------- LilyPond

def lily_altura(midi: int, orto: dict[int, str]) -> str:
    nombre = C.nombre_nota(midi, orto)          # p. ej. F#4
    letra, resto = nombre[0], nombre[1:]
    alt = resto.rstrip("-0123456789")
    octava = int(resto[len(alt):])
    base = LILY_NOTA[letra] + "is" * alt.count("#") + "es" * alt.count("b")
    marcas = octava - 4
    return base + ("'" * marcas if marcas > 0 else "," * -marcas)


_SIMPLES = []
for den in (1, 2, 4, 8, 16, 32, 64):
    _SIMPLES.append((Fraction(1, den), f"{den}"))
    _SIMPLES.append((Fraction(3, 2 * den), f"{den}."))
    _SIMPLES.append((Fraction(7, 4 * den), f"{den}.."))
_SIMPLES.sort(key=lambda x: -x[0])


def fr(x: float) -> Fraction:
    return Fraction(x).limit_denominator(768)


def duraciones(d: Fraction) -> list[str]:
    """Una duración como figuras de LilyPond (ligadas si hace falta; las de tresillo, escaladas)."""
    for v, tok in _SIMPLES:
        if v == d:
            return [tok]
    if (d * 64).denominator == 1:
        res, resto = [], d
        while resto > 0:
            v, tok = next((v, t) for v, t in _SIMPLES if v <= resto and not t.endswith(".."))
            res.append(tok)
            resto -= v
        return res
    for den in (4, 8, 16, 2, 32, 1):
        r = d * den
        if Fraction(1, 2) <= r <= Fraction(3, 2):
            return [f"{den}*{r.numerator}/{r.denominator}"]
    return [f"1*{d.numerator}/{d.denominator}"]


def compas_txt(L: float, u: float) -> str:
    n = round(L / u)
    if abs(u - 0.375) < EPS:
        return f"{3 * n}/8"
    if abs(u - 0.75) < EPS:
        return f"{3 * n}/4"
    if abs(u - 0.1875) < EPS:
        return f"{3 * n}/16"
    den = round(1 / u)
    return f"{n}/{den}"


def melodia_ly(f: C.Pieza, orto: dict[int, str], anac: bool) -> list[str]:
    """Un compás por línea, con «|  % c. N». Si hay anacrusa, es el c. 0."""
    lineas = []
    cs = f.compases
    mel = sorted(f.mel, key=lambda n: n.t)
    tramos = []
    if f.t0 < f.inicio[cs[0]] - EPS:            # anacrusa antes del primer compás
        tramos.append((fr(f.t0), fr(f.inicio[cs[0]])))
    for c in cs:
        tramos.append((fr(f.inicio[c]), fr(f.inicio[c] + f.largo[c])))
    for i, (ini, fin) in enumerate(tramos):
        num = i if anac else i + 1
        toks = []
        cur = ini
        for n in mel:
            t, e = fr(n.t), fr(n.fin)
            if e <= ini or t >= fin:
                continue
            a = max(t, ini)
            b = min(e, fin)
            if a > cur:
                toks += ["r" + x for x in duraciones(a - cur)]
            ds = duraciones(b - a)
            h = lily_altura(n.midi, orto)
            for k, x in enumerate(ds):
                liga = "~" if (k < len(ds) - 1 or e > fin) else ""
                toks.append(h + x + liga)
            cur = b
        if cur < fin:
            toks += ["r" + x for x in duraciones(fin - cur)]
        lineas.append("  " + " ".join(toks) + f" |  % c. {num}")
    return lineas


INSTR_TXT = {"violin": "violín", "violin1": "violín 1", "cello": "violonchelo", "piano-der": "piano (mano derecha)",
             "piano-med": "piano"}


def orto_de(p: C.Pieza, ton_txt: str) -> dict[int, str]:
    """Ortografía de la tonalidad; sol bemol mayor se escribe en bemoles (comun la daría en fa sostenido)."""
    if "sol bemol" in ton_txt and p.mayor:
        guardado = C.TONICA_LETRA[6]
        C.TONICA_LETRA[6] = ("G", -1)
        try:
            return C.ortografia(p.tonica, p.mayor)
        finally:
            C.TONICA_LETRA[6] = guardado
    return C.ortografia(p.tonica, p.mayor)


def plantilla(codigo: str, c: dict, f: C.Pieza, p: C.Pieza) -> tuple[str, str, dict]:
    orto = orto_de(p, c["tonalidad"])
    textura = tipo_textura(c)
    recogida = f.t0 < f.inicio[f.compases[0]] - EPS
    anac = recogida or f.largo[f.compases[0]] < p.L - EPS
    n_comp = len(f.compases) - (1 if anac and not recogida else 0)
    largo_anac = (f.inicio[f.compases[0]] - f.t0) if recogida else f.largo[f.compases[0]]
    compas = compas_txt(p.L, p.u)
    mel_inst = f.meta["melodia"][0]
    clave_lily = f"\\key {lily_altura(60 + (p.tonica - 0) % 12, orto).rstrip(chr(39)).rstrip(',')} \\{'major' if p.mayor else 'minor'}"
    altos = [n.midi for n in f.mel]
    clef = "bass" if mel_inst == "cello" or statistics_median(altos) < 57 else "treble"
    tempo_n = int(c.get("tempo_negra", 90))
    marca = (c.get("tempo") or "").split(",")[0].strip()
    tempo = f'\\tempo "{marca}" 4 = {tempo_n}' if marca and "=" not in marca else f"\\tempo 4 = {tempo_n}"
    partial = f"  \\partial {duraciones(fr(largo_anac))[0]}\n" if anac else ""
    vacios = [f"  % c. {i}" for i in range(0 if anac else 1, n_comp + 1)]
    mel_lineas = melodia_ly(f, orto, anac)
    if textura == "cuarteto":
        pent = [("violin2", "treble", "violin", "violín 2"), ("viola", "alto", "viola", "viola"),
                ("cello", "bass", "cello", "violonchelo")]
        mel_nombre, mel_midi = "violín 1", "violin"
    else:
        pent = [("piano-der", "treble", "acoustic grand", "piano, mano derecha"),
                ("piano-izq", "bass", "acoustic grand", "piano, mano izquierda")]
        if textura == "piano":
            mel_nombre, mel_midi = "piano, mano derecha (la voz de arriba)", "acoustic grand"
        else:
            mel_nombre = "violonchelo" if mel_inst == "cello" else "violín"
            mel_midi = "cello" if mel_inst == "cello" else "violin"
    var = {"piano-der": "pianoDer", "piano-izq": "pianoIzq", "violin2": "violinDos", "viola": "viola",
           "cello": "cello"}
    bloques = []
    for nombre, cl, midi, txt in pent:
        octava = "c'" if cl == "treble" else "c"
        bloques.append(f"""{var[nombre]} = \\fixed {octava} {{
  \\clef {cl} \\global
{chr(10).join(vacios)}
  \\bar "|."
}}
""")
    staffs = "\n".join(f'    \\new Staff = "{n}" \\with {{ midiInstrument = "{m}" }} \\{var[n]}' for n, _, m, _ in pent)
    ly = f"""\\version "2.24.4"
% Pieza {codigo}. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {{
  {clave_lily}
  \\time {compas}
{partial}}}

melodia = \\fixed c' {{
  \\clef {clef} \\global {tempo}
{chr(10).join(mel_lineas)}
  \\bar "|."
}}

{chr(10).join(bloques)}
\\score {{
  <<
    \\new Staff = "melodia" \\with {{ midiInstrument = "{mel_midi}" }} \\melodia
{staffs}
  >>
  \\layout {{ }}
  \\midi {{ }}
}}
"""
    era = ERA.get(c.get("compositor", ""), "clásico-romántico")
    if textura == "cuarteto":
        acomp_txt = ("cuarteto de cuerda: la melodía es del violín 1; tú escribes el violín 2, la viola y el "
                     "violonchelo (pentagramas «violin2», «viola» y «cello»).")
    elif textura == "piano":
        acomp_txt = ("piano solo: la melodía es la voz de arriba de la mano derecha y está en su propio pentagrama "
                     "para que no la toques. En «piano-der» escribe lo que la mano derecha añade por debajo de la "
                     "melodía (puede quedar en silencio, con `s` o `r`), y en «piano-izq», la mano izquierda. "
                     "Nada del acompañamiento debe sonar por encima de la melodía.")
    else:
        acomp_txt = (f"{mel_nombre} y piano: la melodía es del {mel_nombre}; tú escribes el piano "
                     "(«piano-der» y «piano-izq»).")
    plan = f"""# Pieza {codigo}: acompañamiento

Melodía de una obra real, sin título ni autor. La melodía ya está escrita en la plantilla y no se toca:
tú escribes la armonía, el bajo y el acompañamiento.

## Carácter

- Estilo: {era}.
- Género: {c.get('tipo') or '—'}; carácter {c.get('caracter', '—')}.
- Tempo: {marca or '—'}, negra ≈ {tempo_n}.
- Tonalidad: {c['tonalidad']}. Compás: {compas}.{' Empieza con una anacrusa (c. 0).' if anac else ''}
- Extensión: {n_comp} compases{' más la anacrusa' if anac else ''}.
- Instrumentos: {acomp_txt}

## Encargo

Escribe el acompañamiento como lo haría un buen compositor del estilo: la mejor música que sepas.
"""
    info = {"codigo": codigo, "original": c["id"], "compases": list(f.meta["compases"]), "n_compases": n_comp,
            "anacrusa": anac, "recogida": recogida, "tonalidad": c["tonalidad"], "pulso": str(c.get("pulso", "4")), "textura": textura,
            "pentagramas": [x[0] for x in pent], "caracter": c.get("caracter")}
    return plan, ly, info


def statistics_median(xs):
    s = sorted(xs)
    return s[len(s) // 2] if s else 60


def revisar(cfgs, ids):
    for pid in ids:
        c = cfgs[pid]
        try:
            p = cargar_cfg(c)
        except SystemExit as e:
            print(pid, "NO CARGA", e)
            continue
        a, b = elegir_fragmento(p)
        f = p.fragmento(a, b)
        orto = C.ortografia(p.tonica, p.mayor)
        nc = len(f.compases)
        cruces = 0
        for n in f.mel:
            if any(m.t <= n.t + EPS < m.fin - EPS + EPS and m.midi > n.midi for m in f.armonia):
                cruces += 1
        con_mel = len({f.compas_de(n.t) for n in f.mel})
        largos = {round(f.largo[x], 4) for x in f.compases}
        print(f"{pid:24s} c.{a}-{b} ({nc}) L={p.L:g} u={p.u:g} largos={sorted(largos)} mel/c={len(f.mel)/nc:.1f} "
              f"acomp/c={len(f.armonia)/nc:.1f} cruces={cruces/len(f.mel):.2f} con_mel={con_mel}/{nc} {c.get('inst')}")
        print("   ", " ".join(C.nombre_nota(n.midi, orto) for n in f.mel[:24]))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--revisar", nargs="*")
    ap.add_argument("--rehacer", action="store_true", help="pisa los ACnn.ly (solo antes de componer)")
    a = ap.parse_args(argv)
    cfgs = corpus_cfgs()
    if a.revisar is not None:
        revisar(cfgs, a.revisar or SELECCION)
        return 0
    orden = list(SELECCION)
    random.Random(20261215).shuffle(orden)
    clave = {}
    for i, pid in enumerate(orden, 1):
        codigo = f"AC{i:02d}"
        c = cfgs[pid]
        p = cargar_cfg(c)
        x, y = elegir_fragmento(p)
        f = p.fragmento(x, y)
        plan, ly, info = plantilla(codigo, c, f, p)
        d = C.AQUI / "pastiches" / codigo
        d.mkdir(parents=True, exist_ok=True)
        (d / "plan.md").write_text(plan, encoding="utf-8")
        pl = d / f"{codigo}.ly"
        if not pl.exists() or a.rehacer:
            pl.write_text(ly, encoding="utf-8")
        (d / f"{codigo}-plantilla.ly").write_text(ly, encoding="utf-8")
        clave[codigo] = info
        print(codigo, pid, x, y, info["n_compases"], info["textura"])
    datos = K.AQUI / "datos"
    datos.mkdir(exist_ok=True)
    (datos / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

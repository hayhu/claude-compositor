"""Prepara los pastiches «sin alma»: elige los fragmentos, escribe el plan (forma, cifrado compás a
compás y carácter, sin ninguna nota de la melodía) y la plantilla LilyPond que rellena el compositor.

    python -I docs/investigacion/discriminador-superficie/preparar.py            # escribe pastiches/PSnn/
    python -I docs/investigacion/discriminador-superficie/preparar.py --ver ID   # solo muestra el plan

La clave (qué original hay detrás de cada PSnn) va en datos/clave.json: el compositor no la lee.
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402

EPS = C.EPS

# Originales: del corpus ampliado, con melodía y acompañamiento separados; ninguno citado en
# references/lecturas/ ni en obra-completa.md, ni usado en el experimento 1 (Arioso, Sicilienne,
# op. 75/1), ni con lectura propia. Se evitan los temas más célebres, que el compositor reconocería.
SELECCION = [
    # lentos
    "handel-hwv361-1", "bach-bwv1017-3", "mozart-k379-adagio", "mozart-k421-2", "mendelssohn-op30-6",
    "chopin-op72-1", "field-nocturno-h37", "beethoven-op79-2", "beethoven-op31-2-2", "brahms-op118-2",
    "chaikovski-op37-1",
    # moderados
    "schumann-op68-1", "chopin-op6-1", "schubert-d935-2", "beethoven-op2-1-3", "haydn-hobxvi27-2",
    "mozart-k331-menuetto", "beethoven-op90-2", "mozart-k421-3",
    # rápidos
    "handel-hwv370-4", "haydn-hobxvi27-1", "haydn-hobxvi27-3", "beethoven-op79-1", "beethoven-op2-1-1",
    "chaikovski-op37-2", "handel-hwv361-2",
]

# Validación del modelo congelado (14-12-2026, segunda tanda): originales que no se usaron en el
# entrenamiento. PV = pastiche normal (mismo procedimiento); PI = pastiche «informado» (el mismo plan
# más la guía de superficie), sobre los 8 primeros.
VALIDACION = [
    "handel-hwv370-1", "mozart-k478-2", "mozart-k387-3", "beethoven-op59-3-2", "haydn-op76-2-2",
    "beethoven-op18-4-3", "handel-hwv361-4", "mendelssohn-op85-1",
    "mozart-k379-allegro", "beethoven-op49-1-1", "schumann-op68-18", "schumann-op68-26",
]
INFORMADOS = VALIDACION[:8]

GUIA = """
## Guía de superficie

Así escriben la melodía los maestros, según un análisis de 170 obras del repertorio. Síguela al
escribir, sin dejar de cumplir el plan.

1. **Repetir cuando la armonía se repite.** Si el cifrado de un compás o de una frase vuelve igual,
   la primera opción es repetir la melodía tal cual, o transportada si el cifrado vuelve transportado.
   La variación se gana: no es lo normal.
2. **La nota repetida.** Usa la misma altura dos o tres veces seguidas, como impulso rítmico y como
   llegada.
3. **El arpegio, con intención.** No dibujes cada acorde por terceras. La línea va por grados con
   adornos (apoyaturas, notas de paso, bordaduras), y el arpegio, si lo hay, va en un sitio elegido.
4. **Pocos saltos, pero amplios.** Mejor un salto de 5.ª, 6.ª u 8.ª de vez en cuando que muchos de 3.ª.
   Aprovecha todo el ámbito que da el plan.
5. **Respirar.** Corta la línea con un silencio o una nota larga cada 2–4 compases.
6. **La sorpresa, colocada.** Que casi todo sea previsible y que la sorpresa (una nota o un giro
   inesperados) sea rara y esté en su sitio.
7. **La densidad del plan.** No escribas más notas por compás que el original.
"""

ERA = {"J. S. Bach": "barroco", "G. F. Händel": "barroco", "A. Vivaldi": "barroco",
       "J. Haydn": "clásico", "W. A. Mozart": "clásico", "L. van Beethoven": "clásico (Beethoven temprano y medio)",
       "F. Schubert": "romántico temprano", "F. Mendelssohn": "romántico", "R. Schumann": "romántico",
       "F. Chopin": "romántico", "J. Field": "romántico temprano", "J. Brahms": "romántico tardío",
       "P. I. Chaikovski": "romántico", "E. Grieg": "romántico", "A. Dvořák": "romántico"}

INSTR = {"violin": "violín", "violin1": "violín", "solo": "violín", "cello": "violonchelo", "viola": "viola",
         "voz": "voz", "oboe1": "oboe", "piano-der": "piano, mano derecha", "piano-med": "piano"}
BAJO = {"piano-izq": "piano, mano izquierda", "cello": "violonchelo", "continuo": "bajo continuo",
        "down": "piano, mano izquierda"}

LILY_NOTA = {"C": "c", "D": "d", "E": "e", "F": "f", "G": "g", "A": "a", "B": "b"}


def lily(nombre: str) -> str:
    base = LILY_NOTA[nombre[0]]
    return base + "is" * nombre.count("#") + "es" * nombre.count("b")


def compas_txt(L: float, u: float) -> str:
    n = round(L / u)
    if abs(u - 0.375) < EPS:
        return f"{3 * n}/8"
    if abs(u - 0.75) < EPS:
        return f"{3 * n}/4"
    den = round(1 / u)
    return f"{n}/{den}"


def duracion_lily(d: float) -> str:
    for den in (1, 2, 4, 8, 16, 32):
        k = d * den
        if abs(k - round(k)) < 1e-6 and round(k) >= 1:
            return f"{den}*{round(k)}" if round(k) > 1 else f"{den}"
    return "16"


def tempo_txt(c: dict) -> str:
    t = c.get("tempo") or ""
    if "≈" in t or "=" in t:
        return t
    return f"{t + ', ' if t else ''}negra ≈ {c.get('tempo_negra', '—')}"


def corpus_cfgs() -> dict[str, dict]:
    from herramientas import esquemas as E
    cfg = {c["id"]: dict(c) for c in E.corpus()}
    amp = tomllib.loads((C.RAIZ / "repertorio" / "corpus" / "ampliado.toml").read_text(encoding="utf-8"))
    for o in amp.get("obra", []):
        if o["id"] in cfg:
            for k in ("tipo", "tempo", "compositor", "titulo"):
                cfg[o["id"]].setdefault(k, o.get(k))
    return cfg


def cargar_cfg(c: dict) -> C.Pieza:
    return C.cargar(C.RAIZ / c["ly"], c["tonalidad"], str(c.get("pulso", "4")), list(c["melodia"]),
                    list(c["bajo"]), c["id"], meta={"cfg": c["id"]})


def elegir_fragmento(p: C.Pieza) -> tuple[int, int]:
    a = C.primer_compas_con_melodia(p)
    n = C.compases_fragmento(p.L)
    b = C.fin_de_frase(p, min(a + n - 1, p.compases[-1]), holgura=4)
    return a, min(b, p.compases[-1])


def frases(f: C.Pieza) -> list[tuple[int, int]]:
    """Frases de la melodía (silencio ≥ ½ pulso o nota ≥ 2 pulsos), como compases (inicio, fin)."""
    res, ini = [], None
    mel = f.mel
    for i, n in enumerate(mel):
        if ini is None:
            ini = f.compas_de(n.t)
        sig = mel[i + 1] if i + 1 < len(mel) else None
        corta = sig is None or sig.t - n.fin >= f.u / 2 - EPS or n.dur >= 2 * f.u - EPS
        if corta:
            fin = f.compas_de(n.t)
            if sig is not None and f.compas_de(sig.t) == fin and n.dur < 2 * f.u - EPS:
                continue        # un respiro dentro del compás: no corta la frase
            res.append((ini, fin))
            ini = None
    # fusiona frases de menos de 2 compases con la siguiente
    fus = []
    for fr in res:
        if fus and (fus[-1][1] - fus[-1][0] + 1 < 2):
            fus[-1] = (fus[-1][0], fr[1])
        else:
            fus.append(fr)
    return fus


def describir_figuracion(notas: list, u: float, L: float) -> str:
    if not notas:
        return "—"
    durs = [n.dur for n in notas]
    from collections import Counter
    c = Counter(round(d, 3) for d in durs)
    nombres = {1.0: "redondas", 0.75: "blancas con puntillo", 0.5: "blancas", 0.375: "negras con puntillo",
               0.25: "negras", 0.188: "corcheas con puntillo", 0.125: "corcheas", 0.062: "semicorcheas",
               0.031: "fusas", 0.083: "tresillos de corcheas", 0.042: "tresillos de semicorcheas",
               0.167: "tresillos de negras", 0.094: "semicorcheas con puntillo", 1.5: "redondas con puntillo"}
    top = [nombres.get(d, f"{d:g} de redonda") for d, _ in c.most_common(2)]
    return " y ".join(top)


def plan_md(codigo: str, c: dict, p: C.Pieza, a: int, b: int) -> tuple[str, str, dict]:
    f = p.fragmento(a, b)
    orto = C.ortografia(p.tonica, p.mayor)
    acs = C.acordes(f)
    n_comp = len(f.compases)
    # renumeración: el primer compás del fragmento es el 1
    ren = {cc: i + 1 for i, cc in enumerate(f.compases)}
    anac = f.inicio[f.compases[0]] - f.t0
    if f.compases[0] == p.compases[0] and f.largo[f.compases[0]] < p.L - EPS:
        # compás 1 incompleto: anacrusa escrita como compás corto
        anac = f.largo[f.compases[0]]
    compas = compas_txt(p.L, p.u)
    mel_inst = INSTR.get(f.meta["melodia"][0], f.meta["melodia"][0])
    bajo_inst = BAJO.get(f.meta["bajo_p"][0], f.meta["bajo_p"][0])
    altos = [n.midi for n in f.mel]
    cima = max(f.mel, key=lambda n: (n.midi, -n.t))
    cima_c = ren[f.compas_de(cima.t)]
    mel_por_compas = len(f.mel) / n_comp
    bajo_por_compas = len(f.bajo) / n_comp
    era = ERA.get(c.get("compositor", ""), "clásico-romántico")
    ton_txt = c["tonalidad"]
    lineas = [
        f"# Plan de la pieza {codigo}",
        "",
        "Plan sacado de una obra real. No contiene ninguna nota de su melodía: la melodía y el bajo los",
        "inventas tú. Cumple la forma, la armonía y el carácter.",
        "",
        "## Carácter",
        "",
        f"- Estilo: {era}.",
        f"- Género: {c.get('tipo') or '—'}; carácter {c.get('caracter', '—')}.",
        f"- Tempo: {tempo_txt(c)}.",
        f"- Tonalidad: {ton_txt}. Compás: {compas}." + (f" Empieza con una anacrusa de {anac / p.u:g} pulso(s) (c. 0)." if anac > EPS else ""),
        f"- Extensión: {n_comp} compases" + (" más la anacrusa." if anac > EPS else "."),
        f"- Melodía: {mel_inst}; se mueve entre {C.nombre_nota(min(altos), orto)} y {C.nombre_nota(max(altos), orto)}"
        f" (notación inglesa, C4 = do central). Bajo: {bajo_inst}.",
        f"- Densidad del original (para que la tuya sea comparable): unas {mel_por_compas:.1f} notas de melodía por compás,"
        f" sobre todo {describir_figuracion(f.mel, p.u, p.L)}; el bajo, unas {bajo_por_compas:.1f} notas por compás,"
        f" sobre todo {describir_figuracion(f.bajo, p.u, p.L)}.",
        f"- La nota más aguda de la melodía está en el c. {cima_c}.",
        "",
        "## Forma (frases de la melodía)",
        "",
    ]
    for (x, y) in frases(f):
        ac = C.acorde_en(acs, f.inicio[y] + f.largo[y] - EPS)
        fin_txt = C.nombre_acorde(ac, orto) if ac else "—"
        lineas.append(f"- c. {ren.get(x, 0)}–{ren[y]}: termina sobre {fin_txt}")
    lineas += [
        "",
        "## Plan armónico, compás a compás",
        "",
        "Cifrado americano: «D7/F#» = re con 7.ª, con fa# en el bajo; «m» = menor; «dim» = disminuido;",
        "«m7b5» = semidisminuido; «maj7» = 7.ª mayor. «t. 3» = 3.er pulso del compás; «t. 2½» = a mitad del",
        "2.º pulso. «%» = sigue el acorde anterior. Las 7.ª y las inversiones pueden ser de paso: lo esencial es",
        "la fundamental y el bajo en el pulso.",
        "",
    ]
    if anac > EPS:
        en = [x for x in acs if x.t < f.inicio[f.compases[0]] - EPS] if f.t0 < f.inicio[f.compases[0]] - EPS else []
        if en:
            lineas.append("- c. 0 (anacrusa): " + C.nombre_acorde(en[0], orto))
    for cc in f.compases:
        ini, fin = f.inicio[cc], f.inicio[cc] + f.largo[cc]
        en = [x for x in acs if ini - EPS <= x.t < fin - EPS]
        partes = []
        if not en or en[0].t > ini + EPS:
            partes.append("%")
        for x in en:
            pos = (x.t - ini) / p.u + 1
            partes.append(("" if abs(pos - 1) < EPS else f"t. {pos:g}: ".replace(".5", "½")) + C.nombre_acorde(x, orto))
        lineas.append(f"- c. {ren[cc]}: " + " · ".join(partes))
    plan = "\n".join(lineas) + "\n"

    # plantilla
    clave_lily = f"\\key {lily(orto[p.tonica])} \\{'major' if p.mayor else 'minor'}"
    clef_mel = "bass" if mel_inst in ("violonchelo",) else "treble"
    clef_mel_txt = "\\clef bass" if clef_mel == "bass" else "\\clef treble"
    marca = (c.get("tempo") or "").split(",")[0].strip()
    if "negra" in marca or "≈" in marca or "=" in marca:
        marca = ""
    tempo = f"\\tempo \"{marca}\" 4 = {int(c.get('tempo_negra', 90))}" if marca else \
        f"\\tempo 4 = {int(c.get('tempo_negra', 90))}"
    partial = f"  \\partial {duracion_lily(anac)}\n" if anac > EPS else ""
    cuerpo_mel = []
    cuerpo_baj = []
    if anac > EPS:
        cuerpo_mel.append("  % c. 0 (anacrusa)")
        cuerpo_baj.append("  % c. 0 (anacrusa)")
    for i in range(1, n_comp + 1):
        cuerpo_mel.append(f"  % c. {i}")
        cuerpo_baj.append(f"  % c. {i}")
    plantilla = f"""\\version "2.24.4"
% Pieza {codigo}: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {{
  {clave_lily}
  \\time {compas}
{partial}}}

melodia = \\fixed c' {{
  {clef_mel_txt} \\global {tempo}
{chr(10).join(cuerpo_mel)}
  \\bar "|."
}}

bajo = \\fixed c {{
  \\clef bass \\global
{chr(10).join(cuerpo_baj)}
  \\bar "|."
}}

\\score {{
  <<
    \\new Staff = "melodia" \\with {{ midiInstrument = "violin" }} \\melodia
    \\new Staff = "bajo" \\with {{ midiInstrument = "acoustic grand" }} \\bajo
  >>
  \\layout {{ }}
  \\midi {{ }}
}}
"""
    info = {"codigo": codigo, "original": c["id"], "compases": [a, b], "n_compases": n_comp,
            "anacrusa": anac, "tonalidad": ton_txt, "pulso": str(c.get("pulso", "4")),
            "melodia": f.meta["melodia"], "bajo": f.meta["bajo_p"], "caracter": c.get("caracter")}
    return plan, plantilla, info


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ver")
    ap.add_argument("--lote", choices=["entrenamiento", "validacion"], default="entrenamiento")
    a = ap.parse_args(argv)
    cfgs = corpus_cfgs()
    if a.ver:
        c = cfgs[a.ver]
        p = cargar_cfg(c)
        x, y = elegir_fragmento(p)
        plan, plantilla, info = plan_md("PS00", c, p, x, y)
        print(plan)
        print(info)
        return 0
    if a.lote == "validacion":
        clave = {}
        for prefijo, lista, semilla, guia in (("PV", VALIDACION, 1215, False), ("PI", INFORMADOS, 1216, True)):
            orden = list(lista)
            random.Random(semilla).shuffle(orden)
            for i, pid in enumerate(orden, 1):
                codigo = f"{prefijo}{i:02d}"
                c = cfgs[pid]
                p = cargar_cfg(c)
                x, y = elegir_fragmento(p)
                plan, plantilla, info = plan_md(codigo, c, p, x, y)
                if guia:
                    plan += GUIA
                info["informado"] = guia
                d = C.AQUI / "pastiches" / codigo
                d.mkdir(parents=True, exist_ok=True)
                (d / "plan.md").write_text(plan, encoding="utf-8")
                pl = d / f"{codigo}.ly"
                if not pl.exists():
                    pl.write_text(plantilla, encoding="utf-8")
                clave[codigo] = info
                print(codigo, pid, x, y, info["n_compases"])
        (C.AQUI / "datos" / "clave-validacion.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1),
                                                                encoding="utf-8")
        return 0
    orden = list(SELECCION)
    random.Random(20261214).shuffle(orden)
    clave = {}
    for i, pid in enumerate(orden, 1):
        codigo = f"PS{i:02d}"
        c = cfgs[pid]
        p = cargar_cfg(c)
        x, y = elegir_fragmento(p)
        plan, plantilla, info = plan_md(codigo, c, p, x, y)
        d = C.AQUI / "pastiches" / codigo
        d.mkdir(parents=True, exist_ok=True)
        (d / "plan.md").write_text(plan, encoding="utf-8")
        pl = d / f"{codigo}.ly"
        if not pl.exists():
            pl.write_text(plantilla, encoding="utf-8")
        clave[codigo] = info
        print(codigo, pid, x, y, info["n_compases"])
    (C.AQUI / "datos").mkdir(exist_ok=True)
    (C.AQUI / "datos" / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

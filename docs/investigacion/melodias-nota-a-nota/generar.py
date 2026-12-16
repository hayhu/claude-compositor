"""Contrafácticos de una nota: versiones, kits de los jueces y clave.

    python -I docs/investigacion/melodias-nota-a-nota/generar.py

Lee contrafacticos.toml y los .ly de repertorio/temas/. Escribe:
- versiones/<id>-{O,a,b}.ly     el original y los dos cambios, en la tonalidad original (para superficie.py);
- kit-juez/Jkk/Pn/{A,B}.md       48 juicios D+E (12 melodías × {a, b} × 2 órdenes) en 12 lotes de 4,
                                 sin repetir melodía en un lote; todo transportado una 2.ª mayor arriba;
- kit-memoria/Ekk/Mn.md          36 melodías (12 × {O, a, b}) en 12 lotes de 3 para el codificador;
- kit-memoria/ritmos/<item>.md   el ritmo de cada una, sin alturas, para el decodificador;
- datos/clave.b64                qué es cada cosa (en base64, para no verla sin querer);
- datos/notas.json               las notas de cada versión (transportadas), para puntuar.
"""
from __future__ import annotations

import base64
import json
import re
import tomllib
from fractions import Fraction
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
TEMAS = RAIZ / "repertorio" / "temas"

LETRAS = "cdefgab"
PC = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
ACC = {"": 0, "is": 1, "es": -1, "isis": 2, "eses": -2}
RE_NOTA = re.compile(r"^([a-g])(isis|eses|is|es)?([',]*)(\d+)?(\.*)(~)?$")
RE_SIL = re.compile(r"^r(\d+)?(\.*)$")
TRANSP_LETRAS, TRANSP_ST = 1, 2          # una 2.ª mayor arriba


def leer(id_: str):
    """Devuelve (cabecera, compases): compases = [(n, [tokens])]; 0 = anacrusa."""
    txt = (TEMAS / f"{id_}.ly").read_text(encoding="utf-8")
    meta = {}
    m = re.search(r"\\key (\w+) \\(major|minor)", txt)
    meta["key"] = (m.group(1), m.group(2))
    meta["time"] = re.search(r"\\time (\d+/\d+)", txt).group(1)
    pm = re.search(r"\\partial (\d+\.?)", txt)
    meta["partial"] = pm.group(1) if pm else None
    compases = []
    for linea in txt.splitlines():
        cm = re.search(r"%\s*(c\. (\d+)|anacrusa)", linea)
        if not cm or "\\key" in linea:
            continue
        n = 0 if cm.group(1) == "anacrusa" else int(cm.group(2))
        cuerpo = linea.split("%")[0]
        cuerpo = cuerpo.replace('\\bar "|."', " ").replace("|", " ")
        cuerpo = re.sub(r"\\partial \S+", " ", cuerpo)
        compases.append((n, cuerpo.split()))
    return txt, meta, compases


def cambiar(compases, compas: int, nota: int, nuevo: str):
    """Copia de compases con la nota `nota` del compás `compas` (y su ligadura) cambiada."""
    res = [(n, list(ts)) for n, ts in compases]
    plano = [(i, j) for i, (n, ts) in enumerate(res) for j, t in enumerate(ts) if RE_NOTA.match(t)]
    pos = [k for k, (i, j) in enumerate(plano) if res[i][0] == compas]
    k = pos[nota - 1]
    while True:
        i, j = plano[k]
        m = RE_NOTA.match(res[i][1][j])
        res[i][1][j] = nuevo + (m.group(4) or "") + m.group(5) + (m.group(6) or "")
        if not m.group(6):
            break
        k += 1
    return res


def escribir_ly(txt: str, compases, ruta: Path):
    lineas = txt.splitlines()
    por_n = dict(compases)
    out = []
    for linea in lineas:
        cm = re.search(r"%\s*(c\. (\d+)|anacrusa)", linea)
        if cm and "\\key" not in linea:
            n = 0 if cm.group(1) == "anacrusa" else int(cm.group(2))
            cola = linea.split("%", 1)[1]
            sangria = linea[: len(linea) - len(linea.lstrip())]
            pre = "\\partial " + re.search(r"\\partial (\S+)", linea).group(1) + " " if "\\partial" in linea else ""
            fin = ' \\bar "|."' if '\\bar "|."' in linea else " |"
            out.append(f"{sangria}{pre}{' '.join(por_n[n])}{fin} %{cola}")
        else:
            out.append(linea)
    ruta.write_text("\n".join(out) + "\n", encoding="utf-8")


def duracion(d: str | None, puntos: str, previa: Fraction) -> Fraction:
    if d is None:
        return previa
    base = Fraction(4, int(d))           # en negras
    total, extra = base, base
    for _ in puntos:
        extra /= 2
        total += extra
    return total


def notas(compases, meta):
    """[(compas, t_en_compas, dur, midi|None, letra_idx, alter, ligada)], en negras; None = silencio."""
    num, den = map(int, meta["time"].split("/"))
    largo = Fraction(num * 4, den)
    res, previa = [], Fraction(1)
    for n, ts in compases:
        t = Fraction(0)
        if n == 0:   # anacrusa: alinear al final del compás
            tot = Fraction(0)
            p2 = previa
            for tok in ts:
                m = RE_NOTA.match(tok) or RE_SIL.match(tok)
                g = m.groups()
                d = duracion(g[3] if RE_NOTA.match(tok) else g[0], g[4] if RE_NOTA.match(tok) else g[1], p2)
                p2 = d
                tot += d
            t = largo - tot
        for tok in ts:
            mn = RE_NOTA.match(tok)
            if mn:
                le, ac, oc, d, pu, lig = mn.groups()
                dd = duracion(d, pu, previa)
                octava = 4 + oc.count("'") - oc.count(",")
                midi = 12 * (octava + 1) + PC[le] + ACC[ac or ""]
                res.append((n, t, dd, midi, LETRAS.index(le) + 7 * octava, ACC[ac or ""], bool(lig)))
            else:
                ms = RE_SIL.match(tok)
                if not ms:
                    raise ValueError(f"token raro: {tok}")
                dd = duracion(ms.group(1), ms.group(2), previa)
                res.append((n, t, dd, None, None, None, False))
            previa = dd
            t += dd
    return res


NOMBRES = "CDEFGAB"


def nombre(letra_abs: int, midi: int) -> str:
    le = letra_abs % 7
    octava = letra_abs // 7
    nat = 12 * (octava + 1) + [0, 2, 4, 5, 7, 9, 11][le]
    alt = midi - nat
    return NOMBRES[le] + {0: "", 1: "#", -1: "b", 2: "##", -2: "bb"}[alt] + str(octava)


def transportar(ns):
    return [(c, t, d, None if m is None else m + TRANSP_ST, None if l is None else l + TRANSP_LETRAS, a, lig)
            for c, t, d, m, l, a, lig in ns]


def frac(x: Fraction) -> str:
    tabla = {Fraction(1, 2): "½", Fraction(1, 4): "¼", Fraction(3, 4): "¾", Fraction(1, 8): "⅛",
             Fraction(3, 8): "⅜", Fraction(3, 2): "1½", Fraction(5, 2): "2½", Fraction(7, 2): "3½"}
    if x.denominator == 1:
        return str(x.numerator)
    return tabla.get(x, f"{x.numerator}/{x.denominator}")


TON = {("des", "major"): "re bemol mayor", ("ees", "major"): "mi bemol mayor", ("c", "major"): "do mayor",
       ("aes", "major"): "la bemol mayor", ("f", "major"): "fa mayor", ("bes", "major"): "si bemol mayor",
       ("d", "major"): "re mayor", ("b", "minor"): "si menor", ("e", "major"): "mi mayor",
       ("a", "minor"): "la menor"}
TON_T = {"re bemol mayor": "mi bemol mayor", "mi bemol mayor": "fa mayor", "do mayor": "re mayor",
         "la bemol mayor": "si bemol mayor", "fa mayor": "sol mayor", "si bemol mayor": "do mayor",
         "re mayor": "mi mayor", "si menor": "do sostenido menor", "mi mayor": "fa sostenido mayor",
         "la menor": "si menor"}


def texto(ns, meta, letra: str, con_alturas: bool = True) -> str:
    ton = TON_T[TON[meta["key"]]]
    s = [f"# Partitura en texto: {letra}", "",
         f"> Tonalidad: {ton}. Compás: {meta['time']}. Solo la melodía, una voz.",
         "> Alturas absolutas (C4 = do central). Tras cada nota, su duración en negras; `—` es un silencio;",
         "> `~` une una nota con la siguiente (es un solo sonido). «c. 0» es la anacrusa.", ""]
    if not con_alturas:
        s[2] = f"> Tonalidad: {ton}. Compás: {meta['time']}. Solo el ritmo de la melodía: «♪» es una nota, `—` un silencio."
    for c in sorted({x[0] for x in ns}):
        items = []
        for _, t, d, m, l, a, lig in [x for x in ns if x[0] == c]:
            if m is None:
                items.append(f"— {frac(d)}")
            elif con_alturas:
                items.append(f"{nombre(l, m)} {frac(d)}" + (" ~" if lig else ""))
            else:
                items.append(f"♪ {frac(d)}" + (" ~" if lig else ""))
        s += [f"**c. {c}**", "- Melodía: " + " · ".join(items), ""]
    return "\n".join(s)


def main():
    cfg = tomllib.loads((AQUI / "contrafacticos.toml").read_text(encoding="utf-8"))["melodia"]
    (AQUI / "versiones").mkdir(exist_ok=True)
    (AQUI / "datos").mkdir(exist_ok=True)
    vers, metas, cambios = {}, {}, {}
    for mc in cfg:
        txt, meta, comp = leer(mc["id"])
        metas[mc["id"]] = meta
        vs = {"O": comp, "a": cambiar(comp, **{k: mc["a"][k] for k in ("compas", "nota", "nuevo")}),
              "b": cambiar(comp, **{k: mc["b"][k] for k in ("compas", "nota", "nuevo")})}
        for v, cs in vs.items():
            escribir_ly(txt, cs, AQUI / "versiones" / f"{mc['id']}-{v}.ly")
            vers[(mc["id"], v)] = transportar(notas(cs, meta))
        # posición del cambio en la lista de notas (para puntuar la memoria)
        o = vers[(mc["id"], "O")]
        cambios[mc["id"]] = {v: [i for i, (x, y) in enumerate(zip(o, vers[(mc["id"], v)])) if x[3] != y[3]] for v in "ab"}
        assert all(len(cambios[mc["id"]][v]) >= 1 for v in "ab"), mc["id"]
    ids = [mc["id"] for mc in cfg]
    assert len(ids) == 12
    clave = {"juez": {}, "memoria": {}, "cambios": cambios}

    # --- juez D+E: lote k, melodías k, k+3, k+6, k+9; combinación = ((k - m) mod 12) // 3
    combos = [("a", "OX"), ("a", "XO"), ("b", "OX"), ("b", "XO")]
    for k in range(12):
        lote = AQUI / "kit-juez" / f"J{k + 1:02d}"
        for n, m in enumerate([(k + 3 * i) % 12 for i in range(4)], 1):
            cond, orden = combos[((k - m) % 12) // 3]
            id_ = ids[m]
            par = {"A": "O" if orden == "OX" else cond, "B": cond if orden == "OX" else "O"}
            d = lote / f"P{n}"
            d.mkdir(parents=True, exist_ok=True)
            for letra, v in par.items():
                (d / f"{letra}.md").write_text(texto(vers[(id_, v)], metas[id_], letra), encoding="utf-8")
            clave["juez"][f"J{k + 1:02d}/P{n}"] = {"id": id_, "cond": cond, "original": "A" if orden == "OX" else "B"}

    # --- memoria: lote k, melodías k, k+4, k+8; versión = ((k - m) mod 12) // 4
    (AQUI / "kit-memoria" / "ritmos").mkdir(parents=True, exist_ok=True)
    for k in range(12):
        lote = AQUI / "kit-memoria" / f"E{k + 1:02d}"
        lote.mkdir(parents=True, exist_ok=True)
        for n, m in enumerate([(k + 4 * i) % 12 for i in range(3)], 1):
            v = "Oab"[((k - m) % 12) // 4]
            id_ = ids[m]
            item = f"E{k + 1:02d}-M{n}"
            (lote / f"M{n}.md").write_text(texto(vers[(id_, v)], metas[id_], f"M{n}"), encoding="utf-8")
            (AQUI / "kit-memoria" / "ritmos" / f"{item}.md").write_text(
                texto(vers[(id_, v)], metas[id_], item, con_alturas=False), encoding="utf-8")
            clave["memoria"][item] = {"id": id_, "version": v}

    notas_json = {f"{i}|{v}": [[c, str(t), str(d), m] for c, t, d, m, *_ in ns] for (i, v), ns in vers.items()}
    (AQUI / "datos" / "notas.json").write_text(json.dumps(notas_json, ensure_ascii=False), encoding="utf-8")
    (AQUI / "datos" / "clave.b64").write_text(
        base64.b64encode(json.dumps(clave, ensure_ascii=False, indent=1).encode("utf-8")).decode("ascii"), encoding="utf-8")
    print("versiones:", len(vers), "· juicios:", len(clave["juez"]), "· memoria:", len(clave["memoria"]))


if __name__ == "__main__":
    main()

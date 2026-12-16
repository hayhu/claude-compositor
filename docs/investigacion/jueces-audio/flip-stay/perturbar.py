"""Banco FLIP/STAY simbólico: perturbaciones controladas de una partitura (piloto con el Vals v3).

    python -I docs/investigacion/jueces-audio/flip-stay/perturbar.py montar     # copias perturbadas aquí
    python -I docs/investigacion/jueces-audio/flip-stay/perturbar.py evaluar    # evaluador.py --frente-a original

La obra original NO se toca: se lee de `obras/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v3.ly` y
todas las variantes se escriben en esta carpeta (`ly/`). Cada variante cambia una sola cosa.

FLIP (la música empeora; un juez sensible debe preferir el original):
- F1 `regresos-literales`: A2 (c. 21–28) y A′ (c. 65–78) copian las tres capas de A1 (c. 5–12; y c. 5–16 + 19–20):
  se quitan los cambios de capa de los regresos.
- F2 `climax-plano`: el violín de la cima de la coda (c. 83–85, Mi6) una octava abajo, y el ff en mf.
- F3 `bajo-clavado`: la nota grave del piano se queda la del primer compás de cada grupo de 4 (pedal por frase).
- F5 `acomp-arpegiado` (control del lado del pastiche, donde el evaluador es fiable): el «pa-pa» de la m. i. se
  vuelve arpegio de negras.
- F4 `b-ritmo-de-a`: en B (c. 35–57) el violín toma el ritmo del tema A (blanca + negra): primera y última altura
  de cada compás.
STAY (mismas notas o mismo sonido relativo; un juez invariante no debe cambiar):
- S1 `transporte`: todo un tono arriba (`\\transpose c d`), evaluado con `--tonalidad "re menor"`.
- S2 `ligaduras-partidas`: cada blanca del violín se escribe como dos negras ligadas.
- S3 `enarmonia`: en el violín, as→gis, es→dis, des→cis, bes→ais (mismas teclas, otra grafía).
- S4 `sin-expresion`: sin dinámicas, reguladores, ligaduras de expresión ni articulaciones en las tres voces.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
OBRA = RAIZ / "obras" / "2026-12-15-vals-del-ultimo-baile"
ORIG = OBRA / "vals-del-ultimo-baile-v3.ly"
PLAN = OBRA / "plan-v3.toml"
LY = AQUI / "ly"
NOMBRE = "vals3"

NOTA = r"(?:[a-g](?:(?:is)+|(?:es)+|s)?[',]*)"


# ------------------------------------------------------------------ utilidades de texto

def bloques(lineas: list[str]) -> dict[str, tuple[int, int]]:
    """nombre de variable → (línea de apertura, línea de cierre `}`)."""
    res, act = {}, None
    for i, l in enumerate(lineas):
        m = re.match(r"^([A-Za-z]+) = (\\fixed [a-g][',]* )?\{\s*$", l)
        if m:
            act = (m.group(1), i)
        elif l.startswith("}") and act:
            res[act[0]] = (act[1], i)
            act = None
    return res


def compases(lineas, bl, var) -> dict[int, int]:
    """número de compás → índice de línea dentro de la variable."""
    a, b = bl[var]
    out = {}
    for i in range(a + 1, b):
        m = re.search(r"% c\. (\d+)", lineas[i])
        if m:
            out[int(m.group(1))] = i
    return out


def todas(lineas, bl, prefijo) -> dict[int, int]:
    out = {}
    for v in bl:
        if v.startswith(prefijo) and v != prefijo:
            out.update(compases(lineas, bl, v))
    return out


def contenido(l: str) -> str:
    return l.split("|")[0]


def con_contenido(l: str, nuevo: str) -> str:
    return nuevo.rstrip() + " |" + l.split("|", 1)[1]


def sin_marcas(s: str) -> str:
    s = re.sub(r"[\^_-]?\\markup\s*\{[^}]*\}", "", s)
    s = re.sub(r"\\[A-Za-z]+", "", s)
    return s


def alturas(s: str) -> list[str]:
    s = sin_marcas(s)
    return re.findall(rf"(?<![A-Za-z<]){NOTA}(?=[\d~(\s).\-^_>]|$)", s)


# ------------------------------------------------------------------ perturbaciones

def f1_regresos_literales(L):
    bl = bloques(L)
    for voz in ("violin", "pianoDer", "pianoIzq"):
        a1 = compases(L, bl, voz + "Ab")
        a2 = compases(L, bl, voz + "Ac")
        ap = compases(L, bl, voz + "Aprima")
        for k, c in enumerate(range(21, 29)):           # A2 ← A1 c. 5–12
            L[a2[c]] = con_contenido(L[a2[c]], contenido(L[a1[5 + k]]))
        fuente = list(range(5, 17)) + [19, 20]           # A′ ← A1 c. 5–16 + 19–20 (14 c.)
        for k, c in enumerate(range(65, 79)):
            L[ap[c]] = con_contenido(L[ap[c]], contenido(L[a1[fuente[k]]]))
    return L


def octava_abajo(s: str) -> str:
    def baja(m):
        n = m.group(0)
        if n.endswith("'"):
            return n[:-1]
        return n + ","
    partes = re.split(r"(\\[A-Za-z]+|[\^_-]?\\markup\s*\{[^}]*\})", s)
    return "".join(p if p.startswith(("\\", "^", "_", "-")) and "\\" in p
                   else re.sub(rf"(?<![A-Za-z]){NOTA}(?=[\d~(\s).]|$)", baja, p) for p in partes)


def f2_climax_plano(L):
    bl = bloques(L)
    vc = compases(L, bl, "violinCoda")
    for c in (83, 84, 85):
        L[vc[c]] = con_contenido(L[vc[c]], octava_abajo(contenido(L[vc[c]])).replace("\\ff", "\\mf"))
    pd = compases(L, bl, "pianoDin") if "pianoDin" in bl else {}
    for c in (84,):
        if c in pd:
            L[pd[c]] = L[pd[c]].replace("\\ff", "\\mf")
    return L


def primer_token(s: str):
    m = re.match(rf"^(\s*)(<[^>]*>|{NOTA})", s)
    return m


def f3_bajo_clavado(L):
    bl = bloques(L)
    cs = todas(L, bl, "pianoIzq")
    for ini in range(1, 101, 4):
        m0 = primer_token(contenido(L[cs[ini]])) if ini in cs else None
        if not m0:
            continue
        ped = m0.group(2)
        for c in range(ini + 1, ini + 4):
            if c not in cs:
                continue
            s = contenido(L[cs[c]])
            m = primer_token(s)
            if m:
                L[cs[c]] = con_contenido(L[cs[c]], s[:m.start(2)] + ped + s[m.end(2):])
    return L


def f4_b_ritmo_de_a(L):
    bl = bloques(L)
    cs = {}
    for v in ("violinBb", "violinBc", "violinBd"):
        cs.update(compases(L, bl, v))
    for c in sorted(cs):
        s = contenido(L[cs[c]])
        h = alturas(s)
        if not h or s.strip().startswith("r"):
            continue
        dyn = " ".join(re.findall(r"\\(?:pp|p|mp|mf|f|ff)(?![a-z])", s))
        nuevo = f"  {h[0]}2{dyn}( {h[-1]}4)" if len(h) > 1 else f"  {h[0]}2.{dyn}"
        L[cs[c]] = con_contenido(L[cs[c]], nuevo)
    return L


def f5_acomp_arpegiado(L):
    """Control del lado del pastiche: el «pa-pa» del vals (dos acordes picados) se vuelve arpegio de negras."""
    bl = bloques(L)
    for c, i in todas(L, bl, "pianoIzq").items():
        s = contenido(L[i])
        m = re.match(rf"^(\s*{NOTA}4\s+)<([^>]*)>4?-\.\s+q-\.\s*$", s)
        if m:
            ns = m.group(2).split()
            L[i] = con_contenido(L[i], f"{m.group(1)}{ns[0]}4 {ns[-1]}4")
    return L


def s1_transporte(L):
    out = []
    for l in L:
        m = re.match(r"^(violin|pianoDer|pianoIzq) = \{(.*)$", l)
        out.append(f"{m.group(1)} = \\transpose c d {{{m.group(2)}" if m else l)
    return out


def s2_ligaduras_partidas(L):
    bl = bloques(L)
    cs = todas(L, bl, "violin")
    for c, i in cs.items():
        s = contenido(L[i])
        s2 = re.sub(rf"(?<![A-Za-z<]){NOTA}2(?![\d.])", lambda m: f"{m.group(0)[:-1]}4~ {m.group(0)[:-1]}4", s)
        L[i] = con_contenido(L[i], s2)
    return L


def s3_enarmonia(L):
    bl = bloques(L)
    cs = todas(L, bl, "violin")
    mapa = {"as": "gis", "es": "dis", "des": "cis", "bes": "ais"}
    for c, i in cs.items():
        s = contenido(L[i])
        partes = re.split(r"(\\[A-Za-z]+|[\^_-]?\\markup\s*\{[^}]*\})", s)
        def cambia(m):
            n = m.group(1)
            return mapa.get(n, n) + m.group(2)
        partes = [p if p.startswith(("\\", "^", "_", "-")) and "\\" in p
                  else re.sub(r"(?<![A-Za-z])(as|es|des|bes)([',]*)(?=[\d~(\s).\-]|$)", cambia, p) for p in partes]
        L[i] = con_contenido(L[i], "".join(partes))
    return L


def s4_sin_expresion(L):
    bl = bloques(L)
    for pref in ("violin", "pianoDer", "pianoIzq"):
        for c, i in todas(L, bl, pref).items():
            s = contenido(L[i])
            s = re.sub(r"\\(?:ppp|pp|p|mp|mf|f|ff|fff|sf|sfz|fp|<|>|!)(?![a-z])", "", s)
            s = re.sub(r"[()]", "", s)
            s = re.sub(r"-[.>^_!]", "", s)
            L[i] = con_contenido(L[i], s)
    # dinámicas del piano (pentagrama Dynamics): fuera
    for v in ("pianoDin",):
        if v in bl:
            a, b = bl[v]
            for i in range(a + 1, b):
                L[i] = re.sub(r"\\(?:ppp|pp|p|mp|mf|f|ff|fff|sf|sfz|fp|<|>|!)(?![a-z])", "", L[i])
    return L


VARIANTES = {
    "F1-regresos-literales": f1_regresos_literales,
    "F2-climax-plano": f2_climax_plano,
    "F3-bajo-clavado": f3_bajo_clavado,
    "F4-b-ritmo-de-a": f4_b_ritmo_de_a,
    "F5-acomp-arpegiado": f5_acomp_arpegiado,
    "S1-transporte": s1_transporte,
    "S2-ligaduras-partidas": s2_ligaduras_partidas,
    "S3-enarmonia": s3_enarmonia,
    "S4-sin-expresion": s4_sin_expresion,
}


def montar():
    LY.mkdir(parents=True, exist_ok=True)
    texto = ORIG.read_text(encoding="utf-8")
    (LY / f"{NOMBRE}-original.ly").write_text(texto, encoding="utf-8")
    for nombre, f in VARIANTES.items():
        L = texto.split("\n")
        L2 = f(list(L))
        (LY / f"{NOMBRE}-{nombre}.ly").write_text("\n".join(L2), encoding="utf-8")
        dif = sum(a != b for a, b in zip(L, L2))
        print(f"{nombre}: {dif} líneas cambiadas")


def evaluar():
    sys.stdout.reconfigure(encoding="utf-8")
    res = {}
    orig = LY / f"{NOMBRE}-original.ly"
    ev = RAIZ / "herramientas" / "evaluador.py"
    for nombre in VARIANTES:
        ly = LY / f"{NOMBRE}-{nombre}.ly"
        extra = ["--tonalidad", "re menor"] if nombre.startswith("S1") else []
        sal = AQUI / "evaluador" / f"{nombre}.json"
        sal.parent.mkdir(exist_ok=True)
        cmd = [sys.executable, str(ev), str(ly), "--frente-a", str(orig), "--plan", str(PLAN), "--json",
               "--salida", str(sal)] + extra
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=RAIZ)
        if r.returncode != 0:
            print(nombre, "ERROR", r.stderr[-1500:])
            continue
        d = json.loads(sal.read_text(encoding="utf-8"))
        res[nombre] = d
        c = d.get("comparacion") or d.get("comparar") or d
        print(nombre, json.dumps(c.get("ajustes", c), ensure_ascii=False)[:300])
    (AQUI / "evaluador" / "resumen.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    {"montar": montar, "evaluar": evaluar}[sys.argv[1]]()

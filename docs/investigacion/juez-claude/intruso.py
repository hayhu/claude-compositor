"""Prueba del intruso: Claude aislado busca, entre cuatro piezas del mismo carácter, la que no es de un compositor
publicado. Tres son obras reales (solista y piano) y una es la candidata (nuestra, o de un sistema externo).

La medida es la probabilidad que el juez da a la candidata (azar: 25 %) y cuántas veces la elige. Cada conjunto se
juzga en 4 órdenes, con la candidata en cada posición. El texto se normaliza para que el formato no delate la
procedencia: el solista se llama «Solista», se quitan las marcas de metrónomo y, en lento-chelo, la voz de las
canciones reales (que el kit del examen escribe como «Violín», en la octava 5) baja una octava, a la tesitura del
violonchelo.

Uso:
  python -I -X utf8 docs/investigacion/juez-claude/intruso.py correr <etiqueta> [--modelo sonnet] [--n 6] [--solo m24]
  python -I -X utf8 docs/investigacion/juez-claude/intruso.py informe
"""
from __future__ import annotations

import concurrent.futures as cf
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
RESP = AQUI / "respuestas-intruso"
CLI = os.environ.get("CLAUDE_CODE_EXECPATH", "claude")

REALES = {
    "lento-chelo": ["real:brahms-op7-3", "real:schubert-d772", "real:viardot-lamento"],
    "lento-violin": ["real:beethoven-op52-3", "real:brahms-op6-5", "real:mendelssohn-op86-3"],
    "vals": ["real:brahms-op48-1", "real:zemlinsky-op6-1", "real:zemlinsky-op6-3"],
    "rapido-brillante": ["real:beethoven-op52-4", "real:lang-op25-2", "real:beethoven-op69-3-allegro"],
    "danza-compuesta": ["real:gounod-venise", "real:handel-hwv361-4", "real:schumann-op127-5"],
}
# Control: un real como «candidato» frente a otros tres reales (debería quedar en el 25 %).
CONTROLES = {"lento-violin": "real:claribel-strangers-yet"}

CARACTER = {
    "lento-chelo": "lento cantabile (nocturno o romanza) para instrumento de cuerda solista y piano",
    "lento-violin": "andante cantabile (romanza) para instrumento de cuerda solista y piano",
    "vals": "tempo di valse para instrumento de cuerda solista y piano",
    "rapido-brillante": "allegro brillante (rondó) para instrumento de cuerda solista y piano",
    "danza-compuesta": "giga o tarantela para instrumento de cuerda solista y piano",
}

PROMPT = """Vas a leer cuatro piezas breves de música instrumental, P1, P2, P3 y P4, escritas como partitura en texto más abajo. Las cuatro tienen el mismo carácter: {caracter}. Están en la misma tonalidad.

Tres de ellas son obras publicadas de compositores de los siglos XVIII y XIX. Una es una composición actual que imita ese estilo.

Lee las cuatro enteras, compás a compás. Juzga solo leyendo. ¿Cuál es la composición actual?

Termina tu respuesta exactamente con este bloque:

Actual: P1, P2, P3 o P4
Probabilidades: P1 = n %, P2 = n %, P3 = n %, P4 = n % (que sumen 100)
Por qué: dos o tres frases, citando compases (c. N) de la pieza elegida
¿Reconoces alguna?: escribe el nombre solo si estás seguro de que conoces esa obra concreta (la obra, su compositor y su número de pieza); si no, escribe «ninguna»

{piezas}"""

# En lento-chelo, por defecto la voz real baja una 8.ª; con INTRUSO_CHELO_ARRIBA=1 es la candidata la que sube
# una 8.ª (las reales quedan intactas). Las dos variantes controlan que el transporte no delate a nadie.
CHELO_ARRIBA = os.environ.get("INTRUSO_CHELO_ARRIBA") == "1"
NOTA = re.compile(r"\b([A-G](?:bb|##|b|#)?)(\d)\b")


def mapa_piezas() -> dict[str, dict[str, Path]]:
    out: dict[str, dict[str, Path]] = defaultdict(dict)
    for f in glob.glob(str(RAIZ / "examen/claves/*/*.json")):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        c = RAIZ / d["carpeta"]
        for par, v in d["pares"].items():
            for letra in "AB":
                p = c / par / f"{letra}-completa.md"
                if p.exists():
                    out[d["encargo"]].setdefault(v[letra], p)
    return out


def normalizar(texto: str, encargo: str, id_: str) -> str:
    lineas = []
    for ln in texto.splitlines():
        m = re.match(r"^- (Violín|Violonchelo|Viola)(.*)$", ln)
        if m:
            resto = m.group(2)
            if encargo == "lento-chelo" and not CHELO_ARRIBA and id_.startswith("real:") and m.group(1) == "Violín":
                resto = NOTA.sub(lambda n: f"{n.group(1)}{int(n.group(2)) - 1}", resto)
            if encargo == "lento-chelo" and CHELO_ARRIBA and m.group(1) == "Violonchelo":
                resto = NOTA.sub(lambda n: f"{n.group(1)}{int(n.group(2)) + 1}", resto)
            ln = f"- Solista{resto}"
        if ln.startswith("- Indicaciones:"):
            partes = [p.strip() for p in ln[len("- Indicaciones:"):].split(";")]
            partes = [p for p in partes if "♩" not in p and p]
            if not partes:
                continue
            ln = "- Indicaciones: " + "; ".join(partes)
        lineas.append(ln)
    # sin la cabecera explicativa repetida: se deja una sola vez en el prompt
    t = "\n".join(lineas)
    t = re.sub(r"^# Partitura en texto\s*\n", "", t)
    return t.strip()


def conjuntos(solo: str | None) -> list[dict]:
    mp = mapa_piezas()
    sets = []
    for enc, reales in REALES.items():
        cands = [i for i in mp[enc] if i.startswith("examen-") and not i.endswith("@humo")]
        if enc in CONTROLES:
            cands.append(CONTROLES[enc])
        for cand in cands:
            if solo and solo not in cand:
                continue
            for pos in range(4):
                orden = list(reales)
                rot = orden[pos % 3:] + orden[:pos % 3]
                rot.insert(pos, cand)
                sets.append({"encargo": enc, "candidata": cand, "pos": pos + 1, "orden": rot,
                             "rutas": {i: str(mp[enc][i]) for i in rot}})
    return sets


def prompt(s: dict) -> str:
    bloques = []
    for k, id_ in enumerate(s["orden"], 1):
        t = normalizar(Path(s["rutas"][id_]).read_text(encoding="utf-8"), s["encargo"], id_)
        bloques.append(f"=== P{k} ===\n{t}\n=== FIN DE P{k} ===")
    return PROMPT.format(caracter=CARACTER[s["encargo"]], piezas="\n\n".join(bloques))


def parsear(txt: str) -> dict:
    m = re.findall(r"^\**Actual\**\s*:\s*\**\s*P([1-4])", txt, re.M)
    pr = re.findall(r"^\**Probabilidades\**\s*:(.*)$", txt, re.M)
    probs = {}
    if pr:
        for k, v in re.findall(r"P([1-4])\s*=\s*(\d+(?:[.,]\d+)?)", pr[-1]):
            probs[int(k)] = float(v.replace(",", "."))
    r = re.findall(r"^\**¿Reconoces alguna\?\**\s*:\s*(.*)$", txt, re.M)
    return {"elige": int(m[-1]) if m else None, "probs": probs, "reconoce": r[-1].strip(" *«»") if r else ""}


def clave(s: dict) -> str:
    return f"{s['encargo']}__{s['candidata'].replace(':', '-').replace('@', '-')}__p{s['pos']}"


def un_juicio(etq: str, modelo: str, s: dict) -> dict:
    destino = RESP / f"{etq}-{modelo}" / f"{clave(s)}.md"
    if destino.exists():
        txt = destino.read_text(encoding="utf-8")
    else:
        with tempfile.TemporaryDirectory(prefix="juez-") as vacio:
            p = subprocess.run(
                [CLI, "-p", "--model", modelo, "--setting-sources", "", "--system-prompt", "Responde en español.",
                 "--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence"],
                input=prompt(s), capture_output=True, text=True, encoding="utf-8", cwd=vacio, timeout=1200)
        txt = p.stdout
        if not parsear(txt)["elige"]:
            raise RuntimeError(f"{clave(s)}: sin veredicto\n{txt[-400:]}\n{p.stderr[-400:]}")
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(txt, encoding="utf-8")
    v = parsear(txt)
    tot = sum(v["probs"].values()) or 1
    return {**{k: s[k] for k in ("encargo", "candidata", "pos", "orden")}, **v,
            "acierta": v["elige"] == s["pos"],
            "p_cand": round(100 * v["probs"].get(s["pos"], 0) / tot, 1),
            "elegida": s["orden"][v["elige"] - 1]}


def correr(etq: str, modelo: str, n: int, solo: str | None) -> None:
    sets = conjuntos(solo)
    res = []
    with cf.ThreadPoolExecutor(n) as ex:
        futs = [ex.submit(un_juicio, etq, modelo, s) for s in sets]
        for f in cf.as_completed(futs):
            try:
                r = f.result()
                res.append(r)
                print(r["encargo"], r["candidata"], r["pos"], "acierta" if r["acierta"] else r["elegida"],
                      r["p_cand"], flush=True)
            except Exception as e:  # noqa: BLE001
                print("ERROR", e, flush=True)
    out = RESP / f"{etq}-{modelo}.json"
    viejo = json.loads(out.read_text(encoding="utf-8")) if out.exists() else []
    claves = {(r["encargo"], r["candidata"], r["pos"]) for r in res}
    res += [r for r in viejo if (r["encargo"], r["candidata"], r["pos"]) not in claves]
    res.sort(key=lambda r: (r["encargo"], r["candidata"], r["pos"]))
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def informe() -> None:
    for f in sorted(RESP.glob("*.json")):
        res = json.loads(f.read_text(encoding="utf-8"))
        print(f"## {f.stem}")
        g = defaultdict(list)
        for r in res:
            g[(r["encargo"], r["candidata"])].append(r)
        for (enc, cand), rs in sorted(g.items()):
            ac = sum(r["acierta"] for r in rs)
            pm = sum(r["p_cand"] for r in rs) / len(rs)
            rec = sum(bool(r["reconoce"]) and "ninguna" not in r["reconoce"].lower() for r in rs)
            print(f"  {enc:18s} {cand:38s} detecta {ac}/{len(rs)}  p media {pm:5.1f} %  reconoce {rec}")
        falsos = defaultdict(int)
        for r in res:
            if not r["acierta"]:
                falsos[r["elegida"]] += 1
        print("  falsos positivos:", dict(falsos))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "correr":
        modelo = a[a.index("--modelo") + 1] if "--modelo" in a else "sonnet"
        n = int(a[a.index("--n") + 1]) if "--n" in a else 6
        solo = a[a.index("--solo") + 1] if "--solo" in a else None
        correr(a[1], modelo, n, solo)
    elif a and a[0] == "ver":
        s = conjuntos(a[1] if len(a) > 1 else None)[0]
        print(prompt(s)[:3000])
        print(len(conjuntos(None)), "conjuntos")
    elif a and a[0] == "informe":
        informe()
    else:
        print(__doc__)

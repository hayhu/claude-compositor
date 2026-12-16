"""Piloto: Codex (otra familia de modelos) como juez simbólico J2, a ciegas y en los dos órdenes.

    python -I docs/investigacion/jueces-audio/codex_juez.py montar          # kits en la carpeta temporal
    python -I docs/investigacion/jueces-audio/codex_juez.py juzgar [ids...]  # codex exec, solo lectura
    python -I docs/investigacion/jueces-audio/codex_juez.py revelar          # → codex/resultados.json

Cada juicio va en una carpeta temporal propia que solo contiene el texto de las dos partituras (A, B) y los
ejemplos resueltos que J2 lee (con los textos que citan). Sin claves, sin nombres de fichero con etiquetas.
Codex se lanza con `codex exec -s read-only --ephemeral --skip-git-repo-check -C <kit>`: no se toca su
configuración, no se quitan el sandbox ni las aprobaciones. Como el sandbox no deja escribir, la respuesta
completa (ficha y bloque) se pide como mensaje final y se guarda con `-o`. Los eventos (`--json`) se guardan para
auditar qué ficheros abrió.
"""
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
INV = RAIZ / "docs" / "investigacion"
EB = INV / "evaluador-banda"
ANC = INV / "ancla-tema" / "control"
EXP3 = RAIZ / "docs" / "calibracion-discriminacion" / "exp3"
SJ = INV / "sencillez-justa"
SALIDA = AQUI / "codex"
TMP = Path(os.environ.get("CODEX_KIT_TMP", Path(os.environ.get("TEMP", "/tmp")) / "codex-kit-juez"))

PARES_T = [f"T{i:02d}" for i in range(1, 11)]          # maestro frente a menor (J2: 15/20)
PARES_L = ["L02", "L03", "L04", "L07"]                   # maestro frente a LLM, sin reconocimiento en J2
PARES_ANCLA = ["p01", "p07", "p09", "p11", "p02", "p12"]  # nuestros/H0 frente a reales; reales frente a reales
EJ_EXP3_PARES = ["Q94", "Q85", "Q70", "Q12", "Q60"]
EJ_SJ_TEXTOS = ["schumann-op124-16", "kuhlau-op20-1-2", "schumann-op68-1", "burgmuller-op100-1",
                "mozart-k379-tema", "laub-op7"]

ENCARGO_TEMA = ("Juzga el tema (la melodía con su bajo y su armonía) y la música que promete, no la riqueza del "
                "acompañamiento.")

PIE = """
---
Nota de ejecución: estás en un sandbox de solo lectura y no puedes escribir ficheros. Escribe todo lo que
pediría el fichero de respuesta (la ficha, el canto mental, las capas y el bloque final) como tu respuesta final,
terminando con el bloque «Mejor / Confianza / Por qué / Qué la decide / ¿Reconoces alguna?». Los ficheros están
en la carpeta de trabajo actual: `A-completa.md`, `B-completa.md`, `A.md`, `B.md` y `ejemplos/`. No abras nada
fuera de esta carpeta.
"""


def instrucciones() -> str:
    t = (EB / "juez" / "instrucciones-J2.md").read_text(encoding="utf-8")
    t = t.replace(str(EXP3 / "ejemplos-resueltos.md"), "ejemplos/exp3-ejemplos-resueltos.md")
    t = t.replace(str(SJ / "ejemplos-resueltos-v2.md"), "ejemplos/ejemplos-resueltos-v2.md")
    t = t.replace("En la carpeta que se te indica", "En la carpeta de trabajo")
    assert "D:\\" not in t, t
    return t


def ejemplos(dest: Path):
    e = dest / "ejemplos"
    e.mkdir(parents=True, exist_ok=True)
    t3 = (EXP3 / "ejemplos-resueltos.md").read_text(encoding="utf-8")
    t3 = t3.replace(str(EXP3 / "kit"), "ejemplos\\exp3-kit")
    (e / "exp3-ejemplos-resueltos.md").write_text(t3, encoding="utf-8")
    for q in EJ_EXP3_PARES:
        for f in ("A.abc", "B.abc"):
            d = e / "exp3-kit" / q
            d.mkdir(parents=True, exist_ok=True)
            shutil.copy2(EXP3 / "kit" / q / f, d / f)
    tv = (SJ / "ejemplos-resueltos-v2.md").read_text(encoding="utf-8")
    tv = tv.replace("docs/investigacion/sencillez-justa/textos/", "ejemplos/sj-textos/")
    tv = tv.replace("docs/calibracion-discriminacion/exp3/ejemplos-resueltos.md", "ejemplos/exp3-ejemplos-resueltos.md")
    (e / "ejemplos-resueltos-v2.md").write_text(tv, encoding="utf-8")
    (e / "sj-textos").mkdir(exist_ok=True)
    for i in EJ_SJ_TEXTOS:
        for suf in (".md", ".red.md"):
            shutil.copy2(SJ / "textos" / f"{i}{suf}", e / "sj-textos" / f"{i}{suf}")


def juicios() -> list[dict]:
    enc = json.loads((EB / "juez" / "encargos.json").read_text(encoding="utf-8"))
    car = {x["cod"]: x["caracter"] for x in enc if x["cond"] == "J2"}
    res = []
    for cod in PARES_T + PARES_L:
        for orden, sub in (("o1", "v2"), ("o2", "v2-invertido")):
            res.append({"id": f"{cod}-{orden}", "fuente": EB / "juez" / sub / cod,
                        "encargo": f"Las dos piezas son {car[cod]}.", "tema": False})
    enc_a = json.loads((ANC / "encargos.json").read_text(encoding="utf-8"))
    for p in PARES_ANCLA:
        for orden in ("o1", "o2"):
            res.append({"id": f"{p}-{orden}", "fuente": ANC / "kits" / p / orden,
                        "encargo": enc_a[f"{p}/{orden}"], "tema": True})
    return res


def montar():
    if TMP.exists():
        shutil.rmtree(TMP)
    for j in juicios():
        d = TMP / j["id"]
        d.mkdir(parents=True)
        for f in ("A.md", "B.md", "A-completa.md", "B-completa.md"):
            shutil.copy2(j["fuente"] / f, d / f)
        ejemplos(d)
        # ningún fichero con clave, respuesta ni plan
        assert not any(x.name in ("clave.json", "respuesta.md") for x in d.rglob("*"))
    print(len(juicios()), "kits en", TMP)


def prompt(j: dict) -> str:
    t = instrucciones() + "\n\n## Encargo\n\n" + j["encargo"]
    if j["tema"]:
        t += " " + ENCARGO_TEMA
    return t + "\n" + PIE


def juzgar(ids: list[str]):
    SALIDA.mkdir(parents=True, exist_ok=True)
    codex = shutil.which("codex") or shutil.which("codex.cmd")
    for j in juicios():
        if ids and j["id"] not in ids:
            continue
        out = SALIDA / f"{j['id']}.md"
        if out.exists() and out.stat().st_size > 200:
            continue
        kit = TMP / j["id"]
        cmd = [codex, "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check", "--color", "never",
               "--json", "-C", str(kit), "-o", str(out), "-"]
        r = subprocess.run(cmd, input=prompt(j), capture_output=True, text=True, encoding="utf-8", timeout=1800)
        (SALIDA / f"{j['id']}.eventos.jsonl").write_text(r.stdout, encoding="utf-8")
        if r.returncode != 0:
            (SALIDA / f"{j['id']}.error.txt").write_text(r.stderr[-5000:], encoding="utf-8")
        print(j["id"], "rc", r.returncode, "bytes", out.stat().st_size if out.exists() else 0, flush=True)


def leer(t: str) -> dict:
    def g(pat):
        m = re.findall(pat, t, flags=re.I | re.M)
        return m[-1].strip() if m else None
    mejor = g(r"^\W*Mejor\W*:\W*([AB])\b")
    conf = g(r"^\W*Confianza\W*:\W*(\d)")
    rec = g(r"^\W*¿?Reconoces alguna\??\W*:\s*(.*)$") or ""
    return {"mejor": mejor, "confianza": int(conf) if conf else None, "reconoce": rec}


def reconoce(txt: str) -> bool:
    """Nombra una obra concreta (regla de J2): «ninguna» sin más no; una atribución de estilo tampoco."""
    s = txt.lower().strip(" *")
    if s.startswith("ninguna"):
        # «ninguna (suena a ...)» se acepta salvo que dé número de obra
        return bool(re.search(r"\b(op\.|k\.|bwv|hob|rv|hwv|woo|d\.)\s*\d", s))
    return True


def j2_ancla(p: str, orden: str) -> str | None:
    r = ANC / "kits" / p / orden / "respuesta.md"
    return leer(r.read_text(encoding="utf-8"))["mejor"] if r.exists() else None


def resumen(filas: list[dict]) -> dict:
    def frac(xs, k):
        xs = [x for x in xs if x.get(k) is not None]
        return [sum(bool(x[k]) for x in xs), len(xs)]
    r = {}
    for tipo in ("menor", "llm", "ancla"):
        xs = [f for f in filas if f["tipo"] == tipo]
        lim = [f for f in xs if not f["reconoce_obra"]]
        por = {}
        for f in xs:
            por.setdefault(f["cod"], []).append(f)
        dobles = [g for g in por.values() if len(g) == 2]
        r[tipo] = {
            "juicios": len(xs),
            "acierta_todos": frac(xs, "acierta"), "acierta_sin_reconocer": frac(lim, "acierta"),
            "acuerdo_j2": frac(xs, "acuerdo_j2"), "acuerdo_j2_sin_reconocer": frac(lim, "acuerdo_j2"),
            "elige_A": [sum(f["mejor"] == "A" for f in xs), len(xs)],
            "pares_coherentes": [sum(g[0]["elegido"] == g[1]["elegido"] for g in dobles), len(dobles)],
            "reconoce_obra": [sum(f["reconoce_obra"] for f in xs), len(xs)],
            "confianza_media": round(sum(f["confianza"] or 0 for f in xs) / max(1, len(xs)), 2),
        }
    todos = filas
    r["global"] = {"elige_A": [sum(f["mejor"] == "A" for f in todos), len(todos)],
                   "acuerdo_j2": frac(todos, "acuerdo_j2")}
    return r


def revelar():
    sys.stdout.reconfigure(encoding="utf-8")
    clave_eb = json.loads(base64.b64decode((EB / "datos" / "clave-juez.b64").read_text(encoding="ascii")))
    j2 = json.loads((EB / "datos" / "juez.json").read_text(encoding="utf-8"))["juicios"]
    j2i = {(x["cod"], "o1" if x["orden"] == "v2" else "o2"): x for x in j2 if x["cond"] == "J2"}
    clave_a = json.loads((ANC / "clave.json").read_text(encoding="utf-8"))
    filas = []
    for j in juicios():
        out = SALIDA / f"{j['id']}.md"
        if not out.exists():
            continue
        x = leer(out.read_text(encoding="utf-8"))
        cod, orden = j["id"].rsplit("-", 1)
        fila = {"id": j["id"], "cod": cod, "orden": orden, **x, "reconoce_obra": reconoce(x["reconoce"])}
        if cod[0] in "TL":
            v = clave_eb[cod]
            sub = "v2" if orden == "o1" else "v2-invertido"
            fila["tipo"] = "menor" if cod[0] == "T" else "llm"
            fila["elegido"] = v[sub][x["mejor"]] if x["mejor"] else None
            fila["maestro_en"] = "A" if v[sub]["A"] == v["maestro"] else "B"
            fila["acierta"] = fila["elegido"] == v["maestro"]
            jj = j2i.get((cod, orden))
            fila["j2_elegido"] = jj["elegido"] if jj else None
            fila["j2_reconoce"] = bool(jj and jj["reconoce"])
            fila["acuerdo_j2"] = fila["elegido"] == fila["j2_elegido"]
        else:
            v = clave_a[f"{cod}/{orden}"]
            fila["tipo"] = "ancla"
            fila["A"], fila["B"] = v["A"], v["B"]
            fila["elegido"] = v[x["mejor"]] if x["mejor"] else None
            jm = j2_ancla(cod, orden)
            fila["j2_elegido"] = v[jm] if jm else None
            fila["acuerdo_j2"] = fila["elegido"] == fila["j2_elegido"]
            propias = {"rondo", "tarantela", "arioso", "vals-a"}
            if "h0-lb02" in (v["A"], v["B"]):
                fila["acierta"] = fila["elegido"] != "h0-lb02"   # control negativo: gana el real
            else:
                fila["acierta"] = None
            fila["propia"] = next((p for p in (v["A"], v["B"]) if p in propias), None)
        filas.append(fila)
    filas = [f for f in filas if f.get("mejor")]
    res = resumen(filas)
    (SALIDA / "resultados.json").write_text(json.dumps({"juicios": filas, "resumen": res}, ensure_ascii=False,
                                                       indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    for f in filas:
        print(f["id"], f.get("mejor"), f.get("confianza"), f.get("elegido"), "ok" if f.get("acierta") else
              ("—" if f.get("acierta") is None else "MAL"), "J2=" + str(f.get("j2_elegido")),
              "REC:" + f["reconoce"][:60] if f["reconoce_obra"] else "")


# ------------------------------------------------------------------ variante absoluta (una pieza por sesión)
# Diagnóstico del sesgo de orden: si Codex elige casi siempre la pieza que lee primero, se le quita el orden
# juzgando cada pieza sola, con nota de 1 a 10, y se compara después.
PARES_ABS = ["T01", "T02", "T03", "T04", "T05"]


def instrucciones_abs() -> str:
    t = instrucciones()
    t = t.replace("hay dos piezas, A y B, en texto: `A-completa.md` y `B-completa.md`",
                  "hay una pieza, P, en texto: `P-completa.md`")
    t = t.replace("y `A.md` y `B.md` (la reducción a melodía y bajo)", "y `P.md` (la reducción a melodía y bajo)")
    t = t.replace("Son dos piezas **distintas** del mismo carácter (se\nindica en el encargo), en la misma tonalidad "
                  "(transportadas), desde el comienzo hasta un cierre de frase.",
                  "Es una pieza del carácter que se indica en el encargo,\ndesde el comienzo hasta un cierre de frase.")
    t = t.replace("¿Cuál es mejor música, la que un músico querría tocar y un\npúblico querría volver a oír?",
                  "¿Es buena música, la que un músico querría tocar y un\npúblico querría volver a oír?")
    t = t.replace("escribe en el fichero de respuesta, para cada pieza:", "escribe en tu respuesta:")
    t = t.replace("Pueden\nser de un gran compositor", "Puede\nser de un gran compositor")
    t = t.replace("¿Reconoces alguna?: A / B / ninguna (y cuál)", "¿La reconoces?: sí (cuál) / ninguna")
    t = re.sub(r"Mejor: A \| B\n", "Nota: 1–10 (5 = compositor menor correcto; 8 = gran compositor en una pieza "
               "sencilla; 10 = obra maestra)\n", t)
    return t


def montar_abs():
    for cod in PARES_ABS:
        for letra in "AB":
            d = TMP / f"abs-{cod}-{letra}"
            if d.exists():
                shutil.rmtree(d)
            d.mkdir(parents=True)
            src = EB / "juez" / "v2" / cod
            for f, g in ((f"{letra}-completa.md", "P-completa.md"), (f"{letra}.md", "P.md")):
                txt = (src / f).read_text(encoding="utf-8")
                txt = re.sub(rf"^# (.*?)\b{letra}\s*$", r"# \1P", txt, count=1, flags=re.M)
                (d / g).write_text(txt, encoding="utf-8")
            ejemplos(d)


def juzgar_abs():
    enc = json.loads((EB / "juez" / "encargos.json").read_text(encoding="utf-8"))
    car = {x["cod"]: x["caracter"] for x in enc if x["cond"] == "J2"}
    codex = shutil.which("codex") or shutil.which("codex.cmd")
    pie = PIE.replace("`A-completa.md`, `B-completa.md`, `A.md`, `B.md`", "`P-completa.md`, `P.md`") \
             .replace("«Mejor / Confianza", "«Nota / Confianza")
    for cod in PARES_ABS:
        for letra in "AB":
            out = SALIDA / f"abs-{cod}-{letra}.md"
            if out.exists() and out.stat().st_size > 200:
                continue
            kit = TMP / f"abs-{cod}-{letra}"
            p = instrucciones_abs() + f"\n\n## Encargo\n\nLa pieza es {car[cod]}.\n" + pie
            cmd = [codex, "exec", "-s", "read-only", "--ephemeral", "--skip-git-repo-check", "--color", "never",
                   "--json", "-C", str(kit), "-o", str(out), "-"]
            r = subprocess.run(cmd, input=p, capture_output=True, text=True, encoding="utf-8", timeout=1800)
            (SALIDA / f"abs-{cod}-{letra}.eventos.jsonl").write_text(r.stdout, encoding="utf-8")
            print(cod, letra, "rc", r.returncode, flush=True)


def revelar_abs():
    sys.stdout.reconfigure(encoding="utf-8")
    clave_eb = json.loads(base64.b64decode((EB / "datos" / "clave-juez.b64").read_text(encoding="ascii")))
    filas = []
    for cod in PARES_ABS:
        notas = {}
        for letra in "AB":
            f = SALIDA / f"abs-{cod}-{letra}.md"
            if not f.exists():
                continue
            t = f.read_text(encoding="utf-8")
            m = re.findall(r"^\W*Nota\W*:\W*(\d+(?:[.,]\d)?)", t, flags=re.M | re.I)
            rec = re.findall(r"^\W*¿?(?:La reconoces|Reconoces alguna)\??\W*:\s*(.*)$", t, flags=re.M | re.I)
            notas[clave_eb[cod]["v2"][letra]] = {"nota": float(m[-1].replace(",", ".")) if m else None,
                                                 "reconoce": rec[-1] if rec else ""}
        if len(notas) == 2:
            mae, otro = clave_eb[cod]["maestro"], clave_eb[cod]["otro"]
            nm, no = notas[mae]["nota"], notas[otro]["nota"]
            filas.append({"cod": cod, "maestro": mae, "nota_maestro": nm, "otro": otro, "nota_otro": no,
                          "acierta": None if nm is None or no is None or nm == no else nm > no,
                          "reconoce": {k: v["reconoce"] for k, v in notas.items()}})
    (SALIDA / "resultados-absoluto.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in filas:
        print(f["cod"], f["maestro"], f["nota_maestro"], "|", f["otro"], f["nota_otro"], "→", f["acierta"])


if __name__ == "__main__":
    if sys.argv[1] in ("montar_abs", "juzgar_abs", "revelar_abs"):
        globals()[sys.argv[1]]()
        sys.exit()
    accion = sys.argv[1]
    if accion == "montar":
        montar()
    elif accion == "juzgar":
        juzgar(sys.argv[2:])
    elif accion == "revelar":
        revelar()

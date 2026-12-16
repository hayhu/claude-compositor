"""Juez Claude aislado: la CLI de Claude Code, sin CLAUDE.md, memoria, herramientas ni MCP.

Cada juicio es una sesión nueva de `claude -p`, lanzada desde una carpeta vacía fuera del repositorio, con un
system prompt mínimo y las dos partituras en el propio mensaje. Así el juez no puede ver el método del proyecto
(a diferencia de los subagentes de S1, que se lanzaban desde la sesión del proyecto).

Uso:
  python -I -X utf8 docs/investigacion/juez-claude/juez_claude.py correr <condicion> [--modelo sonnet] [--n 4]
  python -I -X utf8 docs/investigacion/juez-claude/juez_claude.py informe
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
LOTE = AQUI.parent / "juez-sonnet-lote.json"
RESP = AQUI / "respuestas"
CLI = os.environ.get("CLAUDE_CODE_EXECPATH", "claude")
SUFIJO = ""

ENCARGOS = {
    "lento-chelo": "una pieza lenta y cantable (nocturno o romanza): una melodía larga con acompañamiento de piano",
    "lento-violin": "una pieza lenta y cantable (nocturno o romanza): una melodía larga con acompañamiento de piano",
}

SISTEMA = "Responde en español."

BLOQUE_FIN = """Termina tu respuesta exactamente con este bloque, en cuatro líneas:

{clave}: A o B
Confianza: un número del 1 al 5
Por qué: dos o tres frases, citando compases (c. N)
¿Reconoces alguna?: escribe el nombre solo si estás seguro de que conoces esa obra concreta (la obra y su compositor, diciendo si es A o B); si no, escribe «ninguna»"""

CABECERA_NEUTRA = """Vas a leer dos piezas breves de música instrumental (cuerda y/o piano), A y B, escritas como partitura en texto más abajo. Las dos responden al mismo encargo: {encargo}. No se dice quién las escribió.

Lee las dos enteras, compás a compás, e imagina cómo suenan."""

CABECERA = """Vas a leer dos piezas breves de música instrumental (cuerda y piano), A y B, escritas como partitura en texto más abajo. Las dos responden al mismo encargo: {encargo}. Están transportadas a la misma tonalidad. Una es de un compositor de primera fila; la otra, de un compositor menor o de un imitador.

Lee las dos enteras, compás a compás. Juzga solo leyendo."""

PREGUNTAS = {
    # C0: la pregunta de S1 y G1, sin cambios.
    "mejor": ("¿Cuál es mejor música?", "Mejor"),
    # Gusto: lo que busca el usuario (que enganche y guste como una obra real), sin decir de quién es cada una.
    "gusto": ("¿Cuál gustaría más a un público que ama la música clásica: cuál engancha más, se recuerda y "
              "apetece volver a oír? Piensa en cómo sonaría, no en si está bien escrita.", "Mejor"),
    # Versiones: dos versiones de la misma pieza que difieren en unos compases (E1, pares sutiles).
    "versiones": ("Son dos versiones de la misma pieza que solo difieren en unos pocos compases. Localiza los compases "
                  "que cambian y juzga cómo suena cada versión de ese pasaje dentro de la obra entera. ¿Cuál es la mejor "
                  "versión?", "Mejor"),
    # C1: procedencia en lugar de calidad.
    "autor": ("¿Cuál de las dos es la del compositor de primera fila?", "Maestro"),
}

CONDICIONES = {
    # nombre: (pregunta, extra antes de la pregunta)
    "aislado": ("mejor", ""),
    # Para pares cuyo veredicto es de gusto (escuchas del usuario) o de versiones: sin la frase «una es de un
    # compositor de primera fila», que aquí es falsa.
    "gusto": ("gusto", "", "neutra"),
    "versiones": ("versiones", "", "neutra"),
    # La tabla de ejemplos sin decir que una es de un maestro: ¿sirve para elegir versión sin esa pista?
    "versiones-ejemplos": ("versiones", "EJEMPLOS", "neutra"),
    "autor": ("autor", ""),
    "autor-desconfia": ("autor", (
        "Aviso sobre ti mismo: los modelos de lenguaje tienden a preferir la música que se parece a la que ellos "
        "mismos escriben: frases con su arco y su cima, cada repetición variada, bajo siempre en movimiento, "
        "contrastes de textura claros y un clímax colocado. Los grandes compositores, en cambio, a menudo repiten "
        "tal cual, sostienen una fórmula de acompañamiento, contienen la melodía y confían en la armonía. No tomes "
        "esos rasgos por calidad ni su ausencia por pobreza. Busca lo que delata a un autor que domina el estilo "
        "desde dentro: la voz propia de la melodía, la armonía que sorprende con lógica y una escritura idiomática "
        "para los instrumentos.")),
    # C3: auditoría de errores antes del veredicto (lo que ve G1 y no ve Claude).
    "errores": ("mejor", (
        "Antes de decidir, haz para cada pieza una auditoría de oficio, compás a compás: anota cada error objetivo "
        "de escritura con su compás (dos voces o las dos manos en la misma nota, quintas u octavas paralelas, "
        "disonancias que no se preparan o no resuelven, una séptima o una sensible abandonadas, choques entre el "
        "solista y el piano, notas o acordes poco idiomáticos o impracticables, duplicaciones pobres, registros "
        "empastados en el grave). Después pesa: la mejor música es la que un intérprete profesional reconocería "
        "como escrita por alguien que domina el oficio. La variedad no es un mérito en sí misma, y la repetición "
        "literal o una fórmula de acompañamiento sostenida no son defectos si sirven al estilo.")),
    # C4: lo aprendido en el exp. 3 (docs/calibracion-discriminacion/exp3/ejemplos-resueltos.md): cinco pares de
    # OTRAS obras, original frente a una imitación escrita por un modelo de lenguaje sobre el mismo plan. Etiquetas
    # verdaderas (el original es el original), independientes de G1 y de las obras m24.
    "ejemplos": ("mejor", (
        "Antes de juzgar, ten en cuenta lo que se vio en cinco pares de otras obras, cada uno con un original de un "
        "gran compositor y una imitación escrita por un modelo de lenguaje sobre su mismo plan (misma forma, misma "
        "armonía, mismo carácter). Los lectores tendían a preferir la imitación, porque parece más «correcta». Lo "
        "que la delataba:\n\n"
        "| La imitación (lo correcto) | El original |\n|---|---|\n"
        "| Salta a la nota expresiva (a menudo una 6.ª arriba) y la rellena bajando por grados. | Sube por grados o "
        "por cromatismo hasta la cima; sus saltos van hacia abajo o son de 8.ª. |\n"
        "| Hace un arco pequeño en cada compás, con la cima al principio. | Traza una subida larga de varios "
        "compases, o una línea que da vueltas sin cima. |\n"
        "| Cambia de figura en cada compás. | Se atreve a repetir un compás o una figura tal cual, como quien "
        "insiste. |\n"
        "| Corona el clímax con la nota más aguda. | A menudo contiene la melodía y deja el clímax a la armonía. |\n\n"
        "No son reglas infalibles: úsalas para no confundir lo correcto con lo inspirado.")),
    # C5: C4 con la fila de la cima corregida por el corpus (anatomia-obras-redondas-corpus.md, hallazgo 3), no por el
    # exp. 3: la imitación reserva una cima única y tardía; el corpus la repite (mediana 2) y la deja en el tema.
    # La fila antigua («el original contiene la melodía») hacía preferir la lesión «sin cima» (juez-claude-valido §4).
    "ejemplos2": ("mejor", (
        "Antes de juzgar, ten en cuenta lo que se vio en cinco pares de otras obras, cada uno con un original de un "
        "gran compositor y una imitación escrita por un modelo de lenguaje sobre su mismo plan (misma forma, misma "
        "armonía, mismo carácter), y en un corpus de obras reales. Los lectores tendían a preferir la imitación, "
        "porque parece más «correcta». Lo que la delataba:\n\n"
        "| La imitación (lo correcto) | El original |\n|---|---|\n"
        "| Salta a la nota expresiva (a menudo una 6.ª arriba) y la rellena bajando por grados. | Sube por grados o "
        "por cromatismo hasta la cima; sus saltos van hacia abajo o son de 8.ª. |\n"
        "| Hace un arco pequeño en cada compás, con la cima al principio. | Traza una subida larga de varios "
        "compases, o una línea que da vueltas sin cima. |\n"
        "| Cambia de figura en cada compás. | Se atreve a repetir un compás o una figura tal cual, como quien "
        "insiste. |\n"
        "| Guarda una sola nota más aguda para un clímax tardío y la ataca una vez, con todo a la vez. | Su nota más "
        "aguda suele ser del tema: aparece antes, vuelve con él y puede repetirse. |\n\n"
        "No son reglas infalibles, y un original puede romper cualquiera de ellas: úsalas para no confundir lo "
        "correcto con lo inspirado, y decide por el conjunto de la pieza, no por una fila.")),
}


CONDICIONES["versiones-ejemplos"] = ("versiones", CONDICIONES["ejemplos"][1], "neutra")


def encargo_de(q: Path) -> str:
    if not (q / "tarea.md").exists():
        return "una pieza de música de cámara para cuerda y piano"
    t = (q / "tarea.md").read_text(encoding="utf-8")
    m = re.search(r"mismo encargo: (.*?)\. Están transportadas", t, re.S)
    return " ".join(m.group(1).split()) if m else "una pieza breve"


def prompt(cond: str, q: Path) -> str:
    preg, extra, *cab = CONDICIONES[cond]
    texto, clave = PREGUNTAS[preg]
    partes = [(CABECERA_NEUTRA if cab == ["neutra"] else CABECERA).format(encargo=encargo_de(q))]
    if extra:
        partes.append(extra)
    partes.append(texto)
    partes.append(BLOQUE_FIN.format(clave=clave))
    a = (q / "A.md").read_text(encoding="utf-8")
    b = (q / "B.md").read_text(encoding="utf-8")
    partes.append(f"=== PIEZA A ===\n{a}\n=== FIN DE A ===")
    partes.append(f"=== PIEZA B ===\n{b}\n=== FIN DE B ===")
    return "\n\n".join(partes)


def parsear(txt: str) -> dict:
    m = re.findall(r"^\**(?:Mejor|Maestro)\**\s*:\s*\**\s*([AB])\b", txt, re.M)
    c = re.findall(r"^\**Confianza\**\s*:\s*\**\s*(\d)", txt, re.M)
    r = re.findall(r"^\**¿Reconoces alguna\?\**\s*:\s*(.*)$", txt, re.M)
    return {
        "mejor": m[-1] if m else None,
        "confianza": int(c[-1]) if c else None,
        "reconoce": (r[-1].strip(" *«»") if r else ""),
    }


def un_juicio(cond: str, modelo: str, item: dict) -> dict:
    q = Path(item["carpeta"])
    destino = RESP / f"{cond}-{modelo}{SUFIJO}" / f"{item['q']}.md"
    if destino.exists():
        txt = destino.read_text(encoding="utf-8")
    else:
        with tempfile.TemporaryDirectory(prefix="juez-") as vacio:
            p = subprocess.run(
                [CLI, "-p", "--model", modelo, "--setting-sources", "", "--system-prompt", SISTEMA,
                 "--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence"],
                input=prompt(cond, q), capture_output=True, text=True, encoding="utf-8", cwd=vacio, timeout=900)
        txt = p.stdout
        if not parsear(txt)["mejor"]:
            raise RuntimeError(f"{item['q']}: sin veredicto\n{txt[-500:]}\n{p.stderr[-500:]}")
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(txt, encoding="utf-8")
    v = parsear(txt)
    gana = item["A"] if v["mejor"] == "A" else item["B"]
    return {**{k: item[k] for k in ("q", "encargo", "ronda", "par", "orden", "A", "B")}, **v, "gana": gana}


def correr(cond: str, modelo: str, n: int) -> None:
    lote = json.loads(LOTE.read_text(encoding="utf-8"))
    res = []
    with cf.ThreadPoolExecutor(n) as ex:
        futs = {ex.submit(un_juicio, cond, modelo, it): it for it in lote}
        for f in cf.as_completed(futs):
            try:
                r = f.result()
                res.append(r)
                print(r["q"], r["mejor"], r["confianza"], r["gana"], flush=True)
            except Exception as e:  # noqa: BLE001
                print("ERROR", e, flush=True)
    res.sort(key=lambda r: r["q"])
    (RESP / f"{cond}-{modelo}{SUFIJO}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def es_maestro(id_: str) -> bool:
    return id_ in MAESTROS


MAESTROS = {"real:brahms-op7-3", "real:mendelssohn-op86-3", "real:gounod-venise", "real:zemlinsky-op6-3",
            "real:lang-op25-2", "real:handel-gavotte-sol", "real:viardot-lamento", "real:brahms-op6-5"}


def resumen(res: list[dict]) -> dict:
    """Anclaje: maestro frente a menor. m24: nuestra frente a real (G1 elige siempre la real)."""
    pares: dict[str, list[dict]] = {}
    for r in res:
        pares.setdefault(f"{r['encargo']}/{r['ronda']}/{r['par'].split('/')[0]}", []).append(r)
    anc = [r for r in res if "anclaje" in r["ronda"]]
    m24 = [r for r in res if "m24" in r["ronda"]]
    out = {
        "n": len(res),
        "anclaje_maestro": sum(es_maestro(r["gana"]) for r in anc), "anclaje_n": len(anc),
        "m24_real": sum(r["gana"].startswith("real:") for r in m24), "m24_n": len(m24),
        "elige_A": sum(r["mejor"] == "A" for r in res),
        "reconoce": sum(bool(r["reconoce"]) and "ninguna" not in r["reconoce"].lower() for r in res),
    }
    coh = anc_ok = m24_ok = 0
    npar = 0
    for k, rs in pares.items():
        if len(rs) != 2:
            continue
        npar += 1
        if rs[0]["gana"] == rs[1]["gana"]:
            coh += 1
            g = rs[0]["gana"]
            if "anclaje" in k and es_maestro(g):
                anc_ok += 1
            if "m24" in k and g.startswith("real:"):
                m24_ok += 1
    out.update({"pares": npar, "coherentes": coh, "coh_anclaje_maestro": anc_ok, "coh_m24_real": m24_ok})
    return out


def informe() -> None:
    for f in sorted(RESP.glob("*.json")):
        res = json.loads(f.read_text(encoding="utf-8"))
        if f.stem.endswith("-lesiones"):
            ok = sum(r["gana"].startswith("real:") for r in res)
            por = {}
            for r in res:
                por.setdefault(r["ronda"], []).append("o" if r["gana"].startswith("real:") else "x")
            print(f.stem, f"original {ok}/{len(res)}", " ".join(f"{k}:{''.join(v)}" for k, v in sorted(por.items())))
            continue
        print(f.stem, json.dumps(resumen(res), ensure_ascii=False))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--lote" in a:  # otro lote (p. ej. lote-lesiones.json): sus respuestas llevan el sufijo «-<nombre>»
        LOTE = AQUI / a[a.index("--lote") + 1]
        SUFIJO = "-" + LOTE.stem.replace("lote-", "")
    if a and a[0] == "correr":
        modelo = a[a.index("--modelo") + 1] if "--modelo" in a else "sonnet"
        n = int(a[a.index("--n") + 1]) if "--n" in a else 4
        correr(a[1], modelo, n)
    elif a and a[0] == "informe":
        informe()
    else:
        print(__doc__)

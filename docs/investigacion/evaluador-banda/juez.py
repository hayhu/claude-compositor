"""Jueces LLM a ciegas: el juez v2 en la prueba apartada y la repetición limpia de J y J0 en los pares de
`bueno-frente-a-simple` que invalidó la corrección del corpus.

    python -I docs/investigacion/evaluador-banda/juez.py montar      # → juez/<kit>/<cod>/ y datos/clave-juez.b64
    python -I docs/investigacion/evaluador-banda/juez.py revelar     # → datos/juez.json

**Kits** (un subagente nuevo por juicio; las respuestas, en `juez/respuestas/<cod>-<cond>.md`):
- `v2` y `v2-invertido`: **J v2**, en pares de la prueba apartada que no tocan sus ejemplos: maestro frente a
  menor (T…) y maestro frente a pastiche LLM (L…), en los dos órdenes. J v2 es J (ficha, canto mental, «¿cuál es
  mejor música?») con los ejemplos resueltos de los dos lados (`exp3/ejemplos-resueltos.md` y
  `sencillez-justa/ejemplos-resueltos-v2.md`) y la pregunta de capas obligatoria antes del veredicto (la
  propuesta de `sencillez-justa.md`). Lee la partitura completa (con las voces separadas) y la reducción.
- `bfs` y `bfs-invertido`: **J** (los ejemplos de exp3, la reducción a dos voces; las instrucciones de
  `bueno-frente-a-simple/juez.py` tal cual) y **J0** (ingenuo, partitura completa, un orden por par) en los 19
  pares con juez que la corrección del corpus invalidó (`correccion-corpus.md`), con los envoltorios corregidos y
  el texto completo arreglado.

Las dos piezas de un par se transportan a la misma tónica; sin título, tempo, dinámica ni nombres. Se pregunta si
reconoce alguna: esos juicios se descartan (y, en el filtro estricto, los que nombran al compositor de una de las
dos piezas). La clave va en base64.
"""
from __future__ import annotations

import base64
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
INV = RAIZ / "docs" / "investigacion"
sys.path.insert(0, str(AQUI))
import medir as M  # noqa: E402
import textos as T  # noqa: E402

bfs = M.bfs
KIT = AQUI / "juez"
CLAVE = AQUI / "datos" / "clave-juez.b64"
EJ_EXP3 = RAIZ / "docs" / "calibracion-discriminacion" / "exp3" / "ejemplos-resueltos.md"
EJ_V2 = INV / "sencillez-justa" / "ejemplos-resueltos-v2.md"


def _modulo(nombre: str, ruta: Path):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


JB = _modulo("juez_bfs", INV / "bueno-frente-a-simple" / "juez.py")

INVALIDADOS = ["P01", "P02", "P03", "P06", "P07", "P09", "P10", "P11", "P12", "P14", "P15", "P16", "P17", "P18",
               "P19", "P20", "P21", "P24", "P25"]

# Pares de la prueba apartada para J v2 (elegidos por carácter, compás y textura, sin mirar ningún modelo).
# Ninguno toca las obras de los ejemplos de J v2 (D 899/1, AC07, op. 124/16, Kuhlau 20/1-II, op. 68/1, PS11,
# Burgmüller 100/1, K. 379 tema, Laub) ni las de exp3.
PARES_MENOR = [
    ("T01", "beethoven-op49-2-1", "kuhlau-op20-1-1", "el primer movimiento rápido de una sonatina clásica para piano"),
    ("T02", "beethoven-op79-vivace", "kuhlau-op20-1-3", "un rondó final, rápido y alegre, de una sonatina para piano"),
    ("T03", "beethoven-woo82", "dussek-op46-6-2", "un minueto para piano"),
    ("T04", "beethoven-op49-2-2", "pleyel-rondo", "un movimiento amable en tempo de minueto, para piano"),
    ("T05", "beethoven-op49-1-2", "dussek-op46-4", "un rondó rápido de sonatina para piano, en modo mayor"),
    ("T06", "beethoven-op10-2-1", "dussek-op46-2", "el primer movimiento de una sonata fácil para piano, en modo mayor"),
    ("T07", "beethoven-op90-2", "dussek-op46-3", "un movimiento cantable y tranquilo para piano, en modo mayor"),
    ("T08", "brahms-op39-10", "dussek-op46-6", "una pieza ligera para piano, en modo mayor"),
    ("T09", "grieg-op12-7", "behr-in-may", "una pieza breve de carácter para piano, en tempo moderado"),
    ("T10", "beethoven-op79-1", "dussek-op46-5", "un movimiento rápido y alegre de sonata para piano, en modo mayor"),
]
PARES_LLM = [   # (código, original, pastiche, carácter)
    ("L01", "beethoven-op31-2-2", "PS06", "el movimiento lento de una sonata para piano"),
    ("L02", "beethoven-op90-2", "PS12", "un movimiento cantable y tranquilo para piano, en modo mayor"),
    ("L03", "beethoven-op49-1-1", "PV02", "el movimiento lento de una sonata fácil para piano, en modo menor"),
    ("L04", "beethoven-op59-3-2", "PI04", "el movimiento lento de un cuarteto de cuerda, en modo menor"),
    ("L05", "brahms-op118-2", "PS25", "un intermezzo lento y lírico para piano"),
    ("L06", "beethoven-op18-4-1", "AC14", "el primer movimiento de un cuarteto de cuerda, en modo menor"),
    ("L07", "beethoven-op13-2", "AC20", "el movimiento lento de una sonata para piano"),
    ("L08", "grieg-op46-2-pf", "AC23", "una pieza lenta y fúnebre para piano"),
]

INSTR_J2 = """# Instrucciones del juez J v2 (ejemplos de los dos lados; partitura completa y reducción)

En la carpeta que se te indica hay dos piezas, A y B, en texto: `A-completa.md` y `B-completa.md` (todas las
notas de cada pentagrama, con las voces separadas por « ‖ »), y `A.md` y `B.md` (la reducción a melodía y bajo).
Alturas absolutas (C4 = do central); duraciones en negras. Son dos piezas **distintas** del mismo carácter (se
indica en el encargo), en la misma tonalidad (transportadas), desde el comienzo hasta un cierre de frase. Pueden
ser de un gran compositor, de un compositor menor o pedagógico, o una imitación moderna: no supongas nada.

Antes de juzgar, lee dos ficheros de pares ya resueltos:
- `{exp3}`: cinco pares en que el original de un gran compositor gana a una imitación correcta (lo que enseñan:
  la imitación varía cada compás, salta y rellena, arpegia; el maestro se atreve a repetir y gana la cima);
- `{v2}`: cuatro pares de **los dos lados**: el maestro frente a la imitación, y el maestro llano frente al
  compositor menor que tiene más «sucesos». Puedes abrir los textos que citan esos dos ficheros.
Los rasgos de los ejemplos son pistas, no reglas. No abras ningún otro fichero.

Eres un músico experto (compositor e intérprete). ¿Cuál es mejor música, la que un músico querría tocar y un
público querría volver a oír? Lee la partitura completa; la reducción es una ayuda.

Antes de decidir, escribe en el fichero de respuesta, para cada pieza:

1. **Una ficha breve** (dos a cuatro líneas por apartado, con números de compás): mapa; el tema (frase, célula,
   cima); qué vuelve y cómo; tensión y cima; final.
2. **Canta mentalmente la melodía**, frase a frase: contorno, respiraciones, nota meta de cada frase.
3. **Las capas** (obligatorio, antes del veredicto):
   - lee el bajo como una melodía: ¿tiene dirección y meta, o da la fundamental de cada compás, o camina por
     caminar?
   - ¿qué capa se mueve cuando otra se sostiene o se repite? ¿Hay una capa de relleno (que se mueve sin ir a
     ningún sitio, o que está quieta sin que la quietud sea un color)?
   - cada «suceso» (modulación, cromatismo, séptima disminuida, cima alta, adorno): ¿de qué línea forma parte?
   - la repetición: ¿insiste (lo que se reconoce vuelve, sobre una armonía que se mueve o se queda con sentido) o
     rellena (la misma figura de estudio, o una variación en cada compás)?

Solo después, decide. Al final del fichero de respuesta, escribe este bloque (y devuélvelo también, solo él, como
informe final):

Mejor: A | B
Confianza: 1–5
Por qué: tres frases, con números de compás.
Qué la decide: una línea.
¿Reconoces alguna?: A / B / ninguna (y cuál)
"""


def tonica_par(rnd) -> int:
    return rnd.choice(bfs.TONICAS_KIT)


def escribir_par(carpeta: Path, cod: str, frag: dict, orden: tuple[str, str], desp: dict) -> list[float]:
    d = carpeta / cod
    d.mkdir(parents=True, exist_ok=True)
    sumas = []
    for letra, rol in zip("AB", orden):
        (d / f"{letra}.md").write_text(T.reducida(frag[rol], letra, desp[rol]), encoding="utf-8")
        txt = T.completa(frag[rol], letra, desp[rol])
        (d / f"{letra}-completa.md").write_text(txt, encoding="utf-8")
        sumas.append(T.comprobar_suma(txt, frag[rol]))
    return sumas


def fragmento_item(pid: str):
    sys.path.insert(0, str(AQUI))
    import grupos as G
    its, _ = G.cargar_grupos()
    x = next(i for i in its if i["id"] == pid)
    ps, pk = M.cargar_dos(x)
    fs, _, _ = M.fragmentos(ps, pk, pid)
    return fs


def montar():
    rnd = random.Random(20261215)
    clave = {}
    sumas = []
    for k in ("v2", "v2-invertido", "bfs", "bfs-invertido", "respuestas"):
        (KIT / k).mkdir(parents=True, exist_ok=True)
    # --- J v2 en la prueba
    for tipo, lista in (("menor", PARES_MENOR), ("llm", PARES_LLM)):
        for cod, maestro, otro, caracter in lista:
            frag = {"maestro": fragmento_item(maestro), "otro": fragmento_item(otro)}
            ton = tonica_par(rnd)
            desp = {r: bfs.desplazamiento(frag[r], ton) for r in frag}
            a = "maestro" if rnd.random() < 0.5 else "otro"
            b = "otro" if a == "maestro" else "maestro"
            ids = {"maestro": maestro, "otro": otro}
            for carpeta, orden in (("v2", (a, b)), ("v2-invertido", (b, a))):
                sumas += escribir_par(KIT / carpeta, cod, frag, orden, desp)
            clave[cod] = {"tipo": tipo, "kit": "v2", "maestro": maestro, "otro": otro, "caracter": caracter,
                          "v2": {"A": ids[a], "B": ids[b]}, "v2-invertido": {"A": ids[b], "B": ids[a]}, "tonica": ton}
    # --- J y J0 en los pares invalidados de bfs
    pares = {p["id"]: p for p in bfs.pares()}
    j0_orden = []
    for pid in INVALIDADOS:
        par = pares[pid]
        cod = f"B{pid[1:]}"
        frag = {"maestro": bfs.fragmento(par["maestro"], par)[0], "otro": bfs.fragmento(par["menor"], par)[0]}
        ton = tonica_par(rnd)
        desp = {r: bfs.desplazamiento(frag[r], ton) for r in frag}
        a = "maestro" if rnd.random() < 0.5 else "otro"
        b = "otro" if a == "maestro" else "maestro"
        ids = {"maestro": par["maestro"], "otro": par["menor"]}
        for carpeta, orden in (("bfs", (a, b)), ("bfs-invertido", (b, a))):
            sumas += escribir_par(KIT / carpeta, cod, frag, orden, desp)
        clave[cod] = {"tipo": "menor", "kit": "bfs", "par": pid, "maestro": par["maestro"], "otro": par["menor"],
                      "caracter": par["caracter"], "bfs": {"A": ids[a], "B": ids[b]},
                      "bfs-invertido": {"A": ids[b], "B": ids[a]}, "tonica": ton}
        j0_orden.append(cod)
    rnd.shuffle(j0_orden)
    for i, cod in enumerate(j0_orden):
        clave[cod]["j0"] = "bfs" if i % 2 == 0 else "bfs-invertido"
    (KIT / "instrucciones-J2.md").write_text(INSTR_J2.replace("{exp3}", str(EJ_EXP3)).replace("{v2}", str(EJ_V2)),
                                             encoding="utf-8")
    (KIT / "instrucciones-J.md").write_text(JB.INSTR_J.replace("{ejemplos}", str(EJ_EXP3))
                                            .replace("`A.md` y `B.md`", "`A.md` y `B.md`"), encoding="utf-8")
    instr_j0 = JB.INSTR_J0.replace(
        "todas las notas de cada\npentagrama)",
        "todas las notas de cada\npentagrama; « ‖ » separa las voces de un mismo pentagrama, y cada voz suma el compás)")
    (KIT / "instrucciones-J0.md").write_text(instr_j0, encoding="utf-8")
    (KIT / "caracteres.json").write_text(json.dumps({c: v["caracter"] for c, v in clave.items()}, ensure_ascii=False,
                                                    indent=1), encoding="utf-8")
    (KIT / "encargos.json").write_text(json.dumps(encargos(clave), ensure_ascii=False, indent=1), encoding="utf-8")
    CLAVE.parent.mkdir(exist_ok=True)
    CLAVE.write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")
    print(len(clave), "pares; compases que suman en los textos completos:",
          f"{100 * sum(sumas) / len(sumas):.1f} %")


def encargos(clave: dict) -> list[dict]:
    """Un encargo por juicio: condición, carpeta, carácter y fichero de respuesta (sin la clave)."""
    res = []
    for cod, v in sorted(clave.items()):
        if v["kit"] == "v2":
            for carpeta, suf in (("v2", "J2"), ("v2-invertido", "J2-inv")):
                res.append({"cod": cod, "cond": "J2", "instrucciones": str(KIT / "instrucciones-J2.md"),
                            "carpeta": str(KIT / carpeta / cod), "caracter": v["caracter"],
                            "respuesta": str(KIT / "respuestas" / f"{cod}-{suf}.md")})
        else:
            for carpeta, suf in (("bfs", "J"), ("bfs-invertido", "J-inv")):
                res.append({"cod": cod, "cond": "J", "instrucciones": str(KIT / "instrucciones-J.md"),
                            "carpeta": str(KIT / carpeta / cod), "caracter": v["caracter"],
                            "respuesta": str(KIT / "respuestas" / f"{cod}-{suf}.md")})
            res.append({"cod": cod, "cond": "J0", "instrucciones": str(KIT / "instrucciones-J0.md"),
                        "carpeta": str(KIT / v["j0"] / cod), "caracter": v["caracter"],
                        "respuesta": str(KIT / "respuestas" / f"{cod}-J0.md")})
    return res


def revelar():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(AQUI))
    import grupos as G
    its, _ = G.cargar_grupos()
    comp = {x["id"]: x["compositor"] for x in its}
    clave = json.loads(base64.b64decode(CLAVE.read_text(encoding="ascii")))
    juicios = []
    for cod, v in sorted(clave.items()):
        if v["kit"] == "v2":
            conds = (("J2", "v2", "J2"), ("J2", "v2-invertido", "J2-inv"))
        else:
            conds = (("J", "bfs", "J"), ("J", "bfs-invertido", "J-inv"), ("J0", v["j0"], "J0"))
        for cond, carpeta, suf in conds:
            r = KIT / "respuestas" / f"{cod}-{suf}.md"
            if not r.exists():
                continue
            x = JB.leer(r.read_text(encoding="utf-8"))
            if not x["mejor"]:
                continue
            elegido = v[carpeta][x["mejor"]]
            rec = JB.reconoce(x["reconoce"])
            nombra = any(JB.apellido(comp[v[k]]) in JB._llano(x["reconoce"]) for k in ("maestro", "otro"))
            juicios.append({"cod": cod, "par": v.get("par"), "tipo": v["tipo"], "cond": cond, "orden": carpeta,
                            "elegido": elegido, "acierta": elegido == v["maestro"], "confianza": x["confianza"],
                            "reconoce": rec, "reconoce_texto": x["reconoce"], "nombra_compositor": nombra,
                            "otro": v["otro"]})
    resumen = {}
    for cond in ("J2", "J", "J0"):
        for tipo in ("menor", "llm"):
            xs = [j for j in juicios if j["cond"] == cond and j["tipo"] == tipo]
            if not xs:
                continue
            lim = [j for j in xs if not j["reconoce"]]
            est = [j for j in lim if not j["nombra_compositor"]]
            r = {k: [sum(j["acierta"] for j in g), len(g)] for k, g in
                 (("todos", xs), ("sin_reconocer", lim), ("estricto", est))}
            por: dict[str, list] = {}
            for j in xs:
                por.setdefault(j["cod"], []).append(j)
            dobles = [g for g in por.values() if len(g) == 2]
            r["pares_dobles"] = len(dobles)
            r["pares_los_dos_bien"] = sum(g[0]["acierta"] and g[1]["acierta"] for g in dobles)
            r["pares_los_dos_mal"] = sum(not g[0]["acierta"] and not g[1]["acierta"] for g in dobles)
            # por par: fracción de juicios válidos (sin reconocer) que aciertan
            r["por_par"] = {k: [sum(j["acierta"] for j in g if not j["reconoce"]),
                                sum(1 for j in g if not j["reconoce"])] for k, g in sorted(por.items())}
            resumen[f"{cond}-{tipo}"] = r
            print(cond, tipo, {k: v for k, v in r.items() if k != "por_par"})
    (AQUI / "datos" / "juez.json").write_text(json.dumps({"juicios": juicios, "resumen": resumen}, ensure_ascii=False,
                                                         indent=1), encoding="utf-8")


if __name__ == "__main__":
    {"montar": montar, "revelar": revelar}[sys.argv[1]]()

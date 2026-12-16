"""Contrafácticos de la sencillez justa: «menorizar» al maestro y «maestrizar» al menor, rasgo a rasgo.

    python -I docs/investigacion/sencillez-justa/contrafacticos.py generar   # .ly (O y X) y textos
    python build.py <ly>                                                     # compilar cada uno (aparte)
    python -I docs/investigacion/sencillez-justa/contrafacticos.py kit       # kits a ciegas, dos órdenes
    python -I docs/investigacion/sencillez-justa/contrafacticos.py medir     # superficie y capas → datos/
    python -I docs/investigacion/sencillez-justa/contrafacticos.py revelar   # respuestas → datos/juez.json

Cada experimento es un fragmento real (O) y su contrafáctico (X), que solo cambia los compases que dice
`cambios`. O se reescribe con el mismo conversor que X, para que los dos pasen por la misma tubería.
Regla de control (lección de `melodias-nota-a-nota.md` §7): el cambio se aplica en todas las apariciones
del pasaje y no crea ni rompe una repetición literal de la melodía; cuando no se puede, se dice en `nota`.
"""
from __future__ import annotations

import base64
import json
import random
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import comun as C  # noqa: E402
import texto_a_ly as T  # noqa: E402

CF = AQUI / "contrafacticos"
DATOS = AQUI / "datos"
KIT = CF / "kit"

# rasgo, dirección (m = menorizar al maestro, M = maestrizar al menor), pieza, compases, cambios
# cambios: (pentagrama, compás del fragmento, [(ataque, duración en negras, nota o acorde)])
EXPERIMENTOS = [
    {"id": "E1-men", "rasgo": "bajo-linea", "dir": "m", "pieza": "mozart-k379-tema", "compases": (1, 8),
     "que": "el bajo por grados en décimas con el canto (G F♯ | E D | C … C♯ | D) se sustituye en c. 1–6 por "
            "fundamentales de I, V y ii en el mismo ritmo (G D | G | A | D | G D | G A)",
     "cambios": [
         ("piano-izq", 1, [(0, .5, "G3"), (.5, .5, "D4"), (1, .5, "D3"), (1.5, .5, "C4")]),
         ("piano-izq", 2, [(0, .5, "G3"), (.5, .5, "D4"), (1, .5, "G3"), (1.5, .5, "D4")]),
         ("piano-izq", 3, [(0, 1.5, "A2"), (.5, .5, "E3"), (1, 1, "A3"), (1.5, .5, "A2")]),
         ("piano-izq", 4, [(0, 1.5, "D3"), (.5, .5, "A3"), (1, 1, "C4"), (1.5, .5, "D3")]),
         ("piano-izq", 5, [(0, .5, "G3"), (.5, .5, "D4"), (1, .5, "D3"), (1.5, .5, "C4")]),
         ("piano-izq", 6, [(0, .5, "G3"), (.5, .5, "D4"), (1, .5, "A2"), (1.5, .5, "E3")]),
     ],
     "nota": "c. 1 = c. 5 en las dos versiones; la melodía no cambia. Fuente fija (K379_C1_8, abajo): el "
             "envoltorio del corpus se reparó durante el estudio y cambió su numeración de compases."},
    {"id": "E1-mae", "rasgo": "bajo-linea", "dir": "M", "pieza": "blumenthal-deux-anges", "compases": (1, 8),
     "que": "bajo que bombea G2 G3 en c. 1–2 → bajo que baja por grados (G F♯ E D | C B) bajo el si4 repetido "
            "del canto, con el alto D D E D (receta de la ficha N1)",
     "cambios": [
         ("piano-izq", 1, [(0, 1, "G2"), (1, 1, "F#2"), (2, 1, "E2"), (3, 1, "D2")]),
         ("piano-izq", 2, [(0, 2, "C3"), (2, 2, "B2")]),
         ("piano-der", 1, [(0, 1, ["D4", "G4", "B4"]), (1, 1, ["D4", "G4", "B4"]), (2, 1, ["E4", "G4", "B4"]),
                           (3, 1, ["D4", "G4", "B4"])]),
     ],
     "nota": "el bajo de c. 1–2 era igual al de c. 5–6; esa repetición del bajo (no de la melodía) se pierde."},
    {"id": "E2-men", "rasgo": "cima-ganada", "dir": "m", "pieza": "schumann-op68-1", "compases": (1, 12),
     "que": "los arranques de c. 5–7 suben por terceras hasta la cima (D5 → F5 → A5); se invierten (A5 → F5 → D5): "
            "la cima llega al principio de la frase y la secuencia baja",
     "cambios": [
         ("piano-der", 5, [(0, 1, "A5"), (1, 1, "G5"), (2, 1, "F5")]),
         ("piano-der", 7, [(0, 1, "D5"), (1, 1, "C5"), (2, 1, "B4"), (3, 1, "A4")]),
     ],
     "nota": "sigue siendo una secuencia de tres miembros (ninguna repetición se crea ni se rompe); el bajo, igual."},
    {"id": "E2-mae", "rasgo": "cima-ganada", "dir": "M", "pieza": "burgmuller-op100-1", "compases": (1, 8),
     "que": "la cima C6 se gasta en c. 2; se reserva: c. 2 baja a A5, y los arranques de c. 5–7 suben "
            "(G5 → A5 → C6) en lugar de bajar (G5 → F5 → B4)",
     "cambios": [
         ("piano-der", 2, [(i * .5, .5, n) for i, n in enumerate(["A5", "F5", "E5", "D5"] * 2)]),
         ("piano-der", 6, [(i * .5, .5, n) for i, n in enumerate(["A5", "G5", "F5", "E5"] * 2)]),
         ("piano-der", 7, [(i * .5, .5, n) for i, n in enumerate(["C6", "B5", "A5", "G5", "F#5", "E5", "D5", "C5"])]),
     ],
     "nota": "las dos mitades de c. 2 y c. 6 siguen iguales; la secuencia c. 5–6 sigue siendo secuencia. "
             "La figura de c. 7 cambia de giro a escala (no se repite en el fragmento)."},
    {"id": "E3-men", "rasgo": "cromatismo-de-linea", "dir": "m", "pieza": "schumann-op124-16", "compases": (1, 16),
     "que": "el mi♮ del canto (c. 6–7, 13–15), el re♭ (c. 6, 13–14) y el la♮ del bajo (c. 7) se vuelven "
            "diatónicos; el bajo sigue bajando por grados (E♭ D C B♭ A♭ → B♭)",
     "cambios": [
         ("piano-der", 6, [(0, 1, "Ab4"), (1, .5, "Eb4"), (1.5, 1, "G4"), (2.5, .5, "Eb4")]),
         ("piano-izq", 6, [(0, .5, "C3"), (.5, .25, "Ab3"), (.75, .25, "C4"), (1.5, .5, "Bb2"), (2, .25, "G3"),
                           (2.25, .25, "Eb4")]),
         ("piano-der", 7, [(0, .5, "F4"), (.5, .5, "Eb4"), (1, .5, "F4"), (1.5, 1, "C5"), (2.5, .5, "C4")]),
         ("piano-izq", 7, [(0, .5, "Ab2"), (.5, .25, "F3"), (.75, .25, "C4"), (1.5, .5, "Ab2"), (2, .25, "Eb3"),
                           (2.25, .25, "F3")]),
         ("piano-der", 13, [(0, 1, "G4"), (1, .5, "G4"), (1.5, 1, "Bb4"), (2.5, .5, "Eb4")]),
         ("piano-izq", 13, [(0, .5, "Eb3"), (.5, .25, "Bb3"), (.75, .25, "Eb4"), (1.5, .5, "Eb3"), (2, .25, "G3"),
                            (2.25, .25, "Bb3")]),
         ("piano-der", 14, [(0, 1, "Ab4"), (1, .5, "Eb4"), (1.5, 1, "G4"), (2.5, .5, "Eb4")]),
         ("piano-izq", 14, [(0, .5, "C3"), (.5, .25, "Ab3"), (.75, .25, "C4"), (1.5, .5, "Bb2"), (2, .25, "G3"),
                            (2.25, .25, "Eb4")]),
         ("piano-der", 15, [(0, .5, "F4"), (.5, .5, "Eb4"), (1, .5, "F4"), (1.5, 1, "Ab4"),
                            (2.5, 1.5, "Ab3"), (2.5, 2.5, "Bb3"), (2.5, .5, "D4")]),
     ],
     "nota": "c. 6 = c. 14 en las dos versiones; el si♮ de bordadura de c. 3 y 11 (cromatismo de adorno) se queda."},
    {"id": "E3-mae", "rasgo": "cromatismo-de-linea", "dir": "M", "pieza": "petzold-anh114", "compases": (1, 16),
     "que": "un do♯ de paso en el bajo (c. 6, tercer pulso: sol – do♯ – re), que hace de la vuelta a la "
            "dominante una línea",
     "cambios": [("piano-izq", 6, [(0, 2, "G3"), (2, 1, "C#4")])],
     "nota": "el bajo de c. 6 ya era distinto del de c. 14; no se rompe ninguna repetición."},
    {"id": "E4-men", "rasgo": "cadencias-graduadas", "dir": "m", "pieza": "schumann-op68-3", "compases": (1, 24),
     "que": "la primera cadencia completa (c. 8) lleva V7 en primera inversión (si3) y solo la última (c. 24) "
            "en estado fundamental; se pone c. 8 en estado fundamental (sol3)",
     "cambios": [("piano-izq", 8, [(0, .5, "G3"), (.5, .5, "G4"), (1, .5, "G3"), (1.5, .5, "F4"), (2, 1, ["C4", "E4"])])],
     "nota": "crea una rima nueva entre c. 8 y c. 24 (la repetición favorece a X ante el juez)."},
    {"id": "E4-mae", "rasgo": "cadencias-graduadas", "dir": "M", "pieza": "blumenthal-deux-anges", "compases": (1, 16),
     "que": "la cadencia de c. 8 es la misma que la final (c. 16, V en estado fundamental); se debilita la "
            "primera (V6/5, fa♯2) y queda fuerte solo la última",
     "cambios": [("piano-izq", 8, [(0, 2, "F#2"), (2, 1, "G2")])],
     "nota": "rompe la identidad c. 8 = c. 16 en el bajo (la repetición favorece a O ante el juez)."},
]

CARACTER = {
    "mozart-k379-tema": "un tema lírico para violín y piano, en 2/4 y tempo moderado",
    "blumenthal-deux-anges": "una pieza lírica y tranquila, de canto con acompañamiento",
    "schumann-op68-1": "una melodía sencilla y cantable sobre un acompañamiento, en tempo moderado",
    "burgmuller-op100-1": "una melodía sencilla y cantable sobre un acompañamiento, en tempo moderado",
    "schumann-op124-16": "una pieza tranquila y mecida en 6/8",
    "petzold-anh114": "un minueto barroco para teclado",
    "schumann-op68-3": "una canción sencilla y tranquila para piano",
}


# K. 379, tema, c. 1–8 (sol mayor, 2/4), tal como lo leía el corpus antes de la reparación de las
# repeticiones (las mismas notas: el primer periodo no se repite). (ataque, duración en negras, nota).
def _n(*xs):
    out, t = [], 0
    for nom, d in xs:
        out.append((t, d, nom))
        t += d
    return out


K379_C1_8 = {
    "violin": [_n(("B4", 1), ("A4", 1)), _n(("G4", 1), ("F#4", 1)), _n(("E4", 2)), _n(("A4", 1), ("D4", .5), ("D4", .5)),
               _n(("B4", 1), ("A4", 1)),
               _n(("G4", .75), ("F#4", .25), ("E4", .25), ("F#4", .25), ("G4", .25), ("E4", .25)),
               _n(*[(x, .25) for x in ["G4", "F#4", "F#4", "E4", "E4", "D4", "D4", "C#4"]]),
               _n(("C#4", .5), ("D4", .5), ("D4", 1))],
    "piano-der": [_n(("B4", .5), ("B4", .5), ("D5", 1)), _n(("G4", .5), ("G4", .5), ("B4", 1)),
                  _n(*[(x, .25) for x in ["A4", "B4", "A4", "B4", "C5", "B4", "A4", "G4"]]),
                  _n(*[(x, .25) for x in ["G4", "F#4", "A4", "G4", "G4", "F#4", "E4", "D4"]]),
                  _n(("B4", .5), ("B4", .5), ("D5", 1)), _n(("G4", .5), ("G4", .5), ("B4", 1)),
                  _n(*[(x, .25) for x in ["B4", "A4", "A4", "G4", "G4", "F#4", "F#4", "E4"]]),
                  _n(("E4", .5), ("D4", .5), ("D4", 1))],
    "piano-izq": [_n(("G3", .5), ("D4", .5), ("F#3", .5), ("D4", .5)), _n(("E3", .5), ("B3", .5), ("D3", .5), ("B3", .5)),
                  [(0, 1.5, "C3"), (.5, .5, "E3"), (1, 1, "A3"), (1.5, .5, "C#3")],
                  [(0, 1.5, "D3"), (.5, .5, "A3"), (1, 1, "C4"), (1.5, .5, "F#3")],
                  _n(("G3", .5), ("D4", .5), ("F#3", .5), ("D4", .5)), _n(("E3", .5), ("B3", .5), ("C#3", .5), ("E3", .5)),
                  _n(("D3", .5), ("G2", .5), ("A2", .5), ("A2", .5)), _n(("D3", .5), ("A2", .5), ("D2", 1))],
}


def fijo_k379():
    from fractions import Fraction as Fr
    d = {"pents": {}, "L": Fr(2), "n": 8, "tonica": 7, "mayor": True, "u": 0.25}
    for pent, compases in K379_C1_8.items():
        d["pents"][pent] = [{"t": Fr(2) * i + Fr(a), "d": Fr(du), "nom": nom}
                            for i, notas in enumerate(compases) for a, du, nom in notas]
    return d


def cfg(pid):
    return C.bfs.cfgs()[pid]


def fragmento(pid, a, b):
    c = cfg(pid)
    pares = {p["maestro"]: p for p in C.bfs.pares()} | {p["menor"]: p for p in C.bfs.pares()}
    if pid in pares:
        f, _ = C.bfs.fragmento(pid, pares[pid])
    else:
        p = C.bfs.cargar(pid)
        f = C.bfs.empalmar(p, C.bfs.plegar(p), pid)
    return T.extraer(f, a, b, C.S), c


def rutas(e):
    d = CF / e["id"]
    return d / f"{e['id']}-O.ly", d / f"{e['id']}-X.ly"


def generar(solo: str | None = None):
    for e in EXPERIMENTOS:
        if solo and e["id"] != solo:
            continue
        if e["pieza"] == "mozart-k379-tema":
            d, c = fijo_k379(), cfg(e["pieza"])
        else:
            d, c = fragmento(e["pieza"], *e["compases"])
        o, x = rutas(e)
        o.parent.mkdir(parents=True, exist_ok=True)
        tempo = int(c.get("tempo_negra") or 80)
        o.write_text(T.escribir(d, f"{e['id']} O: {e['pieza']}, c. {e['compases'][0]}–{e['compases'][1]}", tempo),
                     encoding="utf-8")
        for pent, compas, notas in e["cambios"]:
            T.reemplazar(d, pent, compas, notas)
        x.write_text(T.escribir(d, f"{e['id']} X ({e['rasgo']}, {e['dir']}): {e['que']}", tempo), encoding="utf-8")
        print(o, x)


def cargar(ly: Path, pid: str):
    c = cfg(pid)
    return C.cargar(ly, c["tonalidad"], str(c.get("pulso", "4")), c["melodia"], c["bajo"])


def kit():
    rnd = random.Random(20261214)
    clave = {}
    for e in EXPERIMENTOS:
        o, x = rutas(e)
        po, px = cargar(o, e["pieza"]), cargar(x, e["pieza"])
        tonica = rnd.choice([t for t in C.bfs.TONICAS_KIT if t != po.tonica % 12])
        cod = f"S{rnd.randint(10, 99)}"
        while cod in clave:
            cod = f"S{rnd.randint(10, 99)}"
        primero = rnd.choice(["O", "X"])
        for orden, (la, lb) in (("kit", (primero, "X" if primero == "O" else "O")),
                                ("kit-invertido", ("X" if primero == "O" else "O", primero))):
            dd = KIT / orden / cod
            dd.mkdir(parents=True, exist_ok=True)
            for letra, ver in (("A", la), ("B", lb)):
                p = po if ver == "O" else px
                (dd / f"{letra}.md").write_text(C.texto(p, letra, tonica, "completa"), encoding="utf-8")
        clave[cod] = {"exp": e["id"], "kit": {"A": primero, "B": "X" if primero == "O" else "O"},
                      "kit-invertido": {"A": "X" if primero == "O" else "O", "B": primero},
                      "caracter": CARACTER[e["pieza"]]}
    (CF / "clave.b64").write_text(base64.b64encode(json.dumps(clave, ensure_ascii=False).encode()).decode(),
                                  encoding="utf-8")
    (KIT / "caracteres.json").write_text(json.dumps({k: v["caracter"] for k, v in clave.items()},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    print(sorted(clave))


def medir():
    sys.path.insert(0, str(C.BFS))
    import analizar as AN
    sys.stdout.reconfigure(encoding="utf-8")
    res = {}
    for e in EXPERIMENTOS:
        c = cfg(e["pieza"])
        fila = {}
        for ver, ly in zip("OX", rutas(e)):
            p = cargar(ly, e["pieza"])
            f = p.fragmento(p.compases[0], p.compases[-1], p.id, con_anacrusa=True)
            acs = C.S.acordes(f)
            r = C.S.rasgos(f, acs, C.S.claves_locales(f, acs)) or {}
            r.update(AN.rasgos_extra(f))
            cmd = [sys.executable, "-I", str(C.RAIZ / "herramientas" / "superficie.py"), str(ly), "--tonalidad",
                   c["tonalidad"], "--pulso", str(c.get("pulso", "4")), "--melodia", *c["melodia"], "--bajo",
                   *c["bajo"], "--json"]
            out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=C.RAIZ)
            try:
                sup = json.loads(out.stdout)
            except json.JSONDecodeError:
                sup = {"error": out.stderr[-500:] or out.stdout[-500:]}
            fila[ver] = {"rasgos": r, "superficie": sup}
        res[e["id"]] = fila
    DATOS.mkdir(exist_ok=True)
    (DATOS / "contrafacticos-medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float),
                                                        encoding="utf-8")
    claves = ["mov_directo", "mov_oblicuo", "mov_contrario", "h_vocabulario", "bajo_por_grados", "textura_compas_literal",
              "motivo_literal", "compas_transportado", "entropia_prediccion"]
    for k, fila in res.items():
        so = fila["O"]["superficie"].get("puntuacion", fila["O"]["superficie"].get("posicion"))
        sx = fila["X"]["superficie"].get("puntuacion", fila["X"]["superficie"].get("posicion"))
        print(k, "superficie O/X", so, sx, " ".join(
            f"{q}={fila['O']['rasgos'].get(q, float('nan')):.2f}/{fila['X']['rasgos'].get(q, float('nan')):.2f}"
            for q in claves))


def leer(txt: str) -> dict:
    m = re.search(r"Mejor:\s*\**\s*([AB])\b", txt)
    cf = re.search(r"Confianza:\s*\**\s*(\d)", txt)
    return {"mejor": m.group(1) if m else None, "confianza": int(cf.group(1)) if cf else None}


def revelar():
    clave = json.loads(base64.b64decode((CF / "clave.b64").read_text(encoding="utf-8")))
    resp = CF / "respuestas"
    juicios = []
    for f in sorted(resp.glob("*.md")):
        cod, orden = f.stem.split("-", 1)
        r = leer(f.read_text(encoding="utf-8"))
        k = clave[cod]
        elegido = k[orden].get(r["mejor"]) if r["mejor"] else None
        e = next(x for x in EXPERIMENTOS if x["id"] == k["exp"])
        # «a favor del rasgo»: elige la versión que lo tiene (O si se menoriza al maestro, X si se maestriza)
        con_rasgo = "O" if e["dir"] == "m" else "X"
        juicios.append({"cod": cod, "orden": orden, "exp": e["id"], "rasgo": e["rasgo"], "dir": e["dir"],
                        "elegido": elegido, "a_favor_del_rasgo": elegido == con_rasgo, "confianza": r["confianza"]})
    DATOS.mkdir(exist_ok=True)
    (DATOS / "contrafacticos-juez.json").write_text(json.dumps(juicios, ensure_ascii=False, indent=1), encoding="utf-8")
    for j in juicios:
        print(j)


if __name__ == "__main__":
    {"generar": generar, "kit": kit, "medir": medir, "revelar": revelar}[sys.argv[1]](*sys.argv[2:])

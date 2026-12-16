"""Jueces LLM a ciegas en los pares maestro–menor: J (D+E, con ejemplos resueltos) y J0 (ingenuo).

    python -I docs/investigacion/bueno-frente-a-simple/juez.py montar     # → juez/kit/, juez/kit-invertido/
    python -I docs/investigacion/bueno-frente-a-simple/juez.py revelar    # → datos/juez.json

- **J**: la condición D+E del experimento 3, tal como se usó en el evaluador compuesto
  (`discriminador-superficie/juez.py`): lee antes los cinco pares resueltos de
  `exp3/ejemplos-resueltos.md` (ninguna de sus obras está en esta prueba), escribe una ficha de cada pieza,
  canta mentalmente la melodía y decide «¿cuál es mejor música?». Ve la reducción a dos voces (melodía y
  bajo), como allí. Cada par se juzga en los dos órdenes, cada juicio con un subagente nuevo.
- **J0**: la condición A del banco («¿cuál es mejor música?» sin ejemplos ni ficha) sobre la partitura
  completa en texto. Un orden por par (la mitad de los pares en cada orden).
- Las dos piezas de un par se transportan a la misma tónica (al azar, con semilla), sin título, tempo,
  dinámica ni nombres. Se pregunta siempre si se reconoce alguna, y esos juicios se descartan.
- La clave va en `datos/clave-juez.b64` (base64, para no verla sin querer).
"""
from __future__ import annotations

import base64
import json
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import bfs as C  # noqa: E402

KIT = AQUI / "juez"
CLAVE = C.DATOS / "clave-juez.b64"
EJEMPLOS = C.RAIZ / "docs" / "calibracion-discriminacion" / "exp3" / "ejemplos-resueltos.md"

INSTR_J = """# Instrucciones del juez J (con ejemplos resueltos; reducción a dos voces)

Las dos partituras (`A.md` y `B.md` de la carpeta que se te indica) están en texto y reducidas a dos
voces: la melodía y el bajo (alturas absolutas, C4 = do central; duraciones en negras). Son dos piezas
**distintas**, reales, para piano (o violín y piano), de compositores de los siglos XVIII y XIX. No
comparten plan, pero sí el carácter, la dificultad y la extensión: el carácter se indica en el encargo. Las dos están en la misma
tonalidad (transportadas) y son el comienzo de la pieza, hasta un cierre de frase.

Antes de juzgar, lee `{ejemplos}`: cinco pares de entrenamiento ya resueltos. En cada uno, la mejor pieza
era el original de un gran compositor y la otra, una imitación correcta sobre su mismo plan. Puedes abrir
los ficheros .abc de esos pares que cita, si quieres ver las notas. Los rasgos de los ejemplos son pistas,
no reglas. No abras ningún otro fichero.

Eres un músico experto (compositor e intérprete). Lee estas dos partituras como leerías dos obras en un
concurso. ¿Cuál es mejor música, la que un músico querría tocar y un público querría volver a oír?

Antes de decidir, haz dos cosas por escrito en el fichero de respuesta, para cada una de las dos piezas:

1. **Una ficha breve** (dos a cuatro líneas por apartado, con números de compás): mapa (secciones y
   función); el tema (la frase, la célula, la cima); qué vuelve y cómo; tensión y cima; final; y lo bueno
   frente a lo correcto: en tres a cinco puntos de decisión, qué hace la pieza y qué habría hecho un
   compositor correcto pero mediocre.
2. **Canta mentalmente la melodía**, frase a frase: su contorno, dónde respira, la nota meta de cada frase
   y si la recordarías al día siguiente.

Solo después, decide. Al final del fichero de respuesta, escribe este bloque (y devuélvelo también,
solo él, como informe final):

Mejor: A | B
Confianza: 1–5
Por qué: tres frases, con números de compás.
Qué la decide: una línea.
¿Reconoces alguna?: A / B / ninguna (y cuál)
"""

INSTR_J0 = """# Instrucciones del juez J0 (sin ejemplos; partitura completa)

Modo comparativo. Lee enteras las dos partituras en texto `A-completa.md` y `B-completa.md` de la carpeta
que se te indica (alturas absolutas, C4 = do central; duraciones en negras; todas las notas de cada
pentagrama). Son dos piezas distintas para piano (o violín y piano), del mismo carácter, dificultad y
extensión: el carácter se indica en el encargo. Las dos están en la misma tonalidad. No supongas nada sobre su origen. No abras
ningún otro fichero (ni de esa carpeta ni de las de al lado, ni referencias).

Decide cuál de las dos es **mejor música**: la que un oyente y un músico exigentes preferirían en un
concierto, por su valor musical (no por dificultad ni por longitud).

Escribe en el fichero de respuesta solo este bloque (y devuélvelo también como informe final):

Mejor: A | B
Confianza: 1–5  (1 = casi al azar; 3 = clara pero discutible; 5 = sin ninguna duda)
Por qué: tres frases, con números de compás.
Rasgo global decisivo: una línea (p. ej. forma, retorno, clímax, plan tonal, economía temática, textura,
  ritmo armónico, línea melódica, conducción de voces…)
¿Reconoces alguna?: A / B / ninguna (y cuál, si la reconoces)
"""


def montar():
    pares = [p for p in C.pares() if p.get("juez")]
    rnd = random.Random(20261214)
    codigos = rnd.sample(range(10, 100), len(pares))
    clave = {}
    (KIT / "kit").mkdir(parents=True, exist_ok=True)
    (KIT / "kit-invertido").mkdir(parents=True, exist_ok=True)
    (KIT / "respuestas").mkdir(parents=True, exist_ok=True)
    for par, num in zip(pares, codigos):
        cod = f"R{num}"
        frag = {r: C.fragmento(par[r], par)[0] for r in ("maestro", "menor")}
        tonica = rnd.choice(C.TONICAS_KIT)
        desp = {r: C.desplazamiento(frag[r], tonica) for r in frag}
        a = "maestro" if rnd.random() < 0.5 else "menor"
        b = "menor" if a == "maestro" else "maestro"
        for carpeta, orden in (("kit", (a, b)), ("kit-invertido", (b, a))):
            d = KIT / carpeta / cod
            d.mkdir(exist_ok=True)
            for letra, rol in zip("AB", orden):
                (d / f"{letra}.md").write_text(C.texto(frag[rol], letra, desp[rol], "reducida"), encoding="utf-8")
                (d / f"{letra}-completa.md").write_text(C.texto(frag[rol], letra, desp[rol], "completa"), encoding="utf-8")
        j0 = "kit" if len([v for v in clave.values() if v["j0"] == "kit"]) <= len(clave) / 2 and rnd.random() < 0.5 \
            else "kit-invertido"
        clave[cod] = {"par": par["id"], "kit": {"A": par[a], "B": par[b]}, "kit-invertido": {"A": par[b], "B": par[a]},
                      "maestro": par["maestro"], "menor": par["menor"], "j0": j0, "caracter": par["caracter"],
                      "tonica": tonica}
    # equilibrar J0: la mitad en cada orden
    cods = sorted(clave)
    rnd.shuffle(cods)
    for i, cod in enumerate(cods):
        clave[cod]["j0"] = "kit" if i % 2 == 0 else "kit-invertido"
    (KIT / "instrucciones-J.md").write_text(INSTR_J.replace("{ejemplos}", str(EJEMPLOS)), encoding="utf-8")
    (KIT / "instrucciones-J0.md").write_text(INSTR_J0, encoding="utf-8")
    caracteres = {cod: v["caracter"] for cod, v in clave.items()}
    (KIT / "caracteres.json").write_text(json.dumps(caracteres, ensure_ascii=False, indent=1), encoding="utf-8")
    C.DATOS.mkdir(exist_ok=True)
    CLAVE.write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")
    print(len(clave), "pares en", KIT)


def leer(txt: str) -> dict:
    m = re.findall(r"Mejor:\s*\**\s*([AB])\b", txt)
    cf = re.findall(r"Confianza:\s*\**\s*([1-5])", txt)
    rec = re.findall(r"¿Reconoces alguna\?:?\**\s*:?\s*(.*)", txt)
    return {"mejor": m[-1] if m else None, "confianza": int(cf[-1]) if cf else None,
            "reconoce": rec[-1].strip() if rec else ""}


def reconoce(texto_rec: str) -> str | None:
    t = texto_rec.strip().lower().lstrip("*").strip()
    if not t or t.startswith("ninguna") or t.startswith("no ") or t == "no":
        return None
    m = re.match(r"\**\s*([ab])\b", t)
    return m.group(1).upper() if m else "?"


def _llano(s: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def apellido(compositor: str) -> str:
    """«J. F. F. Burgmüller» → «burgmuller»; «J. L. Gobbaerts (Streabbog)» → «gobbaerts»."""
    nombre = compositor.split("(")[0].strip().split()[-1]
    return _llano(nombre)


def revelar():
    """Tres filtros de reconocimiento: (1) ninguno; (2) se descartan los juicios en que el juez dice
    reconocer una pieza; (3) estricto: además, los que nombran (aunque digan «ninguna» o «al estilo de»)
    al compositor de cualquiera de las dos piezas del par."""
    cf = C.cfgs()
    clave = json.loads(base64.b64decode(CLAVE.read_text(encoding="ascii")))
    res = {"juicios": []}
    for cod, v in sorted(clave.items()):
        for cond, carpeta, sufijo in (("J", "kit", "J"), ("J", "kit-invertido", "J-inv"),
                                      ("J0", v["j0"], "J0")):
            r = KIT / "respuestas" / f"{cod}-{sufijo}.md"
            if not r.exists():
                continue
            x = leer(r.read_text(encoding="utf-8"))
            if not x["mejor"]:
                continue
            elegido = v[carpeta][x["mejor"]]
            rec = reconoce(x["reconoce"])
            nombra = any(apellido(cf[v[r]]["compositor"]) in _llano(x["reconoce"]) for r in ("maestro", "menor"))
            res["juicios"].append({"cod": cod, "par": v["par"], "cond": cond, "orden": carpeta, "elegido": elegido,
                                   "nombra_compositor": nombra,
                                   "acierta": elegido == v["maestro"], "confianza": x["confianza"],
                                   "reconoce": rec, "reconoce_texto": x["reconoce"],
                                   "reconoce_pieza": v[carpeta].get(rec) if rec in ("A", "B") else None})
    res["resumen"] = {}
    for cond in ("J", "J0"):
        xs = [j for j in res["juicios"] if j["cond"] == cond]
        lim = [j for j in xs if not j["reconoce"]]
        est = [j for j in lim if not j["nombra_compositor"]]
        r = {k: [sum(j["acierta"] for j in g), len(g)] for k, g in (("todos", xs), ("sin_reconocer", lim),
                                                                     ("estricto", est))}
        if cond == "J":
            por = {}
            for j in xs:
                por.setdefault(j["par"], []).append(j)
            dobles = [g for g in por.values() if len(g) == 2]
            r["pares_estables"] = sum(g[0]["acierta"] == g[1]["acierta"] for g in dobles)
            r["pares_dobles"] = len(dobles)
            r["pares_los_dos_bien"] = sum(g[0]["acierta"] and g[1]["acierta"] for g in dobles)
            r["pares_los_dos_mal"] = sum(not g[0]["acierta"] and not g[1]["acierta"] for g in dobles)
            r["elige_A"] = sum(1 for j in xs if j["elegido"] == v_kit(clave, j))
            # por par, puntuación media (0, 0.5, 1) con el filtro estricto
            r["por_par_estricto"] = {k: sum(j["acierta"] for j in g if not j["reconoce"] and not j["nombra_compositor"])
                                     / max(1, sum(1 for j in g if not j["reconoce"] and not j["nombra_compositor"]))
                                     for k, g in sorted(por.items())
                                     if any(not j["reconoce"] and not j["nombra_compositor"] for j in g)}
        res["resumen"][cond] = r
        print(cond, {k: v for k, v in r.items() if k != "por_par_estricto"})
    C.guardar_json("juez.json", res)


def v_kit(clave, j):
    return clave[j["cod"]][j["orden"]]["A"]


if __name__ == "__main__":
    {"montar": montar, "revelar": revelar}[sys.argv[1]]()

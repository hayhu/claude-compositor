"""Pruebas del examen de encargos (herramientas/examen.py).

    python -m herramientas.pruebas.test_examen
"""

from __future__ import annotations

import json
import random
import sys
import tempfile
from pathlib import Path

from herramientas import escala_bt as BT
from herramientas import examen as E
from herramientas import juicios as J

FALLOS: list[str] = []


def comprobar(cond: bool, texto: str) -> None:
    print(("ok   " if cond else "FALLA") + " " + texto)
    if not cond:
        FALLOS.append(texto)


# ---------------------------------------------------------------------------------------------------------------

def pruebas_transporte() -> None:
    comprobar(E.tonica("fa# menor") == ("F", 1, "menor"), "tónica: fa# menor")
    comprobar(E.tonica("si bemol mayor") == ("B", -1, "mayor"), "tónica: si bemol mayor")
    comprobar(E.tonica("mi♭ mayor") == ("E", -1, "mayor"), "tónica: mi♭ mayor")
    comprobar(E.tonica("do sostenido menor") == ("C", 1, "menor"), "tónica: do sostenido menor")
    comprobar(E.intervalo("fa# menor", "re menor") == (-2, -4), "intervalo fa♯ → re: tercera mayor abajo")
    comprobar(E.intervalo("si bemol menor", "re menor") == (2, 4), "intervalo si♭ → re: tercera mayor arriba")
    comprobar(E.intervalo("re menor", "re menor") == (0, 0), "intervalo nulo")
    t = E.transportar_texto("- Violonchelo: F#4 1 · E#4 ½ · [C#5 A4] 1", -2, -4)
    comprobar(t == "- Violonchelo: D4 1 · C#4 ½ · [A4 F4] 1", f"transporte con grafía diatónica: {t}")
    t = E.transportar_texto("- Piano (m.d.): Bb4 1 · A4 1 · Gb5 1 · Cb5 1", 2, 4)
    comprobar(t == "- Piano (m.d.): D5 1 · C#5 1 · Bb5 1 · Eb5 1", f"transporte si♭ menor → re menor: {t}")
    t = E.transportar_texto("- Piano (m.i.): B2 1 · C3 1", 1, 1)
    comprobar(t == "- Piano (m.i.): C3 1 · Db3 1", f"transporte con cambio de octava: {t}")


TEXTO = """# Partitura en texto: secreta.ly

> Generado por `herramientas/partitura_texto.py`.

**c. 1**
- Violin: F#4 1 · G#4 1 · A4 1
- Piano (m.i.): F#2 3
- Indicaciones: ♩ = 60 (t. 1); p (Violin, t. 1)

**c. 2**
- Violin: B4 3
- Piano (m.i.): C#3 3
- Indicaciones: ♩ = 54 (t. 1); < (Piano (m.d.), t. 2)

**c. 3**
- Violin: A4 3
- Piano (m.i.): F#2 3
- Indicaciones: ♩ = 60 (t. 1)
"""


def pruebas_texto() -> None:
    comprobar(E.tramos("1-3,7", 10) == [1, 2, 3, 7], "tramos: 1-3,7")
    comprobar(E.tramos(None, 3) == [1, 2, 3], "tramos: todos")
    t = E.texto_neutro(TEXTO, None, "fa# menor", "re menor")
    comprobar("secreta" not in t and "partitura_texto.py" not in t, "cabecera neutra (sin el nombre del fichero)")
    comprobar(t.count("♩") == 1, "solo el primer ♩ (los rit. de las obras propias no delatan)")
    comprobar("(Violin, t. 1)" not in t and "p (t. 1)" in t and "< (t. 2)" in t,
              "indicaciones sin el pentagrama al que se atribuyen")
    comprobar("- Violin: D4 1 · E4 1 · F4 1" in t, "el cuerpo se transporta")
    t2 = E.texto_neutro(TEXTO, "2-3", None, None)
    comprobar("**c. 1**\n- Violin: B4 3" in t2 and "**c. 3**" not in t2, "fragmento renumerado desde 1")
    comprobar("♩ = 54" in t2 and t2.count("♩") == 1, "fragmento a mitad: lleva el ♩ que estaba activo")
    t3 = E.texto_neutro(TEXTO, "3", None, None)
    comprobar("♩ = 54 (t. 1)" in t3 or "♩ = 60 (t. 1)" in t3, "fragmento de un compás: un solo ♩")


# Dos textos de la MISMA música con las fugas conocidas de los kits viejos (docs/investigacion/kit-sin-pistas.md):
# la «nuestra» (Violonchelo, el tempo exacto del encargo, cada dinámica en el solista y en el piano, mp y mf) y la
# «real» (transcripción de otra plantilla: «Violín» una octava arriba, su propio tempo, el piano antes que el
# solista, un pentagrama vacío sin silencio escrito). Normalizadas, tienen que salir idénticas.
NUESTRA = """# Partitura en texto

> Alturas absolutas (C4 = do central).

**c. 1**
- Violonchelo: — 3
- Piano (m.d.): [F4 A4] 3
- Piano (m.i.): D2 3
- Indicaciones: ♩ = 75 (t. 1); p (t. 1); p (t. 1)

**c. 2**
- Violonchelo: A3 1½ · D4 1½
- Piano (m.d.): [F4 A4] 1 ×3
- Piano (m.i.): D2 3
- Indicaciones: < (t. 2); mp (t. 1); mp (t. 1)

**c. 3**
- Violonchelo: F4 3
- Piano (m.d.): [D4 A4] 3
- Piano (m.i.): A2 3
- Indicaciones: mf (t. 1); mf (t. 1)
"""

REAL = """# Partitura en texto

> Alturas absolutas (C4 = do central).

**c. 1**
- Piano (m.d.): [F4 A4] 3
- Violín: (nada)
- Piano (m.i.): D2 3
- Indicaciones: p (t. 1); ♩ = 92 (t. 1)

**c. 2**
- Piano (m.d.): [F4 A4] 1 ×3
- Violín: A4 1½ · D5 1½
- Piano (m.i.): D2 3
- Indicaciones: < (t. 2)

**c. 3**
- Piano (m.d.): [D4 A4] 3
- Violín: F5 3
- Piano (m.i.): A2 3
- Indicaciones: f (t. 1)
"""


def huella(t: str) -> dict:
    """Los rasgos de formato que delataban a la nuestra en los kits viejos."""
    import re
    etiquetas = tuple(re.findall(r"^- ([^:]+):", t, re.M))
    ind = [l for l in t.splitlines() if l.startswith("- Indicaciones:")]
    return {"etiquetas": etiquetas, "tempo": "♩" in t, "vacio": "(nada)" in t,
            "repetidas": sum(len(x.split(";")) - len(set(x.split(";"))) for x in ind),
            "mp_mf": bool(re.search(r"\b(mp|mf)\b", "".join(ind)))}


def pruebas_normalizacion() -> None:
    comprobar(huella(NUESTRA) != huella(REAL), "sin normalizar, la huella de formato distingue los dos textos")
    n, info_n = E.normalizar_texto(NUESTRA, "cello")
    r, info_r = E.normalizar_texto(REAL, "cello")
    comprobar(huella(n) == huella(r), f"normalizados, la misma huella de formato ({huella(n)})")
    comprobar(n == r, "normalizados, la misma música sale con el mismo texto, byte a byte")
    comprobar("- Solista:" in n and "Violonchelo" not in n and "Violín" not in r, "el solista se llama «Solista»")
    comprobar("♩" not in n + r, "sin tempos (ni el del encargo ni el de la fuente)")
    comprobar(info_r["octavas"] == -1 and info_n["octavas"] == 0,
              f"la voz escrita como violín baja una 8.ª al registro del violonchelo ({info_r['motivo']})")
    comprobar("- Solista: — 3" in r and info_r["vacias"] == 1, "el pentagrama vacío sale como silencio del compás")
    comprobar(info_n["repetidas"] == 3 and info_n["tempos"] == 1, "se quitan las dinámicas repetidas del compás")
    comprobar(r.index("- Solista:") < r.index("- Piano (m.d.)") < r.index("- Piano (m.i.)"),
              "orden fijo de los pentagramas: solista, m.d., m.i.")
    comprobar("- Indicaciones: p (t. 1)" + chr(10) in n and "- Indicaciones: < (t. 2)" + chr(10) in n and "f (t. 1)" in n,
              "dinámicas en cuatro grados (mp → p, que sobra tras p; mf → f) y ordenadas por tiempo")
    comprobar(E.normalizar_texto(n, "cello")[0] == n and E.normalizar_texto(r, None)[0] == r, "idempotente")
    # Sin instrumento del encargo (o con el mismo), el registro no se toca
    v, info_v = E.normalizar_texto(REAL.replace("Violín", "Violin"), "violin")
    comprobar(info_v["octavas"] == 0 and "- Solista: A4 1½ · D5 1½" in v, "violín en un encargo de violín: no se mueve")
    # El instrumento grave escrito para otro encargo sube: violonchelo en un encargo de violín
    c, info_c = E.normalizar_texto(NUESTRA, "violin")
    comprobar(info_c["octavas"] == 1 and "- Solista: A4 1½ · D5 1½" in c, "violonchelo en un encargo de violín: +1 8.ª")
    # Si bajar la voz la llevara por debajo del bajo del piano, se queda (y se dice por qué)
    alta = REAL.replace("- Piano (m.i.): D2 3", "- Piano (m.i.): [D4 F4] 3").replace("A2 3", "[A3 E4] 3")
    a, info_a = E.normalizar_texto(alta, "cello")
    comprobar(info_a["octavas"] == 0 and "cruzaría el bajo" in info_a["motivo"] and "- Solista: A4 1½ · D5 1½" in a,
              f"no baja si cruzaría el bajo del piano ({info_a['motivo']})")
    # Montaje: por defecto normalizado y anotado en la clave; --sin-normalizar reproduce lo de antes
    with tempfile.TemporaryDirectory() as d:
        ex = _examen_falso(Path(d))
        c1 = E.montar_version(ex, "m1", "lento", leer=_leer_falso, semilla=21)
        textos = "".join(p.read_text(encoding="utf-8") for p in Path(c1["carpeta"]).rglob("*.md"))
        comprobar(c1["normalizado"] is True and set(c1["normalizacion"]) == {"examen-lento@m1", "real:alfa",
                                                                              "real:beta", "real:gamma"},
                  "la clave dice normalizado = true y cómo se normalizó cada pieza")
        comprobar("- Solista:" in textos and "♩" not in textos and "- Violin:" not in textos, "el kit va normalizado")
        prompts_ = (Path(d) / "claves" / "lento" / "m1-r1.prompts.md").read_text(encoding="utf-8")
        comprobar("«Solista»" in prompts_, "el encargo del juez avisa de la grafía común")
        c2 = E.montar_version(ex, "m2", "lento", leer=_leer_falso, semilla=22, normalizar=False)
        textos2 = "".join(p.read_text(encoding="utf-8") for p in Path(c2["carpeta"]).rglob("*.md"))
        comprobar(c2["normalizado"] is False and "♩" in textos2 and "- Violin:" in textos2,
                  "con normalizar=False, el texto de antes y normalizado = false")
        js = json.loads((Path(d) / "claves" / "lento" / "m1-r1.json").read_text(encoding="utf-8"))
        comprobar(js["normalizado"] is True, "la clave en disco lleva el campo")


def pruebas_pares() -> None:
    comprobar(len(E.pares_anclaje(["m1", "m2", "m3"], ["n1"])) == 6, "anclaje: 3 maestros y 1 menor → 6 pares")
    comprobar(len(E.pares_anclaje(["m1", "m2"], ["n1", "n2"])) == 5, "anclaje: 2 maestros y 2 menores → 5 pares")
    # Adaptativo: con las referencias bien ancladas entre sí (muchos juicios), la obra (≈0) frente a rivales
    # lejos (−3, +3) o cerca (+0,2): elige el cercano, que es el que más informa (p(1−p) máximo)
    rnd = random.Random(5)
    fuerza = {"o@v": 0.0, "real:lejos-abajo": -3.0, "real:cerca": 0.2, "real:lejos-arriba": 3.0}
    js = []
    for a in fuerza:
        for b in fuerza:
            if a < b:
                for _ in range(3 if "o@v" in (a, b) else 40):
                    js.append({"a": a, "b": b, "ganador": a if rnd.random() < BT.prob(fuerza[a] - fuerza[b]) else b})
    aj = BT.ajustar(js)
    u = E.contraste(aj, "o@v", ["real:lejos-abajo", "real:cerca", "real:lejos-arriba"])
    elegidos = E.elegir_adaptativos(aj, "o@v", ["real:lejos-abajo", "real:cerca", "real:lejos-arriba"], [u], 1)
    comprobar(elegidos == ["real:cerca"], f"pares adaptativos: elige el rival de fuerza parecida ({elegidos})")


def _examen_falso(base: Path) -> E.Examen:
    (base / "encargos.toml").write_text('''
[[encargo]]
id = "lento"
titulo = "Lento de prueba"
caracter = "lento"
tonalidad = "re menor"
juez = "una pieza lenta"
''', encoding="utf-8")
    refs = "".join(f'''
[[referencia]]
encargo = "lento"
id = "real:{i}"
papel = "{p}"
estado = "listo"
compositor = "X. {i.title()}"
ly = "nada/{i}.ly"
tonalidad = "fa# menor"
''' for i, p in (("alfa", "maestro"), ("beta", "maestro"), ("gamma", "menor")))
    (base / "referencias.toml").write_text(refs + '''
[[referencia]]
encargo = "lento"
id = "real:delta"
papel = "maestro"
estado = "por-traer"
compositor = "X. Delta"
''', encoding="utf-8")
    (base / "obras.toml").write_text('''
[[obra]]
version = "m1"
encargo = "lento"
ly = "nada/m1.ly"
tonalidad = "re menor"
orden = 1

[[obra]]
version = "m2"
encargo = "lento"
ly = "nada/m2.ly"
tonalidad = "re menor"
orden = 2
''', encoding="utf-8")
    return E.Examen(base=base, kits=base / "kits", registro=base / "juicios.jsonl")


def _leer_falso(ruta: Path) -> str:
    return TEXTO.replace("secreta", ruta.stem)


def _responder(ex: E.Examen, clave: dict, quien_gana) -> None:
    base = Path(clave["carpeta"])
    for k, v in clave["pares"].items():
        g = quien_gana(v["A"], v["B"])
        (base / k / "respuesta.md").write_text(f"ficha…\nMejor: {g}\nConfianza: 4\n¿Reconoces alguna?: ninguna\n",
                                               encoding="utf-8")


def pruebas_montaje() -> None:
    with tempfile.TemporaryDirectory() as d:
        ex = _examen_falso(Path(d))
        comprobar([r["id"] for r in ex.refs("lento")] == ["real:alfa", "real:beta", "real:gamma"],
                  "solo se montan las referencias listas")
        c = E.montar_anclaje(ex, "lento", leer=_leer_falso, semilla=11)
        comprobar(len(c["pares"]) == 2 * 3, "anclaje: 3 pares en los dos órdenes")
        comprobar(all(c["pares"][f"{p}/o1"]["A"] == c["pares"][f"{p}/o2"]["B"] for p in {k[:3] for k in c["pares"]}),
                  "el orden 2 es el orden 1 invertido")
        rutas = [str(p) for p in Path(c["carpeta"]).rglob("*")]
        textos = "".join(p.read_text(encoding="utf-8") for p in Path(c["carpeta"]).rglob("*.md"))
        comprobar(not any(x in r for r in rutas for x in ("alfa", "beta", "gamma", "lento", "anclaje")),
                  "carpetas neutras (sin piezas, encargo ni ronda)")
        comprobar(not any(x in textos for x in ("alfa", "beta", "gamma", "nada/")), "textos sin nombres")
        comprobar(E.montar_anclaje(ex, "lento", leer=_leer_falso) is None, "el anclaje no se repite")
        # Versión 1: ronda 1 frente a todas las referencias
        c1 = E.montar_version(ex, "m1", "lento", leer=_leer_falso, semilla=12)
        comprobar(len(c1["pares"]) == 2 * 3 and c1["kit"] == "examen/lento/m1-r1", "m1, ronda 1: las 3 referencias")
        # Versión 2: ronda 1 incluye la versión anterior
        c2 = E.montar_version(ex, "m2", "lento", leer=_leer_falso, semilla=13)
        piezas2 = {v["A"] for v in c2["pares"].values()} | {v["B"] for v in c2["pares"].values()}
        comprobar("examen-lento@m1" in piezas2 and len(c2["pares"]) == 2 * 4, "m2, ronda 1: refs y la versión m1")
        comprobar((Path(d) / "claves" / "lento" / "m2-r1.prompts.md").exists(), "encargos de los jueces junto a la clave")
        # Respuestas: los maestros ganan a todo; m1 gana a m2 y a gamma; gamma pierde con todos
        rango = {"real:alfa": 5, "real:beta": 4, "examen-lento@m1": 3, "examen-lento@m2": 2, "real:gamma": 1}
        for cl in (c, c1, c2):
            _responder(ex, cl, lambda a, b: "A" if rango[a] > rango[b] else "B")
        nuevos, avisos = E.recoger(ex, hoy="2026-12-15")
        comprobar(len(nuevos) == 6 + 6 + 8 and not avisos, f"recoger: {len(nuevos)} juicios, sin avisos")
        js = J.leer(ex.registro)
        comprobar(not J.validar(js), "el registro del examen valida")
        comprobar(all(j["pregunta"] == "examen" and j["origen"] == "directo" and j["juez"] == "J2" for j in js),
                  "pregunta «examen», origen directo, juez J2")
        comprobar(all(j["ganador"] == (j["a"] if rango[j["a"]] > rango[j["b"]] else j["b"]) for j in js),
                  "el ganador se lee bien de A/B con la clave")
        comprobar((Path(d) / "respuestas" / "lento" / "m2-r1").exists(), "las respuestas se copian a examen/respuestas")
        nuevos2, _ = E.recoger(ex, hoy="2026-12-15")
        comprobar(not nuevos2, "recoger es idempotente")
        # Ronda 2 de m2: adaptativa
        c3 = E.montar_version(ex, "m2", "lento", n_pares=2, leer=_leer_falso, semilla=14)
        comprobar(c3 is not None and c3["kit"] == "examen/lento/m2-r2" and len(c3["pares"]) == 4,
                  "m2, ronda 2: 2 pares adaptativos en los dos órdenes")
        a = E.analizar_encargo(ex, "lento")
        comp = a["comparaciones"][0]
        comprobar(comp["nueva"] == "examen-lento@m2" and comp["d"] < 0, "m2 frente a m1: diferencia negativa")
        est = E.estado(ex)
        comprobar("| lento |" in est and "m2" in est, "estado: tabla por encargo y versión")
        inf = E.informe(ex)
        comprobar("Frente a los maestros" in inf and "examen-lento@m2" in inf, "informe con la escala y las versiones")


def pruebas_regla() -> None:
    """Con 30 juicios directos 0–30 la versión nueva «empeora»; con 15–15, no."""
    for gana_nueva, esperado in ((0, "rechazada"), (15, "aceptada")):
        with tempfile.TemporaryDirectory() as d:
            ex = _examen_falso(Path(d))
            js = []
            for i in range(30):
                a, b = ("examen-lento@m2", "examen-lento@m1") if i % 2 == 0 else ("examen-lento@m1", "examen-lento@m2")
                g = "examen-lento@m2" if i < gana_nueva else "examen-lento@m1"
                js.append(dict(id=f"examen/lento/m2-r1#{i}", fecha="2026-12-15", juez="J2", familia="claude",
                               modelo=None, pregunta="examen", nivel="obra", kit="examen/lento/m2-r1", orden=1 + i % 2,
                               a=a, b=b, ganador=g, confianza=4, reconoce=None, valido=True, motivo="",
                               fuente="x", origen="directo"))
            J.escribir(js, ex.registro)
            r = E.regla(ex, "m2")
            comprobar(r["veredicto"] == esperado, f"regla con {gana_nueva}–{30 - gana_nueva}: {r['veredicto']}")


def pruebas_independencia() -> None:
    import re
    ap, num = E.patrones({"id": "real:chopin-op9-1", "compositor": "F. Chopin"})
    comprobar(re.search(num, "nocturno op. 9 n.º 1", re.I) and not re.search(num, "nocturno op. 9 n.º 2", re.I),
              "patrón: op. 9 n.º 1 sí, op. 9 n.º 2 no")
    ap, num = E.patrones({"id": "real:beethoven-op69-3-allegro", "compositor": "L. van Beethoven"})
    comprobar(re.search(num, "op. 69, iii", re.I) and not re.search(num, "op. 69: scherzo", re.I),
              "patrón: op. 69, III sí; el scherzo de op. 69, no")
    ap, _ = E.patrones({"id": "real:muller-siciliano", "compositor": "A. E. Müller"})
    comprobar(re.search(ap, "muller, siciliano") and not re.search(ap, "burgmuller op. 100"),
              "apellido con límite de palabra (Müller no es Burgmüller)")


def pruebas_manifiestos() -> None:
    ex = E.Examen()
    comprobar(5 <= len(ex.encargos) <= 6, f"{len(ex.encargos)} encargos")
    for e, enc in ex.encargos.items():
        ok = all(k in enc for k in ("titulo", "caracter", "estilo", "plantilla", "tonalidad", "compas", "tempo",
                                    "unidad_tempo", "compases", "compases_min", "compases_max", "forma", "encargo",
                                    "juez"))
        comprobar(ok and 32 <= enc["compases_min"] <= enc["compases"] <= enc["compases_max"] <= 48,
                  f"encargo {e}: campos completos y 32–48 c.")
        E.tonica(enc["tonalidad"])
        refs = ex.refs(e, solo_listas=False)
        comprobar(sum(r["papel"] == "maestro" for r in refs) >= 3 and sum(r["papel"] == "menor" for r in refs) >= 1,
                  f"encargo {e}: ≥ 3 maestros y ≥ 1 menor propuestos")
    ids = [(r["encargo"], r["id"]) for r in ex.referencias]
    comprobar(len(ids) == len(set(ids)), "referencias sin repetir")
    for r in ex.referencias:
        if not J.RE_ID.match(r["id"]) or r["encargo"] not in ex.encargos:
            comprobar(False, f"referencia mal formada: {r['id']}")
        if r["estado"] == "listo":
            if not ((E.RAIZ / r["ly"]).exists() and r.get("tonalidad") and r.get("compases")):
                comprobar(False, f"referencia lista sin ly, tonalidad o compases: {r['id']}")
            E.tonica(r["tonalidad"])
    for o in ex.obras:
        comprobar(o["encargo"] in ex.encargos and (E.RAIZ / o["ly"]).exists(), f"obra {o['version']}/{o['encargo']}")
    sucias = [l for l in E.independencia(ex) if "LIMPIA" not in l]
    comprobar(not sucias, f"independencia: ninguna referencia en lo que lee el compositor ({sucias[:2]})")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    pruebas_transporte()
    pruebas_texto()
    pruebas_normalizacion()
    pruebas_pares()
    pruebas_montaje()
    pruebas_regla()
    pruebas_independencia()
    pruebas_manifiestos()
    print(f"\n{len(FALLOS)} fallos" if FALLOS else "\nTodas las pruebas pasan.")
    return 1 if FALLOS else 0


if __name__ == "__main__":
    sys.exit(main())

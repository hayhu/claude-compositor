"""Partitura en texto, compás a compás, para el crítico (H4).

Convierte un .ly en un Markdown con, por cada compás:
- la armonía planificada (si se da --plan) y la sección a la que pertenece;
- cada pentagrama con sus notas en altura absoluta (C4 = do central), agrupadas en acordes
  cuando atacan a la vez, y la duración en negras;
- dinámicas, reguladores y cambios de tempo (también los ocultos de la agógica).

Así el crítico lee alturas exactas sin descifrar LilyPond ni adivinarlas en el PNG.

    python herramientas/partitura_texto.py obras/<carpeta>/<slug>.ly [--plan obras/<carpeta>/plan.toml]

Escribe salida/<carpeta>/<slug>.texto.md y muestra la ruta.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from herramientas.analizar import construir_partes, leer_eventos  # noqa: E402
from herramientas.compilar import carpeta_salida, compilar  # noqa: E402
from herramientas.validar_plan import segmentos_armonia  # noqa: E402

FRACCIONES = {Fraction(1, 2): "½", Fraction(1, 3): "⅓", Fraction(2, 3): "⅔", Fraction(1, 4): "¼",
              Fraction(3, 4): "¾", Fraction(1, 6): "⅙", Fraction(1, 8): "⅛"}
REGULADOR = {("cresc", "-1"): "<", ("cresc", "1"): "<!", ("decresc", "-1"): ">", ("decresc", "1"): ">!"}


def negras(dur_redondas: float) -> str:
    """Duración en negras, legible: 2, 1½, ⅓…"""
    f = Fraction(dur_redondas * 4).limit_denominator(96)       # 96: hasta las fusas de los adornos
    entero, resto = divmod(f, 1)
    if resto == 0:
        return str(entero)
    if resto in FRACCIONES:
        texto = FRACCIONES[resto]
        return f"{entero}{texto}" if entero else texto
    texto = f"{resto.numerator}/{resto.denominator}"
    return f"{entero}+{texto}" if entero else texto      # «1+3/5»: sin «+» se leería 13/5


def armonia_por_compas(plan_toml: Path) -> dict[int, tuple[str, str]]:
    import tomllib
    plan = tomllib.loads(plan_toml.read_text(encoding="utf-8"))
    res: dict[int, tuple[str, str]] = {}
    for s in plan.get("secciones", []):
        segs = segmentos_armonia(s.get("armonia", "")) if s.get("armonia") else []
        for i, c in enumerate(range(int(s["inicio"]), int(s["fin"]) + 1)):
            cifrado = " ".join(segs[i]) if i < len(segs) else "?"
            res[c] = (str(s.get("id", "")), cifrado)
    return res


def melodia_por_seccion(plan_toml: Path) -> dict[str, str]:
    """Id de sección → quién lleva la melodía según el plan (`secciones[].melodia`)."""
    import tomllib
    plan = tomllib.loads(plan_toml.read_text(encoding="utf-8"))
    return {str(s.get("id", "")): str(s["melodia"]) for s in plan.get("secciones", []) if s.get("melodia")}


SEPARADOR_VOCES = " ‖ "
EPS_POS = 1e-4


def _ritmo(eventos) -> list[tuple]:
    return sorted((round(e["pos"], 4), round(e["dur"], 4), e["tipo"] == "nota") for e in eventos)


def _texto_voz(eventos, longitud: float | None) -> list[str]:
    """Una voz (o varias de ritmo idéntico, fundidas en acordes), en orden de ataque. Con `longitud`,
    los huecos sin nada (espaciadores, una voz que entra tarde o calla antes) salen como silencio, para
    que el compás sume."""
    por_ataque: dict[float, list] = defaultdict(list)
    for e in eventos:
        por_ataque[round(e["pos"], 6)].append(e)
    rellenar = longitud is not None and not any(p < -EPS_POS for p in por_ataque)
    trozos = []
    cursor = 0.0
    for pos in sorted(por_ataque):
        grupo = por_ataque[pos]
        notas = sorted((e for e in grupo if e["tipo"] == "nota"), key=lambda e: e["midi"])
        silencios = [e for e in grupo if e["tipo"] != "nota"]
        if rellenar and pos > cursor + EPS_POS:
            trozos.append(f"— {negras(pos - cursor)}")
        if notas:
            por_dur: dict[str, list[str]] = defaultdict(list)
            for n in notas:
                por_dur[negras(n["dur"])].append(n["nombre"] + ("~" if n["liga"] else ""))
            for dur, nombres in por_dur.items():
                cuerpo = nombres[0] if len(nombres) == 1 else "[" + " ".join(nombres) + "]"
                trozos.append(f"{cuerpo} {dur}")
            cursor = max(cursor, pos + max(n["dur"] for n in notas))
        elif silencios:
            trozos.append(f"— {negras(silencios[0]['dur'])}")
            cursor = max(cursor, pos + max(s["dur"] for s in silencios))
    if rellenar and trozos and cursor < longitud - EPS_POS:
        trozos.append(f"— {negras(longitud - cursor)}")
    # Ataques idénticos seguidos (acordes repetidos, trémolos medidos): «X ⅓ ×9».
    compactos: list[list] = []
    for t in trozos:
        if compactos and compactos[-1][0] == t:
            compactos[-1][1] += 1
        else:
            compactos.append([t, 1])
    return [t if n == 1 else f"{t} ×{n}" for t, n in compactos]


def separar_voces(eventos) -> list[list]:
    """Reparte los eventos de un pentagrama en voces que no se solapan (cada una, notas y acordes
    seguidos). Las fuentes no siempre nombran las voces (`<< {…} \\ {…} >>` da voces anónimas, «-»),
    así que se infieren: cada grupo de ataque (posición, voz declarada, duración) va a la primera voz
    libre, con preferencia por la misma voz declarada que sigue sin hueco. Las notas, antes que los
    silencios, y las largas antes que las cortas."""
    grupos: dict[tuple, list] = defaultdict(list)
    for e in eventos:
        grupos[(round(e["pos"], 6), str(e.get("voz", "")), e["tipo"] == "nota", round(e["dur"], 6))].append(e)
    voces: list[dict] = []
    for clave in sorted(grupos, key=lambda k: (k[0], not k[2], -k[3], k[1])):
        pos, voz, _, dur = clave
        libres = [v for v in voces if v["cursor"] <= pos + EPS_POS]
        if libres:
            v = min(libres, key=lambda v: (v["voz"] != voz, abs(v["cursor"] - pos) > EPS_POS, pos - v["cursor"]))
        else:
            v = {"cursor": -1e9, "voz": voz, "evs": []}
            voces.append(v)
        v["evs"] += grupos[clave]
        v["cursor"], v["voz"] = pos + dur, voz
    return [v["evs"] for v in voces]


def texto_pentagrama(eventos, compas: int, longitud: float | None = None) -> str:
    """Notas y silencios de un pentagrama en un compás, en orden de ataque.

    Si en el compás suenan varias voces con ritmos distintos (declaradas o inferidas con
    `separar_voces`), cada una sale aparte, de la más aguda a la más grave, separadas por « ‖ »: así
    ningún silencio se pierde y cada voz suma el compás. Las voces con el mismo ritmo se funden en
    acordes. `longitud`: la del compás, en redondas; si se da, los huecos de cada voz (espaciadores,
    una voz que entra tarde o calla antes) salen como silencio."""
    voces = separar_voces(eventos)
    con_notas = [v for v in voces if any(e["tipo"] == "nota" for e in v)]
    if len(con_notas) > 1:
        fundidas: dict[tuple, list] = {}
        for v in con_notas:                  # mismo ritmo: una sola voz con acordes
            fundidas.setdefault(tuple(_ritmo(v)), []).extend(v)
        con_notas = list(fundidas.values())
    if len(con_notas) > 1:
        def altura(v):
            ns = [e["midi"] for e in v if e["tipo"] == "nota"]
            return -(sum(ns) / len(ns))
        textos = [" · ".join(_texto_voz(v, longitud)) for v in sorted(con_notas, key=altura)]
        return SEPARADOR_VOCES.join(textos)
    trozos = _texto_voz(con_notas[0] if con_notas else (voces[0] if voces else []), longitud)
    return " · ".join(trozos) if trozos else "(nada)"


def partir_en_barras(por_compas, longitudes: dict[int, float]) -> None:
    """Una nota que cruza la barra (las fuentes no siempre la escriben ligada) se parte: en su compás
    dura hasta la barra y lleva `~`; lo que sobra empieza el compás siguiente. Cambia `por_compas`
    (compás → pentagrama → eventos) en el sitio."""
    for c in sorted(por_compas):
        largo = longitudes.get(c)
        if not largo:
            continue
        for pent, evs in list(por_compas[c].items()):
            for e in list(evs):
                if e["pos"] < -EPS_POS or e["pos"] + e["dur"] <= largo + EPS_POS:
                    continue
                if e["tipo"] != "nota":          # un silencio que cruza la barra es una errata: se recorta
                    e["dur"] = largo - e["pos"]
                    continue
                resto = e["pos"] + e["dur"] - largo
                e["dur"], e["liga"] = largo - e["pos"], True
                cola = dict(e, pos=0.0, dur=resto, liga=e.get("liga_original", False))
                por_compas[c + 1][pent].append(cola)
                longitudes.setdefault(c + 1, largo)


def duracion_texto(linea: str) -> list[Fraction]:
    """Lo que suma cada voz de una línea de `texto_pentagrama`, en negras (para comprobar que suma)."""
    sumas = []
    for voz in linea.split(SEPARADOR_VOCES):
        total = Fraction(0)
        for trozo in voz.split(" · "):
            trozo = trozo.strip()
            if not trozo or trozo == "(nada)":
                continue
            veces = 1
            if " ×" in trozo:
                trozo, n = trozo.rsplit(" ×", 1)
                veces = int(n)
            total += _leer_negras(trozo.rsplit(" ", 1)[1]) * veces
        sumas.append(total)
    return sumas


def _leer_negras(s: str) -> Fraction:
    """Inversa de `negras`: «2», «1½», «⅓», «3/5», «1+3/5»."""
    inverso = {v: k for k, v in FRACCIONES.items()}
    total = Fraction(0)
    for parte in s.split("+"):
        if "/" in parte:
            a, b = parte.split("/")
            total += Fraction(int(a), int(b))
        elif parte and parte[-1] in inverso:
            total += inverso[parte[-1]] + (int(parte[:-1]) if parte[:-1] else 0)
        elif parte:
            total += int(parte)
    return total


def generar(ly: Path, plan: Path | None, carpeta: Path | None = None) -> Path:
    """Sin plan, la partitura sale sin cifrado ni secciones. `carpeta`: dónde compilar y escribir
    (por defecto, salida/<obra>/)."""
    carpeta = carpeta or carpeta_salida(ly)
    tsv = carpeta / f"{ly.stem}.eventos.tsv"
    if not tsv.exists() or tsv.stat().st_mtime < ly.stat().st_mtime:
        compilar(ly, eventos=True, audio=False, carpeta=carpeta)
    eventos = leer_eventos(tsv)
    partes = construir_partes(eventos)
    etiqueta = {p.pentagrama: p.etiqueta for p in partes}

    # Ligaduras de prolongación: el extractor emite «liga» en el mismo instante que la nota.
    ligas = {(e.pentagrama, round(e.t, 6)) for e in eventos if e.tipo == "liga"}

    notas = {(p.pentagrama, round(n.t, 6), n.midi): n for p in partes for n in p.notas}
    por_compas: dict[int, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    indicaciones: dict[int, list[str]] = defaultdict(list)
    longitudes: dict[int, float] = {}
    tempo_actual = None
    for e in eventos:
        if e.gracia:
            continue
        if e.tipo == "nota" and e.pentagrama in etiqueta:
            n = notas[(e.pentagrama, round(e.t, 6), int(e.valores[0]))]
            por_compas[e.compas][e.pentagrama].append({
                "tipo": "nota", "pos": e.pos, "dur": n.dur, "midi": n.midi, "nombre": n.nombre,
                "liga": (e.pentagrama, round(e.t, 6)) in ligas, "voz": e.voz,
                "liga_original": (e.pentagrama, round(e.t, 6)) in ligas})
            longitudes.setdefault(e.compas, e.long_compas)
        elif e.tipo == "silencio" and e.pentagrama in etiqueta:
            por_compas[e.compas][e.pentagrama].append({"tipo": "silencio", "pos": e.pos,
                                                       "dur": float(e.valores[0]), "voz": e.voz})
            longitudes.setdefault(e.compas, e.long_compas)
        elif e.tipo == "multi" and e.pentagrama in etiqueta:
            # Silencio de varios compases (R2.*4): uno por compás.
            n = max(1, round(float(e.valores[0]) / e.long_compas)) if e.long_compas else 1
            for k in range(n):
                por_compas[e.compas + k][e.pentagrama].append({"tipo": "silencio", "pos": 0.0,
                                                               "dur": e.long_compas, "voz": e.voz})
                longitudes.setdefault(e.compas + k, e.long_compas)
        elif e.tipo == "dinamica":
            indicaciones[e.compas].append(f"{e.valores[0]} ({_quien(e.pentagrama, etiqueta)}, t. {_tiempo(_pos_en_compas(e))})")
        elif (e.tipo, e.valores[0] if e.valores else "") in REGULADOR:
            simbolo = REGULADOR[(e.tipo, e.valores[0])]
            if not simbolo.endswith("!"):
                indicaciones[e.compas].append(f"{simbolo} ({_quien(e.pentagrama, etiqueta)}, t. {_tiempo(_pos_en_compas(e))})")
        elif e.tipo == "tempo":
            bpm = round(float(e.valores[0]) * float(e.valores[1]) / 0.25)
            if bpm != tempo_actual:
                indicaciones[e.compas].append(f"♩ = {bpm} (t. {_tiempo(_pos_en_compas(e))})")
                tempo_actual = bpm

    partir_en_barras(por_compas, longitudes)
    plan_compas = armonia_por_compas(plan) if plan else {}
    quien = melodia_por_seccion(plan) if plan else {}
    ultimo = max(por_compas) if por_compas else 0
    primero = min(min(por_compas), 1) if por_compas else 1        # la anacrusa es el c. 0
    lineas = [f"# Partitura en texto: {ly.name}", "",
              "> Generado por `herramientas/partitura_texto.py`. Alturas absolutas (C4 = do central).",
              "> Tras cada nota, su duración en negras; `[...]` es un acorde; `—` un silencio;",
              "> `~` una nota ligada a la siguiente. «t.» es el tiempo del compás (1 = primero).",
              "> ` ‖ ` separa las voces de un mismo pentagrama (de la más aguda a la más grave): cada una suma el compás.",
              ""]
    seccion_previa = None
    for c in range(primero, ultimo + 1):
        sec, cifrado = plan_compas.get(c, ("", ""))
        if sec and sec != seccion_previa:
            lineas += [f"## Sección {sec}" + (f" · melodía: {quien[sec]}" if sec in quien else ""), ""]
            seccion_previa = sec
        cabecera = f"**c. {c}**" + (f" · plan: `{cifrado}`" if cifrado else "")
        lineas.append(cabecera)
        for p in partes:
            evs = por_compas[c].get(p.pentagrama, [])
            # El último compás puede ser incompleto (anacrusa al principio) y la anacrusa lo es: no se rellenan.
            longitud = longitudes.get(c) if 1 <= c < ultimo else None
            lineas.append(f"- {p.etiqueta}: {texto_pentagrama(evs, c, longitud)}")
        if indicaciones[c]:
            lineas.append(f"- Indicaciones: {'; '.join(indicaciones[c])}")
        lineas.append("")
    destino = carpeta / f"{ly.stem}.texto.md"
    destino.write_text("\n".join(lineas), encoding="utf-8")
    return destino


def _quien(pentagrama: str, etiqueta: dict[str, str]) -> str:
    if pentagrama in etiqueta:
        return etiqueta[pentagrama]
    return "piano" if "piano" in pentagrama else pentagrama


def _pos_en_compas(e) -> float:
    """En una anacrusa (compás incompleto) la posición es negativa: se cuenta desde el final del compás."""
    return e.pos + e.long_compas if e.pos < 0 and e.long_compas else e.pos


def _tiempo(pos_redondas: float) -> str:
    return negras(pos_redondas + 0.25)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("ly", type=Path)
    ap.add_argument("--plan", type=Path)
    args = ap.parse_args(argv)
    print(generar(args.ly.resolve(), args.plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

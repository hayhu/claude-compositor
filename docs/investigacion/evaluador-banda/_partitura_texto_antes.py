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
    f = Fraction(dur_redondas * 4).limit_denominator(24)
    entero, resto = divmod(f, 1)
    if resto == 0:
        return str(entero)
    texto = FRACCIONES.get(resto, f"{resto.numerator}/{resto.denominator}")
    return f"{entero}{texto}" if entero else texto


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


def texto_pentagrama(eventos, compas: int) -> str:
    """Notas y silencios de un pentagrama en un compás, en orden de ataque."""
    por_ataque: dict[float, list] = defaultdict(list)
    for e in eventos:
        por_ataque[round(e["pos"], 6)].append(e)
    trozos = []
    for pos in sorted(por_ataque):
        grupo = por_ataque[pos]
        notas = sorted((e for e in grupo if e["tipo"] == "nota"), key=lambda e: e["midi"])
        silencios = [e for e in grupo if e["tipo"] != "nota"]
        if notas:
            por_dur: dict[str, list[str]] = defaultdict(list)
            for n in notas:
                por_dur[negras(n["dur"])].append(n["nombre"] + ("~" if n["liga"] else ""))
            for dur, nombres in por_dur.items():
                cuerpo = nombres[0] if len(nombres) == 1 else "[" + " ".join(nombres) + "]"
                trozos.append(f"{cuerpo} {dur}")
        elif silencios:
            trozos.append(f"— {negras(silencios[0]['dur'])}")
    # Ataques idénticos seguidos (acordes repetidos, trémolos medidos): «X ⅓ ×9».
    compactos: list[list] = []
    for t in trozos:
        if compactos and compactos[-1][0] == t:
            compactos[-1][1] += 1
        else:
            compactos.append([t, 1])
    trozos = [t if n == 1 else f"{t} ×{n}" for t, n in compactos]
    return " · ".join(trozos) if trozos else "(nada)"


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
    tempo_actual = None
    for e in eventos:
        if e.gracia:
            continue
        if e.tipo == "nota" and e.pentagrama in etiqueta:
            n = notas[(e.pentagrama, round(e.t, 6), int(e.valores[0]))]
            por_compas[e.compas][e.pentagrama].append({
                "tipo": "nota", "pos": e.pos, "dur": n.dur, "midi": n.midi, "nombre": n.nombre,
                "liga": (e.pentagrama, round(e.t, 6)) in ligas})
        elif e.tipo == "silencio" and e.pentagrama in etiqueta:
            por_compas[e.compas][e.pentagrama].append({"tipo": "silencio", "pos": e.pos,
                                                       "dur": float(e.valores[0])})
        elif e.tipo == "multi" and e.pentagrama in etiqueta:
            # Silencio de varios compases (R2.*4): uno por compás.
            n = max(1, round(float(e.valores[0]) / e.long_compas)) if e.long_compas else 1
            for k in range(n):
                por_compas[e.compas + k][e.pentagrama].append({"tipo": "silencio", "pos": 0.0,
                                                               "dur": e.long_compas})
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

    plan_compas = armonia_por_compas(plan) if plan else {}
    ultimo = max(por_compas) if por_compas else 0
    lineas = [f"# Partitura en texto: {ly.name}", "",
              "> Generado por `herramientas/partitura_texto.py`. Alturas absolutas (C4 = do central).",
              "> Tras cada nota, su duración en negras; `[...]` es un acorde; `—` un silencio;",
              "> `~` una nota ligada a la siguiente. «t.» es el tiempo del compás (1 = primero).", ""]
    seccion_previa = None
    for c in range(1, ultimo + 1):
        sec, cifrado = plan_compas.get(c, ("", ""))
        if sec and sec != seccion_previa:
            lineas += [f"## Sección {sec}", ""]
            seccion_previa = sec
        cabecera = f"**c. {c}**" + (f" · plan: `{cifrado}`" if cifrado else "")
        lineas.append(cabecera)
        for p in partes:
            evs = por_compas[c].get(p.pentagrama, [])
            lineas.append(f"- {p.etiqueta}: {texto_pentagrama(evs, c)}")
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

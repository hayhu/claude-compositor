# -*- coding: utf-8 -*-
"""Ruido de los jueces, medido sobre el registro común (`evaluacion/juicios.jsonl`).

Cuatro medidas por juez (J2, agy…):
1. **Sesgo de posición**: proporción de juicios «mejor» que gana la pieza leída como A (0,5 = sin sesgo), con su
   intervalo de Wilson, y la γ del ajuste Bradley–Terry (la ventaja de A una vez descontada la calidad).
2. **Coherencia entre órdenes**: en cada par juzgado más de una vez (los dos órdenes, repeticiones), ¿coinciden
   los ganadores? Un par «partido» es aquel en que el veredicto cambia con el orden: ruido puro.
3. **Banco FLIP/STAY** (respuesta conocida): en las variantes F (estropeadas a propósito) debe ganar el original;
   en las S (cambios que no deben importar) debe responder «iguales».
4. **Calibración de la confianza**: ¿los juicios con confianza 4–5 son más coherentes y aciertan más en el banco
   que los de 1–3?

Uso:
    python -m herramientas.ruido_jueces [--salida evaluacion/ruido-jueces.md] [--estricto]
"""
from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import escala_bt as BT  # noqa: E402
from herramientas import juicios as J  # noqa: E402


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return 0.0, 1.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def pct(k: int, n: int) -> str:
    if n == 0:
        return "—"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {100 * k / n:.0f} % ({100 * lo:.0f}–{100 * hi:.0f})"


def _mejor(js: list[dict], estricto: bool) -> list[dict]:
    return [j for j in js if j["pregunta"] == "mejor" and j["valido"] and j["ganador"] != "empate"
            and not (estricto and j["motivo"] == "atribuye una obra")]


def sesgo_posicion(js: list[dict]) -> dict:
    gana_a = sum(1 for j in js if j["ganador"] == j["a"])
    out = {"n": len(js), "gana_a": gana_a}
    if len(js) >= 3:
        try:
            aj = BT.ajustar(js)
            out["gamma"], out["gamma_se"] = aj.gamma, aj.gamma_se
        except (ValueError, ArithmeticError):
            pass
    return out


def grupos_de_par(js: list[dict]) -> dict[tuple, list[dict]]:
    g: dict[tuple, list[dict]] = defaultdict(list)
    for j in js:
        g[(j["kit"].split(":")[0], frozenset((j["a"], j["b"])))].append(j)
    return {k: v for k, v in g.items() if len(v) >= 2}


def coherencia(js: list[dict]) -> dict:
    g = grupos_de_par(js)
    unanimes = partidos = 0
    partidos_por_a = 0     # pares partidos en que cada juicio eligió la pieza leída como A
    detalle = []
    for (kit, _), v in sorted(g.items(), key=lambda kv: kv[0][0]):
        ganadores = {j["ganador"] for j in v}
        if len(ganadores) == 1:
            unanimes += 1
        else:
            partidos += 1
            if all(j["ganador"] == j["a"] for j in v):
                partidos_por_a += 1
            detalle.append((kit, v))
    return {"pares": len(g), "unanimes": unanimes, "partidos": partidos, "partidos_por_a": partidos_por_a,
            "detalle": detalle}


def banco(js: list[dict]) -> dict:
    out = {"F": [0, 0, 0, 0], "S": [0, 0, 0]}   # F: acierta, «iguales», invierte, n; S: «iguales», elige, n
    por_conf = defaultdict(lambda: [0, 0])     # confianza → [aciertos, n]
    for j in js:
        if j["pregunta"] != "banco" or not j["valido"]:
            continue
        var = j["a"] if not j["a"].endswith(":original") else j["b"]
        original = j["b"] if var == j["a"] else j["a"]
        tipo = var.split(":")[-1][:1].upper()
        if tipo == "F":
            f = out["F"]
            f[3] += 1
            ok = j["ganador"] == original
            if ok:
                f[0] += 1
            elif j["ganador"] == "empate":
                f[1] += 1
            else:
                f[2] += 1
        elif tipo == "S":
            s = out["S"]
            s[2] += 1
            ok = j["ganador"] == "empate"
            s[0 if ok else 1] += 1
        else:
            continue
        if j["confianza"]:
            c = por_conf["alta (4–5)" if j["confianza"] >= 4 else "baja (1–3)"]
            c[0] += ok
            c[1] += 1
    out["por_conf"] = dict(por_conf)
    return out


def coherencia_por_confianza(js: list[dict]) -> dict:
    """Un juicio es «coherente» si coincide con el resto de juicios de su par."""
    res = defaultdict(lambda: [0, 0])
    for _, v in grupos_de_par(js).items():
        for j in v:
            otros = [o["ganador"] for o in v if o is not j]
            if not j["confianza"]:
                continue
            c = res["alta (4–5)" if j["confianza"] >= 4 else "baja (1–3)"]
            c[0] += all(o == j["ganador"] for o in otros)
            c[1] += 1
    return dict(res)


def informe(todos: list[dict], estricto: bool = False) -> str:
    L = ["# Ruido de los jueces", "",
         f"Registro: {len(todos)} juicios ({sum(j['valido'] for j in todos)} válidos). "
         f"Intervalos al 95 % (Wilson). Generado por `python -m herramientas.ruido_jueces`"
         f"{' --estricto' if estricto else ''}.", ""]
    jueces = sorted({j["juez"] for j in todos})
    L += ["## 1. Sesgo de posición (juicios «mejor»)", "",
          "| Juez | Juicios | Gana la pieza A | γ (logits) | IC 95 % de γ |", "|---|---:|---|---:|---|"]
    for juez in jueces:
        js = _mejor([j for j in todos if j["juez"] == juez], estricto)
        if not js:
            continue
        s = sesgo_posicion(js)
        g = f"{s['gamma']:+.2f}" if "gamma" in s else "—"
        ic = (f"{s['gamma'] - 1.96 * s['gamma_se']:+.2f} a {s['gamma'] + 1.96 * s['gamma_se']:+.2f}"
              if "gamma" in s else "—")
        L.append(f"| {juez} | {s['n']} | {pct(s['gana_a'], s['n'])} | {g} | {ic} |")
    L += ["", "## 2. Coherencia entre órdenes y repeticiones", "",
          "| Juez | Pares repetidos | Unánimes | Partidos | Partidos «gana siempre A» |", "|---|---:|---|---:|---:|"]
    detalles = []
    for juez in jueces:
        js = _mejor([j for j in todos if j["juez"] == juez], estricto)
        c = coherencia(js)
        if not c["pares"]:
            continue
        L.append(f"| {juez} | {c['pares']} | {pct(c['unanimes'], c['pares'])} | {c['partidos']} | "
                 f"{c['partidos_por_a']} |")
        detalles += [(juez, k, v) for k, v in c["detalle"]]
    if detalles:
        L += ["", "Pares partidos:", ""]
        for juez, kit, v in detalles:
            votos = "; ".join(f"orden {j['orden']}: {j['ganador']} (conf. {j['confianza'] or '?'})" for j in v)
            L.append(f"- {juez} · `{kit}` · {votos}")
    L += ["", "## 3. Banco FLIP/STAY (respuesta conocida)", "",
          "| Juez | F: gana el original | F: «iguales» | F: invierte | S: «iguales» | S: elige uno |",
          "|---|---|---:|---:|---|---:|"]
    for juez in jueces:
        b = banco([j for j in todos if j["juez"] == juez])
        f, s = b["F"], b["S"]
        if not f[3] and not s[2]:
            continue
        L.append(f"| {juez} | {pct(f[0], f[3])} | {f[1]} | {f[2]} | {pct(s[0], s[2])} | {s[1]} |")
    L += ["", "## 4. Calibración de la confianza", "",
          "| Juez | Medida | Confianza alta (4–5) | Confianza baja (1–3) |", "|---|---|---|---|"]
    for juez in jueces:
        jj = [j for j in todos if j["juez"] == juez]
        cc = coherencia_por_confianza(_mejor(jj, estricto))
        if cc:
            a, b = cc.get("alta (4–5)", [0, 0]), cc.get("baja (1–3)", [0, 0])
            L.append(f"| {juez} | coherente con su par | {pct(*a)} | {pct(*b)} |")
        bc = banco(jj)["por_conf"]
        if bc:
            a, b = bc.get("alta (4–5)", [0, 0]), bc.get("baja (1–3)", [0, 0])
            L.append(f"| {juez} | acierta en el banco | {pct(*a)} | {pct(*b)} |")
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--registro", default=str(J.FICHERO))
    ap.add_argument("--estricto", action="store_true")
    ap.add_argument("--salida", default=None)
    a = ap.parse_args(argv)
    texto = informe(J.leer(Path(a.registro)), a.estricto)
    if a.salida:
        Path(a.salida).write_text(texto, encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())

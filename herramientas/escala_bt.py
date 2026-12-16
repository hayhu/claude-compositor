# -*- coding: utf-8 -*-
"""Escala Bradley–Terry con intervalos sobre el registro común de juicios (`evaluacion/juicios.jsonl`).

Modelo: para un juicio con A y B, P(gana A) = σ(s_A − s_B + γ), donde s es la «fuerza» de cada pieza (en logits) y
γ la ventaja de leerse en la posición A (sesgo de orden). Se estima por máxima verosimilitud penalizada (un prior
normal N(0, τ²) en cada s y N(0, 1) en γ, que hace falta porque muchos pares son 2–0 y sin él la fuerza diverge) y
los intervalos salen de la aproximación de Laplace (la curvatura en el máximo). Con pocos juicios, los intervalos
son anchos a propósito: es lo que hay.

La escala solo compara piezas del mismo **componente conexo** (piezas unidas por una cadena de juicios). En cada
componente, el cero es la media de las piezas reales si las hay; si no, la media de todas.

Reglas de lectura:
- «A mejor que B» solo si el intervalo al 95 % de s_A − s_B no incluye el 0. Si lo incluye: «sin decidir».
- Los juicios descartados (sin respuesta, reconoce una obra real) nunca entran. Con `--estricto` tampoco los que
  atribuyen un nombre de obra a una pieza que no lo es (el protocolo del ancla).
- Los empates («iguales») no entran en el ajuste.

Uso:
    python -m herramientas.escala_bt tabla [--nivel obra] [--pregunta mejor] [--juez J2] [--estricto]
    python -m herramientas.escala_bt frente vals@v4 real:brahms-op39-15 [--nivel obra] [--estricto]
    python -m herramientas.escala_bt tabla --nivel obra --salida evaluacion/escala-obra.md
"""
from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import juicios as J  # noqa: E402

TAU = 1.5     # desviación del prior de cada fuerza (logits): 2–0 da una diferencia moderada, no infinita
TAU_G = 1.0   # prior de la ventaja de la posición A
Z95 = 1.959964


@dataclass
class Ajuste:
    piezas: list[str]
    s: np.ndarray          # fuerzas (centradas)
    cov: np.ndarray        # covarianza de las fuerzas centradas
    gamma: float
    gamma_se: float
    n: dict[str, int]      # juicios por pieza
    ganados: dict[str, int]
    componente: dict[str, int]
    juicios: int

    def idx(self, p: str) -> int:
        return self.piezas.index(p)

    def intervalo(self, p: str) -> tuple[float, float, float]:
        i = self.idx(p)
        se = math.sqrt(max(self.cov[i, i], 0.0))
        return self.s[i], self.s[i] - Z95 * se, self.s[i] + Z95 * se

    def diferencia(self, p: str, q: str) -> tuple[float, float, float]:
        if self.componente[p] != self.componente[q]:
            raise ValueError(f"{p} y {q} no están unidas por ningún juicio: no se pueden comparar")
        i, j = self.idx(p), self.idx(q)
        d = self.s[i] - self.s[j]
        var = self.cov[i, i] + self.cov[j, j] - 2 * self.cov[i, j]
        se = math.sqrt(max(var, 0.0))
        return d, d - Z95 * se, d + Z95 * se


def filtrar(juicios: list[dict], nivel: str | None = None, pregunta: str | None = "mejor",
            juez: str | None = None, estricto: bool = False) -> list[dict]:
    out = []
    for j in juicios:
        if not j["valido"] or j["ganador"] == "empate":
            continue
        if estricto and j["motivo"] == "atribuye una obra":
            continue
        if nivel and j["nivel"] != nivel:
            continue
        if pregunta and j["pregunta"] != pregunta:
            continue
        if juez and j["juez"] != juez:
            continue
        out.append(j)
    return out


def componentes(juicios: list[dict]) -> dict[str, int]:
    padre: dict[str, str] = {}

    def raiz(x: str) -> str:
        padre.setdefault(x, x)
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x

    for j in juicios:
        ra, rb = raiz(j["a"]), raiz(j["b"])
        if ra != rb:
            padre[ra] = rb
    raices = {}
    return {p: raices.setdefault(raiz(p), len(raices)) for p in sorted(padre)}


def ajustar(juicios: list[dict], tau: float = TAU, tau_g: float = TAU_G, iter_max: int = 100) -> Ajuste:
    """Máxima verosimilitud penalizada por Newton; covarianza de Laplace; centrado por componente."""
    if not juicios:
        raise ValueError("no hay juicios que ajustar")
    comp = componentes(juicios)
    piezas = sorted(comp)
    k = len(piezas)
    pos = {p: i for i, p in enumerate(piezas)}
    ia = np.array([pos[j["a"]] for j in juicios])
    ib = np.array([pos[j["b"]] for j in juicios])
    y = np.array([1.0 if j["ganador"] == j["a"] else 0.0 for j in juicios])
    m = len(juicios)
    # Diseño: columnas = k fuerzas + γ
    X = np.zeros((m, k + 1))
    X[np.arange(m), ia] += 1.0
    X[np.arange(m), ib] -= 1.0
    X[:, k] = 1.0
    prec = np.r_[np.full(k, 1 / tau ** 2), 1 / tau_g ** 2]
    th = np.zeros(k + 1)
    for _ in range(iter_max):
        eta = X @ th
        p = 1 / (1 + np.exp(-eta))
        g = X.T @ (y - p) - prec * th
        W = p * (1 - p)
        H = (X * W[:, None]).T @ X + np.diag(prec)
        paso = np.linalg.solve(H, g)
        th += paso
        if np.max(np.abs(paso)) < 1e-10:
            break
    eta = X @ th
    p = 1 / (1 + np.exp(-eta))
    H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(prec)
    cov_full = np.linalg.inv(H)
    # Centrado por componente: el cero es la media de los reales del componente (o de todas sus piezas)
    C = np.eye(k)
    for c in set(comp.values()):
        miembros = [pos[p] for p in piezas if comp[p] == c]
        reales = [pos[p] for p in piezas if comp[p] == c and p.startswith("real:")]
        ref = reales or miembros
        for i in miembros:
            C[i, ref] -= 1.0 / len(ref)
    s = C @ th[:k]
    cov = C @ cov_full[:k, :k] @ C.T
    n: dict[str, int] = defaultdict(int)
    ganados: dict[str, int] = defaultdict(int)
    for j in juicios:
        n[j["a"]] += 1
        n[j["b"]] += 1
        ganados[j["ganador"]] += 1
    return Ajuste(piezas=piezas, s=s, cov=cov, gamma=float(th[k]), gamma_se=float(math.sqrt(cov_full[k, k])),
                  n=dict(n), ganados=dict(ganados), componente=comp, juicios=m)


def prob(d: float) -> float:
    return 1 / (1 + math.exp(-d))


def veredicto(lo: float, hi: float) -> str:
    if lo > 0:
        return "mejor"
    if hi < 0:
        return "peor"
    return "sin decidir"


def tabla(aj: Ajuste) -> str:
    lineas = []
    lineas.append(f"Juicios: {aj.juicios}. Ventaja de la posición A: γ = {aj.gamma:+.2f} "
                  f"(IC 95 % {aj.gamma - Z95 * aj.gamma_se:+.2f} a {aj.gamma + Z95 * aj.gamma_se:+.2f}); "
                  f"P(gana A entre iguales) = {prob(aj.gamma):.2f}.")
    for c in sorted(set(aj.componente.values())):
        miembros = [p for p in aj.piezas if aj.componente[p] == c]
        if len(miembros) < 2:
            continue
        hay_reales = any(p.startswith("real:") for p in miembros)
        lineas.append("")
        lineas.append(f"### Componente {c + 1} ({len(miembros)} piezas; cero = media de "
                      f"{'las reales' if hay_reales else 'todas'})")
        lineas.append("")
        lineas.append("| Pieza | Fuerza | IC 95 % | Juicios | Ganados | Frente al cero |")
        lineas.append("|---|---:|---|---:|---:|---|")
        for p in sorted(miembros, key=lambda q: -aj.s[aj.idx(q)]):
            s, lo, hi = aj.intervalo(p)
            lineas.append(f"| {p} | {s:+.2f} | {lo:+.2f} a {hi:+.2f} | {aj.n.get(p, 0)} | {aj.ganados.get(p, 0)} | "
                          f"{veredicto(lo, hi)} |")
    return "\n".join(lineas)


TAUS_PRUEBA = (1.0, 3.0)


def robustez(juicios: list[dict], p: str, q: str) -> str:
    """El veredicto con priors más estrecho y más ancho: si cambia, depende del prior, no de los datos."""
    vs = set()
    for tau in TAUS_PRUEBA:
        _, lo, hi = ajustar(juicios, tau=tau).diferencia(p, q)
        vs.add(veredicto(lo, hi))
    return "robusto" if len(vs) == 1 else "frágil: con τ = 1 y τ = 3 el veredicto cambia"


def frente(aj: Ajuste, p: str, q: str, juicios: list[dict] | None = None) -> str:
    d, lo, hi = aj.diferencia(p, q)
    v = veredicto(lo, hi)
    texto = (f"{p} frente a {q}: diferencia {d:+.2f} logits (IC 95 % {lo:+.2f} a {hi:+.2f}); "
             f"P({p} gana) = {prob(d):.2f} (de {prob(lo):.2f} a {prob(hi):.2f}). Veredicto: {v}")
    if juicios is not None:
        r = robustez(juicios, p, q) if v != "sin decidir" else ""
        texto += f" ({r})" if r else ""
    return texto + "."


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orden", choices=["tabla", "frente"])
    ap.add_argument("piezas", nargs="*")
    ap.add_argument("--nivel", default=None)
    ap.add_argument("--pregunta", default="mejor")
    ap.add_argument("--juez", default=None)
    ap.add_argument("--estricto", action="store_true", help="excluye los juicios que atribuyen una obra")
    ap.add_argument("--tau", type=float, default=TAU)
    ap.add_argument("--registro", default=str(J.FICHERO))
    ap.add_argument("--salida", default=None)
    a = ap.parse_args(argv)
    js = filtrar(J.leer(Path(a.registro)), a.nivel, a.pregunta, a.juez, a.estricto)
    if not js:
        print("Ningún juicio pasa el filtro.")
        return 1
    aj = ajustar(js, tau=a.tau)
    if a.orden == "tabla":
        texto = tabla(aj)
    else:
        if len(a.piezas) != 2:
            ap.error("frente necesita dos piezas")
        texto = frente(aj, *a.piezas, juicios=js)
    if a.salida:
        Path(a.salida).write_text(texto + "\n", encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())

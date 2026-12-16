"""Idiolecto de una obra: cuánto establece sus propias normas (diagnóstico, no juez ni objetivo).

Medida (oyente entrenado, `docs/investigacion/evaluador-calidad/oyente/`, pruebas 8 y 15):
    idiolecto = IC medio con solo el corpus (LTM) − IC medio con el corpus y la memoria de la propia obra (STM),
quitando de la memoria las copias literales (ventanas de ±4 notas con los mismos intervalos y ritmo). Es lo que la
obra enseña al oyente más allá del estilo general, sin contar la repetición literal. En bits por nota; se mide en
la melodía y en el bajo.

Qué está validado, y qué no:
- Maestro frente a compositor menor (51 piezas pedagógicas, 83 con el bajo): AUC 0,64 (melodía), 0,66 (bajo),
  0,69 (suma), p = 0,002. Es una señal de **grupo**: no ordena piezas sueltas (ρ = −0,27 con G1 en el examen).
- Original de un maestro frente a una «mejora» de Claude: el original tiene más idiolecto en 31 de 42 (74 %).
  Sirve de **aviso** al revisar material de un modelo. No dice si una versión nuestra es mejor que otra: que
  penalice también las buenas revisiones está por comprobar (prueba 17).
- No predice el gusto del público entre obras de maestros (popularidad, pruebas 11–14).
- La repetición literal no cuenta (un bucle sale por debajo de 0). Depende de la forma: una obra que repite en
  bloque con un cambio puntúa alto. El método 2 ya produce eso: no es
  un objetivo (Goodhart).

    python herramientas/idiolecto.py obras/<carpeta>/<slug>.ly [--frente-a <otra versión>.ly] [--salida <md>]
    python herramientas/idiolecto.py <ly> --tonalidad "re menor" --melodia violin --bajo piano-izq

La tonalidad, el pulso y los pentagramas salen del plan.toml de la carpeta de la obra si no se dan.
"""
from __future__ import annotations

import argparse
import json
import statistics as st
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from herramientas import expectativa as e  # noqa: E402

CALIBRACION = Path(__file__).resolve().parent / "idiolecto_calibracion.json"
W = 4   # media ventana de las copias literales


# --------------------------------------------------------------------------- memoria de la obra, con y sin notas

def _actualizar(ppm: e.PPM, historia: list[str], s: str, signo: int) -> None:
    for k in range(0, min(ppm.orden, len(historia)) + 1):
        ctx = tuple(historia[len(historia) - k:]) if k else ()
        c = ppm.cuentas.setdefault(ctx, {})
        c[s] = c.get(s, 0) + signo
        ppm.totales[ctx] = ppm.totales.get(ctx, 0) + signo
        if c[s] <= 0:
            del c[s]
        if ppm.totales[ctx] <= 0:
            del ppm.totales[ctx]
            del ppm.cuentas[ctx]
    if signo > 0:
        ppm.alfabeto.add(s)


def _historias(mel: e.Melodia, sims: dict) -> list[dict[str, list[str]]]:
    hist = {v: [] for v in sims}
    res = []
    for i in range(len(mel.notas)):
        if i in mel.cortes:
            hist = {v: [] for v in sims}
        res.append({v: list(h[-e.ORDEN_MAX:]) for v, h in hist.items()})
        for v in sims:
            if sims[v][i] is not None:
                hist[v].append(sims[v][i])
    return res


def _ic(mel: e.Melodia, i: int, modelos: list[e.Modelo], hist: dict, sims: dict) -> tuple[float, bool]:
    ult = mel.notas[i - 1].midi
    cands = list(range(ult - e.VENTANA, ult + e.VENTANA + 1))
    n_fuera = e._fuera_de_ventana(cands)
    por_modelo = []
    for m in modelos:
        dists = []
        for v, f in e.PUNTOS_ALTURA.items():
            if sims[v][i] is None:
                continue
            d = e._proyectar(m, v, hist[v], {c: f(mel, i, c) for c in cands})
            if d:
                dists.append(d)
        por_modelo.append(e.combinar(dists, e.SESGO_PUNTOS))
    final = e.combinar(por_modelo, e.SESGO_LTM_STM)
    return e.ic_propio(final, mel.notas[i].midi, n_fuera), mel.notas[i].midi not in final


def _copias(mel: e.Melodia, sims: dict, w: int = W) -> list[list[int]]:
    """Para cada nota, las otras posiciones con la misma ventana literal (intervalos y ritmo, ±w notas)."""
    s = sims["cpint×ioi"]
    n = len(s)
    ven = [[s[j] if 0 <= j < n else None for j in range(i - w, i + w + 1)] for i in range(n)]
    por_centro: dict = {}
    for i in range(n):
        por_centro.setdefault(s[i], []).append(i)
    res = []
    for i in range(n):
        if s[i] is None:
            res.append([])
            continue
        cs = []
        for j in por_centro[s[i]]:
            if j == i:
                continue
            comunes = [(a, b) for a, b in zip(ven[i], ven[j]) if a is not None and b is not None]
            if len(comunes) >= w + 1 and all(a == b for a, b in comunes):
                cs.append(j)
        res.append(cs)
    return res


def idiolecto(mel: e.Melodia, ltm: e.Modelo, w: int = W, solo: set[int] | None = None) -> float:
    """IC medio con solo el LTM − IC medio con LTM + STM sin copias literales (bits por nota).
    `solo`: compases en los que se promedia (la memoria sigue siendo la de toda la obra)."""
    sims = e.simbolos(mel)
    hists = _historias(mel, sims)
    copias = _copias(mel, sims, w)
    stm = e.Modelo(e.ORDEN_MAX)

    def mover(js, signo):
        for j in js:
            for v in sims:
                if sims[v][j] is not None:
                    _actualizar(stm.ppm[v], hists[j][v], sims[v][j], signo)
    gan = []
    for i in range(len(mel.notas)):
        if mel.previa(i):
            seg = sorted({k for j in copias[i] for k in range(j - w, j + w + 1) if 0 <= k < i})
            mover(seg, -1)
            ic_l, fuera = _ic(mel, i, [ltm], hists[i], sims)
            ic_s, _ = _ic(mel, i, [ltm, stm], hists[i], sims)
            mover(seg, +1)
            if not fuera and (solo is None or mel.compas_y_pos(mel.notas[i].t)[0] in solo):
                gan.append(ic_l - ic_s)
        mover([i], +1)
    return sum(gan) / len(gan) if gan else 0.0


# --------------------------------------------------------------------------- lectura de la obra y modelos

def _bajos_corpus() -> list[e.Melodia]:
    from herramientas import perfil_estilo as pe
    out = []
    for p in pe.leer_manifiesto(RAIZ / "repertorio" / "corpus.toml"):
        try:
            b = linea_baja(RAIZ / p["ly"], p["tonalidad"], str(p.get("pulso", "4")), list(p.get("bajo", [])), p["id"])
        except (SystemExit, Exception):  # noqa: BLE001 — una pieza rota no para el corpus
            continue
        if len(b.notas) >= 16:
            out.append(b)
    return out


def linea_baja(ly: Path, ton: str, pul: str, pents: list[str], ident: str) -> e.Melodia:
    """La voz más grave de los pentagramas dados (la del medidor de estilo), como melodía."""
    from herramientas import perfil_estilo as pe
    m = pe.Medidor(ly, ton, pul, [], list(pents))
    notas = [e.Nota(n.t, n.dur, n.midi) for n in m.bajo]
    return e.Melodia(ident, notas, m.ton.tonica, m.ton.mayor, m.u, dict(m.inicio), set())


class Oyente:
    """Los dos modelos de largo plazo (melodía y bajo) entrenados con todo el corpus; se cargan una vez."""

    def __init__(self) -> None:
        mels, _ = e.cargar_corpus(avisar=lambda *a: None)
        self.ltm_mel = e.Modelo(e.ORDEN_MAX).entrenar(mels)
        self.ltm_bajo = e.Modelo(e.ORDEN_MAX).entrenar(_bajos_corpus())

    def medir(self, ly: Path, tonalidad: str | None = None, pulso: str | None = None,
              melodia: list[str] | None = None, bajo: list[str] | None = None) -> dict:
        plan_p = ly.parent / "plan.toml"
        plan = tomllib.loads(plan_p.read_text(encoding="utf-8")) if plan_p.exists() else {}
        obra = plan.get("obra", {})
        ton = tonalidad or obra.get("tonalidad")
        if not ton:
            raise SystemExit(f"{ly}: falta la tonalidad (plan.toml o --tonalidad).")
        pul = pulso or str(obra.get("unidad_tempo", "4"))
        mel = e.melodia_de_obra(ly, ton, pul, melodia)
        pents = bajo or list(plan.get("estilo", {}).get("bajo", []) or ["piano-izq"])
        baj = linea_baja(ly, ton, pul, pents, ly.stem)
        if len(mel.notas) < 16 or len(baj.notas) < 16:
            raise SystemExit(f"{ly}: melodía o bajo con menos de 16 notas; el idiolecto no es fiable.")
        return {"obra": str(ly), "mel": idiolecto(mel, self.ltm_mel), "bajo": idiolecto(baj, self.ltm_bajo),
                "notas_mel": len(mel.notas), "notas_bajo": len(baj.notas)}


# --------------------------------------------------------------------------- situar frente al corpus

def calibracion() -> list[dict]:
    return json.loads(CALIBRACION.read_text(encoding="utf-8"))["piezas"]


def situar(r: dict, cal: list[dict] | None = None) -> dict:
    """z de cada línea frente al corpus pedagógico, suma z y percentil entre maestros y entre menores."""
    cal = cal or calibracion()
    out = {}
    for k in ("mel", "bajo"):
        v = [c[k] for c in cal]
        out["z_" + k] = (r[k] - st.mean(v)) / st.pstdev(v)
    for c in cal:
        c["_suma"] = sum((c[k] - st.mean([x[k] for x in cal])) / st.pstdev([x[k] for x in cal]) for k in ("mel", "bajo"))
    out["suma"] = out["z_mel"] + out["z_bajo"]
    for nivel in ("maestro", "menor"):
        g = [c["_suma"] for c in cal if c["nivel"] == nivel]
        out["pct_" + nivel] = 100 * sum(x < out["suma"] for x in g) / len(g)
    out["media_maestro"] = st.mean(c["_suma"] for c in cal if c["nivel"] == "maestro")
    out["media_menor"] = st.mean(c["_suma"] for c in cal if c["nivel"] == "menor")
    return out


def _nombre(ruta: str) -> str:
    try:
        return Path(ruta).resolve().relative_to(RAIZ).as_posix()
    except ValueError:
        return Path(ruta).name


def informe(r: dict, s: dict, otra: tuple[dict, dict] | None = None) -> str:
    lin = [f"# Idiolecto: {_nombre(r['obra'])}", "",
           "Diagnóstico de grupo, no juez: ver el docstring de `herramientas/idiolecto.py`.", "",
           "| Línea | idiolecto (bits/nota) | z frente al corpus pedagógico | notas |", "|---|---|---|---|",
           f"| Melodía | {r['mel']:.3f} | {s['z_mel']:+.2f} | {r['notas_mel']} |",
           f"| Bajo | {r['bajo']:.3f} | {s['z_bajo']:+.2f} | {r['notas_bajo']} |", "",
           f"Suma z: **{s['suma']:+.2f}** (media de los maestros {s['media_maestro']:+.2f}, de los menores "
           f"{s['media_menor']:+.2f}). Supera al {s['pct_maestro']:.0f} % de los maestros y al {s['pct_menor']:.0f} % "
           "de los menores del corpus pedagógico."]
    if otra:
        r2, s2 = otra
        d = s["suma"] - s2["suma"]
        lin += ["", f"## Frente a {_nombre(r2['obra'])}", "",
                f"Melodía {r['mel'] - r2['mel']:+.3f}, bajo {r['bajo'] - r2['bajo']:+.3f} bits/nota; suma z {d:+.2f}.", ""]
        if d < 0:
            lin.append("**Aviso:** esta versión establece menos sus propias normas que la otra. En 42 revisiones de obras "
                       "maestras hechas por Claude, el original tenía más idiolecto en el 74 %. Si la otra versión es un "
                       "modelo real o una versión que ya funcionaba, revisa si el cambio rompe su coherencia. No es un "
                       "veredicto sobre cuál es mejor.")
        else:
            lin.append("Sin aviso: esta versión no baja el idiolecto. Eso no dice que sea mejor.")
    return "\n".join(lin) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("ly", type=Path)
    ap.add_argument("--frente-a", type=Path, help="otra versión (el aviso compara esta contra aquella)")
    ap.add_argument("--tonalidad"); ap.add_argument("--pulso")
    ap.add_argument("--melodia", nargs="+", help="pentagramas de la melodía (si no, los del plan)")
    ap.add_argument("--bajo", nargs="+", help="pentagramas del bajo (si no, [estilo] bajo del plan o piano-izq)")
    ap.add_argument("--salida", type=Path)
    a = ap.parse_args(argv)
    oy = Oyente()
    kw = dict(tonalidad=a.tonalidad, pulso=a.pulso, melodia=a.melodia, bajo=a.bajo)
    r = oy.medir(a.ly, **kw)
    otra = None
    if a.frente_a:
        r2 = oy.medir(a.frente_a, **kw)
        otra = (r2, situar(r2))
    txt = informe(r, situar(r), otra)
    if a.salida:
        a.salida.parent.mkdir(parents=True, exist_ok=True)
        a.salida.write_text(txt, encoding="utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

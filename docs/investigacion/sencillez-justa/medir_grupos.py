"""Medidas candidatas de la «sencillez justa» en los tres grupos: maestro, menor (los 32 pares de
`bueno-frente-a-simple`) y pastiche LLM de acompañamiento (los 30 pares de `discriminador-armonia-capas`).

    python -I docs/investigacion/sencillez-justa/medir_grupos.py      # → datos/grupos.json y tabla en pantalla

Medidas (sobre el fragmento de cada estudio, el mismo que midieron ellos):
- `reparto`: actividad de la estructura / actividad de la superficie.
  - estructura = (cambios de clase de altura del bajo + cambios de acorde estimado) / (2 · pulsos);
  - superficie = ataques de todas las notas (melodía y acompañamiento) / pulsos.
  Hipótesis de las fichas: el maestro es llano en la superficie y activo en la estructura; el menor, al revés.
- `estructura`, `superficie`: los dos términos por separado.
- `imperfectas`: pulsos en que melodía y bajo forman 3.ª o 6.ª (o sus compuestas), sobre los pulsos con los dos.
- `cima_pos`: dónde suena por primera vez la nota más aguda de la melodía (0 = comienzo, 1 = final).
- `cima_compases`: en cuántos compases distintos suena esa nota, por cada 8 compases.
- `crom_paso`: de las notas cromáticas de melodía y bajo, las que son de paso (llegan y salen por grado en la
  misma dirección); `crom_bordadura`, las que vuelven a la nota de partida.
- `crom_por_pulso`: notas cromáticas de melodía y bajo por pulso.

Lee piezas descargadas: se ejecuta con `python -I`. No modifica nada de las otras carpetas.
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
INV = AQUI.parent
sys.path.insert(0, str(INV / "bueno-frente-a-simple"))
import bfs  # noqa: E402

DATOS = AQUI / "datos"
MAYOR = (0, 2, 4, 5, 7, 9, 11)
MENOR = (0, 2, 3, 5, 7, 8, 10, 9, 11)


def sonando(ns, t):
    for n in ns:
        if n.t - 1e-6 <= t < n.t + n.dur - 1e-6:
            return n
    return None


def medidas(f, acordes) -> dict:
    cs = list(f.compases)
    t0 = f.inicio[cs[0]]
    t1 = f.inicio[cs[-1]] + f.largo[cs[-1]]
    pulsos = max(1e-9, (t1 - t0) / f.u)
    escala = {(f.tonica + i) % 12 for i in (MAYOR if f.mayor else MENOR)}
    bajo = sorted(f.bajo, key=lambda n: n.t)
    mel = sorted(f.mel, key=lambda n: n.t)
    r = {}
    cb = sum(1 for a, b in zip(bajo, bajo[1:]) if a.midi % 12 != b.midi % 12)
    acs = acordes(f)
    ca = sum(1 for a, b in zip(acs, acs[1:]) if (a.raiz, a.calidad) != (b.raiz, b.calidad))
    r["estructura"] = (cb + ca) / (2 * pulsos)
    r["superficie"] = (len(f.mel) + len(f.armonia)) / pulsos
    r["reparto"] = r["estructura"] / max(1e-9, r["superficie"])
    # consonancias imperfectas melodía–bajo, pulso a pulso
    imp = tot = 0
    t = t0
    while t < t1 - 1e-6:
        m, b = sonando(mel, t), sonando(bajo, t)
        if m and b and m.midi > b.midi:
            tot += 1
            imp += (m.midi - b.midi) % 12 in (3, 4, 8, 9)
        t += f.u
    r["imperfectas"] = imp / tot if tot else float("nan")
    # cima
    if mel:
        mx = max(n.midi for n in mel)
        primera = min(n.t for n in mel if n.midi == mx)
        r["cima_pos"] = (primera - t0) / max(1e-9, t1 - t0)
        compases_cima = {f.compas_de(n.t) for n in mel if n.midi == mx}
        r["cima_compases"] = len(compases_cima) * 8 / len(cs)
    # cromatismo de línea
    paso = bord = crom = 0
    for linea in (mel, bajo):
        for a, n, b in zip(linea, linea[1:], linea[2:]):
            if n.midi % 12 in escala:
                continue
            crom += 1
            d1, d2 = n.midi - a.midi, b.midi - n.midi
            if 0 < abs(d1) <= 2 and 0 < abs(d2) <= 2:
                if (d1 > 0) == (d2 > 0):
                    paso += 1
                elif a.midi == b.midi:
                    bord += 1
    r["crom_por_pulso"] = crom / pulsos
    r["crom_paso"] = paso / crom if crom else float("nan")
    r["crom_bordadura"] = bord / crom if crom else float("nan")
    return r


def pares_bfs(primeros: int | None = None):
    """(par, maestro, menor) con sus medidas; `primeros`: solo los n primeros compases del fragmento."""
    S = bfs.S
    res = []
    for par in bfs.pares():
        fila = {"par": par["id"]}
        for rol in ("maestro", "menor"):
            f, _ = bfs.fragmento(par[rol], par)
            if primeros:
                cs = list(f.compases)
                f = f.fragmento(cs[0], cs[min(primeros, len(cs)) - 1], f.id, con_anacrusa=True)
            fila[rol] = {"id": par[rol], **medidas(f, S.acordes)}
        res.append(fila)
    return res


def pares_capas():
    sys.path.insert(0, str(INV / "discriminador-armonia-capas"))
    import comprobar as CO
    import comun as K
    import preparar as PR
    cfgs = PR.corpus_cfgs()
    clave = json.loads((INV / "discriminador-armonia-capas" / "datos" / "clave.json").read_text(encoding="utf-8"))
    res = []
    for cod, info in sorted(clave.items()):
        try:
            pm = PR.cargar_cfg(cfgs[info["original"]])
            fm = pm.fragmento(*info["compases"])
            pp, _ = CO.cargar_pastiche(cod)
            fp = pp.fragmento(pp.compases[0], pp.compases[-1], cod)
        except (SystemExit, Exception) as e:  # noqa: BLE001
            print("falla", cod, e)
            continue
        res.append({"par": cod, "maestro": {"id": info["original"], **medidas(fm, K.acordes)},
                    "pastiche": {"id": cod, **medidas(fp, K.acordes)}})
    return res


def signos(g, n):
    import math
    if n == 0:
        return 1.0
    k = min(g, n - g)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def resumen(filas, otro: str, claves):
    out = {}
    for k in claves:
        d = [(x["maestro"][k], x[otro][k]) for x in filas
             if x["maestro"].get(k) == x["maestro"].get(k) and x[otro].get(k) == x[otro].get(k)]
        g = sum(1 for a, b in d if a > b)
        e = sum(1 for a, b in d if a == b)
        n = len(d) - e
        out[k] = {"maestro_mayor": g, "n": n, "p": signos(g, n),
                  "mediana_maestro": statistics.median(a for a, _ in d) if d else None,
                  f"mediana_{otro}": statistics.median(b for _, b in d) if d else None}
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    claves = ["reparto", "estructura", "superficie", "imperfectas", "cima_pos", "cima_compases", "crom_por_pulso",
              "crom_paso", "crom_bordadura"]
    menor = pares_bfs()
    menor8 = pares_bfs(8)
    capas = pares_capas()
    datos = {"menor": menor, "menor_8c": menor8, "pastiche": capas,
             "resumen": {"maestro_frente_a_menor": resumen(menor, "menor", claves),
                         "maestro_frente_a_menor_8c": resumen(menor8, "menor", claves),
                         "maestro_frente_a_pastiche": resumen(capas, "pastiche", claves)}}
    DATOS.mkdir(exist_ok=True)
    (DATOS / "grupos.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for nombre, tabla in datos["resumen"].items():
        print(f"\n{nombre}")
        for k, v in tabla.items():
            otro = [x for x in v if x.startswith("mediana_") and x != "mediana_maestro"][0]
            print(f"  {k:15} maestro > otro {v['maestro_mayor']:2}/{v['n']:2}  p = {v['p']:.3f}   "
                  f"mediana maestro {v['mediana_maestro']:.3f} · {otro[8:]} {v[otro]:.3f}")


if __name__ == "__main__":
    main()

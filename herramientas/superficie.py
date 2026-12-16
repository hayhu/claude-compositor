"""Superficie melódica: dónde cae una partitura entre el pastiche «correcto» y el maestro.

    python herramientas/superficie.py obras/<fecha>-<slug>/<slug>.ly [--plan obras/<fecha>-<slug>/plan.toml]
    python herramientas/superficie.py <ly> --tonalidad "re mayor" [--pulso 4.] [--melodia violin] [--bajo piano-izq]
    python herramientas/superficie.py <ly> --plan <plan.toml> --json

Puntúa la melodía con el modelo congelado del estudio (docs/investigacion/discriminador-superficie.md):
una logística entrenada con 170 maestros del corpus frente a 29 pastiches correctos escritos sobre sus
mismos planes, con 42 rasgos que no dependen de las etiquetas de acorde ni del bajo. La partitura se
corta en tramos seguidos de 12–32 compases (según el compás), como los fragmentos con los que se
entrenó; se da la media de los tramos.

- posición: 0 = la mediana de los pastiches, 1 = la mediana de los maestros (en validación cruzada);
- los rasgos que más tiran hacia abajo, con su valor frente a los maestros y los compases donde se ve.

Es una señal diagnóstica, no un objetivo. Lo que se sabe de sus límites (prueba de Goodhart, lesiones):
- un compositor que conoce la guía sube la nota más que la música (los informados suben 0,43 en este
  modelo y 0,21 en uno ciego a la guía);
- no ve el ritmo: igualar todas las duraciones de un maestro le SUBE la nota (cuenta los ataques fuera de
  pulso como síncopas);
- no ve la colocación de la cima ni los errores de una sola nota;
- puntúa bajo a maestros lentos de línea larga y adorno (adagios de Vivaldi, corales).
No está conectado a analizar.py.
"""
from __future__ import annotations

import argparse
import gzip
import json
import statistics
import sys
import tomllib
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import superficie_nucleo as S  # noqa: E402

MODELO = RAIZ / "repertorio" / "perfiles" / "superficie-modelo.json"
LTM = RAIZ / "repertorio" / "perfiles" / "superficie-ltm.json.gz"
SOLISTAS = ["violin", "cello", "viola"]

# qué rasgo se explica con qué localizador de compases
LOCALIZA = {
    "motivo_literal": "repeticion", "compas_transportado": "repeticion", "motivo_variado": "repeticion",
    "lz_complejidad": "repeticion", "lz_contorno": "repeticion", "zlib_razon": "repeticion",
    "ritmo_compas_repetido": "repeticion", "ic_medio": "repeticion", "ic_stm": "repeticion",
    "entropia_prediccion": "repeticion",
    "saltos": "arpegio", "saltos_grandes": "arpegio", "grados_conjuntos": "arpegio", "intervalo_medio": "arpegio",
    "repeticion_nota": "nota_repetida",
    "frase_pulsos": "respirar", "frases_por_compas": "respirar", "largas_frac": "respirar",
}
EXPLICA = {
    "motivo_literal": "pocos motivos que vuelvan tal cual",
    "compas_transportado": "pocos compases que vuelvan transportados",
    "motivo_variado": "mucha variación de contorno donde el maestro repetiría",
    "lz_complejidad": "la línea se repite poco (complejidad alta)",
    "lz_contorno": "el contorno se repite poco",
    "zlib_razon": "la línea se comprime poco (poca repetición)",
    "ic_medio": "la línea es poco previsible nota a nota",
    "ic_stm": "la pieza no aprende de sí misma (poca autorreferencia)",
    "entropia_prediccion": "lo que sigue es incierto en todas partes",
    "ic_de": "la sorpresa está repartida por igual (el maestro la concentra en pocos sitios)",
    "repeticion_nota": "pocas notas repetidas",
    "saltos": "muchos saltos pequeños (de 3.ª o 4.ª): el acorde dibujado",
    "saltos_grandes": "pocos saltos amplios (5.ª o más)",
    "frase_pulsos": "frases largas, sin respirar",
    "frases_por_compas": "pocas respiraciones",
    "sincopas_por_compas": "pocos ataques fuera de pulso",
    "cima_repetida": "la cima no se repite (o no se insiste en ella)",
    "ambito": "ámbito estrecho",
}


def cargar_modelo():
    from herramientas.expectativa import Modelo
    mod = json.loads(MODELO.read_text(encoding="utf-8"))
    ltm = Modelo.de_dict(json.loads(gzip.decompress(LTM.read_bytes()).decode("utf-8")))
    return mod, ltm


def expectativa(f, ltm) -> dict:
    from herramientas.expectativa import predecir, validas
    pr = validas(predecir(S.melodia_exp(f, f.id), ltm))
    ics = [x.ic for x in pr]
    return {"ic_medio": statistics.mean(ics) if ics else 0.0,
            "ic_stm": statistics.mean([x.ic_stm for x in pr]) if pr else 0.0,
            "entropia_prediccion": statistics.mean([x.h for x in pr]) if pr else 0.0,
            "ic_de": statistics.pstdev(ics) if len(ics) > 1 else 0.0}


def medir(f, ltm) -> dict:
    acs = S.acordes(f)
    r = S.rasgos(f, acs, S.claves_locales(f, acs))
    if r:
        r.update(expectativa(f, ltm))
    return r


def puntuar(r: dict, mod: dict) -> tuple[float, dict]:
    s = mod["intercepto"]
    c = {}
    for k, mu, sd, w in zip(mod["rasgos"], mod["media"], mod["de"], mod["pesos"]):
        c[k] = (r[k] - mu) / sd * w
        s += c[k]
    return s, c


def tramos(p) -> list:
    """Tramos seguidos de n compases con melodía (como los fragmentos de «nuestras obras» del estudio)."""
    n = S.compases_fragmento(p.L)
    cs = p.compases
    res = []
    i = cs.index(S.primer_compas_con_melodia(p))
    while i + n - 1 < len(cs):
        a, b = cs[i], cs[i + n - 1]
        f = p.fragmento(a, b, f"{p.id}@{a}-{b}", con_anacrusa=(i == 0))
        con_mel = len({f.compas_de(x.t) for x in f.mel})
        if con_mel >= 0.7 * n and len(f.mel) >= 2 * n:
            res.append(f)
        i += n
    if not res and len(cs) >= n:
        res.append(p.fragmento(cs[-n], cs[-1], f"{p.id}@{cs[-n]}-{cs[-1]}", con_anacrusa=False))
    if not res and cs:                               # obra más corta que un tramo: entera
        res.append(p.fragmento(cs[0], cs[-1], p.id))
    return res


# --------------------------------------------------------------------------- dónde se ve, compás a compás

def _notas_compas(f, c):
    t0 = f.inicio[c]
    return [n for n in f.mel if t0 - S.EPS <= n.t < t0 + f.largo[c] - S.EPS]


def localizar(f, tipo: str) -> list[str]:
    cs = f.compases
    if tipo == "repeticion":
        # compases cuya armonía (estimada) repite la de un compás anterior y cuya melodía no lo repite
        acs = S.acordes(f)
        def arm(c):
            t0, t1 = f.inicio[c], f.inicio[c] + f.largo[c]
            return tuple((a.raiz, a.calidad) for a in acs if a.t < t1 - S.EPS and a.fin > t0 + S.EPS)
        def mel(c):
            ns = _notas_compas(f, c)
            return tuple((round(n.t - f.inicio[c], 4), n.midi) for n in ns)
        def perfil(c):
            ns = _notas_compas(f, c)
            return tuple(b.midi - a.midi for a, b in zip(ns, ns[1:]))
        vistos = {}
        res = []
        for c in cs:
            h = arm(c)
            if h and h in vistos and mel(c) != mel(vistos[h]) and perfil(c) != perfil(vistos[h]):
                res.append(f"c. {c}: misma armonía que el c. {vistos[h]}, otra melodía")
            vistos.setdefault(h, c)
        return res
    if tipo == "arpegio":
        res = []
        for c in cs:
            ns = _notas_compas(f, c)
            terceras = sum(1 for a, b in zip(ns, ns[1:]) if 3 <= abs(b.midi - a.midi) <= 4)
            if len(ns) >= 3 and terceras >= max(2, (len(ns) - 1) // 2):
                res.append(f"c. {c}: {terceras} saltos de 3.ª de {len(ns) - 1} intervalos")
        return res
    if tipo == "nota_repetida":
        sin = [c for c in cs if len(_notas_compas(f, c)) >= 3 and
               not any(a.midi == b.midi for a, b in zip(_notas_compas(f, c), _notas_compas(f, c)[1:]))]
        return [f"sin ninguna nota repetida: c. {', '.join(map(str, sin))}"] if sin else []
    if tipo == "respirar":
        res, ini, prev = [], None, None
        for n in f.mel:
            if prev is None or n.t - prev.fin >= f.u / 2 - S.EPS or prev.dur >= 2 * f.u - S.EPS:
                if ini is not None and f.compas_de(prev.t) - f.compas_de(ini.t) >= 4:
                    res.append(f"c. {f.compas_de(ini.t)}–{f.compas_de(prev.t)} sin respirar")
                ini = n
            prev = n
        if ini is not None and prev is not None and f.compas_de(prev.t) - f.compas_de(ini.t) >= 4:
            res.append(f"c. {f.compas_de(ini.t)}–{f.compas_de(prev.t)} sin respirar")
        return res
    return []


# --------------------------------------------------------------------------- informe

def evaluar(ly: Path, tonalidad: str, pulso: str, melodia: list[str], bajo: list[str], carpeta: Path | None = None):
    mod, ltm = cargar_modelo()
    p = S.cargar(ly, tonalidad, pulso, melodia, bajo, ly.stem, carpeta=carpeta)
    res = {"obra": str(ly), "tramos": []}
    cont_tot = Counter()
    for f in tramos(p):
        r = medir(f, ltm)
        if not r:
            continue
        s, c = puntuar(r, mod)
        res["tramos"].append({"compases": [f.compases[0], f.compases[-1]], "puntuacion": s, "contrib": c,
                              "rasgos": {k: r[k] for k in mod["rasgos"]}, "_f": f})
        cont_tot.update(c)
    if not res["tramos"]:
        raise SystemExit("No hay melodía que medir (¿pentagramas de melodía y bajo correctos?)")
    n = len(res["tramos"])
    s = statistics.mean(t["puntuacion"] for t in res["tramos"])
    mm, mp = mod["mediana_maestros"], mod["mediana_pastiches"]
    res.update({"puntuacion": s, "posicion": (s - mp) / (mm - mp),
                "pct_maestros": 100 * sum(x < s for x in mod["ref_maestros"]) / len(mod["ref_maestros"]),
                "pct_pastiches": 100 * sum(x < s for x in mod["ref_pastiches"]) / len(mod["ref_pastiches"])})
    media = {k: v / n for k, v in cont_tot.items()}
    peores = sorted(media.items(), key=lambda kv: kv[1])[:5]
    res["tiran_abajo"] = []
    vistos = set()
    for k, v in peores:
        if v >= 0:
            break
        valor = statistics.mean(t["rasgos"][k] for t in res["tramos"])
        pm = mod["percentiles"][k]["maestro"]
        donde = []
        tipo = LOCALIZA.get(k)
        if tipo and tipo not in vistos:
            vistos.add(tipo)
            for t in res["tramos"]:
                donde += localizar(t["_f"], tipo)
        res["tiran_abajo"].append({"rasgo": k, "contribucion": v, "valor": valor, "maestro_p25_p50_p75": pm[1:4],
                                   "explicacion": EXPLICA.get(k, ""), "donde": donde[:8]})
    for t in res["tramos"]:
        del t["_f"]
    return res


def texto(res: dict) -> str:
    s = [f"Superficie melódica: {res['obra']}",
         f"  puntuación {res['puntuacion']:+.2f}; posición {res['posicion']:.2f} (0 = pastiche correcto, 1 = maestro);"
         f" por encima del {res['pct_maestros']:.0f} % de los maestros y del {res['pct_pastiches']:.0f} % de los pastiches",
         "  tramos: " + ", ".join(f"c. {t['compases'][0]}–{t['compases'][1]} {t['puntuacion']:+.2f}" for t in res["tramos"]),
         "  lo que más tira hacia abajo:"]
    for x in res["tiran_abajo"]:
        p25, p50, p75 = x["maestro_p25_p50_p75"]
        s.append(f"  - {x['rasgo']} ({x['contribucion']:+.2f}): {x['explicacion']}; aquí {x['valor']:.3g},"
                 f" maestros {p25:.3g}–{p75:.3g} (mediana {p50:.3g})")
        for d in x["donde"]:
            s.append(f"      {d}")
    s.append("  Señal diagnóstica, no objetivo: no ve el ritmo, la colocación de la cima ni los errores de una nota"
             " (docs/investigacion/discriminador-superficie.md).")
    return "\n".join(s)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("ly", type=Path)
    ap.add_argument("--plan", type=Path)
    ap.add_argument("--tonalidad")
    ap.add_argument("--pulso")
    ap.add_argument("--melodia", nargs="+")
    ap.add_argument("--bajo", nargs="+")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    ton, pulso, mel, baj = a.tonalidad, a.pulso, a.melodia, a.bajo
    if a.plan:
        plan = tomllib.loads(a.plan.read_text(encoding="utf-8"))
        obra, estilo = plan.get("obra", {}), plan.get("estilo", {})
        ton = ton or obra.get("tonalidad")
        pulso = pulso or str(obra.get("unidad_tempo", "4"))
        mel = mel or estilo.get("melodia")
        baj = baj or estilo.get("bajo")
    if not ton:
        ap.error("hace falta --plan o --tonalidad")
    mel = [mel] if isinstance(mel, str) else (mel or SOLISTAS)
    baj = [baj] if isinstance(baj, str) else (baj or ["piano-izq"])
    from herramientas.compilar import carpeta_salida   # distingue obras con ficheros del mismo nombre
    carpeta = carpeta_salida(a.ly) / "superficie"
    res = evaluar(a.ly.resolve(), ton, pulso or "4", mel, baj, carpeta=carpeta)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1) if a.json else texto(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

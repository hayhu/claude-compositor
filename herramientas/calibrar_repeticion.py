"""Distribuciones de las medidas de repetición (`analisis_repeticion.py`) en los maestros del corpus, por carácter.

    python -I herramientas/calibrar_repeticion.py [--rehacer] [--procesos 6] [--md <fichero>]

Mide cada maestro de `repertorio/corpus.toml` con melodía acompañada (sin la cuerda sola, como
`calibrar_caracter.py`) con la misma función que usa el analizador (`analisis_repeticion.medir`):
- la melodía y el bajo, los de la ficha (`melodia`, `bajo`); el pulso, el de la ficha (`pulso`);
- el carácter, por el tempo de referencia (`tempo_negra`): rápido con ♩ ≥ 100 (`analisis_global.caracter`), como en
  `calibrar_caracter.py`.
Grupos: **lento**, **rapido** y **lirico** (de los lentos, los románticos —Dvořák, Schumann, Mendelssohn, Grieg,
Chaikovski, Chopin, Brahms, Field, Schubert— y los op. 13/2 y op. 79/2 de Beethoven, sin variaciones, marchas ni
danzas húngaras: lo más cercano a nuestros nocturnos y romanzas).

Escribe:
- `repertorio/perfiles/repeticion-maestros.json`: por grupo, los valores ordenados de cada medida (de ahí salen los
  percentiles del informe) y el reparto de las configuraciones de los regresos y las repeticiones;
- `salida/_calibracion-repeticion.json`: la caché con las medidas de cada pieza (también las nuestras de `NUESTRAS`);
- con `--md`, las tablas (`docs/investigacion/calibracion-repeticion.md` las recoge).
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
import tomllib
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import analisis_repeticion as ar  # noqa: E402

CACHE = RAIZ / "salida" / "_calibracion-repeticion.json"
ROMANTICOS = ("Dvořák", "Schumann", "Mendelssohn", "Grieg", "Chaikovski", "Chopin", "Brahms", "Field", "Schubert")
NO_LIRICOS = ("variaciones", "marcha", "danza-hungara")

# Nuestras obras, para las tablas del informe de calibración (no entran en las distribuciones).
NUESTRAS = {
    **{f"{m}-{e}": (f"examen/obras/{m}/{e}/{e}.ly", ["cello" if e == "lento-chelo" else "violin"],
                    "4." if e == "lento-chelo" else "4")
       for m in ("m24", "m27", "m29", "m30", "m31") for e in ("lento-chelo", "lento-violin")},
    "nocturno-v1": ("obras/2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas.ly", ["cello"], "4."),
    "nocturno-v2": ("obras/2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas-v2.ly", ["cello"], "4."),
    "vals-v4": ("obras/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.ly", ["violin"], "4"),
    "rondo": ("obras/2026-12-14-rondo-brillante/rondo-brillante.ly", ["violin"], "4"),
    "tarantela": ("obras/2026-12-14-tarantela-en-mi/tarantela-en-mi.ly", ["violin"], "4."),
    "humoresque": ("obras/2026-12-14-humoresque-en-fa/humoresque-en-fa.ly", ["cello"], "4"),
}


def lirico(p: dict) -> bool:
    if p.get("tipo") in NO_LIRICOS:
        return False
    return any(x in p.get("compositor", "") for x in ROMANTICOS) or p["id"] in ("beethoven-op13-2", "beethoven-op79-2")


def negras_por_minuto(eventos, tempo_negra: float | None) -> float | None:
    """Las negras por minuto de la pieza con el tempo de referencia, como `calibrar_caracter.medir_pieza`
    (la duración = el final de la última nota a ese tempo)."""
    if not tempo_negra:
        return None
    largo, fin = {}, 0.0
    for e in eventos:
        largo.setdefault(e.compas, e.long_compas)
        if e.tipo == "nota" and not e.gracia:
            fin = max(fin, e.t + float(e.valores[4]))
    return float(tempo_negra) * sum(largo.values()) / max(fin, 1e-6)


def medir_pieza(t: tuple) -> dict:
    pid, ly, mel, bajo, pulso, tempo_negra, grupo, extra = t
    from herramientas import perfil_estilo as pe
    from herramientas.analisis_global import caracter
    try:
        ev = pe._eventos(RAIZ / ly)
        m = ar.medir(ev, mel, bajo, pe.unidad_pulso(pulso))
    except BaseException as e:  # noqa: BLE001
        return {"id": pid, "error": f"{type(e).__name__}: {e}"}
    negras = negras_por_minuto(ev, tempo_negra)
    if negras is None:
        from herramientas import analizar as az
        fin = max((e.t + float(e.valores[4]) for e in ev if e.tipo == "nota" and not e.gracia), default=0.0)
        largo = {}
        for e in ev:
            largo.setdefault(e.compas, e.long_compas)
        negras = 4 * sum(largo.values()) / max(1e-6, az.calcular_duracion(ev, fin) / 60)
    return {"id": pid, "grupo": grupo, "car": caracter(negras), "negras": round(negras, 1), **extra,
            "compases": m["compases"], "tema_inicio": m["tema_inicio"], "medidas": ar.planas(m),
            "config": ar.configuraciones(m),
            "regresos": [{k: r[k] for k in ("c", "de", "L", "mel_lit", "bajo_pulso", "armonia", "textura", "registro",
                                             "config", "copia_total")} for r in m["regresos"]],
            "tema": [{k: r[k] for k in ("c", "distancia", "mel_lit", "lit_1a_mitad", "lit_2a_mitad", "dif_mel",
                                         "bajo_pulso", "textura", "config")} for r in m["tema"]]}


def tareas() -> list[tuple]:
    res = []
    for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]:
        if p.get("melodia") and p.get("bajo") and set(p["melodia"]) & set(p["bajo"]):
            continue                                   # la cuerda sola: no hay melodía acompañada
        res.append((p["id"], p["ly"], p["melodia"], p.get("bajo", ["piano-izq"]), p.get("pulso", "4"),
                    p.get("tempo_negra"), "maestro", {"lirico": lirico(p), "tipo": p.get("tipo"),
                                                       "compositor": p.get("compositor")}))
    for pid, (ly, mel, pulso) in NUESTRAS.items():
        if (RAIZ / ly).exists():
            res.append((pid, ly, mel, ["piano-izq"], pulso, None, "nuestra", {}))   # carácter: el de sus tempos
    return res


def medir_todo(procesos: int) -> list[dict]:
    res = []
    ts = tareas()
    with ProcessPoolExecutor(max_workers=procesos) as ex:
        for r in ex.map(medir_pieza, ts):
            if "error" in r:
                print("ERROR", r["id"], r["error"], file=sys.stderr)
                continue
            res.append(r)
            print(r["id"], r["car"], flush=True)
    return res


# --------------------------------------------------------------------------- distribuciones

def grupos(d: list[dict]) -> dict[str, list[dict]]:
    mae = [r for r in d if r["grupo"] == "maestro"]
    return {"lento": [r for r in mae if r["car"] == "lento"], "rapido": [r for r in mae if r["car"] == "rapido"],
            "lirico": [r for r in mae if r["car"] == "lento" and r.get("lirico")]}


def reparto(rs: list[dict], clave: str) -> dict:
    cs = [c for r in rs for c in r["config"][clave]]
    cuenta = Counter(cs)
    return {"n": len(cs), **{k: round(cuenta[k] / len(cs), 4) for k in ar.CONFIGURACIONES}} if cs else {"n": 0}


def distribuciones(d: list[dict]) -> dict:
    claves = sorted({k for r in d for k in r["medidas"]})
    out = {"fuente": "herramientas/calibrar_repeticion.py (corpus.toml, maestros con melodía acompañada)",
           "fecha": datetime.date.today().isoformat(), "grupos": {}}
    for g, rs in grupos(d).items():
        out["grupos"][g] = {
            "n": len(rs), "ids": sorted(r["id"] for r in rs),
            "medidas": {k: sorted(round(r["medidas"][k], 4) for r in rs if r["medidas"].get(k) is not None)
                        for k in claves},
            "config": {k: reparto(rs, k) for k in ("tema", "regresos", "repeticiones")}}
    return out


# --------------------------------------------------------------------------- tablas

def _f(x, esc):
    return ar._fmt_ref(x, esc)


def tablas(d: list[dict]) -> list[str]:
    G = grupos(d)
    nuestras = {r["id"]: r for r in d if r["grupo"] == "nuestra"}
    out = []
    for car, nombre, ids in (
            ("lento", "Maestros lentos", [f"{m}-lento-{e}" for e in ("chelo", "violin")
                                          for m in ("m24", "m27", "m29", "m30", "m31")] + ["nocturno-v1", "nocturno-v2"]),
            ("rapido", "Maestros rápidos", ["vals-v4", "rondo", "tarantela", "humoresque"])):
        ids = [i for i in ids if i in nuestras]
        ref = G[car]
        extra = [("Líricos", G["lirico"])] if car == "lento" else []
        cortos = [i.replace("-lento-chelo", " vc").replace("-lento-violin", " vn") for i in ids]
        out += ["", f"### {nombre} (n = {len(ref)})", "",
                f"| Medida | {nombre} P10 · P50 · P90 | " + "".join(f"{n} P50 | " for n, _ in extra)
                + " | ".join(cortos) + " |",
                "|---|---|" + "---:|" * len(extra) + "---|" * len(ids)]
        for k, texto, esc in ar.MEDIDAS:
            xs = [r["medidas"].get(k) for r in ref]
            celdas = [texto.replace(" ({f2})", "").replace("**", ""),
                      " · ".join(_f(ar.cuantil(xs, q), esc) for q in (.1, .5, .9))]
            celdas += [_f(ar.cuantil([r["medidas"].get(k) for r in g], .5), esc) for _, g in extra]
            for i in ids:
                v = nuestras[i]["medidas"].get(k)
                p = ar.percentil_de(xs, v)
                celdas.append(f"{_f(v, esc)} (P{p:.0f})" if p is not None else "—")
            out.append("| " + " | ".join(celdas) + " |")
        out += ["", f"Piezas con regreso del tema medible (8 c. desde la cabeza): "
                f"{sum(1 for r in ref if r['medidas'].get('tema_n'))} de {len(ref)}; con 2.ª frase de 8 c.: "
                f"{sum(1 for r in ref if r['medidas'].get('frase2_lit') is not None)}."]
    out += ["", "### Configuración de los regresos y las repeticiones (sin las copias con signo)", "",
            "| Grupo | Tramos | n | " + " | ".join(ar.CONFIGURACIONES.values()) + " |",
            "|---|---|---:|" + "---:|" * len(ar.CONFIGURACIONES)]
    nuestras_lentas = [r for r in nuestras.values() if r["id"] not in ("vals-v4", "rondo", "tarantela", "humoresque")]
    for gnom, rs in (("Maestros lentos", G["lento"]), ("Líricos", G["lirico"]), ("Maestros rápidos", G["rapido"]),
                     ("Nuestras lentas", nuestras_lentas)):
        for clave, tnom in (("tema", "regresos del tema (8 c.)"), ("regresos", "tramos que vuelven"),
                            ("repeticiones", "repeticiones inmediatas")):
            rp = reparto(rs, clave)
            if not rp["n"]:
                continue
            out.append(f"| {gnom} | {tnom} | {rp['n']} | "
                       + " | ".join(f"{100 * rp[k]:.0f} %" for k in ar.CONFIGURACIONES) + " |")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rehacer", action="store_true", help="volver a medir (si no, usa la caché)")
    ap.add_argument("--procesos", type=int, default=6)
    ap.add_argument("--md", type=Path, help="escribir también las tablas en este fichero")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if args.rehacer or not CACHE.exists():
        d = medir_todo(args.procesos)
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")
    else:
        d = json.loads(CACHE.read_text(encoding="utf-8"))
    dist = distribuciones(d)
    ar.DISTRIBUCIONES.parent.mkdir(parents=True, exist_ok=True)
    ar.DISTRIBUCIONES.write_text(json.dumps(dist, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    lineas = tablas(d)
    print("\n".join(lineas))
    if args.md:
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

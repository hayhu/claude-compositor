"""Evaluador de banda: dónde cae una partitura entre el compositor menor, el maestro y el pastiche de LLM.

    python herramientas/evaluador.py obras/<fecha>-<slug>/<slug>.ly --plan obras/<fecha>-<slug>/plan.toml
    python herramientas/evaluador.py <ly> --tonalidad "re mayor" [--pulso 4.] [--melodia violin]
    python herramientas/evaluador.py <A.ly> --frente-a <B.ly> --plan <plan.toml>     # elegir entre versiones
    ... --json
    ... --salida salida/<slug>/evaluador.txt     # además de imprimirlo, guarda el informe en un fichero

El estudio está en docs/investigacion/evaluador-banda.md. El maestro no está en un extremo, sino en una
banda: el compositor menor repite más, deja el bajo quieto y gira en I–IV–V; el pastiche de LLM lo varía todo,
salta, arpegia y hace caminar el bajo. El modelo (multinomial de tres clases por familia de rasgos, entrenado
con 327 piezas en 5 pliegues por compositor, con una guardia de sobrerrepetición) da, por tramos de 16–32
compases:
- por familia (superficie, bajo, capas, forma): z (0 = maestro típico; negativo = fuera de la banda) y el
  lado hacia el que se sale (menor o LLM);
- por ajuste (melodía = superficie + bajo + forma; textura = bajo + capas; todas): la suma de z y la clase;
- los rasgos fuera de P10–P90 de los maestros, por qué lado y hacia qué grupo, con los compases del tramo.

Para qué sirve y para qué no (prueba apartada, sin escucha):
- frente al pastiche de LLM es fiable: 20/20 pares, AUC 0,96 (melodía) y 0,93 (textura);
- frente al compositor menor es débil: 5/10 pares emparejados, AUC 0,69; ahí decide mejor el juez J2
  (71 % sin reconocimiento) o, si se quiere una cifra, el ajuste textura (7/10 pares, AUC 0,82);
- tres clases (exactitud equilibrada): textura 0,89, melodía 0,70.
Límites conocidos (Goodhart y lesiones): quitar la complementariedad entre capas (L4) le SUBE la nota; doblar
cada compás baja poco a un pastiche; no ve una cima mal ganada (contrafáctico E2). Pone por debajo de la
banda casi todas nuestras obras (salvo el Arioso), con el bajo y las capas del lado del LLM, aunque el usuario
las oye distinto. **Es un diagnóstico, no un objetivo**: no se compone para subirle la nota.
Tramos v3 (15-12-2026, `docs/investigacion/panel-jueces.md`): solapados a medio tramo, con uno final, y 1,5 notas
de melodía por compás como mínimo (la v2 dejaba fuera el resto de la obra y las secciones de notas largas: en el
Vals v4 medía 32 de 100 compases; ahora 88). `--tramos-v2` reproduce los de antes. En `--frente-a` da también el
Δ por tramo común y el Δ local (media de los tramos que cambian). Banco FLIP/STAY en tres obras: STAY perfecto;
**no lo uses para decidir entre versiones que difieren en el clímax, en los regresos o en el bajo** (sube al
aplanar la cima y al hacer literales los regresos, por la familia forma, `cima_compases`; y al clavar el bajo de
una obra rápida, cuyo bajo ya estaba del lado del LLM); tampoco para el acompañamiento arpegiado de una obra
entera (la mediana lo diluye).
Depende del código del estudio (docs/investigacion/evaluador-banda/) y del modelo congelado en
repertorio/perfiles/evaluador-banda-modelo.json. No está conectado a analizar.py.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ESTUDIO = RAIZ / "docs" / "investigacion" / "evaluador-banda"
for p in (RAIZ, ESTUDIO):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

SOLISTAS = ["violin", "cello", "viola"]
FAMILIAS = ["superficie", "bajo", "capas", "forma"]
LADO = {"menor": "hacia el menor (repite, quieto, llano)", "llm": "hacia el LLM (lo varía todo, se mueve)"}
_CACHE: dict = {}


def _modulos():
    if not _CACHE:
        import banda as B  # noqa: E402  (docs/investigacion/evaluador-banda)
        import medir as M  # noqa: E402
        mod, ltm = B.cargar()
        _CACHE.update(B=B, M=M, mod=mod, ltm=ltm)
    return _CACHE["B"], _CACHE["M"], _CACHE["mod"], _CACHE["ltm"]


MIN_NOTAS = 1.5        # notas de melodía por compás para medir un tramo (v2: 2)
VERSION_TRAMOS = "v3"   # v2: tramos seguidos de n compases, sin el resto; v3: solapados a medio tramo y el final


def ventanas(q, Q, slug: str, solapar: bool = True) -> list[tuple]:
    """Tramos de n compases (16 en 4/4, 3/4 y 6/8; 24 en 2/4) en la obra plegada, desde el primer compás con
    melodía. v2 (`solapar=False`): seguidos y sin el resto (`medir.ventanas_obra`). v3: cada medio tramo y uno más
    que acaba en el último compás, para que toda la obra cuente. Mismo filtro de dominio que en el entrenamiento
    (la melodía suena en el 70 % de los compases y hay ≥ 2 de armonía por compás). La melodía pide ≥ 1,5 notas
    por compás (la v2 pedía 2, el P3 de los maestros en 3/4, y dejaba fuera la sección B y el clímax del Vals);
    entre 1,5 y 2 el tramo está en el borde del dominio y se marca (`borde`). Con menos, queda fuera y se informa
    como no medido."""
    B, M, _, _ = _modulos()
    if not solapar:
        return M.ventanas_obra(q, Q, slug)
    n = max(16, M.S.compases_fragmento(q.L))
    cs = q.compases
    i0 = cs.index(M.S.primer_compas_con_melodia(q))
    inicios = list(range(i0, len(cs) - n + 1, n // 2))
    if inicios and inicios[-1] != len(cs) - n:
        inicios.append(len(cs) - n)
    res = []
    for i in inicios:
        a, b = cs[i], cs[i + n - 1]
        fs = q.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0))
        con_mel = len({fs.compas_de(x.t) for x in fs.mel})
        if con_mel >= 0.7 * n and len(fs.mel) >= MIN_NOTAS * n and len(fs.armonia) >= 2 * n:
            res.append((fs, Q.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0)), (a, b)))
    return res


def _carpeta(ly: Path) -> Path:
    """Caché del evaluador: dentro de la carpeta de salida de la partitura (`compilar.carpeta_salida`), que
    distingue obras con ficheros del mismo nombre. Antes era salida/<nombre>/evaluador y dos `tema-b.ly` de
    obras distintas compartían la caché (16-12-2026)."""
    from herramientas.compilar import carpeta_salida
    return carpeta_salida(ly) / "evaluador"


def tramos(ly: Path, ton: str, pulso: str, mel: list[str], bajo: list[str],
           solapar: bool = True) -> tuple[list[tuple], list[int]]:
    """(fragmento de superficie, fragmento de capas, (compás inicial, final)) de los tramos de la obra, y los
    compases quitados al plegar. Como en el entrenamiento, se pliegan antes las segundas vueltas literales
    inmediatas (≥ 4 compases): una repetición escrita no es sobrerrepetición. Si la obra plegada es más corta que
    un tramo, un solo fragmento hasta el cierre de frase (igual en v2 y v3)."""
    B, M, _, _ = _modulos()
    carpeta = _carpeta(ly)
    ps = M.S.cargar(ly, ton, pulso, mel, bajo, ly.stem, carpeta=carpeta)
    pk = M.K.cargar(ly, ton, pulso, mel, ly.stem, carpeta=carpeta)
    cs = M.bfs.plegar(ps)
    quitados = [c for c in ps.compases if c not in cs]
    q, Q = M.empalmar(ps, cs, ly.stem), M.empalmar(pk, cs, ly.stem)
    orig = dict(zip(q.compases, cs))           # compás del pliegue → compás de la partitura
    vs = [(fs, fk, (orig[a], orig[b])) for fs, fk, (a, b) in ventanas(q, Q, ly.stem, solapar)]
    if not vs:
        fs, fk, o = M.fragmentos(ps, pk, ly.stem)
        vs = [(fs, fk, (o[0], o[-1]))]
    return vs, quitados


def evaluar(ly: Path, ton: str, pulso: str = "4", mel: list[str] | None = None,
            bajo: list[str] | None = None, n_rasgos: int = 4, solapar: bool = True) -> dict:
    B, M, mod, ltm = _modulos()
    vs, quitados = tramos(ly, ton, pulso, mel or SOLISTAS, bajo or ["piano-izq"], solapar)
    res = {"ly": str(ly), "plegados": quitados, "tramos": [], "version_tramos": VERSION_TRAMOS if solapar else "v2"}
    for fs, fk, (a, b) in vs:
        r = M.rasgos(fs, fk, ltm)
        if not r:
            continue
        sc = B.puntuar(r, mod)
        t = {"compases": [a, b], "familias": {}, "ajustes": {},
             "borde": len(fs.mel) < 2 * (b - a + 1 - sum(1 for c in quitados if a <= c <= b))}
        for fam, v in sc["familias"].items():
            t["familias"][fam] = {"z": round(v["z"], 2), "lado": v["lado"],
                                  "fuera": [{**x, "valor": round(x["valor"], 3), "distancia": round(x["distancia"], 2),
                                             "banda": [round(y, 3) for y in x["banda"]]}
                                            for x in B.fuera_de_banda(r, mod, fam)[:n_rasgos]]}
        for aj, v in sc["ajustes"].items():
            t["ajustes"][aj] = {"z": round(v["z"], 2), "clase": v["clase"]}
        res["tramos"].append(t)
    if not res["tramos"]:
        raise SystemExit("sin tramos medibles (¿falta la melodía en los pentagramas indicados?)")
    res["resumen"] = {
        "familias": {f: round(statistics.median(t["familias"][f]["z"] for t in res["tramos"]), 2) for f in FAMILIAS},
        "ajustes": {aj: round(statistics.median(t["ajustes"][aj]["z"] for t in res["tramos"]), 2)
                    for aj in res["tramos"][0]["ajustes"]},
        "lado": {f: max(("menor", "llm"), key=lambda s: sum(t["familias"][f]["lado"] == s for t in res["tramos"]))
                 for f in FAMILIAS},
        "clases": {c: sum(t["ajustes"]["todas"]["clase"] == c for t in res["tramos"]) for c in B.CLASES}}
    medidos = {c for t in res["tramos"] for c in range(t["compases"][0], t["compases"][1] + 1)}
    todos = _compases_obra(ly)
    res["cobertura"] = {"medidos": len(medidos & set(todos)), "total": len(todos),
                        "no_medidos": _rangos(sorted(set(todos) - medidos - set(quitados))),
                        "plegados": _rangos(sorted(quitados))}
    return res


def _compases_obra(ly: Path) -> list[int]:
    _, M, _, _ = _modulos()
    try:
        ev = json.loads((_carpeta(ly) / f"{ly.stem}.eventos.json").read_text(encoding="utf-8"))
        return sorted({e["compas"] for e in (ev["eventos"] if isinstance(ev, dict) else ev)})
    except (OSError, ValueError, KeyError, TypeError):
        import re
        return sorted({int(m) for m in re.findall(r"% c\. (\d+)", ly.read_text(encoding="utf-8"))})


def _rangos(cs: list[int]) -> list[str]:
    out, i = [], 0
    while i < len(cs):
        j = i
        while j + 1 < len(cs) and cs[j + 1] == cs[j] + 1:
            j += 1
        out.append(f"{cs[i]}–{cs[j]}" if j > i else str(cs[i]))
        i = j + 1
    return out


def comparar(ra: dict, rb: dict) -> dict:
    """A frente a B: diferencia de la mediana de z por familia y por ajuste (positiva: A más dentro de la banda)."""
    d = {"familias": {f: round(ra["resumen"]["familias"][f] - rb["resumen"]["familias"][f], 2) for f in FAMILIAS},
         "ajustes": {aj: round(ra["resumen"]["ajustes"][aj] - rb["resumen"]["ajustes"][aj], 2)
                     for aj in ra["resumen"]["ajustes"]}}
    za = {tuple(t["compases"]): t["ajustes"]["todas"]["z"] for t in ra["tramos"]}
    zb = {tuple(t["compases"]): t["ajustes"]["todas"]["z"] for t in rb["tramos"]}
    d["por_tramo"] = [{"compases": list(k), "dz": round(za[k] - zb[k], 2)} for k in sorted(za) if k in zb]
    d["solo_en_A"] = [list(k) for k in sorted(za) if k not in zb]
    d["solo_en_B"] = [list(k) for k in sorted(zb) if k not in za]
    cambian = [x["dz"] for x in d["por_tramo"] if abs(x["dz"]) >= 0.05]
    d["dz_local"] = round(sum(cambian) / len(cambian), 2) if cambian else 0.0   # media de los tramos que cambian
    dz = d["ajustes"]["todas"]
    d["mejor"] = "A" if dz > 0 else "B"
    d["firmeza"] = "clara" if abs(dz) >= 2 else ("leve" if abs(dz) >= 0.75 else "empate en la práctica")
    return d


# --------------------------------------------------------------------------- texto

def texto(res: dict) -> str:
    s = res["resumen"]
    ls = [f"Evaluador de banda: {Path(res['ly']).name}  ({len(res['tramos'])} tramos)",
          f"  todas  z = {s['ajustes']['todas']:+.2f}   melodía {s['ajustes']['melodia']:+.2f}   "
          f"textura {s['ajustes']['textura']:+.2f}   (0 = maestro típico; P10–P90 de los maestros de la prueba: −2,9 a +3,0; mediana del menor −1,4)",
          "  clase por tramo: " + ", ".join(f"{c} {n}" for c, n in s["clases"].items()),
          f"  plegados (segundas vueltas literales, fuera de la medida): {len(res['plegados'])} compases",
          f"  cobertura: {res['cobertura']['medidos']}/{res['cobertura']['total']} compases medidos"
          + (f"; sin medir (melodía de notas muy largas o ausente): c. {', '.join(res['cobertura']['no_medidos'])}"
             if res['cobertura']['no_medidos'] else ""),
          "  por familia (mediana de los tramos):"]
    for f in FAMILIAS:
        ls.append(f"    {f:11} z {s['familias'][f]:+.2f}   {LADO[s['lado'][f]] if s['familias'][f] < -0.5 else 'en banda'}")
    for t in res["tramos"]:
        a, b = t["compases"]
        ls.append(f"\n  c. {a}–{b}: todas {t['ajustes']['todas']['z']:+.2f} ({t['ajustes']['todas']['clase']})")
        for f in FAMILIAS:
            v = t["familias"][f]
            ls.append(f"    {f:11} z {v['z']:+.2f}  lado {v['lado']}")
            for x in v["fuera"]:
                hacia = f", hacia el {x['hacia']}" if "hacia" in x else ""
                ls.append(f"      · {x['rasgo']} = {x['valor']:.3g}, {x['lado']} de la banda de los maestros "
                          f"[{x['banda'][0]:.3g} – {x['banda'][2]:.3g}]{hacia}")
    ls.append("\n  Diagnóstico, no objetivo: frente al LLM es fiable; frente al compositor menor, débil (ver el docstring).")
    return "\n".join(ls)


def texto_comparar(ra: dict, rb: dict, d: dict) -> str:
    ls = [f"A = {Path(ra['ly']).name}   B = {Path(rb['ly']).name}",
          f"  todas: A {ra['resumen']['ajustes']['todas']:+.2f}  B {rb['resumen']['ajustes']['todas']:+.2f}  "
          f"Δ {d['ajustes']['todas']:+.2f}  →  {d['mejor']} ({d['firmeza']})"]
    for aj in ("melodia", "textura"):
        ls.append(f"  {aj:8} Δ {d['ajustes'][aj]:+.2f}")
    for f in FAMILIAS:
        ls.append(f"  {f:11} Δ {d['familias'][f]:+.2f}   (A {ra['resumen']['familias'][f]:+.2f}, "
                  f"B {rb['resumen']['familias'][f]:+.2f})")
    if d.get("por_tramo"):
        mx = max(d["por_tramo"], key=lambda x: abs(x["dz"]))
        ls.append(f"  tramo que más cambia: c. {mx['compases'][0]}–{mx['compases'][1]} (Δ {mx['dz']:+.2f}); "
                  f"tramos comunes {len(d['por_tramo'])}, solo en A {len(d['solo_en_A'])}, solo en B {len(d['solo_en_B'])}")
    ls.append("  Si las dos versiones difieren en sencillez (repetir, bajo quieto) más que en «sucesos», el modelo "
              "acierta la mitad de las veces: que lo decida el juez J2.")
    return "\n".join(ls)


def _args_obra(a, ap):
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
    return ton, pulso or "4", mel, baj


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ly", type=Path)
    ap.add_argument("--plan", type=Path)
    ap.add_argument("--tonalidad")
    ap.add_argument("--pulso")
    ap.add_argument("--melodia")
    ap.add_argument("--bajo")
    ap.add_argument("--frente-a", type=Path, dest="frente_a", help="otra versión (B), con el mismo plan")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--tramos-v2", action="store_true", dest="v2",
                    help="tramos de la v2 (seguidos, sin el resto), para comparar con medidas anteriores")
    ap.add_argument("--salida", type=Path, help="guarda también el informe (texto o JSON) en este fichero")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    ton, pulso, mel, baj = _args_obra(a, ap)
    ra = evaluar(a.ly.resolve(), ton, pulso, mel, baj, solapar=not a.v2)
    if a.frente_a:
        rb = evaluar(a.frente_a.resolve(), ton, pulso, mel, baj, solapar=not a.v2)
        d = comparar(ra, rb)
        informe = (json.dumps({"A": ra, "B": rb, "comparacion": d}, ensure_ascii=False, indent=1) if a.json
                   else texto_comparar(ra, rb, d))
    else:
        informe = json.dumps(ra, ensure_ascii=False, indent=1) if a.json else texto(ra)
    print(informe)
    if a.salida:
        a.salida.parent.mkdir(parents=True, exist_ok=True)
        a.salida.write_text(informe + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

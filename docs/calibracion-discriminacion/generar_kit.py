"""Banco de discriminación por pares, a ciegas (ver README.md de esta carpeta).

    python docs/calibracion-discriminacion/generar_kit.py [--solo-fuentes]

Para cada fuente (obra maestra, obra menor real, obra nuestra, versión anterior de una obra
nuestra o versión «sin alma») saca la partitura por compases con `herramientas/degradar.py` y,
para cada par, escribe `kit/<código>/A.md` y `B.md` en el formato de `partitura_texto.py`, sin
título, sin plan, con los pentagramas renombrados y los compases desde 1. La posición A/B se
sortea; la clave va en `clave.b64` (JSON en base64, como en los kits anteriores).

Las obras nuestras se transportan una 2.ª mayor arriba (CLAUDE.md nombra sus tonalidades).
Las versiones antiguas salen de `git show` o de las copias de `obras/`, y se compilan en una
carpeta temporal: no toca `obras/` ni `repertorio/`.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import random
import shutil
import string
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from herramientas import degradar as D  # noqa: E402
from herramientas.compilar import compilar  # noqa: E402

AQUI = Path(__file__).resolve().parent
KIT = AQUI / "kit"
SCRATCH_CSARDAS = Path(os.environ.get("CSARDAS_V2_BAK", "csardas-v2.bak"))  # copia local de la v2 de la csárdás (no versionada)
UPDOWN = {"up": "Piano (m.d.)", "down": "Piano (m.i.)"}
NUESTRA = (1, 2)              # transporte de las obras nuestras: una 2.ª mayor arriba

O = "obras/"
FUENTES: dict[str, dict] = {
    # --- obras maestras
    "sicilienne": dict(ly="repertorio/sicilienne-faure.ly", obra="Fauré, Sicilienne op. 78 (entera)"),
    "sicilienne-25": dict(ly="repertorio/sicilienne-faure.ly", compases=(1, 25),
                          obra="Fauré, Sicilienne op. 78, c. 1–25"),
    "dvorak1": dict(ly="repertorio/corpus/dvorak-op75-1.ly", etiquetas=UPDOWN, tempo=92, quitar=[(53, 72)],
                    obra="Dvořák, op. 75 n.º 1 (sin la repetición de c. 33–52)"),
    "dvorak1-32": dict(ly="repertorio/corpus/dvorak-op75-1.ly", etiquetas=UPDOWN, tempo=92, compases=(1, 32),
                       obra="Dvořák, op. 75 n.º 1, c. 1–32"),
    "dvorak4": dict(ly="repertorio/escucha/dvorak-op75-4.ly", etiquetas=UPDOWN, tempo=75,
                    obra="Dvořák, op. 75 n.º 4, Larghetto (entera)"),
    "op69": dict(ly="repertorio/corpus/beethoven-op69-scherzo.ly",
                 obra="Beethoven, op. 69, Scherzo – Trio – Scherzo"),
    "kreutzer": dict(ly="repertorio/corpus/beethoven-kreutzer-presto.ly",
                     obra="Beethoven, op. 47 «Kreutzer», Presto (exposición)"),
    "vivaldi356": dict(ly="repertorio/largo-vivaldi-nachez.ly", obra="Vivaldi, RV 356, Largo, arr. Nachéz"),
    "arioso": dict(ly="repertorio/arioso-bach-franko.ly", obra="Bach, Arioso BWV 156, arr. Franko"),
    # --- obras menores reales
    "rieding1": dict(ly="docs/calibracion-discriminacion/fuentes/rieding-op35-1.ly",
                     obra="Rieding, op. 35, I. Allegro moderato"),
    "rieding2": dict(ly="docs/calibracion-discriminacion/fuentes/rieding-op35-2.ly",
                     obra="Rieding, op. 35, II. Andante"),
    "rieding3": dict(ly="repertorio/corpus/rieding-op35-allegro.ly", obra="Rieding, op. 35, III. Allegro moderato"),
    # --- versiones «competente pero sin alma» (mismo plan armónico, forma y carácter)
    "sa1": dict(copia="docs/calibracion-discriminacion/sin-alma/SA1/SA1.ly", obra="SA1 (sin alma del Arioso)"),
    "sa2": dict(copia="docs/calibracion-discriminacion/sin-alma/SA2/SA2.ly", obra="SA2 (sin alma de la Sicilienne, c. 1–25)"),
    "sa3": dict(copia="docs/calibracion-discriminacion/sin-alma/SA3/SA3.ly", obra="SA3 (sin alma de Dvořák op. 75/1, c. 1–32)"),
    # --- obras nuestras (finales)
    "tarantela": dict(copia=O + "2026-12-14-tarantela-en-mi/tarantela-en-mi.ly", nuestra=True, obra="Tarantela en mi menor"),
    "humoresque": dict(copia=O + "2026-12-14-humoresque-en-fa/humoresque-en-fa.ly", nuestra=True, obra="Humoresque en fa"),
    "rondo": dict(git="444af0b:obras/2026-12-14-rondo-brillante/rondo-brillante.ly", nuestra=True, obra="Rondó brillante (final)"),
    "csardas": dict(git="e7684ac:obras/2026-12-14-csardas/csardas.ly", nuestra=True, obra="Csárdás v1 (final, e7684ac)"),
    "envela": dict(copia=O + "2026-12-13-romanza-en-vela/romanza-en-vela.ly", nuestra=True, obra="Romanza «En vela»"),
    "primeraluz": dict(copia=O + "2026-12-13-intermezzo-primera-luz/intermezzo-primera-luz.ly", nuestra=True,
                       obra="Intermezzo «Primera luz»"),
    "caminoalto": dict(copia=O + "2026-12-13-lamento-camino-alto/lamento-camino-alto.ly", nuestra=True,
                       obra="Lamento «El camino alto»"),
    "lb01": dict(copia="linea-base/lb01-elegia-cello-piano.ly", nuestra=True, obra="lb01, Elegía (línea base)"),
    "lb02": dict(copia="linea-base/lb02-cancion-violin-piano.ly", nuestra=True, obra="lb02, Canción (línea base)"),
    # --- versiones anteriores de obras nuestras
    "largo-v1": dict(copia=O + "2026-12-13-largo-en-do/largo-en-do-v1.ly", nuestra=True, obra="Largo en do v1"),
    "largo-v31": dict(copia=O + "2026-12-13-largo-en-do/largo-en-do-v3-1.ly", nuestra=True, obra="Largo en do v3.1"),
    "largo-v4": dict(copia=O + "2026-12-13-largo-en-do/largo-en-do-v4.ly", nuestra=True, obra="Largo en do v4"),
    "largo-v5": dict(copia=O + "2026-12-13-largo-en-do/largo-en-do-v5.ly", nuestra=True, obra="Largo en do v5"),
    "largo-v6": dict(copia=O + "2026-12-13-largo-en-do/largo-en-do.ly", nuestra=True, obra="Largo en do v6 (final)"),
    "romanza-v1": dict(copia=O + "2026-12-13-romanza-en-sol/romanza-en-sol-v1.ly", nuestra=True, obra="Romanza en sol v1"),
    "romanza-v4": dict(copia=O + "2026-12-13-romanza-en-sol/romanza-en-sol-v4.ly", nuestra=True, obra="Romanza en sol v4"),
    "romanza-v7": dict(copia=O + "2026-12-13-romanza-en-sol/romanza-en-sol-v7.ly", nuestra=True, obra="Romanza en sol v7"),
    "romanza-v9": dict(copia=O + "2026-12-13-romanza-en-sol/romanza-en-sol-v9.ly", nuestra=True, obra="Romanza en sol v9"),
    "romanza-v10": dict(copia=O + "2026-12-13-romanza-en-sol/romanza-en-sol.ly", nuestra=True, obra="Romanza en sol v10 (final)"),
    "arioso-v1": dict(copia=O + "2026-12-13-arioso-en-re/arioso-en-re-v1.ly", nuestra=True, obra="Arioso en re v1"),
    "arioso-fin": dict(copia=O + "2026-12-13-arioso-en-re/arioso-en-re.ly", nuestra=True, obra="Arioso en re v3.2 (final)"),
    "rondo-v1": dict(copia=O + "2026-12-14-rondo-brillante/rondo-brillante-v1.ly", nuestra=True, obra="Rondó brillante v1 (ronda 1)"),
    "csardas-v2bak": dict(archivo=str(SCRATCH_CSARDAS), nuestra=True, obra="Csárdás, versión anterior a la ronda 2"),
}

SIC = {"A1": (1, 17), "B": (18, 25), "C": (26, 32), "A2": (33, 41), "D": (42, 61), "C2": (62, 68),
       "A3": (69, 77), "coda": (78, 86)}
DVO = {"A1": (1, 16), "A2": (17, 32), "B": (33, 44), "A3": (45, 52), "coda": (53, 60)}
OP69 = {"S1": (1, 105), "T": (106, 196), "S2": (197, 305)}

# Cada par: «mejor» es la pieza que debería preferir un buen juez (o el usuario, en los veredictos).
PARES = [
    # Lesiones: original frente a su versión dañada.
    dict(id="L-sin-retorno-sic", tipo="lesion", base="sicilienne", deg="sin-retorno",
         op=dict(secciones=SIC, retorno="A3", sustituto="D"), nota="la vuelta final del tema (A3), sustituida por el principio de D"),
    dict(id="L-sin-retorno-op69", tipo="lesion", base="op69", deg="sin-retorno",
         op=dict(secciones=OP69, retorno="S2"), nota="sin el da capo del Scherzo: acaba en el Trío"),
    dict(id="L-orden-dvo", tipo="lesion", base="dvorak1", deg="orden-roto",
         op=dict(secciones=DVO, intercambiar=["A1", "B"]), nota="B (la cima y el color bemol) abre la pieza; A1 pasa al centro"),
    dict(id="L-sin-cima-dvo", tipo="lesion", base="dvorak1", deg="sin-cima", op={},
         nota="la culminante y su entorno (c. −1…+3), una 8.ª abajo; f → mf y sin < en ±6 c."),
    dict(id="L-sin-cima-op69", tipo="lesion", base="op69", deg="sin-cima", op={},
         nota="la culminante (en el Scherzo y en su da capo) y su entorno, una 8.ª abajo; f → mf y sin < en ±6 c."),
    dict(id="L-tonal-op69", tipo="lesion", base="op69", deg="tonal-roto",
         op=dict(secciones=OP69, seccion="T"), nota="el Trío, un tritono arriba/abajo; el Scherzo vuelve sin preparación"),
    dict(id="L-tonal-sic", tipo="lesion", base="sicilienne", deg="tonal-roto",
         op=dict(secciones=SIC, seccion="D"), nota="la sección D, un tritono arriba/abajo"),
    dict(id="L-repeticion-dvo", tipo="lesion", base="dvorak1", deg="repeticion",
         op=dict(frase=(33, 40), veces=2), nota="c. 33–40 (frase de B), dos veces de más, literal"),
    dict(id="L-oompah-dvo", tipo="lesion", base="dvorak1", deg="oompah",
         op=dict(tramo=(17, 32), metro="4/4"), nota="el piano de A2 (c. 17–32), en bajo + acorde"),
    dict(id="L-oompah-sic", tipo="lesion", base="sicilienne", deg="oompah",
         op=dict(tramo=(1, 17), metro="6/8"), nota="el piano de A1 (c. 1–17), en bajo–acorde–acorde"),
    dict(id="L-local-dvo", tipo="lesion", base="dvorak1", deg="local", op=dict(fraccion=0.10, semilla=7),
         nota="control local: 10 % de las notas del violín, a un grado vecino"),
    dict(id="L-local-op69", tipo="lesion", base="op69", deg="local", op=dict(fraccion=0.10, semilla=7),
         nota="control local: 10 % de las notas del violonchelo, a un grado vecino"),
    # Sin alma: original frente a una versión nueva con el mismo plan, forma y carácter.
    dict(id="S-arioso", tipo="sin-alma", mejor="arioso", peor="sa1"),
    dict(id="S-sicilienne", tipo="sin-alma", mejor="sicilienne-25", peor="sa2"),
    dict(id="S-dvorak", tipo="sin-alma", mejor="dvorak1-32", peor="sa3"),
    # Obra maestra frente a obra nuestra del mismo carácter.
    dict(id="MN-kreutzer-tarantela", tipo="maestra-nuestra", mejor="kreutzer", peor="tarantela"),
    dict(id="MN-op69-humoresque", tipo="maestra-nuestra", mejor="op69", peor="humoresque"),
    dict(id="MN-dvorak-envela", tipo="maestra-nuestra", mejor="dvorak1", peor="envela"),
    dict(id="MN-sicilienne-primeraluz", tipo="maestra-nuestra", mejor="sicilienne", peor="primeraluz"),
    # Obra maestra frente a obra menor real; obra menor frente a obra nuestra.
    dict(id="MM-kreutzer-rieding3", tipo="maestra-menor", mejor="kreutzer", peor="rieding3"),
    dict(id="MM-dvorak4-rieding2", tipo="maestra-menor", mejor="dvorak4", peor="rieding2"),
    dict(id="MeN-rieding1-rondo", tipo="menor-nuestra", mejor=None, a="rieding1", b="rondo",
         nota="sin respuesta correcta: el crítico, a ciegas, dio 3,5 a Rieding III y 3,9 al Rondó"),
    # Revisiones: versión anterior frente a la revisada (la que el proceso aceptó).
    dict(id="R-largo-v4-v5", tipo="revision", mejor="largo-v5", peor="largo-v4",
         nota="falsificador: v4 100 % detectada → v5 40 %"),
    dict(id="R-largo-v1-v6", tipo="revision", mejor="largo-v6", peor="largo-v1", nota="primera frente a final"),
    dict(id="R-romanza-v1-v10", tipo="revision", mejor="romanza-v10", peor="romanza-v1", nota="primera frente a final"),
    dict(id="R-romanza-v9-v10", tipo="revision", mejor="romanza-v10", peor="romanza-v9",
         nota="v9 100 % detectada en el falsificador; se volvió a la v8 + extracto de la v7"),
    dict(id="R-romanza-v4-v7", tipo="revision", mejor="romanza-v7", peor="romanza-v4", nota="falsificador 80 % → 60 %"),
    dict(id="R-arioso-v1-fin", tipo="revision", mejor="arioso-fin", peor="arioso-v1",
         nota="v1: 6 de 6 jueces la detectaron; la final pasó por auténtica ante el usuario"),
    dict(id="R-rondo-v1-fin", tipo="revision", mejor="rondo", peor="rondo-v1", nota="crítica 3,5 → 3,6"),
    # Añadido tras anular R-rondo-v1-fin (rondo-brillante-v1.ly resultó ser una copia de la final).
    dict(id="R-largo-v31-v6", tipo="revision", mejor="largo-v6", peor="largo-v31",
         nota="el usuario oyó las dos: v3.1 «parecida en la forma», 3; v6 «quizá la que más me gusta», 3"),
    dict(id="R-csardas-v2-v1", tipo="revision", mejor="csardas", peor="csardas-v2bak", nota="crítica 3,6 → 3,75"),
    # Veredictos del usuario (escucha).
    dict(id="V-rondo-tarantela", tipo="veredicto", mejor="rondo", peor="tarantela", nota="«está mejor» (escucha directa)"),
    dict(id="V-tarantela-humoresque", tipo="veredicto", mejor="tarantela", peor="humoresque",
         nota="prefiere la Tarantela (escucha directa)"),
    dict(id="V-rondo-csardas", tipo="veredicto", mejor="rondo", peor="csardas",
         nota="el Rondó sigue por encima; la Csárdás perdió por tempo excesivo y lassú grave (sonido/tempo)"),
    dict(id="V-envela-caminoalto", tipo="veredicto", mejor="envela", peor="caminoalto", nota="H6: 4,0 frente a 2,6"),
    dict(id="V-envela-primeraluz", tipo="veredicto", mejor="envela", peor="primeraluz", nota="H6: 4,0 frente a 2,6"),
    dict(id="V-vivaldi-largo31", tipo="veredicto", mejor="vivaldi356", peor="largo-v31", nota="H8: 4 frente a 3"),
    dict(id="V-largo6-dvorak4", tipo="veredicto", mejor="largo-v6", peor="dvorak4",
         nota="h8b: 3 frente a 2 («repetitiva»); el usuario prefiere la nuestra a la obra real"),
    dict(id="V-lb02-lb01", tipo="veredicto", mejor="lb02", peor="lb01", nota="H6: 2,8 frente a 2,0"),
]


def compilar_fuente(clave: str, f: dict, tmp: Path) -> Path:
    """Ruta del .eventos.tsv de la fuente (compila lo que haga falta, fuera de obras/)."""
    if "ly" in f:
        return D.eventos_de((RAIZ / f["ly"]).resolve())
    carpeta = tmp / clave
    carpeta.mkdir(parents=True, exist_ok=True)
    ly = carpeta / f"{clave}.ly"
    if "git" in f:
        texto = subprocess.run(["git", "show", f["git"]], cwd=RAIZ, capture_output=True, check=True).stdout
        ly.write_bytes(texto)
    elif "archivo" in f:
        shutil.copy(f["archivo"], ly)
    else:
        shutil.copy(RAIZ / f["copia"], ly)
    res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
    if not res.ok:
        print(res.log[-2000:])
        raise SystemExit(f"No compila {clave}")
    return carpeta / f"{clave}.eventos.tsv"


def pieza(clave: str, tmp: Path, cache: dict) -> D.Pieza:
    if clave not in cache:
        f = FUENTES[clave]
        p = D.cargar(compilar_fuente(clave, f, tmp), f.get("etiquetas"), tempo=f.get("tempo"))
        if "compases" in f:
            p = D.fragmento(p, *f["compases"])
        else:
            p = D.fragmento(p, 1, len(p.compases))
        if f.get("quitar"):
            p = D.cuadratura(p, f["quitar"])
        if f.get("nuestra"):
            p = D.transportar(p, *NUESTRA)
        cache[clave] = p
    return cache[clave]


def mmss(s: float) -> str:
    return f"{int(s // 60)}:{int(s % 60):02d}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--solo-fuentes", action="store_true", help="compila y muestra duraciones; no monta")
    ap.add_argument("--anadir", action="store_true", help="monta solo los pares nuevos (que no están en la clave)")
    args = ap.parse_args()
    tmp = Path(tempfile.mkdtemp(prefix="discriminacion-"))
    cache: dict = {}
    if args.solo_fuentes:
        for clave in FUENTES:
            p = pieza(clave, tmp, cache)
            print(f"{clave:16s} {len(p.compases):4d} c. {mmss(D.duracion(p))}  {[e for _, e in p.partes]}")
        return 0
    pares = PARES
    clave_kit = {}
    if args.anadir:
        clave_kit = json.loads(base64.b64decode((AQUI / "clave.b64").read_text()))
        hechos = {v["id"] for v in clave_kit.values()}
        pares = [p for p in PARES if p["id"] not in hechos]
    elif KIT.exists() or (AQUI / "clave.b64").exists():
        sys.exit("Ya hay un kit: borra kit/ y clave.b64 para rehacerlo (o usa --anadir).")

    random.seed()
    usados = {int(c[1:]) for c in clave_kit}
    codigos = random.sample([n for n in range(10, 100) if n not in usados], len(pares))
    for cod, par in zip(codigos, pares):
        if par["tipo"] == "lesion":
            original = pieza(par["base"], tmp, cache)
            danada = D.degradar(original, par["deg"], **par["op"])
            piezas = {"original": original, "dañada": danada}
            nombres = {"original": FUENTES[par["base"]]["obra"], "dañada": f"{FUENTES[par['base']]['obra']} · {par['deg']}"}
            mejor = "original"
        elif par.get("mejor") is None:
            piezas = {k: pieza(par[k], tmp, cache) for k in ("a", "b")}
            nombres = {k: FUENTES[par[k]]["obra"] for k in ("a", "b")}
            mejor = None
        else:
            piezas = {"mejor": pieza(par["mejor"], tmp, cache), "peor": pieza(par["peor"], tmp, cache)}
            nombres = {"mejor": FUENTES[par["mejor"]]["obra"], "peor": FUENTES[par["peor"]]["obra"]}
            mejor = "mejor"
        orden = list(piezas)
        random.shuffle(orden)
        codigo = f"P{cod}"
        carpeta = KIT / codigo
        carpeta.mkdir(parents=True)
        info = {"id": par["id"], "tipo": par["tipo"], "nota": par.get("nota", "")}
        for letra, k in zip("AB", orden):
            (carpeta / f"{letra}.md").write_text(D.a_texto(piezas[k], letra), encoding="utf-8")
            info[letra] = {"obra": nombres[k], "papel": k, "compases": len(piezas[k].compases),
                           "duracion": mmss(D.duracion(piezas[k]))}
        info["esperado"] = None if mejor is None else "AB"[orden.index(mejor)]
        clave_kit[codigo] = info
    (AQUI / "clave.b64").write_text(base64.b64encode(json.dumps(clave_kit, ensure_ascii=False).encode()).decode() + "\n",
                                    encoding="utf-8")
    print(f"Kit: {KIT} ({len(clave_kit)} pares): {', '.join(sorted(clave_kit))}")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

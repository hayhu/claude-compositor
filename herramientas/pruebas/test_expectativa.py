"""Pruebas del modelo de expectativa melódica, con melodías sintéticas (no hace falta LilyPond).

    python -m herramientas.pruebas.test_expectativa
"""

from __future__ import annotations

import math
import random
import statistics
import sys

from herramientas import expectativa as ex

NEGRA = 0.25


def _melodia(alturas: list[int], duraciones: list[float] | None = None, tonica: int = 0,
             mayor: bool = True, ident: str = "prueba") -> ex.Melodia:
    """Melodía en 4/4 (pulso de negra) con las alturas y duraciones dadas, sin silencios."""
    duraciones = duraciones or [NEGRA] * len(alturas)
    notas, t = [], 0.0
    for a, d in zip(alturas, duraciones):
        notas.append(ex.Nota(t, d, a))
        t += d
    inicio = {c + 1: c * 1.0 for c in range(int(t) + 2)}
    return ex.Melodia(ident, notas, tonica, mayor, NEGRA, inicio)


def _escala(tonica_midi: int, veces: int) -> list[int]:
    sube = [tonica_midi + i for i in (0, 2, 4, 5, 7, 9, 11, 12)]
    return (sube + sube[-2:0:-1]) * veces


def _aleatoria(rng: random.Random, n: int) -> tuple[list[int], list[float]]:
    alt, x = [], 66
    for _ in range(n):
        x = max(48, min(84, x + rng.randint(-12, 12)))
        alt.append(x)
    dur = [rng.choice([0.125, 0.25, 0.375, 0.5]) for _ in range(n)]
    return alt, dur


def _media_ic(preds) -> float:
    return statistics.mean(p.ic for p in preds)


def main() -> int:
    fallos: list[str] = []
    rng = random.Random(20261214)

    # LTM de referencia: escalas mayores en sol y en fa (no en do: la escala de prueba no está en él)
    ltm = ex.Modelo().entrenar([_melodia(_escala(67, 6), tonica=7, ident="sol"),
                                _melodia(_escala(65, 6), tonica=5, ident="fa")])

    # 1. Una escala repetida da un IC bajo (el LTM la conoce transportada y el STM la aprende).
    escala = _melodia(_escala(60, 8))
    ic_escala = _media_ic(ex.predecir(escala, ltm))
    if not ic_escala < 1.0:
        fallos.append(f"escala repetida: IC medio {ic_escala:.2f} bits (se esperaba < 1)")

    # 2. Una secuencia aleatoria da un IC alto (cerca del de una distribución uniforme: log2 25 ≈ 4,6).
    alt, dur = _aleatoria(rng, 200)
    ic_azar = _media_ic(ex.predecir(_melodia(alt, dur), ltm))
    if not ic_azar > 3.5:
        fallos.append(f"secuencia aleatoria: IC medio {ic_azar:.2f} bits (se esperaba > 3,5)")
    if not ic_azar > ic_escala + 2.5:
        fallos.append(f"la aleatoria ({ic_azar:.2f}) no sorprende mucho más que la escala ({ic_escala:.2f})")

    # 3. El STM aprende las repeticiones dentro de la pieza: un motivo al azar repetido 6 veces.
    motivo, ritmo = _aleatoria(rng, 12)
    rep = _melodia(motivo * 6, ritmo * 6)
    preds = ex.predecir(rep, ltm)
    primera = [p.ic for p in preds if p.i < 12]
    ultima = [p.ic for p in preds if p.i >= 60]
    if not statistics.mean(primera) > 3.0:
        fallos.append(f"motivo repetido: la 1.ª vez el IC es {statistics.mean(primera):.2f} (se esperaba > 3)")
    if not statistics.mean(ultima) < 1.0:
        fallos.append(f"motivo repetido: la 6.ª vez el IC es {statistics.mean(ultima):.2f} (se esperaba < 1)")
    sin_stm = [p.ic for p in ex.predecir(rep, ltm, usar_stm=False) if p.i >= 60]
    if not statistics.mean(sin_stm) > 3.0:
        fallos.append(f"sin STM la 6.ª vez debería seguir sorprendiendo: IC {statistics.mean(sin_stm):.2f}")
    ic_stm = [p.ic_stm for p in preds if p.i >= 60]
    if not statistics.mean(ic_stm) < 0.5:
        fallos.append(f"el IC del STM solo, la 6.ª vez, es {statistics.mean(ic_stm):.2f} (se esperaba < 0,5)")

    # 4. PPM: la distribución interpolada suma 1 sobre el alfabeto, en cualquier contexto.
    ppm = ex.PPM(3)
    ppm.entrenar(list("abracadabra"))
    for hist in ([], list("ab"), list("abr"), list("zz")):
        p = ppm.distribucion(hist, ppm.alfabeto, len(ppm.alfabeto))
        if abs(sum(p.values()) - 1) > 1e-9:
            fallos.append(f"PPM: la distribución tras {''.join(hist)!r} suma {sum(p.values())}")
    p = ppm.distribucion(list("abr"), ppm.alfabeto, len(ppm.alfabeto))
    if max(p, key=p.get) != "a":
        fallos.append(f"PPM: tras «abr» debería esperar «a»: {p}")

    # 5. Las predicciones son distribuciones propias sobre las 128 alturas: la entropía no supera
    #    log2 128 y el IC es positivo.
    if any(p.h > math.log2(ex.N_ALTURAS) + 1e-9 or p.ic <= 0 for p in preds):
        fallos.append("hay entropías por encima del máximo o IC no positivos")

    # 6. Una nota fuera de la ventana recibe su parte de P_FUERA (IC finito), se marca y no cuenta.
    salto_mel = _melodia([60, 62, 64, 64 + ex.VENTANA + 3, 64 + ex.VENTANA + 1])
    salto = ex.predecir(salto_mel, ltm)
    cands = range(64 - ex.VENTANA, 64 + ex.VENTANA + 1)
    n_fuera = ex.N_ALTURAS - len(cands)
    if not (salto[2].fuera and abs(salto[2].ic + math.log2(ex.P_FUERA / n_fuera)) < 1e-9):
        fallos.append(f"salto fuera de la ventana: {salto[2]}")
    r_salto = ex.perfil(salto_mel, salto, umbral=99.0)
    if r_salto["fuera"] != 1 or r_salto["notas"] != len(salto) - 1             or abs(r_salto["ic_medio"] - statistics.mean(p.ic for p in salto if not p.fuera)) > 1e-12:
        fallos.append(f"las notas fuera de la ventana no deben entrar en las medias: {r_salto}")
    # la distribución final suma 1: la ventana con 1 − P_FUERA y cada altura de fuera con su parte
    d = {c: 1 / len(cands) for c in cands}
    total = sum(2 ** -ex.ic_propio(d, c, n_fuera) for c in d) + n_fuera * 2 ** -ex.ic_propio(d, 0, n_fuera)
    if abs(total - 1) > 1e-12:
        fallos.append(f"la distribución propia suma {total}")

    # 7. Guardar y cargar el modelo no cambia las predicciones.
    copia = ex.Modelo.de_dict(ex.Modelo.de_dict(ltm.a_dict()).a_dict())
    a = [p.ic for p in ex.predecir(escala, ltm)]
    b = [p.ic for p in ex.predecir(escala, copia)]
    if any(abs(x - y) > 1e-9 for x, y in zip(a, b)):
        fallos.append("el modelo serializado no predice igual")

    # 8. Familias: una copia transportada es de la misma familia; una melodía al azar, no.
    otra, otro_ritmo = _aleatoria(rng, 80)
    m1 = _melodia(motivo * 6, ritmo * 6, ident="m1")
    m2 = _melodia([x + 5 for x in motivo * 6], ritmo * 6, ident="m2")
    m3 = _melodia(otra, otro_ritmo, ident="m3")
    fam = ex.familias([m1, m2, m3])
    if fam["m1"] != {"m1", "m2"} or fam["m3"] != {"m3"}:
        fallos.append(f"familias mal detectadas: {fam}")

    # 9. Frases y métrica: un silencio de una negra corta la frase; la 1.ª nota del compás es «fuerte».
    f = _melodia([60, 62, 64, 65])
    f.notas[2].t += NEGRA          # silencio de negra antes de la 3.ª nota
    f.notas[3].t += NEGRA
    if f.frases() != [0, 0, 1, 1]:
        fallos.append(f"frases: {f.frases()}")
    if [f.metrica(n.t) for n in f.notas] != ["fuerte", "pulso", "pulso", "fuerte"]:
        fallos.append(f"métrica: {[f.metrica(n.t) for n in f.notas]}")
    corcheas = _melodia([60, 62, 64], [0.125, 0.125, 0.25])
    if corcheas.metrica(corcheas.notas[1].t) != "débil":
        fallos.append("una corchea a contratiempo debería ser «débil»")

    # 10. El perfil cuenta los picos y la correlación IC–duración.
    r = ex.perfil(rep, preds, umbral=3.0)
    if not (0 < r["pct_alto"] < 100 and -1 <= r["rho_ic_dur"] <= 1 and r["notas"] == len(preds)):
        fallos.append(f"perfil incoherente: {r}")

    # 11. Regresión: melodía de juguete 60-62-64 en do mayor, solo STM. El revisor calculó a mano
    #     IC = 3,376909 bits para la 3.ª nota con la distribución sobre la ventana; la distribución propia
    #     reserva P_FUERA fuera de ella, así que el IC sube −log2(1 − P_FUERA).
    jug = ex.Melodia("j", [ex.Nota(0, .25, 60), ex.Nota(.25, .25, 62), ex.Nota(.5, .25, 64)], 0, True, .25, {1: 0.0})
    pj = ex.predecir(jug, None)
    esperado = 3.376909 - math.log2(1 - ex.P_FUERA)
    if abs(pj[1].ic - esperado) > 1e-6 or abs(pj[1].ic_stm - esperado) > 1e-6:
        fallos.append(f"juguete 60-62-64: IC {pj[1].ic:.6f}, se esperaba {esperado:.6f} (3,376909 a mano)")

    # 12. Sin fugas en la validación cruzada: ninguna pieza (ni su familia) está en su propio LTM, y de
    #     cada familia solo entra el representante.
    corpus = [m1, m2, m3, _melodia(_escala(62, 4), tonica=2, ident="m4")]
    vistos, medidas = [], []
    orig_ent, orig_pred = ex.Modelo.entrenar, ex.predecir

    def ent(self, ms):
        vistos.append({m.id for m in ms})
        return orig_ent(self, ms)

    def pred(m, ltm_, *a, **k):
        medidas.append((m.id, vistos[-1]))
        return orig_pred(m, ltm_, *a, **k)

    ex.Modelo.entrenar, ex.predecir = ent, pred
    try:
        ex.validacion_cruzada(corpus)
    finally:
        ex.Modelo.entrenar, ex.predecir = orig_ent, orig_pred
    fugas = [i for i, v in medidas if i in v or ("m1" in v and i == "m2") or ("m2" in v and i == "m1")]
    if fugas or len(medidas) != len(corpus):
        fallos.append(f"fugas en la validación cruzada: {fugas} ({medidas})")
    if any("m2" in v for _, v in medidas):
        fallos.append("el duplicado m2 no debe entrar en ningún LTM (solo el representante m1)")
    if [m.id for m in ex.representantes(corpus, ex.familias(corpus))] != ["m1", "m3", "m4"]:
        fallos.append("representantes mal elegidos")

    # 13. Cortes de contexto: la nota que empieza un tramo no se predice, no tiene intervalo y el
    #     entrenamiento no cuenta el salto entre tramos.
    cort = _melodia([60, 62, 64, 65, 67, 79, 77, 76, 74, 72])
    cort.cortes = {5}
    pc = ex.predecir(cort, ltm)
    sims = ex.simbolos(cort)
    if any(p.i == 5 for p in pc) or len(pc) != 8 or sims["cpint"][5] is not None or sims["ioi"][6] is not None:
        fallos.append(f"corte de contexto mal tratado: {[p.i for p in pc]}, cpint[5]={sims['cpint'][5]}")
    solo = ex.Modelo().entrenar([cort])
    if "12" in solo.ppm["cpint"].alfabeto:
        fallos.append("el entrenamiento cuenta el intervalo entre tramos (+12)")
    if cort.segmentos() != [(0, 5), (5, 10)] or cort.frases()[5] == cort.frases()[4]:
        fallos.append(f"segmentos o frases mal cortados: {cort.segmentos()} {cort.frases()}")

    # 14. Ensamblar tramos: la voz superior de cada pentagrama en sus compases, con corte al cambiar.
    inicio = {1: 0.0, 2: 1.0, 3: 2.0, 4: 3.0}
    pent = {"violin": [ex.Nota(0.0, 1.0, 76), ex.Nota(1.0, 1.0, 77), ex.Nota(2.0, 1.0, 79)],
            "piano-der": [ex.Nota(2.0, 1.0, 60), ex.Nota(2.0, 1.0, 67), ex.Nota(3.0, 1.0, 69)]}
    notas, cortes = ex.ensamblar_tramos(pent, inicio, [(1, 2, ["violin"]), (3, 4, ["piano-der"])])
    if [n.midi for n in notas] != [76, 77, 67, 69] or cortes != {2}:
        fallos.append(f"ensamblar_tramos: {[n.midi for n in notas]} cortes {cortes}")
    notas, cortes = ex.ensamblar_tramos(pent, inicio, [(1, 1, ["violin"]), (2, 2, ["violin"])])
    if [n.midi for n in notas] != [76, 77] or cortes:
        fallos.append(f"tramos contiguos del mismo pentagrama no deben cortar: {cortes}")
    notas, cortes = ex.ensamblar_tramos(pent, inicio, [(1, 1, ["violin"]), (3, 3, ["violin"])])
    if cortes != {1}:
        fallos.append(f"saltar compases entre tramos debe cortar: {cortes}")

    # 15. Referencia a igual longitud: solo las piezas con al menos n notas.
    ref = {"notas": {"a": {"ic": [1.0] * 10}, "b": {"ic": [3.0] * 4}, "c": {"ic": [2.0] * 8}}}
    mn, dn, k = ex.referencia_misma_longitud(ref, 6)
    if k != 2 or abs(mn - 1.5) > 1e-12:
        fallos.append(f"referencia a igual longitud: media {mn}, k {k}")

    print(f"escala repetida: IC medio {ic_escala:.2f} bits; aleatoria: {ic_azar:.2f}; motivo repetido: "
          f"1.ª vez {statistics.mean(primera):.2f}, 6.ª vez {statistics.mean(ultima):.2f} "
          f"(sin STM {statistics.mean(sin_stm):.2f})")
    if fallos:
        print(f"{len(fallos)} fallos:")
        for x in fallos:
            print(" -", x)
        return 1
    print("test_expectativa: todas las pruebas pasan.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

"""Pruebas del analizador con partituras de errores sembrados.

    python -m herramientas.pruebas.test_analizar
"""

from __future__ import annotations

import sys
from pathlib import Path

from herramientas.analizar import analizar

AQUI = Path(__file__).resolve().parent


def _tiene(informe, nivel: str, comprobacion: str, texto: str = "", compas: int | None = None) -> bool:
    for h in informe.hallazgos:
        if h.nivel == nivel and h.comprobacion == comprobacion and texto in h.mensaje:
            if compas is None or compas in h.compases:
                return True
    return False


def probar_errores_sembrados() -> list[str]:
    informe, _ = analizar(AQUI / "errores-sembrados.ly", compases=6)
    esperados = [
        ("error", "registro", "Violonchelo", 1),
        ("aviso", "registro", "Violín", 3),
        ("error", "tocabilidad cuerda", "doble cuerda imposible", 2),
        ("aviso", "tocabilidad cuerda", "extensión", 3),
        ("error", "tocabilidad piano", "abertura imposible para una mano", 2),
        ("error", "tocabilidad piano", "más de 5 notas", 3),
        ("aviso", "tocabilidad piano", "9.ª", 1),
        ("error", "comentario de compás", "c. 6", 5),
        ("error", "longitud", "Piano (m.i.)", 5),     # termina en el c. 5, no en el 6
    ]
    fallos = [f"no detectado: {e}" for e in esperados if not _tiene(informe, *e)]
    # Falsos positivos conocidos que no deben aparecer.
    if _tiene(informe, "error", "compilación"):
        fallos.append("falso positivo: error de compilación")
    if any(h.comprobacion == "tocabilidad cuerda" and 4 in h.compases for h in informe.hallazgos):
        fallos.append("falso positivo: las dobles cuerdas del c. 4 son correctas "
                      "(violonchelo: 2.ª; violín: con cuerda al aire)")
    if any(h.comprobacion == "tocabilidad piano" and 4 in h.compases for h in informe.hallazgos):
        fallos.append("falso positivo: el acorde arpegiado del piano en c. 4 es correcto")
    if len(informe.errores) != 6:
        fallos.append(f"se esperaban 6 errores y hay {len(informe.errores)}: "
                      + "; ".join(h.mensaje for h in informe.errores))
    return fallos


def probar_compas_roto() -> list[str]:
    informe, _ = analizar(AQUI / "compas-roto.ly")
    if not _tiene(informe, "error", "compilación", "barcheck"):
        return ["no detectado: barcheck failed en compas-roto.ly"]
    return []


def probar_dinamicas_desplazadas() -> list[str]:
    informe, _ = analizar(AQUI / "dinamicas-desplazadas.ly")
    if not _tiene(informe, "error", "longitud", "después del final"):
        return ["no detectado: pianoDin más largo que la música en dinamicas-desplazadas.ly"]
    return []


def probar_cifrados() -> list[str]:
    from herramientas.cifrados import acorde, tonalidad
    casos = {  # cifrado, tonalidad → (clases, bajo, sensible, 7.ª)
        ("V7/IV", "re mayor"): ({0, 2, 6, 9}, 2, 6, 0),
        ("viio43/vi", "re mayor"): ({10, 1, 4, 7}, 4, 10, 7),
        ("iio6", "si menor"): ({1, 4, 7}, 4, None, None),
        ("v6", "si menor"): ({6, 9, 1}, 9, None, None),
        ("bVI", "si mayor"): ({7, 11, 2}, 7, None, None),
        ("Cad64", "sol mayor"): ({7, 11, 2}, 2, None, None),
        ("ii65", "sol mayor"): ({9, 0, 4, 7}, 0, None, 7),
        ("Al6", "re menor"): ({10, 2, 5, 8}, 10, None, None),
        ("V42", "re menor"): ({9, 1, 4, 7}, 7, 1, 7),
    }
    fallos = []
    for (cif, ton), (clases, bajo, sens, sep) in casos.items():
        a = acorde(cif, tonalidad(ton))
        if a is None or (a.clases, a.bajo, a.sensible, a.septima) != (clases, bajo, sens, sep):
            fallos.append(f"cifrados: {cif} en {ton} → {a and (a.clases, a.bajo, a.sensible, a.septima)}")
    return fallos


def probar_armonia_sembrada() -> list[str]:
    import tomllib
    plan = tomllib.loads((AQUI / "armonia-sembrada.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "armonia-sembrada.ly", None, False, plan)
    esperados = [("paralelas", "5.as paralelas", 3), ("sensible", "va a Sol4", 1),
                 ("séptima", "la 7.ª Fa5", 4), ("sensible", "sensible duplicada", 5),
                 ("apoyatura", "Fa5", 6), ("armonía", "el bajo da Re2", 7),
                 ("armonía", "falta la 3.ª", 7)]
    fallos = []
    for comp, texto, compas in esperados:
        if not any(h.comprobacion == comp and texto in h.mensaje and compas in h.compases
                   for h in informe.hallazgos):
            fallos.append(f"no detectado en armonia-sembrada.ly: [{comp}] «{texto}» (c. {compas})")
    sobran = [h for h in informe.hallazgos
              if h.comprobacion in ("paralelas", "sensible", "séptima", "apoyatura", "armonía")
              and "voz interior" not in h.mensaje          # las voces interiores las mira H9
              and not any(h.comprobacion == c and t in h.mensaje for c, t, _ in esperados)]
    fallos += [f"falso positivo en armonia-sembrada.ly: {h.mensaje}" for h in sobran]
    return fallos


def probar_licencias_por_comprobacion() -> list[str]:
    """`[[licencias]]` (16-12-2026): la que nombra su comprobación (`aviso = "…"` o `[…]` en la regla) solo
    tapa esa en su compás; la que no nombra ninguna tapa todo el compás y el informe lo anota; un nombre
    desconocido no tapa nada y se anota (armonia-sembrada.ly)."""
    import tomllib
    from herramientas.analisis_musical import comprobaciones_licencia
    fallos = []
    lecturas = [({"regla": "armonía: notas ajenas en el 1.er tiempo (Sol4 ligado)"}, {"armonía"}),
                ({"regla": "repetición rearmonizada (rep.inmediata)"}, {"repetición rearmonizada"}),
                ({"regla": "[armonía]/[séptima] notas de paso en el 1.er tiempo"}, {"armonía", "séptima"}),
                ({"regla": "séptima"}, {"séptima"}),
                ({"regla": "sensible que no sube"}, None),
                ({"regla": "[regla 9] regreso con bajo nuevo"}, None),
                ({"regla": "quintas paralelas vc–bajo del piano"}, None),
                ({"aviso": "[Sensible duplicada]", "regla": "[armonía] da igual"}, {"sensible duplicada"}),
                ({"aviso": ["armonía", "[apoyatura]"]}, {"armonía", "apoyatura"})]
    for lic, esperado in lecturas:
        r = comprobaciones_licencia(lic)
        if (None if r is None else set(r)) != esperado:
            fallos.append(f"comprobaciones_licencia({lic}) = {r}, se esperaba {esperado}")
    base = tomllib.loads((AQUI / "armonia-sembrada.toml").read_text(encoding="utf-8"))

    def con(*licencias):
        plan = dict(base, licencias=list(licencias))
        informe, _ = analizar(AQUI / "armonia-sembrada.ly", None, True, plan)
        tabla = next((t for t in informe.tablas if t.startswith("## Licencias")), "")
        return informe, tabla

    def hay(informe, comp, texto, compas):
        return any(h.comprobacion == comp and texto in h.mensaje and compas in h.compases for h in informe.hallazgos)

    analizar(AQUI / "armonia-sembrada.ly", None, False, base)          # compila una vez; las demás reutilizan
    inf, tabla = con({"compas": 3, "aviso": "sensible", "justificacion": "otra"})
    if not hay(inf, "paralelas", "5.as paralelas", 3):
        fallos.append("licencia de [sensible] en c. 3: tapa también las 5.as paralelas")
    if "sin comprobación" in tabla:
        fallos.append("licencia con `aviso`: el informe la da por licencia sin comprobación")
    inf, tabla = con({"compas": 3, "regla": "[paralelas] 5.as buscadas", "justificacion": "arcaico"})
    if hay(inf, "paralelas", "5.as paralelas", 3):
        fallos.append("licencia «[paralelas] …» en c. 3: no tapa las 5.as paralelas")
    if "[paralelas] c. 3" not in tabla:
        fallos.append(f"la tabla «Licencias» no nombra el aviso cubierto: {tabla!r}")
    inf, tabla = con({"compas": 3, "regla": "5.as buscadas", "justificacion": "arcaico"})
    if hay(inf, "paralelas", "5.as paralelas", 3):
        fallos.append("licencia sin comprobación en c. 3: ya no tapa todo el compás")
    if "Licencia sin comprobación: silencia todo el compás** (c. 3)" not in tabla:
        fallos.append(f"licencia sin comprobación: el informe no lo anota: {tabla!r}")
    inf, tabla = con(*({"compas": c, "aviso": "sensible duplicada"} for c in (1, 2, 5)))
    if hay(inf, "sensible", "sensible duplicada", 5):
        fallos.append("licencia «sensible duplicada» en c. 5: no tapa la sensible duplicada")
    if not hay(inf, "sensible", "va a Sol4", 1):
        fallos.append("licencia «sensible duplicada» en c. 1–2: tapa también la sensible que no sube")
    inf, tabla = con({"compas": 7, "aviso": "armonia sin tilde"})
    if not hay(inf, "armonía", "falta la 3.ª", 7) or "c. 7 «armonia sin tilde»" not in tabla:
        fallos.append("licencia con un nombre desconocido: tapa el aviso o el informe no la anota")
    return fallos


def probar_oficio_sembrado() -> list[str]:
    """H9: cada defecto de oficio sembrado se detecta, en su compás."""
    import tomllib
    plan = tomllib.loads((AQUI / "oficio-sembrado.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "oficio-sembrado.ly", None, False, plan)
    esperados = [("acompañamiento", "la misma figura 16 compases", 1), ("bajo", "mismo ritmo de bajo", None),
                 ("bajo", "mismo ritmo 1", 1), ("bajo", "acordes del plan están invertidos", None),
                 ("regreso", "c. 9–12 = c. 1–4", 9), ("duplicación", "la 7.ª suena duplicada", 5),
                 ("armonía", "falta la 7.ª", 6), ("registro relativo", "tapa la melodía", 13),
                 ("melodía", "son 3.as", None), ("clímax", "cima de paso", 18),
                 ("clímax", "dinámica más fuerte", 10)]
    fallos = []
    for comp, texto, compas in esperados:
        if not any(h.comprobacion == comp and texto in h.mensaje and (compas is None or compas in h.compases)
                   for h in informe.hallazgos):
            fallos.append(f"no detectado en oficio-sembrado.ly: [{comp}] «{texto}»" + (f" (c. {compas})" if compas else ""))
    sobran = [h for h in informe.hallazgos if h.comprobacion == "regreso" and 9 not in h.compases]
    fallos += [f"falso positivo en oficio-sembrado.ly: {h.mensaje}" for h in sobran]
    return fallos


def probar_oficio_sembrado_2() -> list[str]:
    """H9, tanda 2: voces interiores, escalera, catálogo, frases cuadradas y bajo demasiado grave."""
    import tomllib
    plan = tomllib.loads((AQUI / "oficio-sembrado-2.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "oficio-sembrado-2.ly", None, False, plan)
    esperados = [("paralelas", "5.as paralelas con una voz interior: Do4/Sol4", 1),
                 ("séptima", "la 7.ª Fa4 de una voz interior", 2), ("escalera", "transportado 4 veces", 3),
                 ("catálogo", "4 recursos de color", 7), ("forma", "Frases cuadradas", 4),
                 ("registro", "baja hasta Do1", 16)]
    fallos = []
    for comp, texto, compas in esperados:
        if not any(h.comprobacion == comp and texto in h.mensaje and compas in h.compases for h in informe.hallazgos):
            fallos.append(f"no detectado en oficio-sembrado-2.ly: [{comp}] «{texto}» (c. {compas})")
    sobran = [h for h in informe.hallazgos if h.comprobacion == "séptima" and "voz interior" in h.mensaje
              and "Fa4" not in h.mensaje]
    fallos += [f"falso positivo en oficio-sembrado-2.ly: {h.mensaje}" for h in sobran]
    return fallos


def probar_global_sembrado() -> list[str]:
    """Avisos globales: cima reservada, densidad de fórmulas y línea larga, en sus compases."""
    import tomllib
    plan = tomllib.loads((AQUI / "global-sembrado.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "global-sembrado.ly", None, False, plan)
    fallos = []
    esperados = [("cima reservada", "Do6, c. 20) se gasta antes sin el tema: suena ella o algo a ≤ 2 semitonos "
                                    "en 4 compases", [12, 13, 14, 16, 20]),
                 ("fórmulas", "Cad64 5, Alberti 2, 7.ª dism. sobre pedal 1, 6.ª aum. → V/Cad64 1, "
                              "secuencia ≥ 3 eslabones 1", []),
                 ("línea larga", "4 de 6 frases", [1, 5, 9, 13])]
    for comp, texto, compases in esperados:
        hs = [h for h in informe.hallazgos if h.comprobacion == comp and texto in h.mensaje]
        if not hs:
            fallos.append(f"no detectado en global-sembrado.ly: [{comp}] «{texto}»")
        elif not set(compases) <= set(hs[0].compases):
            fallos.append(f"global-sembrado.ly: [{comp}] no nombra los c. {sorted(set(compases) - set(hs[0].compases))}")
    for h in informe.hallazgos:
        if h.comprobacion == "cima reservada" and {17, 18, 19} & set(h.compases):
            fallos.append(f"falso positivo en global-sembrado.ly (subida final al clímax): {h.mensaje}")
        if h.comprobacion == "cima reservada" and ({2, 6} & set(h.compases) or "escalones" in h.mensaje):
            fallos.append(f"falso positivo en global-sembrado.ly (la cima con el tema, c. 2 y 6): {h.mensaje}")
        if h.comprobacion == "línea larga" and {17, 21} & set(h.compases):
            fallos.append(f"falso positivo en global-sembrado.ly (frase que cambia de figura): {h.mensaje}")
    tabla = next((t for t in informe.tablas if t.startswith("## Comprobaciones globales")), "")
    for linea in ("con el tema (no cuentan): c. 2, 6.", "Cad64: c. 3, 7, 11, 15, 23.", "Alberti: c. 1, 5.", "pedal: c. 18.", "Cad64: c. 21.",
                  "eslabones: c. 9."):
        if linea not in tabla:
            fallos.append(f"global-sembrado.ly: la tabla «Comprobaciones globales» no dice «{linea}»")
    return fallos


def probar_cadencias_sembradas() -> list[str]:
    """[cadencias]: cuatro frases distintas con la misma cadencia (IV → Cad64 → V7 → I, mismo ritmo y
    misma voz superior); y en global-sembrado.ly, las frases 1 y 2 son la misma frase que vuelve, que
    cuenta una vez y no da aviso."""
    import tomllib
    plan = tomllib.loads((AQUI / "cadencias-sembradas.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "cadencias-sembradas.ly", None, False, plan)
    fallos = []
    hs = [h for h in informe.hallazgos if h.comprobacion == "cadencias"]
    if not any("4 veces de 4" in h.mensaje and h.compases == [4, 8, 12, 16] for h in hs):
        fallos.append("no detectado en cadencias-sembradas.ly: [cadencias] «4 veces de 4» (c. 4, 8, 12, 16)")
    plan = tomllib.loads((AQUI / "global-sembrado.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "global-sembrado.ly", None, True, plan)
    fallos += [f"falso positivo en global-sembrado.ly: {h.mensaje}" for h in informe.hallazgos
               if h.comprobacion == "cadencias"]
    return fallos


def probar_piano_socio() -> list[str]:
    """[piano socio]: «oom-pah» (c. 1–8), doblaje a la 8.ª (c. 9–12) y acordes f en el registro del
    violín (c. 13–16), sin una línea propia del piano; y el control, con el piano que imita y lleva
    un contracanto, sin ningún aviso."""
    informe, _ = analizar(AQUI / "piano-socio-sembrado.ly", None, False, None)
    fallos = []
    hs = [h for h in informe.hallazgos if h.comprobacion == "piano socio"]
    formula = [h for h in hs if "acordes a contratiempo en el 33 %" in h.mensaje and "socio" in h.mensaje]
    if not formula:
        fallos.append("no detectado en piano-socio-sembrado.ly: [piano socio] «acordes a contratiempo en el 33 %»")
    else:
        h = formula[0]
        for texto in ("«oom-pah» en c. 1–8", "tapa la melodía en c. 13–16", "dobla a la cuerda en c. 9"):
            if texto not in h.mensaje:
                fallos.append(f"piano-socio-sembrado.ly: el aviso de fórmula no dice «{texto}»")
        if not set(range(1, 17)) <= set(h.compases):
            fallos.append(f"piano-socio-sembrado.ly: el aviso de fórmula no nombra los c. "
                          f"{sorted(set(range(1, 17)) - set(h.compases))}")
    doblaje = [h for h in hs if h.mensaje.startswith("Doblaje")]
    if not doblaje or not set(range(9, 13)) <= set(doblaje[0].compases):
        fallos.append("no detectado en piano-socio-sembrado.ly: [piano socio] «Doblaje» (c. 9–12)")
    elif {1, 2, 3, 17, 18} & set(doblaje[0].compases):
        fallos.append(f"falso positivo en piano-socio-sembrado.ly (doblaje fuera de c. 9–13): {doblaje[0].compases}")
    tabla = next((t for t in informe.tablas if t.startswith("## Piano socio")), "")
    if "tramos: c. 13–16" not in tabla:
        fallos.append("piano-socio-sembrado.ly: la tabla «Piano socio» no nombra el enmascaramiento de los c. 13–16")
    informe, _ = analizar(AQUI / "piano-socio-bueno.ly", None, False, None)
    fallos += [f"falso positivo en piano-socio-bueno.ly: {h.mensaje}" for h in informe.hallazgos
               if h.comprobacion == "piano socio"]
    tabla = next((t for t in informe.tablas if t.startswith("## Piano socio")), "")
    if "imitación" not in tabla:
        fallos.append("piano-socio-bueno.ly: la tabla «Piano socio» no ve la imitación de la m.d.")
    # Con el plan que da la melodía al piano (c. 1–4), esos compases son «el tema en el piano» (16-12-2026, m29).
    from herramientas import analisis_piano
    from herramientas.analisis_musical import Analisis
    from herramientas.analizar import Hallazgo, construir_partes, leer_eventos
    from herramientas.compilar import carpeta_salida
    ev = leer_eventos(carpeta_salida(AQUI / "piano-socio-sembrado.ly") / "piano-socio-sembrado.eventos.tsv")
    plan = {"obra": {"unidad_tempo": "4"},
            "secciones": [{"id": "A", "inicio": 1, "fin": 4, "melodia": "piano"},
                          {"id": "B", "inicio": 5, "fin": 18, "melodia": "violin"}]}
    m = analisis_piano.medir(Analisis(construir_partes(ev), ev, plan, Hallazgo))
    if [c for c in m["socio"] if m["motivo"][c] == "tema en el piano (plan)"] != [1, 2, 3, 4]:
        fallos.append("piano-socio-sembrado.ly con el canto en el piano (c. 1–4): esos compases no son «tema en el "
                      f"piano (plan)» ({ {c: m['motivo'].get(c) for c in range(1, 6)} })")
    return fallos


ECONOMIA = ("regreso literal", "ideas por minuto", "reexposición nueva", "tempo")


def probar_economia() -> list[str]:
    """Economía y repetición (`analisis_economia.py`): en economia-sembrada.ly, ningún regreso del
    tema, 6 ideas en 1,5 min, el 60–80 % nuevo y 7 marcas de metrónomo con ♩ = 160 sobre un base de
    120; y el control, con el tema que vuelve literal y un solo tempo, sin ninguno de los cuatro."""
    import tomllib
    fallos = []
    plan = tomllib.loads((AQUI / "economia-sembrada.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "economia-sembrada.ly", None, False, plan)
    esperados = [("regreso literal", ["ni siquiera de 4", "ocupan el 17 %"]),
                 ("ideas por minuto", ["6 ideas nuevas", "4.1 por minuto"]),
                 ("reexposición nueva", ["70 %"]),
                 ("tempo", ["7 marcas", "ocupa el 55 %", "un 33 % por encima", "160 pulsos por minuto"])]
    for comp, textos in esperados:
        hs = [h for h in informe.hallazgos if h.comprobacion == comp]
        if not hs:
            fallos.append(f"no detectado en economia-sembrada.ly: [{comp}]")
            continue
        fallos += [f"economia-sembrada.ly: [{comp}] no dice «{t}»: {hs[0].mensaje}" for t in textos if t not in hs[0].mensaje]
    reexpo = [h for h in informe.hallazgos if h.comprobacion == "reexposición nueva"]
    if reexpo and not (reexpo[0].compases and set(reexpo[0].compases) <= set(range(29, 39))):
        fallos.append(f"economia-sembrada.ly: [reexposición nueva] nombra compases fuera de c. 29–38: {reexpo[0].compases}")
    plan = tomllib.loads((AQUI / "economia-buena.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "economia-buena.ly", None, False, plan)
    fallos += [f"falso positivo en economia-buena.ly: [{h.comprobacion}] {h.mensaje}" for h in informe.hallazgos
               if h.comprobacion in ECONOMIA]
    tabla = next((t for t in informe.tablas if t.startswith("## Economía y repetición")), "")
    for linea in ("Regreso literal más largo: **8 compases** (c. 9, de c. 1)", "Regresos: A3 (25–32)",
                  "**1** marcas de metrónomo"):
        if linea not in tabla:
            fallos.append(f"economia-buena.ly: la tabla «Economía y repetición» no dice «{linea}»")
    return fallos


BANDA_BAJO = ("bajo inquieto", "bajo clavado", "bajo saltarín", "plantilla de bajo", "repetición rearmonizada")


def probar_banda_del_bajo() -> list[str]:
    """Avisos de banda del bajo (`analisis_bajo.py`): cada partitura sembrada da su aviso, y solo ese, en
    sus compases; el control (bajo-bueno.ly, el bloque que vuelve con su acompañamiento) no da ninguno; y
    el bajo clavado declarado como pedal en el plan deja de avisar."""
    import copy
    import tomllib
    casos = [("bajo-inquieto", "bajo inquieto", "cambia de nota (clase de altura) en el 100 %", set(range(1, 17))),
             ("bajo-clavado", "bajo clavado", "repite la nota del pulso anterior en el 90 %", set(range(1, 17))),
             ("plantilla-bajo", "plantilla de bajo", "la bajada por grados en 4 de 4 frases", set(range(1, 17))),
             ("repeticion-rearmonizada", "repetición rearmonizada", "2 de 3 pasajes", {5, 6, 7, 9, 10, 11}),
             ("bajo-bueno", None, "", set())]
    fallos = []
    for nombre, aviso, texto, compases in casos:
        plan = tomllib.loads((AQUI / f"{nombre}.toml").read_text(encoding="utf-8"))
        informe, _ = analizar(AQUI / f"{nombre}.ly", None, False, plan)
        hs = [h for h in informe.hallazgos if h.comprobacion in BANDA_BAJO]
        if aviso:
            mios = [h for h in hs if h.comprobacion == aviso and texto in h.mensaje]
            if not mios:
                fallos.append(f"no detectado en {nombre}.ly: [{aviso}] «{texto}»")
            elif set(mios[0].compases) != compases:
                fallos.append(f"{nombre}.ly: [{aviso}] nombra c. {mios[0].compases}, y debería nombrar {sorted(compases)}")
        fallos += [f"falso positivo en {nombre}.ly: [{h.comprobacion}] {h.mensaje}" for h in hs
                   if h.comprobacion != aviso]
        # Los avisos viejos que castigaban la repetición literal están retirados (calibracion-bajo.md).
        fallos += [f"{nombre}.ly: aviso retirado que vuelve: [{h.comprobacion}] {h.mensaje}" for h in informe.hallazgos
                   if "repiten literalmente" in h.mensaje or "repiten sin cambio" in h.mensaje]
        tabla = next((t for t in informe.tablas if t.startswith("## Bajo como línea")), "")
        if "| Repite la nota del pulso anterior |" not in tabla:
            fallos.append(f"{nombre}.ly: falta la tabla «Bajo como línea»")
        if nombre == "bajo-clavado":
            plan = copy.deepcopy(plan)
            for s in plan["secciones"]:
                s["bajo"] = {"tipo": "pedal"}
            informe, _ = analizar(AQUI / f"{nombre}.ly", None, True, plan)
            fallos += [f"bajo-clavado.ly con bajo.tipo = «pedal»: sobra [{h.comprobacion}]" for h in informe.hallazgos
                       if h.comprobacion == "bajo clavado"]
    return fallos


def probar_repeticion_por_escala() -> list[str]:
    """`[repetición rearmonizada]` mira solo la repetición inmediata dentro del tema (a ≤ un período): el
    período, en compases, según el compás; y los compases que el plan declara regreso (regla 9) en
    `[[licencias]]` salen de la cuenta uno a uno (`references/escalas.md`)."""
    import tomllib
    from types import SimpleNamespace
    from herramientas import analisis_bajo as ab
    fallos = []
    for largo, unidad, esperado in ((1.0, 0.25, 8), (0.75, 0.25, 16), (0.75, 0.375, 16), (0.5, 0.25, 16)):
        a = SimpleNamespace(largo={1: largo}, unidad=unidad)
        if ab.periodo_compases(a, 1) != esperado:
            fallos.append(f"periodo_compases({largo}, {unidad}) = {ab.periodo_compases(a, 1)}, se esperaba {esperado}")
    plan = tomllib.loads((AQUI / "repeticion-rearmonizada.toml").read_text(encoding="utf-8"))
    plan["licencias"] = [{"compas": c, "regla": "[repetición rearmonizada]",
                          "justificacion": "regreso interno, regla 9: cambia el bajo"} for c in (5, 6, 7)]
    informe, _ = analizar(AQUI / "repeticion-rearmonizada.ly", None, True, plan)
    if any(h.comprobacion == "repetición rearmonizada" for h in informe.hallazgos):
        fallos.append("repeticion-rearmonizada.ly con c. 5–7 declarados regreso: sigue el aviso (quedan 2 pasajes)")
    tabla = next((t for t in informe.tablas if t.startswith("## Bajo como línea")), "")
    if "| Regresos" not in tabla or "c. 5–7" not in tabla:
        fallos.append("repeticion-rearmonizada.ly: la tabla no separa los regresos declarados (c. 5–7)")
    return fallos


def probar_repeticion_con_paso() -> list[str]:
    """`[repetición rearmonizada]` compara el bajo de cada pulso y las notas de acorde (16-12-2026): la frase que
    vuelve con el mismo bajo y la misma armonía y solo otras notas de paso a contratiempo (en la m.d. o en el
    bajo) es «misma armonía», no rearmonizada (antes daba el aviso en 2 de 3 pasajes)."""
    import tomllib
    from herramientas import analisis_bajo as ab
    from herramientas.analisis_musical import Analisis
    from herramientas.analizar import Hallazgo, construir_partes, leer_eventos
    fallos = []
    plan = tomllib.loads((AQUI / "repeticion-con-paso.toml").read_text(encoding="utf-8"))
    informe, carpeta = analizar(AQUI / "repeticion-con-paso.ly", None, False, plan)
    if any(h.comprobacion == "repetición rearmonizada" for h in informe.hallazgos):
        fallos.append("repeticion-con-paso.ly: las notas de paso vuelven a dar [repetición rearmonizada]")
    eventos = leer_eventos(carpeta / "repeticion-con-paso.eventos.tsv")
    a = Analisis(construir_partes(eventos), eventos, plan, Hallazgo)
    clases = {x["compas"]: x["clase"] for x in ab.medir(a)["repeticiones"]}
    esperado = {c: "misma armonía" for c in (5, 6, 7, 9, 10, 11)} | {c: "igual" for c in (13, 14, 15)}
    if clases != esperado:
        fallos.append(f"repeticion-con-paso.ly: clases {clases}, se esperaba {esperado}")
    return fallos


def probar_paralelas_por_pulso() -> list[str]:
    """5.as y 8.as de pulso a pulso con una nota de paso entre medias (16-12-2026, lento-chelo m27 c. 34): las da
    en c. 1 (Si3/Si2 → La3 → Si♭3/Si♭2); no con un salto en medio (c. 3) ni sin la 8.ª de llegada (c. 5)."""
    import tomllib
    plan = tomllib.loads((AQUI / "paralelas-por-pulso.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "paralelas-por-pulso.ly", None, False, plan)
    par = [h for h in informe.hallazgos if h.comprobacion == "paralelas"]
    fallos = []
    if not any("de pulso a pulso" in h.mensaje and "Si3/Si2 → Si♭3/Si♭2" in h.mensaje and h.compases == [1]
               for h in par):
        fallos.append("paralelas-por-pulso.ly: no ve las 8.as Si3/Si2 → Si♭3/Si♭2 con La3 de paso (c. 1)")
    fallos += [f"paralelas-por-pulso.ly: falso positivo: {h.mensaje}" for h in par if h.compases != [1]]
    return fallos


def probar_voz_interior() -> list[str]:
    """`[piano sin voz interior]`: la m.d. en redondas (repeticion-rearmonizada.ly) lo da en c. 1–16; una voz de
    alto que se mueve por grados cuando el violín se queda (voz-interior.ly) no lo da."""
    import tomllib
    fallos = []
    for nombre, debe in (("repeticion-rearmonizada", True), ("voz-interior", False)):
        plan = tomllib.loads((AQUI / f"{nombre}.toml").read_text(encoding="utf-8"))
        informe, _ = analizar(AQUI / f"{nombre}.ly", None, False, plan)
        hs = [h for h in informe.hallazgos if h.comprobacion == "piano sin voz interior"]
        if debe and not (hs and set(hs[0].compases) == set(range(1, 17))):
            fallos.append(f"{nombre}.ly: [piano sin voz interior] no detectado en c. 1–16 ({hs and hs[0].compases})")
        if not debe and hs:
            fallos.append(f"falso positivo en {nombre}.ly: {hs[0].mensaje}")
        if not any(t.startswith("## Voz interior del piano") for t in informe.tablas):
            fallos.append(f"{nombre}.ly: falta la tabla «Voz interior del piano»")
    return fallos


def probar_umbrales_por_caracter() -> list[str]:
    """La casilla de umbrales: lento-canto para un nocturno o una barcarola lentos; lento o rápido para el resto."""
    from types import SimpleNamespace
    from herramientas import analisis_global as gl
    fallos = []
    for caracter, car, esperado in (("nocturno", "lento", "lento-canto"), ("barcarola", "lento", "lento-canto"),
                                    ("cancion-sin-palabras", "lento", "lento-canto"), ("vals", "lento", "lento"),
                                    ("nocturno", "rapido", "rapido"), ("", "lento", "lento")):
        a = SimpleNamespace(plan={"obra": {"caracter": caracter}})
        if gl.casilla(a, car) != esperado:
            fallos.append(f"casilla({caracter!r}, {car}) = {gl.casilla(a, car)}, se esperaba {esperado}")
    return fallos


GRAMATICA = ("cadencia de fórmula", "sin apoyaturas", "diatonismo plano", "cromatismo de catálogo", "piano cambiante",
             "salto de manual")


def probar_gramatica_local() -> list[str]:
    """Avisos de gramática local (`analisis_gramatica.py`): cada partitura sembrada da su aviso, y solo ese
    de los de gramática; el control (gramatica-buena.ly: ocho cadencias distintas, apoyaturas, cromatismo
    moderado, la misma figura del piano y saltos ligeros) no da ninguno."""
    import tomllib
    casos = [("gramatica-cadencia-formula", "cadencia de fórmula", "8 de 8 cadencias llegan por Cad64–V7–I"),
             ("gramatica-sin-apoyaturas", "sin apoyaturas", "(0 de "),
             ("gramatica-diatonismo-plano", "diatonismo plano", "0.0 sucesos cromáticos"),
             ("gramatica-cromatismo-catalogo", "cromatismo de catálogo", "sucesos cromáticos por cada 16 compases"),
             ("gramatica-piano-cambiante", "piano cambiante", "dura de media 1.3 compases"),
             ("gramatica-salto-manual", "salto de manual", "saltos de 4.ª a 6.ª"),
             ("gramatica-buena", None, "")]
    fallos = []
    for nombre, aviso, texto in casos:
        plan = tomllib.loads((AQUI / f"{nombre}.toml").read_text(encoding="utf-8"))
        informe, _ = analizar(AQUI / f"{nombre}.ly", None, False, plan)
        hs = [h for h in informe.hallazgos if h.comprobacion in GRAMATICA]
        if aviso and not any(h.comprobacion == aviso and texto in h.mensaje for h in hs):
            fallos.append(f"no detectado en {nombre}.ly: [{aviso}] «{texto}»: "
                          + "; ".join(h.mensaje for h in hs if h.comprobacion == aviso))
        fallos += [f"falso positivo en {nombre}.ly: [{h.comprobacion}] {h.mensaje}" for h in hs
                   if h.comprobacion != aviso]
        tabla = next((t for t in informe.tablas if t.startswith("## Gramática local")), "")
        if "| Cadencias: la fórmula más frecuente |" not in tabla:
            fallos.append(f"{nombre}.ly: falta la tabla «Gramática local»")
    return fallos


FORMA = ("forma de catálogo", "un solo ritmo")


def probar_forma() -> list[str]:
    """Avisos de forma (`analisis_forma.py`): forma-catalogo.ly (nueve secciones de 8 compases, cada una con su
    material, y el tema no vuelve) da `[forma de catálogo]`; forma-un-ritmo.ly (A B A con el tema que vuelve, toda la
    melodía en blanca–negra) da `[un solo ritmo]`; el control (forma-buena.ly: A B A, B en corcheas) no da ninguno."""
    import tomllib
    casos = [("forma-catalogo", "forma de catálogo", "materiales suenan una sola vez"),
             ("forma-un-ritmo", "un solo ritmo", "la sección contrastante casi no cambia el ritmo"),
             ("forma-buena", None, "")]
    fallos = []
    for nombre, aviso, texto in casos:
        plan = tomllib.loads((AQUI / f"{nombre}.toml").read_text(encoding="utf-8"))
        informe, _ = analizar(AQUI / f"{nombre}.ly", None, False, plan)
        hs = [h for h in informe.hallazgos if h.comprobacion in FORMA]
        if aviso and not any(h.comprobacion == aviso and texto in h.mensaje for h in hs):
            fallos.append(f"no detectado en {nombre}.ly: [{aviso}] «{texto}»: "
                          + "; ".join(h.mensaje for h in hs if h.comprobacion == aviso))
        fallos += [f"falso positivo en {nombre}.ly: [{h.comprobacion}] {h.mensaje}" for h in hs
                   if h.comprobacion != aviso]
        tabla = next((t for t in informe.tablas if t.startswith("## Forma")), "")
        if "| Secciones · por minuto · duración media |" not in tabla:
            fallos.append(f"{nombre}.ly: falta la tabla «Forma»")
    return fallos


def probar_bajo_que_se_mueve() -> list[str]:
    informe, _ = analizar(AQUI / "bajo-que-se-mueve.ly", compases=3)
    par = [h for h in informe.hallazgos if h.comprobacion == "paralelas"]
    fallos = []
    if not any("8.as paralelas" in h.mensaje and 1 in h.compases for h in par):
        fallos.append("no detectado en bajo-que-se-mueve.ly: 8.as con el bajo que salta (c. 1)")
    fallos += [f"falso positivo en bajo-que-se-mueve.ly: {h.mensaje}" for h in par
               if 2 in h.compases or 3 in h.compases]
    return fallos


def probar_repeticion_maestros() -> list[str]:
    """La tabla informativa «Repetición frente a los maestros» (`analisis_repeticion.py`, sin avisos) y el regreso
    del tema de `Economia.tema` medido en 8 compases: las pruebas de `test_repeticion.py` que pasan por el
    analizador."""
    from herramientas.pruebas import test_repeticion as tr
    return tr.probar_norma() + tr.probar_regreso_economia() + tr.probar_en_el_informe()


def probar_partitura_texto() -> list[str]:
    from herramientas.partitura_texto import generar
    texto = generar((AQUI / "dinamicas-desplazadas.ly").resolve(), None).read_text(encoding="utf-8")
    esperado = ["**c. 1**", "- Piano (m.d.): — 1 · [E4 G4] 1 ×2", "- Piano (m.i.): C2 3",
                "**c. 3**", "[E4 G4 C5] 3"]
    return [f"partitura_texto: falta «{e}»" for e in esperado if e not in texto]


def probar_anacrusa() -> list[str]:
    """Con `\\partial`, la anacrusa es el c. 0 (como en plan.toml): el cifrado del plan cae en su sitio, el
    comentario `% c. 0` (o el `% c. 1` de las partituras de antes) no es un desfase, el último compás que la
    compensa no es «incompleto» y la partitura en texto empieza en el c. 0. (16-12-2026, fricciones de m29.)"""
    import tomllib
    from herramientas.analisis_musical import Analisis
    from herramientas.analizar import Hallazgo, construir_partes, leer_eventos
    from herramientas.compilar import carpeta_salida
    from herramientas.partitura_texto import generar
    plan_p = AQUI / "anacrusa.toml"
    plan = tomllib.loads(plan_p.read_text(encoding="utf-8"))
    informe, carpeta = analizar(AQUI / "anacrusa.ly", None, False, plan)
    fallos = [f"anacrusa.ly: {h.nivel} [{h.comprobacion}] {h.mensaje}" for h in informe.hallazgos
              if h.nivel == "error" or h.comprobacion in ("armonía", "longitud", "comentario de compás")]
    if informe.compases != 4:
        fallos.append(f"anacrusa.ly: {informe.compases} compases (son 4 y la anacrusa)")
    tsv = carpeta_salida(AQUI / "anacrusa.ly") / "anacrusa.eventos.tsv"
    crudos = leer_eventos(tsv, anacrusa=False)
    if not any(e.compas == 1 and e.pos < 0 for e in crudos):
        fallos.append("anacrusa.ly: LilyPond ya no da la anacrusa en el c. 1 con posición negativa (revisar "
                      "normalizar_anacrusa)")
    ev = leer_eventos(tsv)
    a = Analisis(construir_partes(ev), ev, plan, Hallazgo)
    if abs(a.inicio.get(0, 99) + 0.75) > 1e-6 or a.compas_de(0.0) != 0 or a.compas_de(0.25) != 1:
        fallos.append(f"anacrusa.ly: el c. 0 debe empezar en −¾ y el c. 1 en ¼ (inicio {dict(list(a.inicio.items())[:2])})")
    if [s.cifrado for s in a.segmentos][:2] != ["V", "I"] or abs(a.segmentos[0].t) > 1e-6:
        fallos.append("anacrusa.ly: el V del plan debe caer en la anacrusa (t = 0) y el I en el c. 1")
    texto = generar((AQUI / "anacrusa.ly").resolve(), plan_p).read_text(encoding="utf-8")
    for e in ("**c. 0** · plan: `V`", "- Violín: B4 1", "## Sección A · melodía: violin", "**c. 1** · plan: `I`"):
        if e not in texto:
            fallos.append(f"partitura_texto con anacrusa: falta «{e}»")
    # La anacrusa melódica (solo el violín, negra en 6/8 con pulso ♩.): sin acorde que juzgar, y su segmento del plan
    # no invade el c. 1.
    plan = tomllib.loads((AQUI / "anacrusa-sola.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "anacrusa-sola.ly", None, False, plan)
    fallos += [f"anacrusa-sola.ly: {h.nivel} [{h.comprobacion}] {h.mensaje}" for h in informe.hallazgos
               if h.nivel == "error" or h.comprobacion in ("armonía", "longitud", "comentario de compás")]
    # El `\tempo` del primer instante llega con el compás por defecto (4/4): el c. 0 es de 6/8 igualmente.
    ev = leer_eventos(carpeta_salida(AQUI / "anacrusa-sola.ly") / "anacrusa-sola.eventos.tsv")
    a = Analisis(construir_partes(ev), ev, plan, Hallazgo)
    if abs(a.inicio.get(0, 99) + 0.5) > 1e-6 or abs(a.largo.get(0, 0) - 0.75) > 1e-6:
        fallos.append(f"anacrusa-sola.ly: el c. 0 debe ser un 6/8 que empieza en −½ (inicio {a.inicio.get(0)}, "
                      f"largo {a.largo.get(0)})")
    texto = generar((AQUI / "anacrusa-sola.ly").resolve(), AQUI / "anacrusa-sola.toml").read_text(encoding="utf-8")
    if "♩ = 168 (t. 3)" not in texto:
        fallos.append("partitura_texto de anacrusa-sola.ly: el tempo de la anacrusa de negra en 6/8 cae en el t. 3")
    return fallos


def probar_figura() -> list[str]:
    """[armonía] «notas ajenas en el 1.er tiempo»: la nota corta que va por grado a una nota del acorde en su pulso
    (paso o bordadura, acentuada o no) es figura; la larga o la que salta, ajena (16-12-2026, m29)."""
    import tomllib
    plan = tomllib.loads((AQUI / "figura-sembrada.toml").read_text(encoding="utf-8"))
    informe, _ = analizar(AQUI / "figura-sembrada.ly", None, False, plan)
    hallados = sorted(h.compases[0] for h in informe.hallazgos
                      if h.comprobacion == "armonía" and "notas ajenas" in h.mensaje)
    fallos = [] if hallados == [2, 3] else [f"figura-sembrada.ly: [armonía] notas ajenas en c. {hallados}, "
                                            f"se esperaba [2, 3] (el c. 1 es figura)"]
    if not any("No cuentan como ajenas 2 notas" in t for t in informe.tablas):
        fallos.append("figura-sembrada.ly: la tabla de armonía no cuenta las 2 figuras del c. 1")
    return fallos


def probar_cima_de_la_melodia_del_plan() -> list[str]:
    """La cima del clímax se mide en la voz que el plan da a la melodía en el clímax (16-12-2026, neoclásico de m29:
    con el canto en el piano, la «cima» salía Mi4 y «grave» porque el registro se comparaba con el violín de las
    otras secciones)."""
    from types import SimpleNamespace
    from herramientas.analisis_global import cima_reservada
    secciones = [{"id": "A", "inicio": 1, "fin": 8, "melodia": "violin", "funcion": "tema"},
                 {"id": "B", "inicio": 9, "fin": 12, "melodia": "piano", "funcion": "contraste"}]
    a = SimpleNamespace(plan={"secciones": secciones}, secciones=secciones,
                        inicio={c: (c - 1) * 0.5 for c in range(1, 13)})
    alturas = {c: [76, 79, 81, 84][c % 4] for c in range(1, 9)} | {9: 64, 10: 70, 11: 67, 12: 65}
    linea = [((c - 1) * 0.5, c * 0.5, m, c) for c, m in alturas.items()]
    ci = cima_reservada(a, linea, 10)
    if not ci or ci["registro"] != "agudo" or ci["cima"] != 70:
        return [f"cima del clímax en el piano: {ci and (ci['registro'], ci['cima'])}, se esperaba ('agudo', 70)"]
    return []


def probar_cadencia_torcida() -> list[str]:
    """`cad.neo-torcida`: la 7.ª del ♭II7 que sube a la tónica no es [séptima] en estilo neoclásico; en el romántico
    sí (16-12-2026, neoclásico de m29)."""
    import tomllib
    fallos = []
    for plan_p, esperados in (("cadencia-torcida.toml", set()), ("cadencia-torcida-romantico.toml", {3, 7})):
        plan = tomllib.loads((AQUI / plan_p).read_text(encoding="utf-8"))
        informe, _ = analizar(AQUI / "cadencia-torcida.ly", None, False, plan)
        hallados = {h.compases[0] for h in informe.hallazgos if h.comprobacion == "séptima"}
        if hallados != esperados:
            fallos.append(f"cadencia-torcida.ly con {plan_p}: [séptima] en c. {sorted(hallados)}, se esperaba "
                          f"{sorted(esperados)}")
    return fallos


def probar_carpetas_de_salida() -> list[str]:
    """Dos obras con ficheros del mismo nombre no comparten carpeta en salida/ (16-12-2026, m29: un compositor
    leyó el informe de otra obra; el evaluador y el ancla compartían caché por el nombre del .ly)."""
    from herramientas.compilar import RAIZ, SALIDA, carpeta_salida
    from herramientas.evaluador import _carpeta
    casos = {
        RAIZ / "obras/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile.ly": "2026-12-15-vals-del-ultimo-baile",
        RAIZ / "obras/2026-12-15-vals-del-ultimo-baile/bocetos.ly": "2026-12-15-vals-del-ultimo-baile",
        RAIZ / "obras/2026-12-15-vals-del-ultimo-baile/candidatos/tema-b.ly":
            "2026-12-15-vals-del-ultimo-baile__candidatos-tema-b",
        RAIZ / "obras/2026-12-14-tarantela-en-mi/candidatos/tema-b.ly": "2026-12-14-tarantela-en-mi__candidatos-tema-b",
        RAIZ / "examen/obras/m29/vals/vals.ly": "examen-m29-vals",
        RAIZ / "examen/obras/m29/vals/particella-a.ly": "examen-m29-vals-particella-a",
        RAIZ / "examen/obras/m29/neoclasico/candidatos/tema-b.ly": "examen-m29-neoclasico-candidatos-tema-b",
        RAIZ / "repertorio/corpus/bach/bach-air.ly": "bach-air",
    }
    fallos = [f"carpeta_salida({ly.relative_to(RAIZ).as_posix()}) = {carpeta_salida(ly).name}, se esperaba {e}"
              for ly, e in casos.items() if carpeta_salida(ly) != SALIDA / e]
    a = RAIZ / "examen/obras/m29/vals/candidatos/tema-b.ly"
    b = RAIZ / "examen/obras/m29/neoclasico/candidatos/tema-b.ly"
    if _carpeta(a) == _carpeta(b):
        fallos.append("evaluador: dos tema-b.ly de obras distintas comparten caché")
    return fallos


def probar_utilidades() -> list[str]:
    informe, _ = analizar(AQUI / "utilidades.ly", compases=2)
    return [f"utilidades.ly: {h.mensaje}" for h in informe.hallazgos]


def probar_plantillas() -> list[str]:
    plantillas = AQUI.parents[1] / ".claude" / "skills" / "compositor" / "plantillas"
    fallos = []
    for ly in sorted(plantillas.glob("*.ly")):
        informe, _ = analizar(ly, compases=4)
        fallos += [f"{ly.name}: {h.mensaje}" for h in informe.hallazgos]
    return fallos


def main() -> int:
    fallos = (probar_errores_sembrados() + probar_compas_roto() + probar_dinamicas_desplazadas()
              + probar_cifrados() + probar_armonia_sembrada() + probar_licencias_por_comprobacion()
              + probar_paralelas_por_pulso()
              + probar_oficio_sembrado() + probar_oficio_sembrado_2()
              + probar_global_sembrado() + probar_cadencias_sembradas() + probar_piano_socio()
              + probar_economia() + probar_banda_del_bajo() + probar_repeticion_por_escala()
              + probar_repeticion_con_paso() + probar_voz_interior()
              + probar_umbrales_por_caracter() + probar_gramatica_local() + probar_forma()
              + probar_bajo_que_se_mueve() + probar_repeticion_maestros()
              + probar_partitura_texto() + probar_anacrusa() + probar_figura() + probar_cima_de_la_melodia_del_plan() + probar_cadencia_torcida() + probar_carpetas_de_salida() + probar_utilidades() + probar_plantillas())
    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())

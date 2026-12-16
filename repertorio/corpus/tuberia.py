"""Tubería del corpus ampliado: de Mutopia a envoltorios, eventos y entradas de corpus.toml.

La lista de obras está en `repertorio/corpus/ampliado.toml` (una [[obra]] por movimiento). Para
cada una:

1. `bajar`: descarga la fuente de Mutopia en `repertorio/fuentes/<carpeta>/` (mutopia.py), busca
   Scheme peligroso (si aparece, la obra se descarta) y la convierte a 2.24 con convert-ly en
   `fuentes-convertidas/<carpeta>/` (preparar_fuentes.py).
2. `sondear`: incluye la fuente capturando sus partituras (corpus.ily: \\capturarPartituras) y
   lista cada partitura con sus pentagramas (nombre, instrumentName, contexto, alturas), su
   tonalidad, compás y tempo iniciales.
3. `envolver`: escribe `repertorio/corpus/<id>.ly`, que toma la partitura elegida, despliega las
   repeticiones y da a los pentagramas nombres canónicos (violin, violin1, viola, cello,
   piano-der, piano-izq).
   `reparar` (va siempre tras `envolver`): compila una sonda con la música plegada (auditar.py) y,
   si la fuente pone las repeticiones en una sola voz, las escribe con barras (\\bar ":|.") o con
   `\\repeat volta 1`, o si el manifiesto pide *da capo* (`da_capo`, `da_capo_bloques`), cambia
   `\\desplegar` por `\\desplegarTramos` con los tramos de la línea de tiempo plegada; si la música
   no trae `\\tempo` de metrónomo, pone el del manifiesto (`tempo_midi`), el del `\\midi` de la
   fuente o el de referencia (`\\ponerTempo`). Ver docs/investigacion/correccion-corpus.md.
4. `comprobar`: compila con el extractor de eventos y comprueba que salen compases, notas en
   todos los pentagramas y nombres que analizar.py reconoce.
5. `toml`: reescribe la sección generada de `repertorio/corpus.toml`.

    python -I repertorio/corpus/tuberia.py todo [id ...]        # los cinco pasos (y reparar)
    python -I repertorio/corpus/tuberia.py sondear <id>         # ver qué partituras y pentagramas hay

Las fuentes son datos no fiables: este script se ejecuta con `-I`, lee lo descargado como texto y
solo pasa a LilyPond las fuentes revisadas.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for p in (str(RAIZ), str(AQUI)):
    if p not in sys.path:
        sys.path.insert(0, p)

import mutopia  # noqa: E402
import preparar_fuentes as pf  # noqa: E402

LISTA = AQUI / "ampliado.toml"
CONVERTIDAS = AQUI / "fuentes-convertidas"
CORPUS_TOML = RAIZ / "repertorio" / "corpus.toml"
ESTADO = RAIZ / "repertorio" / "fuentes" / "_estado-ampliado.json"
MARCA_INI = "# >>> corpus ampliado: sección generada por repertorio/corpus/tuberia.py (no editar a mano)"
MARCA_FIN = "# <<< fin del corpus ampliado"

# Instrumentación → nombres de los pentagramas, en el orden habitual de la partitura.
PLANTILLAS = {
    "pf": ["piano-der", "piano-izq"],
    "vn-pf": ["violin", "piano-der", "piano-izq"],
    "vc-pf": ["cello", "piano-der", "piano-izq"],
    "cuarteto": ["violin1", "violin2", "viola", "cello"],
    "trio-cuerda": ["violin", "viola", "cello"],
    "cuarteto-pf": ["violin", "viola", "cello", "piano-der", "piano-izq"],
    "vc": ["cello"],
    "vn": ["violin"],
    "vn-bc": ["violin", "cello"],                 # violín y bajo continuo (el bajo, como violonchelo)
    "vn-bc-pf": ["violin", "piano-der", "piano-izq"],
}
MELODIA_BAJO = {
    "pf": (["piano-der"], ["piano-izq"]),
    "vn-pf": (["violin"], ["piano-izq"]),
    "vc-pf": (["cello"], ["piano-izq"]),
    "cuarteto": (["violin1"], ["cello"]),
    "trio-cuerda": (["violin"], ["cello"]),
    "cuarteto-pf": (["violin"], ["piano-izq"]),
    "vc": (["cello"], ["cello"]),
    "vn": (["violin"], ["violin"]),
    "vn-bc": (["violin"], ["cello"]),
    "vn-bc-pf": (["violin"], ["piano-izq"]),
}
NOMBRE_INST = {
    "pf": "piano solo", "vn-pf": "violín y piano", "vc-pf": "violonchelo y piano",
    "cuarteto": "cuarteto de cuerda", "trio-cuerda": "trío de cuerda", "cuarteto-pf": "cuarteto con piano",
    "vc": "violonchelo solo", "vn": "violín solo", "vn-bc": "violín y bajo continuo",
    "vn-bc-pf": "violín y bajo continuo realizado (piano)",
}
GRUPO_INST = {
    "pf": "ampliado-piano", "vn-pf": "ampliado-cuerda-piano", "vc-pf": "ampliado-cuerda-piano",
    "cuarteto-pf": "ampliado-cuerda-piano", "vn-bc-pf": "ampliado-cuerda-piano",
    "cuarteto": "ampliado-cuarteto", "trio-cuerda": "ampliado-cuarteto",
    "vc": "ampliado-cuerda-sola", "vn": "ampliado-cuerda-sola", "vn-bc": "ampliado-cuerda-piano",
}

NOTAS = ["do", "re", "mi", "fa", "sol", "la", "si"]
# (nombre 0-6, alteración en semitonos) → armadura (+ sostenidos, − bemoles)
MAYORES = {(0, 0): 0, (4, 0): 1, (1, 0): 2, (5, 0): 3, (2, 0): 4, (6, 0): 5, (3, 1): 6, (0, 1): 7,
           (3, 0): -1, (6, -1): -2, (2, -1): -3, (5, -1): -4, (1, -1): -5, (4, -1): -6, (0, -1): -7}
MENORES = {(5, 0): 0, (2, 0): 1, (6, 0): 2, (3, 1): 3, (0, 1): 4, (4, 1): 5, (1, 1): 6, (5, 1): 7,
           (1, 0): -1, (4, 0): -2, (0, 0): -3, (3, 0): -4, (6, -1): -5, (2, -1): -6, (5, -1): -7}


def lilypond() -> str:
    from herramientas.compilar import buscar_lilypond
    return buscar_lilypond()


def obras() -> list[dict]:
    return tomllib.loads(LISTA.read_text(encoding="utf-8"))["obra"]


def estado() -> dict:
    return json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}


def guardar_estado(e: dict) -> None:
    ESTADO.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")


# --------------------------------------------------------------------------- 1. bajar

def bajar(o: dict, est: dict) -> None:
    carpeta = o["carpeta"]
    dest = mutopia.FUENTES / carpeta
    if not dest.exists():
        mutopia.descargar(o["mutopia"], carpeta)
    hall = [h for h in mutopia.revisar(carpeta) if "(define, revisar a mano)" not in h]
    defines = [h for h in mutopia.revisar(carpeta) if "(define, revisar a mano)" in h]
    e = est.setdefault(carpeta, {})
    e["peligros"] = hall
    e["defines"] = defines
    if hall:
        print(f"{carpeta}: DESCARTADA por Scheme peligroso:\n   " + "\n   ".join(hall))
        return
    marca = f"{o['mutopia']}-v4"
    if not (CONVERTIDAS / carpeta).exists() or e.get("convertida") != marca:
        pf.convertir_carpeta(carpeta, heredar_version=True)
        e["convertida"] = marca
        print(f"{carpeta}: convertida")


# --------------------------------------------------------------------------- 2. sondear

def fichero_principal(o: dict) -> str:
    if o.get("fichero"):
        return o["fichero"]
    base = CONVERTIDAS / o["carpeta"]
    lys = sorted(list(base.rglob("*.ly")) + list(base.rglob("*.lyi")))
    textos = {f: f.read_text(encoding="utf-8", errors="replace") for f in lys}
    incluidos = set()
    for f, t in textos.items():
        for m in re.finditer(r'\\include\s+"([^"]+)"', t):
            incluidos.add((f.parent / m.group(1)).resolve())
            incluidos.add(m.group(1).rsplit("/", 1)[-1])
    cands = [f for f, t in textos.items() if re.search(r"\\(score|book)\s*\{", t)
             and f.resolve() not in incluidos and f.name not in incluidos]
    if not cands:
        cands = [f for f in lys if f.name not in incluidos]
    if not cands:
        raise RuntimeError("no encuentro el fichero principal")

    def preferencia(f: Path):
        n = f.stem.lower()
        return (0 if ("score" in n or "full" in n or "partitur" in n) else 1,
                1 if re.search(r"(piano|violin|cello|viola|part|-vn|-vc)", n) else 0, len(str(f)))
    return cands and sorted(cands, key=preferencia)[0].relative_to(base).as_posix()


COMPAT = r"""%% Compatibilidad con fuentes antiguas: \barNumberCheck no cuadra con las repeticiones
%% desplegadas, y unfold-repeats tenía un solo argumento (la música) antes de 2.24.
barNumberCheck = #(define-music-function (n) (integer?) (make-music 'SequentialMusic 'elements '()))
#(define corpus-unfold-repeats-2.24 unfold-repeats)
#(define (unfold-repeats . args)
   (if (= (length args) 1)
       (corpus-unfold-repeats-2.24 '() (car args))
       (apply corpus-unfold-repeats-2.24 args)))
"""


def _bloque_fuente(o: dict, inc: str) -> str:
    """El \\include de la fuente entre \\capturarPartituras y \\soltarPartituras y, si la obra lo pide,
    una partitura más hecha con una expresión de la fuente (`musica`: p. ej. una variable que la
    fuente solo imprime cuando es el fichero principal), que es entonces la elegida."""
    extra = ("\\score { " + o["musica"] + " \\layout { } }\n") if o.get("musica") else ""
    return "\\capturarPartituras\n\\include \"" + inc + "\"\n" + extra + "\\soltarPartituras\n"


def npart(o: dict, sonda: dict) -> int:
    return len(sonda["partituras"]) if o.get("musica") else o.get("partitura", 1)


CABECERA_SONDEO = r"""\version "2.24.0"
\include "../corpus.ily"
%(compat)s%(fuente)s#(let loop ((ss corpus-capturadas) (i 1))
   (if (pair? ss)
       (let* ((s (car ss)) (m (ly:score-music s)) (h (ly:score-header s))
              (campo (lambda (k) (if (and (module? h) (module-defined? h k)) (corpus-cadena (module-ref h k)) "")))
              (clave #f) (compas #f) (tempo #f) (reps 0))
         (let recorre ((x m))
           (let ((n (ly:music-property x 'name)))
             (cond ((and (not clave) (eq? n 'KeyChangeEvent) (ly:pitch? (ly:music-property x 'tonic)))
                    (let ((t (ly:music-property x 'tonic)))
                      (set! clave (list (ly:pitch-notename t) (* 2 (ly:pitch-alteration t))
                                        (apply + (map (lambda (p) (* 2 (cdr p))) (ly:music-property x 'pitch-alist)))))))
                   ((and (not compas) (eq? n 'TimeSignatureMusic))
                    (set! compas (list (ly:music-property x 'numerator) (ly:music-property x 'denominator))))
                   ((and (not tempo) (eq? n 'TempoChangeEvent))
                    (let ((u (ly:music-property x 'tempo-unit #f)))
                      (set! tempo (list (corpus-cadena (ly:music-property x 'text ""))
                                        (if (ly:duration? u) (exact->inexact (ly:moment-main (ly:duration-length u))) 0)
                                        (let ((c (ly:music-property x 'metronome-count 0))) (if (pair? c) (car c) c))))))
                   ((memq n '(VoltaRepeatedMusic UnfoldedRepeatedMusic PercentRepeatedMusic)) (set! reps (1+ reps)))))
           (for-each recorre (ly:music-property x 'elements))
           (let ((e (ly:music-property x 'element))) (if (ly:music? e) (recorre e))))
         (ly:message "PARTITURA\t~a\t~a\t~a\t~a\t~a\t~a\t~a\t~a\t~a" i (campo 'piece) (campo 'title) (campo 'subtitle)
                     clave compas tempo reps (exact->inexact (ly:moment-main (ly:music-length m))))
         (sondearPentagramas m)
         (loop (cdr ss) (1+ i)))))
"""


def sondear(o: dict) -> dict:
    inc = f"{o['carpeta']}/{fichero_principal(o)}"
    sonda = CONVERTIDAS / f"_sondeo-{o['id']}.ly"
    sonda.write_text(CABECERA_SONDEO % {"compat": COMPAT, "fuente": _bloque_fuente(o, inc)}, encoding="utf-8")
    r = subprocess.run([lilypond(), "-dno-print-pages", "-dbackend=null", "-o", str(CONVERTIDAS / "_sondeo"),
                        str(sonda)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       cwd=str(CONVERTIDAS))
    partituras, actual = [], None
    for linea in (r.stdout + r.stderr).splitlines():
        c = linea.split("\t")
        if c[0] == "PARTITURA":
            actual = {"n": int(c[1]), "piece": c[2], "title": c[3], "subtitle": c[4], "clave": c[5],
                      "compas": c[6], "tempo": c[7], "reps": int(c[8]), "redondas": float(c[9]), "pentagramas": []}
            partituras.append(actual)
        elif c[0] == "PENTAGRAMA" and actual is not None:
            actual["pentagramas"].append({"i": int(c[1]), "id": c[2], "pistas": c[3], "padre": c[4],
                                          "notas": int(c[5]), "media": float(c[6]), "min": int(c[7]),
                                          "max": int(c[8])})
    errores = [l for l in (r.stdout + r.stderr).splitlines() if "error" in l.lower()][:8]
    sonda.unlink(missing_ok=True)
    return {"fichero": inc, "partituras": partituras, "errores": errores}


# --------------------------------------------------------------------------- 3. envolver

RE_INST = [
    ("viola", r"viola(?!.*cell)|\balto\b|bratsche|\bvla\b|\bva\b"),
    ("cello", r"cello|violoncel|\bvc\b|'cello|basso|\bbass\b|continuo|violone"),
    ("violin", r"violin|violino|violine|violon(?!cel)|\bvn\b|\bvl\b|\bvln\b|\bv\.?\s*[12i]\b"),
    ("piano", r"piano|klavier|clavier|cembalo|harpsi|\bpf\b|upper|lower|\brh\b|\blh\b|right|left|"
              r"\bmd\b|\bmg\b|\bup\b|\bdown\b|droite|gauche|treble"),
]


def inst_de(p: dict) -> str | None:
    texto = f"{p['id']} {p['pistas']}".lower()
    if p["padre"] in ("PianoStaff", "GrandStaff") and not re.search(r"violin|cello|viola", texto):
        return "piano"
    for inst, rx in RE_INST:
        if re.search(rx, texto):
            return inst
    return None


def nombres(o: dict, sonda: dict) -> list[str]:
    """Nombres canónicos para los pentagramas de la partitura elegida, en orden de aparición."""
    if o.get("nombres"):
        return list(o["nombres"])
    part = sonda["partituras"][npart(o, sonda) - 1]
    plantilla = PLANTILLAS[o["inst"]]
    # pentagramas distintos (las reapariciones de un \context Staff = "x" no cuentan)
    vistos, unicos = set(), []
    for p in part["pentagramas"]:
        if p["id"] and p["id"] in vistos:
            continue
        vistos.add(p["id"])
        unicos.append(p)
    if not unicos:                         # la música no crea pentagramas: uno implícito
        return plantilla[:1]
    # las reapariciones suman sus notas al primero
    for p in part["pentagramas"]:
        if p["id"]:
            q = next(u for u in unicos if u["id"] == p["id"])
            if q is not p:
                q["notas"] += p["notas"]
    con_notas = [p for p in unicos if p["notas"] > 0]
    asignados = _asignar(con_notas, plantilla)
    salida, j = [], 0
    for p in unicos:
        if p["notas"] > 0:
            salida.append(asignados.pop(0))
        else:
            j += 1
            salida.append(f"vacio{j}")
    return salida


def _asignar(pents: list[dict], plantilla: list[str]) -> list[str]:
    insts = [inst_de(p) for p in pents]

    def clase(n):
        return "piano" if n.startswith("piano") else re.sub(r"\d", "", n)
    if len(pents) == len(plantilla) and all(insts) and sorted(insts) == sorted(clase(n) for n in plantilla):
        # todos reconocidos: se asignan por instrumento, en el orden en que aparecen
        cola = {k: [n for n in plantilla if clase(n) == k] for k in set(insts)}
        salida = [None if k == "piano" else cola[k].pop(0) for k in insts]
    elif len(pents) == len(plantilla):
        salida = [None if clase(n) == "piano" else n for n in plantilla]
    else:
        # Más pentagramas que la plantilla (un ossia, un pentagrama de dinámicas…): por orden, y
        # los sobrantes con un nombre que no se toma por instrumento.
        salida = [None if clase(n) == "piano" else n for n in plantilla][:len(pents)]
        salida += [f"extra{j}" for j in range(1, len(pents) - len(salida) + 1)]
    # piano: de agudo a grave, derecha e izquierda
    huecos = [i for i, n in enumerate(salida) if n is None]
    for k, i in enumerate(sorted(huecos, key=lambda i: -pents[i]["media"])):
        salida[i] = ["piano-der", "piano-izq"][k] if k < 2 else f"piano-{k + 1}"
    return salida


PLANTILLA_ENVOLTORIO = r"""\version "2.24.0"
%% Corpus ampliado: %(compositor)s, %(titulo)s.
%% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
%% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
%% tubería), captura sus partituras sin imprimirlas, toma la n.º %(n)d, despliega las
%% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
%% Fuente: %(url)s
%% Licencia: %(licencia)s
\include "corpus.ily"
\include "recortar.ly"
%(compat)s%(fuente)sfuente = \sinSaltos \desplegar \nombrarPentagramas #'(%(nombres)s) \partituraCapturada #%(n)d
\score { \fuente \layout { } \midi { } }
"""


def envolver(o: dict, sonda: dict) -> list[str]:
    ns = nombres(o, sonda)
    texto = PLANTILLA_ENVOLTORIO % {
        "compositor": o["compositor"], "titulo": o["titulo"], "n": npart(o, sonda),
        "url": f"https://www.mutopiaproject.org/cgibin/piece-info.cgi?id={o['mutopia']}",
        "licencia": o["_licencia"], "compat": COMPAT,
        "fuente": _bloque_fuente(o, "fuentes-convertidas/" + sonda["fichero"]), "nombres": " ".join(f'"{n}"' for n in ns)}
    (AQUI / f"{o['id']}.ly").write_text(texto, encoding="utf-8")
    return ns


# --------------------------------------------------------------------------- 3b. reparar

RE_FUENTE = re.compile(r"^fuente = \\sinSaltos \\desplegar \\nombrarPentagramas (.*)$", re.M)
FIGURAS = {"1": (0, 0), "2": (1, 0), "2.": (1, 1), "4": (2, 0), "4.": (2, 1), "8": (3, 0), "8.": (3, 1),
           "16": (4, 0)}


def _tempo_midi(o: dict, sonda_aud: dict, ly: Path) -> tuple[tuple[int, int, int], str] | None:
    """El \\tempo que hay que poner si la música no trae ninguno de metrónomo (el MIDI iría a negra =
    60): el del manifiesto (`tempo_midi = "4 = 72"`, con `tempo_midi_origen`) o, si no, el
    `tempo_negra` de referencia, que es también el que usan las medidas (corpus.toml): así el MIDI y
    las medidas van al mismo tempo y la corrección no cambia ningún `tempo_negra`. El \\tempo del
    \\midi de la fuente (lo pone el tipógrafo para su MIDI; la captura de la partitura lo perdía)
    solo se usa si no hay referencia, y se anota."""
    import auditar as au
    if any(t["cuenta"] not in ("", "#f") for t in sonda_aud["tempos"]):
        return None
    tf = au.tempo_de_la_fuente(ly)
    nota_tf = f"; el \\midi de la fuente dice {tf[0]} = {tf[1]}" if tf else ""
    if o.get("tempo_midi"):
        fig, cuenta = [x.strip() for x in o["tempo_midi"].split("=")]
        origen = o.get("tempo_midi_origen", "el campo `tempo_midi` del manifiesto") + nota_tf
    elif o.get("tempo_negra"):
        fig, cuenta = "4", str(o["tempo_negra"])
        origen = "el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo" + nota_tf + ")"
    elif tf:
        fig, cuenta = tf[0], str(tf[1])
        origen = "el \\midi de la fuente (no hay tempo de referencia)"
    else:
        return None
    log, puntillo = FIGURAS[fig]
    return (log, puntillo, int(cuenta)), f"{fig} = {cuenta}: {origen}"


def reparar(o: dict) -> dict:
    """Despliegue explícito por tramos (\\desplegarTramos), *da capo* y \\tempo, según lo que dice la
    fuente (auditar.py) y los campos del manifiesto (`da_capo`, `da_capo_bloques`,
    `da_capo_repeticiones`, `tramos_compases`, `repeticiones_barras`, `tempo_midi`). Rehace solo la
    línea `fuente = …` del envoltorio que escribió `envolver`."""
    import auditar as au
    ly = AQUI / f"{o['id']}.ly"
    texto = ly.read_text(encoding="utf-8")
    m = RE_FUENTE.search(texto)
    if not m:
        return {"error": "el envoltorio no tiene la línea `fuente = \\sinSaltos \\desplegar …` (¿ya reparado?)"}
    s = au.sonda(ly)
    if not s["ok"]:
        return {"error": "la sonda no compila: " + s.get("error", "")[-300:]}
    info: dict = {"repeticiones": len(s["repeticiones"]),
                  "barras": len([b for b in s["barras"] if not au._redundante(b, s["repeticiones"])])}
    ts, notas = au.tramos(s, da_capo=o.get("da_capo"), da_capo_bloques=o.get("da_capo_bloques"),
                          da_capo_repeticiones=o.get("da_capo_repeticiones", False),
                          tramos_compases=o.get("tramos_compases"), barras=o.get("repeticiones_barras", True))
    tp = _tempo_midi(o, s, ly)
    if ts is None and tp is None:
        return info | {"cambios": []}
    lineas = ["%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):"]
    resto = m.group(1)
    if ts is not None:
        lineas += [f"%%   - {n}" for n in notas]
        lineas.append("%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \\desplegarTramos")
        cuerpo = "\\desplegarTramos \\tramos \\nombrarPentagramas " + resto
        info["tramos"] = [[str(a), str(b)] for a, b in ts]
        info["da_capo"] = bool(o.get("da_capo") or o.get("da_capo_bloques"))
    else:
        cuerpo = "\\desplegar \\nombrarPentagramas " + resto
    if tp is not None:
        (lg, pt, cuenta), origen = tp
        lineas.append(f"%%   - la música no trae \\tempo de metrónomo (el MIDI iba a negra = 60): {origen}")
        cuerpo = f"\\ponerTempo #'({lg} {pt} {cuenta}) " + cuerpo
        info["tempo"] = origen
    nuevo = "\n".join(lineas) + "\n"
    if ts is not None:
        nuevo += "tramos = " + au.tramos_scheme(ts) + "\n"
    nuevo += "fuente = \\sinSaltos " + cuerpo
    ly.write_text(texto[:m.start()] + nuevo + texto[m.end():], encoding="utf-8")
    info["cambios"] = notas + ([info["tempo"]] if tp else [])
    return info


# --------------------------------------------------------------------------- 4. comprobar

def comprobar(o: dict) -> dict:
    from herramientas.analizar import construir_partes, leer_eventos
    from herramientas.compilar import compilar
    ly = AQUI / f"{o['id']}.ly"
    res = compilar(ly, eventos=True, audio=False)
    info = {"ok": res.ok, "mensajes": [f"{m.nivel}: {m.texto}" for m in res.mensajes][:6]}
    if not res.ok or res.eventos is None:
        info["error"] = (res.log or "")[-1500:]
        return info
    ev = leer_eventos(res.eventos)
    partes = construir_partes(ev)
    info["compases"] = max((e.compas for e in ev), default=0)
    info["partes"] = {p.pentagrama: [p.instrumento, len(p.notas)] for p in partes}
    info["redondas"] = max((e.t for e in ev), default=0)
    tempos = [e for e in ev if e.tipo == "tempo"]
    if tempos:
        t = tempos[0]
        try:
            info["metronomo"] = [float(t.valores[0]), float(t.valores[1])]
        except (ValueError, IndexError):
            pass
    problemas = []
    esperados = set(PLANTILLAS[o["inst"]]) if not o.get("nombres") else set(o["nombres"])
    nombres_ok = {p.pentagrama for p in partes if p.notas}
    for n in sorted(esperados - nombres_ok):
        if not n.startswith("extra"):
            problemas.append(f"falta el pentagrama {n} (o no tiene notas)")
    for p in partes:
        if p.instrumento is None and p.notas and not p.pentagrama.startswith("extra"):
            problemas.append(f"pentagrama sin instrumento reconocible: {p.pentagrama}")
    if info["compases"] < 8:
        problemas.append(f"muy pocos compases: {info['compases']}")
    mel, baj = MELODIA_BAJO[o["inst"]]
    if "piano-der" in info["partes"] and "piano-izq" in info["partes"]:
        der = [n.midi for n in next(p for p in partes if p.pentagrama == "piano-der").notas]
        izq = [n.midi for n in next(p for p in partes if p.pentagrama == "piano-izq").notas]
        if der and izq and sum(der) / len(der) < sum(izq) / len(izq):
            problemas.append("la mano derecha suena más grave que la izquierda: ¿pentagramas cruzados?")
    info["problemas"] = problemas
    return info


# --------------------------------------------------------------------------- 5. corpus.toml

def _tonalidad(clave: str) -> str | None:
    m = re.match(r"\((\d+) (-?\d+) (-?\d+)\)", clave or "")
    if not m:
        return None
    nombre, alt, arm = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if alt not in (-2, -1, 0, 1, 2):
        return None
    tono = NOTAS[nombre] + {-1: " bemol", 1: " sostenido", 0: ""}.get(alt, "")
    if MAYORES.get((nombre, alt)) == arm:
        return f"{tono} mayor"
    if MENORES.get((nombre, alt)) == arm:
        return f"{tono} menor"
    return None


def _pulso(compas: str) -> str | None:
    m = re.match(r"\((\d+) (\d+)\)", compas or "")
    if not m:
        return None
    n, d = int(m.group(1)), int(m.group(2))
    if d == 4:
        return "2." if n == 6 else "4"
    if d == 2:
        return "2"
    if d == 8:
        return "4." if n % 3 == 0 else "8"
    if d == 16:
        return "8." if n % 3 == 0 else "16"
    return "4"


def _q(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def entrada_toml(o: dict, sonda: dict, info: dict) -> str:
    part = sonda["partituras"][npart(o, sonda) - 1]
    ton = o.get("tonalidad") or _tonalidad(part["clave"])
    pulso = o.get("pulso") or _pulso(part["compas"]) or "4"
    mel, baj = MELODIA_BAJO[o["inst"]]
    if o.get("nombres"):
        mel, baj = o.get("melodia", mel), o.get("bajo", baj)
    # Tempo: el metrónomo de la fuente si lo tiene (y es verosímil); si no, el de ampliado.toml.
    tempo_negra, tempo_txt = o.get("tempo_negra"), o["tempo"] if o["tempo"] != "—" else ""
    if info.get("metronomo"):
        cuenta, unidad = info["metronomo"]
        fuente_negra = cuenta * unidad * 4 if cuenta and unidad else 0
        # Muchas fuentes ponen un \tempo solo para el MIDI: si está muy lejos de la referencia
        # (más de 1,4 veces), se queda la referencia.
        lejos = tempo_negra and fuente_negra and max(fuente_negra, tempo_negra) / min(fuente_negra, tempo_negra) > 1.4
        puesto = (o.get("_reparacion") or {}).get("tempo", "")
        if puesto and "no hay tempo de referencia" in puesto:
            # El \tempo lo puso reparar con el \midi de la fuente, solo para el MIDI: no es una
            # referencia contrastada, así que no se convierte en `tempo_negra`.
            tempo_txt = (tempo_txt + " " if tempo_txt else "") + \
                f"(sin tempo de referencia; el MIDI va al \\midi de la fuente, {puesto.split(':', 1)[0]})"
        elif puesto and "`tempo_negra`" in puesto:
            tempo_txt = (tempo_txt + ", " if tempo_txt else "") + \
                f"negra = {tempo_negra} (referencia habitual; la partitura no trae metrónomo y la tubería lo pone en el MIDI)"
        elif 20 <= fuente_negra <= 320 and not lejos:
            tempo_negra = round(cuenta * unidad * 4)
            figura = {0.25: "negra", 0.375: "negra con puntillo", 0.5: "blanca", 0.75: "blanca con puntillo",
                      0.125: "corchea", 0.1875: "corchea con puntillo", 1.0: "redonda"}.get(unidad, f"{unidad} redonda")
            de_donde = puesto.split(": ", 1)[-1] if puesto else "metrónomo de la fuente"
            tempo_txt = (tempo_txt + ", " if tempo_txt else "") + f"{figura} = {cuenta:g} ({de_donde})"
        else:
            tempo_txt = (tempo_txt + ", " if tempo_txt else "") + f"negra ≈ {tempo_negra} (referencia habitual; " \
                f"la fuente dice negra = {fuente_negra:g}, que no se toma)"
    elif tempo_negra:
        tempo_txt = (tempo_txt + ", " if tempo_txt else "") + f"negra ≈ {tempo_negra} (referencia habitual)"
    grupos = [GRUPO_INST[o["inst"]], f"ampliado-{o['caracter']}"] + list(o.get("grupos", []))
    lineas = ["[[pieza]]", f"id = {_q(o['id'])}", f"titulo = {_q(o['titulo'])}",
              f"compositor = {_q(o['compositor'])}", f"ly = {_q('repertorio/corpus/' + o['id'] + '.ly')}",
              "grupos = [" + ", ".join(_q(g) for g in grupos) + "]",
              f"tonalidad = {_q(ton or 'do mayor')}" + ("" if ton else "   # (sin deducir: revisar)"),
              f"pulso = {_q(pulso)}",
              "melodia = [" + ", ".join(_q(x) for x in mel) + "]",
              "bajo = [" + ", ".join(_q(x) for x in baj) + "]",
              f"caracter = {_q(o['caracter'])}", f"tipo = {_q(o['tipo'])}",
              f"tempo = {_q(tempo_txt)}"]
    if tempo_negra:
        lineas.append(f"tempo_negra = {round(tempo_negra)}")
    if o.get("compases"):
        lineas.append(f"compases = {_q(o['compases'])}")
    rep = o.get("_reparacion") or {}
    if rep.get("da_capo"):
        frag = "completo, con las repeticiones y el da capo desplegados"
    elif rep and not rep.get("repeticiones") and not rep.get("barras"):
        frag = "completo, sin repeticiones en la fuente"
    else:
        frag = "completo, con las repeticiones desplegadas"
    lineas += [f"instrumentacion = {_q(NOMBRE_INST[o['inst']])}",
               f"fragmento = {_q(frag + ' (' + str(info.get('compases', '?')) + ' c.)')}",
               f"fuente = {_q('https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=' + str(o['mutopia']) + ' (' + o['_fuente_ed'] + ')')}",
               f"licencia = {_q(o['_licencia'])}"]
    return "\n".join(lineas)


def licencia_es(texto: str, mantenedor: str) -> str:
    t = texto.strip()
    if t.lower().startswith("public domain"):
        return "Dominio público"
    m = re.search(r"Attribution(-ShareAlike)? (\d\.\d)", t)
    if m:
        tipo = "CC BY-SA" if m.group(1) else "CC BY"
        return f"{tipo} {m.group(2)} (atribución: {mantenedor}, Mutopia Project)"
    return t


def escribir_toml(entradas: list[str]) -> None:
    texto = CORPUS_TOML.read_text(encoding="utf-8")
    if MARCA_INI in texto:
        texto = texto[:texto.index(MARCA_INI)].rstrip() + "\n"
    texto += ("\n" + MARCA_INI + "\n#\n"
              "# Corpus ampliado (docs/investigacion/corpus-ampliado.md): obras y movimientos completos de\n"
              "# Mutopia, con las repeticiones desplegadas. La lista de partida, con el carácter, el tipo y el\n"
              "# tempo de cada una, está en repertorio/corpus/ampliado.toml; los envoltorios, en\n"
              "# repertorio/corpus/<id>.ly. `tempo_negra`: el metrónomo de la fuente si lo tiene y no se\n"
              "# aparta más de 1,4 veces del de ampliado.toml (una interpretación de referencia habitual); si\n"
              "# no, este (el campo `tempo` lo explica).\n#\n"
              "# Grupos: ampliado-piano, ampliado-cuerda-piano, ampliado-cuarteto, ampliado-cuerda-sola y\n"
              "# ampliado-<caracter> (lento, moderado, rapido).\n\n"
              + "\n\n".join(entradas) + "\n\n" + MARCA_FIN + "\n")
    CORPUS_TOML.write_text(texto, encoding="utf-8")


# --------------------------------------------------------------------------- CLI

def _meta(o: dict) -> dict:
    j = mutopia.FUENTES / o["carpeta"] / "_mutopia.json"
    m = json.loads(j.read_text(encoding="utf-8")) if j.exists() else {}
    rdf = next((mutopia.FUENTES / o["carpeta"]).glob("*.rdf"), None)
    mant = ""
    if rdf:
        mm = re.search(r"<mp:maintainer>([^<]*)</mp:maintainer>", rdf.read_text(encoding="utf-8", errors="replace"))
        mant = mm.group(1) if mm else ""
    o["_licencia"] = licencia_es(m.get("licencia", "?"), mant or "?")
    o["_fuente_ed"] = (m.get("fuente") or "edición sin indicar").strip()[:90] + (f"; tip. {mant}" if mant else "")
    return o


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not argv:
        print(__doc__)
        return 1
    orden, ids = argv[0], set(argv[1:])
    lista = [o for o in obras() if not ids or o["id"] in ids]
    est = estado()
    if orden in ("bajar", "todo"):
        for o in lista:
            try:
                bajar(o, est)
            except Exception as e:                        # noqa: BLE001
                est.setdefault(o["carpeta"], {})["error_bajar"] = repr(e)
                print(f"{o['id']}: no se pudo bajar: {e!r}")
            guardar_estado(est)
    validas = [o for o in lista if not o.get("descartar") and not est.get(o["carpeta"], {}).get("peligros")
               and (CONVERTIDAS / o["carpeta"]).exists()]
    if orden in ("sondear", "todo", "envolver"):
        def _s(o):
            try:
                return o["id"], sondear(o)
            except Exception as e:                        # noqa: BLE001
                return o["id"], {"error": repr(e), "partituras": []}
        with ThreadPoolExecutor(6) as ex:
            for i, s in ex.map(_s, validas):
                est.setdefault("_sondeos", {})[i] = s
        guardar_estado(est)
        if orden == "sondear":
            for o in validas:
                s = est["_sondeos"][o["id"]]
                print(f"== {o['id']} ({s.get('fichero')}) {s.get('error', '')}")
                for e in s.get("errores", []):
                    print("   ! " + e[:160])
                for p in s["partituras"]:
                    print(f"  [{p['n']}] {p['piece'] or p['title']} {p['subtitle']} | clave {p['clave']} compás "
                          f"{p['compas']} tempo {p['tempo']} | rep {p['reps']} | {p['redondas']:.0f} redondas")
                    for q in p["pentagramas"]:
                        print(f"      {q['i']}. id={q['id']!r} pistas={q['pistas']!r} padre={q['padre']} "
                              f"notas={q['notas']} media={q['media']:.0f} [{q['min']}–{q['max']}]")
    if orden in ("envolver", "todo"):
        for o in validas:
            s = est["_sondeos"].get(o["id"], {})
            n = npart(o, s) if s.get("partituras") else o.get("partitura", 1)
            if not s.get("partituras") or n > len(s["partituras"]):
                est.setdefault("_fallos", {})[o["id"]] = f"sondeo sin la partitura {n}: {s.get('errores') or s.get('error')}"
                print(f"{o['id']}: sondeo sin la partitura {n}")
                continue
            ns = envolver(_meta(o), s)
            print(f"{o['id']}: {' '.join(ns)}")
        guardar_estado(est)
    if orden in ("reparar", "envolver", "todo"):
        envueltas = [o for o in validas if (AQUI / f"{o['id']}.ly").exists()]

        def _r(o):
            try:
                return o["id"], reparar(o)
            except Exception as e:                        # noqa: BLE001
                return o["id"], {"error": repr(e)}
        with ThreadPoolExecutor(4) as ex:
            for i, info in ex.map(_r, envueltas):
                previo = est.setdefault("_reparaciones", {}).get(i)
                if info.get("error") and "ya reparado" in info["error"] and previo:
                    continue
                est["_reparaciones"][i] = info
                if info.get("cambios") or info.get("error"):
                    print(f"{i}: " + ("; ".join(info.get("cambios", [])) or info.get("error", "")), flush=True)
        guardar_estado(est)
    if orden in ("comprobar", "todo"):
        envueltas = [o for o in validas if (AQUI / f"{o['id']}.ly").exists()]

        def _c(o):
            try:
                return o["id"], comprobar(o)
            except Exception as e:                        # noqa: BLE001
                return o["id"], {"ok": False, "error": repr(e)}
        with ThreadPoolExecutor(4) as ex:
            for i, info in ex.map(_c, envueltas):
                est.setdefault("_comprobaciones", {})[i] = info
                marca = "OK " if info.get("ok") and not info.get("problemas") else "!! "
                print(f"{marca}{i}: {info.get('compases', '?')} c.; "
                      + ", ".join(f"{k}={v[1]}" for k, v in info.get("partes", {}).items())
                      + ("; " + "; ".join(info.get("problemas", [])) if info.get("problemas") else "")
                      + ("" if info.get("ok") else f"; NO COMPILA {info.get('error', '')[-300:]}"), flush=True)
        guardar_estado(est)
    if orden in ("toml", "todo"):
        entradas = []
        for o in obras():
            info = est.get("_comprobaciones", {}).get(o["id"])
            s = est.get("_sondeos", {}).get(o["id"])
            if o.get("descartar") or not info or not info.get("ok") or info.get("problemas") or not s:
                continue
            o["_reparacion"] = est.get("_reparaciones", {}).get(o["id"])
            entradas.append(entrada_toml(_meta(o), s, info))
        escribir_toml(entradas)
        print(f"corpus.toml: {len(entradas)} obras en la sección del corpus ampliado")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

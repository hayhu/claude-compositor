"""Pruebas del canon de reglas (`references/reglas.toml`) y de lo que depende de él.

    python -m herramientas.pruebas.test_canon              # comprobar
    python -m herramientas.pruebas.test_canon --regenerar  # reescribir los bloques del canon en los paquetes

Comprueba:
- que el TOML es válido, sin ids repetidos y con valores admitidos (escala, carácter, solidez, fases);
- que las fuentes existen;
- que cada umbral de herramientas/ citado por una regla tiene el valor anotado (y, si la relación es «igual»,
  que la cifra de la regla lo dice);
- que todo id citado entre comillas invertidas en la skill y en el crítico existe en el canon;
- que los bloques generados de los paquetes de lectura están al día (las reglas de un estilo, con `estilo`, no
  entran en los paquetes: las cita su ficha `references/estilos/<estilo>.md`, que debe existir y citarlas todas);
- que ninguna cifra vigilada se repite fuera del canon;
- los presupuestos de lectura (SKILL.md ≤ 500 líneas, paquete ≤ 800, lectura por obra ≤ 2.000);
- que el plan modelo del validador (`artefactos/plan.toml`) es el modelo lento.
"""

from __future__ import annotations

import importlib
import re
import sys
import textwrap
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SKILL = RAIZ / ".claude" / "skills" / "compositor"
CANON = SKILL / "references" / "reglas.toml"
PAQUETES = SKILL / "references" / "paquetes"
ESTILOS = SKILL / "references" / "estilos"
CRITICO = RAIZ / ".claude" / "agents" / "critico-musical.md"

ESCALAS = {"nota", "compas", "frase", "seccion", "regreso", "obra"}
CARACTERES = {"todos", "lento", "lento-canto", "rapido"}
SOLIDEZ = {"S", "H", "P"}
FASES = {f"F{i}" for i in range(12)}
FAMILIAS = {"proc", "eleg", "forma", "rep", "tema", "mel", "duo", "bajo", "arm", "cad", "tex", "piano", "sup",
            "clim", "coda", "tempo", "reg", "eng", "mod"}
RELACIONES = {"igual", "alarma"}

NOMBRE_FASE = {
    "F0": "F0 · Encargo", "F1": "F1 · Investigación", "F2": "F2 · Concepto", "F3": "F3 · Forma",
    "F4": "F4 · Armonía y bajo (el dúo)", "F5": "F5 · Tema y candidatos", "F6": "F6 · Particella y textura",
    "F7": "F7 · Escritura", "F8": "F8 · Análisis", "F9": "F9 · Crítica y revisión", "F10": "F10 · Entrega",
    "F11": "F11 · Escucha",
}
ANCHO = 116  # ancho de línea del bloque generado
CARACTER_PAQUETE = {"lento": {"todos", "lento", "lento-canto"}, "rapido": {"todos", "rapido"}}

# Presupuestos de lectura (líneas).
MAX_SKILL = 500
MAX_PAQUETE = 800
MAX_POR_OBRA = 2000
LECTURA_POR_OBRA = [  # además del paquete y el plan modelo de su carácter
    SKILL / "SKILL.md",
    SKILL / "references" / "lilypond-convenciones.md",
    RAIZ / "memoria" / "errores-frecuentes.md",
    RAIZ / "memoria" / "perfil-gusto.md",
]

# Ficheros donde se buscan ids citados y cifras repetidas.
EXCLUIR_DIRS = {"lecturas", "adn", "modelos", "paquetes"}

# Cifras vigiladas: solo pueden aparecer en el canon (y en los bloques generados de los paquetes). El texto de
# los demás ficheros cita el id.
VIGILADAS = [
    (r"2 veces en 32", "rep.densidad"),
    (r"3,5 ritmos", "sup.suelos-rapido"),
    (r"≥ ?2,5 c(\.|omp)", "tex.figura"),
    (r"socio[^.\n]{0,30}≥ ?25 ?%", "piano.socio"),
    (r"0,27", "piano.voz-interior"),
    (r"≤ ?2 ideas", "forma.economia"),
    (r"♩\.? ?= ?1(4[5-9]|[5-9]\d)", "tempo.techo"),
    (r"2 ?[–-] ?0 gana|gana 2 ?[–-] ?0|gana[^.\n]{0,20}\(J2, 2 ?[–-] ?0\)", "eleg.veredicto"),
]


def _fallo(errores: list[str], texto: str) -> None:
    errores.append(texto)


# --------------------------------------------------------------------------- carga


def cargar() -> dict:
    return tomllib.loads(CANON.read_text(encoding="utf-8"))


def _valor_constante(fichero: str, ruta: str):
    modulo = "herramientas." + Path(fichero).stem
    obj = importlib.import_module(modulo)
    partes = ruta.split(".")
    valor = getattr(obj, partes[0])
    for clave in partes[1:]:
        valor = valor[clave]
    return valor


def _formas(valor) -> list[str]:
    """Maneras de escribir un número en la cifra de una regla."""
    v = float(valor)
    formas = set()
    if v == int(v):
        formas.add(str(int(v)))
    formas.add(f"{v:g}".replace(".", ","))
    formas.add(f"{v:.2f}".replace(".", ","))
    if 0 < v < 1:
        pct = v * 100
        if abs(pct - round(pct)) < 1e-9:
            formas.add(str(int(round(pct))))
    return sorted(formas)


def _iguales(a, b) -> bool:
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_iguales(x, y) for x, y in zip(a, b))
    return abs(float(a) - float(b)) < 1e-9


# --------------------------------------------------------------------------- comprobaciones


def comprobar_canon(canon: dict, errores: list[str]) -> list[dict]:
    reglas = canon.get("regla", [])
    if not reglas:
        _fallo(errores, "el canon no tiene reglas")
    vistos: set[str] = set()
    for r in reglas:
        ident = r.get("id", "")
        donde = f"[{ident or '?'}]"
        if not re.fullmatch(r"[a-z]+\.[a-z0-9-]+", ident):
            _fallo(errores, f"{donde} id mal formado")
        elif ident.split(".")[0] not in FAMILIAS:
            _fallo(errores, f"{donde} familia desconocida")
        if ident in vistos:
            _fallo(errores, f"{donde} id repetido")
        vistos.add(ident)
        for campo in ("enunciado", "escala", "caracter", "solidez", "fuente", "fases"):
            if not r.get(campo):
                _fallo(errores, f"{donde} falta «{campo}»")
        if "cifra" not in r or "aviso" not in r:
            _fallo(errores, f"{donde} falta «cifra» o «aviso» (pueden ir vacíos)")
        if r.get("escala") not in ESCALAS:
            _fallo(errores, f"{donde} escala «{r.get('escala')}» no admitida")
        if r.get("caracter") not in CARACTERES:
            _fallo(errores, f"{donde} carácter «{r.get('caracter')}» no admitido")
        if r.get("solidez") not in SOLIDEZ:
            _fallo(errores, f"{donde} solidez «{r.get('solidez')}» no admitida")
        for f in r.get("fases", []):
            if f not in FASES:
                _fallo(errores, f"{donde} fase «{f}» no admitida")
        for fuente in r.get("fuente", []):
            if not (RAIZ / fuente).exists():
                _fallo(errores, f"{donde} la fuente {fuente} no existe")
        if "estilo" in r:
            ficha = ESTILOS / f"{r['estilo']}.md"
            if not ficha.is_file():
                _fallo(errores, f"{donde} el estilo «{r['estilo']}» no tiene ficha en references/estilos/")
            elif f"`{ident}`" not in ficha.read_text(encoding="utf-8"):
                _fallo(errores, f"{donde} la ficha {ficha.name} no cita la regla")
        for u in r.get("umbral", []):
            comprobar_umbral(r, u, errores)
    return reglas


def comprobar_umbral(regla: dict, u: dict, errores: list[str]) -> None:
    donde = f"[{regla['id']}] umbral {u.get('ruta') or u.get('patron')}"
    fichero = RAIZ / u.get("fichero", "")
    if not fichero.is_file():
        _fallo(errores, f"{donde}: no existe {u.get('fichero')}")
        return
    if u.get("relacion") not in RELACIONES:
        _fallo(errores, f"{donde}: relación «{u.get('relacion')}» no admitida")
    if "patron" in u:
        if u["patron"] not in fichero.read_text(encoding="utf-8"):
            _fallo(errores, f"{donde}: el texto ya no está en {u['fichero']}")
    else:
        try:
            real = _valor_constante(u["fichero"], u["ruta"])
        except (AttributeError, KeyError, ImportError) as e:
            _fallo(errores, f"{donde}: no se puede leer ({e!r})")
            return
        if not _iguales(real, u["valor"]):
            _fallo(errores, f"{donde}: herramientas dice {real!r} y el canon {u['valor']!r}")
    if u.get("relacion") == "igual" and not isinstance(u["valor"], list):
        if not any(forma in regla.get("cifra", "") for forma in _formas(u["valor"])):
            _fallo(errores, f"{donde}: la cifra de la regla no dice {u['valor']}")


def ficheros_skill() -> list[Path]:
    lista = []
    for p in sorted(SKILL.rglob("*.md")):
        if EXCLUIR_DIRS & set(p.relative_to(SKILL).parts):
            continue
        lista.append(p)
    lista.append(CRITICO)
    return lista


RE_CITA = re.compile(r"`((?:" + "|".join(sorted(FAMILIAS)) + r")\.(?!(?:md|py|toml|ly|json|txt)`)[a-z0-9-]+)`")


def comprobar_citas(ids: set[str], errores: list[str]) -> int:
    n = 0
    for p in ficheros_skill() + sorted(PAQUETES.glob("*.md")):
        for m in RE_CITA.finditer(p.read_text(encoding="utf-8")):
            n += 1
            if m.group(1) not in ids:
                _fallo(errores, f"{p.relative_to(RAIZ)} cita `{m.group(1)}`, que no está en el canon")
    return n


def comprobar_vigiladas(errores: list[str]) -> None:
    for p in ficheros_skill():
        texto = p.read_text(encoding="utf-8")
        for patron, ident in VIGILADAS:
            m = re.search(patron, texto)
            if m:
                _fallo(errores, f"{p.relative_to(RAIZ)} repite la cifra «{m.group(0)}»: cita `{ident}`")


# --------------------------------------------------------------------------- paquetes


INICIO = "<!-- canon:inicio {car} (generado desde reglas.toml; no editar a mano) -->"
FIN = "<!-- canon:fin -->"


def bloque(reglas: list[dict], car: str) -> str:
    admitidos = CARACTER_PAQUETE[car]
    por_fase: dict[str, list[dict]] = {}
    for r in reglas:
        if r["caracter"] in admitidos and "estilo" not in r:
            primera = min(r["fases"], key=lambda f: int(f[1:]))
            por_fase.setdefault(primera, []).append(r)
    lineas = [INICIO.format(car=car), ""]
    for fase in sorted(por_fase, key=lambda f: int(f[1:])):
        lineas.append(f"#### Reglas que entran en {NOMBRE_FASE[fase]}")
        lineas.append("")
        for r in por_fase[fase]:
            partes = [f"- `{r['id']}` ({r['escala']}, {r['solidez']}"
                      + (f", {r['caracter']}" if r["caracter"] != "todos" else "") + f") {r['enunciado']}"]
            if r["cifra"]:
                partes.append(f"**Cifra:** {r['cifra']}.")
            if r["aviso"]:
                partes.append(f"*Aviso:* {r['aviso']}.")
            if r.get("mala_lectura"):
                partes.append(f"*Mala lectura:* {r['mala_lectura']}.")
            lineas.extend(textwrap.wrap(" ".join(partes), ANCHO, subsequent_indent="  ",
                                        break_long_words=False, break_on_hyphens=False))
        lineas.append("")
    lineas.append(FIN)
    return "\n".join(lineas)


def comprobar_paquetes(reglas: list[dict], errores: list[str], regenerar: bool) -> None:
    for car in CARACTER_PAQUETE:
        p = PAQUETES / f"{car}.md"
        if not p.is_file():
            _fallo(errores, f"falta el paquete {p.relative_to(RAIZ)}")
            continue
        texto = p.read_text(encoding="utf-8")
        inicio = INICIO.format(car=car)
        a, b = texto.find(inicio), texto.find(FIN)
        if a < 0 or b < 0:
            _fallo(errores, f"{p.name}: faltan las marcas del bloque del canon")
            continue
        nuevo = bloque(reglas, car)
        actual = texto[a:b + len(FIN)]
        if actual != nuevo:
            if regenerar:
                p.write_text(texto[:a] + nuevo + texto[b + len(FIN):], encoding="utf-8", newline="\n")
                print(f"regenerado {p.relative_to(RAIZ)}")
            else:
                _fallo(errores, f"{p.name}: el bloque del canon está desfasado (--regenerar)")


def lineas(p: Path) -> int:
    return len(p.read_text(encoding="utf-8").splitlines())


def comprobar_presupuestos(errores: list[str]) -> dict[str, int]:
    totales = {}
    n_skill = lineas(SKILL / "SKILL.md")
    if n_skill > MAX_SKILL:
        _fallo(errores, f"SKILL.md tiene {n_skill} líneas (máximo {MAX_SKILL})")
    base = sum(lineas(p) for p in LECTURA_POR_OBRA)
    for car in CARACTER_PAQUETE:
        paquete = PAQUETES / f"{car}.md"
        plan = SKILL / "artefactos" / f"plan-{car}.toml"
        if not paquete.is_file() or not plan.is_file():
            continue
        n_paq = lineas(paquete)
        if n_paq > MAX_PAQUETE:
            _fallo(errores, f"{paquete.name} tiene {n_paq} líneas (máximo {MAX_PAQUETE})")
        totales[car] = base + n_paq + lineas(plan)
        if totales[car] > MAX_POR_OBRA:
            _fallo(errores, f"lectura por obra ({car}): {totales[car]} líneas (máximo {MAX_POR_OBRA})")
    return totales


def comprobar_planes(errores: list[str]) -> None:
    from herramientas.validar_plan import validar

    artefactos = SKILL / "artefactos"
    for nombre in ("plan-lento.toml", "plan-rapido.toml"):
        p = artefactos / nombre
        if not p.is_file():
            _fallo(errores, f"falta {nombre}")
            continue
        r = validar(tomllib.loads(p.read_text(encoding="utf-8")))
        if r.errores:
            _fallo(errores, f"{nombre}: {len(r.errores)} errores del validador: {r.errores[0]}")
    lento, modelo = artefactos / "plan-lento.toml", artefactos / "plan.toml"
    if lento.is_file() and modelo.is_file():
        if tomllib.loads(lento.read_text(encoding="utf-8")) != tomllib.loads(modelo.read_text(encoding="utf-8")):
            _fallo(errores, "artefactos/plan.toml no es igual a plan-lento.toml")


# --------------------------------------------------------------------------- principal


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    regenerar = "--regenerar" in argv
    errores: list[str] = []
    try:
        canon = cargar()
    except (OSError, tomllib.TOMLDecodeError) as e:
        print(f"FALLO: el canon no se puede leer: {e}")
        return 1
    reglas = comprobar_canon(canon, errores)
    ids = {r["id"] for r in reglas}
    citas = comprobar_citas(ids, errores)
    comprobar_vigiladas(errores)
    comprobar_paquetes(reglas, errores, regenerar)
    totales = comprobar_presupuestos(errores)
    comprobar_planes(errores)
    if errores:
        for e in errores:
            print(f"FALLO: {e}")
        return 1
    umbrales = sum(len(r.get("umbral", [])) for r in reglas)
    lectura = ", ".join(f"{c} {n}" for c, n in totales.items())
    print(f"OK: {len(reglas)} reglas, {umbrales} umbrales comprobados, {citas} citas; lectura por obra: {lectura}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Tubería de las referencias del examen de encargos (examen/README.md, §3): la de tuberia.py con otra lista,
otro manifiesto y una fuente más, OpenScore Lieder (CC0).

    python -I repertorio/corpus/examen_refs.py todo [id ...]      # bajar, sondear, envolver, reparar, comprobar, toml
    python -I repertorio/corpus/examen_refs.py sondear <id>

Lista de partida: `repertorio/corpus/examen-lista.toml`. Manifiesto: `repertorio/corpus-examen.toml`, apartado de
`corpus.toml` y de `corpus-anclas.toml` A PROPÓSITO: ninguna calibración, ancla, ADN ni ejemplo de J2 lo lee (las
referencias del examen no pueden entrar en lo que lee el compositor; `python -m herramientas.examen independencia`).
Estado: `repertorio/fuentes/_estado-examen.json`. Los envoltorios van a `repertorio/corpus/<id>.ly` (prefijo `examen-`).

Fuentes:
- Mutopia (`mutopia = <id>`): como tuberia.py (mutopia.py descargar; solo dominio público, CC0, CC BY, CC BY-SA).
- OpenScore Lieder (`openscore = "<ruta del repositorio>/lc<id>.mxl"`), CC0: se baja el MusicXML comprimido de
  raw.githubusercontent.com/OpenScore/Lieder (y nada más), en una carpeta nueva de `repertorio/fuentes/`; se extrae
  solo el .xml/.musicxml (sin rutas absolutas ni `..`) y se convierte con `musicxml2ly` (el de LilyPond 2.24.4, con su
  Python y `-I`). Del .ly generado se quitan los textos que no son indicaciones musicales (direcciones web,
  dedicatorias, «Voice», «Strophe»…: delatarían la obra) y, como todo lo descargado, se revisa su Scheme
  (mutopia.revisar) antes de compilarlo.

Mismas normas de seguridad que tuberia.py: lo descargado se lee como texto, si el Scheme es peligroso la obra se descarta
y este script corre con `-I`.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import urllib.parse
import zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for p in (str(RAIZ), str(AQUI)):
    if p not in sys.path:
        sys.path.insert(0, p)

import mutopia  # noqa: E402
import preparar_fuentes as pf  # noqa: E402
import tuberia as tb  # noqa: E402

tb.LISTA = AQUI / "examen-lista.toml"
tb.CORPUS_TOML = RAIZ / "repertorio" / "corpus-examen.toml"
tb.ESTADO = RAIZ / "repertorio" / "fuentes" / "_estado-examen.json"
tb.MARCA_INI = "# >>> referencias del examen: sección generada por repertorio/corpus/examen_refs.py (no editar a mano)"
tb.MARCA_FIN = "# <<< fin de las referencias del examen"
tb.GRUPO_INST = {k: v.replace("ampliado-", "examen-") for k, v in tb.GRUPO_INST.items()}

OPENSCORE = "https://raw.githubusercontent.com/OpenScore/Lieder/main/scores/"
LICENCIA_OPENSCORE = "CC0 1.0 (OpenScore Lieder Corpus)"

# Textos del MusicXML que no son indicaciones musicales y delatarían la obra o su fuente.
TEXTO_DELATOR = re.compile(r"https?:|www\.|lieder\.net|musescore|imslp|openscore|\bvoice\b|\bchant\b|gesang|"
                           r"singstimme|strophe|\bvers(e|o)?\b|\bpour\b|ténor|tenor|soprano|contralto|baryton|"
                           r"mezzo|\bà\s|\bto\s|\bfor\s|\bfür\s|\ban\s|dédi|dedic|gewidm|\bop\.|isl?mp|\(\s*\)", re.I)
MARKUP = re.compile(r"[\^_-]\\markup\s*\{")


def _cierre(texto: str, abre: int) -> int:
    prof = 0
    for j in range(abre, len(texto)):
        if texto[j] == "{":
            prof += 1
        elif texto[j] == "}":
            prof -= 1
            if prof == 0:
                return j
    raise ValueError("llave sin cerrar")


def limpiar_textos(ly: str) -> tuple[str, list[str]]:
    """Quita los \\markup de las voces cuyo texto no es una indicación musical (ver TEXTO_DELATOR)."""
    quitados, salida, i = [], [], 0
    cuerpo_ini = ly.find("PartP")                  # solo en las voces (no en \header ni en instrumentName)
    while (m := MARKUP.search(ly, i)):
        if m.start() < cuerpo_ini or "instrumentName" in ly[max(0, m.start() - 40):m.start()]:
            salida.append(ly[i:m.end()])
            i = m.end()
            continue
        fin = _cierre(ly, m.end() - 1)
        texto = " ".join(a or b for a, b in re.findall(r'"([^"]*)"|\{([^{}\\]+)\}', ly[m.end() - 1:fin + 1]))
        if TEXTO_DELATOR.search(texto) or len(texto) > 40:
            quitados.append(texto.strip())
            salida.append(ly[i:m.start()])
        else:
            salida.append(ly[i:fin + 1])
        i = fin + 1
    salida.append(ly[i:])
    return "".join(salida), quitados


def quitar_dinamicas_texto(ly: str) -> tuple[str, list[str]]:
    """musicxml2ly convierte los textos de expresión («sostenuto e legato», «leggiero.») en dinámicas con nombres que
    LilyPond no acepta (espacios, puntos). Se quitan la definición y cada uso; las de nombre válido (fz…) se quedan."""
    ini = ly.find("%% additional definitions")
    if ini < 0:
        return ly, []
    fin = ly.find(r"\header", ini)
    fin = fin if fin > 0 else ly.find("PartP", ini)
    bloque, quitadas, resto = ly[ini:fin], [], []
    for m in re.finditer(r'(?s)(.*?)=\s*#\(make-dynamic-script\s+"(.*?)"\)', bloque):
        nombre = m.group(1).replace("%% additional definitions required by the score:", "").strip()
        if re.fullmatch(r"[A-Za-z]+", m.group(2)):        # «fz»; « sostenuto» se usa como `\ sostenuto`: fuera
            resto.append(m.group(0).strip().splitlines()[-1])
            continue
        quitadas.append(nombre)
    cuerpo = ly[fin:]
    for n in sorted(quitadas, key=len, reverse=True):
        patron = r"[\^_-]?\\\s*" +r"\s+".join(re.escape(x) for x in n.split())
        cuerpo = re.sub(patron, " ", cuerpo)
    return (ly[:ini] + "%% (dinámicas de texto quitadas por examen_refs.py)\n" + "\n".join(resto) + "\n\n" + cuerpo,
            quitadas)


def musicxml2ly() -> list[str]:
    exe = shutil.which("musicxml2ly")
    if exe:
        return [exe]
    cmd = pf.convert_ly()
    return [cmd[0], "-I", str(Path(cmd[1]).with_name("musicxml2ly.py"))]


def bajar_openscore(o: dict, est: dict) -> None:
    carpeta = o["carpeta"]
    dest = mutopia.FUENTES / carpeta
    e = est.setdefault(carpeta, {})
    if not dest.exists():
        ruta = o["openscore"]
        if ".." in ruta or ruta.startswith("/") or not ruta.endswith(".mxl"):
            raise ValueError(f"ruta de OpenScore no válida: {ruta}")
        url = OPENSCORE + urllib.parse.quote(ruta)
        dest.mkdir(parents=True)                     # carpeta nueva por descarga
        mxl = dest / Path(ruta).name
        r = subprocess.run(["curl", "-s", "-f", "-L", "--max-time", "120", "--proto", "=https", "-o", str(mxl), url],
                           capture_output=True)
        if r.returncode != 0:
            raise RuntimeError(f"curl {r.returncode}: {url}")
        with zipfile.ZipFile(mxl) as z:
            xmls = [n for n in z.namelist() if n.lower().endswith((".xml", ".musicxml")) and not n.startswith("META-INF")]
            if len(xmls) != 1:
                raise ValueError(f"el .mxl no trae un solo MusicXML: {xmls}")
            n = xmls[0].replace("\\", "/")
            if n.startswith("/") or ".." in n.split("/") or ":" in n:
                raise ValueError(f"ruta peligrosa en el zip: {n}")
            (dest / "partitura.musicxml").write_bytes(z.read(xmls[0]))
        (dest / "_openscore.json").write_text(json.dumps(
            {"fuente": url, "ruta": ruta, "licencia": LICENCIA_OPENSCORE,
             "pagina": "https://musescore.com/openscore-lieder-corpus/scores/" + re.sub(r"\D", "", Path(ruta).stem)},
            ensure_ascii=False, indent=1), encoding="utf-8")
    ly = dest / "partitura.ly"
    if not ly.exists() or e.get("convertida_xml") != 3:
        r = subprocess.run(musicxml2ly() + ["-a", "--npl", "-o", str(ly), str(dest / "partitura.musicxml")],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(dest))
        if not ly.exists():
            raise RuntimeError("musicxml2ly no escribió el .ly: " + (r.stderr or "")[-500:])
        texto, quitados = limpiar_textos(ly.read_text(encoding="utf-8"))
        texto, dinamicas = quitar_dinamicas_texto(texto)
        quitados += dinamicas
        ly.write_text(texto, encoding="utf-8")
        e["textos_quitados"] = quitados
        e["convertida_xml"] = 3
        e.pop("convertida", None)
    hall = [h for h in mutopia.revisar(carpeta) if "(define, revisar a mano)" not in h]
    e["peligros"] = hall
    e["defines"] = [h for h in mutopia.revisar(carpeta) if "(define, revisar a mano)" in h]
    if hall:
        print(f"{carpeta}: DESCARTADA por Scheme peligroso:\n   " + "\n   ".join(hall))
        return
    if not (tb.CONVERTIDAS / carpeta).exists() or e.get("convertida") != "openscore-v2":
        pf.convertir_carpeta(carpeta, heredar_version=True)
        e["convertida"] = "openscore-v2"
        print(f"{carpeta}: convertida")


_bajar_mutopia = tb.bajar


def bajar(o: dict, est: dict) -> None:
    if o.get("openscore"):
        return bajar_openscore(o, est)
    carpeta = o["carpeta"]
    if not carpeta.startswith("examen-") and (tb.CONVERTIDAS / carpeta).exists():
        # carpeta del corpus ya convertida: no se toca (otro proceso puede estar leyéndola)
        hall = [h for h in mutopia.revisar(carpeta) if "(define, revisar a mano)" not in h]
        e = est.setdefault(carpeta, {})
        e["peligros"], e["compartida"] = hall, True
        return
    _bajar_mutopia(o, est)


def url(o: dict) -> str:
    if o.get("openscore"):
        return "https://github.com/OpenScore/Lieder/blob/main/scores/" + urllib.parse.quote(o["openscore"])
    return f"https://www.mutopiaproject.org/cgibin/piece-info.cgi?id={o['mutopia']}"


_meta_mutopia = tb._meta


def _meta(o: dict) -> dict:
    if not o.get("openscore"):
        return _meta_mutopia(o)
    o["_licencia"] = LICENCIA_OPENSCORE
    o["_fuente_ed"] = "MusicXML de OpenScore convertido con musicxml2ly"
    return o


PLANTILLA = r"""\version "2.24.0"
%% Referencia del examen de encargos: %(compositor)s, %(titulo)s.
%% Envoltorio generado por repertorio/corpus/examen_refs.py (no editar a mano: ver examen-lista.toml).
%% NO es corpus del compositor: no puede entrar en references/, el ADN, las anclas ni los ejemplos de J2.
%% Incluye la fuente (su copia convertida en fuentes-convertidas/), captura sus partituras sin imprimirlas, toma
%% la n.º %(n)d, despliega las repeticiones, quita los saltos y da a los pentagramas nombres canónicos.
%% Fuente: %(url)s
%% Licencia: %(licencia)s
\include "corpus.ily"
\include "recortar.ly"
%(compat)s%(fuente)sfuente = \sinSaltos \desplegar \nombrarPentagramas #'(%(nombres)s) \partituraCapturada #%(n)d
\score { \fuente \layout { } \midi { } }
"""


def envolver(o: dict, sonda: dict) -> list[str]:
    ns = tb.nombres(o, sonda)
    texto = PLANTILLA % {
        "compositor": o["compositor"], "titulo": o["titulo"], "n": tb.npart(o, sonda), "url": url(o),
        "licencia": o["_licencia"], "compat": tb.COMPAT,
        "fuente": tb._bloque_fuente(o, "fuentes-convertidas/" + sonda["fichero"]),
        "nombres": " ".join(f'"{n}"' for n in ns)}
    (AQUI / f"{o['id']}.ly").write_text(texto, encoding="utf-8")
    return ns


_entrada = tb.entrada_toml


def entrada_toml(o: dict, sonda: dict, info: dict) -> str:
    t = _entrada(o | {"mutopia": o.get("mutopia", 0)}, sonda, info)
    return re.sub(r'^fuente = ".*"$', lambda _: "fuente = " + tb._q(url(o) + " (" + o["_fuente_ed"] + ")"), t,
                  flags=re.M)


def escribir_toml(entradas: list[str]) -> None:
    texto = ("# Referencias del examen de encargos (examen/README.md §3, examen/referencias.toml): las que se trajeron\n"
             "# para el examen. Apartado de corpus.toml y de corpus-anclas.toml A PROPÓSITO: ninguna calibración, ancla,\n"
             "# ADN ni ejemplo de J2 lo lee. Lista de partida: repertorio/corpus/examen-lista.toml; envoltorios:\n"
             "# repertorio/corpus/<id>.ly. Las voces de los Lieder se llaman «violin» (la voz hace de cuerda).\n\n"
             + tb.MARCA_INI + "\n\n" + "\n\n".join(e.replace('"ampliado-', '"examen-') for e in entradas)
             + "\n\n" + tb.MARCA_FIN + "\n")
    tb.CORPUS_TOML.write_text(texto, encoding="utf-8")


tb.bajar = bajar
tb._meta = _meta
tb.envolver = envolver
tb.entrada_toml = entrada_toml
tb.escribir_toml = escribir_toml

if __name__ == "__main__":
    sys.exit(tb.main(sys.argv[1:]))

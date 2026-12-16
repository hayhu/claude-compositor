"""Kit anónimo para anclar al crítico con obras reales (ver README.md de esta carpeta).

    python docs/calibracion-obras-reales/generar_kit.py [--conservar]

Para cada obra (tres reales del corpus y tres nuestras) escribe una copia anónima del .ly en una
carpeta temporal (sin \\header, sin tagline, sin nombres de instrumento, sin marcas de ensayo,
sin digitaciones, sin agógica oculta, con el mismo papel y el mismo tamaño de pentagrama), la
compila con PNG y saca la partitura en texto SIN plan. Copia a kit/<código>/ solo `partitura.md`
y `pagina-N.png`. Los códigos son 3 letras al azar (random.seed() sin fijar); la clave va en
clave.b64 (JSON en base64, como herramientas/evaluacion_ciegas.py).

No toca obras/ ni repertorio/: solo los lee. Con --conservar deja la carpeta temporal.
"""
from __future__ import annotations

import argparse
import base64
import json
import random
import re
import shutil
import string
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from herramientas.analizar import leer_eventos  # noqa: E402
from herramientas.compilar import compilar  # noqa: E402
from herramientas.partitura_texto import generar  # noqa: E402

AQUI = Path(__file__).resolve().parent
KIT = AQUI / "kit"
CORPUS = (RAIZ / "repertorio" / "corpus").as_posix()
FUENTES = f"{CORPUS}/fuentes-convertidas"

# Ajustes comunes a todas las obras: mismo papel, mismo tamaño, cabecera vacía y nada que
# identifique la edición (nombres de instrumento, marcas de ensayo, digitaciones, metrónomo).
ANONIMO_ILY = r"""\version "2.24.0"
#(set-global-staff-size 18)
\paper { #(set-paper-size "a4") }
\header { tagline = ##f }

kitLayout = \layout {
  \context {
    \Score
    % Como \numerosDeCompas de compositor.ly, pero sin el «(1)» de una anacrusa.
    barNumberVisibility = #(lambda (n pos) (zero? (ly:moment-main-numerator pos)))
    \override BarNumber.break-visibility = ##(#f #t #t)
    \omit RehearsalMark
    \omit InstrumentName
    \omit Fingering
    \omit StrokeFinger
    tempoHideNote = ##t
  }
}

% La agógica oculta de nuestras obras (\tempoOculto) delataría el origen en el texto: fuera.
tempoOculto = #(define-music-function (negras) (integer?) (make-music 'SequentialMusic 'elements '()))

% \mostrarMetronomo \musica: quita los \override MetronomeMark (la fuente oculta su tempo).
mostrarMetronomo =
#(define-music-function (musica) (ly:music?)
   (music-map
    (lambda (m)
      (if (and (eq? (ly:music-property m 'name) 'OverrideProperty)
               (eq? (ly:music-property m 'symbol) 'MetronomeMark))
          (make-music 'SequentialMusic 'elements '())
          m))
    musica))

% \sinDinamicaEnSilencios \musica: \recortarCompases arrastra la última dinámica anterior al tramo
% a la primera nota o silencio de cada voz; en un silencio (la fuente no pone ninguna) delata el corte.
sinDinamicaEnSilencios =
#(define-music-function (musica) (ly:music?)
   (music-map
    (lambda (m)
      (if (memq (ly:music-property m 'name) '(RestEvent MultiMeasureRestMusic))
          (ly:music-set-property! m 'articulations
            (remove (lambda (a) (eq? (ly:music-property a 'name) 'AbsoluteDynamicEvent))
                    (ly:music-property m 'articulations '()))))
      m)
    musica))

% \quitarTextos #'("FINALE.") \musica: quita los \markup de texto que coincidan.
quitarTextos =
#(define-music-function (textos musica) (list? ly:music?)
   (define (quitar? m)
     (and (eq? (ly:music-property m 'name) 'TextScriptEvent)
          (member (markup->string (ly:music-property m 'text)) textos)))
   (define (recorre m)
     (for-each
      (lambda (prop)
        (let ((l (ly:music-property m prop)))
          (if (pair? l)
              (begin
               (ly:music-set-property! m prop (remove quitar? l))
               (for-each recorre (ly:music-property m prop))))))
      '(elements articulations))
     (let ((e (ly:music-property m 'element)))
       (if (ly:music? e) (recorre e))))
   (recorre musica)
   musica)
"""

# Reales: el envoltorio del corpus, rehecho con rutas absolutas y los ajustes comunes.
R1 = r"""\version "2.24.0"
\include "{anon}"
\include "{corpus}/corpus.ily"
\include "recortar.ly"
\include "{fuentes}/beethoven-op30-2-finale/violin.ly"
\include "{fuentes}/beethoven-op30-2-finale/pianoone.ly"
\include "{fuentes}/beethoven-op30-2-finale/pianotwo.ly"
fuente = \desplegar <<
  \new Staff = "violin" \violin
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoone
    \new Staff = "piano-izq" \pianotwo
  >>
>>
% Desde la 3.ª entrada del estribillo, con su anacrusa (2.ª mitad del c. 165 de la fuente, que
% empieza con \partial 2), hasta el final, con el Presto (fuente: redonda 281,5 = 165 + 233/2).
% Los tempos de la fuente están ocultos: se quitan y se ponen visibles en un Dynamics.
musica = \sinDinamicaEnSilencios \mostrarMetronomo \quitarTempos \quitarTextos #'("FINALE.")
  \recortarCompases #(ly:make-moment 165) #(ly:make-moment 1000) \fuente
\score {
  << \new Dynamics { \tempo "Allegro" 2 = 124 s1*233/2 \tempo 2 = 146 } \musica >>
  \layout { \kitLayout }
  \midi { }
}
"""

R2 = r"""\version "2.24.0"
\include "{anon}"
\include "{corpus}/corpus.ily"
\include "recortar.ly"
\include "{fuentes}/rieding-op35/rieding_opus_35-lys/rieding_opus_35_violin.ly"
\include "{fuentes}/rieding-op35/rieding_opus_35-lys/rieding_opus_35_piano.ly"
fuente = \desplegar \renombrarPentagramas #'(("RHThree" . "piano-der") ("LHThree" . "piano-izq")) <<
  \new Staff = "violin" { \tempo "Allegro moderato" 4 = 120 \quitarTempos \violinThree }
  \new PianoStaff <<
    \new Staff = "RHThree" \quitarTempos \pianoRHThree
    \new Staff = "LHThree" \pianoLHThree
  >>
>>
\score { \fuente \layout { \kitLayout } \midi { } }
"""

R3 = r"""\version "2.24.0"
\include "{anon}"
\include "{corpus}/corpus.ily"
\include "recortar.ly"
\include "{fuentes}/beethoven-op69-scherzo/cello.ly"
\include "{fuentes}/beethoven-op69-scherzo/pianoone.ly"
\include "{fuentes}/beethoven-op69-scherzo/pianotwo.ly"
fuente = \desplegar <<
  \new Staff = "cello" { \tempo "Allegro molto" 2. = 100 \quitarTempos \cello }
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoone
    \new Staff = "piano-izq" \pianotwo
  >>
>>
musica = \quitarTextos #'("Allegro molto.") \recortarCompases #(ly:make-moment 0) #(ly:make-moment 229) \fuente
\score { \musica \layout { \kitLayout } \midi { } }
"""

OBRAS = [
    {"id": "R1", "origen": "real", "obra": "L. van Beethoven, Sonata para violín y piano op. 30 n.º 2, IV. Finale",
     "fuente": "repertorio/corpus/beethoven-op30-2-finale.ly", "plantilla": R1,
     "fragmento": "c. 166–328 de la fuente (con la anacrusa del c. 165): 3.ª entrada del estribillo, reexposición del episodio y "
                  "coda con el Presto (el corpus toma c. 1–165, que acaba en la dominante, a punto de "
                  "volver el estribillo)"},
    {"id": "R2", "origen": "real", "obra": "O. Rieding, Concierto en si menor op. 35, III. Allegro moderato",
     "fuente": "repertorio/corpus/rieding-op35-allegro.ly", "plantilla": R2,
     "fragmento": "el movimiento entero (92 c.)"},
    {"id": "R3", "origen": "real", "obra": "L. van Beethoven, Sonata para violonchelo y piano op. 69, II. Scherzo",
     "fuente": "repertorio/corpus/beethoven-op69-scherzo.ly", "plantilla": R3,
     "fragmento": "c. 1–305: Scherzo – Trio – Scherzo (sin la 2.ª vuelta del Trio ni la coda), "
                  "como en el corpus"},
    {"id": "N1", "origen": "nuestra", "obra": "Tarantela en mi menor",
     "fuente": "obras/2026-12-14-tarantela-en-mi/tarantela-en-mi.ly", "fragmento": "entera"},
    {"id": "N2", "origen": "nuestra", "obra": "Humoresque en fa",
     "fuente": "obras/2026-12-14-humoresque-en-fa/humoresque-en-fa.ly", "fragmento": "entera"},
    {"id": "N3", "origen": "nuestra", "obra": "Rondó brillante",
     "fuente": "obras/2026-12-14-rondo-brillante/rondo-brillante.ly", "fragmento": "entera"},
]

# Indicaciones de nuestras obras que no son de intérprete sino de análisis (o en castellano).
QUITAR_NUESTRAS = [r'\^\\markup \\italic "canon con la m\.d\."']


def anonimizar_nuestra(texto: str) -> str:
    """Copia de una obra nuestra sin cabecera, papel ni tamaño propios, con los ajustes comunes."""
    texto = re.sub(r"\\header\s*\{.*?\n\}\s*\n", "", texto, count=1, flags=re.S)
    texto = re.sub(r"^#\(set-global-staff-size[^\n]*\n", "", texto, flags=re.M)
    texto = re.sub(r"^\\paper\s*\{[^\n]*\}\s*\n", "", texto, flags=re.M)
    texto = re.sub(r"^%[^\n]*\n", "", texto, flags=re.M)              # comentarios de línea
    texto = re.sub(r"\s+%[^\n]*", "", texto)                           # comentarios al final
    for patron in QUITAR_NUESTRAS:
        texto = re.sub(patron, "", texto)
    texto = texto.replace('\\include "compositor.ly"', '\\include "compositor.ly"\n\\include "{anon}"', 1)
    if "\\layout { \\numerosDeCompas }" not in texto:
        raise SystemExit("No encuentro el \\layout { \\numerosDeCompas } de la obra.")
    return texto.replace("\\layout { \\numerosDeCompas }", "\\layout { \\kitLayout }")


def igualar_indicaciones(md: str) -> str:
    """Nuestras obras ponen las dinámicas del piano en un contexto Dynamics («piano»); las reales,
    en cada mano («Piano (m.d.)», «Piano (m.i.)»). Para que el formato no delate el origen, todas
    dicen «Piano», sin repetir la misma indicación."""
    lineas = []
    for linea in md.splitlines():
        if linea.startswith("- Indicaciones: "):
            items = re.sub(r"\((?:Piano \(m\.[di]\.\)|piano), ", "(Piano, ",
                           linea[len("- Indicaciones: "):]).split("; ")
            linea = "- Indicaciones: " + "; ".join(dict.fromkeys(items))
        lineas.append(linea)
    return "\n".join(lineas)


def duracion_segundos(tsv: Path) -> float:
    """Duración a partir de los eventos: integra el tempo sobre el tiempo musical."""
    eventos = leer_eventos(tsv)
    fin = max(e.t + (float(e.valores[4]) if e.tipo == "nota" else float(e.valores[0]))
              for e in eventos if e.tipo in ("nota", "silencio"))
    tempos = sorted({round(e.t, 6): float(e.valores[0]) * float(e.valores[1]) / 0.25
                     for e in eventos if e.tipo == "tempo"}.items())
    total, t_prev, bpm = 0.0, 0.0, tempos[0][1] if tempos else 60.0
    for t, nuevo in tempos:
        total += (t - t_prev) * 4 * 60 / bpm
        t_prev, bpm = t, nuevo
    return total + (fin - t_prev) * 4 * 60 / bpm


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--conservar", action="store_true", help="no borrar la carpeta temporal")
    args = ap.parse_args()
    if (AQUI / "clave.b64").exists() or KIT.exists():
        sys.exit("Ya hay un kit montado: borra kit/ y clave.b64 para rehacerlo (los códigos cambian).")

    random.seed()
    codigos: list[str] = []
    while len(codigos) < len(OBRAS):
        c = "".join(random.choice(string.ascii_uppercase) for _ in range(3))
        if c not in codigos:
            codigos.append(c)
    orden = OBRAS[:]
    random.shuffle(orden)

    tmp = Path(tempfile.mkdtemp(prefix="kit-calibracion-"))
    anon = tmp / "anonimo.ily"
    anon.write_text(ANONIMO_ILY, encoding="utf-8")
    sust = {"{anon}": anon.as_posix(), "{corpus}": CORPUS, "{fuentes}": FUENTES}

    clave, duraciones = {}, []
    for codigo, obra in zip(codigos, orden):
        if obra["origen"] == "real":
            texto = obra["plantilla"]
        else:
            texto = anonimizar_nuestra((RAIZ / obra["fuente"]).read_text(encoding="utf-8"))
        for k, v in sust.items():
            texto = texto.replace(k, v)
        carpeta = tmp / codigo
        carpeta.mkdir()
        ly = carpeta / f"{codigo}.ly"
        ly.write_text(texto, encoding="utf-8")
        res = compilar(ly, png=True, eventos=True, audio=False, carpeta=carpeta)
        if not res.ok:
            print(res.log[-3000:])
            sys.exit(f"No compila la copia anónima de {obra['id']}.")
        md = generar(ly, None, carpeta)          # sin --plan: el cifrado delataría a las nuestras
        destino = KIT / codigo
        destino.mkdir(parents=True)
        (destino / "partitura.md").write_text(igualar_indicaciones(md.read_text(encoding="utf-8")),
                                              encoding="utf-8")
        pngs = sorted(res.pngs, key=lambda p: int(m.group(1)) if (m := re.search(r"(\d+)\.png$", p.name)) else 0)
        for i, png in enumerate(pngs, 1):
            shutil.copy(png, destino / f"pagina-{i}.png")
        dur = duracion_segundos(carpeta / f"{codigo}.eventos.tsv")
        compases = (destino / "partitura.md").read_text(encoding="utf-8").count("\n**c. ")
        clave[codigo] = {"id": obra["id"], "origen": obra["origen"], "obra": obra["obra"],
                         "fuente": obra["fuente"], "fragmento": obra["fragmento"],
                         "duracion": f"{int(dur // 60)}:{int(dur % 60):02d}", "compases": compases,
                         "paginas": len(pngs)}
        duraciones.append(dur)

    (AQUI / "clave.b64").write_text(
        base64.b64encode(json.dumps(clave, ensure_ascii=False).encode()).decode() + "\n", encoding="utf-8")
    # Solo los códigos: compases, páginas y duración por código ayudarían a adivinar cuál es cuál.
    corto, largo = min(duraciones), max(duraciones)
    print(f"Kit: {KIT}\nCódigos: {', '.join(sorted(clave))}\n"
          f"Duraciones: entre {int(corto // 60)}:{int(corto % 60):02d} y "
          f"{int(largo // 60)}:{int(largo % 60):02d}\nClave: {AQUI / 'clave.b64'}")
    if args.conservar:
        print(f"Carpeta temporal (contiene la correspondencia): {tmp}")
    else:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

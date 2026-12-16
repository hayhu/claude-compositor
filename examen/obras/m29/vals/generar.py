r"""Genera vals.ly, las particellas y los candidatos de clímax del «Vals del mirador» (examen m29, `vals`).

Cada compás: (violín, m.d., m.i., línea del bajo de la particella). La partitura se escribe a mano aquí, compás a
compás; el script solo la ensambla con las convenciones de la plantilla violin-piano (secciones, \key por sección,
marcas, dinámicas y pedal del piano).

    python examen/obras/m29/vals/generar.py            # vals.ly
    python examen/obras/m29/vals/generar.py todo       # además, particellas y clímax candidatos
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent

# --- Sección: (id, tonalidad lilypond, compases) ----------------------------------------------------------
# Notación: violín y m.d. en \fixed c' (c' = Do5); m.i. y bajo en \fixed c (c = Do3).
A1 = [  # c. 1–8, la menor: antecedente; el bajo prolonga la tónica con bordaduras y sube Re–Re♯–Mi
    (r"a4\p-- a4-- a'4(", "c2.", "a,4 <e a>4 <e a>4", "a,2."),
    ("e'2 d'4)", "e2.", "gis,4 <b, e>2", "gis,2."),
    ("gis4-- gis4-- f'4(", "d2.", "b,4 <b, d>2", "b,2."),
    ("e'2 c'4~", "c4( b,4 a,4)", "a,4 b,4 c4", "a,4 b,4 c4"),
    ("c'4 d'8 e' f' a'", "a,2.", "d4 <c f>4 <c f>4", "d2."),
    ("a'4. fis'8 a'4", "c2.", "dis4 <fis a>4 <fis a>4", "dis2."),
    ("gis'4 fis'8 e' d'4", "b,2.", "e4 <b, e>4 <b, e>4", "e2."),
    ("e'2) r4", "d4( c4 b,4)", "e,4 <e gis>2", "e,2."),
]
A2 = [  # c. 9–16: consecuente; un solo cambio en la presentación: en el c. 12 el bajo camina hacia abajo (La2–Sol2)
        # donde en el c. 4 subía (La2–Si2–Do3); la m.d. contesta la célula
    ("a4-- a4-- a'4(", "c2.", "a,4 <e a>4 <e a>4", "a,2."),
    ("e'2 d'4)", "b,4-- b,4-- b4", "gis,4 <b, e>2", "gis,2."),
    ("gis4-- gis4-- f'4(", "d2.", "b,4 <b, d>2", "b,2."),
    ("e'2 c'4)", "a,4-- a,4-- a4", "a,4 <c e>4 g,4", "a,2 g,4"),
    (r"c'4--\< c'4-- c''4(", "e4( f4 a4)", "f,4 <a, c>4 <a, c>4", "f,2."),
    (r"a'4.\! g'8 f'4)", "d4-- d4-- d'4(", "d4 <f a>2", "d2."),
    (r"e'4.\> d'8 b4", "b4 gis2)", "e,4 <b, e>4 <b, e>4", "e,2."),
    (r"c'2\! r4", "a4( e4) r4", "a,4 <c e>2", "a,2."),
]
B1 = [  # c. 17–22, do mayor: el piano canta el tema de B (notas largas sobre la barra); el violín contesta con la célula
    ("r2.", r"c'4^\markup \italic \small dolce ( g'2~", "c4 <e g>4 <e g>4", "c2."),
    ("r4 g4-- g'4(", "g'4 f'2~", "d4 <g b>4 <g b>4", "d2."),
    ("c'4 d'4 c'4)", "f'4 e'2", "e4 <g c'>4 <g c'>4", "e2."),
    ("r4 f4-- f'4(", "d'4 a'2~", "f4 <a d'>2", "f2."),
    ("d'2 g4)", "a'4 g'4 f'4", "g4 <b d'>4 <b d'>4", "g2."),
    ("c'2.", "e'2.)", "c4 <e g>4 <e g>4", "c2."),
]
B2 = [  # c. 23–26: el violín toma el tema de B sobre el bajo que baja por semitonos (comienza la cuña)
    (r"c'4\mf( g'2~", "c4-- c4-- c'4", "c4 <e g>2", "c2."),
    ("g'4 f'2~", "g2.", "b,4 d2", "b,2."),
    ("f'4 e'2", "c4( d4 c4)", "bes,4 <c g>4 <c g>4", "bes,2."),
    (r"f'4\< a'2~", "f4( e4 d4)", "a,4 <c f>4 <c f>4", "a,2."),
]
RT_A = [  # c. 27–32, la menor: la cuña sube por grados a la cima Mi6, tenida un compás (c. 29), y sale por grados
          # (Re6–Do6–Si5–La5) al pedal de Mi; híbrido tras el empate 1–1 de J2 (climax/juicios.md)
    ("a'4 c''2~", "d8( f a f d f)", "f,4 <a, d>4 <a, d>4", "f,2."),
    ("c''4 dis''2)", "c8( dis f a f dis)", "f,4 <a, c>4 <a, c>4", "f,2."),
    (r"e''2.\f->", "c8( e a e c a,)", "e,4 <a, c>4 <a, c>4", "e,2."),
    (r"d''4(\> c''8 b' a'4)", "b,2.(", "e,4 <e gis>4 <e gis>4", "e,2."),
    (r"fis'4--\p fis'4-- c'4(", "dis2.", "e,4 <fis a>4 <fis a>4", "e,2."),
    ("b2) r4", "e2) r4", "e,4 <e gis>4 r4", "e,2."),
]
RT_B = [  # variante: la célula salta a la 8.ª hasta Re♯6 y la cima Mi6 se tiene un compás entero
    ("c''2 a'4)", "d8( f a f d f)", "f,4 <a, d>4 <a, d>4", "f,2."),
    ("dis'4-- dis'4-- dis''4(", "c8( dis f a f dis)", "f,4 <a, c>4 <a, c>4", "f,2."),
    (r"e''2.)\f->", "c8( e a e c e)", "e,4 <a, c>4 <a, c>4", "e,2."),
    (r"d''4(\> b'4 gis'4)", "d2.(", "e,4 <gis b>4 <gis b>4", "e,2."),
    (r"fis'4--\p fis'4-- c'4(", "dis2.", "e,4 <fis a>4 <fis a>4", "e,2."),
    ("b2) r4", "e2) r4", "e,4 <gis b>4 r4", "e,2."),
]
A2R_A = [  # c. 33–43: la melodía del consecuente, literal, sobre un bajo nuevo que baja en lamento y vuelve a subir
           # (P5); la cadencia se evita (c. 40, VI) y llega en hemiolia (c. 41–42)
    (r"a4\p-- a4-- a'4(", "c2.", "a,4 <e a>4 <e a>4", "a,2."),
    ("e'2 d'4)", "e2( g4)", "g,4 <b, e>4 <b, e>4", "g,2."),
    ("gis4-- gis4-- f'4(", "b,2( d4)", "f,2 d,4", "f,2 d,4"),
    ("e'2 c'4)", "c4( b,4 a,4)", "e,4 <a, c>4 <a, c>4", "e,2."),
    (r"c'4--\< c'4-- c''4(", "e4( f4 g4)", "c,4 <e a>4 <e a>4", "c,2."),
    ("a'4. g'8 f'4)", "f4( e4 d4)", "d,4 <a, f>4 <a, f>4", "d,2."),
    (r"e'4.\> d'8 b4", "gis,2.", "e,4 <b, e>4 <b, e>4", "e,2."),
    (r"a2\! r4", "a,2.", "f,4 <c f>4 <c f>4", "f,2."),
    (r"f'2\f e'4~", "<f b>2 <e a>4~", "d,2 e,4~", "d,2 e,4~"),
    ("e'4 b2", "<e a>4 <b, d>2", "e,4 <e gis>2", "e,4 e2"),
    (r"a2.\>", "<a, c>2.", "a,4 <c e>2", "a,2."),
]
A2R_B = [  # variante de la particella B: el regreso literal del bloque, con el bajo de A (sin P5)
    (r"a4\p-- a4-- a'4(", "c2.", "a,4 <e a>4 <e a>4", "a,2."),
    ("e'2 d'4)", "r4 b,4-- b4", "gis,4 <d e>2", "gis,2."),
    ("gis4-- gis4-- f'4(", "d2.", "gis,4 <d f>4 <d f>4", "gis,2."),
    ("e'2 c'4)", "r4 a,4-- a4", "a,4 <c e>4 g,4", "a,2 g,4"),
    (r"c'4--\< c'4-- c''4(", "f2.", "f,4 <c f>4 <c f a>4", "f,2."),
    ("a'2 f'4)", "r4 d4-- d'4", "d4 <f a>2", "d2."),
    (r"e'4\> d'4 b4", "d2.", "e,4 <e gis b>4 <e gis b>4", "e,2."),
    (r"a2\! r4", "c2.", "f,4 <c f a>4 <c f a>4", "f,2."),
    (r"f'2\f e'4~", "<f b>2 <e a>4~", "d,2 e,4~", "d,2 e,4~"),
    ("e'4 b2", "<e a>4 <d gis>2", "e,4 e2", "e,4 e2"),
    (r"a2.\>", "<a, c>2.", "a,4 <c e>2", "a,2."),
]
CODA = [  # c. 44–48: pedal de La; el piano canta la célula con el Fa♯; el violín, armónicos naturales (Re6, La5)
    ("r2.", r"a4-- a4-- a'4(", "a,4 <e c'>2", "a,2."),
    (r"d''2.\flageolet\pp^\markup \italic \small { armónicos }", "fis'2 d'4)", "a,4 <d fis>2", "a,2."),
    (r"a'2.\flageolet", "e'4.( d'8 c'4)", "a,4 <e c'>2", "a,2."),
    (r"d''2.\flageolet", "fis'4( e'4 d'4", "a,4 <d fis>2", "a,2."),
    (r"a'2.\flageolet\fermata", r"c'2.)\fermata", r"<a,, a,>2.\fermata", "a,,2."),
]

SECCIONES = [("A1", "a \\minor", A1), ("A2", "a \\minor", A2), ("B1", "c \\major", B1), ("B2", "c \\major", B2),
             ("RT", "a \\minor", RT_A), ("Ar", "a \\minor", A2R_A), ("Coda", "a \\minor", CODA)]
MD_MELODIA = {"B1", "Coda"}       # secciones en que la m.d. lleva la melodía (para la particella)

PIANO_DIN = {1: r"\p", 10: r"\<", 13: r"\!", 15: r"\>", 16: r"\!", 17: r"\mp", 23: r"\mf", 26: r"\<",
             29: r"\f", 30: r"\>", 31: r"\p", 33: r"\p", 37: r"\<", 39: r"\>", 40: r"\!", 41: r"\f", 43: r"\>",
             44: r"\p", 46: r"\>", 48: r"\pp"}
# Agógica: rit. escritos solo en costuras (c. 32, final de la RT; c. 42, hemiolia; c. 47–48, final).
AGOGICA = {32: r's2^\markup \italic \small "poco rit." \tempoOculto 132 s4 \tempoOculto 120 |',
           33: r's2.^\markup \italic \small "a tempo" \tempoOculto 144 |',
           42: r's4^\markup \italic \small "rit." \tempoOculto 132 s4 \tempoOculto 120 s4 \tempoOculto 108 |',
           43: r's2.^\markup \italic \small "a tempo" \tempoOculto 144 |',
           47: r's4^\markup \italic \small "rit." \tempoOculto 132 s4 \tempoOculto 120 s4 \tempoOculto 108 |',
           48: r's2 \tempoOculto 96 s4 \tempoOculto 60 |'}
ENSAYO = {1: "A", 17: "B", 27: "", 33: "A′", 44: "Coda"}


def linea(texto, n):
    t = f"  {texto} |"
    return t + " " * max(1, 46 - len(t)) + f"% c. {n}"


def ensamblar(secciones, titulo, md_melodia_solo=False, solo_bajo=False, subtitulo="para violín y piano"):
    n = 1
    bloques = {"violin": [], "pianoDer": [], "pianoIzq": []}
    nombres = {"violin": [], "pianoDer": [], "pianoIzq": []}
    marcas = [r'  \tempo "Tempo di valse" 4 = 144']
    for sid, key, compases in secciones:
        ini = n
        lin = {"violin": [], "pianoDer": [], "pianoIzq": []}
        for v, md, mi, bl in compases:
            if md_melodia_solo:
                md = md if sid in MD_MELODIA else "r2."
            lin["violin"].append(linea(v, n))
            lin["pianoDer"].append(linea(md, n))
            lin["pianoIzq"].append(linea(bl if solo_bajo else mi, n))
            # marcas: ensayo al inicio de sección y agógica
            pre = ""
            if n in ENSAYO and ENSAYO[n]:
                pre = rf'\mark \markup \box "{ENSAYO[n]}" '
            if n in AGOGICA:
                marcas.append("  " + pre + AGOGICA[n] + f"  % c. {n}")
            else:
                marcas.append(f"  {pre}s2. |  % c. {n}")
            n += 1
        for voz, clave_rel in (("violin", "c'"), ("pianoDer", "c'"), ("pianoIzq", "c")):
            var = f"{voz}{sid}".replace("1", "Uno").replace("2", "Dos")
            nombres[voz].append(var)
            cuerpo = "\n".join(lin[voz])
            bloques[voz].append(f"% {sid}: c. {ini}–{n - 1}\n{var} = \\fixed {clave_rel} {{\n  \\key {key}\n{cuerpo}\n}}\n")
    marcas.append(r'  \bar "|."')
    total = n - 1
    din = " ".join(f"s2.{PIANO_DIN.get(i, '')}" for i in range(1, total + 1))
    pedal = []
    for i in range(1, total + 1):
        pedal.append(r"s2.\sustainOn" if i == 1 else r"s2.\sustainOff\sustainOn")
    pedal[-1] = r"s2\sustainOff\sustainOn s4\sustainOff" if total > 1 else pedal[-1]
    out = [r'\version "2.24.4"', r'\include "compositor.ly"', "",
           r"\header {", f'  title = "{titulo}"', f'  subtitle = "{subtitulo}"', '  composer = "Claude (examen m29)"',
           "  tagline = ##f", "}", "", r'\paper { #(set-paper-size "a4") }', "",
           r"global = { \time 3/4 }", "", "marcas = {", *marcas, "}", ""]
    out += ["% --- Violín " + "-" * 60, *bloques["violin"],
            "violin = { \\global " + " ".join("\\" + x for x in nombres["violin"]) + " }", "",
            "% --- Piano: mano derecha " + "-" * 48, *bloques["pianoDer"],
            "pianoDer = { \\clef treble \\global " + " ".join("\\" + x for x in nombres["pianoDer"]) + " }", "",
            "% --- Piano: mano izquierda " + "-" * 46, *bloques["pianoIzq"],
            "pianoIzq = { \\clef bass \\global " + " ".join("\\" + x for x in nombres["pianoIzq"]) + " }", "",
            f"pianoDin = {{ {din} }}", "", "pianoPedal = { " + " ".join(pedal) + " }", "",
            PIE]
    return "\n".join(out)


PIE = r'''partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
'''


def main(argv):
    (AQUI / "vals.ly").write_text(ensamblar(SECCIONES, "Vals del mirador"), encoding="utf-8")
    print("vals.ly")
    if argv and argv[0] == "todo":
        cand = AQUI / "candidatos"
        cand.mkdir(exist_ok=True)
        sec_b = [s if s[0] != "Ar" else ("Ar", s[1], A2R_B) for s in SECCIONES]
        for nombre, secs in (("m29vals-particella-a", SECCIONES), ("m29vals-particella-b", sec_b)):
            (cand / f"{nombre}.ly").write_text(
                ensamblar(secs, "Particella", md_melodia_solo=True, solo_bajo=True, subtitulo="dúo"), encoding="utf-8")
            print(nombre)
        sec_cb = [s if s[0] != "RT" else ("RT", s[1], RT_B) for s in SECCIONES]
        for nombre, secs in (("m29vals-climax-a", SECCIONES), ("m29vals-climax-b", sec_cb)):
            (cand / f"{nombre}.ly").write_text(ensamblar(secs, "Clímax"), encoding="utf-8")
            print(nombre)


if __name__ == "__main__":
    main(sys.argv[1:])

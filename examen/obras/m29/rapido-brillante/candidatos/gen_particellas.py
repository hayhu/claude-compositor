"""Particellas (F6, proc.particellas): el dúo de toda la obra (melodía principal arriba, bajo abajo).

a: el plan (P5): en A2 el antecedente lleva un dúo nuevo (pedal de La y bajo que sube).
b: el mapa del andamio (op. 79): en A2 el antecedente repite el bajo de A1; solo cambiaría la textura.
Todo lo demás, igual. Salen en ../particella-a.ly y ../particella-b.ly.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import escribir  # noqa: E402
from gen_temas import A as TEMA, BAJO as BAJO_A1  # noqa: E402

RAIZ = Path(__file__).parent.parent

# Tras el juicio p02 (y el p03-o2 del ancla): el Sol5 de c. 5/13 doblaba la 7.ª del bajo (Sol2) y bajaba con él a
# Fa♯: en A1 la melodía salta a La5 y el Sol♮ queda solo en el bajo; en A2 (c. 37) la melodía canta por fin Sol5
# sobre Do♯3 (la promesa sube del bajo a la melodía).
C5 = "cis'16(\\< d' e' fis') a'4~"
C6 = "a'16( fis') e'8-. fis'16( e') d'8-.\\!"
C14 = "a'16( fis') e'8-. a'8-. fis'8-.\\f"
MEL_A1 = TEMA[:4] + [C5, C6] + TEMA[6:12] + [C5, C14] + TEMA[14:]
MEL_B1 = ["cis'2~\\p", "cis'4 d'8( cis')", "b2~", "b4 cis'8( b)", "a4( gis4)", "fis4( eis4)"]
MEL_B2 = ["cis'2~\\mf", "cis'4 d'8( cis')", "b2~", "b4 cis'8( b)", "b4( a8 gis8)", "fis2"]
MEL_RT = ["cis'8-.\\p cis'16( d') cis'8-. fis'8-.", "dis'8-. dis'16( e') dis'8-. fis'8-.",
          "e'16( fis' e' d') b16( cis' d' b)", "d'8-. d'16( e') d'8-. e'8-."]
MEL_A2 = TEMA[:8] + MEL_A1[:2] + [
    "cis'16(\\< d' e' fis') g'16( a' b' cis'')", "d''16( e'' fis'' e'') dis''4\\fermata\\f", "r2\\fermata",
    "e''8-.\\ff e''16( fis'') e''8-. a''8-.", "gis''16( fis'' e'' d'') cis''16( b' a' gis')", "a'4 r4"]
# Clímax (c. 46–48), dos candidatos: X, la cima La6 en el tiempo fuerte del Cad64 y la cascada;
# Z, la cabeza en Mi6 sobre el Cad64 y la cima La6 como retardo 4–3 sobre el V7 (c. 47).
CLIMAX = {"x": ["a''4~\\ff a''16( gis'' fis'' e'')", "d''16( cis'' b' a') gis'16( fis' e' gis')", "a'4 r4"],
          "z": ["e''8-.\\ff e''16( fis'') e''8-. gis''8-.", "a''4( gis''16) fis''( e'' d'')", "cis''16( b' a' gis') a'4"]}

B_B1 = ["fis,4 fis,4", "fis,4 fis,4", "b,,4 b,,4", "b,,4 b,,4", "d,4 cis,4", "cis,2"]
B_B2 = ["fis,4 fis,4", "fis,4 fis,4", "b,,4 b,,4", "b,,4 b,,4", "b,,4 cis,4", "fis,2"]
B_RT = ["fis,2", "r2", "r2", "r2"]
B_A2_ANT = {"a": ["a,4 a,4", "a,4 a,4", "a,4 a,4", "a,4 a,4", "cis4 cis4", "d4 d4", "b,4 dis4", "e4 r4"],
            "b": BAJO_A1[:8],
            # c: híbrido tras el empate 1–1: la pregunta del antecedente intacta (c. 33–36, como A1) y un solo
            # cambio colocado en el portador de la promesa (c. 37–38: Do♯3–Re3 bajo el Sol♮, A7/Do♯ → IV)
            "c": BAJO_A1[:4] + ["cis4 cis4", "d4 d4"] + BAJO_A1[6:8]}
B_A2_CON = ["a,4 a,4", "gis,4 a,4", "a,4 g,4", "fis,4 f,4\\fermata", "r2\\fermata", "e,2", "e,2", "a,,4 r4"]

MARCAS = (["\\mark \\default s2"] + ["s2"] * 15 + ["\\mark \\default s2"] + ["s2"] * 11
          + ["\\mark \\default s2"] + ["s2"] * 3 + ["\\mark \\default s2"] + ["s2"] * 14 + ["s2 \\bar \"|.\""])

VARIANTES = {"a": ("a", None), "b": ("b", None), "c": ("c", None), "cx": ("c", "x"), "cz": ("c", "z")}
for letra, (bajo, clim) in VARIANTES.items():
    mel = [("A", MEL_A1, ""), ("B", MEL_B1 + MEL_B2, ""), ("RT", MEL_RT, ""), ("Ados", MEL_A2 if clim is None else MEL_A2[:13] + CLIMAX[clim], "")]
    baj = [("A", BAJO_A1, ""), ("B", B_B1 + B_B2, ""), ("RT", B_RT, ""), ("Ados", B_A2_ANT[bajo] + B_A2_CON, "")]
    der = [("A", ["r2"] * 48, "")]
    escribir(RAIZ / f"particella-{letra}.ly", f"Particella {letra}", "a \\major", "2/4",
             '\\tempo "Allegro brillante" 4 = 132', MARCAS, mel, der, baj,
             ["s2\\p"] + ["s2"] * 47, ["s2"] * 48, subtitulo="dúo de toda la obra (F6)")
print("ok")

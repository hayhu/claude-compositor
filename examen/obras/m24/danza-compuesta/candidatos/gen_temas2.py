# -*- coding: utf-8 -*-
"""F5, segunda tanda (elegir-versiones.md §8.5): los tres candidatos de la primera tanda perdieron con los dos reales.
Los jueces nombraron a favor de los reales: una línea larga (secuencia que sube o escala que baja por la octava),
una capa que insiste mientras otra avanza, la cima reservada y ganada al final del período, la repetición que se
desvía para ganarla, y ritmos distintos por compás. Dos candidatos nuevos, cada uno como dúo:
  D: el tamboril insiste en una nota que baja por grados (Re–Do–Si♭–La) mientras el bajo sube (Sol–La–Si♭–Do: cuña),
     y una escala sube sobre el pedal de dominante hasta la cima de la semicadencia; el consecuente se desvía.
  E: la célula (bordado, salto de 4.ª y suspiro 4–3) en secuencia por terceras (Sol, Si♭, Re) sobre un pedal de
     tónica con una voz interior cromática; el tercer eslabón se rompe en el antecedente y se completa en el
     consecuente para ganar la cima.
    python examen/obras/m24/danza-compuesta/candidatos/gen_temas2.py
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir, octava  # noqa: E402


def B(v, d, i, **kw):
    return dict(v=octava(v, -1), d=d, i=i, **kw)


D_ant = [
    B("d''8\\p", "r8", "r8"),
    B("d''8-. d''-. d''-. d''8( c'') d''-.", "<bes, d>2.", "g,4.~ g,4 g,8", p="\\p"),
    B("c''4. c''8( bes') c''-.", "<d fis>2.", "a,4. a,4 a,8"),
    B("bes'8-. bes'-. bes'-. bes'8( a') bes'-.", "<d g>2.", "bes,4. bes,4."),
    B("a'4.~ a'8 g'-. fis'-.", "<a, d>2.", "c4. c4 c8"),
    B("g'8-.\\< a'-. bes'-. c''-. d''-. es''-.", "<d g>2.", "bes,4. bes,4 bes,8"),
    B("es''4(\\mf d''8) c''4( bes'8)", "<a, es>4. <fis, a,>4.", "c4. d4.", p="\\mf"),
    B("a'8-. bes'-. c''-. d''-. es''-. fis''-.", "<a, c>2.", "d,4 d8 d,4 d8"),
    B("g''4.~ g''8( fis'') d''-.\\p", "<a, d>2.", "d,4.~ d,4 r8"),
]
D_cons = [dict(x) for x in D_ant[1:5]]
D_cons[0] = B("d''8-.\\p d''-. d''-. d''8( c'') d''-.", "<bes, d>2.", "g,4.~ g,4 g,8", p="\\p")
D_cad = [
    B("g'8-.\\< a'-. bes'-. c''-. d''-. es''-.", "<c es>2.", "c4. c4 c8"),
    B("f''4.~\\f f''8( es'') d''-.", "<a, es>4. <bes, d>4.", "f,4. bes,4.", p="\\f"),
    B("es''8( d'') c''-. a'4( fis'8)", "<g, c>4. <a, c>4.", "es,4. d,4."),
    B("g'4. r4.", "<g, bes,>4. r4.", "g,4. r4."),
]
tema_d = [dict(id="A", bars=D_ant + D_cons + D_cad, rotulo=False)]

E_ant = [
    B("d'8\\p", "r8", "r8"),
    B("g'8-. fis'-. g'-. c''4( bes'8)", "<bes, d>2.", "g,4. g,4.", p="\\p"),
    B("a'4( g'8) fis'-. g'-. a'-.", "<bes, cis>4. <a, cis>4.", "g,4. g,4 g,8"),
    B("bes'8-. a'-. bes'-. es''4( d''8)", "<c es>4. <g, bes,>4.", "g,4 g,8 g,4."),
    B("c''4( bes'8) a'-. bes'-. c''-.", "<a, es>2.", "c4. c4."),
    B("d''8-.\\mf c''-. d''-. f''4( es''8)", "<fis, a,>4. <fis, c>4.", "fis,4. fis,4 d8", p="\\mf"),
    B("d''4( c''8) bes'-. c''-. d''-.", "<fis, a,>4. <fis, c>4.", "d,4. d4."),
    B("es''8-. d''-. c''-. bes'-. a'-. g'-.", "<g, c>4. <fis, a,>4.", "c4. d,4."),
    B("fis'4. r4 d'8\\p", "<a, d>4. r4.", "d,4. r4."),
]
E_cons = [dict(x) for x in E_ant[1:5]]
E_cons[0] = B("g'8-.\\p fis'-. g'-. c''4( bes'8)", "<bes, d>2.", "bes,4. g,4.", p="\\p")
E_cad = [
    B("d''8-.\\< c''-. d''-. g''4(\\f f''8)", "<bes, d>4. <bes, d>4.", "bes,4. bes,4 bes,8"),
    B("es''4( d''8) c''-. bes'-. a'-.", "<g, c>4. <fis, a,>4.", "c4. d4."),
    B("c''4( bes'8) a'4( c''8)", "<g, es>4. <fis, a,>4.", "c4. d,4."),
    B("bes'4.\\mf r4.", "<g, bes,>4. r4.", "g,4. r4.", p="\\mf"),
]
tema_e = [dict(id="A", bars=E_ant + E_cons + E_cad, rotulo=False)]

KW = dict(compas="6/8", sil="s2.", rest="R2.", anacrusa="8", tempo_txt="Allegro", tempo_unidad="4.", tempo=112,
          key0="g \\minor", compositor="")
for letra, s in (("d", tema_d), ("e", tema_e)):
    print(letra, escribir(AQUI / f"danza-tema-{letra}.ly", s, f"Tema {letra.upper()}", **KW))

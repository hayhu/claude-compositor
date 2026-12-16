"""Genera fuente.md de cada par a partir de pairs.json, stats.json y textos propios."""
import json, os, sys

ROOT = sys.argv[1]
P = json.load(open(sys.argv[2], encoding='utf8'))
S = json.load(open(sys.argv[3], encoding='utf8'))
BASE = 'https://www.tobis-notenarchiv.de/bach/'
W = 'https://tobis-notenarchiv.de/wp/bach-archiv/'
PAG = {
    '09-Wohltemperiertes_Klavier_I': W + 'instrumentalwerke/werke-fuer-klavier/das-wohltemperierte-klavier-teil-1/',
    '10-Wohltemperiertes_Klavier_II': W + 'instrumentalwerke/werke-fuer-klavier/das-wohltemperierte-klavier-teil-2/',
    '11-Praeludien_Fugen': W + 'instrumentalwerke/werke-fuer-klavier/praeludien-und-fugen/',
    '14-Orgelbuechlein': W + 'instrumentalwerke/orgelwerke/orgelbuechlein/',
    '16-Leipziger_Choraele': W + 'instrumentalwerke/orgelwerke/leipziger-choraele/',
}
WFB = W + 'notenbuecher-drucke-und-handschriften/das-klavierbuechlein-fuer-wilhelm-friedemann-bach-1720-21/'
LIC = ('CC BY-NC-SA 4.0 (Tobis Notenarchiv, <https://tobis-notenarchiv.de/wp/urheberrecht-und-nutzungsbeschraenkungen/>): '
       'se puede usar, transformar y redistribuir citando «Quelle: www.tobis-notenarchiv.de», **solo sin fines comerciales** '
       'y con la misma licencia. La música es de dominio público; la licencia cubre la edición digital. '
       'No es una licencia libre en sentido estricto (la cláusula NC lo impide): sirve para investigación interna.')

T = {
 'bach-bwv846a-846-preludio-do': dict(
  titulo='J. S. Bach, Preludio en do mayor: BWV 846a → BWV 846/1 (El clave bien temperado I, n.º 1)',
  tipo='teclado (clave/clavicordio), barroco', conf='alta', extra=[WFB],
  musico=('BWV 846a es el n.º 14 («Praeludium 1») del *Clavierbüchlein für Wilhelm Friedemann Bach* (1720), copiado por '
          'Bach para enseñar a su hijo. Dos años después Bach lo incorporó, revisado, como preludio n.º 1 de *El clave bien '
          'temperado I* (autógrafo de 1722). Según la edición Peters/pianolibrary, de las once versiones del cuaderno solo '
          'el preludio en do mayor y el de mi menor difieren de forma importante de 1722 (por eso llevan número BWV propio). '
          'Bach retocó la progresión central y, sobre todo, alargó el final: el pedal de dominante y el de tónica de la '
          'definitiva no están en la temprana, que cierra mucho antes.'),
  defin='BWV 846/1, el texto del autógrafo de 1722 de *El clave bien temperado I*, la colección que Bach preparó y copió en limpio como obra acabada.'),
 'bach-bwv847a-847-preludio-dom': dict(
  titulo='J. S. Bach, Preludio en do menor: BWV 847a → BWV 847/1 (El clave bien temperado I, n.º 2)',
  tipo='teclado, barroco', conf='alta', extra=[WFB],
  musico=('La temprana es la del *Clavierbüchlein für W. F. Bach* (1720, n.º 15, «Praeludium 2»), que Tobis cataloga como '
          'BWV 847a. La definitiva es la de *El clave bien temperado I* (1722). El cuerpo de semicorcheas se mantiene casi '
          'igual; Bach sustituye el final por la coda contrastante de la definitiva: *Presto* (c. 28), *Adagio* (c. 34) y '
          '*Allegro* (c. 35). La edición Peters/pianolibrary menciona además una versión intermedia (α3) que no está en el '
          'cuaderno; aquí no está codificada.'),
  defin='BWV 847/1, la de *El clave bien temperado I* (autógrafo de 1722).'),
 'bach-bwv851a-851-preludio-rem': dict(
  titulo='J. S. Bach, Preludio en re menor: BWV 851a → BWV 851/1 (El clave bien temperado I, n.º 6)',
  tipo='teclado, barroco', conf='alta', extra=[WFB],
  musico=('Temprana: *Clavierbüchlein für W. F. Bach* (1720, n.º 16, «Praeludium 3»), catalogada como BWV 851a. '
          'Definitiva: *El clave bien temperado I* (1722). Bach conserva el principio y alarga la segunda mitad: la '
          'temprana cierra en 15 compases y la definitiva prolonga el final hasta 26.'),
  defin='BWV 851/1, la de *El clave bien temperado I* (autógrafo de 1722).'),
 'bach-bwv855a-855-preludio-mim': dict(
  titulo='J. S. Bach, Preludio en mi menor: BWV 855a → BWV 855/1 (El clave bien temperado I, n.º 10)',
  tipo='teclado, barroco', conf='alta', extra=[WFB],
  musico=('Temprana: *Clavierbüchlein für W. F. Bach* (1720, n.º 18, «Praeludium 5»), BWV 855a: solo la figuración de la '
          'mano izquierda con sus acordes, un esqueleto armónico. Definitiva: *El clave bien temperado I* (1722), donde '
          'Bach pone encima una melodía ornamentada (cantabile) en la mano derecha (cc. 1–22) y añade una segunda sección '
          '*Presto* (cc. 23–41). Es, con el de do mayor, el preludio que más cambia entre el cuaderno y 1722 (edición '
          'Peters/pianolibrary).'),
  defin='BWV 855/1, la de *El clave bien temperado I* (autógrafo de 1722).',
  aviso='Ningún compás es idéntico porque la melodía nueva cubre toda la pieza, pero casi todo el esqueleto temprano sigue en la definitiva: el cambio es añadir una capa y una sección, no corregir.'),
 'bach-bwv870a-870-preludio-do': dict(
  titulo='J. S. Bach, Preludio en do mayor: BWV 870a (→ 870b) → BWV 870/1 (El clave bien temperado II, n.º 1)',
  tipo='teclado, barroco', conf='alta',
  musico=('BWV 870a es una versión temprana del preludio y fughetta en do mayor que luego abre *El clave bien temperado II* '
          '(NBA V/6.2, ed. Dürr, que la publica como «n.º 1a»). BWV 870b es, según IMSLP, la copia del manuscrito de '
          'Londres (c. 1739–1742): una versión intermedia que ya tiene la extensión final. La definitiva es BWV 870. '
          'Bach duplica el preludio: conserva, retocado, el principio (cc. 1–8) y desarrolla la segunda mitad (cc. 9–17 de '
          'la temprana pasan a ser cc. 9–34). La temprana está escrita en 2/2 y la definitiva en 4/4, con compases de la '
          'misma duración.'),
  defin=('BWV 870/1, el texto final de *El clave bien temperado II* tal como lo publica Tobis (no indica la fuente; la '
         'tradición final es la de la copia de Altnickol de 1744, con correcciones de Bach). La copia de Londres (870b) es anterior.'),
  aviso='La fughetta de 870a (cc. 18–51) frente a la fuga de 870 (83 cc.) queda fuera: la definitiva pasa de 80 compases.'),
 'bach-bwv872a-872-preludio-dos': dict(
  titulo='J. S. Bach, Preludio en do mayor → do sostenido mayor: BWV 872a/1 → BWV 872/1 (El clave bien temperado II, n.º 3)',
  tipo='teclado, barroco', conf='alta',
  musico=('BWV 872a es la versión temprana, en **do mayor**, del preludio y fuga en do sostenido mayor de *El clave bien '
          'temperado II* (IMSLP: «early version», WTC II n.º 3a). Bach la transporta medio tono arriba. El preludio tiene '
          'dos partes: un arpegio en 4/4 (cc. 1–24) y una sección fugada en 3/8 (cc. 25–51).'),
  defin='BWV 872/1, la de *El clave bien temperado II*.',
  aviso=('**Cuidado:** en la temprana, los cc. 1–24 están escritos como acordes con la indicación «arpeggio» (abreviatura '
         'de la fuente) y en la definitiva la figuración está escrita entera. Esa diferencia es de notación, no de música: '
         'para comparar hay que desarrollar los arpegios o quedarse con los cc. 25–51. Hay que transportar la temprana +1 '
         'semitono.')),
 'bach-bwv872a-872-fuga-dos': dict(
  titulo='J. S. Bach, Fughetta en do mayor → Fuga en do sostenido mayor: BWV 872a/2 → BWV 872/2 (El clave bien temperado II, n.º 3)',
  tipo='teclado, barroco', conf='alta',
  musico=('La fughetta de BWV 872a (do mayor, 19 cc.) es la forma temprana de la fuga en do sostenido mayor de *El clave '
          'bien temperado II* (35 cc.). Bach la transporta y la amplía: conserva la exposición y añade material en el '
          'desarrollo y una segunda mitad nueva.'),
  defin='BWV 872/2, la de *El clave bien temperado II*.',
  aviso='Hay que transportar la temprana +1 semitono para comparar.'),
 'bach-bwv875a-875-preludio-rem': dict(
  titulo='J. S. Bach, Preludio en re menor: BWV 875a → BWV 875/1 (El clave bien temperado II, n.º 6)',
  tipo='teclado, barroco', conf='media-alta',
  musico=('BWV 875a («Praeambulum in d-Moll») es la forma temprana del preludio en re menor de *El clave bien temperado '
          'II* (NBA V/6.2; IMSLP la lista como alternativa, «n.º 6a», sin la etiqueta «early»). Bach alarga varios pasajes '
          'en vez de cambiar el material: la pieza pasa de 43 a 61 compases.'),
  defin='BWV 875/1, la de *El clave bien temperado II*.'),
 'bach-bwv902-884-fuga-sol': dict(
  titulo='J. S. Bach, Fughetta en sol mayor → Fuga en sol mayor: BWV 902/2 → BWV 884/2 (El clave bien temperado II, n.º 15)',
  tipo='teclado, barroco', conf='alta',
  musico=('La fughetta del Preludio y fughetta BWV 902 es una versión anterior de la fuga en sol mayor de *El clave bien '
          'temperado II* (pianolibrary; IMSLP). Bach conserva el sujeto y la exposición, reescribe el desarrollo y alarga '
          'el final (de 60 a 72 compases).'),
  defin='BWV 884/2, la de *El clave bien temperado II*.',
  aviso='El preludio de BWV 902 (cc. 1–56) no forma parte del par; tampoco BWV 902a, que es la versión temprana de ese preludio y no del de 884.'),
 'bach-bwv901-886-fuga-lab': dict(
  titulo='J. S. Bach, Fughetta en fa mayor → Fuga en la bemol mayor: BWV 901/2 → BWV 886/2 (El clave bien temperado II, n.º 17)',
  tipo='teclado, barroco', conf='alta',
  musico=('La fughetta del Preludio y fughetta en fa mayor BWV 901 es la forma temprana de la fuga en la bemol mayor de *El '
          'clave bien temperado II*. Bach la transporta una tercera menor arriba, conserva casi literalmente los primeros '
          '22 compases y la continúa hasta duplicarla (24 → 50 cc.); la definitiva es a cuatro voces.'),
  defin='BWV 886/2, la de *El clave bien temperado II*.',
  aviso='Hay que transportar la temprana +3 semitonos. La temprana está en 2/2 y la definitiva en 4/4, con compases de la misma duración.'),
 'bach-bwv620a-620-christus-der-uns-selig-macht': dict(
  titulo='J. S. Bach, «Christus, der uns selig macht» (Orgelbüchlein): BWV 620a → BWV 620',
  tipo='órgano (teclado y pedal), barroco', conf='media',
  musico=('Coral del *Orgelbüchlein* (Weimar, c. 1713–1716), en canon a la octava. BWV 620a es la versión anterior que '
          'recoge el catálogo BWV; la definitiva es el texto del autógrafo del *Orgelbüchlein*. Misma longitud; los '
          'cambios son de detalle en todas las voces (ritmo y conducción).'),
  defin='BWV 620, el texto del autógrafo del *Orgelbüchlein*.',
  aviso='No he podido leer el aparato crítico de la NBA (IV/1) para confirmar la naturaleza exacta de 620a; Tobis la publica sin comentario. Confianza media.'),
 'bach-bwv630a-630-heut-triumphieret': dict(
  titulo='J. S. Bach, «Heut\' triumphieret Gottes Sohn» (Orgelbüchlein): BWV 630a → BWV 630',
  tipo='órgano, barroco', conf='media-baja',
  musico=('Tobis la titula «anderer Satz» (otra versión). La música es casi la misma que la del *Orgelbüchlein*: los '
          'cambios caen justo en los finales de los versos del coral (cc. 3, 7, 12, 17 y 22) y la definitiva tiene un '
          'compás más al final.'),
  defin='BWV 630, el texto del autógrafo del *Orgelbüchlein*.',
  aviso='No he podido confirmar en una fuente musicológica que 630a sea anterior a 630; la letra «a» del BWV suele marcar una versión secundaria. Usar solo como par de confianza media-baja.'),
 'bach-bwv658a-658-von-gott-will-ich-nicht-lassen': dict(
  titulo='J. S. Bach, «Von Gott will ich nicht lassen»: BWV 658a → BWV 658 (Corales de Leipzig)',
  tipo='órgano, barroco', conf='alta',
  musico=('Uno de los *Dieciocho corales de Leipzig*. Las versiones «a» son las de Weimar (c. 1710–1717), conocidas por '
          'copias; hacia 1739–1742 Bach las revisó y las copió él mismo en el manuscrito P 271. En 658 la revisión toca '
          'casi todos los compases (ornamentación y conducción de voces) y añade uno.'),
  defin='BWV 658, la copia autógrafa revisada de P 271 (Leipzig, 1739–1742).'),
 'bach-bwv659a-659-nun-komm-der-heiden-heiland': dict(
  titulo='J. S. Bach, «Nun komm, der Heiden Heiland»: BWV 659a → BWV 659 (Corales de Leipzig)',
  tipo='órgano, barroco', conf='alta',
  musico=('Coral de Leipzig con el *cantus firmus* muy ornamentado. 659a es la versión de Weimar; 659, la revisada en el '
          'autógrafo P 271 (1739–1742). Misma longitud; cambios de ornamentación y detalle repartidos por toda la pieza.'),
  defin='BWV 659, la del autógrafo de Leipzig P 271.',
  aviso='En el fichero de 659, Tobis numera los compases desde 656: hay que usar la posición, no el número.'),
 'bach-bwv660a-660-nun-komm-trio': dict(
  titulo='J. S. Bach, «Trio super: Nun komm, der Heiden Heiland»: BWV 660a → BWV 660 (Corales de Leipzig)',
  tipo='órgano, barroco', conf='alta',
  musico=('Trío con el coral en la soprano sobre dos bajos en canon. Tobis titula 660a «ältere Lesart» (lectura '
          'anterior); 660 es la versión revisada de P 271. Es el par con menos cambios: retoques puntuales en unos doce '
          'compases. (660b, con el coral en el pedal, es otra variante y no se incluye.)'),
  defin='BWV 660, la del autógrafo de Leipzig P 271.',
  aviso='En el fichero de 660a, Tobis numera los compases desde 657.'),
 'bach-bwv665a-665-jesus-christus-unser-heiland': dict(
  titulo='J. S. Bach, «Jesus Christus, unser Heiland»: BWV 665a → BWV 665 (Corales de Leipzig)',
  tipo='órgano, barroco', conf='alta',
  musico=('Motete coral de Leipzig. 665a es la versión de Weimar; 665, la revisada que Bach añadió a P 271 hacia 1746–1747. '
          'Misma longitud; muchos retoques de detalle.'),
  defin='BWV 665, la del manuscrito de Leipzig P 271.',
  aviso='Tobis escribe 665 en un solo pentagrama doble con indicaciones manualiter/pedaliter, y 665a en dos partes: comparar las notas, no la disposición.'),
 'bach-bwv666a-666-jesus-christus-alio-modo': dict(
  titulo='J. S. Bach, «Jesus Christus, unser Heiland, alio modo»: BWV 666a → BWV 666 (Corales de Leipzig)',
  tipo='teclado manualiter (órgano), barroco', conf='alta',
  musico=('Segunda versión del coral, solo para manuales. 666a es la de Weimar (Tobis: «Weimarer Fassung»); 666 la del '
          'manuscrito de Leipzig P 271, donde la copió Altnickol hacia 1750. Misma longitud; la mitad de los compases cambian en detalle.'),
  defin='BWV 666, la del manuscrito de Leipzig P 271.'),
 'bach-bwv667b-667-komm-gott-schoepfer': dict(
  titulo='J. S. Bach, «Komm, Gott Schöpfer, heiliger Geist»: BWV 667b (→ 667a) → BWV 667 (Corales de Leipzig)',
  tipo='órgano, barroco', conf='alta',
  musico=('Cadena de tres estados: 667b es el borrador de Weimar («Weimarer Entwurf», según Tobis), 667a la copia en limpio '
          'de Weimar («Weimarer Reinschrift») y 667 la versión de Leipzig (P 271, copiada por Altnickol hacia 1750). El '
          'primer verso es casi el coral 631 del *Orgelbüchlein*; el segundo lleva el coral en el pedal. Misma longitud; '
          'retoques repartidos, sobre todo en los cc. 2–10.'),
  defin='BWV 667, la del manuscrito de Leipzig P 271.'),
}


def fmt_size(n):
    return f'{n/1024:.0f} KB'


def tamano(st):
    be, bf = st['bars_early'], st['bars_final']
    d = abs(bf - be) / be
    if d >= 0.25 or st['early_in_final'] < 0.8:
        return 'grande'
    if st['identical_bars'] / be < 0.5:
        return 'medio'
    return 'pequeño'


filas = []
for p in P:
    pid = p['id']; t = T[pid]; st = S[pid]
    d = os.path.join(ROOT, pid)
    roles = [('early', 'primera versión'), ('inter', 'versión intermedia'), ('final', 'versión definitiva')]
    lines = [f"# {t['titulo']}", '',
             f"- **Tipo:** {t['tipo']}.",
             f"- **Confianza en el par** (que la primera sea anterior y la definitiva la que el compositor dio por buena): {t['conf']}.",
             f"- **Tamaño del cambio:** {tamano(st)}.", '', '## Ficheros', '',
             '| Fichero | Papel | Formato | Tamaño | Compases que tocan |', '|---|---|---|---|---|']
    for key, rol in roles:
        if key not in p:
            continue
        stem = os.path.basename(p[key])
        rng = p['er'] if key == 'early' else (p['fr'] if key == 'final' else p.get('ir', ['-', '-']))
        r = 'todo el fichero' if rng[0] == '-' else f'cc. {rng[0]}–{rng[1]} (numeración del fichero)'
        for ext, fm in (('zip', 'MusicXML (.xml dentro de un .zip)'), ('mid', 'MIDI')):
            fn = f'{stem}.{ext}'
            lines.append(f'| `{fn}` | {rol} | {fm} | {fmt_size(os.path.getsize(os.path.join(d, fn)))} | {r} |')
    lines += ['', '## De dónde sale', '']
    for key, rol in roles:
        if key not in p:
            continue
        sub = p[key].split('/')[1]
        lines.append(f"- {rol.capitalize()}: <{BASE}{p[key]}.zip> y <{BASE}{p[key]}.mid> "
                     f"(página: <{PAG[sub]}>).")
    for e in t.get('extra', []):
        lines.append(f'- La fuente de la primera versión aparece también en la página del cuaderno: <{e}>.')
    lines.append('- Descargado el 16-12-2026. Edición digital de Tobis Notenarchiv; la partitura (PDF en la misma dirección, con .pdf) '
                 'indica a veces la fuente manuscrita.')
    lines += ['', '## Licencia', '', LIC, '',
              '## Qué cambió, según la musicología', '', t['musico'], '',
              '## Qué cambió, medido (código propio sobre el MusicXML)', '',
              f"- Compases: {st['bars_early']} en la primera versión, {st['bars_final']} en la definitiva.",
              f"- Compases idénticos (mismas notas en las mismas posiciones, tras alinear las dos versiones): "
              f"{st['identical_bars']} de {st['bars_early']}.",
              f"- Notas que conserva la definitiva: el {round(100*st['early_in_final'])} % de las notas de la primera versión "
              f"aparece en algún compás de la definitiva.",
              f"- Notas: {st['notes_early']} → {st['notes_final']}."]
    if st['transpose_semitones']:
        lines.append(f"- La definitiva está transportada {st['transpose_semitones']:+d} semitonos respecto a la primera.")
    ch = [c for c in st['changed']]
    if ch:
        lines.append('- Tramos que cambian (primera → definitiva, numeración de cada fichero): '
                     + '; '.join(f"{a} → {b}" for _, a, b in ch[:14]) + ('; …' if len(ch) > 14 else '') + '.')
    if 'inter_vs_final' in st:
        iv = st['inter_vs_final']; ei = st['early_vs_inter']
        lines.append(f"- Versión intermedia: {ei['identical_bars']} compases idénticos con la primera y "
                     f"{iv['identical_bars']} de {iv['bars_early']} con la definitiva.")
    lines += ['', '## Cuál es la definitiva y por qué', '', t['defin'], '']
    if t.get('aviso'):
        lines += ['## Avisos', '', t['aviso'], '']
    open(os.path.join(d, 'fuente.md'), 'w', encoding='utf8', newline='\n').write('\n'.join(lines))
    filas.append(dict(id=pid, titulo=t['titulo'], conf=t['conf'], tam=tamano(st), st=st, tipo=t['tipo']))
json.dump(filas, open(sys.argv[4], 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(filas))

"""reserva-crudo.tsv (lecturas en bruto de Spotify) -> reproducciones-reserva.json.

Uso: python convertir_reserva.py   (desde esta carpeta o con rutas por defecto)

El crudo tiene, por álbum, una línea `#COL<TAB>colección<TAB>intérprete`, otra
`#ALBUM<TAB>id<TAB>título<TAB>n.º de pistas` y luego `pista_id<TAB>título<TAB>cifra` (cifra con
puntos de millar, u `OCULTA` si Spotify no la muestra). Cada pista se identifica por la obra y el
movimiento de su título (no por el orden del álbum).
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CRUDO = AQUI / 'reserva-crudo.tsv'
LISTA = AQUI / 'lista-reserva.tsv'
SALIDA = AQUI / 'reproducciones-reserva.json'
FECHA = '2026-12-16'

# Álbumes descartados: cifras ocultas (por debajo de ~1000) en casi todas las pistas.
DESCARTADOS = {
    '0x1IK9qN6ajF8dwiud2fUt': 'Accardo y Canino (K 379): 6 de 8 pistas ocultas; el resto, ~1500',
    '7AcRRK7RILU2AF4zmpjxso': 'Miroe (Clementi): una pista oculta y las otras dos en el umbral (~1600)',
    '4HxdbYWDuFWSRaycII7LKk': 'Kiyoko Tanaka (Kuhlau): las tres pistas ocultas',
    '5jXLLRRzm7ppl8ecsl9iz6': 'Colombo (Dussek op. 46): 11 de 12 pistas ocultas',
    '2TH0HiDWYLf6pGV22ectrX': 'Wallfisch y Nicholson (BWV 1017): las cuatro pistas ocultas',
    '1Vs2SajLYMDnweEU2k8O1C': 'Frydén y Leonhardt (BWV 1017): las cuatro pistas ocultas',
    '7gclFBLvDTGDndnSwA5TNL': 'Ilse von Alpenheim (Hob. XVI:28): las tres pistas ocultas',
}

# Notas por pista (metadatos erróneos o pistas que juntan dos piezas).
NOTAS_PISTA = {
    # Barenboim, op. 10/2: las pistas llevan los nombres de los movimientos de op. 10/1
    '2OtAwRPBzptXq1svzl5QFg': 'título de Spotify erróneo (nombres de op. 10/1); por número de sonata y duración (6:06) es op. 10/2, I',
    '6hlM43OU5divjHLRgTRuPp': 'título de Spotify erróneo (nombres de op. 10/1); por número de sonata y duración (4:04) es op. 10/2, II (Allegretto)',
    '4e9t7ao7mrem9UVPYljj9H': 'título de Spotify erróneo (nombres de op. 10/1); por número de sonata y duración (2:10) es op. 10/2, III (Presto)',
    # Lang Lang, Clementi op. 36/1
    '5Ml7s2KlfQ2aIoK3B4lvfT': 'Spotify rotula el I como «Spiritoso» (es el tempo de op. 36/3); el sencillo es op. 36/1',
    '22h3ELV6U6g0gRcLTB6VY3': 'cifra de otra escala que el resto del sencillo (título distinto, seguramente enlazada con otro lanzamiento)',
}

# Cifra compartida con un álbum que no está en este conjunto (comprobado a mano).
COMPARTIDAS = {
    '0wbZjuKQRtTLVebRujClnU': 'la misma cifra exacta (7 211 115) aparece en el I del álbum de 1974 «The Rider & Emperor» '
                              '(open.spotify.com/intl-es/album/5w3wNBSUiCEzUX1cRQHebg), cuyo II tiene otra cifra: '
                              'puede ser otra grabación enlazada; no es propia de esta',
}

# Una pista es «salto raro» si su cifra supera en más de 5 veces la mediana de las demás pistas
# de la misma colección en el mismo álbum (listas de reproducción, enlaces con reediciones, etc.).
SALTO = 5

ROM = {r: i for i, r in enumerate('I II III IV V VI VII VIII'.split(), 1)}
ORD = {'1st': 1, '2nd': 2, '3rd': 3, '4th': 4}


def mov(t, tras=r''):
    """Número de movimiento: romano o arábigo seguido de punto, o «1st Movement»."""
    m = re.search(tras + r'(?:^|[:,]\s*|\s-\s)([IVX]+|[ivx]+)\.\s', t)
    if m:
        return ROM.get(m.group(1).upper())
    m = re.search(tras + r'[:,]\s*(\d)\.\s', t)
    if m:
        return int(m.group(1))
    m = re.search(r'(1st|2nd|3rd|4th) Movement', t)
    if m:
        return ORD[m.group(1)]
    return None


def mapear(col, t):
    """Devuelve una lista de (clave, nota) para la pista; clave = id candidato o clave de pieza."""
    if 'Dvořák' in col:
        m = re.search(r'Op\. 75.*?(?:No\. |: )(\d)\b', t)
        return [(f'dvorak-op75-{m.group(1)}', '')] if m else []
    if 'op. 69' in col:
        n = mov(t)
        if n == 1:
            return [('beethoven-op69-1', '')]
        if n == 2:
            return [('beethoven-op69-scherzo', '')]
        if n == 3 and 'Allegro vivace' in t:
            return [('beethoven-op69-3', '')]
        if n == 3:
            return [('beethoven-op69-3a', 'en este álbum el Adagio cantabile y el Allegro vivace van en pistas separadas; la pieza de la lista es la suma')]
        if n == 4:
            return [('beethoven-op69-3b', 'en este álbum el Adagio cantabile y el Allegro vivace van en pistas separadas; la pieza de la lista es la suma')]
        return []
    if 'op. 18/4' in col:
        n = mov(t)
        return [(f'beethoven-op18-4-{n}', '')] if re.search(r'Op\. 18,? No\. 4\b', t) and n else []
    if 'op. 2/1' in col:
        n = mov(t)
        if re.search(r'Op\. 2,? No\. 1\b', t):
            return [({1: 'beethoven-op2-1-1', 2: 'beethoven-op2-1-2', 3: 'beethoven-op2-1-3', 4: 'beethoven-op2-1-4'}[n], '')]
        if re.search(r'Op\. 10,? No\. 2\b', t):
            return [({1: 'beethoven-op10-2-1', 2: 'beethoven-op10-2-2', 3: 'beethoven-op10-2-presto'}[n], '')]
        if 'Op. 79' in t:
            return [({1: 'beethoven-op79-1', 2: 'beethoven-op79-2', 3: 'beethoven-op79-vivace'}[n], '')]
        return []
    if 'K 379' in col:
        n = mov(t)
        if n == 1:
            nota = 'Adagio y Allegro en una sola pista: la cifra vale para mozart-k379-adagio y mozart-k379-allegro'
            return [('mozart-k379-adagio', nota), ('mozart-k379-allegro', nota)]
        if n == 2:
            return [('mozart-k379-tema', '')]
        if n == 3:
            return [('mozart-k379-3', 'el Allegretto final del tema con variaciones, en pista aparte')]
        return []
    if 'K 478' in col:
        n = mov(t)
        return [(f'mozart-k478-{n}', '')] if n else []
    if 'K 387' in col:
        m = re.search(r'K\. ?(387|421)', t)
        n = mov(t)
        return [(f'mozart-k{m.group(1)}-{n}', '')] if m and n else []
    if 'XVI:28' in col:
        n = mov(t)
        return [(f'haydn-hobxvi28-{n}', '')] if n else []
    if 'Clementi' in col:
        if not re.search(r'No\. 1\b', t, re.I):
            return []
        n = mov(t)
        return [({1: 'clementi-op36', 2: 'clementi-op36-2', 3: 'clementi-op36-3'}[n], '')]
    if 'Kuhlau' in col:
        if not re.search(r'Op\. 20,? No\. ?1\b', t, re.I):
            return []
        n = mov(t)
        return [(f'kuhlau-op20-1-{n}', '')]
    if 'BWV 1017' in col:
        n = mov(t)
        return [(f'bach-bwv1017-{n}', '')] if '1017' in t and n else []
    if 'BWV 1007' in col:
        if re.search(r'Menuets? I (&|and) II', t):
            nota = 'Menuet I y II en una sola pista: la cifra vale para bach-bwv1007-5 y bach-bwv1007-6'
            return [('bach-bwv1007-5', nota), ('bach-bwv1007-6', nota)]
        for pat, n in [(r'Pr[ée]lud', 1), (r'Allemande', 2), (r'Courante', 3), (r'Sarabande', 4),
                       (r'Menuet II|Minuet II', 6), (r'Menuet I|Minuet I', 5), (r'Gigue', 7)]:
            if re.search(pat, t):
                return [(f'bach-bwv1007-{n}', '')]
        return []
    if 'BWV 1004' in col:
        if '1004' in t:
            for pat, k in [(r'Allemand', 'alemanda'), (r'Corrente|Courante', 'corrente'),
                           (r'Saraband', 'zarabanda'), (r'Gig', 'giga'), (r'Cia[c]+on|Chacon', 'chacona')]:
                if re.search(pat, t):
                    return [(f'bach-bwv1004-{k}', '')]
        if '1006' in t:
            if re.search(r'Menuet I\s*-\s*V\. Menuet II|Menuets? I (&|and) II', t):
                return [('bach-bwv1006-menuets', 'Menuet I y II en una sola pista')]
            for pat, k in [(r'Preludio|Prelude', 'preludio'), (r'Loure', 'loure'), (r'Gavott', 'gavota'),
                           (r'Menuet II', 'menuet2'), (r'Menuet I', 'menuet1'), (r'Bour', 'bourree'), (r'Gig', 'giga')]:
                if re.search(pat, t):
                    return [(f'bach-bwv1006-{k}', '')]
        return []
    if 'BWV 816' in col:
        m = re.search(r'BWV (816|817)', t)
        if not m:
            return []
        for pat, k in [(r'Allemande', 'allemande'), (r'Courante', 'courante'), (r'Sarabande', 'sarabande'),
                       (r'Gavotte', 'gavotte'), (r'Polonaise', 'polonaise'), (r'Bour', 'bourree'),
                       (r'Loure', 'loure'), (r'Menuet|Minuet', 'menuet'), (r'Gigue', 'gigue')]:
            if re.search(pat, t):
                return [(f'bach-bwv{m.group(1)}-{k}', '')]
        return []
    if 'op. 76' in col:
        m = re.search(r'Op\. ?76,? No\. ?(\d)', t)
        v = re.search(r'II\. \(([a-e])\)', t)
        if m and v:
            return [(f'haydn-op76-{m.group(1)}-2{v.group(1)}',
                     'en este álbum el II (tema y cuatro variaciones) va en cinco pistas; la pieza de la lista es el movimiento entero')]
        n = mov(t)
        return [(f'haydn-op76-{m.group(1)}-{n}', '')] if m and n else []
    if 'HWV' in col:
        m = re.search(r'HWV ?(361|370)', t)
        n = mov(t)
        return [(f'handel-hwv{m.group(1)}-{n}', '')] if m and n else []
    return []


def cifra(s):
    s = s.strip()
    return None if s in ('OCULTA', '', 'TIMEOUT') else int(s.replace('.', ''))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    ids = {}
    for fila in csv.reader(LISTA.open(encoding='utf-8'), delimiter='\t'):
        if fila and fila[0].strip():
            ids[fila[0].strip()] = fila[1]
    registros, col, interp, album = [], None, None, None
    vistas = set()
    for linea in CRUDO.read_text(encoding='utf-8').splitlines():
        if not linea.strip() or linea.startswith('# '):
            continue
        p = linea.split('\t')
        if p[0] == '#COL':
            col, interp = p[1], p[2]
            continue
        if p[0] == '#ALBUM':
            album = p[1]
            continue
        if album in DESCARTADOS:
            continue
        tid, tit, c = p[0], p[1], cifra(p[2])
        if (album, tid) in vistas:
            continue
        vistas.add((album, tid))
        claves = mapear(col, tit)
        if not claves:
            print('SIN CLAVE', interp, tit, file=sys.stderr)
            continue
        for k, nota in claves:
            notas = [x for x in (nota, NOTAS_PISTA.get(tid, '')) if x]
            if c is None:
                notas.append('cifra oculta (menos de ~1000 reproducciones)')
            en = k in ids
            registros.append({
                'coleccion': col, 'id': k if en else None, 'titulo_pista': tit, 'interprete': interp,
                'album_url': 'https://open.spotify.com/intl-es/album/' + album,
                'pista_url': 'https://open.spotify.com/intl-es/track/' + tid,
                'reproducciones': c, 'en_corpus': en, 'fecha': FECHA,
                **({} if en else {'clave_pieza': k}),
                **({'nota': '; '.join(notas)} if notas else {}),
            })

    # misma pieza con la misma cifra en álbumes distintos: Spotify enlaza las pistas
    def clave(r):
        return r['id'] or r.get('clave_pieza')
    por_cifra = collections.defaultdict(set)
    for r in registros:
        if r['reproducciones']:
            por_cifra[(clave(r), r['reproducciones'])].add(r['album_url'])
    for r in registros:
        if r['reproducciones'] and len(por_cifra[(clave(r), r['reproducciones'])]) > 1:
            n = 'la misma pieza tiene la misma cifra exacta en otro álbum (Spotify enlaza las pistas): no es propia de esta grabación'
            r['nota'] = (r['nota'] + '; ' + n) if r.get('nota') else n
            r['cifra_compartida'] = True
    for r in registros:
        tid = r['pista_url'].rsplit('/', 1)[1]
        if tid in COMPARTIDAS:
            r['nota'] = (r['nota'] + '; ' + COMPARTIDAS[tid]) if r.get('nota') else COMPARTIDAS[tid]
            r['cifra_compartida'] = True

    # saltos raros dentro de cada obra en cada álbum
    def obra(r):
        k = clave(r)
        return k if k == 'clementi-op36' else re.sub(r'-[^-]+$', '', k)
    grupos = collections.defaultdict(dict)
    for r in registros:
        if r['reproducciones']:
            grupos[(r['album_url'], obra(r))][r['pista_url']] = r['reproducciones']
    for r in registros:
        g = grupos.get((r['album_url'], obra(r)), {})
        otras = sorted(v for k, v in g.items() if k != r['pista_url'])
        if r['reproducciones'] and len(otras) >= 2:
            med = otras[len(otras) // 2] if len(otras) % 2 else (otras[len(otras) // 2 - 1] + otras[len(otras) // 2]) / 2
            if r['reproducciones'] > SALTO * med:
                n = f'salto raro: {r["reproducciones"] / med:.0f} veces la mediana de las demás pistas de la misma obra en este álbum'
                r['nota'] = (r['nota'] + '; ' + n) if r.get('nota') else n

    SALIDA.write_text(json.dumps(registros, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    # resumen por colección: piezas de la lista con cifra propia y n.º de álbumes
    alb = collections.defaultdict(lambda: collections.defaultdict(set))
    for r in registros:
        if r['id'] and r['reproducciones'] is not None and not r.get('cifra_compartida'):
            alb[r['coleccion']][r['id']].add(r['album_url'])
    con = set()
    print('registros', len(registros), '| álbumes', len({r['album_url'] for r in registros}))
    for c, d in sorted(alb.items()):
        con |= set(d)
        dos = sum(1 for s in d.values() if len(s) >= 2)
        print(f'  {c}: {len(d)} piezas con cifra ({dos} con dos álbumes o más)')
    print('piezas de la lista con cifra propia:', len(con), 'de', len(ids))
    print('faltan:', ' '.join(sorted(set(ids) - con)))


if __name__ == '__main__':
    main()

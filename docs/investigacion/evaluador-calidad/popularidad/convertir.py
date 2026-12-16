"""TSV por álbum (scratchpad/pop) -> reproducciones.json con el id de la lista."""
import csv, json, re, sys, collections
from pathlib import Path

POP = Path(sys.argv[1]); LISTA = Path(sys.argv[2]); SALIDA = Path(sys.argv[3])
ids = {}
for fila in csv.reader(LISTA.open(encoding='utf-8'), delimiter='\t'):
    if fila and fila[0].strip():
        ids[fila[0].strip()] = fila[1]

ROM = {r: i for i, r in enumerate('I II III IV V VI VII VIII IX X XI XII XIII'.split(), 1)}

def rom(s):
    return ROM.get(s)

def clave(pref, t):
    """Devuelve (coleccion, clave) o None. clave = id candidato de la lista."""
    if pref in ('ks', 's68'):
        if 'segunda toma' in t:
            return ('Kinderszenen op. 15', None)
        m = re.search(r'Kinderszenen, Op\. 15: (?:No\. (\d+)|([IVX]+)\.)', t)
        if m:
            n = int(m.group(1)) if m.group(1) else rom(m.group(2))
            if 'Träumerei' in t and not re.search(r'(No\. 7|VII\.)', t):
                return ('Kinderszenen op. 15', None)
            return ('Kinderszenen op. 15', f'schumann-op15-{n}')
        m = re.search(r'Op\. 68: (?:No\. )?(\d+)', t)
        if m:
            return ('Álbum para la juventud op. 68', f'schumann-op68-{int(m.group(1))}')
    if pref == 'p28':
        m = re.search(r'Op\. 28: No\. (\d+)', t)
        if m:
            return ('Preludios op. 28', f'chopin-op28-{int(m.group(1))}')
    if pref == 'noc':
        m = re.search(r'Op\. (?:posth\. )?(\d+)(?::? No\. |/)(\d+)', t)
        if m:
            return ('Nocturnos (Chopin)', f'chopin-op{m.group(1)}-{m.group(2)}')
        m = re.search(r'Op\. (\d+)\s*[,:].*?No\. (\d+)', t)
        if m:
            return ('Nocturnos (Chopin)', f'chopin-op{m.group(1)}-{m.group(2)}')
        return ('Nocturnos (Chopin)', None)
    if pref == 'imp' and ('D. 899' in t or 'D. 935' in t):
        m = re.search(r'D\. (899|935).*?No\. (\d)', t)
        return ('Impromptus D 899 y D 935', f'schubert-d{m.group(1)}-{m.group(2)}')
    if pref == 'imp':
        if 'Op. 66' in t:
            return ('Impromptus (Chopin)', 'chopin-op66')
        return ('Impromptus (Chopin)', None)
    if pref in ('est', 'op39'):
        m = re.search(r'Op\. 39.*?No\. (\d+)', t)
        if m:
            return ('Álbum para la juventud op. 39 (Chaikovski)', f'chaikovski-op39-{int(m.group(1))}')
        m = re.search(r'(?:^|: )([IVX]+)\. (January|February|March|April|May|June|July|August|September|October|November|December)', t)
        if m:
            return ('Las estaciones op. 37a', f'chaikovski-op37-{rom(m.group(1))}')
    if pref == 'maz':
        m = re.search(r'Op\. (\d+):? No\. (\d+)', t)
        if m:
            return ('Mazurcas (Chopin)', f'chopin-op{m.group(1)}-{m.group(2)}')
        m = re.search(r'Op\. (\d+): ([IVX]+)\.', t)
        if m:
            return ('Mazurcas (Chopin)', f'chopin-op{m.group(1)}-{rom(m.group(2))}')
        return ('Mazurcas (Chopin)', None)
    if pref == 'val':
        m = re.search(r'Op\. (?:posth\. )?(\d+):? No\. (\d+)', t)
        if m:
            return ('Valses (Chopin)', f'chopin-op{m.group(1)}-{m.group(2)}')
        return ('Valses (Chopin)', None)
    if pref == 'mend':
        if '[sic: es op. 67, n.º 3]' in t:
            return ('Canciones sin palabras', 'mendelssohn-op67-3')
        m = re.search(r'Op\. (\d+)b?: ([IVX]+)\.', t)
        if m:
            return ('Canciones sin palabras', f'mendelssohn-op{m.group(1)}-{rom(m.group(2))}')
    if pref == 'grieg':
        m = re.search(r'Op\. (\d+): (?:No\. (\d+)|([IVX]+)\.)', t)
        if m:
            n = int(m.group(2)) if m.group(2) else rom(m.group(3))
            col = 'Stimmungen op. 73 (Grieg)' if m.group(1) == '73' else 'Piezas líricas (Grieg)'
            return (col, f'grieg-op{m.group(1)}-{n}')
    if pref == 'moz':
        m = re.search(r'K\. ?(331|545)\b.*?: (I|II|III)\.', t)
        if m:
            k, mv = m.group(1), rom(m.group(2))
            if k == '331':
                return ('Sonatas K 331 y K 545 (Mozart)', {1: 'mozart-k331-tema', 2: 'mozart-k331-menuetto'}.get(mv, f'mozart-k331-{mv}'))
            return ('Sonatas K 331 y K 545 (Mozart)', f'mozart-k545-{mv}')
    if pref == 'bee':
        m = re.search(r'Op\. 49,? No\. ?(\d).*?: ?(I|II)\.', t)
        if m:
            return ('Sonatas op. 49 (Beethoven)', f'beethoven-op49-{m.group(1)}-{rom(m.group(2))}')
    if pref == 'hay':
        m = re.search(r': (I|II|III)\.', t)
        if m:
            return ('Sonata Hob. XVI:27 (Haydn)', f'haydn-hobxvi27-{rom(m.group(1))}')
    if pref == 'bra':
        m = re.search(r'Op\. 39:? No\. (\d+)', t) or re.search(r'Waltz N[or]\.? (\d+)', t)
        if m and '39' in t:
            return ('Valses op. 39 (Brahms)', f'brahms-op39-{int(m.group(1))}')
        m = re.search(r'Op\. 118:? (?:No\. (\d)|([IVX]+)\.)', t)
        if m:
            n = int(m.group(1)) if m.group(1) else rom(m.group(2))
            return ('Seis piezas op. 118 (Brahms)', f'brahms-op118-{n}')
    if pref == 'burg':
        m = re.search(r'Op\. 100:? (?:No\. )?(\d+)', t) or re.search(r'No\. (\d+)', t)
        if m:
            return ('25 estudios op. 100 (Burgmüller)', f'burgmuller-op100-{int(m.group(1))}')
    if pref == 'et':
        m = re.search(r'Op\. 10:? No\. (\d+)', t)
        if m:
            return ('Estudios op. 10 (Chopin)', f'chopin-op10-{int(m.group(1))}')
    return None

registros = []
for f in sorted(POP.glob('*.tsv')):
    pref = f.stem.split('-')[0]
    lineas = f.read_text(encoding='utf-8').splitlines()
    cab = lineas[0].split('\t')
    album_url = 'https://open.spotify.com/intl-es/album/' + cab[1]
    interprete = cab[3]
    for l in lineas[1:]:
        if not l.strip():
            continue
        p = l.split('\t')
        tid, tit = p[0], p[1]
        pc = int(p[2]) if len(p) > 2 and p[2].strip() else None
        nota = p[3] if len(p) > 3 else ''
        r = clave(pref, tit)
        if r is None:
            print('SIN CLAVE', f.name, tit, file=sys.stderr)
            continue
        col, k = r
        en = k in ids
        registros.append({
            'coleccion': col, 'id': k if en else None, 'titulo_pista': tit.replace(' [sic: es op. 67, n.º 3]', ''),
            'interprete': interprete, 'album_url': album_url,
            'pista_url': 'https://open.spotify.com/intl-es/track/' + tid,
            'reproducciones': pc, 'en_corpus': en, 'fecha': '2026-12-16',
            **({'clave_pieza': k} if k and not en else {}),
            **({'nota': nota} if nota else {}),
        })

# misma pieza con la misma cifra en álbumes distintos: Spotify enlaza las pistas
claves = {}
for r in registros:
    claves[id(r)] = r['id'] or r.get('clave_pieza')
por_cifra = collections.defaultdict(set)
for r in registros:
    if r['reproducciones'] and claves[id(r)]:
        por_cifra[(claves[id(r)], r['reproducciones'])].add(r['album_url'])
for r in registros:
    k = (claves[id(r)], r['reproducciones'])
    if r['reproducciones'] and claves[id(r)] and len(por_cifra[k]) > 1:
        r['nota'] = (r.get('nota', '') + '; ' if r.get('nota') else '') +             'la misma pieza tiene la misma cifra exacta en otro álbum (Spotify enlaza las pistas): no es propia de esta grabación'
        r['cifra_compartida'] = True

SALIDA.parent.mkdir(parents=True, exist_ok=True)
SALIDA.write_text(json.dumps(registros, ensure_ascii=False, indent=1), encoding='utf-8')

# resumen
con = collections.defaultdict(set); sin = set(ids)
for r in registros:
    if r['id'] and r['reproducciones'] is not None and not r.get('cifra_compartida'):
        con[r['coleccion']].add(r['id'])
tot = set().union(*con.values()) if con else set()
print('registros', len(registros), '| ids con cifra propia', len(tot), 'de', len(ids))
for c, s in sorted(con.items()):
    print(f'  {c}: {len(s)}')
print('faltan:', sorted(set(ids) - tot))

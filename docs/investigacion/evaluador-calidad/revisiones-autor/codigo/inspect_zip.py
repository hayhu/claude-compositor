import sys, zipfile, glob, os, re
import xml.etree.ElementTree as ET
def strip(t): return t.split('}')[-1]
for z in sorted(glob.glob(os.path.join(sys.argv[1], '*.zip'))):
    try:
        zf = zipfile.ZipFile(z)
    except Exception as e:
        print(os.path.basename(z), 'ERR', e); continue
    names = zf.namelist()
    for n in names:
        if n.lower().endswith(('.xml','.musicxml')) and 'META-INF' not in n and 'container' not in n:
            data = zf.read(n)
            try:
                root = ET.fromstring(data)
            except Exception as e:
                print(os.path.basename(z), n, 'XMLERR', e); continue
            title = ' / '.join(x.text.strip() for x in root.iter() if strip(x.tag) in ('work-title','movement-title') and x.text)
            parts = [p for p in root if strip(p.tag)=='part']
            nmeas = [len([m for m in p if strip(m.tag)=='measure']) for p in parts]
            # count measures with numbers, sections by double bars / new title words
            times = []
            for p in parts[:1]:
                for m in p:
                    for t in m.iter():
                        if strip(t.tag)=='time':
                            b=[c.text for c in t if strip(c.tag)=='beats']; bt=[c.text for c in t if strip(c.tag)=='beat-type']
                            times.append(f"m{m.get('number')}:{b[0] if b else '?'}/{bt[0] if bt else '?'}")
                words=[]
                for m in p:
                    for w in m.iter():
                        if strip(w.tag)=='words' and w.text and len(w.text.strip())>2:
                            words.append(f"m{m.get('number')}:{w.text.strip()[:25]}")
            print(f"{os.path.basename(z)} | {n} | {len(data)//1024}KB | {title[:70]} | parts={len(parts)} meas={nmeas} | time={times[:6]} | words={words[:8]}")

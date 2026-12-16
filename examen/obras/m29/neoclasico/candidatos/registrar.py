import json,re,hashlib,sys
from pathlib import Path
base=Path('examen/obras/m29/neoclasico')
sub=sys.argv[1]; nivel=sys.argv[2]; ids=json.loads(sys.argv[3])
clave=json.load(open(base/sub/'clave.json',encoding='utf-8'))
out=[]
for k,v in sorted(clave.items()):
    p,o=k.split('/')
    f=base/sub/'respuestas'/f'{p}-{o}.md'
    t=f.read_text(encoding='utf-8')
    m=re.findall(r'Mejor:\**\s*\**\s*([AB])',t); c=re.findall(r'Confianza:\**\s*\**\s*(\d)',t)
    r=re.findall(r'Reconoces alguna\?:?\**\s*(.*)',t)
    g=m[-1]; a,b=ids[v['A']],ids[v['B']]
    out.append(dict(id=hashlib.sha1(f'{sub}-{k}'.encode()).hexdigest()[:12],fecha='2026-12-16',juez='J2',familia='claude',
      modelo='claude-opus-5-5',pregunta='mejor',nivel=nivel,kit=f'neoclasico-m29/{sub}/{p}',orden=1 if o=='o1' else 2,
      a=a,b=b,ganador=a if g=='A' else b,confianza=int(c[-1]),reconoce=r[-1].strip() if r else None,valido=True,motivo='',
      fuente=f.as_posix(),origen='directo'))
with open(base/'juicios.jsonl','a',encoding='utf-8') as fh:
    for j in out: fh.write(json.dumps(j,ensure_ascii=False)+'\n')
for j in out: print(j['kit'],j['orden'],j['a'],j['b'],'->',j['ganador'],j['confianza'],'|',j['reconoce'][:60] if j['reconoce'] else '')

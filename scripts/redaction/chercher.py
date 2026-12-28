"""Cherche dans le contenu et dans DODa.
  mot <clé> [/regex/…]   : comment une forme est déjà écrite dans les unités (« /xyz » : liste des clés)
  mots                   : tous les mots enseignés, unité par unité (contrôle des doublons)
  doda <regex[:::n]> …   : enregistrements DODa encore libres ; « rang latin | anglais »
"""
import json,sys
from lex import *
def mot(cles):
    lex,_,_,_=load()
    for k in cles:
        if k.startswith('/'):
            r=re.compile(k[1:]); print(k,' '.join(sorted(x for x in lex if r.search(x)))); continue
        if k not in lex: print(k,'ABSENT'); continue
        for x,n in lex[k].most_common(3):
            d=json.loads(x); print(k,n,d['arabe'],d['mot_id'],d['nature'],'+'.join(p['latin']+':'+(p.get('arabe') or '')+':'+p['role'] for p in d['parties'] or []),'|',d['glose'])
def mots_enseignes():
    for f in sorted(glob.glob(C+'*/mots.json')):
        print(f.split('/')[-2],' · '.join(f"{m['latin']}={m['francais'][0]}" for m in json.load(open(f))))
def doda(motifs):
    import pyarrow.parquet as pq
    pris=set(json.load(open(RACINE+'scripts/audio/doda.json')).values()); L=[]; r=0
    for f in sorted(glob.glob(RACINE+'sources/doda-audio/*.parquet')):
        for x in pq.read_table(f,columns=['darija_Latn','english']).to_pylist():
            if r not in pris and len(x['darija_Latn'] or '')<=62: L.append((r,x['darija_Latn'],x['english'] or ''))
            r+=1
    vus=set()
    for a in motifs:
        a,_,n=a.partition(':::'); n=int(n or 30); m=re.compile(a,re.I); print('==',a); k=0
        for r,la,en in L:
            if r in vus or not m.search(f'{la} ||| {en}'): continue
            vus.add(r); print(r,la,'|',en[:70]); k+=1
            if k>=n: break
if __name__=='__main__':
    q,*a=sys.argv[1:] or ['']
    if q=='mot': mot(a)
    elif q=='mots': mots_enseignes()
    elif q=='doda': doda(a)
    else: print(__doc__)

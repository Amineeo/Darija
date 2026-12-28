import json,re,sys
from lex import C as R,MOT
seen=set()
def walk(o,cb):
    if isinstance(o,dict):
        if 'segments' in o and 'francais' in o: cb(o)
        for v in o.values(): walk(v,cb)
    elif isinstance(o,list):
        for v in o: walk(v,cb)
def cb(p):
    if p['latin'] in seen: return
    seen.add(p['latin'])
    w=[m.group() for m in MOT.finditer(p['francais'])]
    if '  ' in p['francais'] or p['francais'][0].islower(): print('ESPACE/MIN',p['francais'])
    u=set(i for s in p['segments'] for i in s['francais_indices'])
    miss=[x for i,x in enumerate(w) if i not in u]
    print(' · '.join(f"{s['latin']}={'_'.join(w[i] for i in s['francais_indices']) or '∅'}" for s in p['segments']),'  !!'+'_'.join(miss) if miss else '')
for u in sys.argv[1:]:
    print('#####',u)
    for f in ('grammaire','dialogue','texte','situation','mots','verbes','exercices','ecoute'): walk(json.load(open(R+u+'/'+f+'.json')),cb)

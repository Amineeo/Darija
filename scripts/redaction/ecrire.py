"""Écrit une unité dans content/ : python3 ecrire.py [--essai] 37 38 (lit unites/u37d.py, dans cet ordre).
--essai : montre seulement les formes inconnues, sans rien écrire."""
import json,os,runpy,sys
from lex import RACINE
ici=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ici+'/unites')
essai='--essai' in sys.argv; doda=RACINE+'scripts/audio/doda.json'
for f in [x for x in sys.argv[1:] if x!='--essai']:
    u=runpy.run_path(f'{ici}/unites/u{f}d.py')['u']
    if essai:
        for e in dict.fromkeys(u.err): print(e)
        continue
    if not u.ecrire(): sys.exit(1)
    d={k:v for k,v in json.load(open(doda)).items() if not k.startswith(u.p+'-')}; pris=set(d.values())
    for p in u.ecoute:
        r=int(p['source']['ref'].split()[1])
        if r in pris: sys.exit(f'enregistrement {r} déjà utilisé')
        pris.add(r); d[p['id']]=r
    open(doda,'w').write(json.dumps(d,ensure_ascii=False,indent=2)+'\n')

"""Formes déjà employées, avec leur glose : python3 scripts/redaction/formes.py '^bekri' 'rreb3a'"""
import sys,re
from lex import *
lex,_,_,_=load()
import json
for p in sys.argv[1:]:
    ks=[k for k in lex if re.search(p,k)]
    print('==',p,'|',' ; '.join(f"{k}[{json.loads(lex[k].most_common(1)[0][0])['glose']}]{sum(lex[k].values())}" for k in sorted(ks,key=lambda k:-sum(lex[k].values()))[:16]))

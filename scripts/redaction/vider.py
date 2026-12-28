import json,re,sys
from lex import C
R=C
MOT=re.compile(r"aujourd['’]hui|[^\W_]+(?:-[^\W_]+)*(?:['’](?=[^\W\d_]))?",re.I)
def ph(p,seg=False):
    inv={}
    for i,s in enumerate(p['segments']):
        for k in s['francais_indices']: inv.setdefault(k,[]).append(i)
    n=-1;out='';f=0;fr=p['francais']
    for m in MOT.finditer(fr):
        n+=1;out+=fr[f:m.start()]+m.group()+('{'+','.join(map(str,inv[n]))+'}' if n in inv else '');f=m.end()
    out+=fr[f:]
    lat=p['latin']
    for s in p['segments']:
        if ' ' in s['latin']: lat=lat.replace(s['latin'],s['latin'].replace(' ','_'),1)
    return f"{lat} || {p['francais']}" if not seg else f"{lat} || {out}"
if __name__=='__main__':
    u=sys.argv[1]; seg=len(sys.argv)>2
    L=lambda f:json.load(open(R+u+'/'+f+'.json'))
    for m in L('mots'):
        print('MOT',m['id'],m['arabe'],m['latin'],m['variantes_latin'],m['francais'],m['type'],m['genre'],m['pluriel'] and m['pluriel']['latin'],'|A',m.get('associations'),m.get('contraires'),m.get('confusions'),'|',m['notes']['registre'],m['notes']['region'],m['notes']['usage'],m['notes']['arabe_standard'],m['emprunt'],m['source']['ref'],m['doute'],'\n   ',ph(m['exemple'],seg))
    for v in L('verbes'):
        print('VERBE',v['id'],v['latin'],v['francais'],v['modele'],v['source'],v['doute'])
        print('  ',' ; '.join(f['latin'] for f in v['formes']))
        for p in v['phrases']: print('  ',ph(p,seg))
    for g in L('grammaire'):
        print('NOTION',g['id'],g['notion_id']);[print('  R',r) for r in g['regle']]
        print('  S',ph(g['schema'],seg),'\n  C',g['contraste_francais'])
        for p in g['phrases']: print('  -',ph(p,seg))
        print('  X',ph(g['contre_exemple']['incorrect']),'=>',g['contre_exemple']['explication'],'\n  E',g['exception'])
        for e in g['erreurs_probables']: print('  !',e)
    for l in L('lecons'): print('LECON',l['titre'],'|',l['objectif'],l['duree_min'],l['nouveaux']);[print('   ',json.dumps(e,ensure_ascii=False)) for e in l['etapes']]
    d=L('dialogue');print('DIALOGUE',d['titre'],d['contexte'])
    for r in d['repliques']: print('  ',r['personnage'],':',ph(r,seg))
    for q in d['questions']: print('  Q',q['question'],q['choix'],q['bonne'],q['explication'])
    d=L('texte');print('TEXTE',d['titre'])
    for r in d['phrases']: print('  ',ph(r,seg))
    for q in d['questions']: print('  Q',q['question'],q['choix'],q['bonne'],q['explication'])
    d=L('situation');print('SITUATION',d['titre'],d['mission'])
    for n in d['noeuds']:
        print('  @',n['id'],n['personnage'],':',ph(n['replique'],seg),n['fin'] or '')
        for c in n['choix']: print('     >',c['suivant'],':',ph(c['phrase'],seg))
    for e in L('exercices'):
        c=' '.join((x['id']+('/'+x['temps'] if 'temps' in x else '')) for x in e['cibles'])
        r={k:v for k,v in e.items() if k not in('id','type','cibles','source','doute','review_status','phrase','reponses','depart','choix','consigne','explication','erreur_visee')}
        print('EX',e['id'][6:],e['type'],'|',e['consigne'],'|',c,'|',e['erreur_visee'],'|',e['explication'],'|',json.dumps(r,ensure_ascii=False))
        if e.get('phrase'): print('    P',ph(e['phrase'],seg))
        if e.get('depart'): print('    D',ph(e['depart'],seg))
        for x in e.get('reponses',[]): print('    =',ph(x,seg))
        for i,x in enumerate(e.get('choix',[])): print('    ',('*' if i==e.get('bonne') else '-') + (x if isinstance(x,str) else f"[{x['correcte']}] {ph(x['phrase'],seg)} => {x['explication']}"))
    for p in L('ecoute'): print('EC',p['source']['ref'],ph(p,seg))

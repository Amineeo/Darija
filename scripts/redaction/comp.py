import json,re,os,sys,copy
from lex import *
SEP=r"[\s.,;:!?…«»\"()]+"
PONCT={',':'،','?':'؟',';':'؛'}
ROLE={'p':'prefixe','r':'radical','s':'suffixe','a':'article','P':'preposition','o':'pronom','n':'negation'}
SUN=('ch','j','TT','T','D','S','d','t','r','n','s','z')
class Unite:
    def __init__(s,uid,skip):
        s.uid=uid; s.p=uid[:5]; s.N={}; s.err=[]; s.used=set()
        s.lex,_,_,_=load(skip=skip)
        s.mots=[];s.verbes=[];s.gram=[];s.lecons=[];s.ex=[];s.ecoute=[]
        s.formes_verbes()
    # --- lexique
    def add(s,key,**k):
        s.N.setdefault(key,[]).append({x:k.get(x) for x in('arabe','mot_id','nature','parties','glose')})
    def defs(s,txt):
        "clé ; arabe ; nature ; id|- ; parties|- ; glose"
        for l in txt.strip().splitlines():
            if not l.strip(): continue
            a=[x.strip() for x in l.split(';',5)]
            if len(a)!=6: raise Exception('def '+l)
            k,ar,nat,i,pa,gl=a
            parts=None
            if pa!='-':
                parts=[]
                for q in pa.split('+'):
                    b=q.split('.'); d={'latin':b[0],'arabe':b[1],'role':ROLE[b[2]]}
                    if b[2]=='P': d['nature']='preposition'
                    if b[2]=='o': d['nature']='pronom'
                    if b[2]=='a': d['nature']='article'
                    if b[2]=='n': d['nature']='negation'
                    parts.append(d)
            if i!='-' and not re.match(r'[ab][12]-\d\d-',i): i=s.p+'-'+i
            s.add(k,arabe=ar,nature=nat,mot_id=None if i=='-' else i,parties=parts,glose=gl)
    def nom(s,key,ar,i,indef,defi,a_=None,nature='nom'):
        "nom et ses formes à article ; a_ = « à + article »"
        i=i if re.match(r'[ab][12]-\d\d-',i) else s.p+'-'+i
        s.add(key,arabe=ar,nature=nature,mot_id=i,parties=None,glose=indef)
        ini=next((x for x in SUN if key.startswith(x)),None)
        art=ini or 'l'
        A={'latin':art,'arabe':'ال','role':'article','nature':'article'}; R={'latin':key,'arabe':ar,'role':'radical'}
        s.add(art+key,arabe='ال'+ar,nature=nature,mot_id=i,parties=[A,R],glose=defi)
        s.add('l'+art+key,arabe='لل'+ar,nature=nature,mot_id=i,parties=[{'latin':'l','arabe':'ل','role':'preposition','nature':'preposition'},{'latin':art,'arabe':'ل','role':'article','nature':'article'},R],glose=a_ or 'à : '+defi)
        for pr,pa,g in(('b','ب','avec '),('f','ف','dans ')):
            s.add(pr+art+key,arabe=pa+'ال'+ar,nature=nature,mot_id=i,parties=[{'latin':pr,'arabe':pa,'role':'preposition','nature':'preposition'},A,R],glose=g+defi)
    def formes_verbes(s): pass
    def verbe(s,i,latin,arabe,fr,modele_src,subs,gloses,modele,ref,doute,phrases):
        u,idx,st=modele_src
        v=json.load(open(C+u+'/verbes.json'))[idx]; formes=copy.deepcopy(v['formes'])
        def L(x):
            for a,b in subs[0]: x=x.replace(a,b)
            return x
        def A(x):
            for a,b in subs[1]: x=x.replace(a,b)
            return x
        vid=s.p+'-'+i
        for f in formes:
            for p in f['parties']:
                if p['role']=='radical': p['latin']=L(p['latin'])
            f['arabe']=A(f['arabe']); neu=''.join(p['latin'] for p in f['parties'])
            l=f['latin']
            f['latin']=('ma ghadich ' if l.startswith('ma ghadich ') else 'ghadi ' if l.startswith('ghadi ') else 'ma ' if l.startswith('ma ') else '')+(re.sub(r'^(maghadich|ghadi|ma)','',neu) if re.match(r'(ma|ghadi) ',l) else neu)
            f['audio']=None
            g=gloses(f['temps'],f['personne'],f['polarite'])
            par=None
            s.add(f['latin'].replace(' ','_'),arabe=f['arabe'],nature='verbe',mot_id=vid,parties=par if par else None,glose=g)
        o={'id':vid,'francais':fr,'arabe':arabe,'latin':latin,'modele':modele,'temps_absents':[],'formes':formes,'phrases':[s.pid(f'{i}-p-{n+1}',x) for n,x in enumerate(phrases)],'source':{'type':'doda' if ref else 'modele','ref':ref},'doute':doute,'review_status':'a_relire'}
        s.verbes.append(o)
    def resoudre(s,key,chunk,ctx):
        m=re.match(r'^(.*?)\{(.*)\}$',key); ov=None
        if m: key,ov=m.group(1),m.group(2).replace('_',' ').replace("'","’")
        c=[copy.deepcopy(x) for x in s.N.get(key,[])]
        if not c: c=[json.loads(x) for x,_ in s.lex[key].most_common()] if key in s.lex else []
        if not c:
            s.err.append(f'INCONNU {key}   dans « {ctx} »'); return {'arabe':'؟','mot_id':None,'nature':'autre','parties':None,'glose':'?'}
        s.used.add(key)
        r=c[0]
        if ov:
            r=dict(r); ov,_,na=ov.partition('#'); r['glose']=ov
            na,_,ar=na.partition('=')
            na,_,mid=na.partition('@')
            if ar: r['arabe']=ar
            if mid: r['mot_id']=mid; r['parties']=None
            if na.endswith('-'): r['mot_id']=None; r['parties']=None; na=na[:-1]
            if na: r['nature']=na
        elif chunk is not None:
            w=set(x.lower() for x in mots(chunk))
            tu=bool(w&{'tu','te','t’','toi'}); 
            def g(x): return x['glose'] or ''
            is2=lambda x: re.search(r'\btu\b',g(x)); is3=lambda x: re.search(r'\belle\b',g(x)) and not is2(x)
            if r['nature']=='verbe' and re.match(r'(ma_)?(ghadi_|ghadich_)?(kat|t)',key):
                if tu and not is2(r):
                    a=[x for x in c if is2(x)]
                    if a: r=a[0]
                    elif is3(r): s.err.append(f'PERSONNE tu? {key} [{g(r)}] « {ctx} »')
                elif not tu and is2(r) and '?' not in ctx:
                    a=[x for x in c if is3(x)]
                    if a and w: r=a[0]
        return r
    # --- phrases
    def ph(s,txt,audio=None):
        if '||' not in txt: raise Exception('phrase '+txt)
        la,fr=[x.strip() for x in txt.split('||')]
        fr=fr.replace("'","’")
        toks=[(m.group(),m.start(),m.end()) for m in re.finditer(r"(?:\{[^}]*\}|[^\s.,;:!?…«»\"()])+",la)]
        chunks=[];pos=0;full='';nx=0;own=[]
        for ch in fr.split('|'):
            m=re.match(r'^(\s*)(-|\d+(?:,\d+)*)(.*)$',ch,re.S)
            if m:
                ch=m.group(1)+m.group(3); idx=[] if m.group(2)=='-' else [int(x) for x in m.group(2).split(',')]
            else: idx=[nx]
            if m and not idx and not m.group(3).strip(): nx+=1
            if idx and re.match(r'\s*-\s*[.,;:!?…]*$',m.group(3) if m else ''): s.err.append(f'TIRET affiché « {txt} »')
            if idx: nx=max([nx]+[i+1 for i in idx]) if len(own)>0 else max(idx)+1
            if (not full or full.endswith(' ')) and ch.startswith(' '): ch=ch.lstrip()
            if full.endswith('’') or re.match(r'\s+(,|-\w)',ch): ch=ch.lstrip()
            if own and re.match(r'-\w',ch):  # « Dis|1 -moi » : un seul mot, « Dis-moi », pour les deux
                a,b,i,t=own[-1]; own[-1]=(a,b+len(ch),i+idx,t+ch); full+=ch; continue
            own.append((len(full),len(full)+len(ch),idx,ch)); full+=ch
        for x in own:
            for k in x[2]:
                if k>=len(toks) and x[3].strip(): s.err.append(f'INDICE {k} « {txt} »')
        ind=[[] for _ in toks]
        for j,m in enumerate(MOT.finditer(full)):
            for a,b,idx,_ in own:
                if a<=m.start()<b:
                    for k in idx:
                        if k<len(toks): ind[k].append(j)
        segs=[]; ar='';lat='';last=0
        for k,(t,a,b) in enumerate(toks):
            chk=' '.join(ch for _,_,idx,ch in own if k in idx)
            r=s.resoudre(t,chk,la)
            sg={'arabe':r['arabe'],'latin':re.sub(r'\{.*\}$','',t).replace('_',' '),'mot_id':r['mot_id'],'nature':r['nature']}
            if r.get('parties'): sg['parties']=[{a:b for a,b in p.items() if a!='francais_indices'} for p in r['parties']]
            sg['glose']=r['glose']; sg['francais_indices']=ind[k]
            e=la[last:a]; last=b
            ar+=''.join(PONCT.get(c,c) for c in e)+sg['arabe']; lat+=e+sg['latin']; segs.append(sg)
        e=la[last:]; ar+=''.join(PONCT.get(c,c) for c in e); lat+=e
        if full.strip()=='' : s.err.append('VIDE '+txt)
        return {'arabe':ar,'latin':lat,'francais':full.strip(),'audio':audio,'segments':segs}
    def rel(s,src='modele',ref=None,doute=None): return {'source':{'type':src,'ref':ref},'doute':doute,'review_status':'a_relire'}
    def pid(s,i,txt,audio=None,src='modele',ref=None,doute=None):
        p=s.ph(txt,audio); p['id']=s.p+'-'+i; p.update(s.rel(src,ref,doute)); return p
    # --- mots
    def mot(s,i,arabe,latin,var,fr,typ,ex,ref,genre=None,note=None,pluriel=None,emprunt=None,assoc=None,confus=None,contr=None,doute=None,registre='courant',theme=None):
        if isinstance(fr,str): fr=[fr]
        o={'id':s.p+'-'+i,'arabe':arabe,'latin':latin,'variantes_latin':var.split(','),'francais':[x.replace("'","’") for x in fr],'type':typ,'genre':genre,'pluriel':pluriel}
        full=lambda l:[x if re.match(r'[ab]\d-\d\d-',x) else s.p+'-'+x for x in l.split()]
        if assoc:o['associations']=full(assoc)
        if contr:o['contraires']=full(contr)
        if confus:o['confusions']=full(confus)
        o.update({'theme':theme or s.theme,'niveau':s.uid[:2].upper(),'exemple':s.ph(ex),'audio':None,'notes':{'region':None,'registre':registre,'arabe_standard':None,'usage':note and note.replace("'","’")},'emprunt':emprunt})
        o.update(s.rel(*( ('doda',ref) if ref else ('modele',None)),doute)); s.mots.append(o)
        if not any(x['mot_id']==o['id'] for x in o['exemple']['segments']): s.err.append('EXEMPLE sans le mot '+i)
    def fiche(s,slug,regle,schema,contraste,phrases,contre,expl,exception,erreurs,doute=None):
        t=lambda x:x.replace("'","’")
        s.gram.append({'id':f'{s.p}-fiche-{slug}','notion_id':'notion-'+slug,'regle':[t(x) for x in regle],'schema':s.ph(schema),'contraste_francais':t(contraste),'phrases':[s.pid(f'{slug}-p-{n+1}',x) for n,x in enumerate(phrases)],'contre_exemple':{'incorrect':s.ph(contre),'explication':t(expl)},'exception':exception and t(exception),'erreurs_probables':[{'nature':a,'erreur':t(b),'explication':t(c)} for a,b,c in erreurs],**s.rel(doute=doute)})
    def cib(s,l):
        r=[]
        for x in l.split():
            if x.startswith('n:'): r.append({'sorte':'notion','id':'notion-'+x[2:]})
            else:
                f=x if re.match(r'[ab]\d-\d\d-',x) else s.p+'-'+x
                if '/' in f: a,b=f.split('/'); r.append({'sorte':'conjugaison','id':a,'temps':b})
                else: r.append({'sorte':'mot','id':f})
        return r
    def E(s,l,typ,consigne,cibles,err,expl,**k):
        n=1+sum(e['id'].startswith(f'{s.p}-l{l}-') for e in s.ex)
        t=lambda x:x.replace("'","’")
        o={'id':f'{s.p}-l{l}-ex{n}','type':typ,'consigne':t(consigne),'explication':t(expl),'cibles':s.cib(cibles),'erreur_visee':err,**s.rel()}
        if typ=='qcm': o.update(phrase=s.ph(k['p']),choix=[t(x) for x in k['c']],bonne=k['b'])
        elif typ=='trou':
            p=s.ph(k['p']); d=[]
            for x in k['d']:
                r=s.resoudre(x,None,k['p']); d.append({'arabe':r['arabe'],'latin':x.replace('_',' ')})
            o.update(phrase=p,segment=k['seg'],distracteurs=d)
        elif typ=='ordre': o.update(phrase=s.ph(k['p']),autres_ordres=k.get('o',[]))
        elif typ=='transformation': o.update(depart=s.ph(k['p']),reponses=s.reps(k['r']))
        elif typ=='saisie': o.update(enonce=t(k['e']),reponses=s.reps(k['r']))
        elif typ=='conjugaison':
            v,te,pe,po=k['v']; o.update(verbe_id=v if re.match(r'[ab]\d-',v) else s.p+'-'+v,temps=te,personne=pe,polarite=po,phrase=s.ph(k['p']))
        elif typ=='analyse': o.update(phrase=s.ph(k['p']),nature=k['n'])
        elif typ=='association': o.update(paires=[{'mot_id':a if re.match(r'[ab]\d-',a) else s.p+'-'+a,'francais':t(b)} for a,b in k['a']])
        elif typ=='replique': o.update(contexte=t(k['x']),choix=[{'phrase':s.ph(a),'correcte':b,'explication':t(c)} for a,b,c in k['c']])
        s.ex.append(o)
    def reps(s,l):
        "+ devant : ajoute la variante avec « ana / Moi, » ; dyal -> d ajouté d'office"
        out=[];seen=set()
        def push(t):
            p=s.ph(t)
            if p['latin'] not in seen: seen.add(p['latin']); out.append(p)
        for t in l:
            A=t.startswith('+'); t=t.lstrip('+').strip(); L=[t]
            if A:
                la,fr=[x.strip() for x in t.split('||')]
                ch=[];nx=0
                for c in fr.split('|'):
                    m=re.match(r'^(\s*)(-|\d+(?:,\d+)*)(.*)$',c,re.S)
                    if m:
                        if m.group(2)=='-': ch.append(c); continue
                        idx=[int(x)+1 for x in m.group(2).split(',')]; ch.append(m.group(1)+','.join(map(str,idx))+m.group(3)); nx=idx[-1]
                    else: ch.append(re.match(r'\s*',c).group()+str(nx+1)+c.lstrip()); nx+=1
                f0=ch[0]; m=re.match(r'^(\s*(?:\d+(?:,\d+)*|-))(.*)$',f0,re.S)
                b=m.group(2); b=b[:1].lower()+b[1:]
                L.append('ana '+la+' || 0Moi, |'+m.group(1)+b+''.join('|'+c for c in ch[1:]))
            for x in L:
                push(x)
                if re.search(r'\bdyal\b',x): push(re.sub(r'\bdyal\b','d',x))
        return out
    def lecon(s,n,titre,obj,sit,groupes,obs,obsids,dec,notion,emploi,situation=False):
        t=lambda x:x.replace("'","’"); f=lambda x:s.p+'-'+x
        ids=[e['id'] for e in s.ex if e['id'].startswith(f'{s.p}-l{n}-')]
        q,ch,b,xp=dec
        s.lecons.append({'id':f(f'lecon-{n}'),'titre':t(titre),'objectif':'À la fin, je sais '+t(obj),'duree_min':8,'nouveaux':[f(x) for g in groupes for x in g.split()],'etapes':[
          {'temps':'situation','dialogue_id':f('dialogue'),'de':sit[0],'a':sit[1]},
          *[{'temps':'mots','mots':[f(x) for x in g.split()]} for g in groupes],
          {'temps':'observation','consigne':t(obs),'phrases':[f(x) for x in obsids.split()]},
          {'temps':'decouverte','question':{'id':f(f'l{n}-decouverte'),'question':t(q),'choix':[t(x) for x in ch],'bonne':b,'explication':t(xp)}},
          {'temps':'regle','notion_id':'notion-'+notion},
          {'temps':'pratique','exercices':ids[:-4]},{'temps':'production','exercices':ids[-4:-2]},
          {'temps':'emploi','consigne':t(emploi),'situation_id':f('situation') if situation else None,'exercices':ids[-2:]}]})
    def quest(s,pre,l): return [{'id':f'{s.p}-{pre}-q{n+1}','question':q.replace("'","’"),'choix':[x.replace("'","’") for x in c],'bonne':b,'explication':e.replace("'","’")} for n,(q,c,b,e) in enumerate(l)]
    def dialogue(s,titre,ctx,rep,q):
        R=[]
        for n,x in enumerate(rep):
            nom,t=x.split(' : ',1); p=s.pid(f'dialogue-r{n+1}',t); p['personnage']=nom; R.append(p)
        s.dial={'id':s.p+'-dialogue','titre':titre.replace("'","’"),'contexte':ctx.replace("'","’"),'repliques':R,'questions':s.quest('dialogue',q),**s.rel()}
    def texte(s,titre,l,q):
        s.txt={'id':s.p+'-texte','titre':titre.replace("'","’"),'phrases':[s.pid(f'texte-p-{n+1}',x) for n,x in enumerate(l)],'questions':s.quest('texte',q),**s.rel()}
    def situation(s,titre,mission,nom,noeuds):
        R=[]
        for i,rep,ch,fin in noeuds:
            R.append({'id':i,'personnage':nom,'replique':s.ph(rep),'choix':[{'phrase':s.ph(a),'suivant':b} for a,b in ch],'fin':fin and {'type':fin[0],'explication':fin[1].replace("'","’")}})
        s.sit={'id':s.p+'-situation','titre':titre.replace("'","’"),'mission':mission.replace("'","’"),'depart':noeuds[0][0],'noeuds':R,**s.rel()}
    def unite(s,persos,titre,texte):
        s.uni={'id':s.uid,'personnages':[{'nom':a,'role':b.replace("'","’")} for a,b in persos],'note_culturelle':{'id':s.p+'-culture','titre':titre.replace("'","’"),'texte':texte.replace("'","’"),**s.rel()}}
    def ec(s,rang,txt):
        n=len(s.ecoute)+1
        p=s.pid(f'ecoute-{n}',txt,f'{s.p}/ecoute-{n}.mp3','doda-audio',f'train {rang}'); s.ecoute.append(p)
    def ecrire(s):
        for e in dict.fromkeys(s.err): print(e)
        if any(e.startswith(('INCONNU','INDICE')) for e in s.err): print('non écrit',len(s.err)); return False
        d=C+s.uid
        fichiers=(('unite',s.uni),('mots',s.mots),('verbes',s.verbes),('grammaire',s.gram),('lecons',s.lecons),('dialogue',s.dial),('texte',s.txt),('situation',s.sit),('exercices',s.ex),('ecoute',s.ecoute))
        # Le balisage de rédaction ne doit jamais arriver à l'écran.
        restes=[(f,t) for f,o in fichiers for t in textes(o) if '{' in t or '}' in t]
        for f,t in restes: print('BALISAGE',f,t[:120])
        if restes: return False
        os.makedirs(d,exist_ok=True)
        for f,o in fichiers:
            open(f'{d}/{f}.json','w').write(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
        print('écrit',len(s.mots),len(s.ex),len(s.ecoute)); return True
def textes(o):
    if isinstance(o,str): return [o]
    return [t for x in (o.values() if isinstance(o,dict) else o if isinstance(o,list) else ()) for t in textes(x)]
def conj(pres,part,inf,elision=False,aux='avoir'):
    "pres : 6 formes (je tu il nous vous ils)"
    P={'1s':0,'2sm':1,'2sf':1,'3sm':2,'3sf':2,'1p':3,'2p':4,'3p':5}; S={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    AV=['ai','as','a','avons','avez','ont']; AL=['vais','vas','va','allons','allez','vont']
    def g(t,p,pol):
        i=P[p]; su=S[p]; n=pol=='negatif'
        if t=='present': return f"{su} ne {pres[i]} pas" if n else f"{su} {pres[i]}"
        if t=='passe':
            if aux=='etre':
                pa=part+('e' if p in('2sf','3sf') else 's' if i>2 else ''); e=['suis','es','est','sommes','êtes','sont'][i]
                return f"{su} {'n’' if e[0] in 'eê' else 'ne '}{e} pas {pa}" if n else f"{su} {e} {pa}"
            if n: return (f"{su} n’{AV[i]} pas {part}")
            return f"j’ai {part}" if i==0 else f"{su} {AV[i]} {part}"
        if t=='futur': return f"{su} ne {AL[i]} pas {inf}" if n else f"{su} {AL[i]} {inf}"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{inf}, avec « {su} »"
        return f"{'ne pas ' if n else ''}{inf}, ordre, avec « {su} »"
    return g

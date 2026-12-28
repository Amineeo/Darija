import json,glob,re,os
from collections import defaultdict,Counter
RACINE=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
C=RACINE+'content/unites/'
MOT=re.compile(r"aujourd['’]hui|[^\W_]+(?:-[^\W_]+)*(?:['’](?=[^\W\d_]))?",re.I)
def mots(fr): return [m.group() for m in MOT.finditer(fr)]
def walk(o,f):
    if isinstance(o,dict):
        f(o)
        for v in o.values(): walk(v,f)
    elif isinstance(o,list):
        for v in o: walk(v,f)
def load(skip=()):
    lex=defaultdict(Counter); al=defaultdict(Counter); segn=Counter(); ph=[]
    for d in sorted(glob.glob(C+'*')):
        u=os.path.basename(d)
        if u[:5] in skip: continue
        for f in glob.glob(d+'/*.json'):
            def g(o):
                if 'segments' in o and 'francais' in o:
                    ph.append((u,o)); w=[x.lower() for x in mots(o['francais'])]
                    for s in o['segments']:
                        k=s['latin'].replace(' ','_'); b={x:s.get(x) for x in('arabe','mot_id','nature','parties','glose')}
                        lex[k][json.dumps(b,ensure_ascii=False,sort_keys=True)]+=1; segn[k]+=1
                        for i in s['francais_indices']: al[k][w[i]]+=1
            walk(json.load(open(f)),g)
    return lex,al,segn,ph
STOP=set("le la les l’ de d’ des du un une à au aux en et est a ai as sont c’ ce cet cette ces que qu’ qui il elle on nous vous ils elles je j’ tu me m’ te t’ se s’ ne n’ pas y son sa ses mon ma mes ton ta tes leur leurs notre nos dans pour par sur avec plus très bien être suis es été ça".split())
def norm(w): return w.lower().replace("'","’")
def align(segs,fr,al,segn,gl):
    """segs: clés; gl: gloses. Renvoie listes d'indices."""
    w=[norm(x) for x in mots(fr)]; n=len(w); S=[[0.0]*n for _ in segs]
    for i,k in enumerate(segs):
        g=[norm(x) for x in mots(gl[i] or '')]
        for j,x in enumerate(w):
            p=al[k][x]/segn[k] if segn[k] else 0
            q=0
            if x in g: q=0.5 if x not in STOP else 0.3
            elif x not in STOP and len(x)>4 and any(y[:max(4,len(x)-3)]==x[:max(4,len(x)-3)] for y in g if len(y)>4): q=0.45
            S[i][j]=max(p,q)
    res=[[] for _ in segs]; owner=[None]*n
    # mots pleins d'abord
    for full in(True,False):
        for j,x in enumerate(w):
            if (x in STOP)==full: continue
            best=None
            for i in range(len(segs)):
                if S[i][j]<=0.12: continue
                s=S[i][j]
                if full: s-=0.01*abs(i/len(segs)-j/n)+ (0.3 if any(w[t]==x for t in res[i]) else 0)
                else:
                    d=min([abs(j-t) for t in res[i]] or [n])
                    s-=0.12*min(d,6) + (0.4 if any(w[t]==x for t in res[i]) else 0)
                if best is None or s>best[0]: best=(s,i)
            if best and best[0]>(-0.2 if not full else 0): res[best[1]].append(j); owner[j]=best[1]
    return [sorted(r) for r in res],[w[j] for j in range(n) if owner[j] is None and w[j] not in STOP]

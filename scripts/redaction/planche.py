"""Assemble des captures de parcours : planche.py <dossier> <sortie.png> 390-clair|360-sombre <noms…>"""
import sys,glob,os
from PIL import Image
d,out,mode,*names=sys.argv[1:]
ims=[]
for n in names:
    for suf in (['390-clair','360-sombre'] if mode=='2' else [mode]):
        p=f'{d}/{n}-{suf}.png'
        if not os.path.exists(p): print('absent',p); continue
        i=Image.open(p).convert('RGB'); w=390; i=i.resize((w,int(i.height*w/i.width)))
        ims.append(i.crop((0,0,w,min(i.height,1500))))
W=5; rows=[ims[k:k+W] for k in range(0,len(ims),W)]
H=sum(max(i.height for i in r)+8 for r in rows)
c=Image.new('RGB',(W*398,H),'red'); y=0
for r in rows:
    x=0
    for i in r: c.paste(i,(x,y)); x+=398
    y+=max(i.height for i in r)+8
c.save(out); print(c.size)

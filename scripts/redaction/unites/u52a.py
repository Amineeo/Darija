from comp import *
u=Unite('b1-52-voisinage',('b1-52',)); u.theme='voisinage'
N=u.nom
N('zbel','زبل','zbel','poubelle, ordures','la poubelle, les ordures')
N('mTer9a','مطرقة','mter9a','marteau','le marteau')
N('chnyour','شنيور','chnyour','perceuse','la perceuse')
N('SouniT','صونيط','sounit','sonnette','la sonnette')
N('koulwar','كولوار','koulwar','couloir','le couloir')
N('trouTwar','طروطوار','troutwar','trottoir','le trottoir')
N('s9ef','سقف','s9ef','plafond','le plafond')
N('sTel','سطل','stel','seau','le seau')
N('9adous','قادوس','9adous','tuyau','le tuyau')
N('ttifa9','اتفاق','ttifa9','accord','l’accord')
N('soukkan','سكّان','soukkan','habitants','les habitants')
N('sandik','سانديك','sandik','syndic','le syndic')
N('mdabza','مدابزة','mdabza','bagarre','la bagarre')
N('ghwat','غوات','ghwat','cris','les cris')
u.defs('''
mrebbi ; مربّي ; adjectif ; mrebbi ; - ; bien élevé
mrebbiya ; مربّية ; adjectif ; mrebbi ; mrebbi.مربّي.r+ya.ة.s ; bien élevée
m39oul ; معقول ; adjectif ; m39oul ; - ; raisonnable, juste
m39oula ; معقولة ; adjectif ; m39oul ; m39oul.معقول.r+a.ة.s ; raisonnable, au féminin
mjehhed ; مجهّد ; adjectif ; mjehhed ; - ; fort, bruyant
mjehhda ; مجهّدة ; adjectif ; mjehhed ; mjehhd.مجهّد.r+a.ة.s ; forte, bruyante
fou9ani ; فوقاني ; adjectif ; fou9ani ; - ; d’en haut
lfou9ani ; الفوقاني ; adjectif ; fou9ani ; l.ال.a+fou9ani.فوقاني.r ; d’en haut, du dessus
te7tani ; تحتاني ; adjectif ; fou9ani ; - ; d’en bas
tte7tani ; التحتاني ; adjectif ; fou9ani ; t.ال.a+te7tani.تحتاني.r ; d’en bas, du dessous
fDouli ; فضولي ; adjectif ; fdouli ; - ; curieux, indiscret
fDouliya ; فضولية ; adjectif ; fdouli ; fDouli.فضولي.r+ya.ة.s ; curieuse, indiscrète
masmou7 ; مسموح ; adjectif ; masmou7 ; - ; permis
kaynbe7 ; كينبح ; verbe ; kaynbe7 ; kay.كي.p+nbe7.نبح.r ; il aboie
kay9eTTer ; كيقطّر ; verbe ; kay9ter ; kay.كي.p+9eTTer.قطّر.r ; il goutte
nblaSi ; نبلاصي ; verbe ; nblasi ; n.ن.p+blaSi.بلاصي.r ; me garer
tblaSi ; تبلاصي ; verbe ; nblasi ; t.ت.p+blaSi.بلاصي.r ; te garer
katblaSi ; كتبلاصي ; verbe ; nblasi ; kat.كت.p+blaSi.بلاصي.r ; tu te gares
blaSit ; بلاصيت ; verbe ; nblasi ; blaSi.بلاصي.r+t.ت.s ; je me suis garé
blaSiti ; بلاصيتي ; verbe ; nblasi ; blaSi.بلاصي.r+ti.تي.s ; tu t’es garé
ma_tblaSich ; ما تبلاصيش ; verbe ; nblasi ; - ; ne te gare pas
nSedde3 ; نصدّع ; verbe ; nsedde3 ; n.ن.p+Sedde3.صدّع.r ; déranger, avec « je »
nSedde3ek ; نصدّعك ; verbe ; nsedde3 ; n.ن.p+Sedde3.صدّع.r+ek.ك.o ; te déranger
katSedde3ni ; كتصدّعني ; verbe ; nsedde3 ; kat.كت.p+Sedde3.صدّع.r+ni.ني.o ; tu me déranges
kanSedde3kom ; كنصدّعكم ; verbe ; nsedde3 ; kan.كن.p+Sedde3.صدّع.r+kom.كم.o ; je vous dérange
yemken_lik ; يمكن ليك ; expression ; yemken-lik ; - ; tu peux, tu pourrais
yemken_likoum ; يمكن ليكم ; expression ; yemken-lik ; - ; vous pouvez, vous pourriez
yemken_liya ; يمكن ليا ; expression ; yemken-lik ; - ; je peux, je pourrais
imma ; إمّا ; connecteur ; imma ; - ; soit
kayt3awed ; كيتعاود ; verbe ; kayt3awed ; kay.كي.p+t3awed.تعاود.r ; il se répète
yt3awed ; يتعاود ; verbe ; kayt3awed ; y.ي.p+t3awed.تعاود.r ; se reproduire
ljar_9bel_ddar ; الجار قبل الدار ; expression ; ljar-9bel-ddar ; - ; le voisin avant la maison
ne99eS_men_SSout ; نقّص من الصوت ; expression ; ne99es-men-ssout ; - ; baisse le son
ne99Si_men_SSout ; نقصي من الصوت ; expression ; ne99es-men-ssout ; - ; baisse le son, à une femme
tne99eS_men_SSout ; تنقّص من الصوت ; expression ; ne99es-men-ssout ; - ; baisser le son, avec « tu »
ne99eSt_men_SSout ; نقّصت من الصوت ; expression ; ne99es-men-ssout ; - ; j’ai baissé le son
ma_t3awedch ; ما تعاودش ; verbe ; a1-14-3awed ; - ; ne recommence pas
ma_tb9ach ; ما تبقاش ; verbe ; b1-40-b9a ; - ; arrête de
ma_tb9aych ; ما تبقايش ; verbe ; b1-40-b9a ; - ; arrête de, à une femme
ma_tb9awch ; ما تبقاوش ; verbe ; b1-40-b9a ; - ; arrêtez de
ma_ghadich_n3awed ; ما غاديش نعاود ; verbe ; a1-14-3awed ; - ; je ne recommencerai pas
ma_ghadich_n3awedha ; ما غاديش نعاودها ; verbe ; a1-14-3awed ; - ; je ne le referai pas
ma_ghadich_yt3awed ; ما غاديش يتعاود ; verbe ; kayt3awed ; - ; ça ne se reproduira pas
ma_yt3awedch ; ما يتعاودش ; verbe ; kayt3awed ; - ; que ça ne se reproduise pas
mrebbiyin ; مربّيين ; adjectif ; mrebbi ; mrebbi.مربّي.r+yin.ين.s ; bien élevés
moulat_ddar ; مولات الدار ; expression ; a1-07-moul-ddar ; - ; la propriétaire
tde5el ; تدخل ; verbe ; a2-22-d5el ; t.ت.p+de5el.دخل.r ; entrer, avec « tu »
kay5eddem ; كيخدّم ; verbe ; - ; kay.كي.p+5eddem.خدّم.r ; il fait marcher, il utilise
t5eddem ; تخدّم ; verbe ; - ; t.ت.p+5eddem.خدّم.r ; utiliser, avec « tu »
y3awen ; يعاون ; verbe ; a2-25-3awen ; y.ي.p+3awen.عاون.r ; aider, avec « il »
lfou9 ; الفوق ; nom ; a1-07-fou9 ; l.ال.a+fou9.فوق.r ; le haut, en haut
kelbek ; كلبك ; nom ; a2-34-kelb ; kelb.كلب.r+ek.ك.o ; ton chien
kan3elle9 ; كنعلّق ; verbe ; - ; kan.كن.p+3elle9.علّق.r ; j’accroche
te7tek ; تحتك ; preposition ; a1-07-te7t ; te7t.تحت.P+ek.ك.o ; sous toi
nSle7ou ; نصلحو ; verbe ; a2-21-sle7 ; n.ن.p+Sle7.صلح.r+ou.و.o ; le réparer, avec « je »
ghadi_nSle7ou ; غادي نصلحو ; verbe ; a2-21-sle7 ; - ; je vais le réparer
t7eyyed ; تحيّد ; verbe ; a1-11-7eyyed ; t.ت.p+7eyyed.حيّد.r ; enlever, avec « tu »
n7eyyedha ; نحيّدها ; verbe ; a1-11-7eyyed ; n.ن.p+7eyyed.حيّد.r+ha.ها.o ; l’enlever, avec « je »
thDrou ; تهضرو ; verbe ; a1-01-hder ; t.ت.p+hDr.هضر.r+ou.و.s ; parler, avec « vous »
nhDrou ; نهضرو ; verbe ; a1-01-hder ; n.ن.p+hDr.هضر.r+ou.و.s ; parler, avec « nous »
n3awedha ; نعاودها ; verbe ; a1-14-3awed ; n.ن.p+3awed.عاود.r+ha.ها.o ; le refaire, avec « je »
tl3bou ; تلعبو ; verbe ; a1-15-l3eb ; t.ت.p+l3b.لعب.r+ou.و.s ; jouer, avec « vous »
tghewwti ; تغوّتي ; verbe ; b1-38-kanghewwet ; t.ت.p+ghewwt.غوّت.r+i.ي.s ; crier, avec « tu », à une femme
tghewwet ; تغوّت ; verbe ; b1-38-kanghewwet ; t.ت.p+ghewwet.غوّت.r ; crier, avec « tu »
ghleTti ; غلطتي ; verbe ; b1-42-ghlett ; ghleT.غلط.r+ti.تي.s ; tu t’es trompé
tSedde3ni ; تصدّعني ; verbe ; nsedde3 ; t.ت.p+Sedde3.صدّع.r+ni.ني.o ; me déranger, avec « tu »
blaSi ; بلاصي ; verbe ; nblasi ; - ; gare-toi
ma_kay7ell ; ما كيحلّ ; verbe ; a1-07-7ell ; - ; il ne règle (rien)
ma_katn3esch ; ما كتنعسش ; verbe ; a1-09-n3es ; - ; tu ne dors pas
hhhh ; هههه ; expression ; - ; - ; ha ha ha
ghenni ; غنّي ; verbe ; a1-15-kanghenni ; - ; chante
3imartna ; عمارتنا ; nom ; a1-10-3imara ; 3imart.عمارت.r+na.نا.o ; notre immeuble
jjehd ; الجهد ; nom ; b1-40-jehd ; j.ال.a+jehd.جهد.r ; la force
ljara ; الجارة ; nom ; a1-07-jar ; l.ال.a+jara.جارة.r ; la voisine
lfou9aniya ; الفوقانية ; adjectif ; fou9ani ; l.ال.a+fou9aniya.فوقانية.r ; du dessus, au féminin
7me9 ; حمق ; adjectif ; b1-51-7me9 ; - ; fou
5ems ; خمس ; nombre ; a1-04-5emsa ; - ; cinq
lparking ; الپاركينڭ ; nom ; - ; l.ال.a+parking.پاركينڭ.r ; le parking
fou9i ; فوقي ; preposition ; a1-07-fou9 ; fou9.فوق.P+i.ي.o ; au-dessus de moi
noukta ; نكتة ; nom ; b1-51-noukta ; - ; blague
ya_imma ; يا إمّا ; connecteur ; imma ; - ; soit
Sout ; صوت ; nom ; a1-14-sout ; - ; voix, son
ljar ; الجار ; nom ; a1-07-jar ; l.ال.a+jar.جار.r ; le voisin
ljiran ; الجيران ; nom ; a1-07-jar ; l.ال.a+jiran.جيران.r ; les voisins
jirani ; جيراني ; nom ; a1-07-jar ; jiran.جيران.r+i.ي.o ; mes voisins
jarek ; جارك ; nom ; a1-07-jar ; jar.جار.r+ek.ك.o ; ton voisin
''')
def accord():
    ME={'1s':"me",'2sm':"te",'2sf':"te",'3sm':"se",'3sf':"se",'1p':"nous",'2p':"vous",'3p':"se"}; SU={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    ET={'1s':"me suis",'2sm':"t’es",'2sf':"t’es",'3sm':"s’est",'3sf':"s’est",'1p':"nous sommes",'2p':"vous êtes",'3p':"se sont"}
    VA={'1s':'vais','2sm':'vas','2sf':'vas','3sm':'va','3sf':'va','1p':'allons','2p':'allez','3p':'vont'}
    PR={'1s':'mets','2sm':'mets','2sf':'mets','3sm':'met','3sf':'met','1p':'mettons','2p':'mettez','3p':'mettent'}
    def g(t,p,pol):
        n=pol=='negatif'; part='mis'+('e' if p in('2sf','3sf') else ''); s=SU[p]; k=' d’accord'
        if t=='passe': return f"{s} ne {ET[p]} pas {part}{k}" if n else f"{s} {ET[p]} {part}{k}"
        if t=='present': return f"{s} ne {ME[p]} {PR[p]} pas{k}" if n else f"{s} {ME[p]} {PR[p]}{k}"
        if t=='futur': return f"{s} ne {VA[p]} pas {ME[p]} mettre{k}" if n else f"{s} {VA[p]} {ME[p]} mettre{k}"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{ME[p]} mettre{k}, avec « {s} »"
        return f"{'ne pas ' if n else ''}{ME[p]} mettre{k}, ordre, avec « {s} »"
    return g
u.verbe('tfahem','tfahem','تفاهم',['se mettre d’accord','s’entendre, se comprendre'],('b1-42-excuses',1,0),([('tSale7','tfahem'),('tSal7','tfahm')],[('تصالح','تفاهم')]),accord(),'regulier','sentences.csv:14638','La source donne ntfahmou ; les autres formes suivent le modèle de tSale7. Avec m3a pour la personne, 3la pour le sujet.',[
 "tfahemna m3a ljiran. || Nous nous sommes mis d’accord| avec| les voisins.",
 "wach tfahemti m3ah? || Est-ce que| tu t’es mis d’accord| avec lui ?",
 "salma tfahmat m3a moulat_ddar. || Salma| s’est mise d’accord| avec| la propriétaire.",
 "7na dima kantfahmou. || Nous,|2 nous nous mettons |1toujours |2d’accord.",
 "karim ma_kaytfahemch m3a jarou. || Karim| ne s’entend pas| avec| son voisin.",
 "ghadi_ntfahmou, ma_t5afch. || Nous allons nous mettre d’accord,| ne crains rien.",
 "yallah ntfahmou 3la lwe9t. || Allez,| mettons-nous d’accord| sur| l’heure.",
 "tfahmou, 3afakoum! || Mettez-vous d’accord,| s’il vous plaît !"])
u.verbe('de99','de99','دقّ',['frapper (à la porte)','taper'],('b1-45-argent',1,0),([('chedd','de99')],[('شدّ','دقّ')]),conj(['frappe','frappes','frappe','frappons','frappez','frappent'],'frappé','frapper'),'double','sentences.csv:8374','La source donne kayde99 et nda99 ; les autres formes suivent le modèle de chedd. Avec f : de99 f lbab, « frapper à la porte ».',[
 "de99it f lbab, walakin 7tta_wa7ed ma_jaweb. || J’ai frappé| à| la porte,| mais| personne| n’a répondu.",
 "wach de99iti 3end ljar? || Est-ce que| tu as frappé| chez| le voisin ?",
 "chkoun kayde99 f had lwe9t? || Qui| frappe|2 à |3cette |4heure-ci ?",
 "ljiran kayde99ou f l7iT. || Les voisins| tapent| au| mur.",
 "3lach katde99 b lmTer9a f llil? || Pourquoi| tapes-tu| avec| le marteau| la|5 nuit ?",
 "ghadi_nde99 3endou daba. || Je vais frapper| chez lui| maintenant.",
 "de99 9bel_ma tde5el. || Frappe| avant| d’entrer.",
 "ma_bghitch nde99 f lbab f llil. || Je ne veux pas| frapper| à| la porte| la|5 nuit."])

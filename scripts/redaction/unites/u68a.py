import re
from comp import *
u=Unite('b2-68-societe',('b2-68',)); u.theme='relations'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
N('mousawat','مساواة','mousawat','égalité','l’égalité')
N('dewr','دور','dewr','rôle','le rôle')
N('nti9ad','نتيقاد','nti9ad','critique','la critique')
N('te7addi','تحدّي','te7addi','défi','le défi')
N('2ananiya','أنانية','2ananiya','égoïsme','l’égoïsme')
N('mourahi9','مراهق','mourahi9','adolescent','l’adolescent')
N('soulouk','سلوك','solouk','comportement','le comportement')
N('kawkab','كوكب','kawkab','planète','la planète')
N('3e9liya','عقلية','3e9liya','mentalité','la mentalité')
N('7ou9ou9','حقوق','7ou9ou9','droits','les droits')
N('ktaba','كتابة','ktaba','écriture','l’écriture')
N('Tyab','طياب','tyab','cuisine','la cuisine, le fait de cuisiner')
N('2atar','أتر','2atar','effet','l’effet')
N('Sou3ouba','صعوبة','sou3ouba','difficulté','la difficulté')
N('heDra','هضرة','a2-36-hedra','parole, discussion','la parole, le fait de parler')
N('9raya','قراية','a2-26-9raya','études','les études, la lecture')
u.defs('''
charef ; شارف ; adjectif ; charef ; - ; vieux, âgé
charfa ; شارفة ; adjectif ; charef ; charf.شارف.r+a.ة.s ; vieille, âgée
charfin ; شارفين ; adjectif ; charef ; charf.شارف.r+in.ين.s ; vieux, âgés
dar_l3ajaza ; دار العجزة ; expression ; dar-l3ajaza ; - ; la maison de retraite
f_dar_l3ajaza ; ف دار العجزة ; expression ; dar-l3ajaza ; - ; à la maison de retraite
te7addiyat ; تحدّيات ; nom ; te7addi ; - ; défis
tte7addiyat ; التحدّيات ; nom ; te7addi ; - ; les défis
men_7e99i ; من حقّي ; expression ; men-7e99 ; - ; c’est mon droit
men_7e99ek ; من حقّك ; expression ; men-7e99 ; - ; c’est ton droit
men_7e99ha ; من حقّها ; expression ; men-7e99 ; - ; c’est son droit, à elle
men_7e99na ; من حقّنا ; expression ; men-7e99 ; - ; c’est notre droit
3amal_tatawou3i ; عمل تطوّعي ; expression ; 3amal-tatawou3i ; - ; bénévolat
l3amal_ttatawou3i ; العمل التطوّعي ; expression ; 3amal-tatawou3i ; - ; le bénévolat
ferd ; فرد ; nom ; ferd ; - ; membre, individu
2afrad ; أفراد ; nom ; ferd ; - ; membres
2ijabi ; إيجابي ; adjectif ; 2ijabi ; - ; positif
2ijabiya ; إيجابية ; adjectif ; 2ijabi ; - ; positive
silbiyat ; سلبيات ; nom ; silbiyat ; - ; mauvais côtés
ssilbiyat ; السلبيات ; nom ; silbiyat ; - ; les mauvais côtés
Tyabek ; طيابك ; nom ; tyab ; Tyab.طياب.r+ek.ك.o ; ta cuisine
3e9liytek ; عقليتك ; nom ; 3e9liya ; 3e9liyt.عقليت.r+ek.ك.o ; ta mentalité
Sou3oubat ; صعوبات ; nom ; sou3ouba ; - ; difficultés
yassin ; ياسين ; nom ; - ; - ; Yassine
5adija ; خديجة ; nom ; - ; - ; Khadija
l7sen ; الحسن ; nom ; - ; - ; Lahcen
rayan ; ريان ; nom ; - ; - ; Rayan
nnsa ; النسا ; nom ; a1-02-mra ; n.ال.a+nsa.نسا.r ; les femmes
mma3en ; المّاعن ; nom ; - ; - ; la vaisselle
lmma3en ; المّاعن ; nom ; - ; - ; la vaisselle
f_l9ahwa ; ف القهوة ; expression ; - ; - ; au café
lbared ; البارد ; adjectif ; - ; - ; froid
bikri ; بكري ; adverbe ; - ; - ; tôt ; avant
lbnat ; البنات ; nom ; a1-02-bent ; l.ال.a+bnat.بنات.r ; les filles
bou7dhoum ; بوحدهم ; adverbe ; a2-18-bou7di ; bou7d.بوحد.r+houm.هم.o ; tout seuls
weld_5ti ; ولد ختي ; expression ; - ; - ; mon neveu
waldina ; والدينا ; nom ; - ; waldi.والدي.r+na.نا.o ; nos parents
netferrej ; نتفرّج ; verbe ; - ; n.ن.p+tferrej.تفرّج.r ; que je regarde
ngheslou ; نغسلو ; verbe ; - ; n.ن.p+ghesl.غسل.r+ou.و.s ; que nous lavions
tghesli ; تغسلي ; verbe ; - ; t.ت.p+ghesl.غسل.r+i.ي.s ; que tu laves, au féminin
gheslou ; غسلو ; verbe ; - ; ghesl.غسل.r+ou.و.s ; lavez
kayghesl ; كيغسل ; verbe ; - ; kay.كي.p+ghesl.غسل.r ; il lave
ttbeddel ; تتبدّل ; verbe ; - ; t.ت.p+tbeddel.تبدّل.r ; changer, avec « elle »
nt3awnou ; نتعاونو ; verbe ; - ; n.ن.p+t3awn.تعاون.r+ou.و.s ; que nous nous entraidions
kaytchekkaw ; كيتشكّاو ; verbe ; - ; kay.كي.p+tchekka.تشكّا.r+w.و.s ; ils se plaignent
ma_kan7emlch ; ما كنحملش ; verbe ; - ; - ; je ne supporte pas
ma_m9boulch ; ما مقبولش ; adjectif ; - ; - ; inacceptable
nde5lou ; ندخلو ; verbe ; a2-22-d5el ; n.ن.p+de5l.دخل.r+ou.و.s ; que nous entrions
n3erfou ; نعرفو ; verbe ; - ; n.ن.p+3erf.عرف.r+ou.و.s ; que nous sachions
l3bou ; لعبو ; verbe ; a1-15-l3eb ; l3b.لعب.r+ou.و.s ; ils ont joué
kayl3bou ; كيلعبو ; verbe ; a1-15-l3eb ; kay.كي.p+l3b.لعب.r+ou.و.s ; ils jouent
kay2etterni ; كيأتّرني ; verbe ; 2etter ; - ; il m’influence
kattchekkaw ; كتتشكّاو ; verbe ; - ; kat.كت.p+tchekka.تشكّا.r+w.و.s ; vous vous plaignez
kan3ellemhoum ; كنعلّمهم ; verbe ; a2-26-t3ellem ; kan.كن.p+3ellem.علّم.r+houm.هم.o ; je leur apprends
kat3ellem ; كتعلّم ; verbe ; a2-26-t3ellem ; kat.كت.p+3ellem.علّم.r ; elle apprend (à quelqu’un)
yste3mlou ; يستعملو ; verbe ; - ; y.ي.p+ste3ml.ستعمل.r+ou.و.s ; qu’ils utilisent
sebt ; سبت ; nom ; a1-06-sebt ; - ; samedi
telt ; تلت ; nombre ; - ; - ; trois
agadir ; أڭادير ; nom ; - ; - ; Agadir
3icha ; عيشة ; nom ; - ; - ; Aïcha
kanada ; كندا ; nom ; - ; - ; Canada
ajiw ; أجيو ; verbe ; - ; - ; venez
ghadi_nghsel ; غادي نغسل ; verbe ; a1-12-kanghsel ; - ; je vais laver
ghadi_yebda ; غادي يبدا ; verbe ; b1-41-bda ; - ; il va commencer
m7tajin ; محتاجين ; adjectif ; - ; - ; nous avons besoin de
7e99ek ; حقّك ; nom ; - ; 7e99.حقّ.r+ek.ك.o ; ton droit
''')
u.verbe('2etter','2etter','أتّر',['influencer, avoir un effet (avec 3la)'],('a1-14-telephone',0,0),([('3eyyeT','2etter'),('3eyyT','2ettr')],[('عيّط','أتّر')]),el(conj(['influence','influences','influence','influençons','influencez','influencent'],'influencé','influencer')),'regulier','sentences.csv:9642','La source donne 2etter, 2ettrou et kay2etterch ; les autres formes suivent le modèle de 3eyyeT. Mot un peu soigné. La personne ou la chose touchée vient après 3la.',[
 "ttilifoun kay2etter 3la nn3as. || Le téléphone|1,2 a un effet sur| le sommeil.",
 "had l5bar ma_kay2etterch 3liya. || Cette| nouvelle| n’a pas d’effet| sur moi.",
 "l7sen 2etter 3lina kamlin. || Lahcen|1,2 nous a influencés| tous.",
 "ttelfaza kat2etter 3la ddrari. || La télévision|1,2 influence| les enfants.",
 "wach kan2etter 3lik? || Est-ce que|1,2 je t’influence ?",
 "l5edma 2ettrat 3la SSe77a dyali. || Le travail|1,2 a eu un effet sur|4 ma |3santé.",
 "had l9arar ghadi_y2etter 3la koulchi. || Cette| décision|2,3 aura un effet sur| tout le monde.",
 "S7abi ma_2ettrouch 3liya. || Mes amis|1,2 ne m’ont pas influencé."])
u.verbe('ttewwer','tTewwer','تطوّر',['évoluer, se développer'],('a2-26-projets',0,0),([('t3ellem','tTewwer'),('t3ellm','tTewwr')],[('تعلّم','تطوّر')]),el(conj(['évolue','évolues','évolue','évoluons','évoluez','évoluent'],'évolué','évoluer')),'regulier','sentences.csv:12325','La source donne tTewwer, tTewwrou et kantTewwer, parfois avec un seul t au passé : Tewwerna. Les autres formes suivent le modèle de t3ellem.',[
 "lmoujtama3 kaytTewwer. || La société| évolue.",
 "lmdina tTewwrat bezzaf. || La ville|2 a beaucoup |1évolué.",
 "l3e9liya kattTewwer bchwiya. || La mentalité| évolue| lentement.",
 "wach tTewwerna, wella la? || Est-ce que| nous avons évolué,| ou| non ?",
 "5aSSna ntTewwrou! || Nous devons| évoluer !",
 "tTewwerti bezzaf had l3am! ||0,1 Tu as beaucoup évolué| cette| année !",
 "ttiknouloujya tTewwrat dghya. || La technologie| a évolué| vite.",
 "hadchi ghadi_ytTewwer. || Ça| va évoluer."])

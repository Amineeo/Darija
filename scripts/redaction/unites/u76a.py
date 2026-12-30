import re
from comp import *
def reflechi(pres):
    ME={'1s':"me",'2sm':"te",'2sf':"te",'3sm':"se",'3sf':"se",'1p':"nous",'2p':"vous",'3p':"se"}; SU={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    ET={'1s':"me suis",'2sm':"t’es",'2sf':"t’es",'3sm':"s’est",'3sf':"s’est",'1p':"nous sommes",'2p':"vous êtes",'3p':"se sont"}; FIN={'2sf':'e','3sf':'e','1p':'s','2p':'s','3p':'s'}
    VA={'1s':'vais','2sm':'vas','2sf':'vas','3sm':'va','3sf':'va','1p':'allons','2p':'allez','3p':'vont'}; base=conj(pres,'','')
    def g(t,p,pol):
        n=pol=='negatif'; part='séparé'+FIN.get(p,''); s=SU[p]
        if t=='passe':
            e=ET[p]
            if not n: return f"{s} {e} {part}"
            return f"{s} ne {e} pas {part}"
        if t=='present': return (f"{s} ne {ME[p]} {pres[0].split()[1] if p in('1s','3sm','3sf') else base('present',p,'affirmatif').split()[-1]} pas") if n else base('present',p,'affirmatif')
        if t=='futur': return f"{s} ne {VA[p]} pas {ME[p]} séparer" if n else f"{s} {VA[p]} {ME[p]} séparer"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{ME[p]} séparer, avec « {s} »"
        return f"{'ne pas ' if n else ''}{ME[p]} séparer, ordre, avec « {s} »"
    return g
u=Unite('b2-76-histoire-familiale',('b2-76',)); u.theme='famille'
N=u.nom
u.defs('''
ma_ttferr9ouch ; ما تتفرّقوش ; verbe ; tferre9 ; - ; ne vous séparez pas
nsibti ; نسيبتي ; nom ; nsib ; - ; ma belle-mère
tzadit ; تزاديت ; verbe ; a2-33-tzadit ; - ; je suis né, je suis née
wer9a ; ورقة ; nom ; a1-16-wer9a ; - ; une feuille
b9a ; بقا ; verbe ; a2-18-b9it ; - ; il est resté
jeddatek ; جداتك ; nom ; a1-02-jeddi ; - ; ta grand-mère
ssiyda ; السيدة ; nom ; - ; - ; la dame
nsibtek ; نسيبتك ; nom ; nsib ; - ; ta belle-mère
tjawezti ; تجاوزتي ; verbe ; - ; tjawez.تجاوز.r+ti.تي.s ; tu as dépassé
5iT ; خيط ; nom ; b1-56-5it ; - ; un fil
yserre7 ; يسرّح ; verbe ; - ; y.ي.a+serre7.سرّح.r ; déboucher
l9wades ; القوادس ; nom ; b1-52-9adous ; - ; les tuyaux
annahou ; أنّه ; connecteur ; - ; - ; que
mas2ala ; مسألة ; nom ; - ; - ; une question, une affaire
me7taja ; محتاجة ; adjectif ; a2-33-kan7taj ; - ; qui a besoin, au féminin
y3tani ; يعتني ; verbe ; - ; y.ي.a+3tani.عتني.r ; prendre soin
chchrik ; الشريك ; nom ; b2-66-chrik ; - ; le partenaire
ne7tajou ; نحتاجو ; verbe ; a2-33-kan7taj ; ne7taj.نحتاج.r+ou.و.s ; avoir besoin, avec « nous »
nser9ou ; نسرقو ; verbe ; - ; nser9.نسرق.r+ou.و.s ; voler, avec « nous »
ma_kay3erfouch ; ما كيعرفوش ; verbe ; - ; - ; ils ne savent pas
yla7Dou ; يلاحظو ; verbe ; - ; yla7D.يلاحظ.r+ou.و.s ; remarquer, avec « ils »
ma_ghadich ; ما غاديش ; verbe ; - ; - ; ne va pas
ngadd ; نقادّ ; verbe ; b1-57-9add ; - ; arranger, avec « je »
zzaja ; الزاجة ; nom ; b1-57-zaj ; - ; la vitre, le verre
tSabt ; تصابت ; verbe ; - ; tSab.تصاب.r+t.ت.s ; j’ai été touché
lfaranSi ; الفرنسي ; adjectif ; - ; - ; français
ytmelmlou ; يتململو ; verbe ; - ; ytmelml.يتململ.r+ou.و.s ; gigoter, avec « ils »
kayb9aw ; كيبقاو ; verbe ; - ; kayb9a.كيبقا.r+w.و.s ; ils restent, ils n’arrêtent pas
7fidi ; حفيدي ; nom ; 7fid ; 7fid.حفيد.r+i.ي.o ; mon petit-fils
7fid ; حفيد ; nom ; 7fid ; - ; un petit-fils
7fadi ; حفادي ; nom ; 7fid ; 7fad.حفاد.r+i.ي.o ; mes petits-enfants
7fidek ; حفيدك ; nom ; 7fid ; 7fid.حفيد.r+ek.ك.o ; ton petit-fils
7fidha ; حفيدها ; nom ; 7fid ; 7fid.حفيد.r+ha.ها.o ; son petit-fils, à elle
yatim ; يتيم ; adjectif ; yatim ; - ; orphelin
yatima ; يتيمة ; adjectif ; yatim ; - ; orpheline
2armla ; أرملة ; nom ; 2armla ; - ; une veuve
twam ; توام ; nom ; twam ; - ; des jumeaux
ttwam ; التوام ; nom ; twam ; - ; les jumeaux
9bila ; قبيلة ; nom ; 9bila ; - ; une tribu
l9bila ; القبيلة ; nom ; 9bila ; - ; la tribu
9bayel ; قبايل ; nom ; 9bila ; - ; des tribus
lwert ; الورث ; nom ; wert ; - ; l’héritage
mazouzi ; مازوزي ; nom ; mazouzi ; - ; le petit dernier
lmazouzi ; المازوزي ; nom ; mazouzi ; - ; le petit dernier
lmazouziya ; المازوزية ; nom ; mazouzi ; - ; la petite dernière
3gouzti ; عڭوزتي ; nom ; 3gouza ; 3gouzt.عڭوزت.r+i.ي.o ; ma belle-mère
3gouztou ; عڭوزتو ; nom ; 3gouza ; 3gouzt.عڭوزت.r+ou.و.o ; sa belle-mère, à lui
3gouza ; عڭوزة ; nom ; 3gouza ; - ; une belle-mère
nsibi ; نسيبي ; nom ; nsib ; nsib.نسيب.r+i.ي.o ; mon beau-frère
nsib ; نسيب ; nom ; nsib ; - ; un beau-frère
lousti ; لوستي ; nom ; lousa ; loust.لوست.r+i.ي.o ; ma belle-sœur (la sœur de mon mari)
l2isti9lal ; الإستقلال ; nom ; isti9lal ; - ; l’indépendance
3am_lboun ; عام البون ; expression ; 3am-lboun ; - ; l’année de la grande famine
men_jil_l_jil ; من جيل ل جيل ; expression ; men-jil-l-jil ; - ; de génération en génération
la9ab ; لقب ; nom ; la9ab ; - ; un surnom
lla9ab ; اللقب ; nom ; la9ab ; - ; le surnom
rDa_lwalidin ; رضا الوالدين ; expression ; rda-lwalidin ; - ; la bénédiction des parents
wSiya ; وصية ; nom ; wsiya ; - ; une dernière volonté
lwSiya ; الوصية ; nom ; wsiya ; - ; la dernière volonté
lli_5ella_ma_mat ; اللي خلّا ما مات ; expression ; lli-5ella-ma-mat ; - ; qui laisse un enfant ne meurt pas
chejrat_l3a2ila ; شجرة العائلة ; expression ; chejrat-l3a2ila ; - ; l’arbre généalogique
tSal7ou ; تصالحو ; verbe ; tsal7ou ; - ; ils se sont réconciliés
tSal7at ; تصالحات ; verbe ; tsal7ou ; - ; elle s’est réconciliée
trebbit ; تربّيت ; verbe ; trebbit ; - ; j’ai été élevé, j’ai grandi
trebba ; تربّا ; verbe ; trebbit ; - ; il a été élevé, il a grandi
trebbat ; تربّات ; verbe ; trebbit ; - ; elle a été élevée, elle a grandi
3eskri ; عسكري ; nom ; 3eskri ; - ; un soldat
l3eskri ; العسكري ; nom ; 3eskri ; - ; le soldat
zahra ; زهرة ; nom ; - ; - ; Zahra
warzazat ; ورزازات ; nom ; - ; - ; Ouarzazate
agadir ; أڭادير ; nom ; - ; - ; Agadir
feTna ; فطنة ; nom ; - ; - ; Fetna
l7sen ; الحسن ; nom ; - ; - ; Lahcen
jjmel ; الجمل ; nom ; a2-20-jmel ; - ; le chameau
jmel ; جمل ; nom ; a2-20-jmel ; - ; un chameau
yersem ; يرسم ; verbe ; - ; - ; dessiner, avec « il »
7iT ; حيط ; nom ; - ; - ; un mur
3mami ; عمامي ; nom ; a1-02-3emmi ; 3mam.عمام.r+i.ي.o ; mes oncles
t5aSmou ; تخاصمو ; verbe ; - ; - ; ils se sont disputés
n7eTT ; نحطّ ; verbe ; a2-24-7ett ; - ; mettre, avec « je »
n7eTTou ; نحطّو ; verbe ; a2-24-7ett ; n7eTT.نحطّ.r+ou.و.o ; le mettre, avec « je »
llah_yr7emha ; الله يرحمها ; expression ; b1-37-llah-yre7mou ; - ; que Dieu ait son âme
S3iba ; صعيبة ; adjectif ; a2-26-s3ib ; - ; difficile
5emsin ; خمسين ; nombre ; - ; - ; cinquante
lweST ; الوسط ; nom ; a2-22-west ; - ; le milieu
bah ; باه ; nom ; a1-02-baba ; ba.با.r+h.ه.o ; son père
ytzad ; يتزاد ; verbe ; - ; - ; naître, avec « il »
tzad ; تزاد ; verbe ; - ; - ; il est né
tzadit ; تزاديت ; verbe ; a2-33-tzadit ; - ; je suis né
tzadet ; تزادت ; verbe ; - ; - ; elle est née
5altou ; خالتو ; nom ; a1-02-5ali ; 5alt.خالت.r+ou.و.o ; sa tante
5ouh ; خوه ; nom ; a1-02-5ouya ; 5ou.خو.r+h.ه.o ; son frère
5ou ; خو ; nom ; a1-02-5ouya ; - ; le frère de
5t ; خت ; nom ; a1-02-5ti ; - ; la sœur de
bent ; بنت ; nom ; a1-02-bent ; - ; la fille de
weld ; ولد ; nom ; a1-02-weld ; - ; le fils de
mrat ; مرات ; nom ; a1-02-mra ; - ; la femme de
jedd ; جدّ ; nom ; a1-02-jeddi ; - ; le grand-père de
3antar ; عنتر ; nom ; - ; - ; Antar
weldna ; ولدنا ; nom ; a1-02-weld ; weld.ولد.r+na.نا.o ; notre fils
katsemmih ; كتسمّيه ; verbe ; semma ; - ; tu l’appelles
semmatni ; سمّاتني ; verbe ; semma ; semmat.سمّات.r+ni.ني.o ; elle m’a appelée
semmitiha ; سمّيتيها ; verbe ; semma ; - ; tu l’as nommée
semminah ; سمّيناه ; verbe ; semma ; semmina.سمّينا.r+h.ه.o ; nous l’avons surnommé
kaTTeyyeb ; كاتّيّب ; verbe ; a1-08-tiyyeb ; - ; elle cuisine
kaddouz ; كادّوز ; verbe ; a2-22-daz ; - ; elle passe
jeddek ; جدّك ; nom ; a1-02-jeddi ; jedd.جدّ.r+ek.ك.o ; ton grand-père
ma_gal ; ما ڭال ; verbe ; b1-38-gal ; - ; il n’a (rien) dit
ma_gelt ; ما ڭلت ; verbe ; b1-38-gal ; - ; je n’ai (rien) dit
kebbat ; كبّات ; verbe ; - ; - ; elle a versé, servi
tes3in ; تسعين ; nombre ; - ; - ; quatre-vingt-dix
tes3 ; تسع ; nombre ; - ; - ; neuf (devant un nom)
3a2ila ; عائلة ; nom ; a1-02-3a2ila ; - ; une famille
twled ; تولد ; verbe ; - ; - ; il est né
twledna ; تولدنا ; verbe ; - ; - ; nous sommes nés
7fadek ; حفادك ; nom ; 7fid ; 7fad.حفاد.r+ek.ك.o ; tes petits-enfants
tta ; تا ; adverbe ; - ; - ; aussi (dit vite)
7fad ; حفاد ; nom ; 7fid ; - ; des petits-enfants
l2a7fad ; الأحفاد ; nom ; 7fid ; - ; les petits-enfants
2armal ; أرمل ; nom ; 2armla ; - ; un veuf
tweffat ; توفّات ; verbe ; - ; - ; elle est décédée
katchbehi ; كتشبهي ; verbe ; b1-58-chbeh ; - ; tu ressembles, à une femme
7asna ; حسنا ; nom ; - ; - ; Hasna
mmet ; مّت ; nom ; - ; - ; la mère de
5watat ; خواتات ; nom ; a1-02-5ti ; - ; des sœurs
moura ; مورا ; preposition ; - ; - ; après
l3alamiya ; العالمية ; adjectif ; - ; - ; mondiale
ghadi_njerreb ; غادي نجرّب ; verbe ; a1-11-jerreb ; - ; je vais essayer
ntfekker ; نتفكّر ; verbe ; - ; - ; me souvenir, avec « je »
TToufoula ; الطفولة ; nom ; - ; - ; l’enfance
wlad ; ولاد ; nom ; a1-02-weld ; - ; les enfants de
''')
u.verbe('semma','semma','سمّى',['nommer, donner un nom ou un surnom à'],('a2-36-bilan',1,0),([('well','semm')],[('ولّ','سمّ')]),conj(['nomme','nommes','nomme','nommons','nommez','nomment'],'nommé','nommer'),'defectueux','sentences.csv:5281','La source donne nsemmiwha ; les autres formes suivent le modèle de wella.',[
 "semmina weldna 3la jeddou. || Nous avons nommé| notre fils| comme| son grand-père.",
 "chnou ghadi_tsemmiw lbent? || Comment| allez-vous appeler| la petite ?",
 "jeddi semma koul jmel b smiya. || Mon grand-père| a donné un nom à| chaque| chameau.".replace("koul jmel b smiya","jjmel « 3antar »").replace("| a donné un nom à| chaque| chameau","| a appelé| le chameau| « Antar »"),
 "ba9i ma_semminach lweld. || Nous n’avons pas encore donné de nom| au garçon| -.".replace("|| Nous n’avons pas encore donné de nom| au garçon| -","||0,1 Nous n’avons pas encore nommé|2 le garçon"),
 "3lach katsemmih jmel? || Pourquoi| l’appelles-tu| « chameau » ?",
 "hna kansemmiw lmazouzi « l3ziz ». || Ici,| nous appelons| le petit dernier| « le chéri ».",
 "jedda semmatni zahra. || Grand-mère| m’a appelée| Zahra.",
 "wach semmitiha 3la jeddatek? || Est-ce que| tu l’as nommée| comme| ta grand-mère ?"])
u.verbe('tferre9','tferre9','تفرّق',['se disperser, se séparer'],('a2-26-projets',0,0),([('3ellem','ferre9'),('3ellm','ferr9')],[('علّم','فرّق')]),reflechi(['me sépare','te sépares','se sépare','nous séparons','vous séparez','se séparent']),'regulier',None,'Formes d’après le modèle de t3ellem.',[
 "l3a2ila tferr9at f 3am_lboun. || La famille| s’est dispersée| pendant| l’année de la famine.",
 "tferre9na, w koul_wa7ed mcha l mdina. || Nous nous sommes séparés,| et| chacun| est parti| dans| une ville.",
 "l5out ma_tferr9ouch. || Les frères| ne se sont pas séparés.",
 "melli mat jeddi, lwlad tferr9ou. || Quand| est mort| mon grand-père,| les enfants| se sont dispersés.".replace("| est mort| mon grand-père","|2 mon grand-père|1 est mort"),
 "3lach tferre9tou? || Pourquoi| vous êtes-vous séparés ?",
 "ma_bghinach ntferr9ou. || Nous ne voulons pas| nous séparer.",
 "nnas kaytferr9ou men_be3d{après#preposition} l3ers. || Les gens| se dispersent| après| la noce.",
 "tferre9t m3a 5ouya f lma7eTTa. || Je me suis séparé| de| mon frère| à| la gare."])

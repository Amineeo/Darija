from comp import *
u=Unite('b1-57-panne',('b1-57',)); u.theme='panne'
N=u.nom
N('mouTour','موطور','moutour','moteur, moto','la moto')
N('lSa9','لصاق','lsa9','colle','la colle')
N('9iTa3','قطع','9ita3','pièces','les pièces')
N('2iSla7','إصلاح','2isla7','réparation','la réparation')
N('3oudr','عذر','3oudr','excuse','l’excuse')
N('mou3jiza','معجزة','mou3jiza','miracle','le miracle')
N('bouTa','بوطة','bouta','bouteille de gaz','la bouteille de gaz')
N('ridou','ريدو','ridou','rideau','le rideau')
N('plastik','پلاستيك','plastik','plastique','le plastique')
N('Sendou9','صندوق','sendou9','caisse, boîte','la caisse')
N('tournouvis','تورنوڤيس','tournouvis','tournevis','le tournevis')
N('mesmar','مسمار','mesmar','clou','le clou')
N('zaj','زاج','zaj','verre','le verre')
u.defs('''
7mida ; حميدة ; nom ; - ; - ; Hmida
ttilifounat ; التيليفونات ; nom ; a1-14-tilifoun ; t.ال.a+tilifoun.تيليفون.r+at.ات.s ; les téléphones
llamba ; اللامبا ; nom ; b1-56-lamba ; l.ال.a+lamba.لامبا.r ; la lampe
Tfat ; طفات ; verbe ; b1-56-tfa ; Tf.طف.r+at.ات.s ; elle s’est éteinte
ghadi_ytherres ; غادي يتهرّس ; verbe ; a2-35-therres ; - ; il va se casser
m3ewwja ; معوّجة ; adjectif ; m3ewwej ; m3ewwj.معوّج.r+a.ة.s ; tordue
t7errek ; تحرّك ; verbe ; t7errek ; - ; il a bougé
kayt7errek ; كيتحرّك ; verbe ; t7errek ; kay.كي.p+t7errek.تحرّك.r ; il bouge
yt7errek ; يتحرّك ; verbe ; t7errek ; y.ي.p+t7errek.تحرّك.r ; bouger, avec « il »
nt7errkou ; نتحرّكو ; verbe ; t7errek ; n.ن.p+t7errk.تحرّك.r+ou.و.s ; nous bouger
7re9t ; حرقت ; verbe ; 7re9 ; 7re9.حرق.r+t.ت.s ; j’ai brûlé
7re9ti ; حرقتي ; verbe ; 7re9 ; 7re9.حرق.r+ti.تي.s ; tu as brûlé
ghadi_t7er9i ; غادي تحرقي ; verbe ; 7re9 ; - ; tu vas brûler, à une femme
Dreb ; ضرب ; verbe ; dreb ; - ; il a frappé, il a cogné
Drebha ; ضربها ; verbe ; dreb ; Dreb.ضرب.r+ha.ها.o ; il l’a frappée
Derbou ; ضربو ; verbe ; dreb ; Derb.ضرب.r+ou.و.o ; frappe-le
ma_tDerbich ; ما تضربيش ; verbe ; dreb ; - ; ne frappe pas, à une femme
Dreba ; ضربة ; nom ; dreb ; Dreb.ضرب.r+a.ة.s ; un coup
tTleb ; تطلب ; verbe ; a2-17-tleb ; t.ت.p+Tleb.طلب.r ; commander, avec « tu »
lghiyar ; الغيار ; nom ; - ; l.ال.a+ghiyar.غيار.r ; le rechange
9add ; قادّ ; verbe ; 9add ; - ; il a arrangé
kay9add ; كيقادّ ; verbe ; 9add ; kay.كي.p+9add.قادّ.r ; il arrange
y9addou ; يقادّو ; verbe ; 9add ; y.ي.p+9add.قادّ.r+ou.و.o ; l’arranger, avec « il »
n9addouh ; نقادّوه ; verbe ; 9add ; n.ن.p+9add.قادّ.r+ou.و.s+h.ه.o ; l’arranger, avec « nous »
9additi ; قادّيتي ; verbe ; 9add ; 9addi.قادّي.r+ti.تي.s ; tu as arrangé
t9add ; تقادّ ; verbe ; 9add ; - ; être arrangé
ma_kaychedch ; ما كيشدّش ; verbe ; b1-45-chedd ; - ; il ne tient pas
ychedd ; يشدّ ; verbe ; b1-45-chedd ; y.ي.p+chedd.شدّ.r ; tenir, avec « il »
Seb3i ; صبعي ; nom ; a1-09-sbe3 ; Seb3.صبع.r+i.ي.o ; mon doigt
Seb3ou ; صبعو ; nom ; a1-09-sbe3 ; Seb3.صبع.r+ou.و.o ; son doigt
lSe9 ; لصق ; verbe ; lse9 ; - ; il a collé, il est resté collé
tleSS9ou ; تلصّقو ; verbe ; lse9 ; tleSS9.تلصّق.r+ou.و.s ; ils sont collés
redd_balek ; ردّ بالك ; expression ; a2-23-redd-lbal ; - ; fais attention
reddi_balek ; ردّي بالك ; expression ; a2-23-redd-lbal ; - ; fais attention, à une femme
ma_ghliDch ; ما غليضش ; adjectif ; ghlid ; - ; il n’est pas épais
ma_ghlaDch ; ما غلاضش ; adjectif ; ghlid ; - ; ils ne sont pas épais
hezz ; هزّ ; verbe ; hezz ; - ; soulève, prends
yhezz ; يهزّ ; verbe ; hezz ; y.ي.p+hezz.هزّ.r ; porter, avec « il »
nhezzouha ; نهزّوها ; verbe ; hezz ; n.ن.p+hezz.هزّ.r+ou.و.s+ha.ها.o ; la porter, avec « nous »
jre7t ; جرحت ; verbe ; jre7 ; jre7.جرح.r+t.ت.s ; j’ai blessé, j’ai coupé
jre7ni ; جرحني ; verbe ; jre7 ; jre7.جرح.r+ni.ني.o ; il m’a blessé, il m’a coupé
jre7tha ; جرحتها ; verbe ; jre7 ; jre7.جرح.r+t.ت.s+ha.ها.o ; je l’ai blessée, je l’ai coupée
nTeyybou ; نطيّبو ; verbe ; - ; n.ن.p+Teyyb.طيّب.r+ou.و.s ; cuisiner, avec « nous »
serbi ; سربي ; verbe ; serbi ; - ; dépêche-toi
nserbiw ; نسربيو ; verbe ; serbi ; n.ن.p+serbi.سربي.r+w.و.s ; nous dépêcher
tSaweb ; تصاوب ; verbe ; tsaweb ; - ; il a été réparé
tSawbat ; تصاوبات ; verbe ; tsaweb ; tSawb.تصاوب.r+at.ات.s ; elle a été réparée
tSaybat ; تصايبات ; verbe ; tsaweb ; tSayb.تصايب.r+at.ات.s ; elle a été réparée
tSayeb ; تصايب ; verbe ; a2-35-nsaweb ; t.ت.p+Sayeb.صايب.r ; réparer, avec « tu »
Saybt ; صايبت ; verbe ; a2-35-nsaweb ; Sayb.صايب.r+t.ت.s ; j’ai réparé
mriggel ; مريڭل ; adjectif ; mriggel ; - ; nickel, bien réglé
mrigla ; مريڭلة ; adjectif ; mriggel ; mrigl.مريڭل.r+a.ة.s ; nickel, au féminin
dimari ; ديماري ; verbe ; dimari ; - ; démarre
ydimari ; يديماري ; verbe ; dimari ; y.ي.p+dimari.ديماري.r ; démarrer, avec « il »
tdimari ; تديماري ; verbe ; dimari ; t.ت.p+dimari.ديماري.r ; démarrer, avec « elle »
kaydimari ; كيديماري ; verbe ; dimari ; kay.كي.p+dimari.ديماري.r ; il démarre
dimarit ; ديماريت ; verbe ; dimari ; dimari.ديماري.r+t.ت.s ; j’ai démarré
ySle7ou ; يصلحو ; verbe ; b1-57-sle7 ; y.ي.p+Sle7.صلح.r+ou.و.o ; le réparer, avec « il »
ySle7ha ; يصلحها ; verbe ; b1-57-sle7 ; y.ي.p+Sle7.صلح.r+ha.ها.o ; la réparer, avec « il »
nSle7ou ; نصلحو ; verbe ; b1-57-sle7 ; n.ن.p+Sle7.صلح.r+ou.و.o ; le réparer, avec « je »
nSle7ha ; نصلحها ; verbe ; b1-57-sle7 ; n.ن.p+Sle7.صلح.r+ha.ها.o ; la réparer, avec « je »
ghadi_nSle7ou ; غادي نصلحو ; verbe ; b1-57-sle7 ; - ; je vais le réparer
tSle7ou ; تصلحو ; verbe ; b1-57-sle7 ; t.ت.p+Sle7.صلح.r+ou.و.o ; le réparer, avec « tu »
tSle7ha ; تصلحها ; verbe ; b1-57-sle7 ; t.ت.p+Sle7.صلح.r+ha.ها.o ; la réparer, avec « tu »
katSle7ha ; كتصلحها ; verbe ; b1-57-sle7 ; kat.كت.p+Sle7.صلح.r+ha.ها.o ; tu la répares
kaySle7ha ; كيصلحها ; verbe ; b1-57-sle7 ; kay.كي.p+Sle7.صلح.r+ha.ها.o ; il la répare
Sle7ou ; صلحو ; verbe ; b1-57-sle7 ; Sle7.صلح.r+ou.و.o ; répare-le, il l’a réparé
Sle7ha ; صلحها ; verbe ; b1-57-sle7 ; Sle7.صلح.r+ha.ها.o ; répare-la, il l’a réparée
Sle7tha ; صلحتها ; verbe ; b1-57-sle7 ; Sle7.صلح.r+t.ت.s+ha.ها.o ; je l’ai réparée
ytSle7 ; يتصلح ; verbe ; b1-57-sle7 ; y.ي.p+tSle7.تصلح.r ; être réparé
ttSle7 ; تتصلح ; verbe ; b1-57-sle7 ; t.ت.p+tSle7.تصلح.r ; être réparée
kaytSle7 ; كيتصلح ; verbe ; b1-57-sle7 ; kay.كي.p+tSle7.تصلح.r ; il se répare
kattSle7 ; كتتصلح ; verbe ; b1-57-sle7 ; kat.كت.p+tSle7.تصلح.r ; elle est en réparation
tSle7at ; تصلحات ; verbe ; b1-57-sle7 ; tSle7.تصلح.r+at.ات.s ; elle a été réparée
t9addat ; تقادّات ; verbe ; 9add ; t9add.تقادّ.r+at.ات.s ; elle a été arrangée
ddit ; دّيت ; verbe ; - ; ddi.دّي.r+t.ت.s ; j’ai emmené
ghadi_nddiw ; غادي ندّيو ; verbe ; - ; - ; nous allons emmener
ddih ; دّيه ; verbe ; - ; ddi.دّي.r+h.ه.o ; emmène-le
3Tat ; عطات ; verbe ; a2-32-3ta ; 3T.عط.r+at.ات.s ; elle a donné
3Tatou ; عطاتو ; verbe ; a2-32-3ta ; 3T.عط.r+at.ات.s+ou.و.o ; elle l’a donné
lpikala ; البيكالة ; nom ; a1-15-pikala ; l.ال.a+pikala.بيكالة.r ; le vélo
ma_bghawch ; ما بغاوش ; verbe ; a1-03-bgha ; - ; ils ne veulent pas
y5edmou ; يخدمو ; verbe ; a1-12-5dem ; y.ي.p+5edm.خدم.r+ou.و.s ; marcher, avec « ils »
t5edmi ; تخدمي ; verbe ; a1-12-5dem ; t.ت.p+5edm.خدم.r+i.ي.s ; travailler, avec « tu », à une femme
ybeddel ; يبدّل ; verbe ; a2-21-beddel ; y.ي.p+beddel.بدّل.r ; changer, avec « il »
tdour ; تدور ; verbe ; - ; t.ت.p+dour.دور.r ; tourner, avec « elle »
ddrahem ; الدراهم ; nom ; a1-03-derhem ; d.ال.a+drahem.دراهم.r ; les dirhams
5aSShoum ; خاصّهم ; verbe ; a1-16-5assni ; 5aSS.خاصّ.r+houm.هم.o ; il leur faut
yjibou ; يجيبو ; verbe ; a2-35-jib ; y.ي.p+jib.جيب.r+ou.و.s ; apporter, avec « ils »
m7tajah ; محتاجاه ; adjectif ; - ; m7taja.محتاجا.r+h.ه.o ; elle en a besoin
serwalou ; سروالو ; nom ; a1-11-serwal ; serwal.سروال.r+ou.و.o ; son pantalon
ynouD ; ينوض ; verbe ; - ; y.ي.p+nouD.نوض.r ; se lever, avec « il »
naD ; ناض ; verbe ; - ; - ; il s’est levé
sewwelha ; سوّلها ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+ha.ها.o ; il lui a demandé
5ems_mya ; خمس مية ; nombre ; - ; - ; cinq cents
llah_y3Tik_SSe77a ; الله يعطيك الصحّة ; expression ; - ; - ; merci pour ton travail
kaml ; كامل ; adjectif ; a2-21-kamel ; - ; entier, tout
ma_tste3melch ; ما تستعملش ; verbe ; a2-23-sta3mel ; - ; n’utilise pas
be3Diyyathoum ; بعضيّاتهم ; pronom ; - ; be3Diyyat.بعضيّات.r+houm.هم.o ; les uns les autres
2iSla7at ; إصلاحات ; nom ; 2isla7 ; 2iSla7.إصلاح.r+at.ات.s ; des réparations
SSalirat ; الصاليرات ; nom ; a2-28-salir ; S.ال.a+Salir.صالير.r+at.ات.s ; les salaires
kanftareD ; كنفترض ; verbe ; - ; kan.كن.p+ftareD.فترض.r ; je suppose
bechkliTtou ; بشكليطتو ; nom ; - ; bechkliT.بشكليط.r+t.ت.s+ou.و.o ; son vélo
sse77ar ; السحّار ; nom ; - ; s.ال.a+se77ar.سحّار.r ; le magicien
tayban ; تيبان ; verbe ; b1-39-ban ; tay.تي.p+ban.بان.r ; il semble
lmabadi2 ; المبادئ ; nom ; - ; l.ال.a+mabadi2.مبادئ.r ; les principes
ma_3emrou ; ما عمرو ; adverbe ; - ; - ; il n’a jamais
yeddih ; يدّيه ; nom ; a1-09-yedd ; yeddi.يدّي.r+h.ه.o ; ses mains
lyedd ; اليدّ ; nom ; a1-09-yedd ; l.ال.a+yedd.يدّ.r ; la main
l7youTa ; الحيوطا ; nom ; a2-22-7it ; l.ال.a+7youTa.حيوطا.r ; les murs
l3erch ; العرش ; nom ; - ; l.ال.a+3erch.عرش.r ; la branche
9mecht ; قمشت ; verbe ; - ; 9mech.قمش.r+t.ت.s ; j’ai griffé
kay3tamed ; كيعتامد ; verbe ; - ; kay.كي.p+3tamed.عتامد.r ; il repose sur
ssiyyara ; السيّارة ; nom ; - ; s.ال.a+siyyara.سيّارة.r ; la voiture
rkebti ; ركبتي ; nom ; - ; rkebt.ركبت.r+i.ي.o ; mon genou
lou5ra ; الخرى ; adjectif ; a2-17-ou5ra ; - ; l’autre
laSe9 ; لاصق ; adjectif ; b1-57-lse9 ; - ; collé
Toumoubilti ; طوموبيلتي ; nom ; a1-16-tomobil ; Toumoubilt.طوموبيلت.r+i.ي.o ; ma voiture
''')
import re
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.verbe('sle7','Sle7','صلح',['réparer'],('a2-33-administration',1,0),([('dfe3','Sle7'),('def3','Sel7')],[('دفع','صلح')]),conj(['répare','répares','répare','réparons','réparez','réparent'],'réparé','réparer'),'regulier','x-tra/shorts.csv:16911','On entend aussi Selle7, de même sens. « Être réparé » : tSle7, kaytSle7.',[
 "Sle7t lmouTour lbare7. || J’ai réparé| la moto| hier.",
 "wach t9der tSle7 liya had lkoursi? || Est-ce que| tu peux|3 me |2réparer| cette| chaise ?",
 "7mida kaySle7 koulchi! || Hmida| répare| tout !",
 "ma_Sle7nach lbab, mazal mesdoud. || Nous n’avons pas réparé| la porte,|2,3 elle est encore fermée.",
 "nadia Sel7at ttilifoun bou7dha. || Nadia| a réparé| le téléphone| toute seule.",
 "ghadi_nSle7 TTabla ghedda. || Je vais réparer| la table| demain.",
 "Sle7 lbouTouna, 3afak. || Répare| le bouton,| s’il te plaît.",
 "ma_kanSle7ch ttilifounat, sme7_liya. || Je ne répare pas| les téléphones,| désolé."])
u.verbe('jbed','jbed','جبد',['tirer','sortir (de sa poche, d’un sac)'],('a2-33-administration',1,0),([('dfe3','jbed'),('def3','jebd')],[('دفع','جبد')]),conj(['tire','tires','tire','tirons','tirez','tirent'],'tiré','tirer'),'regulier','ongoing/46.csv:536','La source donne jbed, jbdi, njbed et kayjbed ; les autres formes suivent le modèle de dfe3.',[
 "jbed{tire#verbe} lbab 3endek{vers_toi#preposition}, bach yt7ell. || Tire| la porte| vers toi,| pour qu’| elle s’ouvre.",
 "jbedt l5iT, w llamba Tfat. || J’ai tiré| le fil,| et| la lampe| s’est éteinte.",
 "ma_tjbedch bjehd, ghadi_ytherres! || Ne tire pas| fort,| ça va casser !",
 "l7ajja zahra jebdat tournouvis men SSendou9. ||0,1 L7ajja Zahra| a sorti| un tournevis| de| la caisse.",
 "jbedna lmesmar men l7iT. || Nous avons retiré| le clou| du|3 mur.",
 "ghadi_njbed lkarTa dyali. || Je vais sortir|2 ma |1carte.",
 "7mida kayjbed lmouTour b yeddou. || Hmida| tire| la moto| avec| sa main.",
 "jebdi rridou bchwiya, 3afak. || Tire| le rideau| doucement,| s’il te plaît."])

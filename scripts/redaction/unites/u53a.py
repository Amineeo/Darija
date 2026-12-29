import re
from comp import *
u=Unite('b1-53-education',('b1-53',)); u.theme='education'
N=u.nom
N('terbiya','تربية','terbiya','éducation','l’éducation')
N('ta3lim','تعليم','ta3lim','enseignement','l’enseignement')
N('rawD','روض','rawd','maternelle','la maternelle')
N('ibtida2i','ابتدائي','ibtida2i','primaire','le primaire')
N('koulij','كوليج','koulij','collège','le collège')
N('lisi','ليسي','lisi','lycée','le lycée')
N('bak','باك','bak','bac','le bac')
N('msid','مسيد','msid','école coranique','l’école coranique')
N('swaye3','سوايع','swaye3','cours particuliers','les cours particuliers')
N('ferD','فرض','ferd','contrôle','le contrôle')
N('defter','دفتر','defter','cahier','le cahier')
N('9alam','قلم','9alam','crayon','le crayon')
N('misTara','مسطرة','mistara','règle','la règle')
N('gouma','ڭوما','gouma','gomme','la gomme')
N('min7a','منحة','min7a','bourse','la bourse')
N('ja2iza','جائزة','ja2iza','récompense','la récompense')
N('3ou9ouba','عقوبة','3ou9ouba','punition','la punition')
N('moustawa','مستوى','moustawa','niveau','le niveau')
N('ghiyab','غياب','ghiyab','absence','l’absence')
N('kar','كار','kar','car','le car')
N('Tabliya','طابلية','tabliya','blouse','la blouse')
u.defs('''
bouchra ; بشرى ; nom ; - ; - ; Bouchra
ilyas ; إلياس ; nom ; - ; - ; Ilyas
moujtahid ; مجتهد ; adjectif ; moujtahid ; - ; studieux
moujtahida ; مجتهدة ; adjectif ; moujtahid ; moujtahid.مجتهد.r+a.ة.s ; studieuse
moujtahidin ; مجتهدين ; adjectif ; moujtahid ; moujtahid.مجتهد.r+in.ين.s ; studieux, au pluriel
DaSer ; ضاصر ; adjectif ; daser ; - ; insolent, turbulent
DaSra ; ضاصرة ; adjectif ; daser ; DaSr.ضاصر.r+a.ة.s ; insolente, turbulente
ghayeb ; غايب ; adjectif ; ghayeb ; - ; absent
ghayba ; غايبة ; adjectif ; ghayeb ; ghayb.غايب.r+a.ة.s ; absente
ghaybin ; غايبين ; adjectif ; ghayeb ; ghayb.غايب.r+in.ين.s ; absents
9ari ; قاري ; adjectif ; 9ari ; - ; instruit
9arya ; قارية ; adjectif ; 9ari ; 9ari.قاري.r+ya.ة.s ; instruite
n3a9eb ; نعاقب ; verbe ; kan3a9eb ; n.ن.p+3a9eb.عاقب.r ; punir, avec « je »
kan3a9eb ; كنعاقب ; verbe ; kan3a9eb ; kan.كن.p+3a9eb.عاقب.r ; je punis
kay3a9eb ; كيعاقب ; verbe ; kan3a9eb ; kay.كي.p+3a9eb.عاقب.r ; il punit
kat3a9eb ; كتعاقب ; verbe ; kan3a9eb ; kat.كت.p+3a9eb.عاقب.r ; elle punit
ma_kan3a9ebch ; ما كنعاقبش ; verbe ; kan3a9eb ; - ; je ne punis pas
3a9ebtih ; عاقبتيه ; verbe ; kan3a9eb ; 3a9eb.عاقب.r+ti.تي.s+h.ه.o ; tu l’as puni
3a9ebni ; عاقبني ; verbe ; kan3a9eb ; 3a9eb.عاقب.r+ni.ني.o ; il m’a puni
3a9batni ; عاقباتني ; verbe ; kan3a9eb ; 3a9b.عاقب.r+at.ات.s+ni.ني.o ; elle m’a puni
t3a9eb ; تعاقب ; verbe ; kan3a9eb ; t.ت.p+3a9eb.عاقب.r ; punir, avec « tu »
ma_t3a9ebch ; ما تعاقبش ; verbe ; kan3a9eb ; - ; ne punis pas
nstafed ; نستافد ; verbe ; nstafed ; n.ن.p+stafed.ستافد.r ; tirer profit, avec « je »
tstafed ; تستافد ; verbe ; nstafed ; t.ت.p+stafed.ستافد.r ; tirer profit, avec « tu »
ystafed ; يستافد ; verbe ; nstafed ; y.ي.p+stafed.ستافد.r ; tirer profit, avec « il »
stafedt ; ستافدت ; verbe ; nstafed ; stafed.ستافد.r+t.ت.s ; j’ai tiré profit
stafdna ; ستافدنا ; verbe ; nstafed ; stafd.ستافد.r+na.نا.s ; nous avons tiré profit
n7feD ; نحفظ ; verbe ; n7fed ; n.ن.p+7feD.حفظ.r ; apprendre par cœur, avec « je »
t7feD ; تحفظ ; verbe ; n7fed ; t.ت.p+7feD.حفظ.r ; apprendre par cœur, avec « tu »
y7feD ; يحفظ ; verbe ; n7fed ; y.ي.p+7feD.حفظ.r ; apprendre par cœur, avec « il »
kan7feD ; كنحفظ ; verbe ; n7fed ; kan.كن.p+7feD.حفظ.r ; j’apprends par cœur
kay7feD ; كيحفظ ; verbe ; n7fed ; kay.كي.p+7feD.حفظ.r ; il apprend par cœur
kat7feD ; كتحفظ ; verbe ; n7fed ; kat.كت.p+7feD.حفظ.r ; tu apprends par cœur
7feDt ; حفظت ; verbe ; n7fed ; 7feD.حفظ.r+t.ت.s ; j’ai appris par cœur
7feDti ; حفظتي ; verbe ; n7fed ; 7feD.حفظ.r+ti.تي.s ; tu as appris par cœur
ma_7feDtch ; ما حفظتش ; verbe ; n7fed ; - ; je n’ai pas appris par cœur
ma_7feDch ; ما حفظش ; verbe ; n7fed ; - ; il n’a pas appris par cœur
llah_y5elli_lik ; الله يخلّي ليك ; expression ; llah-y5elli-lik ; - ; que Dieu te garde
f_3mri ; ف عمري ; expression ; - ; - ; dans mon âge
f_3mrek ; ف عمرك ; expression ; - ; - ; dans ton âge
f_3mrou ; ف عمرو ; expression ; - ; - ; dans son âge, à lui
f_3mrha ; ف عمرها ; expression ; - ; - ; dans son âge, à elle
sett_snin ; ستّ سنين ; nombre ; - ; - ; six ans
seb3_snin ; سبع سنين ; nombre ; - ; - ; sept ans
tmen_snin ; تمن سنين ; nombre ; - ; - ; huit ans
5elliw ; خلّيو ; verbe ; a1-14-5elli ; 5elli.خلّي.r+w.و.s ; laissez
5ellihoum ; خلّيهم ; verbe ; a1-14-5elli ; 5elli.خلّي.r+houm.هم.o ; laisse-les
5ellitou ; خلّيتو ; verbe ; a1-14-5elli ; 5elli.خلّي.r+t.ت.s+ou.و.o ; je l’ai laissé
5ellitha ; خلّيتها ; verbe ; a1-14-5elli ; 5elli.خلّي.r+t.ت.s+ha.ها.o ; je l’ai laissée
n5ellih ; نخلّيه ; verbe ; a1-14-5elli ; n.ن.p+5elli.خلّي.r+h.ه.o ; le laisser, avec « je »
n5elliha ; نخلّيها ; verbe ; a1-14-5elli ; n.ن.p+5elli.خلّي.r+ha.ها.o ; la laisser, avec « je »
ma_t5ellihch ; ما تخلّيهش ; verbe ; a1-14-5elli ; - ; ne le laisse pas
ma_5ellanich ; ما خلّانيش ; verbe ; a1-14-5elli ; - ; il ne m’a pas laissé
ma_5ellatnich ; ما خلّاتنيش ; verbe ; a1-14-5elli ; - ; elle ne m’a pas laissé
ynje7 ; ينجح ; verbe ; a2-29-nje7 ; y.ي.p+nje7.نجح.r ; réussir, avec « il »
tnje7 ; تنجح ; verbe ; a2-29-nje7 ; t.ت.p+nje7.نجح.r ; réussir, avec « tu »
yfhem ; يفهم ; verbe ; - ; y.ي.p+fhem.فهم.r ; comprendre, avec « il »
yn3es ; ينعس ; verbe ; a1-09-n3es ; y.ي.p+n3es.نعس.r ; dormir, avec « il »
yjaweb ; يجاوب ; verbe ; a1-14-jaweb ; y.ي.p+jaweb.جاوب.r ; répondre, avec « il »
ychre7 ; يشرح ; verbe ; b1-42-chre7 ; y.ي.p+chre7.شرح.r ; expliquer, avec « il »
ma_ynsach ; ما ينساش ; verbe ; a1-16-nsit ; - ; ne pas oublier, avec « il »
ma_nnsach ; ما ننساش ; verbe ; a1-16-nsit ; - ; ne pas oublier, avec « je »
ma_nnsahach ; ما ننساهاش ; verbe ; a1-16-nsit ; - ; ne pas l’oublier, avec « je »
ma_nt3eTTelch ; ما نتعطّلش ; verbe ; a1-16-t3ettelt ; - ; ne pas être en retard, avec « je »
ma_yb9ach ; ما يبقاش ; verbe ; b1-40-b9a ; - ; ne pas rester, avec « il »
3ellmatna ; علّماتنا ; verbe ; 3ellem ; 3ellm.علّم.r+at.ات.s+na.نا.o ; elle nous a appris
n3ellmek ; نعلّمك ; verbe ; 3ellem ; n.ن.p+3ellm.علّم.r+ek.ك.o ; t’apprendre, avec « je »
3ellemni ; علّمني ; verbe ; 3ellem ; 3ellem.علّم.r+ni.ني.o ; apprends-moi
rebbatni ; ربّاتني ; verbe ; rebba ; rebb.ربّ.r+at.ات.s+ni.ني.o ; elle m’a élevé
rebbitih ; ربّيتيه ; verbe ; rebba ; rebbi.ربّي.r+ti.تي.s+h.ه.o ; tu l’as élevé
rsem ; رسم ; verbe ; a2-30-rsem ; - ; il a dessiné
Tabliytek ; طابليتك ; nom ; tabliya ; Tabliyt.طابليت.r+ek.ك.o ; ta blouse
Tabliyti ; طابليتي ; nom ; tabliya ; Tabliyt.طابليت.r+i.ي.o ; ma blouse
3emmi ; عمّي ; nom ; - ; - ; mon oncle, tonton
dkiya ; دكية ; adjectif ; b1-51-dki ; dki.دكي.r+ya.ة.s ; intelligente
lfennan ; الفنّان ; nom ; b1-51-fennan ; l.ال.a+fennan.فنّان.r ; l’artiste
wladna ; ولادنا ; nom ; a1-02-weld ; wlad.ولاد.r+na.نا.o ; nos enfants
wladkoum ; ولادكم ; nom ; a1-02-weld ; wlad.ولاد.r+koum.كم.o ; vos enfants
rebbani ; ربّاني ; verbe ; rebba ; rebba.ربّا.r+ni.ني.o ; il m’a élevé
9niya ; قنية ; nom ; a2-34-9niya ; - ; lapin
3ellmek ; علّمك ; verbe ; 3ellem ; 3ellm.علّم.r+ek.ك.o ; il t’a appris
ghadi_n3ellmek ; غادي نعلّمك ; verbe ; 3ellem ; - ; je vais t’apprendre
3ellmouni ; علّموني ; verbe ; 3ellem ; 3ellm.علّم.r+ou.و.s+ni.ني.o ; ils m’ont appris
t3erreft ; تعرّفت ; verbe ; - ; t3erref.تعرّف.r+t.ت.s ; j’ai fait connaissance
safer ; سافر ; verbe ; a1-16-sfer ; - ; voyage
ykteb ; يكتب ; verbe ; a1-14-kteb ; y.ي.p+kteb.كتب.r ; écrire, avec « il »
nkemmel ; نكمّل ; verbe ; - ; n.ن.p+kemmel.كمّل.r ; continuer, avec « je »
ma_katnfe3ch ; ما كتنفعش ; verbe ; - ; - ; elle ne sert à rien
yle3bou ; يلعبو ; verbe ; a1-15-l3eb ; y.ي.p+le3b.لعب.r+ou.و.s ; jouer, avec « ils »
ma_t5ellihach ; ما تخلّيهاش ; verbe ; a1-14-5elli ; - ; ne la laisse pas
t5ellini ; تخلّيني ; verbe ; a1-14-5elli ; t.ت.p+5elli.خلّي.r+ni.ني.o ; me laisser, avec « tu »
defterek ; دفترك ; nom ; defter ; defter.دفتر.r+ek.ك.o ; ton cahier
defterou ; دفترو ; nom ; defter ; defter.دفتر.r+ou.و.o ; son cahier
ghadi_n3awed ; غادي نعاود ; verbe ; a1-14-3awed ; - ; je vais répéter
yferre7ha ; يفرّحها ; verbe ; a2-32-ferre7ni ; y.ي.p+ferre7.فرّح.r+ha.ها.o ; la rendre contente, avec « il »
yferr7ou ; يفرّحو ; verbe ; a2-32-ferre7ni ; y.ي.p+ferr7.فرّح.r+ou.و.o ; le rendre content, avec « il »
ydir ; يدير ; verbe ; a1-01-dar ; y.ي.p+dir.دير.r ; faire, avec « il »
ma_ys9eTch ; ما يسقطش ; verbe ; a2-29-s9ett ; - ; ne pas échouer, avec « il »
f_3mrna ; ف عمرنا ; expression ; - ; - ; dans notre âge
yne3sou ; ينعسو ; verbe ; a1-09-n3es ; y.ي.p+ne3s.نعس.r+ou.و.s ; dormir, avec « ils »
snin ; سنين ; nom ; - ; - ; ans, années
3am ; عام ; nom ; a2-20-3am-jay ; - ; an, année
kayjme3 ; كيجمع ; verbe ; a2-20-njme3 ; kay.كي.p+jme3.جمع.r ; il range
hani_jit ; هاني جيت ; expression ; a2-36-hani-jay ; - ; me voilà
mou ; مو ; nom ; - ; - ; sa mère, à lui
tchre7i ; تشرحي ; verbe ; b1-42-chre7 ; t.ت.p+chre7.شرح.r+i.ي.s ; expliquer, avec « tu », à une femme
ghadi_n3a9bou ; غادي نعاقبو ; verbe ; kan3a9eb ; - ; je vais le punir
sbab ; سباب ; nom ; a2-35-sbab ; - ; cause
moustawah ; مستواه ; nom ; moustawa ; moustawa.مستوا.r+h.ه.o ; son niveau
ma_yemken_lich ; ما يمكن ليش ; expression ; b1-52-yemken-lik ; - ; je ne peux pas
ma_jach ; ما جاش ; verbe ; a1-05-ja ; - ; il n’est pas venu
n3a9bou ; نعاقبو ; verbe ; kan3a9eb ; n.ن.p+3a9b.عاقب.r+ou.و.o ; le punir, avec « je »
t3awnou ; تعاونو ; verbe ; a2-25-3awen ; t.ت.p+3awn.عاون.r+ou.و.o ; l’aider, avec « elle »
Saf7at ; صفحات ; nom ; a2-29-saf7a ; Saf7.صفح.r+at.ات.s ; pages
ktebha ; كتبها ; verbe ; a1-14-kteb ; kteb.كتب.r+ha.ها.o ; écris-la
ma_tnsahach ; ما تنساهاش ; verbe ; a1-16-nsit ; - ; ne pas l’oublier, avec « tu »
mrebbiya ; مربّية ; adjectif ; b1-52-mrebbi ; mrebbi.مربّي.r+ya.ة.s ; bien élevée
llah_y5elli_likoum ; الله يخلّي ليكم ; expression ; llah-y5elli-lik ; - ; que Dieu vous garde
bentkoum ; بنتكم ; nom ; a1-02-bent ; bent.بنت.r+koum.كم.o ; votre fille
9rib ; قريب ; adverbe ; - ; - ; bientôt
derri ; درّي ; nom ; a2-22-drari ; - ; enfant, garçon
wladek ; ولادك ; nom ; a1-02-weld ; wlad.ولاد.r+ek.ك.o ; tes enfants
bentek ; بنتك ; nom ; a1-02-bent ; bent.بنت.r+ek.ك.o ; ta fille
weldek ; ولدك ; nom ; a1-02-weld ; weld.ولد.r+ek.ك.o ; ton fils
tlamed ; تلامد ; nom ; a2-29-telmid ; - ; élèves
''')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.verbe('rebba','rebba','ربّا',['élever, éduquer (un enfant)'],('a2-36-bilan',1,0),([('well','rebb')],[('ولّ','ربّ')]),el(conj(['élève','élèves','élève','élevons','élevez','élèvent'],'élevé','élever')),'defectueux','ongoing/24.csv:51','La source donne rbba ; les autres formes suivent le modèle de wella.',[
 "jedda rebbatni f l3roubiya. || Ma grand-mère| m’a élevé| à| la campagne.",
 "bouchra rebbat wladha mezyan. || Bouchra| a |3bien |1élevé|2 ses enfants.",
 "machi sahel trebbi jouj drari. || Ce n’est pas| facile| d’élever| deux| enfants.",
 "ana w mrati kanrebbiw wladna b l7tiram. ||2 Ma femme|1 et|0 moi,|3 nous élevons| nos enfants| avec| respect.",
 "kifach rebbitou wladkoum? || Comment| avez-vous élevé| vos enfants ?",
 "ghadi_nrebbi weldi kima rebbani baba. || J’élèverai| mon fils| comme|4 mon père |3m’a élevé.",
 "karim kayrebbi 9niya f lbalkoun. || Karim| élève| un lapin| sur| le balcon.",
 "ma_kanrebbiwch wladna b lghwat. || Nous n’élevons pas| nos enfants| avec| des cris."])
u.verbe('3ellem','3ellem','علّم',['apprendre à quelqu’un, enseigner'],('a1-14-telephone',0,0),([('3eyyeT','3ellem'),('3eyyT','3ellm')],[('عيّط','علّم')]),el(conj(['apprends à quelqu’un','apprends à quelqu’un','apprend à quelqu’un','apprenons à quelqu’un','apprenez à quelqu’un','apprennent à quelqu’un'],'appris à quelqu’un','apprendre à quelqu’un')),'regulier','ongoing/59.csv:643','À ne pas confondre avec t3ellem, « apprendre » pour soi-même. La personne se place juste après : 3ellem weldou.',[
 "3ellemt benti tsoug lpikala. || J’ai appris| à ma fille| à faire| du vélo.",
 "lmou3ellima 3ellmatna nketbou. || La maîtresse| nous a appris| à écrire.",
 "chkoun 3ellmek ddarija? || Qui| t’a appris| la darija ?",
 "hadchi kay3ellem ddrari SSber. || Cela| apprend| aux enfants| la patience.",
 "ghadi_n3ellmek ddarija. || Je vais t’apprendre| la darija.",
 "3ellemni nTiyyeb Tajin, 3afak. || Apprends-moi| à cuisiner| un tajine,| s’il te plaît.",
 "ma_kan3ellemch wladi te5erbi9! || Je n’apprends pas| à mes enfants| des bêtises !",
 "3ellmouni njaweb b l7tiram. || Ils m’ont appris| à répondre| avec| respect."])

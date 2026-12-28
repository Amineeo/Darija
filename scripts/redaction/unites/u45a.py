from comp import *
u=Unite('b1-45-argent',('b1-45',)); u.theme='argent'
N=u.nom
N('kach','كاش','kach','espèces','les espèces')
N('ta5fiD','تخفيض','ta5fid','remise','la remise')
N('Dara2ib','ضرائب','dara2ib','impôts','les impôts')
N('kount','كونت','kount','compte','le compte')
N('din','دين','din','dette','la dette')
N('5elSa','خلصة','5elsa','paie','la paie')
N('t9edya','تقدية','t9edya','courses','les courses')
N('mizaniya','ميزانية','mizaniya','budget','le budget')
N('maSrouf','مصروف','masrouf','argent des dépenses','l’argent des dépenses')
u.defs('''
kafi ; كافي ; adjectif ; kafi ; - ; suffisant
kafya ; كافية ; adjectif ; kafi ; kafy.كافي.r+a.ة.s ; suffisante
kafyin ; كافيين ; adjectif ; kafi ; kafy.كافي.r+in.ين.s ; suffisants
ma_kafich ; ما كافيش ; adjectif ; kafi ; - ; pas suffisant
kayswa ; كيسوى ; verbe ; kayswa ; kay.كي.p+swa.سوى.r ; il coûte, il vaut
katswa ; كتسوى ; verbe ; kayswa ; kat.كت.p+swa.سوى.r ; elle coûte, elle vaut
ma_kayswach ; ما كيسواش ; verbe ; kayswa ; - ; il ne vaut pas
nSerref ; نصرّف ; verbe ; nserref ; n.ن.p+Serref.صرّف.r ; changer (de l’argent), avec « je »
tSerref ; تصرّف ; verbe ; nserref ; t.ت.p+Serref.صرّف.r ; changer (de l’argent), avec « tu »
fa9ir ; فقير ; adjectif ; fa9ir ; - ; pauvre
fa9ira ; فقيرة ; adjectif ; fa9ir ; fa9ir.فقير.r+a.ة.s ; pauvre
lakart_bounkir ; لاكارط بونكير ; expression ; lakart-bounkir ; - ; la carte bancaire
7seb ; حسب ; verbe ; 7seb ; - ; compte
7esbi ; حسبي ; verbe ; 7seb ; 7esb.حسب.r+i.ي.s ; compte
n7seb ; نحسب ; verbe ; 7seb ; n.ن.p+7seb.حسب.r ; compter, avec « je »
n7esbou ; نحسبو ; verbe ; 7seb ; n.ن.p+7esb.حسب.r+ou.و.s ; compter, avec « nous »
7sebt ; حسبت ; verbe ; 7seb ; 7seb.حسب.r+t.ت.s ; j’ai compté
kan7seb ; كنحسب ; verbe ; 7seb ; kan.كن.p+7seb.حسب.r ; je compte
kay7esbou ; كيحسبو ; verbe ; 7seb ; kay.كي.p+7esb.حسب.r+ou.و.s ; ils comptent
dayer ; داير ; adjectif ; dayer ; - ; qui coûte
dayra ; دايرة ; adjectif ; dayer ; dayr.داير.r+a.ة.s ; qui coûte
dayrin ; دايرين ; adjectif ; dayer ; dayr.داير.r+in.ين.s ; qui coûtent
mounasib ; مناسب ; adjectif ; mounasib ; - ; convenable, qui convient
mounasiba ; مناسبة ; adjectif ; mounasib ; mounasib.مناسب.r+a.ة.s ; convenable, qui convient
kanSewwer ; كنصوّر ; verbe ; kansewwer ; kan.كن.p+Sewwer.صوّر.r ; je gagne (de l’argent)
katSewwer ; كتصوّر ; verbe ; kansewwer ; kat.كت.p+Sewwer.صوّر.r ; tu gagnes (de l’argent)
nSewwer ; نصوّر ; verbe ; kansewwer ; n.ن.p+Sewwer.صوّر.r ; gagner (de l’argent), avec « je »
9eT3ou_liya ; قطعو ليا ; expression ; 9et3ou-liya ; - ; on m’a prélevé
9eT3ou_lik ; قطعو ليك ; expression ; 9et3ou-liya ; - ; on t’a prélevé
t9am_3liya ; تقام عليا ; expression ; t9am-3liya ; - ; ça m’a coûté
t9am_3lik ; تقام عليك ; expression ; t9am-3liya ; - ; ça t’a coûté
lakes ; لاكيس ; nom ; lakes ; - ; la caisse
flakes ; فلاكيس ; nom ; lakes ; f.ف.P+lakes.لاكيس.r ; à la caisse
moulat_lakes ; مولات لاكيس ; expression ; lakes ; - ; la caissière
msouldi ; مصولدي ; adjectif ; msouldi ; - ; soldé, en promotion
msouldya ; مصولدية ; adjectif ; msouldi ; msouldy.مصولدي.r+a.ة.s ; soldée, en promotion
9aren ; قارن ; verbe ; 9aren ; - ; compare
n9aren ; نقارن ; verbe ; 9aren ; n.ن.p+9aren.قارن.r ; comparer, avec « je »
kan9aren ; كنقارن ; verbe ; 9aren ; kan.كن.p+9aren.قارن.r ; je compare
t9aren ; تقارن ; verbe ; 9aren ; t.ت.p+9aren.قارن.r ; comparer, avec « tu »
Tale3 ; طالع ; adjectif ; tale3 ; - ; élevé, qui monte
Tal3a ; طالعة ; adjectif ; tale3 ; Tal3.طالع.r+a.ة.s ; élevée, qui monte
n9esmou ; نقسمو ; verbe ; n9esmou ; n.ن.p+9esm.قسم.r+ou.و.s ; partager, avec « nous »
9semna ; قسمنا ; verbe ; n9esmou ; 9sem.قسم.r+na.نا.s ; nous avons partagé
mitayn ; ميتين ; nombre ; mitayn ; - ; deux cents
alf ; ألف ; nombre ; alf ; - ; mille
alfayn ; ألفين ; nombre ; alf ; - ; deux mille
5emsmya ; خمس ميّة ; nombre ; a2-19-mya ; - ; cinq cents
teltmya ; تلت ميّة ; nombre ; a2-19-mya ; - ; trois cents
kanjme3_lflous ; كنجمع الفلوس ; expression ; kanjme3-lflous ; - ; j’économise
katjme3_lflous ; كتجمع الفلوس ; expression ; kanjme3-lflous ; - ; tu économises
njme3_lflous ; نجمع الفلوس ; expression ; kanjme3-lflous ; - ; économiser, avec « je »
njem3ou_lflous ; نجمعو الفلوس ; expression ; kanjme3-lflous ; - ; économiser, avec « nous »
kanjem3ou_lflous ; كنجمعو الفلوس ; expression ; kanjme3-lflous ; - ; nous économisons
kantberre3 ; كنتبرّع ; verbe ; kantberre3 ; kan.كن.p+tberre3.تبرّع.r ; je fais un don
tberre3t ; تبرّعت ; verbe ; kantberre3 ; tberre3.تبرّع.r+t.ت.s ; j’ai fait un don
kaytberre3 ; كيتبرّع ; verbe ; kantberre3 ; kay.كي.p+tberre3.تبرّع.r ; il fait un don
t5elleSt ; تخلّصت ; verbe ; t5ellest ; t5elleS.تخلّص.r+t.ت.s ; j’ai été payé
ma_t5elleStch ; ما تخلّصتش ; verbe ; t5ellest ; - ; je n’ai pas été payé
tt5elleS ; تتخلّص ; verbe ; t5ellest ; t.ت.p+t5elleS.تخلّص.r ; être payé, avec « tu »
ghadi_nt5elleS ; غادي نتخلّص ; verbe ; t5ellest ; - ; je vais être payé
ghadi_tt5elleS ; غادي تتخلّص ; verbe ; t5ellest ; - ; tu vas être payé
nt9edda ; نتقدّى ; verbe ; t9edya ; n.ن.p+t9edda.تقدّى.r ; faire les courses, avec « je »
nt9eddaw ; نتقدّاو ; verbe ; t9edya ; n.ن.p+t9edda.تقدّا.r+w.و.s ; faire les courses, avec « nous »
mizaniyti ; ميزانيتي ; nom ; mizaniya ; mizaniyt.ميزانيت.r+i.ي.o ; mon budget
ba9i_3endi ; باقي عندي ; expression ; b1-37-ba9i ; - ; il me reste
ba9i_3endek ; باقي عندك ; expression ; b1-37-ba9i ; - ; il te reste
ba9i_3endna ; باقي عندنا ; expression ; b1-37-ba9i ; - ; il nous reste
ma_b9ach ; ما بقاش ; verbe ; b1-40-b9a ; - ; il ne reste plus
ma_b9atch ; ما بقاتش ; verbe ; b1-40-b9a ; - ; elle ne reste plus
ma_b9a ; ما بقا ; verbe ; b1-40-b9a ; - ; il ne reste
Serf ; صرف ; nom ; a2-17-serf ; - ; monnaie
Serfek ; صرفك ; nom ; a2-17-serf ; Serf.صرف.r+ek.ك.o ; ta monnaie
ssarout ; الساروت ; nom ; a1-07-sarout ; - ; la clé
5elleSna ; خلّصنا ; verbe ; a2-28-5elles ; 5elleS.خلّص.r+na.نا.s ; nous avons payé
kan5ellSou ; كنخلّصو ; verbe ; a2-28-5elles ; kan.كن.p+5ellS.خلّص.r+ou.و.s ; nous payons
ma_5elleSch ; ما خلّصش ; verbe ; a2-28-5elles ; - ; il n’a pas payé
fte7t ; فتحت ; verbe ; - ; fte7.فتح.r+t.ت.s ; j’ai ouvert
techri ; تشري ; verbe ; a1-04-chra ; te.ت.p+chri.شري.r ; acheter, avec « tu »
7ellina ; حلّينا ; verbe ; a1-07-7ell ; 7elli.حلّي.r+na.نا.s ; nous avons ouvert
reddt ; ردّت ; verbe ; redd ; - ; forme fausse
tfeDDli ; تفضّلي ; verbe ; a1-03-tfeddel ; tfeDDl.تفضّل.r+i.ي.s ; tenez, à une femme
5oud_ra7tek ; خود راحتك ; expression ; a2-25-5oud-ra7tek ; - ; mets-toi à l’aise, prends ton temps
5aSSek ; خاصّك ; verbe ; a1-16-5assni ; 5aSS.خاصّ.r+ek.ك.o ; tu dois, il te faut
ghadi_nreddhoum ; غادي نردّهم ; verbe ; redd ; - ; je vais les rendre
l2atmina ; الأثمنة ; nom ; a1-04-taman ; l.ال.a+2atmina.أثمنة.r ; les prix
ma_b9aw ; ما بقاو ; verbe ; b1-40-b9a ; - ; ils ne restent plus
ma_b9awch ; ما بقاوش ; verbe ; b1-40-b9a ; - ; ils ne restent plus
ma_kafyinch ; ما كافيينش ; adjectif ; kafi ; - ; pas suffisants
n9essmou ; نقسّمو ; verbe ; n9esmou ; n.ن.p+9essm.قسّم.r+ou.و.s ; partager, avec « nous »
reddithoum ; ردّيتهم ; verbe ; redd ; reddi.ردّي.r+t.ت.s+houm.هم.o ; je les ai rendus
flous ; فلوس ; nom ; a1-03-flous ; - ; argent
la ; لا ; adverbe ; - ; - ; non
jme3 ; جمع ; verbe ; kanjme3-lflous ; - ; mets de côté, ramasse
kanjme3 ; كنجمع ; verbe ; kanjme3-lflous ; kan.كن.p+jme3.جمع.r ; j’économise, je ramasse
3Titini ; عطيتيني ; verbe ; a2-32-3ta ; 3Ti.عطي.r+ti.تي.s+ni.ني.o ; tu m’as donné, vous m’avez donné
makina ; ماكينة ; nom ; - ; - ; machine
lmakina ; الماكينة ; nom ; - ; l.ال.a+makina.ماكينة.r ; la machine
kan7ellou ; كنحلّو ; verbe ; a1-07-7ell ; kan.كن.p+7ell.حلّ.r+ou.و.s ; nous ouvrons
kan7ell ; كنحلّ ; verbe ; a1-07-7ell ; kan.كن.p+7ell.حلّ.r ; j’ouvre
ryal ; ريال ; nom ; - ; - ; ryal
reb3mya ; ربع ميّة ; nombre ; a2-19-mya ; - ; quatre cents
3echr_iyam ; عشر يّام ; expression ; - ; - ; dix jours
f_jibi ; ف جيبي ; expression ; a2-35-jib ; - ; dans ma poche
t9am ; تقام ; verbe ; t9am-3liya ; - ; ça a coûté
nketbou ; نكتبو ; verbe ; a2-28-kteb ; n.ن.p+ketb.كتب.r+ou.و.s ; écrire, avec « nous »
kanchrebou ; كنشربو ; verbe ; a1-03-chreb ; kan.كن.p+chreb.شرب.r+ou.و.s ; nous buvons
nchrebou ; نشربو ; verbe ; a1-03-chreb ; n.ن.p+chreb.شرب.r+ou.و.s ; boire, avec « nous »
jaw ; جاو ; verbe ; a1-05-ja ; - ; ils sont venus
yreddou ; يردّو ; verbe ; redd ; y.ي.p+redd.ردّ.r+ou.و.s ; rendre, avec « ils »
ghadi_yreddou ; غادي يردّو ; verbe ; redd ; - ; ils vont rendre
nreddha ; نردّها ; verbe ; redd ; n.ن.p+redd.ردّ.r+ha.ها.o ; la rendre, avec « je »
t5le3 ; تخلع ; verbe ; b1-38-me5lou3 ; - ; il a eu peur, il a sursauté
De7kat ; ضحكات ; verbe ; a2-18-d7ekt ; De7k.ضحك.r+at.ات.s ; elle a ri
f7alou ; ف حالو ; expression ; - ; - ; chez lui, à ses affaires
chi_wa7ed ; شي واحد ; expression ; - ; - ; quelqu’un
tla9a ; تلاقى ; verbe ; a1-06-tla9a ; - ; il a rencontré
3awed_liha ; عاود ليها ; expression ; a2-18-3awed-liya ; - ; il lui a raconté
ghadi_n5elli ; غادي نخلّي ; verbe ; a1-14-5elli ; - ; je vais laisser
walou ; والو ; pronom ; a1-15-walou ; - ; rien
katchreb ; كتشرب ; verbe ; a1-03-chreb ; kat.كت.p+chreb.شرب.r ; elle boit
''')
u.verbe('redd','redd','ردّ',['rendre','remettre'],('a1-07-maison',1,0),([('7ell','redd')],[('حلّ','ردّ')]),conj(['rends','rends','rend','rendons','rendez','rendent'],'rendu','rendre'),'double','sentences.csv:483','La source donne rddit, redd, rddou et nrdd ; les autres formes suivent le modèle de 7ell.',[
 "reddit lflous l karim. || J’ai rendu| l’argent| à| Karim.",
 "ghadi_nredd lik lflous ghedda. || 0Je |1te |0rendrai |2l’argent| demain.",
 "wach redditi lktab? || Est-ce que| tu as rendu| le livre ?",
 "salma reddat Serf mya. || Salma| a rendu| la monnaie| de cent.",
 "karim dima kayredd lflous. || Karim |2rend |1toujours |3l’argent.",
 "ma_reddouch lina lflous. || 0Ils ne |1nous |0ont pas rendu |2l’argent.",
 "5aSSni nredd lktab lyoum. || 0Je dois| rendre| le livre| aujourd’hui.",
 "redd ssarout l moul_ddar! || Rends| la clé| au| propriétaire !"])
u.verbe('chedd','chedd','شدّ',['toucher (de l’argent)','prendre, tenir'],('a1-07-maison',1,0),([('7ell','chedd')],[('حلّ','شدّ')]),conj(['touche','touches','touche','touchons','touchez','touchent'],'touché','toucher'),'double','sentences.csv:7737','La source donne chedd, nchedd, katchedd et tchdd ; les autres formes suivent le modèle de 7ell.',[
 "cheddit SSalir lbare7. || J’ai touché| mon salaire| hier.",
 "ch7al katchedd f chchher? || Combien| touches-tu|2,3 par mois ?",
 "salma ma_cheddatch SSalir dyalha. || Salma| n’a pas touché|3 son |2salaire.",
 "ghadi_ncheddou lflous nhar jjem3a. || Nous allons toucher| l’argent|2,3 vendredi.",
 "karim kaychedd mezyan. || Karim| touche| un bon salaire.",
 "chedd{tiens} had lflous. || Tiens,| prends cet| argent.",
 "melli ncheddou lflous, n5ellSou lkra. || Quand| nous toucherons| l’argent,| nous paierons| le loyer.",
 "mazal ma_cheddinach l5elSa. || 0,1Nous n’avons pas encore touché| la paie."])

from comp import *
u=Unite('b1-54-environnement',('b1-54',)); u.theme='environnement'
N=u.nom
N('bi2a','بيئة','bi2a','environnement','l’environnement')
N('talawwout','تلوّت','talawwout','pollution','la pollution')
N('mouna5','مناخ','mouna5','climat','le climat')
N('mika','ميكا','mika','sac plastique','le sac plastique')
N('plastik','پلاستيك','plastik','plastique','le plastique')
N('berkasa','بركاسة','berkasa','benne','la benne')
N('dou55an','دخّان','dou55an','fumée','la fumée')
N('ma3mel','معمل','ma3mel','usine','l’usine')
N('jfaf','جفاف','jfaf','sécheresse','la sécheresse')
N('fayaDan','فيضان','fayadan','inondation','l’inondation')
N('zelzal','زلزال','zelzal','tremblement de terre','le tremblement de terre')
N('wse5','وسخ','wse5','saleté','la saleté')
N('nDafa','نضافة','ndafa','propreté','la propreté')
N('jem3iya','جمعية','jem3iya','association','l’association')
N('remla','رملة','remla','sable','le sable')
N('mouja','موجة','mouja','vague','la vague')
N('7acharat','حشرات','7acharat','insectes','les insectes')
N('nebta','نبتة','nebta','plante','la plante')
N('gazoun','ڭازون','gazoun','pelouse','la pelouse')
N('5aTar','خطر','5atar','danger','le danger')
u.defs('''
chemsi ; شمسي ; adjectif ; chemsi ; - ; solaire
chemsiya ; شمسية ; adjectif ; chemsi ; chemsi.شمسي.r+ya.ة.s ; solaire, au féminin
kahraba2i ; كهربائي ; adjectif ; kahraba2i ; - ; électrique
kahraba2iya ; كهربائية ; adjectif ; kahraba2i ; kahraba2i.كهربائي.r+ya.ة.s ; électrique, au féminin
kanDeyye3 ; كنضيّع ; verbe ; kandeyye3 ; kan.كن.p+Deyye3.ضيّع.r ; je gaspille
kayDeyye3 ; كيضيّع ; verbe ; kandeyye3 ; kay.كي.p+Deyye3.ضيّع.r ; il gaspille
kayDeyy3ou ; كيضيّعو ; verbe ; kandeyye3 ; kay.كي.p+Deyy3.ضيّع.r+ou.و.s ; ils gaspillent
katDeyye3 ; كتضيّع ; verbe ; kandeyye3 ; kat.كت.p+Deyye3.ضيّع.r ; tu gaspilles
Deyye3ti ; ضيّعتي ; verbe ; kandeyye3 ; Deyye3.ضيّع.r+ti.تي.s ; tu as gaspillé
ma_tDeyye3ch ; ما تضيّعش ; verbe ; kandeyye3 ; - ; ne gaspille pas
ma_tDeyy3ouch ; ما تضيّعوش ; verbe ; kandeyye3 ; - ; ne gaspillez pas
nlou7 ; نلوح ; verbe ; nlou7 ; n.ن.p+lou7.لوح.r ; jeter, avec « je »
tlou7 ; تلوح ; verbe ; nlou7 ; t.ت.p+lou7.لوح.r ; jeter, avec « tu »
tlou7ha ; تلوحها ; verbe ; nlou7 ; t.ت.p+lou7.لوح.r+ha.ها.o ; la jeter, avec « tu »
nlou7ha ; نلوحها ; verbe ; nlou7 ; n.ن.p+lou7.لوح.r+ha.ها.o ; la jeter, avec « je »
lou7 ; لوح ; verbe ; nlou7 ; - ; jette
lou7ha ; لوحها ; verbe ; nlou7 ; lou7.لوح.r+ha.ها.o ; jette-la
kaylou7 ; كيلوح ; verbe ; nlou7 ; kay.كي.p+lou7.لوح.r ; il jette
kaylou7ou ; كيلوحو ; verbe ; nlou7 ; kay.كي.p+lou7.لوح.r+ou.و.s ; ils jettent
kanlou7 ; كنلوح ; verbe ; nlou7 ; kan.كن.p+lou7.لوح.r ; je jette
ma_tlou7ch ; ما تلوحش ; verbe ; nlou7 ; - ; ne jette pas
ma_tlou7ouch ; ما تلوحوش ; verbe ; nlou7 ; - ; ne jetez pas
ma_nlou7ch ; ما نلوحش ; verbe ; nlou7 ; - ; ne pas jeter, avec « je »
ntneffes ; نتنفّس ; verbe ; ntneffes ; n.ن.p+tneffes.تنفّس.r ; respirer, avec « je »
ntneffsou ; نتنفّسو ; verbe ; ntneffes ; n.ن.p+tneffs.تنفّس.r+ou.و.s ; respirer, avec « nous »
tneffes ; تنفّس ; verbe ; ntneffes ; - ; respire
t9ada ; تقادا ; verbe ; t9ada ; - ; il est épuisé, il n’y en a plus
t9adat ; تقادات ; verbe ; t9ada ; t9ada.تقادا.r+t.ت.s ; elle est épuisée, il n’y en a plus
ma_t9adach ; ما تقاداش ; verbe ; t9ada ; - ; il n’est pas épuisé
kayt9ada ; كيتقادا ; verbe ; t9ada ; kay.كي.p+t9ada.تقادا.r ; il s’épuise
kay5esser ; كيخسّر ; verbe ; kay5esser ; kay.كي.p+5esser.خسّر.r ; il abîme
kay5essrou ; كيخسّرو ; verbe ; kay5esser ; kay.كي.p+5essr.خسّر.r+ou.و.s ; ils abîment
kat5esser ; كتخسّر ; verbe ; kay5esser ; kat.كت.p+5esser.خسّر.r ; elle abîme
koul_wa7ed ; كل واحد ; pronom ; koul-wa7ed ; - ; chacun
koul_we7da ; كل وحدة ; pronom ; koul-wa7ed ; - ; chacune
f_blaSt ; ف بلاصة ; preposition ; f-blast ; - ; au lieu de
f_blaSt_ma ; ف بلاصة ما ; connecteur ; f-blast ; - ; au lieu de, avant un verbe
f_blaStha ; ف بلاصتها ; preposition ; f-blast ; - ; à sa place
ghadya ; غادية ; verbe ; - ; ghad.غاد.r+ya.ية.s ; elle va, elle continue à
ghadi ; غادي ; verbe ; - ; - ; il va, il continue à
ghadyin ; غاديين ; verbe ; - ; ghad.غاد.r+yin.يين.s ; ils vont, ils continuent à
kayzid ; كيزيد ; verbe ; a2-17-zid ; kay.كي.p+zid.زيد.r ; il augmente
katzid ; كتزيد ; verbe ; a2-17-zid ; kat.كت.p+zid.زيد.r ; elle augmente
kayne9S ; كينقص ; verbe ; a1-04-n9es ; kay.كي.p+ne9S.نقص.r ; il diminue
katne9S ; كتنقص ; verbe ; a1-04-n9es ; kat.كت.p+ne9S.نقص.r ; elle diminue
kayne9Sou ; كينقصو ; verbe ; a1-04-n9es ; kay.كي.p+ne9S.نقص.r+ou.و.s ; ils diminuent
nn99iw ; ننقّيو ; verbe ; - ; n.ن.p+n99i.نقّي.r+w.و.s ; nettoyer, avec « nous »
ghadi_nn99iw ; غادي ننقّيو ; verbe ; - ; - ; nous allons nettoyer
l2arD ; الأرض ; nom ; a2-34-ard ; l.ال.a+2arD.أرض.r ; la terre, le sol
ssTel ; السطل ; nom ; b1-52-stel ; s.ال.a+sTel.سطل.r ; le seau
l9effa ; القفّة ; nom ; - ; l.ال.a+9effa.قفّة.r ; le panier
9effa ; قفّة ; nom ; - ; - ; panier
SSebbaT ; الصبّاط ; nom ; a1-11-sebbat ; S.ال.a+SebbaT.صبّاط.r ; les chaussures
yzre3 ; يزرع ; verbe ; zre3 ; y.ي.p+zre3.زرع.r ; planter, avec « il »
yzre3ha ; يزرعها ; verbe ; zre3 ; y.ي.p+zre3.زرع.r+ha.ها.o ; la planter, avec « il »
nzer3ou ; نزرعو ; verbe ; zre3 ; n.ن.p+zer3.زرع.r+ou.و.s ; planter, avec « nous »
ya5oud ; ياخد ; verbe ; a1-09-5da ; y.ي.p+a5oud.اخد.r ; prendre, avec « il »
yjme3 ; يجمع ; verbe ; a2-20-njme3 ; y.ي.p+jme3.جمع.r ; ramasser, avec « il »
njem3ou ; نجمعو ; verbe ; a2-20-njme3 ; n.ن.p+jem3.جمع.r+ou.و.s ; ramasser, avec « nous »
jem3ou ; جمعو ; verbe ; a2-20-njme3 ; jem3.جمع.r+ou.و.s ; ils ont ramassé
ma_katchrebch ; ما كتشربش ; verbe ; a1-03-chreb ; - ; elle ne boit pas
ma_5aSShach ; ما خاصّهاش ; verbe ; a1-16-5assni ; - ; elle n’a pas besoin de
7matna ; حماتنا ; verbe ; 7ma ; 7ma.حما.r+t.ت.s+na.نا.o ; elle nous a protégés
chchjer ; الشجر ; nom ; a2-22-chejra ; ch.ال.a+chjer.شجر.r ; les arbres
chchejrat ; الشجرات ; nom ; a2-22-chejra ; ch.ال.a+chejrat.شجرات.r ; les arbres
SSder ; الصدر ; nom ; - ; S.ال.a+Sder.صدر.r ; la poitrine
7essina ; حسّينا ; verbe ; a1-15-kan7ess ; 7essi.حسّي.r+na.نا.s ; nous avons senti
kaykounou ; كيكونو ; verbe ; - ; kay.كي.p+koun.كون.r+ou.و.s ; ils sont
chchemsiya ; الشمسية ; adjectif ; chemsi ; ch.ال.a+chemsiya.شمسية.r ; solaire
l5oubz ; الخبز ; nom ; a1-03-5oubz ; l.ال.a+5oubz.خبز.r ; le pain
nzel ; نزل ; verbe ; - ; - ; descends
3Tiha ; عطيها ; verbe ; a2-32-3ta ; 3Ti.عطي.r+ha.ها.o ; donne-la
TToumoubil ; الطوموبيل ; nom ; a1-16-tomobil ; T.ال.a+Toumoubil.طوموبيل.r ; la voiture
Sle7ha ; صلحها ; verbe ; a2-21-sle7 ; Sle7.صلح.r+ha.ها.o ; répare-la
lkarToun ; الكارطون ; nom ; - ; l.ال.a+karToun.كارطون.r ; le carton
f_blaStou ; ف بلاصتو ; preposition ; f-blast ; - ; à sa place
f_blaStek ; ف بلاصتك ; preposition ; b1-40-f-blasti ; - ; à ta place
t9eTT3at ; تقطّعات ; verbe ; - ; t9eTT3.تقطّع.r+at.ات.s ; elle s’est déchirée
tDeyye3 ; تضيّع ; verbe ; kandeyye3 ; t.ت.p+Deyye3.ضيّع.r ; gaspiller, avec « tu »
bnaw ; بناو ; verbe ; - ; bna.بنا.r+w.و.s ; ils ont construit
nghewwtou ; نغوّتو ; verbe ; b1-38-kanghewwet ; n.ن.p+ghewwt.غوّت.r+ou.و.s ; crier, avec « nous »
katlou7ha ; كتلوحها ; verbe ; nlou7 ; kat.كت.p+lou7.لوح.r+ha.ها.o ; tu la jettes
katkber ; كتكبر ; verbe ; b1-37-kber ; kat.كت.p+kber.كبر.r ; elle grandit
kaykber ; كيكبر ; verbe ; b1-37-kber ; kay.كي.p+kber.كبر.r ; il grandit
kaynchef ; كينشف ; verbe ; - ; kay.كي.p+nchef.نشف.r ; il s’assèche
ghadi_n7tajou ; غادي نحتاجو ; verbe ; a2-33-kan7taj ; - ; nous aurons besoin
koul_dar ; كل دار ; expression ; - ; - ; chaque maison
kans9i ; كنسقي ; verbe ; - ; kan.كن.p+s9i.سقي.r ; j’arrose
mes2oul ; مسؤول ; adjectif ; a2-28-mas2oul ; - ; responsable
yn99i ; ينقّي ; verbe ; a2-27-kanne99i ; y.ي.p+n99i.نقّي.r ; nettoyer, avec « il »
ra2you ; رأيو ; nom ; b1-39-ra2y ; ra2y.رأي.r+ou.و.o ; son avis
ma_3awen ; ما عاون ; verbe ; a2-25-3awen ; - ; il n’a pas aidé
ljem3iya ; الجمعية ; nom ; jem3iya ; l.ال.a+jem3iya.جمعية.r ; l’association
9eddamhoum ; قدامهم ; preposition ; a1-05-9eddam ; 9eddam.قدام.P+houm.هم.o ; devant eux
ssToula ; السطولة ; nom ; b1-52-stel ; s.ال.a+sToula.سطولة.r ; les seaux
men_SSba7 ; من الصباح ; expression ; - ; - ; depuis ce matin
nt9ell9ou ; نتقلّقو ; verbe ; b1-41-ma-t9elle9ch ; n.ن.p+t9ell9.تقلّق.r+ou.و.s ; nous énerver
yjib ; يجيب ; verbe ; a2-17-jab ; y.ي.p+jib.جيب.r ; apporter, avec « il »
chafouhoum ; شافوهم ; verbe ; - ; chaf.شاف.r+ou.و.s+houm.هم.o ; ils les ont vus
kayjem3ou ; كيجمعو ; verbe ; a2-20-njme3 ; kay.كي.p+jem3.جمع.r+ou.و.s ; ils ramassent
7eTTou ; حطّو ; verbe ; - ; 7eTT.حطّ.r+ou.و.s ; ils ont mis
glesou ; ڭلسو ; verbe ; - ; gles.ڭلس.r+ou.و.s ; ils se sont assis
rroubini ; الروبيني ; nom ; - ; r.ال.a+roubini.روبيني.r ; le robinet
7achara ; حشرة ; nom ; 7acharat ; 7achar.حشر.r+a.ة.s ; insecte
ddat ; دّات ; verbe ; - ; dda.دّا.r+t.ت.s ; elle a emporté
SSehd ; الصهد ; nom ; a1-13-sehd ; S.ال.a+Sehd.صهد.r ; la grosse chaleur
''')
u.verbe('7ma','7ma','حما',['protéger'],('a1-04-souk',0,0),([('chr','7m')],[('شر','حم')]),conj(['protège','protèges','protège','protégeons','protégez','protègent'],'protégé','protéger'),'defectueux','syntactic categories/verbs.csv:897','Les formes du passé et de l’impératif sont dans la source ; le présent suit le modèle de chra. Avec men : « protéger de ». Pour défendre quelqu’un, on dit aussi dafe3 3la.',[
 "had chchejra 7matna men SSehd. || Cet| arbre| nous a protégés| de| la chaleur.",
 "l7iT 7ma ddar men lma. || Le mur| a protégé| la maison| de| l’eau.",
 "chkoun kay7mi lbi2a? || Qui| protège| l’environnement ?",
 "chchjer kay7mi l2arD. || Les arbres| protègent| la terre.",
 "5aSSna n7miw lb7er. || Nous devons| protéger| la mer.",
 "ghadi_n7mi rasi men chchemch. || Je vais protéger| ma tête| du|3 soleil.",
 "7miw lghaba men l3afya! || Protégez| la forêt| du|3 feu !",
 "had lkaskiTa ma_kat7mich men chchemch. || Cette| casquette| ne protège pas| du|4 soleil."])
u.verbe('zre3','zre3','زرع',['planter, semer'],('a2-33-administration',1,0),([('dfe3','zre3'),('def3','zer3')],[('دفع','زرع')]),conj(['plante','plantes','plante','plantons','plantez','plantent'],'planté','planter'),'regulier','sentences.csv:7648','La source donne kanzre3 ; les autres formes suivent le modèle de dfe3.',[
 "zre3t ne3na3 f lbalkoun. || J’ai planté| de la menthe| sur| le balcon.",
 "l7ajj driss zre3 had chchejra. || Hajj| Driss| a planté| cet| arbre.",
 "lfella7 kayzre3 lgme7. || Le paysan| sème| du blé.",
 "chnou zre3tou f jjerda? || Qu’|1 avez-vous planté| dans| le jardin ?",
 "ghadi_nzer3ou 3echra d chchejrat. || Nous allons planter| dix|2,3 arbres.",
 "zre3 chejra f had lblaSa. || Plante| un arbre| à| cet| endroit.",
 "ma_kanzre3ch hna, 3endi ghir balkoun Sghir. || Je ne plante pas| ici,| j’ai| seulement|4 un |5petit |4balcon.",
 "zer3ou chchjer 9eddam lmedrasa. || Ils ont planté| des arbres| devant| l’école."])

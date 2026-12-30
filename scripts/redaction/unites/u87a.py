from comp import *
u=Unite('b2-87-expose',('b2-87',)); u.theme='travail'
u.defs('''
l3erD ; العرض ; nom ; l3erd ; l.ال.a+3erD.عرض.r ; l’exposé
3erD ; عرض ; nom ; l3erd ; - ; un exposé
l3erD_dyali ; العرض ديالي ; nom ; l3erd ; - ; mon exposé
kalima ; كلمة ; nom ; kalima ; - ; un discours
mou7aDir ; محاضر ; nom ; mou7adir ; - ; un conférencier
lmou7aDir ; المحاضر ; nom ; mou7adir ; l.ال.a+mou7aDir.محاضر.r ; le conférencier
lmou7aDirin ; المحاضرين ; nom ; mou7adir ; l.ال.a+mou7aDirin.محاضرين.r ; les conférenciers
nadwa ; ندوة ; nom ; nadwa ; - ; une conférence, un séminaire
nnadwa ; الندوة ; nom ; nadwa ; n.ال.a+nadwa.ندوة.r ; la conférence, le séminaire
n3erref_b_rasi ; نعرّف براسي ; expression ; n3erref-b-rasi ; - ; me présenter
lba7t ; البحت ; nom ; ba7t ; l.ال.a+ba7t.بحت.r ; la recherche
ba7t ; بحت ; nom ; ba7t ; - ; une recherche
l2i7Sa2iyat ; الإحصائيات ; nom ; 2i7sa2iyat ; l.ال.a+2i7Sa2iyat.إحصائيات.r ; les statistiques
2i7Sa2iyat ; إحصائيات ; nom ; 2i7sa2iyat ; - ; des statistiques
ktichaf ; اكتشاف ; nom ; ktichaf ; - ; une découverte
lktichaf ; الاكتشاف ; nom ; ktichaf ; l.ال.a+ktichaf.اكتشاف.r ; la découverte
ktichafat ; اكتشافات ; nom ; ktichaf ; - ; des découvertes
taniyan ; تانيا ; adverbe ; taniyan ; - ; deuxièmement
likran ; ليكران ; nom ; likran ; - ; l’écran
ikran ; إكران ; nom ; likran ; - ; un écran
nchir ; نشير ; verbe ; nchir ; - ; signaler, avec « je »
tterkiz ; التركيز ; nom ; terkiz ; t.ال.a+terkiz.تركيز.r ; la concentration
terkiz ; تركيز ; nom ; terkiz ; - ; de la concentration
l2as2ila ; الأسئلة ; nom ; l2as2ila ; l.ال.a+2as2ila.أسئلة.r ; les questions
as2ila ; أسئلة ; nom ; l2as2ila ; - ; des questions
mouhtamm ; مهتمّ ; adjectif ; mouhtamm ; - ; intéressé
mouhtamma ; مهتمّة ; adjectif ; mouhtamm ; - ; intéressée
kantsa2el ; كنتساءل ; verbe ; kantsa2el ; - ; je me demande
3endou_3ala9a ; عندو علاقة ; expression ; 3endou-3ala9a ; - ; il a un rapport
3endha_3ala9a ; عندها علاقة ; expression ; 3endou-3ala9a ; - ; elle a un rapport
3endhoum_3ala9a ; عندهم علاقة ; expression ; 3endou-3ala9a ; - ; ils ont un rapport
ma_3endou_3ala9a ; ما عندو علاقة ; expression ; 3endou-3ala9a ; - ; il n’a pas de rapport
b_jjehd ; بالجهد ; expression ; b-jjehd ; - ; fort, à voix haute
3la_we9tek ; على وقتك ; expression ; 3la-we9tek ; - ; pour ton temps
3la_we9tkoum ; على وقتكم ; expression ; 3la-we9tek ; - ; pour votre temps
f_llewwel ; ف اللول ; expression ; - ; - ; d’abord, au début
f_lle5er ; ف اللخر ; expression ; - ; - ; à la fin
kima ; كيما ; connecteur ; b1-38-kima ; - ; comme
kan3erfouk ; كنعرفوك ; verbe ; a1-10-3ref ; kan3erfou.كنعرفو.r+k.ك.o ; nous te connaissons
myat ; مية ; nombre ; - ; - ; cent
kaycherbouh ; كيشربوه ; verbe ; a1-03-chreb ; kaycherbou.كيشربو.r+h.ه.o ; ils le boivent
ma_la7eDt ; ما لاحظت ; verbe ; la7ed ; - ; je n’ai … remarqué (avec walou)
7akem ; حاكم ; adjectif ; b2-71-7kem ; - ; dominant, qui domine
DDyouf ; الضيوف ; nom ; - ; D.ال.a+Dyouf.ضيوف.r ; les invités
chafawiyan ; شفويا ; adverbe ; - ; - ; à l’oral (mot soigné)
ghanel9i ; غنلقي ; verbe ; - ; gha.غ.p+nel9i.نلقي.r ; je vais prononcer
ghatla7eD ; غتلاحظ ; verbe ; la7ed ; gha.غ.p+tla7eD.تلاحظ.r ; tu vas remarquer
l2ajwiba ; الأجوبة ; nom ; a2-29-jawab ; l.ال.a+2ajwiba.أجوبة.r ; les réponses
lmatch ; الماتش ; nom ; a1-15-match ; l.ال.a+match.ماتش.r ; le match
lmertabTa ; المرتبطة ; adjectif ; - ; l.ال.a+mertabTa.مرتبطة.r ; liées
lpousisyoun ; البوزيسيون ; nom ; - ; l.ال.a+pousisyoun.بوزيسيون.r ; la possession (du ballon)
lwe3y ; الوعي ; nom ; - ; l.ال.a+we3y.وعي.r ; la conscience
n5ellik ; نخلّيك ; verbe ; a1-14-5elli ; n5elli.نخلّي.r+k.ك.o ; te laisser, avec « je »
nSifeThoum ; نصيفطهم ; verbe ; a1-14-sifet ; nSifeT.نصيفط.r+houm.هم.o ; les envoyer, avec « je »
nnaSa2i7 ; النصائح ; nom ; a2-23-nasi7a ; n.ال.a+naSa2i7.نصائح.r ; les conseils
t9eddemni ; تقدّمني ; verbe ; - ; t9eddem.تقدّم.r+ni.ني.o ; me présenter, avec « tu »
ttferrija ; التفرّيجة ; nom ; a2-30-tferrej ; t.ال.a+tferrija.تفرّيجة.r ; le fait de regarder
werrat ; ورّات ; verbe ; a1-10-werrini ; - ; elle a montré
west ; وسط ; preposition ; a2-22-west ; - ; au milieu de
yew9e3 ; يوقع ; verbe ; a2-18-w9e3 ; - ; arriver, se produire, avec « il »
kat7afeD ; كتحافظ ; verbe ; b1-48-7afed ; - ; tu gardes
moumkin ; ممكن ; adjectif ; a1-14-momkin ; - ; possible
yel9i ; يلقي ; verbe ; - ; - ; prononcer, avec « il »
swaye3 ; سوايع ; nom ; a1-06-sa3a ; - ; heures
3elli ; علّي ; verbe ; - ; - ; monte, augmente
ma_3endouch_3ala9a ; ما عندوش علاقة ; expression ; 3endou-3ala9a ; - ; il n’a pas de rapport
litrou ; ليترو ; nom ; - ; - ; litre
jmeli ; جملي ; nom ; a2-20-jmel ; jmel.جمل.r+i.ي.o ; mon chameau
mcha_DDou ; مشا الضو ; expression ; b1-38-mcha-dou ; - ; le courant est coupé
kaychreb ; كيشرب ; verbe ; a1-03-chreb ; - ; il boit
rasou ; راسو ; nom ; a1-09-ras ; ras.راس.r+ou.و.o ; sa tête, à lui
9eddamkoum ; قدّامكم ; preposition ; a1-05-9eddam ; 9eddam.قدّام.P+koum.كم.o ; devant vous
femm ; فمّ ; nom ; - ; - ; la bouche de
kanchkerkoum ; كنشكركم ; verbe ; chker ; kanchker.كنشكر.r+koum.كم.o ; je vous remercie
kanchekrek ; كنشكرك ; verbe ; chker ; kanchekr.كنشكر.r+ek.ك.o ; je te remercie
kayfesser ; كيفسّر ; verbe ; b1-62-fesser ; - ; il explique
njibou ; نجيبو ; verbe ; a2-17-jab ; njib.نجيب.r+ou.و.o ; l’apporter, avec « je »
tlata ; تلاتة ; nombre ; - ; - ; trois
dwa ; دوا ; verbe ; b1-61-dwa ; - ; il a parlé
lbab ; الباب ; nom ; a1-07-bab ; l.ال.a+bab.باب.r ; la porte
katla7Dou ; كتلاحظو ; verbe ; la7ed ; - ; vous remarquez
katsem3ouni ; كتسمعوني ; verbe ; a2-30-sme3 ; katsem3ou.كتسمعو.r+ni.ني.o ; vous m’entendez
katbanch ; كتبانش ; verbe ; b1-39-ban ; - ; (forme fausse)
ma_katbanch ; ما كتبانش ; verbe ; b1-39-ban ; - ; elle ne se voit pas
katgoul ; كتڭول ; verbe ; b1-38-gal ; - ; elle dit
choufou ; شوفو ; verbe ; a1-02-chaf ; - ; regardez
sme3tek ; سمعتك ; verbe ; a2-30-sme3 ; sme3t.سمعت.r+ek.ك.o ; je t’ai écouté
b7alek ; بحالك ; preposition ; a1-15-b7al ; b7al.بحال.r+ek.ك.o ; comme toi
hDeri ; هضري ; verbe ; a1-01-hder ; - ; parle, à une femme
''')
u.verbe('la7ed','la7eD','لاحظ',['remarquer'],('b1-44-entretien',0,0),([('jaweb','la7eD'),('jawb','la7D')],[('جاوب','لاحظ')]),conj(['remarque','remarques','remarque','remarquons','remarquez','remarquent'],'remarqué','remarquer'),'regulier','sentences.csv:7944','La source donne « ghatla7eD » et « la7eDt » ; les autres formes suivent le modèle de jaweb.',[
 "wach katla7eD lfer9? || Est-ce que| tu remarques| la différence ?",
 "la7eDt chi 7aja ghriba. || J’ai remarqué|1,2 quelque chose| d’étrange.",
 "kima katla7Dou, jjmel kber. || Comme| vous le remarquez,| le chameau| a grandi.",
 "ma_la7eDt walou. || Je n’ai|1 rien|0 remarqué.",
 "wach la7eDti sserwal dyalou? || Est-ce que| tu as remarqué|3 son|2 pantalon ?",
 "ghadi tla7eD lfer9 ghedda. ||0 Tu vas|1 remarquer| la différence| demain.",
 "la7Dou ttSwira mezyan! || Observez|2 bien|1 la photo !",
 "mmi katla7eD koulchi. || Ma mère| remarque| tout."])
u.verbe('chker','chker','شكر',['remercier'],('a2-28-travail',0,0),([('kteb','chker'),('ketb','chekr')],[('كتب','شكر')]),conj(['remercie','remercies','remercie','remercions','remerciez','remercient'],'remercié','remercier'),'regulier','sentences.csv:5082','La source donne « kanchker » ; les autres formes suivent le modèle de kteb.',[
 "kanchker nnas kamlin. || Je remercie| les gens,| tous.".replace("| les gens,| tous","|1,2 tout le monde"),
 "chkerti l7ajja? || Tu as remercié| l’Hajja ?",
 "lmou7aDir chker jjemhour. || Le conférencier| a remercié| le public.",
 "ma_chkernach lgarSoun. || Nous n’avons pas remercié| le serveur.".replace("lgarSoun","sserbay"),
 "bghit nchker l2oustad dyali. || Je veux| remercier|3 mon|2 professeur.",
 "chker jarek! || Remercie| ton voisin !",
 "ghadi nchekrou lmou3ellima. ||0 Nous allons|1 remercier| l’institutrice.",
 "3lach katchker lberrad? || Pourquoi| tu remercies| la théière ?"])

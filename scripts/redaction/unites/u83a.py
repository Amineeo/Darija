from comp import *
u=Unite('b2-83-regions',('b2-83',)); u.theme='voyage'
u.defs('''
lmenTi9a ; المنطقة ; nom ; menti9a ; - ; la région
menTi9a ; منطقة ; nom ; menti9a ; - ; une région
chchamal ; الشمال ; nom ; chamal ; - ; le nord
chamal ; شمال ; nom ; chamal ; - ; nord
ljanoub ; الجنوب ; nom ; janoub ; - ; le sud
janoub ; جنوب ; nom ; janoub ; - ; sud
chchar9 ; الشرق ; nom ; char9 ; - ; l’est
char9 ; شرق ; nom ; char9 ; - ; est
merrakchi ; مراكشي ; adjectif ; merrakchi ; - ; marrakchi, de Marrakech
merrakchiya ; مراكشية ; adjectif ; merrakchi ; - ; marrakchie
mrakcha ; مراكشة ; nom ; merrakchi ; - ; des Marrakchis
lmrakcha ; المراكشة ; nom ; merrakchi ; - ; les Marrakchis
lmerrakchi ; المراكشي ; adjectif ; merrakchi ; - ; le Marrakchi
nnouT9 ; النطق ; nom ; nout9 ; - ; la prononciation
nouT9 ; نطق ; nom ; nout9 ; - ; une prononciation
lklam ; الكلام ; nom ; klam ; - ; les paroles
klam ; كلام ; nom ; klam ; - ; des paroles
klamek ; كلامك ; nom ; klam ; klam.كلام.r+ek.ك.o ; tes paroles
klamkoum ; كلامكم ; nom ; klam ; klam.كلام.r+koum.كم.o ; vos paroles
zwiwen ; زويون ; adjectif ; zwiwen ; - ; tout mignon
zwiwna ; زويونة ; adjectif ; zwiwen ; - ; toute mignonne
wah ; واه ; expression ; wah ; - ; oui (dans l’Est)
mli7a ; مليحة ; adjectif ; mli7 ; - ; bonne (dans l’Est)
mli7 ; مليح ; adjectif ; mli7 ; - ; bon, bien (dans l’Est)
win ; وين ; interrogatif ; win ; - ; où (dans l’Est)
ta3 ; تاع ; preposition ; ta3 ; - ; de (comme dyal)
ta3i ; تاعي ; pronom ; ta3 ; ta3.تاع.r+i.ي.o ; à moi (comme dyali)
ta3ek ; تاعك ; pronom ; ta3 ; ta3.تاع.r+ek.ك.o ; à toi (comme dyalek)
ta3na ; تاعنا ; pronom ; ta3 ; ta3.تاع.r+na.نا.o ; à nous (comme dyalna)
l3ayel ; العايل ; nom ; 3ayel ; - ; le garçon (dans le Nord)
3ayel ; عايل ; nom ; 3ayel ; - ; un garçon (dans le Nord)
l3ayla ; العايلة ; nom ; 3ayel ; - ; la fille (dans le Nord)
ntina ; نتينا ; pronom ; ntina ; - ; toi (dans le Nord)
tamazight ; تامازيغت ; nom ; tamazight ; - ; la langue amazighe
l3arbiya ; العربية ; nom ; 3arbiya ; l.ال.a+3arbiya.عربية.r ; l’arabe
bl3arbiya ; بالعربية ; nom ; 3arbiya ; b.ب.P+l.ال.a+3arbiya.عربية.r ; en arabe
lbra ; البرا ; nom ; bra ; - ; la lettre
bra ; برا ; nom ; bra ; - ; une lettre
lghis ; الغيس ; nom ; ghis ; - ; la boue
ghis ; غيس ; nom ; ghis ; - ; de la boue
ttfernisa ; التفرنيسة ; nom ; tfernisa ; - ; le sourire
tfernisa ; تفرنيسة ; nom ; tfernisa ; - ; un sourire
Tanjawi ; طنجاوي ; adjectif ; - ; - ; tangérois, de Tanger
Tanjawiya ; طنجاوية ; adjectif ; - ; - ; tangéroise
wejdi ; وجدي ; adjectif ; - ; - ; oujdi, d’Oujda
wejdiya ; وجدية ; adjectif ; - ; - ; oujdie
dderri ; الدرّي ; nom ; - ; - ; le garçon, le gamin
fassi ; فاسي ; adjectif ; - ; - ; fassi, de Fès
fassiya ; فاسية ; adjectif ; - ; - ; fassie
biDawi ; بيضاوي ; adjectif ; - ; - ; casablancais
biDawiya ; بيضاوية ; adjectif ; - ; - ; casablancaise
Se7rawi ; صحراوي ; adjectif ; - ; - ; du désert
wejda ; وجدة ; nom ; - ; - ; Oujda
9al ; قال ; verbe ; b1-38-gal ; - ; il a dit (gal, avec 9)
9alt ; قالت ; verbe ; b1-38-gal ; - ; elle a dit (galt, avec 9)
9alou ; قالو ; verbe ; b1-38-gal ; - ; ils ont dit (galou, avec 9)
gali ; ڭال لي ; verbe ; b1-38-gal ; - ; il m’a dit
kay9oulou ; كيقولو ; verbe ; a1-14-goul ; - ; ils disent (kaygoulou, avec 9)
zzaboun ; الزبون ; nom ; - ; - ; le client
ngadd ; نڭادّ ; verbe ; - ; - ; fabriquer, avec « je »
kan9oulou ; كنقولو ; verbe ; a1-14-goul ; - ; nous disons (kangoulou, avec 9)
tanhDer ; تنهضر ; verbe ; a1-01-hder ; - ; je parle (kanhDer, avec t)
tangoul ; تنڭول ; verbe ; a1-14-goul ; - ; je dis (kangoul, avec t)
tanchouf ; تنشوف ; verbe ; a1-02-chaf ; - ; je vois (kanchouf, avec t)
kantanhDer ; كنتنهضر ; verbe ; - ; - ; (forme fausse)
kangoul ; كنڭول ; verbe ; a1-14-goul ; - ; je dis
katgoulou ; كتڭولو ; verbe ; a1-14-goul ; - ; vous dites
azoul ; أزول ; expression ; - ; - ; bonjour, en amazighe
jitou ; جيتو ; verbe ; a1-05-ja ; - ; vous êtes venus
win_rah ; وين راه ; expression ; - ; - ; où est-il (dans l’Est)
zineb ; زينب ; nom ; - ; - ; Zineb
7amou ; حمّو ; nom ; - ; - ; Hammou
7amid ; حميد ; nom ; - ; - ; Hamid
nefs ; نفس ; adjectif ; - ; - ; le même, la même
lm3na ; المعنى ; nom ; a2-29-m3na ; - ; le sens
b_ddarija ; بالدارجة ; expression ; a1-01-darija ; - ; en darija
S7a7 ; صحاح ; adjectif ; - ; - ; justes, corrects
bl9af ; بالقاف ; expression ; - ; b.ب.P+l.ال.a+9af.قاف.r ; avec un « 9 » (la lettre 9af)
darija ; دارجة ; nom ; a1-01-darija ; - ; de la darija
hrebt ; هربت ; verbe ; - ; - ; je me suis enfui
kanbghiw ; كنبغيو ; verbe ; a1-03-bgha ; - ; nous aimons
kanzreb ; كنزرب ; verbe ; - ; - ; je me presse
kay9oul ; كيقول ; verbe ; a1-14-goul ; - ; il dit (kaygoul, avec 9)
klamha ; كلامها ; nom ; klam ; klam.كلام.r+ha.ها.o ; ses paroles, à elle
lfransis ; الفرنسيس ; nom ; - ; - ; les Français
ljame3 ; الجامع ; nom ; - ; - ; la mosquée
merzouga ; مرزوڭة ; nom ; - ; - ; Merzouga
nnTe9ha ; ننطقها ; verbe ; nte9 ; nnTe9.ننطق.r+ha.ها.o ; la prononcer, avec « je »
rra ; الرا ; nom ; - ; - ; le « r » roulé (la lettre ra)
s7ab ; سحاب ; nom ; - ; - ; nuages
tsennaw ; تسنّاو ; verbe ; - ; - ; attendez
nnoukat ; النكت ; nom ; - ; - ; les blagues
2asfi ; آسفي ; nom ; - ; - ; Safi
5alid ; خالد ; nom ; - ; - ; Khalid
bl2anglais ; بالأنڭلي ; expression ; - ; - ; en anglais (mot français)
katnTe9ha ; كتنطقها ; verbe ; nte9 ; katnTe9.كتنطق.r+ha.ها.o ; tu la prononces
nTe9tha ; نطقتها ; verbe ; nte9 ; nTe9t.نطقت.r+ha.ها.o ; je l’ai prononcée
kaydwiw ; كيدويو ; verbe ; b1-61-dwa ; - ; ils parlent
lbouT ; البوط ; nom ; - ; - ; les bottes
leblad ; البلاد ; nom ; a2-20-blad ; - ; le pays
lma3ariD ; المعارض ; nom ; - ; - ; les expositions
ma_m9addch ; ما مقادش ; adjectif ; - ; - ; qui ne se tient pas, bancal
mgheTTyin ; مغطّيين ; adjectif ; - ; - ; couverts
ndouwzou ; ندوّزو ; verbe ; - ; - ; passer, traverser, avec « nous »
s3id ; سعيد ; nom ; - ; - ; Saïd
ttamatil ; التماثيل ; nom ; - ; - ; les statues
zzerba ; الزربة ; nom ; - ; - ; la hâte
bni ; بني ; nom ; - ; - ; un bâtiment
''')
u.verbe('nte9','nTe9','نطق',['prononcer'],('a1-12-journee',1,0),([('5dem','nTe9'),('5edm','neT9'),('5dm','nT9')],[('خدم','نطق')]),conj(['prononce','prononces','prononce','prononçons','prononcez','prononcent'],'prononcé','prononcer'),'regulier','sentences.csv:2281','Formes d’après le modèle de 5dem.',[
 "kifach katnTe9 had lkelma? || Comment| tu prononces| ce| mot ?",
 "jeddi kaynTe9 rra b7al lfransis. || Mon grand-père| prononce| le « r »| comme| les Français.",
 "nTe9t smiytek mezyan? || J’ai prononcé| ton nom| bien ?",
 "ma_kannTe9ch l3in{la_lettre_3in} mezyan. || Je ne prononce pas| le « 3in »| bien.",
 "ghadi nnTe9ha b chwiya. ||0 Je vais|1 la prononcer|2,3 doucement.",
 "zineb neT9at had lkelma bl9af. || Zineb| a prononcé| ce| mot| avec un « 9 ».",
 "neT9ou{prononcez} m3aya: s7ab! || Prononcez| avec moi :| nuages !",
 "nTe9 smiyti, 3afak! || Prononce| mon nom,| s’il te plaît !"])
u.verbe('tkellem','tkellem','تكلّم',['parler'],('a2-26-projets',0,0),([('t3ellem','tkellem'),('t3ellm','tkellm'),('3ellem','kellem'),('3ellm','kellm')],[('تعلّم','تكلّم')]),conj(['parle','parles','parle','parlons','parlez','parlent'],'parlé','parler'),'regulier',None,'Formes d’après le modèle de t3ellem. Compris partout ; au quotidien, on dit surtout hDer ou dwa.',[
 "baba kaytkellem tamazight. || Mon père| parle| amazighe.",
 "wach kattkellem l3arbiya? || Est-ce que| tu parles| arabe ?",
 "tkellemt m3a jeddati f ttilifoun. || J’ai parlé| avec| ma grand-mère| au| téléphone.",
 "ma_kantkellemch bezzaf f SSba7. || Je ne parle pas| beaucoup| le| matin.",
 "nas ljanoub kaytkellmou b chwiya. || Les gens| du Sud| parlent|3,4 doucement.",
 "ghadi ntkellem m3a lmoudir. ||0,1 Je vais parler| avec| le directeur.",
 "5alti tkellmat sa3tayn! || Ma tante| a parlé| deux heures !",
 "tkellmou{parlez} b_ddarija, 3afakoum! || Parlez| en darija,| s’il vous plaît !"])

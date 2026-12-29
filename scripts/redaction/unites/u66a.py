import re
from comp import *
u=Unite('b2-66-contrat',('b2-66',)); u.theme='affaires'
N=u.nom
N('3e9d','عقد','3e9d','contrat','le contrat')
N('Saf9a','صفقة','saf9a','affaire, marché','l’affaire')
N('chrik','شريك','chrik','associé','l’associé')
N('5eSm','خصم','5esm','remise','la remise')
N('garanTi','ڭارانطي','garanti','garantie','la garantie')
N('9tira7','قتراح','9tira7','proposition','la proposition')
N('sel3a','سلعة','sel3a','marchandise','la marchandise')
N('charT','شرط','chart','condition','la condition')
N('chrouT','شروط','chart','conditions','les conditions')
N('te3wiD','تعويض','te3wid','dédommagement','le dédommagement')
u.defs('''
b_charT ; ب شرط ; connecteur ; chart ; - ; à condition que
bla_charT ; بلا شرط ; adverbe ; chart ; - ; sans condition
charTi ; شرطي ; nom ; chart ; charT.شرط.r+i.ي.o ; ma condition
chriki ; شريكي ; nom ; chrik ; chrik.شريك.r+i.ي.o ; mon associé
chrikek ; شريكك ; nom ; chrik ; chrik.شريك.r+ek.ك.o ; ton associé
9tira7ek ; قتراحك ; nom ; 9tira7 ; 9tira7.قتراح.r+ek.ك.o ; ta proposition
mou9awil_dati ; مقاول داتي ; expression ; mou9awil-dati ; - ; auto-entrepreneur
maw3id_niha2i ; موعد نهائي ; expression ; maw3id-niha2i ; - ; une date limite
lmaw3id_nniha2i ; الموعد النهائي ; expression ; maw3id-niha2i ; - ; la date limite
niha2iyan ; نهائياً ; adverbe ; niha2iyan ; - ; pas du tout
a5ir_kelma ; آخر كلمة ; expression ; a5ir-kelma ; - ; dernier mot
kima_m9errer ; كيما مقرّر ; expression ; kima-m9errer ; - ; comme prévu
kima_kan_m9errer ; كيما كان مقرّر ; expression ; kima-m9errer ; - ; comme prévu
lbi3_w_chchra ; البيع والشرا ; expression ; bi3-w-chra ; - ; le commerce
bi3_w_chra ; بيع وشرا ; expression ; bi3-w-chra ; - ; commerce
nwafe9 ; نوافق ; verbe ; nwafe9 ; n.ن.p+wafe9.وافق.r ; accepter, avec « je »
wafe9 ; وافق ; verbe ; nwafe9 ; - ; il a accepté
wafe9t ; وافقت ; verbe ; nwafe9 ; wafe9.وافق.r+t.ت.s ; j’ai accepté
kanwafe9 ; كنوافق ; verbe ; nwafe9 ; kan.كن.p+wafe9.وافق.r ; j’accepte
twafe9 ; توافق ; verbe ; nwafe9 ; t.ت.p+wafe9.وافق.r ; accepter, avec « tu »
zayed ; زايد ; adjectif ; zayed ; - ; en plus, supplémentaire
zayda ; زايدة ; adjectif ; zayed ; - ; en plus (au féminin)
zaydin ; زايدين ; adjectif ; zayed ; - ; en plus (au pluriel)
3adil ; عادل ; adjectif ; 3adil ; - ; juste, équitable
3adila ; عادلة ; adjectif ; 3adil ; - ; juste (au féminin)
5oud_b_3in_l2i3tibar ; خود بعين الاعتبار ; expression ; 5da-b-3in-l2i3tibar ; - ; tiens compte de
na5dou_b_3in_l2i3tibar ; ناخدو بعين الاعتبار ; expression ; 5da-b-3in-l2i3tibar ; - ; tenir compte de (nous)
5da_b_3in_l2i3tibar ; خدا بعين الاعتبار ; expression ; 5da-b-3in-l2i3tibar ; - ; il a tenu compte de
lmazid ; المزيد ; nom ; lmazid ; - ; davantage
da5el ; داخل ; adjectif ; da5el ; - ; compris, inclus
da5la ; داخلة ; adjectif ; da5el ; - ; comprise, incluse
soumiya ; سميّة ; nom ; - ; - ; Soumiya
a_si ; أ سي ; expression ; - ; - ; monsieur (devant le nom)
yassin ; ياسين ; nom ; - ; - ; Yassine
l7sen ; الحسن ; nom ; - ; - ; Lahcen
5emsa_w_3echrin ; خمسة وعشرين ; nombre ; - ; - ; vingt-cinq
l_moudda ; ل مدّة ; expression ; a2-33-mouda ; - ; pour une durée
lwa7ed ; الواحد ; nombre ; - ; - ; l’unité, pièce
kelma_b_kelma ; كلمة ب كلمة ; expression ; a2-29-kelma ; - ; mot à mot
9rah ; قراه ; verbe ; - ; 9ra.قرا.r+h.ه.o ; il l’a lu
weSSel ; وصّل ; verbe ; - ; - ; il a livré
ghadi_yweSSel ; غادي يوصّل ; verbe ; - ; - ; il va livrer
ywSel ; يوصل ; verbe ; a1-16-wsel ; y.ي.p+wSel.وصل.r ; arriver, avec « il »
l3ziz ; العزيز ; adjectif ; - ; - ; cher (affectueux)
chhour ; شهور ; nom ; a2-20-chher-jay ; - ; mois (au pluriel)
5elleSnaha ; خلّصناها ; verbe ; a2-28-5elles ; - ; nous l’avons payée
f_ssetta ; ف الستّة ; expression ; a1-04-setta ; - ; à six heures
jem3a ; جمعة ; nom ; a1-06-jem3a ; - ; vendredi
9hawi ; قهاوي ; nom ; a1-03-9ahwa ; - ; cafés
mektoubin ; مكتوبين ; adjectif ; a2-28-kteb ; mektoub.مكتوب.r+in.ين.s ; écrits
lmawa3id ; المواعيد ; nom ; a2-33-maw3id ; - ; les rendez-vous
sett ; ستّ ; nombre ; a1-04-setta ; - ; six, devant un nom
lba9i ; الباقي ; nom ; - ; l.ال.a+ba9i.باقي.r ; le reste
mefhoum ; مفهوم ; adjectif ; a2-29-fhem ; - ; compris
mesrou9 ; مسروق ; adjectif ; b1-46-tsre9 ; - ; volé
mektouba ; مكتوبة ; adjectif ; a2-28-kteb ; mektoub.مكتوب.r+a.ة.s ; écrite
medfou3 ; مدفوع ; adjectif ; a2-33-dfe3 ; - ; payé
medfou3a ; مدفوعة ; adjectif ; a2-33-dfe3 ; medfou3.مدفوع.r+a.ة.s ; payée
m7edded ; محدّد ; adjectif ; - ; - ; fixé
m7eddeda ; محدّدة ; adjectif ; - ; - ; fixée
msini ; مسيني ; adjectif ; sina ; - ; signé
msinya ; مسينية ; adjectif ; sina ; - ; signée
m9errer ; مقرّر ; adjectif ; kima-m9errer ; - ; prévu, décidé
mekri ; مكري ; adjectif ; a2-27-kra ; - ; loué
me7loul ; محلول ; adjectif ; a1-07-7ell ; - ; ouvert
mTeyyba ; مطيّبة ; adjectif ; a1-08-tiyyeb ; - ; cuisinée
kateb ; كاتب ; adjectif ; a2-28-kteb ; - ; qui a écrit
treddha ; تردّها ; verbe ; b1-45-redd ; t.ت.p+redd.ردّ.r+ha.ها.o ; la rendre, avec « tu »
t5elleS ; تخلّص ; verbe ; a2-28-5elles ; t.ت.p+5elleS.خلّص.r ; payer, avec « tu »
ma_nt3eTTlouch ; ما نتعطّلوش ; verbe ; - ; - ; que nous ne soyons pas en retard
n5eddem ; نخدّم ; verbe ; b1-44-5eddem ; n.ن.p+5eddem.خدّم.r ; embaucher, avec « je »
nkri ; نكري ; verbe ; a2-27-kra ; n.ن.p+kri.كري.r ; louer, avec « je »
ma_n9derch_nzid ; ما نقدرش نزيد ; expression ; - ; - ; je ne peux pas mettre plus
nhDerou ; نهضرو ; verbe ; a1-01-hder ; n.ن.p+hDer.هضر.r+ou.و.s ; parler, avec « nous »
ttefe9na ; تّافقنا ; verbe ; a2-27-mttafe9 ; - ; nous sommes d’accord
ttafe9na ; تّافقنا ; verbe ; a2-27-mttafe9 ; - ; nous sommes d’accord
ma_kteb ; ما كتب ; verbe ; a2-28-kteb ; - ; n’a écrit
bch7al ; بشحال ; interrogatif ; a1-04-bch7al ; - ; à combien
tfi9 ; تفيق ; verbe ; a1-12-fa9 ; t.ت.p+fi9.فيق.r ; se réveiller, avec « tu »
ma_y9ra ; ما يقرا ; verbe ; - ; - ; lire (sans lire)
lmya ; المية ; nombre ; a2-19-mya ; - ; cent
kay3Ti ; كيعطي ; verbe ; a2-32-3ta ; kay.كي.p+3Ti.عطي.r ; il donne
9lila ; قليلة ; adjectif ; b1-50-9lil ; - ; peu (au féminin)
Tnach ; طناش ; nombre ; - ; - ; douze
n9rah ; نقراه ; verbe ; - ; n.ن.p+9ra.قرا.r+h.ه.o ; le lire (moi)
ma_hDernach ; ما هضرناش ; verbe ; a1-01-hder ; - ; nous n’avons pas parlé
ma_nweSlouch ; ما نوصلوش ; verbe ; a1-16-wsel ; - ; que nous n’arrivions pas
5elleStha ; خلّصتها ; verbe ; a2-28-5elles ; 5elleS.خلّص.r+t.ت.s+ha.ها.o ; je l’ai payée
kanchekrek ; كنشكرك ; verbe ; - ; kan.كن.p+chekr.شكر.r+ek.ك.o ; je te remercie
kanchekrouk ; كنشكروك ; verbe ; - ; kan.كن.p+chekr.شكر.r+ou.و.s+k.ك.o ; nous te remercions
kan_5aSSou ; كان خاصّو ; expression ; - ; - ; il devait
blayS ; بلايص ; nom ; - ; - ; endroits
ma_dirouch ; ما ديروش ; verbe ; a1-01-dar ; - ; vous ne faites pas
twfi ; توفي ; verbe ; - ; - ; respecter, avec « tu »
tnt9el ; تنتقل ; verbe ; - ; - ; déménager, avec « tu »
lagwira ; لڭويرة ; nom ; - ; - ; Lagouira
ma_mt2ekkedch ; ما متأكّدش ; adjectif ; a2-20-met2ekked ; - ; pas sûr
lfourchiTa ; الفورشيطة ; nom ; a2-17-frchita ; - ; la fourchette
zzayda ; الزايدة ; adjectif ; zayed ; z.ال.a+zayda.زايدة.r ; en plus
kay3Tiwni ; كيعطيوني ; verbe ; a2-32-3ta ; kay.كي.p+3Ti.عطي.r+w.و.s+ni.ني.o ; ils me donnent
kikat ; كيكات ; nom ; - ; - ; gâteaux
3la_dakchi ; على داكشي ; expression ; - ; - ; à cela
Teb3an ; طبعاً ; adverbe ; b1-39-tab3an ; - ; bien sûr
yhbeT ; يهبط ; verbe ; - ; y.ي.p+hbeT.هبط.r ; baisser, avec « il »
lmandil ; المانديل ; nom ; - ; - ; la serviette
lprouji ; الپروجي ; nom ; - ; - ; le projet
lmawa3id_nniha2iya ; المواعيد النهائية ; expression ; maw3id-niha2i ; - ; les dates limites
t7tarem ; تحتارم ; verbe ; b1-39-kan7tarem ; t.ت.p+7tarem.حتارم.r ; respecter, avec « tu »
moul_ddar ; مول الدار ; expression ; - ; - ; le propriétaire
lma3loumat ; المعلومات ; nom ; b1-46-ma3louma ; - ; les informations
''')
u.verbe('sina','sina','سينا',['signer'],('a1-06-heure',0,0),([('sal','sin')],[('سالات','سينات'),('سالاو','سيناو'),('سالاش','سيناش'),('سالا','سينا'),('سال','سين')]),conj(['signe','signes','signe','signons','signez','signent'],'signé','signer'),'defectueux','sentences.csv:3501','La source donne sinit, sina, kansini et kaysini ; les autres formes suivent le modèle de sala. Avec 3la pour le papier : sini 3la had lwer9a.',[
 "sinit l3e9d lbare7. || J’ai signé| le contrat| hier.",
 "fin nsini? || Où| est-ce que je signe ?",
 "sini hna, 3afak. || Signe| ici,| s’il te plaît.",
 "l7sen sina bla ma_y9ra! || Lahcen| a signé| sans| lire !",
 "ma_tsinich daba, fekker! || Ne signe pas| maintenant,| réfléchis !",
 "lmoudira sinat 3la lwer9a. || La directrice|1,2 a signé| le papier.",
 "ghadi_nsiniw nhar ttnin. || Nous signerons|1,2 lundi.",
 "wach sinitou l3e9d? || Est-ce que| vous avez signé| le contrat ?"])
u.verbe('tfawed','tfaweD','تفاوض',['négocier (avec m3a ; 3la pour le sujet)'],('b1-42-excuses',1,0),([('tSale7','tfaweD'),('tSal7','tfawD')],[('تصالح','تفاوض')]),conj(['négocie','négocies','négocie','négocions','négociez','négocient'],'négocié','négocier'),'regulier','words:tfawDna','La source donne tfawDna, tfawDou, kantfaweD et kaytfaweD ; les autres formes suivent le modèle de tSale7. Mot plutôt soigné ; au souk, on dit surtout n9eS chwiya, « baisse un peu ».',[
 "ntfawDou 3la ttaman? ||0,1 On négocie| le prix ?",
 "tfaweDna sa3tayn. || Nous avons négocié| deux heures.",
 "l7sen kaytfaweD mezyan. || Lahcen| négocie| bien.",
 "tfaweDt m3a moul_ddar. || J’ai négocié| avec| le propriétaire.",
 "ma_kantfaweDch 3la lkalite. || Je ne négocie pas| sur| la qualité.",
 "nadia tfawDat 3la l3e9d. || Nadia|1,2 a négocié| le contrat.",
 "ghadi_ntfaweD m3ahoum ghedda. || Je vais négocier| avec eux| demain.",
 "tfawDou bchwiya, bla ghwat! || Négociez| calmement,| sans| crier !"])

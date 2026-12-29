from comp import *
u=Unite('b2-63-debattre',('b2-63',)); u.theme='débat'
N=u.nom
N('dalil','دليل','dalil','preuve','la preuve')
N('kournich','كورنيش','kournich','corniche','la corniche')
N('siya7a','سياحة','siya7a','tourisme','le tourisme')
N('souyya7','سيّاح','souyya7','touristes','les touristes')
N('5ouTTa','خطّة','5outta','plan','le plan')
N('mou7iT','محيط','mou7it','océan','l’océan')
N('da3m','دعم','da3m','soutien','le soutien')
N('sour3a','سرعة','sour3a','vitesse','la vitesse')
u.defs('''
l2aghlabiya ; الأغلبية ; nom ; l2aghlabiya ; l.ال.a+2aghlabiya.أغلبية.r ; la majorité
waDe7 ; واضح ; adjectif ; wade7 ; - ; clair
waD7a ; واضحة ; adjectif ; wade7 ; - ; claire
waD7in ; واضحين ; adjectif ; wade7 ; - ; clairs
kanSewwet ; كنصوّت ; verbe ; kansewwet ; kan.كن.p+Sewwet.صوّت.r ; je vote
nSewwtou ; نصوّتو ; verbe ; kansewwet ; n.ن.p+Sewwt.صوّت.r+ou.و.s ; voter (nous)
Sewwtou ; صوّتو ; verbe ; kansewwet ; Sewwt.صوّت.r+ou.و.s ; ils ont voté
Sewwett ; صوّتّ ; verbe ; kansewwet ; Sewwet.صوّت.r+t.ت.s ; j’ai voté
mwafe9 ; موافق ; adjectif ; mwafe9 ; - ; d’accord, qui accepte
mwaf9a ; موافقة ; adjectif ; mwafe9 ; - ; d’accord (elle)
mwaf9in ; موافقين ; adjectif ; mwafe9 ; - ; d’accord (à plusieurs)
ma_mwafe9ch ; ما موافقش ; adjectif ; mwafe9 ; - ; pas d’accord
ma_mwaf9ach ; ما موافقاش ; adjectif ; mwafe9 ; - ; pas d’accord (elle)
b_Tabi3t_l7al ; بطبيعة الحال ; adverbe ; b-tabi3t-l7al ; - ; bien entendu
f_lwa9i3 ; في الواقع ; adverbe ; f-lwa9i3 ; - ; en réalité
ma_fiha_chekk ; ما فيها شكّ ; expression ; ma-fiha-chekk ; - ; il n’y a pas de doute
ma_fihach_chekk ; ما فيهاش الشكّ ; expression ; ma-fiha-chekk ; - ; il n’y a pas de doute
hadi_kayna ; هادي كاينة ; expression ; hadi-kayna ; - ; ça, c’est vrai
ma_3endou_me3na ; ما عندو معنى ; expression ; ma-3endou-me3na ; - ; ça n’a pas de sens
ma_3endha_me3na ; ما عندها معنى ; expression ; ma-3endou-me3na ; - ; ça n’a pas de sens (d’une chose au féminin)
men_fou9_hadchi ; من فوق هادشي ; connecteur ; men-fou9-hadchi ; - ; en plus de ça
hada_houwa ; هدا هو ; expression ; hada-houwa ; - ; voilà, c’est ça
2ahamm_7aja ; أهمّ حاجة ; expression ; 2ahamm-7aja ; - ; la chose la plus importante
naDi ; ناضي ; adjectif ; nadi ; - ; excellent
naDya ; ناضية ; adjectif ; nadi ; - ; excellente
3endek_SSe77 ; عندك الصحّ ; expression ; 3endek-sse77 ; - ; tu as raison
3endkoum_SSe77 ; عندكم الصحّ ; expression ; 3endek-sse77 ; - ; vous avez raison
dafe3_3la ; دافع على ; verbe ; dafe3 ; - ; défends
yassin ; ياسين ; nom ; - ; - ; Yassine
5adija ; خديجة ; nom ; - ; - ; Khadija
l7sen ; الحسن ; nom ; - ; - ; Lahcen
agadir ; أڭادير ; nom ; - ; - ; Agadir
derthaa ; درتها ; verbe ; - ; - ; je l’ai fait
kan3refha ; كنعرفها ; verbe ; a1-10-3ref ; kan.كن.p+3ref.عرف.r+ha.ها.o ; je la connais
ma_fhemthach ; ما فهمتهاش ; verbe ; a2-29-fhem ; - ; je ne l’ai pas comprise
be3naha ; بعناها ; verbe ; a2-19-ba3 ; be3.بع.r+na.نا.s+ha.ها.o ; nous l’avons vendue
klaha ; كلاها ; verbe ; a1-04-kla ; kla.كلا.r+ha.ها.o ; il l’a mangée
n7eTTha ; نحطّها ; verbe ; a2-24-7ett ; n.ن.p+7eTT.حطّ.r+ha.ها.o ; je la mets
ma_ghadich_y9eblouh ; ما غاديش يقبلوه ; verbe ; - ; - ; ils ne vont pas l’accepter
nsem3ou ; نسمعو ; verbe ; a2-30-sme3 ; n.ن.p+sem3.سمع.r+ou.و.s ; écouter (nous)
ma_kanhDerch ; ما كنهدرش ; verbe ; a1-01-hder ; - ; je ne parle pas
kayberzeTni ; كيبرزطني ; verbe ; b1-42-kanberzet ; kay.كي.p+berzeT.برزط.r+ni.ني.o ; il me dérange
lghaleT ; الغالط ; adjectif ; b1-42-ghalet ; l.ال.a+ghaleT.غالط.r ; celui qui a tort
m3eSSbin ; معصّبين ; adjectif ; b1-42-m3esseb ; - ; énervés
fhemtini ; فهمتيني ; verbe ; a2-29-fhem ; fhem.فهم.r+ti.تي.s+ni.ني.o ; tu m’as compris
kayjib ; كيجيب ; verbe ; a2-17-jab ; kay.كي.p+jib.جيب.r ; il amène
ghadi_ttbeddel ; غادي تتبدّل ; verbe ; b1-37-tbeddel ; - ; elle va changer
kanjiw ; كنجيو ; verbe ; a1-05-ja ; kan.كن.p+ji.جي.r+w.و.s ; nous venons
3yiti ; عييتي ; verbe ; - ; 3yi.عيي.r+ti.تي.s ; tu es fatigué
Toumoubilat ; طوموبيلات ; nom ; a1-16-tomobil ; - ; des voitures
ghadi_yweSSelhoum ; غادي يوصّلهم ; verbe ; - ; - ; il va les conduire
ghadi_ychreb ; غادي يشرب ; verbe ; a1-03-chreb ; - ; il va boire
9ahwti ; قهوتي ; nom ; a1-03-9ahwa ; 9ahwt.قهوت.r+i.ي.o ; mon café
kaytsaraw ; كيتساراو ; verbe ; a2-30-ntsara ; kay.كي.p+tsara.تسارا.r+w.و.s ; ils se promènent
l9hawi ; القهاوي ; nom ; a1-03-9ahwa ; l.ال.a+9hawi.قهاوي.r ; les cafés
3amrin ; عامرين ; adjectif ; - ; - ; pleins
ghadi_y7eTTou ; غادي يحطّو ; verbe ; a2-24-7ett ; - ; ils vont mettre
ghadi_y7eTTouha ; غادي يحطّوها ; verbe ; a2-24-7ett ; - ; ils vont la mettre
moul_TTaksi ; مول الطاكسي ; expression ; - ; - ; le chauffeur de taxi
parking ; پاركينڭ ; nom ; - ; - ; un parking
nkounou ; نكونو ; verbe ; a1-02-kan ; n.ن.p+koun.كون.r+ou.و.s ; que nous soyons
SSouja ; الصوجا ; nom ; - ; - ; le soja
y5ser ; يخسر ; verbe ; - ; y.ي.p+5ser.خسر.r ; se gâter
l2aTlaSi ; الأطلسي ; adjectif ; - ; - ; atlantique
nglaza ; نڭلازا ; adjectif ; - ; - ; anglais
y9der_ykoun ; يقدر يكون ; expression ; - ; - ; peut-être que
ghwat ; غوات ; nom ; b1-52-ghwat ; - ; cris
kamal ; كمال ; nom ; - ; - ; Kamal
9ader ; قادر ; adjectif ; - ; - ; capable
kan3refou ; كنعرفو ; verbe ; a1-10-3ref ; kan.كن.p+3ref.عرف.r+ou.و.o ; je le connais
me3na ; معنى ; nom ; a2-29-m3na ; - ; sens
ma_3endouch ; ما عندوش ; expression ; - ; - ; il n’a pas
louTilat ; لوطيلات ; nom ; a1-10-outil ; - ; les hôtels
''')
u.verbe('dafe3','dafe3','دافع',['défendre (avec 3la)'],('a2-26-projets',1,0),([('7awel','dafe3'),('7awl','daf3')],[('حاول','دافع')]),conj(['défends','défends','défend','défendons','défendez','défendent'],'défendu','défendre'),'regulier','words:daf3','La source donne daf3, daf3t, ydaf3 et tdaf3 ; les autres formes suivent le modèle de 7awel. La personne ou l’idée défendue vient après 3la.',[
 "kandafe3 3la ra2yi. || Je défends|1 |2mon avis.",
 "nadia daf3at 3la jjiran. || Nadia| a défendu| |les voisins.",
 "7na kandaf3ou 3la l7ouma. || Nous,| nous défendons| |le quartier.",
 "3lach ma_dafe3tich 3la Sa7bek? || Pourquoi| n’as-tu pas défendu| |ton ami ?",
 "lmou7ami kaydafe3 3la nnas. || L’avocat| défend| |les gens.",
 "ghadi_ndafe3 3la l5ouTTa. || Je vais défendre| |le plan.",
 "ma_kandafe3ch 3la lghaleT! || Je ne défends pas| |celui qui a tort !",
 "dafe3{défends#verbe@b2-63-dafe3} 3la ra2yek! || Défends| |ton avis !"])
u.verbe('tna9ech','tna9ech','تناقش',['débattre, discuter (avec m3a)'],('b1-42-excuses',1,0),([('tSale7','tna9ech'),('tSal7','tna9ch')],[('تصالح','تناقش')]),conj(['débats','débats','débat','débattons','débattez','débattent'],'débattu','débattre'),'regulier','words:tna9ch','La source donne ntna9ch et tna9ch ; les autres formes suivent le modèle de tSale7. tna9ech m3a : débattre avec quelqu’un ; f ou 3la annoncent le sujet. Sans m3a, pour un sujet, tu connais aussi kanna9ech.',[
 "bghit ntna9ech m3ak. || Je veux| débattre| avec toi.",
 "tna9echna f had lmawDou3 lbare7. || Nous avons débattu| de| ce| sujet| hier.",
 "kaytna9chou koul_nhar f l9ahwa. || Ils débattent| chaque jour| au| café.",
 "ma_kantna9echch m3a chi wa7ed m3eSSeb. || Je ne débats pas| avec|2,3 quelqu’un| d’énervé.",
 "salma tna9chat m3a lmoudir. || Salma| a débattu| avec| le directeur.",
 "yallah ntna9chou bla ghwat! || Allez,| débattons| sans| crier !",
 "wach tna9echti m3ahoum? || Est-ce que| tu as débattu| avec eux ?",
 "ghadi_ntna9ech m3ahoum ghedda. || Je vais débattre| avec eux| demain."])

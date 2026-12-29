import re
from comp import *
u=Unite('b2-74-musique',('b2-74',)); u.theme='culture'
N=u.nom
u.defs('''
nou3 ; نوع ; nom ; nou3 ; - ; un genre
nnou3 ; النوع ; nom ; nou3 ; - ; le genre
2ala ; آلة ; nom ; 2ala ; - ; un instrument
l2ala ; الآلة ; nom ; 2ala ; - ; l’instrument
mousi9i ; موسيقي ; nom ; mousi9i ; - ; un musicien
lmousi9i ; الموسيقي ; nom ; mousi9i ; - ; le musicien
lmousi9iyin ; الموسيقيين ; nom ; mousi9i ; - ; les musiciens
moughenniya ; مغنّية ; nom ; moughenniya ; - ; une chanteuse
lmoughenniya ; المغنّية ; nom ; moughenniya ; - ; la chanteuse
mawhiba ; موهبة ; nom ; mawhiba ; - ; un talent
lmawhiba ; الموهبة ; nom ; mawhiba ; - ; le talent
fer9a ; فرقة ; nom ; fer9a ; - ; un groupe
lfer9a ; الفرقة ; nom ; fer9a ; - ; le groupe
moufeDDel ; مفضّل ; adjectif ; moufeddel ; - ; préféré
lmoufeDDel ; المفضّل ; adjectif ; moufeddel ; - ; préféré
moufeDDla ; مفضّلة ; adjectif ; moufeddel ; - ; préférée
lmoufeDDla ; المفضّلة ; adjectif ; moufeddel ; - ; préférée
m3riD_fenni ; معرض فنّي ; expression ; m3rid ; - ; une exposition d’art
lm3riD ; المعرض ; nom ; m3rid ; - ; l’exposition
lm3riD_lfenni ; المعرض الفنّي ; expression ; m3rid ; - ; l’exposition d’art
chi3r ; شعر ; nom ; chi3r ; - ; de la poésie
chchi3r ; الشعر ; nom ; chi3r ; - ; la poésie
jew ; جوّ ; nom ; jew ; - ; une ambiance
ljew ; الجوّ ; nom ; jew ; - ; l’ambiance
kamanja ; كمنجة ; nom ; kamanja ; - ; un violon
lkamanja ; الكمنجة ; nom ; kamanja ; - ; le violon
katib ; كاتب ; nom ; katib ; - ; un écrivain
lkatib ; الكاتب ; nom ; katib ; - ; l’écrivain
rra9S ; الرقص ; nom ; ra9s ; - ; la danse
ta9afa_3amma ; ثقافة عامّة ; expression ; ta9afa-3amma ; - ; de la culture générale
tta9afa_l3amma ; الثقافة العامّة ; expression ; ta9afa-3amma ; - ; la culture générale
lhawiya_tta9afiya ; الهويّة الثقافية ; expression ; hawiya ; - ; l’identité culturelle
zid_f_SSout ; زيد ف الصوت ; expression ; zid-f-ssout ; - ; monte le son
zidi_f_SSout ; زيدي ف الصوت ; expression ; zid-f-ssout ; - ; monte le son, à une femme
nzid_f_SSout ; نزيد ف الصوت ; expression ; zid-f-ssout ; - ; monter le son, avec « je »
tzid_f_SSout ; تزيد ف الصوت ; expression ; zid-f-ssout ; - ; monter le son, avec « tu »
a7wach ; أحواش ; nom ; a7wach ; - ; l’ahwach
bendir ; بندير ; nom ; bendir ; - ; un bendir
lbendir ; البندير ; nom ; bendir ; - ; le bendir
tbewrecht ; تبورشت ; verbe ; tbewrecht ; - ; j’ai eu des frissons
kantbewrech ; كنتبورش ; verbe ; tbewrecht ; - ; j’ai des frissons
ntbewrech ; نتبورش ; verbe ; tbewrecht ; - ; avoir des frissons, avec « je »
2i9a3 ; إيقاع ; nom ; 2i9a3 ; - ; un rythme
l2i9a3 ; الإيقاع ; nom ; 2i9a3 ; - ; le rythme
mehrajan ; مهرجان ; nom ; mehrajan ; - ; un festival
lmehrajan ; المهرجان ; nom ; mehrajan ; - ; le festival
idir ; إيدير ; nom ; - ; - ; Idir
kat5ellini ; كتخلّيني ; verbe ; 5ella ; kat5elli.كتخلّي.r+ni.ني.o ; elle me fait, elle me laisse
kay5ellini ; كيخلّيني ; verbe ; 5ella ; kay5elli.كيخلّي.r+ni.ني.o ; il me fait, il me laisse
kay5ellina ; كيخلّينا ; verbe ; 5ella ; kay5elli.كيخلّي.r+na.نا.o ; il nous fait, il nous laisse
kat5ellina ; كتخلّينا ; verbe ; 5ella ; kat5elli.كتخلّي.r+na.نا.o ; elle nous fait, elle nous laisse
kay5ellih ; كيخلّيه ; verbe ; 5ella ; kay5elli.كيخلّي.r+h.ه.o ; il le fait, il le laisse
kat5ellik ; كتخلّيك ; verbe ; 5ella ; kat5elli.كتخلّي.r+k.ك.o ; elle te fait, elle te laisse
kay5ellik ; كيخلّيك ; verbe ; 5ella ; kay5elli.كيخلّي.r+k.ك.o ; il te fait, il te laisse
ma_kay5ellinich ; ما كيخلّينيش ; verbe ; 5ella ; - ; il ne me laisse pas
5ellaha ; خلّاها ; verbe ; 5ella ; 5ella.خلّا.r+ha.ها.o ; il l’a fait, il l’a laissée
3mer ; عمر ; nom ; - ; - ; l’âge de
Sa7afi ; صحافي ; nom ; a2-28-sa7afi ; - ; un journaliste
SSa7afi ; الصحافي ; nom ; a2-28-sa7afi ; - ; le journaliste
b_nnisba_liya ; ب النسبة ليّا ; expression ; - ; - ; pour moi
bkaw ; بكاو ; verbe ; b1-51-bka ; - ; ils ont pleuré
mousi9a ; موسيقى ; nom ; a1-15-mousi9a ; - ; de la musique
akfes ; أكفس ; adjectif ; - ; - ; le pire, la pire
3reftha ; عرفتها ; verbe ; a1-10-3ref ; 3reft.عرفت.r+ha.ها.o ; je l’ai connue
ma_yetchaf ; ما يتشاف ; expression ; - ; - ; de quoi voir
5rin ; خرين ; adjectif ; - ; - ; d’autres
2alat ; آلات ; nom ; 2ala ; - ; des instruments
bladou ; بلادو ; nom ; - ; blad.بلاد.r+ou.و.o ; son pays
mounasiba ; مناسبة ; adjectif ; - ; - ; qui convient
cha3iri ; شاعري ; adjectif ; - ; - ; poétique
ma_ndir ; ما ندير ; expression ; - ; - ; à faire
lmout3ellimin ; المتعلّمين ; nom ; - ; - ; les personnes instruites
men_b3id ; من بعيد ; expression ; b2-73-men-b3id ; - ; de loin
ntwaSlou ; نتواصلو ; verbe ; - ; ntwaSl.نتواصل.r+ou.و.s ; communiquer, avec « nous »
2ichara ; إشارة ; nom ; - ; - ; signal
ma_3endi ; ما عندي ; expression ; - ; - ; je n’ai
S7ab ; صحاب ; nom ; - ; - ; des amis
Soutou ; صوتو ; nom ; a1-14-sout ; Sout.صوت.r+ou.و.o ; sa voix
Telle3 ; طلّع ; verbe ; - ; - ; monte (quelque chose)
n9iya ; نقية ; adjectif ; - ; - ; propre
doum ; دوم ; autre ; - ; - ; doum (le son grave du tambour)
tak ; تاك ; autre ; - ; - ; tak (le son aigu du tambour)
ghadi_yghenni ; غادي يغنّي ; verbe ; a1-15-kanghenni ; - ; il va chanter
ghenna ; غنّا ; verbe ; a1-15-kanghenni ; - ; il a chanté
ghenniti ; غنّيتي ; verbe ; a1-15-kanghenni ; - ; tu as chanté
kan7tarmou ; كنحترمو ; verbe ; - ; kan7tarm.كنحترم.r+ou.و.o ; je le respecte
kanSeffe9 ; كنصفّق ; verbe ; b1-60-seffe9 ; - ; j’applaudis
katSeffe9 ; كتصفّق ; verbe ; b1-60-seffe9 ; - ; tu applaudis
kanebki ; كنبكي ; verbe ; b1-51-bka ; - ; je pleure
kanhDrou ; كنهضرو ; verbe ; a1-01-hder ; - ; nous parlons
kayseknou ; كيسكنو ; verbe ; a1-07-sken ; - ; ils habitent
kayTfiw ; كيطفيو ; verbe ; b1-56-tfa ; - ; ils éteignent
nensaw ; ننساو ; verbe ; a2-35-nsa ; - ; oublier, avec « nous »
nsme3ou ; نسمعو ; verbe ; a2-30-sme3 ; - ; écoutons
sektat ; سكتات ; verbe ; b1-38-sket ; - ; elle s’est tue
tbewrchat ; تبورشات ; verbe ; tbewrecht ; - ; elle a eu des frissons
tebki ; تبكي ; verbe ; b1-51-bka ; - ; pleurer, avec « elle »
wellef ; ولّف ; verbe ; - ; - ; il s’est habitué à
yD7ek ; يضحك ; verbe ; b1-51-d7ek ; - ; rire, avec « il »
Sde9 ; صدق ; verbe ; b2-73-sde9 ; - ; en fait, c’était
5ellatni ; خلّاتني ; verbe ; 5ella ; 5ellat.خلّات.r+ni.ني.o ; elle m’a fait, elle m’a laissé
nchT7ou ; نشطحو ; verbe ; - ; nchT7.نشطح.r+ou.و.s ; danser, avec « nous »
ychT7ou ; يشطحو ; verbe ; - ; ychT7.يشطح.r+ou.و.s ; danser, avec « ils »
ychTe7 ; يشطح ; verbe ; - ; - ; danser, avec « il »
nebki ; نبكي ; verbe ; b1-51-bka ; - ; pleurer, avec « je »
ybkiw ; يبكيو ; verbe ; b1-51-bka ; - ; pleurer, avec « ils »
kanDreb ; كنضرب ; verbe ; - ; - ; je frappe, je joue (d’un tambour)
kayDreb ; كيضرب ; verbe ; - ; - ; il frappe, il joue (d’un tambour)
waS3a ; واسعة ; adjectif ; - ; - ; vaste
lpyanou ; البيانو ; nom ; a2-30-pyanou ; - ; le piano
tilila ; تيليلا ; nom ; - ; - ; Tilila
warzazat ; ورزازات ; nom ; - ; - ; Ouarzazate
jjaz ; الجاز ; nom ; - ; - ; le jazz
brahim ; براهيم ; nom ; - ; - ; Brahim
''')
u.verbe('3zef','3zef','عزف',['jouer (d’un instrument, avec 3la)'],('a2-28-travail',0,0),([('kteb','3zef'),('ketb','3ezf'),('ktb','3zf')],[('كتب','عزف')]),conj(['joue','joues','joue','jouons','jouez','jouent'],'joué','jouer'),'regulier','sentences.csv:2651','La source donne kan3zef et y3zef ; les autres formes suivent le modèle de kteb.',[
 "kan3zef 3la lpyanou. || Je joue| du| piano.",
 "idir kay3zef 3la lkamanja. || Idir| joue| du| violon.",
 "wach kat3zef 3la chi 2ala? || Est-ce que| tu joues| d’|3 un |4instrument ?",
 "ma_kan3zefch 3la lgitar. || Je ne joue pas| de| la guitare.",
 "nadia 3ezfat m3a lfer9a. || Nadia| a joué| avec| le groupe.",
 "lmousi9iyin 3ezfou llil kamel. || Les musiciens| ont joué|3 toute |2la nuit.",
 "ghadi_n3zef f lmehrajan! || Je vais jouer| au| festival !",
 "3zef chi 7aja, 3afak! || Joue|1,2 quelque chose,| s’il te plaît !"])
u.verbe('5ella','5ella','خلّى',['laisser ; faire (avec un autre verbe : faire pleurer)'],('a2-36-bilan',1,0),([('well','5ell')],[('ولّ','خلّ')]),conj(['laisse','laisses','laisse','laissons','laissez','laissent'],'laissé','laisser'),'defectueux',None,'Formes d’après le modèle de wella.',[
 "had l2oughniya kat5ellini nchTe7. || Cette| chanson| me fait| danser.",
 "l2i9a3 kay5elli nnas ychT7ou. || Le rythme|1,3 fait danser|2 les gens.",
 "5ellit lbendir f ddar. || J’ai laissé| le bendir| à| la maison.",
 "salma 5ellat adam yghenni. || Salma| a laissé| Adam| chanter.",
 "ma_5ellitch SSout mjehhed. || Je n’ai pas laissé| le son| fort.",
 "ghadi_n5elli lkamanja hna. || Je vais laisser| le violon| ici.",
 "nnas 5ellaw lblaSa n9iya. || Les gens| ont laissé| l’endroit| propre.",
 "wach 5elliti ttiki 3end idir? || Est-ce que| tu as laissé| le billet| chez| Idir ?"])

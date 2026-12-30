import re
from comp import *
u=Unite('b2-65-convaincre',('b2-65',)); u.theme='argumentation'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
N('mital','متال','mital','exemple','l’exemple')
N('waD3','وضع','wad3','situation','la situation')
N('Tari9a','طريقة','tari9a','manière','la manière')
N('chaja3a','شجاعة','chaja3a','courage','le courage')
N('9oudra','قدرة','9oudra','capacité','la capacité')
N('maw9if','موقف','maw9if','position','la position')
N('moula7aDa','مولاحظة','mola7ada','remarque','la remarque')
N('moula7aDat','مولاحظات','mola7ada','remarques','les remarques')
u.defs('''
koun ; كون ; connecteur ; - ; - ; si (irréel)
koun_ghir ; كون غير ; connecteur ; koun-ghir ; - ; si seulement
beSSe77 ; بالصحّ ; adverbe ; besse77 ; - ; vraiment, c’est vrai
jiddi ; جدّي ; adjectif ; jiddi ; - ; sérieux
jiddiya ; جدّية ; adjectif ; jiddi ; - ; sérieuse
m3ewwel ; معوّل ; adjectif ; m3ewwel ; - ; qui compte faire
m3ewwla ; معوّلة ; adjectif ; m3ewwel ; - ; qui compte faire (elle)
m3ewwlin ; معوّلين ; adjectif ; m3ewwel ; - ; qui comptent faire
ma_m3ewwelch ; ما معوّلش ; adjectif ; m3ewwel ; - ; qui ne compte pas faire
ma_m3ewwlinch ; ما معوّلينش ; adjectif ; m3ewwel ; - ; qui ne comptent pas faire
koun_kount_f_blaStek ; كون كنت ف بلاصتك ; expression ; koun-kount-f-blastek ; - ; si j’étais à ta place
men_wijhat_nnaDar ; من وجهة النضر ; expression ; wijhat-nadar ; - ; du point de vue
wijhat_naDar ; وجهة نضر ; expression ; wijhat-nadar ; - ; un point de vue
wijhat_nnaDar ; وجهة النضر ; expression ; wijhat-nadar ; - ; le point de vue
koun_3la_ya9in ; كون على يقين ; expression ; koun-3la-ya9in ; - ; sois sûr
kouni_3la_ya9in ; كوني على يقين ; expression ; koun-3la-ya9in ; - ; sois sûre
kounou_3la_ya9in ; كونو على يقين ; expression ; koun-3la-ya9in ; - ; soyez sûrs
dir_f_balek ; دير ف بالك ; expression ; dir-f-balek ; - ; dis-toi bien
diri_f_balek ; ديري ف بالك ; expression ; dir-f-balek ; - ; dis-toi bien (à une femme)
dirou_f_balkoum ; ديرو ف بالكم ; expression ; dir-f-balek ; - ; dites-vous bien
machi_b_DDaroura ; ماشي بالضرورة ; adverbe ; machi-b-ddaroura ; - ; pas forcément
walaw ; ولو ; connecteur ; walaw ; - ; ne serait-ce que
mya_f_lmya ; مية ف المية ; expression ; mya-f-lmya ; - ; à cent pour cent
f_kelma_we7da ; ف كلمة وحدة ; expression ; f-kelma-we7da ; - ; en un mot
sir_3la_llah ; سير على الله ; expression ; sir-3la-llah ; - ; allez, lance-toi
siri_3la_llah ; سيري على الله ; expression ; sir-3la-llah ; - ; allez, lance-toi (à une femme)
wella_bl_a7ra ; ولّا بالأحرى ; connecteur ; bl-a7ra ; - ; ou plutôt
kount_f_blaStek ; كنت ف بلاصتك ; expression ; - ; - ; j’étais à ta place
yassin ; ياسين ; nom ; - ; - ; Yassine
5adija ; خديجة ; nom ; - ; - ; Khadija
l7sen ; الحسن ; nom ; - ; - ; Lahcen
f_ssetta_d_SSba7 ; ف الستّة د الصباح ; expression ; a1-04-setta ; - ; à six heures du matin
f_ssetta ; ف الستّة ; expression ; a1-04-setta ; - ; à six heures
f_ssetta_w_neSS ; ف الستّة ونصّ ; expression ; a1-04-setta ; - ; à six heures et demie
f_tmenya ; ف التمنية ; expression ; - ; - ; à huit heures
me7loula ; محلولة ; adjectif ; a1-07-7ell ; me7loul.محلول.r+a.ة.s ; ouverte
mwalin_TTaksiyat ; موالين الطاكسيات ; expression ; - ; - ; les chauffeurs de taxi
kaykounou ; كيكونو ; verbe ; a1-02-kan ; kay.كي.p+koun.كون.r+ou.و.s ; ils sont (d’habitude)
nfesser ; نفسّر ; verbe ; b1-62-fesser ; n.ن.p+fesser.فسّر.r ; expliquer (moi)
9ne3ni ; قنعني ; verbe ; 9ne3 ; 9ne3.قنع.r+ni.ني.o ; convaincs-moi
9ne3tini ; قنعتيني ; verbe ; 9ne3 ; 9ne3.قنع.r+ti.تي.s+ni.ني.o ; tu m’as convaincu
9ne3tek ; قنعتك ; verbe ; 9ne3 ; 9ne3.قنع.r+t.ت.s+ek.ك.o ; je t’ai convaincu
9en3atni ; قنعاتني ; verbe ; 9ne3 ; 9en3.قنع.r+at.ات.s+ni.ني.o ; elle m’a convaincu
n9en3ek ; نقنعك ; verbe ; 9ne3 ; n.ن.p+9en3.قنع.r+ek.ك.o ; te convaincre
n9en3ou ; نقنعو ; verbe ; 9ne3 ; n.ن.p+9en3.قنع.r+ou.و.o ; le convaincre
t9ne3ni ; تقنعني ; verbe ; 9ne3 ; t.ت.p+9ne3.قنع.r+ni.ني.o ; me convaincre
ma_9ne3nich ; ما قنعنيش ; verbe ; 9ne3 ; - ; ça ne m’a pas convaincu
ma_chrebtch ; ما شربتش ; verbe ; a1-03-chreb ; - ; je n’ai pas bu
kayjriw ; كيجريو ; verbe ; a2-31-jri ; kay.كي.p+jri.جري.r+w.و.s ; ils courent
kayjri ; كيجري ; verbe ; a2-31-jri ; kay.كي.p+jri.جري.r ; il court
7da_lb7er ; حدا البحر ; expression ; a1-05-b7er ; - ; au bord de la mer
ma_nebda ; ما نبدا ; verbe ; a1-12-kanbda ; - ; que je commence
be3dha ; بعدها ; adverbe ; - ; - ; après
kent ; كنت ; verbe ; a1-02-kan ; - ; j’étais
kenti ; كنتي ; verbe ; a1-02-kan ; - ; tu étais
l5emsin ; الخمسين ; nombre ; - ; l.ال.a+5emsin.خمسين.r ; les cinquante
la5ra ; لاخرى ; adjectif ; a2-17-ou5ra ; - ; l’autre, les autres
lmya ; المية ; nombre ; a2-19-mya ; - ; cent
fe9t ; فقت ; verbe ; a1-12-fa9 ; fe9.فق.r+t.ت.s ; je me suis réveillé
m3ak ; معاك ; preposition ; a1-02-m3a ; m3a.معا.r+k.ك.o ; avec toi
kay7seb ; كيحسب ; verbe ; - ; kay.كي.p+7seb.حسب.r ; il compte
koulhoum ; كلّهم ; pronom ; - ; koul.كلّ.r+houm.هم.o ; tous
ma_klitch ; ما كليتش ; verbe ; a1-04-kla ; - ; je n’ai pas mangé
ma_jitich ; ما جيتيش ; verbe ; a1-05-ja ; - ; tu n’es pas venu
ma_kountch_ghadi ; ما كنتش غادي ; expression ; b2-64-kount-ghadi ; - ; je n’allais pas
kounti_ghadi ; كنتي غادي ; expression ; b2-64-kount-ghadi ; - ; tu allais
kan_ghadi ; كان غادي ; expression ; b2-64-kount-ghadi ; - ; il allait
kan_3endi ; كان عندي ; expression ; - ; - ; j’avais
kan_3endna ; كان عندنا ; expression ; - ; - ; nous avions
ma_kanch ; ما كانش ; verbe ; a1-02-kan ; - ; il n’y avait pas
hDert ; هضرت ; verbe ; a1-01-hder ; hDer.هضر.r+t.ت.s ; j’ai parlé
wellit ; ولّيت ; verbe ; a2-36-wella ; - ; je suis devenu
ghadi_ndirha ; غادي نديرها ; verbe ; a1-01-dar ; - ; je vais la faire
y7ell ; يحلّ ; verbe ; a1-07-7ell ; y.ي.p+7ell.حلّ.r ; ouvrir, avec « il »
9dert ; قدرت ; verbe ; b1-40-9der ; 9der.قدر.r+t.ت.s ; j’ai pu
nhDerou ; نهضرو ; verbe ; a1-01-hder ; n.ن.p+hDer.هضر.r+ou.و.s ; parler, avec « nous »
ma_tDe7ekch ; ما تضحكش ; verbe ; a2-18-d7ekt ; - ; ne ris pas
ma_m9tan3ach ; ما مقتنعاش ; adjectif ; b1-39-m9tane3 ; - ; pas convaincue
m9tan3in ; مقتنعين ; adjectif ; b1-39-m9tane3 ; m9tan3.مقتنع.r+in.ين.s ; convaincus
9ne3ek ; قنعك ; verbe ; 9ne3 ; 9ne3.قنع.r+ek.ك.o ; il t’a convaincu
ma_9der ; ما قدر ; verbe ; b1-40-9der ; - ; n’a pas pu
y9ne3ni ; يقنعني ; verbe ; 9ne3 ; y.ي.p+9ne3.قنع.r+ni.ني.o ; me convaincre, avec « il »
ghadi_t7ell ; غادي تحلّ ; verbe ; a1-07-7ell ; - ; tu vas ouvrir
mwellfin ; مولّفين ; adjectif ; a2-36-mwellef ; mwellf.مولّف.r+in.ين.s ; habitués
kayfeTrou ; كيفطرو ; verbe ; a1-08-fter ; kay.كي.p+feTr.فطر.r+ou.و.s ; ils prennent le petit-déjeuner
ghadi_yfi9 ; غادي يفيق ; verbe ; a1-12-fa9 ; - ; il va se réveiller
kseksou ; كسكسو ; nom ; - ; - ; le couscous
ghadi_nechri ; غادي نشري ; verbe ; a1-04-chra ; - ; je vais acheter
ghadi_nreddha ; غادي نردّها ; verbe ; b1-45-redd ; - ; je vais la rendre
tnej7i ; تنجحي ; verbe ; a2-29-nje7 ; t.ت.p+nej7.نجح.r+i.ي.s ; réussir, avec « tu »
tnej7ou ; تنجحو ; verbe ; a2-29-nje7 ; t.ت.p+nej7.نجح.r+ou.و.s ; réussir, avec « vous »
Segt ; صڭت ; verbe ; a2-26-kansoug ; Seg.صڭ.r+t.ت.s ; j’ai conduit
b_SSara7a ; ب الصراحة ; adverbe ; - ; - ; franchement
3aDim ; عضيم ; adjectif ; - ; - ; magnifique
ndirouha ; نديروها ; verbe ; a1-01-dar ; n.ن.p+dir.دير.r+ou.و.s+ha.ها.o ; que nous la fassions
n7tafel ; نحتافل ; verbe ; b1-48-7tafel ; n.ن.p+7tafel.حتافل.r ; fêter, avec « je »
mberrin ; مبرّرين ; adjectif ; - ; - ; justifiés
ngelsou ; نڭلسو ; verbe ; a2-18-gles ; n.ن.p+gels.ڭلس.r+ou.و.s ; rester, avec « nous »
nt3echchaw ; نتعشّاو ; verbe ; - ; n.ن.p+t3echcha.تعشّا.r+w.و.s ; dîner, avec « nous »
b_lmounasaba ; بالمناسبة ; adverbe ; b1-61-bl-mounasaba ; - ; au fait
koulkoum ; كلّكم ; pronom ; - ; koul.كلّ.r+koum.كم.o ; vous tous
2annani ; أنّني ; connecteur ; - ; - ; que je
5ellitek ; خلّيتك ; verbe ; - ; 5elli.خلّي.r+t.ت.s+ek.ك.o ; je t’ai laissé
TTeyyara ; الطيّارة ; nom ; a1-16-tiyyara ; - ; l’avion
nata2ij ; نتائج ; nom ; a2-29-natija ; - ; des résultats
3eksiya ; عكسية ; adjectif ; - ; - ; contraires
fTour ; فطور ; nom ; a1-08-ftour ; - ; petit-déjeuner
''')
u.verbe('9ne3','9ne3','قنع',['convaincre'],('a2-30-loisirs',0,0),([('sme3','9ne3'),('sem3','9en3'),('sm3','9n3')],[('سمع','قنع')]),conj(['convaincs','convaincs','convainc','convainquons','convainquez','convainquent'],'convaincu','convaincre'),'regulier','words:9ne3','La source donne 9ne3, 9ne3t, 9en3at et kan9ne3 ; les autres formes suivent le modèle de sme3.',[
 "9ne3tini! || Tu m’as convaincu !",
 "9ne3t l7sen y7ell bekri. || J’ai convaincu| Lahcen| d’ouvrir| tôt.",
 "ghadi_n9ne3 5adija. || Je vais convaincre| Khadija.",
 "adam 9ne3 jjiran. || Adam| a convaincu| les voisins.",
 "had lfikra 9en3atni. || Cette| idée| m’a convaincu.",
 "ma_9ne3nich, sme7_liya. || Ça ne m’a pas convaincu,| pardon.",
 "9dert n9en3ek? || J’ai réussi| à te convaincre ?",
 "7na 9ne3na nnas b lmital. || Nous,| nous avons convaincu| les gens| par| l’exemple."])
u.verbe('fekker','fekker','فكّر',['réfléchir, penser (à, avec f)'],('a1-14-telephone',0,0),([('3eyyeT','fekker'),('3eyyT','fekkr')],[('عيّط','فكّر')]),conj(['réfléchis','réfléchis','réfléchit','réfléchissons','réfléchissez','réfléchissent'],'réfléchi','réfléchir'),'regulier','sentences.csv:2849','La source donne fekker, fekkert et nfekker ; les autres formes suivent le modèle de 3eyyeT. Avec un pronom, fekker veut aussi dire « rappeler » : fekkerni, « rappelle-moi ».',[
 "fekkert f lfikra dyalek. || J’ai réfléchi| à|3 ton |2idée.",
 "fekker{réfléchis#verbe@b2-65-fekker} mezyan! || Réfléchis| bien !",
 "l7sen kayfekker f lflous. || Lahcen| pense| à| l’argent.",
 "f ach katfekker? ||0,1 À quoi| penses-tu ?",
 "ghadi_nfekker f had lmouchkil. || Je vais réfléchir| à| ce| problème.",
 "nadia fekkrat f koulchi. || Nadia| a pensé| à| tout.",
 "ma_fekkertch f ttaman. || Je n’ai pas pensé| au| prix.",
 "fekkrou, w men_be3d nhDerou. || Réfléchissez,| et| ensuite| nous parlerons."])

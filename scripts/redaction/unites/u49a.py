from comp import *
u=Unite('b1-49-mariage',('b1-49',)); u.theme='mariage'
N=u.nom
N('5atem','خاتم','5atem','bague','la bague')
N('Sda9','صداق','sda9','dot','la dot')
N('tekchiTa','تكشيطة','tekchita','takchita','la takchita')
N('neggafa','نڭّافة','neggafa','neggafa','la neggafa')
N('makyaj','ماكياج','lmakyaj','maquillage','le maquillage')
N('Taloun','طالون','taloun','talon','le talon')
N('Terbouch','طربوش','terbouch','fez','le fez')
N('kousTim','كوسطيم','koustim','costume','le costume')
N('taj','تاج','taj','couronne','la couronne')
N('2amira','أميرة','2amira','princesse','la princesse')
N('3emmariya','عمّارية','3emmariya','amariya','l’amariya')
N('jew9','جوق','jew9','orchestre','l’orchestre')
N('triTour','تريتور','tritour','traiteur','le traiteur')
N('9a3a','قاعة','9a3a','salle','la salle')
N('mejmou3a','مجموعة','mejmou3a','groupe','le groupe')
N('nsab','نساب','nsab','belle-famille','la belle-famille')
N('Tla9','طلاق','tla9','divorce','le divorce')
N('7bib','حبيب','7bibi','bien-aimé','le bien-aimé')
u.defs('''
l3doul ; العدول ; nom ; 3adoul ; l.ال.a+3doul.عدول.r ; les adouls
zgharit ; زغاريت ; nom ; zgharit ; - ; youyous
zzgharit ; الزغاريت ; nom ; zgharit ; z.ال.a+zgharit.زغاريت.r ; les youyous
dfou3 ; دفوع ; nom ; dfou3 ; - ; cadeaux à la mariée
ddfou3 ; الدفوع ; nom ; dfou3 ; d.ال.a+dfou3.دفوع.r ; les cadeaux à la mariée
walidin ; والدين ; nom ; walidin ; - ; parents
lwalidin ; الوالدين ; nom ; walidin ; l.ال.a+walidin.والدين.r ; les parents
walidik ; والديك ; nom ; walidin ; walidi.والدي.r+k.ك.o ; tes parents
me5Toub ; مخطوب ; adjectif ; me5toub ; - ; fiancé
me5Touba ; مخطوبة ; adjectif ; me5toub ; me5Toub.مخطوب.r+a.ة.s ; fiancée
me5Toubin ; مخطوبين ; adjectif ; me5toub ; me5Toub.مخطوب.r+in.ين.s ; fiancés
nlghi ; نلغي ; verbe ; nlghi ; n.ن.p+lghi.لغي.r ; annuler, avec « je »
nlghiw ; نلغيو ; verbe ; nlghi ; n.ن.p+lghi.لغي.r+w.و.s ; annuler, avec « nous »
malaki ; ملكي ; adjectif ; malaki ; - ; royal
malakiya ; ملكية ; adjectif ; malaki ; malaki.ملكي.r+ya.ة.s ; royale
mTelle9 ; مطلّق ; adjectif ; mtelle9 ; - ; divorcé
mTell9a ; مطلّقة ; adjectif ; mtelle9 ; mTell9.مطلّق.r+a.ة.s ; divorcée
mTell9in ; مطلّقين ; adjectif ; mtelle9 ; mTell9.مطلّق.r+in.ين.s ; divorcés
7amla ; حاملة ; adjectif ; 7amla ; - ; enceinte
chher_l3sel ; شهر العسل ; expression ; chher-l3sel ; - ; lune de miel
sa3id ; سعيد ; adjectif ; sa3id ; - ; heureux
sa3ida ; سعيدة ; adjectif ; sa3id ; sa3id.سعيد.r+a.ة.s ; heureuse
7bibi ; حبيبي ; nom ; 7bibi ; 7bib.حبيب.r+i.ي.o ; mon cher, mon chéri
7bibti ; حبيبتي ; nom ; 7bibi ; 7bibt.حبيبت.r+i.ي.o ; ma chère, ma chérie
kan7ebbek ; كنحبّك ; verbe ; kan7ebbek ; kan.كن.p+7ebb.حبّ.r+ek.ك.o ; je t’aime
kan7ebbha ; كنحبّها ; verbe ; kan7ebbek ; kan.كن.p+7ebb.حبّ.r+ha.ها.o ; je l’aime
kay7ebbha ; كيحبّها ; verbe ; kan7ebbek ; kay.كي.p+7ebb.حبّ.r+ha.ها.o ; il l’aime
tekchiTat ; تكشيطات ; nom ; tekchita ; tekchiT.تكشيط.r+at.ات.s ; takchitas
5ouha ; خوها ; nom ; a1-02-5ouya ; 5ou.خو.r+ha.ها.o ; son frère, à elle
5tou ; ختو ; nom ; a1-02-5ti ; 5t.خت.r+ou.و.o ; sa sœur, à lui
3erssan ; عرسان ; nom ; a2-25-3ris ; - ; mariés
l3erssan ; العرسان ; nom ; a2-25-3ris ; l.ال.a+3erssan.عرسان.r ; les mariés
b3Diyathoum ; بعضياتهم ; pronom ; a1-15-ba3diyatna ; b3Diyat.بعضيات.r+houm.هم.o ; l’un l’autre, les uns les autres
katlebbesha ; كتلبّسها ; verbe ; a1-11-lbes ; kat.كت.p+lebbes.لبّس.r+ha.ها.o ; elle l’habille
katbeddel ; كتبدّل ; verbe ; a2-21-beddel ; kat.كت.p+beddel.بدّل.r ; elle change
kaySewwrou ; كيصوّرو ; verbe ; a1-02-tswira ; kay.كي.p+Sewwr.صوّر.r+ou.و.s ; ils filment
hezzouh ; هزّوه ; verbe ; - ; hezz.هزّ.r+ou.و.s+h.ه.o ; ils l’ont soulevé
hezzat ; هزّات ; verbe ; - ; hezz.هزّ.r+at.ات.s ; elle a pris, soulevé
hezzou ; هزّو ; verbe ; - ; hezz.هزّ.r+ou.و.s ; ils ont soulevé
ysaliw ; يساليو ; verbe ; a1-06-sala ; y.ي.p+sali.سالي.r+w.و.s ; ils finissent
nsali ; نسالي ; verbe ; a1-06-sala ; n.ن.p+sali.سالي.r ; je finis
nsaliw ; نساليو ; verbe ; a1-06-sala ; n.ن.p+sali.سالي.r+w.و.s ; nous finissons
7elwat ; حلوات ; nom ; a1-03-7elwa ; 7elw.حلو.r+at.ات.s ; gâteaux
l7elwat ; الحلوات ; nom ; a1-03-7elwa ; l.ال.a+7elw.حلو.r+at.ات.s ; les gâteaux
chafha ; شافها ; verbe ; a1-02-chaf ; chaf.شاف.r+ha.ها.o ; il l’a vue
3ejbatou ; عجباتو ; verbe ; - ; 3ejb.عجب.r+at.ات.s+ou.و.o ; elle lui a plu
ydewzou ; يدوّزو ; verbe ; a2-18-dewwezt ; y.ي.p+dewz.دوّز.r+ou.و.s ; ils passent (un moment)
dewwzou ; دوّزو ; verbe ; a2-18-dewwezt ; dewwz.دوّز.r+ou.و.s ; ils ont passé (un moment)
d5lat ; دخلات ; verbe ; a2-22-d5el ; d5l.دخل.r+at.ات.s ; elle est entrée
d5elt ; دخلت ; verbe ; a2-22-d5el ; d5el.دخل.r+t.ت.s ; je suis entré
d5lou ; دخلو ; verbe ; a2-22-d5el ; d5l.دخل.r+ou.و.s ; ils sont entrés
kaychT7ou ; كيشطحو ; verbe ; a1-15-kanchte7 ; kay.كي.p+chT7.شطح.r+ou.و.s ; ils dansent
katchTe7 ; كتشطح ; verbe ; a1-15-kanchte7 ; kat.كت.p+chTe7.شطح.r ; elle danse
chTe7na ; شطحنا ; verbe ; a1-15-kanchte7 ; chTe7.شطح.r+na.نا.s ; nous avons dansé
chTe7t ; شطحت ; verbe ; a1-15-kanchte7 ; chTe7.شطح.r+t.ت.s ; j’ai dansé
chTe7 ; شطح ; verbe ; a1-15-kanchte7 ; - ; il a dansé
chT7ou ; شطحو ; verbe ; a1-15-kanchte7 ; chT7.شطح.r+ou.و.s ; ils ont dansé
nfer7ou ; نفرحو ; verbe ; b1-43-fre7 ; n.ن.p+fer7.فرح.r+ou.و.s ; nous réjouir
tzewwjou ; تزوّجو ; verbe ; tzewwej ; tzewwj.تزوّج.r+ou.و.s ; ils se sont mariés
tzewwejti ; تزوّجتي ; verbe ; tzewwej ; tzewwej.تزوّج.r+ti.تي.s ; tu t’es marié
tla9aw ; تلاقاو ; verbe ; a1-06-tla9a ; tla9a.تلاقا.r+w.و.s ; ils se sont rencontrés
tla9ina ; تلاقينا ; verbe ; a1-06-tla9a ; tla9i.تلاقي.r+na.نا.s ; nous nous sommes rencontrés
kaytchawfou ; كيتشاوفو ; verbe ; a1-02-chaf ; kay.كي.p+tchawf.تشاوف.r+ou.و.s ; ils se voient
kantchawfou ; كنتشاوفو ; verbe ; a1-02-chaf ; kan.كن.p+tchawf.تشاوف.r+ou.و.s ; nous nous voyons
kay3awnou ; كيعاونو ; verbe ; a2-25-3awen ; kay.كي.p+3awn.عاون.r+ou.و.s ; ils aident
tferr9ou ; تفرّقو ; verbe ; - ; tferr9.تفرّق.r+ou.و.s ; ils se sont séparés
w9fou ; وقفو ; verbe ; b1-43-wa9ef ; w9f.وقف.r+ou.و.s ; ils se sont levés
wSelna ; وصلنا ; verbe ; a1-16-wsel ; wSel.وصل.r+na.نا.s ; nous sommes arrivés
wSlou ; وصلو ; verbe ; a1-16-wsel ; wSl.وصل.r+ou.و.s ; ils sont arrivés
wSlat ; وصلات ; verbe ; a1-16-wsel ; wSl.وصل.r+at.ات.s ; elle est arrivée
gelsou ; ڭلسو ; verbe ; a2-18-gles ; gels.ڭلس.r+ou.و.s ; ils se sont assis
sketna ; سكتنا ; verbe ; - ; sket.سكت.r+na.نا.s ; nous nous sommes tus
naklou ; ناكلو ; verbe ; a1-04-kla ; n.ن.p+akl.اكل.r+ou.و.s ; manger, avec « nous »
ghir ; غير ; connecteur ; a1-04-ghir ; - ; dès que
sme3 ; سمع ; verbe ; a2-30-sme3 ; - ; écoute
ghennina ; غنّينا ; verbe ; a1-15-kanghenni ; ghenni.غنّي.r+na.نا.s ; nous avons chanté
katghenni ; كتغنّي ; verbe ; a1-15-kanghenni ; kat.كت.p+ghenni.غنّي.r ; elle chante
kayghenniw ; كيغنّيو ; verbe ; a1-15-kanghenni ; kay.كي.p+ghenni.غنّي.r+w.و.s ; ils chantent
ch3lou ; شعلو ; verbe ; - ; ch3l.شعل.r+ou.و.s ; ils ont allumé
5ser ; خسر ; verbe ; a2-31-5ser ; - ; il est gâché
labsa ; لابسة ; adjectif ; a1-11-labes ; labs.لابس.r+a.ة.s ; elle porte
kaylebsou ; كيلبسو ; verbe ; a1-11-lbes ; kay.كي.p+lebs.لبس.r+ou.و.s ; ils portent
3aylat ; عائلات ; nom ; a1-02-3a2ila ; - ; familles
koul ; كل ; adjectif ; - ; - ; chaque
3e9d ; عقد ; nom ; - ; - ; contrat
l3e9d ; العقد ; nom ; - ; l.ال.a+3e9d.عقد.r ; le contrat
l3e9d_d_zzwaj ; العقد د الزواج ; expression ; a2-25-zwaj ; - ; le contrat de mariage
jarna ; جارنا ; nom ; a1-07-jar ; jar.جار.r+na.نا.o ; notre voisin
katlebbes ; كتلبّس ; verbe ; a1-11-lbes ; kat.كت.p+lebbes.لبّس.r ; elle habille
ntmechcha ; نتمشّى ; verbe ; a1-05-mcha ; n.ن.p+tmechcha.تمشّى.r ; marcher, avec « je »
nsabi ; نسابي ; nom ; nsab ; nsab.نساب.r+i.ي.o ; ma belle-famille
nsabek ; نسابك ; nom ; nsab ; nsab.نساب.r+ek.ك.o ; ta belle-famille
dar_l3rousa ; دار العروسة ; expression ; a2-25-3rousa ; - ; la maison de la mariée
ghadi_ydewzou ; غادي يدوّزو ; verbe ; a2-18-dewwezt ; - ; ils vont passer (un moment)
ktbou ; كتبو ; verbe ; a2-28-kteb ; ktb.كتب.r+ou.و.s ; ils ont écrit
kidayrin ; كيدايرين ; interrogatif ; - ; - ; comment vont
nsabna ; نسابنا ; nom ; nsab ; nsab.نساب.r+na.نا.o ; notre belle-famille
tla9itou ; تلاقيتو ; verbe ; a1-06-tla9a ; tla9i.تلاقي.r+tou.تو.s ; vous vous êtes rencontrés
tla9iti ; تلاقيتي ; verbe ; a1-06-tla9a ; tla9i.تلاقي.r+ti.تي.s ; tu as rencontré
ma_kayhDrouch ; ما كيهضروش ; verbe ; a1-01-hder ; - ; ils ne parlent pas
kaybghiw ; كيبغيو ; verbe ; a1-03-bgha ; kay.كي.p+bghi.بغي.r+w.و.s ; ils aiment
ma_wSelna ; ما وصلنا ; verbe ; a1-16-wsel ; - ; nous ne sommes pas (encore) arrivés
ma_bda ; ما بدا ; verbe ; a1-12-kanbda ; - ; il n’a pas (encore) commencé
ma_thDerch ; ما تهضرش ; verbe ; a1-01-hder ; - ; ne parle pas
chb3anin ; شبعانين ; adjectif ; a1-08-chb3an ; chb3an.شبعان.r+in.ين.s ; qui n’ont plus faim
kayD7ek ; كيضحك ; verbe ; a2-18-d7ekt ; kay.كي.p+D7ek.ضحك.r ; il rit
chchem3 ; الشمع ; nom ; a2-32-chem3a ; ch.ال.a+chem3.شمع.r ; les bougies
ykemmel ; يكمّل ; verbe ; a1-10-kemmel ; y.ي.p+kemmel.كمّل.r ; qu’il mène au bout
b_l5ir ; بالخير ; expression ; - ; - ; à bien
dertou ; درتو ; verbe ; a1-01-dar ; der.در.r+tou.تو.s ; vous avez fait
raskoum ; راسكم ; nom ; a1-09-ras ; ras.راس.r+koum.كم.o ; votre tête, vous-mêmes
salit ; ساليت ; verbe ; a1-06-sala ; sali.سالي.r+t.ت.s ; j’ai fini
5elleStou ; خلّصتو ; verbe ; a2-28-5elles ; 5elleS.خلّص.r+tou.تو.s ; vous avez payé
ghennaw ; غنّاو ; verbe ; a1-15-kanghenni ; ghenna.غنّا.r+w.و.s ; ils ont chanté
''')
def marier():
    ME={'1s':"me",'2sm':"te",'2sf':"te",'3sm':"se",'3sf':"se",'1p':"nous",'2p':"vous",'3p':"se"}; SU={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    ET={'1s':"me suis",'2sm':"t’es",'2sf':"t’es",'3sm':"s’est",'3sf':"s’est",'1p':"nous sommes",'2p':"vous êtes",'3p':"se sont"}; FIN={'2sf':'e','3sf':'e','1p':'s','2p':'s','3p':'s'}
    VA={'1s':'vais','2sm':'vas','2sf':'vas','3sm':'va','3sf':'va','1p':'allons','2p':'allez','3p':'vont'}
    PR={'1s':'marie','2sm':'maries','2sf':'maries','3sm':'marie','3sf':'marie','1p':'marions','2p':'mariez','3p':'marient'}
    def g(t,p,pol):
        n=pol=='negatif'; part='marié'+FIN.get(p,''); s=SU[p]
        if t=='passe': return f"{s} ne {ET[p]} pas {part}" if n else f"{s} {ET[p]} {part}"
        if t=='present': return f"{s} ne {ME[p]} {PR[p]} pas" if n else f"{s} {ME[p]} {PR[p]}"
        if t=='futur': return f"{s} ne {VA[p]} pas {ME[p]} marier" if n else f"{s} {VA[p]} {ME[p]} marier"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{ME[p]} marier, avec « {s} »"
        return f"{'ne pas ' if n else ''}{ME[p]} marier, ordre, avec « {s} »"
    return g
u.verbe('tzewwej','tzewwej','تزوّج',['se marier'],('a2-26-projets',0,0),([('3ellem','zewwej'),('3ellm','zewwj')],[('علّم','زوّج')]),marier(),'regulier','sentences.csv:7115','La source donne ghatzewwej, ghatzewwji et ntzewwej ; les autres formes suivent le modèle de t3ellem. On entend aussi tjewwej.',[
 "tzewwejt hadi 3amayn. || Je me suis marié|1 il y a| deux ans.",
 "karim w hajar tzewwjou. || Karim| et| Hajar| se sont mariés.",
 "5tou tzewwjat f SSif. || Sa sœur| s’est mariée| en| été.",
 "wach tzewwejti? || Est-ce que| tu t’es marié ?",
 "ma_tzewwejnach f lmeghrib. || Nous ne nous sommes pas mariés| au|2 Maroc.",
 "ghadi_ntzewwjou l3am_jjay. || Nous allons nous marier| l’an prochain.",
 "bghat ttzewwej b wa7ed Tbib. || Elle veut| se marier| avec|3 un| médecin.",
 "bezzaf d nnas kaytzewwjou f SSif. || Beaucoup| de| gens| se marient| en| été."])
u.verbe('7der','7Der','حضر',['assister à','être présent à'],('a2-33-administration',1,0),([('dfe3','7Der'),('def3','7eDr')],[('دفع','حضر')]),conj(['assiste','assistes','assiste','assistons','assistez','assistent'],'assisté','assister'),'regulier','sentences.csv:2342','La source donne ghat7Der, 7derti et l’ordre 7Der ; les autres formes suivent le modèle de dfe3. Souvent avec l : 7Der l l3ers ; on entend aussi 7Der l3ers. Le 7 distingue 7Der, « assister », de hDer, « parler ».',[
 "7Dert l l3ers d 5ti. || J’ai assisté|1 au| mariage| de| ma sœur.",
 "wach 7Derti l l7efla? || Est-ce que| tu as assisté| à| la fête ?",
 "salma 7eDrat l ljtima3. || Salma| a assisté| à| la réunion.",
 "koul 3am kan7eDrou l had l7efla. || Chaque| année,| nous assistons| à| cette| fête.",
 "ma_7Dertch l lgnaza. || Je n’ai pas assisté| à| l’enterrement.",
 "ghadi_n7Der l l3ers dyalkoum. || Je vais assister| à|3 votre |2mariage.",
 "7eDrou m3ana ghedda! || Soyez présents| avec nous| demain !",
 "bghit n7Der l ljtima3. || Je veux| assister| à| la réunion."])

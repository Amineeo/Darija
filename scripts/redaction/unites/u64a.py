from comp import *
u=Unite('b2-64-nuancer',('b2-64',)); u.theme='nuances'
N=u.nom
N('jouz2','جزء','jouz2','une partie','la partie')
N('chaTi2','شاطئ','chati2','plage','la plage')
N('soum3a','سمعة','soum3a','réputation','la réputation')
N('tafaSil','تفاصيل','tafasil','détails','les détails')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
ma3ada ; ما عدا ; preposition ; ma3ada ; - ; sauf
fa9aT ; فقط ; adverbe ; fa9at ; - ; seulement
fayt_l9yas ; فايت القياس ; expression ; fayt-l9yas ; - ; ça dépasse la mesure
lil2asaf ; للأسف ; adverbe ; lil2asaf ; - ; malheureusement
3la_ma_kanDenn ; على ما كنظنّ ; expression ; 3la-ma-kandenn ; - ; à ce que je crois
ma_3endi_7tta_fikra ; ما عندي حتّى فكرة ; expression ; ma-3endi-7tta-fikra ; - ; je n’en ai aucune idée
ma_kanet_3endi_7tta_fikra ; ما كانت عندي حتّى فكرة ; expression ; ma-3endi-7tta-fikra ; - ; je n’en avais aucune idée
chi_nas ; شي ناس ; expression ; chi-nas ; - ; certains, certaines personnes
9lil_fin ; قليل فين ; adverbe ; 9lil-fin ; - ; rarement
mousta9ell ; مستقلّ ; adjectif ; mousta9ell ; - ; indépendant
mousta9ella ; مستقلّة ; adjectif ; mousta9ell ; - ; indépendante
wa9i3i ; واقعي ; adjectif ; wa9i3i ; - ; réaliste
wa9i3iya ; واقعية ; adjectif ; wa9i3i ; - ; réaliste (elle)
zedti_fih ; زدتي فيه ; expression ; zedti-fih ; - ; tu exagères
koul_wa7ed_w_dou9ou ; كلّ واحد وذوقو ; expression ; koul-wa7ed-w-dou9ou ; - ; chacun ses goûts
f_jami3_l7alat ; فجميع الحالات ; adverbe ; f-jami3-l7alat ; - ; dans tous les cas
moumtaz ; ممتاز ; adjectif ; moumtaz ; - ; excellent
moumtaza ; ممتازة ; adjectif ; moumtaz ; - ; excellente
ghir_ila ; غير إلا ; connecteur ; ghir-ila ; - ; seulement si
hadchi_lli_kayn ; هادشي اللي كاين ; expression ; hadchi-lli-kayn ; - ; voilà tout
men_jdid ; من جديد ; adverbe ; men-jdid ; - ; de nouveau, à zéro
kount_ghadi ; كنت غادي ; expression ; kount-ghadi ; - ; j’allais, j’ai failli
kounti_ghadi ; كنتي غادي ; expression ; kount-ghadi ; - ; tu allais, tu as failli
kan_ghadi ; كان غادي ; expression ; kount-ghadi ; - ; il allait, il a failli
kanet_ghadi ; كانت غادي ; expression ; kount-ghadi ; - ; elle allait, elle a failli
kounna_ghadi ; كنّا غادي ; expression ; kount-ghadi ; - ; nous allions, nous avons failli
kanou_ghadi ; كانو غادي ; expression ; kount-ghadi ; - ; ils allaient, ils ont failli
katsta7e99ha ; كتستحقّها ; verbe ; sta7e99 ; kat.كت.p+sta7e99.ستحقّ.r+ha.ها.o ; tu le mérites
nchoufouh ; نشوفوه ; verbe ; a1-02-chaf ; n.ن.p+chouf.شوف.r+ou.و.s+h.ه.o ; que nous le voyions
zyara ; زيارة ; nom ; a2-18-zyara ; - ; une visite
lja2iza ; الجائزة ; nom ; b1-53-ja2iza ; l.ال.a+ja2iza.جائزة.r ; le prix
nTi7 ; نطيح ; verbe ; a1-13-ta7 ; n.ن.p+Ti7.طيح.r ; tomber (moi)
yTi7 ; يطيح ; verbe ; a1-13-ta7 ; y.ي.p+Ti7.طيح.r ; tomber (lui)
Te7ti ; طحتي ; verbe ; a1-13-ta7 ; Te7.طح.r+ti.تي.s ; tu es tombé
Ta7et ; طاحت ; verbe ; a1-13-ta7 ; Ta7.طاح.r+et.ت.s ; elle s’est effondrée
bnawha ; بناوها ; verbe ; - ; bna.بنا.r+w.و.s+ha.ها.o ; ils l’ont construite
wakel ; واكل ; adjectif ; a1-04-kla ; - ; qui a déjà mangé
kaytsennaw ; كيتسنّاو ; verbe ; a1-14-tsenna ; kay.كي.p+tsenna.تسنّا.r+w.و.s ; ils attendent
nt3eTTlou ; نتعطّلو ; verbe ; a1-16-t3ettelt ; n.ن.p+t3eTTl.تعطّل.r+ou.و.s ; être en retard (nous)
yt5asmou ; يتخاصمو ; verbe ; b1-37-kant5asem ; y.ي.p+t5asm.تخاصم.r+ou.و.s ; se disputer (eux)
nghleT ; نغلط ; verbe ; b1-42-ghlett ; n.ن.p+ghleT.غلط.r ; me tromper
5elliwni ; خلّيوني ; verbe ; a1-14-5elli ; 5elli.خلّي.r+w.و.s+ni.ني.o ; laissez-moi
chi_7wayej ; شي حوايج ; expression ; - ; - ; certaines choses
mse7ha ; مسحها ; verbe ; b1-47-nmse7 ; mse7.مسح.r+ha.ها.o ; efface-la
ttourist ; التوريست ; nom ; a2-20-tourist ; t.ال.a+tourist.توريست.r ; le touriste
sewwelni ; سوّلني ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+ni.ني.o ; il m’a demandé
jawebtou ; جاوبتو ; verbe ; b1-44-jaweb ; jaweb.جاوب.r+t.ت.s+ou.و.o ; je lui ai répondu
rou7 ; روح ; nom ; - ; - ; âme
rrou7 ; الروح ; nom ; - ; r.ال.a+rou7.روح.r ; l’âme
zadou ; زادو ; verbe ; a2-17-zid ; zad.زاد.r+ou.و.s ; ils ont ajouté
3endhoum_SSe77 ; عندهم الصحّ ; expression ; b2-63-3endek-sse77 ; - ; ils ont raison
men_ghir ; من غير ; preposition ; - ; - ; à part, sauf
ghadi_nensa ; غادي ننسى ; verbe ; a2-35-nsa ; - ; je vais oublier
bbat ; بات ; nom ; - ; - ; le père de
3adiya ; عادية ; adjectif ; b1-39-3adi ; - ; normale
we9tna ; وقتنا ; nom ; a1-12-we9t ; we9t.وقت.r+na.نا.o ; notre temps
ma_3endich_7tta_fikra ; ما عنديش حتّى فكرة ; expression ; ma-3endi-7tta-fikra ; - ; je n’en ai aucune idée
ma_kay3erfounich ; ما كيعرفونيش ; verbe ; a1-10-3ref ; - ; ils ne me connaissent pas
hakkak ; هكّاك ; adverbe ; - ; - ; comme ça
lmin9ala ; المنقالة ; nom ; - ; - ; le rapporteur
3ajebni ; عاجبني ; verbe ; - ; 3ajeb.عاجب.r+ni.ني.o ; ça me plaît
lmouchkila ; المشكلة ; nom ; a1-14-mouchkil ; l.ال.a+mouchkila.مشكلة.r ; le problème
kafini ; كافيني ; adjectif ; b1-45-kafi ; - ; ça me suffit
ghatjib ; غتجيب ; verbe ; a2-17-jab ; ghat.غت.p+jib.جيب.r ; elle va amener
ma_sewweltouch ; ما سوّلتوش ; verbe ; a1-10-sewwel ; - ; je ne lui ai pas demandé
7izam_ssalama ; حزام السلامة ; expression ; - ; - ; la ceinture de sécurité
chapou ; شاپو ; nom ; - ; - ; un chapeau
lbrim ; البرام ; nom ; - ; - ; la brème
l9arouS ; القاروص ; nom ; - ; - ; le bar (poisson)
tta9a3oud ; التقاعد ; nom ; - ; t.ال.a+ta9a3oud.تقاعد.r ; la retraite
7ta_l ; حتّى ل ; preposition ; - ; - ; jusqu’à
Deddha ; ضدّها ; preposition ; b1-39-dedd ; Dedd.ضدّ.r+ha.ها.o ; contre elle
9rebt ; قربت ; verbe ; 9erreb ; 9reb.قرب.r+t.ت.s ; j’ai presque
jjoumla ; الجملة ; nom ; - ; j.ال.a+joumla.جملة.r ; la phrase
zin ; زين ; adjectif ; - ; - ; beau
yassin ; ياسين ; nom ; - ; - ; Yassine
5adija ; خديجة ; nom ; - ; - ; Khadija
l7sen ; الحسن ; nom ; - ; - ; Lahcen
agadir ; أڭادير ; nom ; - ; - ; Agadir
''')
u.verbe('sta7e99','sta7e99','ستحقّ',['mériter'],('a2-23-medecin',0,0),([('7ess','sta7e99')],[('حسّ','ستحقّ')]),conj(['mérite','mérites','mérite','méritons','méritez','méritent'],'mérité','mériter'),'double','sentences.csv:625','La source donne katsta7e99 et katsta7e99ha ; les autres formes suivent le modèle de 7ess. Mot un peu soigné ; pour féliciter, on dit surtout testahel.',[
 "nta katsta7e99 kter! || Toi,| tu mérites| plus !",
 "had lfilm kaysta7e99 nchoufouh. || Ce| film| mérite| qu’on le voie.",
 "nadia sta7e99at lja2iza. || Nadia| a mérité| le prix.",
 "ma_kaysta7e99ch had lflous. || Il ne mérite pas| cet| argent.",
 "chnou dert bach nsta7e99 hadchi? || Qu’est-ce que| j’ai fait| pour| mériter| ça ?",
 "sta7e99iti chwiya dyal rra7a! || Tu as mérité| un peu| de| repos !",
 "7na kansta7e99ou 7sen men hadchi! || Nous,| nous méritons| mieux| que| ça !",
 "lmdina katsta7e99 zyara. || La ville| mérite| une visite."])
v=u.verbes[-1]; v['formes']=[f for f in v['formes'] if f['temps']!='imperatif']; v['temps_absents']=[{'temps':'imperatif','raison':"On n’ordonne pas de mériter. Pour encourager, dis plutôt : katsta7e99ha, « tu le mérites »."}]
u.verbe('9erreb','9erreb','قرّب',['s’approcher, être sur le point de'],('a1-14-telephone',0,0),([('3eyyeT','9erreb'),('3eyyT','9errb')],[('عيّط','قرّب')]),el(conj(['approche','approches','approche','approchons','approchez','approchent'],'approché','approcher')),'regulier','sentences.csv:8518','La source donne 9erreb, 9errebt et 9errebna ; les autres formes suivent le modèle de 3eyyeT. Au passé, suivi d’un verbe court, 9erreb veut dire « être presque en train de » : 9errebt nsali, « j’ai presque fini ».',[
 "9erreb{approche#verbe@b2-64-9erreb} liya! || Approche-toi| de moi !",
 "9errebt nsali. || J’ai presque| fini.",
 "houwa 9erreb{il_est_sur_le_point#verbe@b2-64-9erreb} ywSel. || Lui,| il est sur le point| d’arriver.",
 "9errebna l agadir. || Nous approchons| d’| Agadir.",
 "ma_t9errebch men lkelb! || Ne t’approche pas| du| chien !",
 "l3id 9erreb. || La fête| approche.",
 "9errbou, kayna lblaSa! || Approchez,| il y a| de la place !",
 "lbatri 9errbat tsali. || La batterie| est presque| finie."])

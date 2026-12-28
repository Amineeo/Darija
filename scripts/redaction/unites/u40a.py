from comp import *
u=Unite('b1-40-hypotheses',('b1-40',)); u.theme='hypotheses'
N=u.nom
N('melyoun','مليون','melyoun','million','le million')
N('mouSiba','مصيبة','mousiba','catastrophe','la catastrophe')
N('jehd','جهد','jehd','effort','l’effort')
u.defs('''
chekk ; شكّ ; nom ; chekk ; - ; doute
chchekk ; الشكّ ; nom ; chekk ; ch.ال.a+chekk.شكّ.r ; le doute
Soudfa ; صدفة ; nom ; soudfa ; - ; hasard
SSoudfa ; الصدفة ; nom ; soudfa ; S.ال.a+Soudfa.صدفة.r ; le hasard
zher ; زهر ; nom ; zher ; - ; chance
zzher ; الزهر ; nom ; zher ; z.ال.a+zher.زهر.r ; la chance
Drouf ; ضروف ; nom ; drouf ; - ; circonstances
DDrouf ; الضروف ; nom ; drouf ; D.ال.a+Drouf.ضروف.r ; les circonstances
moughamara ; مغامرة ; nom ; moughamara ; - ; aventure
lmoughamara ; المغامرة ; nom ; moughamara ; l.ال.a+moughamara.مغامرة.r ; l’aventure
mektab ; مكتاب ; nom ; mektab ; - ; destin
lmektab ; المكتاب ; nom ; mektab ; l.ال.a+mektab.مكتاب.r ; le destin
5tiyar ; ختيار ; nom ; 5tiyar ; - ; choix
l5tiyar ; الختيار ; nom ; 5tiyar ; l.ال.a+5tiyar.ختيار.r ; le choix
9arar ; قرار ; nom ; 9arar ; - ; décision
l9arar ; القرار ; nom ; 9arar ; l.ال.a+9arar.قرار.r ; la décision
jehdi ; جهدي ; nom ; jehd ; jehd.جهد.r+i.ي.o ; mon effort, mon mieux
jehdek ; جهدك ; nom ; jehd ; jehd.جهد.r+ek.ك.o ; ton effort, ton mieux
jehdha ; جهدها ; nom ; jehd ; jehd.جهد.r+ha.ها.o ; son effort, son mieux
mcha_l7al ; مشا الحال ; expression ; mcha-l7al ; - ; c’est trop tard
zreb ; زرب ; verbe ; zreb ; - ; dépêche-toi
zerbi ; زربي ; verbe ; zreb ; zerb.زرب.r+i.ي.s ; dépêche-toi, à une femme
zerbou ; زربو ; verbe ; zreb ; zerb.زرب.r+ou.و.s ; dépêchez-vous
nzerbou ; نزربو ; verbe ; zreb ; n.ن.p+zerb.زرب.r+ou.و.s ; nous dépêcher
llah_yesser ; الله ييسّر ; expression ; llah-yesser ; - ; bonne chance
ay ; أي ; autre ; ay ; - ; n’importe quel
t5eyyel ; تخيّل ; verbe ; kant5eyyel ; - ; imagine
t5eyyli ; تخيّلي ; verbe ; kant5eyyel ; t5eyyl.تخيّل.r+i.ي.s ; imagine, à une femme
kant5eyyel ; كنتخيّل ; verbe ; kant5eyyel ; kan.كن.p+t5eyyel.تخيّل.r ; j’imagine
staghell ; ستغلّ ; verbe ; staghell ; - ; profite de
staghelli ; ستغلّي ; verbe ; staghell ; staghell.ستغلّ.r+i.ي.s ; profite de, à une femme
nstaghell ; نستغلّ ; verbe ; staghell ; n.ن.p+staghell.ستغلّ.r ; profiter de, avec « je »
ndemt ; ندمت ; verbe ; ndemt ; ndem.ندم.r+t.ت.s ; j’ai regretté
ndemti ; ندمتي ; verbe ; ndemt ; ndem.ندم.r+ti.تي.s ; tu as regretté
ndem ; ندم ; verbe ; ndemt ; - ; il a regretté
nedmat ; ندمات ; verbe ; ndemt ; nedm.ندم.r+at.ات.s ; elle a regretté
debber ; دبّر ; verbe ; debber ; - ; débrouille-toi
debbri ; دبّري ; verbe ; debber ; debbr.دبّر.r+i.ي.s ; débrouille-toi, à une femme
ndebber ; ندبّر ; verbe ; debber ; n.ن.p+debber.دبّر.r ; trouver, avec « je »
ghadi_ndebber ; غادي ندبّر ; verbe ; debber ; - ; je vais trouver
debbert ; دبّرت ; verbe ; debber ; debber.دبّر.r+t.ت.s ; j’ai trouvé
ghaliban ; غالبا ; adverbe ; ghaliban ; - ; probablement
mou7al ; محال ; adverbe ; mou7al ; - ; ça m’étonnerait
mtwe99e3 ; متوقّع ; adjectif ; mtwe99e3 ; - ; qui s’attend à
mtwe99e3a ; متوقّعة ; adjectif ; mtwe99e3 ; mtwe99e3.متوقّع.r+a.ة.s ; qui s’attend à, au féminin
f_7alat ; ف حالة ; connecteur ; f-7alat ; - ; au cas où
3la_7sab ; على حساب ; preposition ; 3la-7sab ; - ; selon, ça dépend de
kay3temed ; كيعتمد ; verbe ; kay3temed ; kay.كي.p+3temed.عتمد.r ; il dépend
kat3temed ; كتعتمد ; verbe ; kay3temed ; kat.كت.p+3temed.عتمد.r ; elle dépend
f_blaSti ; ف بلاصتي ; expression ; f-blasti ; - ; à ma place
f_blaStek ; ف بلاصتك ; expression ; f-blasti ; - ; à ta place
f_blaStou ; ف بلاصتو ; expression ; f-blasti ; - ; à sa place
l7ousn_l7eDD ; لحسن الحظّ ; expression ; l7ousn-l7edd ; - ; heureusement
3la_ay_7al ; على أي حال ; expression ; 3la-ay-7al ; - ; en tout cas
labas_3lih ; لاباس عليه ; expression ; labas-3lih ; - ; il est riche
labas_3liha ; لاباس عليها ; expression ; labas-3lih ; - ; elle est riche
tra ; طرا ; verbe ; tra ; - ; il est arrivé, il s’est passé
trat ; طرات ; verbe ; tra ; tra.طرا.r+t.ت.s ; elle s’est passée
nt5eyyel ; نتخيّل ; verbe ; kant5eyyel ; n.ن.p+t5eyyel.تخيّل.r ; imaginer, avec « je »
jjakiTa ; الجاكيطة ; nom ; - ; - ; la veste
ssafar ; السفر ; nom ; a1-15-kansafer ; - ; le voyage
lfourSa ; الفرصة ; nom ; a2-26-forsa ; l.ال.a+fourSa.فرصة.r ; l’occasion
ma_l9itich ; ما لقيتيش ; verbe ; a2-22-l9a ; - ; tu n’as pas trouvé
ma_l9itinich ; ما لقيتينيش ; verbe ; a2-22-l9a ; - ; tu ne m’as pas trouvé
nl9aw ; نلقاو ; verbe ; a2-22-l9a ; - ; trouver, avec « nous »
ma_l9awch ; ما لقاوش ; verbe ; a2-22-l9a ; - ; ils n’ont pas trouvé
ghadi_nchrih ; غادي نشريه ; verbe ; a1-04-chra ; - ; je vais l’acheter
cheftiha ; شفتيها ; verbe ; a1-02-chaf ; chefti.شفتي.r+ha.ها.o ; tu l’as vue
goulha ; ڭولها ; verbe ; b1-38-gal ; goul.ڭول.r+ha.ها.o ; dis-le
ghadi_ngoulha ; غادي نڭولها ; verbe ; b1-38-gal ; - ; je vais le dire
ghadi_nnje7 ; غادي ننجح ; verbe ; a2-29-nje7 ; - ; je vais réussir
ma_jawebch ; ما جاوبش ; verbe ; a1-14-jaweb ; - ; il n’a pas répondu
ma_jawebtich ; ما جاوبتيش ; verbe ; a1-14-jaweb ; - ; tu n’as pas répondu
3eyyTou ; عيّطو ; verbe ; a1-14-3eyyet ; 3eyyT.عيّط.r+ou.و.s ; ils ont appelé
ma_3eyyTouch ; ما عيّطوش ; verbe ; a1-14-3eyyet ; - ; ils n’ont pas appelé
y3eyyTou ; يعيّطو ; verbe ; a1-14-3eyyet ; y.ي.p+3eyyT.عيّط.r+ou.و.s ; appeler, avec « ils »
ghadi_y3eyyTou ; غادي يعيّطو ; verbe ; a1-14-3eyyet ; - ; ils vont appeler
ghadi_tt3eTTel ; غادي تتعطّل ; verbe ; a1-16-t3ettelt ; - ; tu vas être en retard
y3awenna ; يعاوننا ; verbe ; a2-25-3awen ; - ; nous aider, avec « il »
ghadi_tndem ; غادي تندم ; verbe ; ndemt ; - ; tu vas regretter
ma_ghadich_nndem ; ما غاديش نندم ; verbe ; ndemt ; - ; je ne vais pas regretter
ghadi_nrbe7 ; غادي نربح ; verbe ; a2-31-rbe7 ; - ; je vais gagner
koulna ; كلّنا ; pronom ; - ; koul.كلّ.r+na.نا.o ; nous tous
goulou ; ڭولو ; verbe ; b1-38-gal ; goul.ڭول.r+ou.و.s ; dites
le3ba ; لعبة ; nom ; a1-15-l3eb ; - ; un jeu
lle3ba ; اللعبة ; nom ; a1-15-l3eb ; l.ال.a+le3ba.لعبة.r ; le jeu
3ref ; عرف ; verbe ; a1-10-3ref ; - ; il a su, il sait
5ellih ; خلّيه ; verbe ; a1-14-5elli ; 5elli.خلّي.r+h.ه.o ; garde-le, laisse-le
5etha ; ختها ; nom ; a1-02-5ti ; 5et.خت.r+ha.ها.o ; sa sœur, à elle
5altha ; خالتها ; nom ; a1-02-5ali ; 5alt.خالت.r+ha.ها.o ; sa tante, à elle
5ayfa ; خايفة ; adjectif ; a2-18-5eft ; 5ayf.خايف.r+a.ة.s ; qui a peur, au féminin
ghadi_ymchiw ; غادي يمشيو ; verbe ; a1-05-mcha ; - ; ils vont aller
ychoufou ; يشوفو ; verbe ; a1-02-chaf ; y.ي.p+chouf.شوف.r+ou.و.s ; voir, avec « ils »
nhDrou ; نهضرو ; verbe ; a1-01-hder ; n.ن.p+hDr.هضر.r+ou.و.s ; parler, avec « nous »
ghadi_n3awnek ; غادي نعاونك ; verbe ; a2-25-3awen ; - ; je vais t’aider
tstaghell ; تستغلّ ; verbe ; staghell ; t.ت.p+staghell.ستغلّ.r ; saisir, avec « tu »
ghadi_yt3eTTel ; غادي يتعطّل ; verbe ; a1-16-t3ettelt ; - ; il va être en retard
ghadi_tt3eTTli ; غادي تتعطّلي ; verbe ; a1-16-t3ettelt ; - ; tu vas être en retard, à une femme
ma_t3eyyeTch ; ما تعيّطش ; verbe ; a1-14-3eyyet ; - ; n’appelle pas
ja ; جا ; verbe ; a1-05-ja ; - ; il est venu
ma_jach ; ما جاش ; verbe ; a1-05-ja ; - ; il n’est pas venu
aha ; أها ; expression ; - ; - ; ah
l7e99 ; الحقّ ; nom ; - ; - ; la raison, le droit
l7emmam ; الحمّام ; nom ; a1-07-7emmam ; l.ال.a+7emmam.حمّام.r ; le hammam
ngles ; نڭلس ; verbe ; a2-18-gles ; - ; rester, m’asseoir
ghadi_ngelsou ; غادي نڭلسو ; verbe ; a2-18-gles ; - ; nous allons rester
ytra ; يطرا ; verbe ; tra ; y.ي.p+tra.طرا.r ; il arrive, il se passe
kaytra ; كيطرا ; verbe ; tra ; kay.كي.p+tra.طرا.r ; il arrive, il se passe
''')
u.verbe('9der','9der','قدر',['pouvoir'],('a2-29-etudes',0,0),([('fhem','9der'),('fehm','9edr')],[('فهم','قدر')]),conj(['peux','peux','peut','pouvons','pouvez','peuvent'],'pu','pouvoir'),'regulier','sentences.csv:165','La source donne surtout les formes courtes n9der, t9der, y9der et n9edrou ; le passé et le futur suivent le modèle de fhem.',[
 "ma_9dertch nji lbare7. || Je n’ai pas pu| venir| hier.",
 "ila bghiti, n9der n3awnek. || Si| tu veux,| je peux| t’aider.",
 "y9der ykoun mriD. || Il se peut| qu’il soit| malade.",
 "wach 9edrat{elle_a_pu} tn3es? || Est-ce qu’|elle a pu| dormir ?",
 "ghadi_n9der nmchi ghedda. || Je pourrai| y aller| demain.",
 "n9edrou njiw f l3chiya. || Nous pouvons| venir| en| fin d’après-midi.",
 "wach t9der{tu_peux} tjaweb? || Est-ce que| tu peux| répondre ?",
 "ma_n9derch nt5eyyel had lblaSa. || Je ne peux pas| imaginer| cet| endroit."])
u.verbe('b9a','b9a','بقا',['rester'],('a2-35-problemes',1,0),([('nsa','b9a'),('nsi','b9i')],[('نسا','بقا'),('نسي','بقي')]),conj(['reste','restes','reste','restons','restez','restent'],'resté','rester'),'defectueux','sentences.csv:4710','La source donne b9it, nb9a et ghadi nb9a ; les autres formes suivent le modèle de nsa.',[
 "ila Ta7t chchta, ghadi_nb9a f ddar. || S’|1,2il pleut,|3 je resterai| à| la maison.",
 "b9it bou7di f lbirou. || Je suis resté| seul| au| bureau.",
 "b9a{reste} m3aya chwiya. || Reste| avec moi| un peu.",
 "salma b9at f ddar lbare7. || Salma| est restée| à| la maison| hier.",
 "ma_ghadich_nb9aw hna. || Nous n’allons pas rester| ici.",
 "kanb9a f l5edma 7tta l l5emsa. || Je reste| au| travail| jusqu’|à| cinq heures.",
 "wach ghadi_tb9a{tu_vas_rester} m3ana? || Est-ce que| tu vas rester| avec nous ?",
 "b9ina 9eddam lb7er. || Nous sommes restés| devant| la mer."])
v=u.verbes[0]
v['temps_absents']=[{'temps':'imperatif','raison':'On ne l’emploie presque pas.'}]
v['formes']=[f for f in v['formes'] if f['temps']!='imperatif']

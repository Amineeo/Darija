import re
from comp import *
u=Unite('b2-75-cinema',('b2-75',)); u.theme='culture'
N=u.nom
u.defs('''
ttferrej ; تتفرّج ; verbe ; a2-30-tferrej ; - ; regarder, avec « tu »
ttferrji ; تتفرّجي ; verbe ; a2-30-tferrej ; - ; regarder, avec « tu », à une femme
nchoufou ; نشوفو ; verbe ; a1-02-chaf ; nchouf.نشوف.r+ou.و.o ; le voir, avec « je »
nchoufouh ; نشوفوه ; verbe ; a1-02-chaf ; nchouf.نشوف.r+ou.و.s+h.ه.o ; le voir, avec « nous »
kaystahel ; كيستاهل ; verbe ; - ; - ; il mérite, il vaut la peine
katstahel ; كتستاهل ; verbe ; - ; - ; elle mérite, elle vaut la peine
l3ibat ; لعيبات ; nom ; - ; - ; des petits jouets
tchehhit ; تشهّيت ; verbe ; - ; tchehhi.تشهّي.r+t.ت.s ; j’ai envie
ssoum3a ; السمعة ; nom ; b2-64-soum3a ; - ; la réputation
tt7essen ; تتحسّن ; verbe ; b1-55-t7essen ; t.ت.a+t7essen.تحسّن.r ; s’améliorer, avec « elle »
kan3elmek ; كنعلمك ; verbe ; - ; kan3elm.كنعلم.r+ek.ك.o ; je te préviens
moul_lbikala ; مول البيكالا ; expression ; - ; - ; l’homme au vélo
majal ; مجال ; nom ; b1-44-majal ; - ; un domaine
mousta9balna ; مستقبلنا ; nom ; - ; - ; notre avenir
ntab3ou ; نتابعو ; verbe ; - ; ntab3.نتابع.r+ou.و.s ; continuer, suivre, avec « nous »
l5outouwat ; الخطوات ; nom ; - ; - ; les pas
5elliwna ; خلّيونا ; verbe ; a1-14-5elli ; 5elliw.خلّيو.r+na.نا.o ; laissez-nous
n7arbou ; نحاربو ; verbe ; - ; n7arb.نحارب.r+ou.و.s ; combattre, avec « nous »
lmezyana ; المزيانة ; adjectif ; a1-01-mezyan ; - ; bonne
ndaf3ou ; ندافعو ; verbe ; - ; ndaf3.ندافع.r+ou.و.s ; défendre, avec « nous »
7ou9ou9 ; حقوق ; nom ; b2-68-7ou9ou9 ; - ; des droits
ma_gaddinch ; ما ڭادّينش ; adjectif ; - ; - ; qui ne peuvent pas
lblayS ; البلايص ; nom ; a1-05-blasa ; - ; les endroits
chchitat ; الشيتات ; nom ; - ; - ; les brosses
Sed9ou ; صدقو ; verbe ; b2-73-sde9 ; Sed9.صدق.r+ou.و.s ; ils se sont révélés
moumettil ; ممثّل ; nom ; moumettil ; - ; un acteur
lmoumettil ; الممثّل ; nom ; moumettil ; - ; l’acteur
moumettila ; ممثّلة ; nom ; moumettil ; - ; une actrice
lmoumettilin ; الممثّلين ; nom ; moumettil ; - ; les acteurs
mou5rij ; مخرج ; nom ; mou5rij ; - ; un réalisateur
lmou5rij ; المخرج ; nom ; mou5rij ; - ; le réalisateur
lmou5rija ; المخرجة ; nom ; mou5rij ; - ; la réalisatrice
sinaryou ; سيناريو ; nom ; sinaryou ; - ; un scénario
ssinaryou ; السيناريو ; nom ; sinaryou ; - ; le scénario
le9Ta ; لقطة ; nom ; le9ta ; - ; une scène
lle9Ta ; اللقطة ; nom ; le9ta ; - ; la scène
najm ; نجم ; nom ; najm ; - ; une star
nnajm ; النجم ; nom ; najm ; - ; la star
sinima2i ; سينمائي ; adjectif ; - ; - ; de cinéma
film_wata2i9i ; فيلم وثائقي ; expression ; wata2i9i ; - ; un documentaire
rroumansiya ; الرومانسية ; adjectif ; rromansi ; - ; romantiques
stoudyou ; ستوديو ; nom ; stoudyou ; - ; un studio
sstoudyou ; الستوديو ; nom ; stoudyou ; - ; le studio
dikour ; ديكور ; nom ; dikour ; - ; un décor
ddikour ; الديكور ; nom ; dikour ; - ; le décor
koumbars ; كومبارس ; nom ; kombars ; - ; un figurant
lkoumbars ; الكومبارس ; nom ; kombars ; - ; le figurant
ttSwir ; التصوير ; nom ; tswir ; - ; le tournage
7re9ti_liya_lfilm ; حرقتي ليا الفيلم ; expression ; 7re9-lfilm ; - ; tu m’as gâché la fin du film
ma_t7re9ch_liya_lfilm ; ما تحرقش ليا الفيلم ; expression ; 7re9-lfilm ; - ; ne me raconte pas la fin du film
ma_ghadich_n7re9_lik_lfilm ; ما غاديش نحرق ليك الفيلم ; expression ; 7re9-lfilm ; - ; je ne vais pas te gâcher la fin du film
chewwe9tini ; شوّقتيني ; verbe ; chewwe9tini ; - ; tu m’as donné envie
chewwe9ni ; شوّقني ; verbe ; chewwe9tini ; - ; il m’a donné envie
na9id ; ناقد ; nom ; na9id ; - ; un critique
nna9id ; الناقد ; nom ; na9id ; - ; le critique
ttemtil ; التمثيل ; nom ; temtil ; - ; le jeu des acteurs
l5ayal_l3ilmi ; الخيال العلمي ; expression ; l5ayal-l3ilmi ; - ; la science-fiction
ddani_nn3as ; دّاني النعاس ; expression ; ddani-nn3as ; - ; je me suis endormi
ddah_nn3as ; دّاه النعاس ; expression ; ddani-nn3as ; - ; il s’est endormi
ddaha_nn3as ; دّاها النعاس ; expression ; ddani-nn3as ; - ; elle s’est endormie
ma_fih_ma_yetchaf ; ما فيه ما يتشاف ; expression ; ma-fih-ma-yetchaf ; - ; il n’y a rien à voir dedans
mdeblej ; مدبلج ; adjectif ; mdeblej ; - ; doublé
mou2ettir ; مؤثّر ; adjectif ; mou2ettir ; - ; émouvant
mou2ettira ; مؤثّرة ; adjectif ; mou2ettir ; - ; émouvante
ddewr_llewwel ; الدور اللوّل ; expression ; dewr-llewwel ; - ; le premier rôle
baTal ; بطل ; nom ; a2-31-batal ; - ; un héros
lbaTal ; البطل ; nom ; a2-31-batal ; - ; le héros
roumansi ; رومانسي ; adjectif ; rromansi ; - ; romantique
hicham ; هشام ; nom ; - ; - ; Hicham
zineb ; زينب ; nom ; - ; - ; Zineb
warzazat ; ورزازات ; nom ; - ; - ; Ouarzazate
brahim ; براهيم ; nom ; - ; - ; Brahim
tilila ; تيليلا ; nom ; - ; - ; Tilila
mouad ; معاد ; nom ; - ; - ; Mouad
jjmel ; الجمل ; nom ; a2-20-jmel ; - ; le chameau
jmel ; جمل ; nom ; a2-20-jmel ; - ; un chameau
katmout ; كتموت ; verbe ; b2-70-mout ; - ; tu meurs
kaymout ; كيموت ; verbe ; b2-70-mout ; - ; il meurt
ay ; آي ; autre ; - ; - ; aïe
rejlik ; رجليك ; nom ; a1-09-rjel ; - ; tes pieds
kaysta7e99 ; كيستحقّ ; verbe ; b2-64-sta7e99 ; - ; il mérite
ttchaf ; تّشاف ; verbe ; - ; - ; être vue
ytchaf ; يتشاف ; verbe ; - ; - ; être vu
nban ; نبان ; verbe ; b1-39-ban ; - ; me voir, avec « je »
kaytzewwej ; كيتزوّج ; verbe ; b1-49-tzewwej ; - ; il se marie
jjmhour ; الجمهور ; nom ; a2-31-jemhour ; - ; le public
3ejbou ; عجبو ; verbe ; - ; - ; il lui a plu
fayt ; فايت ; verbe ; - ; - ; as déjà
chayef ; شايف ; verbe ; a1-02-chaf ; - ; vu
rra2i3a ; الرائعة ; adjectif ; - ; - ; magnifique
nchriw ; نشريو ; verbe ; a1-04-chra ; - ; acheter, avec « nous »
Sewwerni ; صوّرني ; verbe ; sewwer ; Sewwer.صوّر.r+ni.ني.o ; photographie-moi
ddina ; دّينا ; verbe ; - ; - ; nous avons emmené
l9esba ; القصبة ; nom ; a2-36-9esba ; - ; la casbah
kattzewwej ; كتتزوّج ; verbe ; b1-49-tzewwej ; - ; elle se marie
kay7lem ; كيحلم ; verbe ; b1-59-kan7lem ; - ; il rêve
ma_kaydir ; ما كيدير ; verbe ; a1-01-dar ; - ; il ne fait (rien)
5ellani ; خلّاني ; verbe ; b2-74-5ella ; 5ella.خلّا.r+ni.ني.o ; il m’a fait, il m’a laissé
tchoufha ; تشوفها ; verbe ; a1-02-chaf ; tchouf.تشوف.r+ha.ها.o ; que tu la voies
tchoufou ; تشوفو ; verbe ; a1-02-chaf ; tchouf.تشوف.r+ou.و.o ; que tu le voies
kanbghiha ; كنبغيها ; verbe ; a1-03-bgha ; kanbghi.كنبغي.r+ha.ها.o ; je l’aime
kelmat ; كلمات ; nom ; a2-29-kelma ; - ; des mots
ghadi_nban ; غادي نبان ; verbe ; b1-39-ban ; - ; je vais apparaître
galet ; ڭالت ; verbe ; b1-38-gal ; - ; elle a dit
miyyet ; ميّت ; adjectif ; b2-70-mout ; - ; mort
chafetni ; شافتني ; verbe ; a1-02-chaf ; chafet.شافت.r+ni.ني.o ; elle m’a vu
ghanttSewwer ; غانتّصوّر ; verbe ; - ; - ; je vais prendre des photos
ttaSmim ; التصميم ; nom ; - ; - ; le design
ystahel ; يستاهل ; verbe ; - ; - ; il mérite
ma_ystahelch ; ما يستاهلش ; verbe ; - ; - ; il ne mérite pas
ghatn3es ; غاتنعس ; verbe ; a1-09-n3es ; - ; tu vas dormir
ma_kaybghinich ; ما كيبغينيش ; verbe ; a1-03-bgha ; - ; il ne m’aime pas
9etlou ; قتلو ; verbe ; - ; 9etl.قتل.r+ou.و.o ; il l’a tué
5le3tini ; خلعتيني ; verbe ; b2-73-5le3 ; 5le3ti.خلعتي.r+ni.ني.o ; tu m’as fait peur
tadakir ; تذاكر ; nom ; - ; - ; des billets
lghabi ; الغبي ; adjectif ; - ; - ; stupide
''')
u.verbe('sewwer','Sewwer','صوّر',['filmer, tourner (un film) ; photographier'],('a1-14-telephone',0,0),([('3eyyeT','Sewwer'),('3eyyT','Sewwr')],[('عيّط','صوّر')]),conj(['filme','filmes','filme','filmons','filmez','filment'],'filmé','filmer'),'regulier',None,'Formes d’après le modèle de 3eyyeT.',[
 "hicham Sewwer lfilm f warzazat. || Hicham| a tourné| le film| à| Ouarzazate.",
 "chnou katSewwer? || Qu’est-ce que| tu filmes ?",
 "kanSewwrou f SSe7ra. || Nous tournons| dans| le désert.",
 "ma_Sewwertch had lle9Ta. || Je n’ai pas filmé| cette| scène.",
 "zineb Sewwrat jjmel. || Zineb| a filmé| le chameau.",
 "ghadi_nSewwer film 3la jeddi. || Je vais tourner| un film| sur| mon grand-père.",
 "Sewwerni m3a nnajm, 3afak! || Photographie-moi| avec| la star,| s’il te plaît !",
 "Sewwrou had lle9Ta f llil. || Ils ont tourné| cette| scène| -| la nuit.".replace("| -| la nuit","|3,4 la nuit")])
u.verbe('mettel','mettel','مثّل',['jouer la comédie, jouer (dans un film)'],('a1-14-telephone',0,0),([('3eyyeT','mettel'),('3eyyT','mettl')],[('عيّط','مثّل')]),conj(['joue','joues','joue','jouons','jouez','jouent'],'joué','jouer'),'regulier',None,'Formes d’après le modèle de 3eyyeT.',[
 "jjmel kaymettel mezyan! || Le chameau| joue| bien !",
 "adam mettel f film. || Adam| a joué| dans| un film.",
 "kanmettel f lmasra7. || Je joue| au| théâtre.",
 "wach mettelti m3a tilila? || Est-ce que| tu as joué| avec| Tilila ?",
 "ma_kanmettelch, ana ghir koumbars. || Je ne joue pas la comédie,| moi,| je suis seulement| figurant.",
 "tilila mettlat ddewr_llewwel. || Tilila| a joué| le premier rôle.",
 "ghadi_nmettel f film jdid. || Je vais jouer| dans| un film| nouveau.".replace("| un film| nouveau","|3 un nouveau |2film"),
 "lmoumettilin mettlou mezyan. || Les acteurs| ont joué| bien.".replace("| ont joué| bien","|1,2 ont bien joué")])

from comp import *
u=Unite('b2-77-entreprendre',('b2-77',)); u.theme='affaires'
N=u.nom
u.defs('''
5ayriya ; خيرية ; adjectif ; - ; - ; caritative, de charité
laglas ; لاڭلاص ; nom ; laglas ; - ; la glace, les glaces
klyan ; كليان ; nom ; klyan ; - ; un client
lklyan ; الكليان ; nom ; klyan ; - ; le client, les clients
lma7ell ; المحلّ ; nom ; ma7ell ; - ; le local, la boutique
ma7ell ; محلّ ; nom ; ma7ell ; - ; un local, une boutique
lma7ellat ; المحلّات ; nom ; ma7ell ; - ; les boutiques
mou9awil ; مقاول ; nom ; mou9awil ; - ; un entrepreneur
mou9awila ; مقاولة ; nom ; mou9awil ; - ; une entrepreneuse
rrbe7 ; الربح ; nom ; rbe7 ; - ; le bénéfice
l5sara ; الخسارة ; nom ; 5sara ; - ; la perte
5sara ; خسارة ; nom ; 5sara ; - ; une perte
melyar ; مليار ; nom ; melyar ; - ; un milliard
lmelyar ; المليار ; nom ; melyar ; - ; le milliard
9erD ; قرض ; nom ; 9erd ; - ; un emprunt, un prêt
l9erD ; القرض ; nom ; 9erd ; - ; l’emprunt
nrejje3_lflous ; نرجّع الفلوس ; expression ; nrejje3-lflous ; - ; rendre l’argent, avec « je »
nrejj3ou_lflous ; نرجّعو الفلوس ; expression ; nrejje3-lflous ; - ; rendre l’argent, avec « nous »
rejje3_lflous ; رجّع الفلوس ; expression ; nrejje3-lflous ; - ; rends l’argent
rejj3i_lflous ; رجّعي الفلوس ; expression ; nrejje3-lflous ; - ; rends l’argent (à une femme)
n9eSou ; نقصو ; verbe ; - ; - ; ils ont diminué
katdoub ; كتدوب ; verbe ; - ; - ; elle fond
rejje3t_lflous ; رجّعت الفلوس ; expression ; nrejje3-lflous ; - ; j’ai rendu l’argent
rejj3at_lflous ; رجّعات الفلوس ; expression ; nrejje3-lflous ; - ; elle a rendu l’argent
trejje3_lflous ; ترجّع الفلوس ; expression ; nrejje3-lflous ; - ; rendre l’argent, avec « tu »
koumanda ; كوموندة ; nom ; koumanda ; - ; une commande
lkoumanda ; الكوموندة ; nom ; koumanda ; - ; la commande
lkoumandat ; الكوموندات ; nom ; koumanda ; - ; les commandes
kanserbi ; كنسربي ; verbe ; kanserbi ; - ; je sers (un client)
nserbiw ; نسربيو ; verbe ; kanserbi ; nserbi.نسربي.r+w.و.s ; servir, avec « nous »
kayserbi ; كيسربي ; verbe ; kanserbi ; - ; il sert (un client)
mouwaDDaf ; موظّف ; nom ; mouwaddaf ; - ; un employé
mouwaDDafin ; موظّفين ; nom ; mouwaddaf ; - ; des employés
lmouwaDDafin ; الموظّفين ; nom ; mouwaddaf ; - ; les employés
5idma ; خدمة ; nom ; 5idma ; - ; un service
5adamat ; خدمات ; nom ; 5idma ; - ; des services
l5adamat ; الخدمات ; nom ; 5idma ; - ; les services
fabour ; فابور ; adverbe ; fabour ; - ; gratuit, gratuitement
mentouj ; منتوج ; nom ; mentouj ; - ; un produit
lmentouj ; المنتوج ; nom ; mentouj ; - ; le produit
lmentoujat ; المنتوجات ; nom ; mentouj ; - ; les produits
mounafasa ; منافسة ; nom ; mounafasa ; - ; la concurrence
lmounafasa ; المنافسة ; nom ; mounafasa ; - ; la concurrence
moustatmir ; مستتمر ; nom ; moustatmir ; - ; un investisseur
lmoustatmir ; المستتمر ; nom ; moustatmir ; - ; l’investisseur
moustatmira ; مستتمرة ; nom ; moustatmir ; - ; une investisseuse
fourSa ; فرصة ; nom ; forsa ; - ; une occasion, une chance
lfourSa ; الفرصة ; nom ; forsa ; - ; l’occasion
ttijara ; التجارة ; nom ; tijara ; - ; le commerce
tijara ; تجارة ; nom ; tijara ; - ; le commerce
mou2assasa ; مؤسسة ; nom ; mou2assasa ; - ; un établissement, une institution
lklyan_dima_3endou_l7e99 ; الكليان ديما عندو الحقّ ; expression ; lklyan-3endou-l7e99 ; - ; le client a toujours raison
koul_ma ; كل ما ; connecteur ; - ; - ; plus…, plus…
ngoulou ; نڭولو ; verbe ; b1-38-gal ; ngoul.نڭول.r+ou.و.s ; disons
ma_ngoulouch ; ما نڭولوش ; verbe ; b1-38-gal ; - ; ne disons pas
dabet ; دابت ; verbe ; - ; dab.داب.r+et.ت.s ; elle a fondu
3Tiwna ; عطيونا ; verbe ; a2-32-3ta ; 3Tiw.عطيو.r+na.نا.o ; donnez-nous
b3na ; بعنا ; verbe ; a2-19-ba3 ; b3.بع.r+na.نا.s ; nous avons vendu
blaSthoum ; بلاصتهم ; nom ; - ; blaSt.بلاصت.r+houm.هم.o ; leur place
demmou ; دمّو ; nom ; - ; demm.دمّ.r+ou.و.o ; son sang
flousha ; فلوسها ; nom ; a1-03-flous ; flous.فلوس.r+ha.ها.o ; son argent, à elle
ghadi_nbdaw ; غادي نبداو ; verbe ; b1-41-bda ; - ; nous allons commencer
ghadi_nrbe7ou ; غادي نربحو ; verbe ; a2-31-rbe7 ; - ; nous allons gagner
ghadi_trbe7ou ; غادي تربحو ; verbe ; a2-31-rbe7 ; - ; vous allez gagner
ghadi_trbe7 ; غادي تربح ; verbe ; a2-31-rbe7 ; - ; tu vas gagner
ma_ghadich_trbe7 ; ما غاديش تربح ; verbe ; a2-31-rbe7 ; - ; tu ne vas pas gagner
kanrbe7 ; كنربح ; verbe ; a2-31-rbe7 ; - ; je gagne
nrbe7 ; نربح ; verbe ; a2-31-rbe7 ; - ; gagner, avec « je »
ghadi_nrejje3_lflous ; غادي نرجّع الفلوس ; expression ; nrejje3-lflous ; - ; je vais rendre l’argent
ghadi_tbi3 ; غادي تبيع ; verbe ; a2-19-ba3 ; - ; tu vas vendre
kanbi3ou ; كنبيعو ; verbe ; a2-19-ba3 ; - ; nous vendons
nbi3ou ; نبيعو ; verbe ; a2-19-ba3 ; nbi3.نبيع.r+ou.و.s ; vendre, avec « nous »
jebna ; جبنا ; verbe ; a2-17-jab ; jeb.جب.r+na.نا.s ; nous avons apporté
kanSref ; كنصرف ; verbe ; - ; - ; je dépense
kattSennet ; كاتّصنّت ; verbe ; b2-73-tsennet ; - ; elle écoute
kayghleT ; كيغلط ; verbe ; b1-42-ghlett ; - ; il se trompe
kenza ; كنزة ; nom ; - ; - ; Kenza
lkisan ; الكيسان ; nom ; a1-03-kas ; - ; les verres
lmou9awilin ; المقاولين ; nom ; mou9awil ; - ; les entrepreneurs
lmounafisin ; المنافسين ; nom ; mounafasa ; - ; les concurrents
ma_3lihch ; ما عليهش ; expression ; - ; - ; ce n’est pas grave
mars ; مارس ; nom ; - ; - ; mars
n5edmou ; نخدمو ; verbe ; a1-12-5dem ; n5edm.نخدم.r+ou.و.s ; travailler, avec « nous »
n9eS ; نقص ; verbe ; - ; - ; il a diminué
r5aS ; رخاص ; adjectif ; a1-04-r5is ; - ; pas chers, au pluriel
zadet ; زادت ; verbe ; - ; zad.زاد.r+et.ت.s ; elle a augmenté
yenje7 ; ينجح ; verbe ; a2-29-nje7 ; - ; réussir, avec « il »
2ourou ; أورو ; nom ; - ; - ; euro
3li ; علي ; nom ; - ; - ; Ali
5ayfin ; خايفين ; adjectif ; - ; - ; qui ont peur
7tta_houma ; حتّى هوما ; expression ; - ; - ; eux aussi
9ism ; قسم ; nom ; - ; - ; un service (d’une entreprise)
SifeTha ; صيفطها ; verbe ; a1-14-sifet ; SifeT.صيفط.r+ha.ها.o ; envoie-la
Sreft ; صرفت ; verbe ; - ; - ; j’ai dépensé
Te7na ; طحنا ; verbe ; a1-13-ta7 ; Te7.طح.r+na.نا.s ; nous sommes tombés
annahoum ; أنّهم ; connecteur ; - ; - ; qu’ils
banou ; بانو ; verbe ; b1-39-ban ; ban.بان.r+ou.و.s ; ils ont semblé
ghadi_yjibha ; غادي يجيبها ; verbe ; a2-17-jab ; - ; il l’apportera
ghadi_ykounou ; غادي يكونو ; verbe ; a1-02-kan ; - ; ils seront
kan9oulou ; كنقولو ; verbe ; b1-38-gal ; - ; nous disons
kantajrou ; كنتاجرو ; verbe ; - ; - ; nous faisons du commerce
katwellef ; كتولّف ; verbe ; a2-36-wellef ; - ; tu t’habitues
kaythellaw ; كيتهلّاو ; verbe ; - ; - ; ils prennent soin
kidayer ; كيداير ; expression ; - ; - ; comment est
l5laS ; الخلاص ; nom ; - ; - ; le paiement
lTemma ; لتمّا ; adverbe ; - ; - ; là-bas
lbernamaj ; البرنامج ; nom ; a2-30-barnamaj ; - ; le programme
ljamous ; الجاموس ; nom ; - ; - ; le buffle, les buffles
lmou2assasa ; المؤسسة ; nom ; mou2assasa ; - ; l’établissement
ma_nej7atch ; ما نجحاتش ; verbe ; a2-29-nje7 ; - ; elle n’a pas réussi
me7taj ; محتاج ; adjectif ; a2-33-kan7taj ; - ; qui a besoin
moulat ; مولات ; nom ; - ; - ; la patronne de
n3Tiwha ; نعطيوها ; verbe ; a2-32-3ta ; - ; lui donner, avec « nous »
nblaniw ; نبلانيو ; verbe ; - ; nblani.نبلاني.r+w.و.s ; programmer, avec « nous »
nne99zou ; نّقّزو ; verbe ; b1-37-kanne99ez ; - ; sauter, avec « nous »
nnefT ; النفط ; nom ; - ; - ; le pétrole
Sber ; صبر ; verbe ; b1-50-sber ; - ; patiente
t3awen ; تعاون ; verbe ; a2-25-3awen ; - ; aider, avec « tu »
t9eddem ; تقدّم ; verbe ; - ; - ; proposer, avec « elle »
tewSel ; توصل ; verbe ; a1-16-wsel ; - ; arriver, avec « tu »
tne99eS ; تنقّص ; verbe ; - ; - ; réduire, avec « tu »
ttefkir ; التفكير ; nom ; - ; - ; le fait de penser
ye5SSni ; يخصّني ; verbe ; - ; ye5SS.يخصّ.r+ni.ني.o ; il me faudra
yemken_lina ; يمكن لينا ; expression ; - ; - ; nous pouvons
yserbiwni ; يسربيوني ; verbe ; kanserbi ; - ; me servir, avec « ils »
zboun ; زبون ; nom ; klyan ; - ; un client
kattchreb ; كاتّشرب ; verbe ; a1-03-chreb ; - ; elle se boit
''')
def fr_(p,part,inf): return conj(p,part,inf)
u.verbe('ghamer','ghamer','غامر',['prendre un risque, risquer'],('b1-47-medias',0,0),([('charek','ghamer'),('chark','ghamr')],[('شارك','غامر')]),conj(['risque','risques','risque','risquons','risquez','risquent'],'risqué','risquer'),'regulier',None,'Formes d’après le modèle de charek.',[
 "kenza ghamrat b flousha. || Kenza| a risqué|2,3 son argent.",
 "ila ma_ghamertich, ma_ghadich_trbe7. || Si| tu ne prends pas de risque,| tu ne gagneras pas.",
 "ma_bghitch nghamer b ddar. || Je ne veux pas| risquer| -| la maison.".replace("| risquer| -| la maison","|1,2 risquer|3 la maison"),
 "3lach katghamer b koulchi? || Pourquoi|1,2 risques-tu|3 tout ?",
 "jeddi 3emrou ma ghamer. || Mon grand-père|1,2,3 n’a jamais pris de risque.",
 "ghadi_nghamer, w nchouf. || Je vais prendre le risque,| et| je verrai.",
 "had lmoustatmir ma_kayghamerch. || Cet| investisseur| ne prend pas de risques.",
 "ghamerna, w rbe7na. || Nous avons pris un risque,| et| nous avons gagné."])
u.verbe('stetmer','stetmer','ستتمر',['investir (dans, avec f)'],('a2-23-medecin',1,0),([('sta3mel','stetmer'),('sta3ml','stetmr')],[('ستعمل','ستتمر')]),conj(['investis','investis','investit','investissons','investissez','investissent'],'investi','investir'),'regulier','conjug_past.csv:450','Conjugaison donnée par la source : conjug_past.csv, conjug_present.csv et imperatives.csv.',[
 "bghit nstetmer f had lmechrou3. || Je veux| investir| dans| ce| projet.",
 "ch7al ghadi_tstetmer? || Combien| vas-tu investir ?",
 "lalla kenza stetmrat f jouj dyal lma7ellat. ||0,1 Madame Kenza| a investi| dans| deux|5,6 boutiques.",
 "ma_kanstetmerch f jjmal! || Je n’investis pas| dans| les chameaux !",
 "stetmerna 3echr_alaf derhem. || Nous avons investi| dix mille| dirhams.",
 "chkoun ghadi_ystetmer m3ana? || Qui| va investir| avec nous ?",
 "stetmer f rasek 9bel! || Investis| en| toi| d’abord !",
 "3emmi stetmer f wa7ed lma7ell Sghir. || Mon oncle| a investi| dans|3 un|5 petit|4 local."])

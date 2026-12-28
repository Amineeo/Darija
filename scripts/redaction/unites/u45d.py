from u45c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:reste','vocabulaire',"ba9i 3endna : « il nous reste ».",p="ba9i_3endna mitayn derhem. || Il nous reste| deux cents| dirhams.",c=["Nous avons dépensé deux cents dirhams.","Il nous reste deux cents dirhams.","Il nous manque deux cents dirhams."],b=1)
E(1,'trou',"Compléter : il ne me reste plus",'n:reste','negation',"« Ne… plus » : ma b9ach.",p="ma_b9ach 3endi lflous. || 0,1Je n’ai plus| d’argent.",s=0,d=['ba9i','mazal'])
E(1,'transformation',"Dire la même chose pour « nous »",'n:reste','personne',"ba9i ne change pas avec la personne. On la dit après 3end- : 3endna.",p="ba9i_3endi chwiya d lflous. || Il me reste|1,2 un peu| d’argent.",r=["ba9i_3endna chwiya d lflous. || Il nous reste|1,2 un peu| d’argent."])
E(1,'ordre',O,'n:reste','ordre',"ch7al, puis ba9i 3endek, puis la chose.",p="ch7al ba9i_3endek d lflous? || Combien| te reste-t-il| d’|argent ?",o=[[0,2,3,1]])
E(1,'trou',"Compléter : on m’a prélevé",'9et3ou-liya','vocabulaire',"9eT3ou liya, mot à mot « ils ont coupé pour moi ».",p="9eT3ou_liya mya derhem men SSalir. || On m’a prélevé| cent| dirhams| sur|4 mon salaire.",s=0,d=['ba9i_3endi','3Tit'])
E(1,'association',"Relier chaque mot à son sens",'mitayn alf mizaniya masrouf kafi','vocabulaire',"mizaniya, c’est le budget prévu. maSrouf, c’est l’argent que l’on dépense tous les jours.",a=[('mitayn','deux cents'),('alf','mille'),('mizaniya','budget'),('masrouf','argent des dépenses, argent de poche'),('kafi','suffisant')])
E(1,'trou',"Compléter : suffisant (en parlant de l’argent)",'kafi','accord',"lflous se comporte comme un pluriel : kafyin.",p="wach had lflous kafyin? || Est-ce que| cet| argent| est suffisant ?",s=3,d=['kafi','kafya'])
E(1,'saisie',W,'n:reste mitayn','vocabulaire',"ba9i 3endi, puis la somme.",e="Dis qu’il te reste deux cents dirhams.",r=["ba9i_3endi mitayn derhem. || Il me reste| deux cents| dirhams.","3endi ba9i mitayn derhem. || J’ai| encore| deux cents| dirhams.","ba9i liya mitayn derhem. || 0Il |1me |0reste |2deux cents| dirhams."])
E(1,'saisie',W,'7seb','personne',"7seb à un homme, 7esbi à une femme. liya : « pour moi ».",e="Au café, demande poliment au serveur de te compter ça. (ça : hadchi)",r=["7seb liya hadchi, 3afak. || 0Compte|1-moi| ça,| s’il te plaît.","3afak 7seb liya hadchi. || S’il te plaît,|1 compte|2-moi| ça.","7seb liya hadchi 3afak. || 0Compte|1-moi| ça,| s’il te plaît."])
E(1,'replique',Q,'n:reste kafi','vocabulaire',"Dire ce qui reste, c’est donner une somme.",x="Salma te demande : « ch7al ba9i 3endek had chchher? »",c=[("ba9i_3endi mitayn derhem. ma_kafyinch. || Il me reste| deux cents| dirhams.| Ça ne suffit pas.",True,"Oui : la somme, puis ton avis."),("ghadi nmchi l lbanka. || Je vais| aller| à| la banque.",False,"Salma demande une somme."),("mizaniya Sghira bezzaf. || 1Un |2très |1petit |0budget.",False,"C’est vague : on attend un chiffre.")])
E(1,'saisie',R,'n:reste','negation',"Avec walou, pas de -ch : ma b9a walou.",e="On te demande : « wach ba9i 3endek lflous? » Réponds que non, tu n’as plus d’argent.",r=["la, ma_b9ach 3endi lflous. || Non,|1,2 je n’ai plus| d’argent.","la, ma_b9awch 3endi lflous. || Non,|1,2 je n’ai plus| d’argent.","ma_b9ach 3endi lflous. || 0,1Je n’ai plus| d’argent.","la, ma_b9a 3endi walou. || Non,|1,2 il ne me reste| rien.","la, ma_b9a walou. || Non,|1 il ne reste |2rien.","ma_b9a 3endi walou. || 0,1Il ne me reste| rien."])
u.lecon(1,"Combien nous reste-t-il ?","dire ce qu’il me reste et ce qui manque.",(0,3),['7seb mitayn alf kafi','mizaniya masrouf 9et3ou-liya'],"Repère ba9i et ma b9ach : il en reste, ou il n’y en a plus ?",'reste-p-1 reste-p-2 reste-p-7',
 ("« Il ne me reste plus d’argent » se dit :",["ma b9ach 3endi lflous","ma b9ach walou lflous","ba9i 3endi lflous"],0,"ma b9ach, puis 3endi, puis la chose."),'reste',"Dire combien il te reste pour finir le mois.")
# 2
E(2,'qcm',C,'n:prix-cout t9am-3liya','vocabulaire',"t9am 3liya : le total payé, une fois l’achat fait.",p="t9am_3liya ghali. || Ça m’a coûté| cher.",c=["C’est trop cher pour moi.","Ça ne coûte rien.","Ça m’a coûté cher."],b=2)
E(2,'trou',"Compléter : à combien est… ?",'dayer','accord',"ssa3a est un mot féminin : dayra.",p="bch7al dayra had ssa3a? || À combien| est| cette| montre ?",s=1,d=['dayer','dayrin'])
E(2,'transformation',"Poser la même question pour un pantalon (sserwal)",'dayer','accord',"sserwal est masculin : dayer.",p="bch7al dayra had ssa3a? || À combien| est| cette| montre ?",r=["bch7al dayer had sserwal? || À combien| est| ce| pantalon ?","ch7al dayer had sserwal? || À combien| est| ce| pantalon ?"])
E(2,'ordre',O,'n:prix-cout tale3','ordre',"Le nom, puis l’adjectif, puis chwiya.",p="ttaman Tale3 chwiya. || Le prix| est |2un peu |1élevé.",o=[])
E(2,'trou',"Compléter : convenable",'mounasib','vocabulaire',"mounasib : le prix te convient.",p="had ttaman mounasib. || Ce| prix| est convenable.",s=2,d=['Tale3','kafi'])
E(2,'association',"Relier chaque mot à son sens",'dara2ib t9edya tale3 kayswa mounasib','vocabulaire',"kayswa : ce que la chose coûte, ou ce qu’elle vaut.",a=[('dara2ib','impôts, taxes'),('t9edya','courses, provisions'),('tale3','élevé, qui monte'),('kayswa','ça coûte, ça vaut'),('mounasib','convenable, qui convient')])
E(2,'trou',"Compléter : ça coûte",'kayswa','vocabulaire',"ch7al kayswa : « combien ça coûte ».",p="wach 3aref ch7al kayswa? || Est-ce que| tu sais| combien| ça coûte ?",s=3,d=['kay7seb','t9am'])
E(2,'saisie',W,'n:prix-cout','vocabulaire',"ttaman, puis Tale3 chwiya.",e="Dis que le prix est un peu élevé.",r=["ttaman Tale3 chwiya. || Le prix| est |2un peu |1élevé.","had ttaman Tale3 chwiya. || Ce| prix| est |3un peu |2élevé.","ttaman ghali chwiya. || Le prix| est |2un peu |1élevé.","had ttaman ghali chwiya. || Ce| prix| est |3un peu |2élevé."])
E(2,'saisie',W,'n:prix-cout','personne',"À toi : t9am 3lik.",e="Demande à un ami combien lui a coûté le voyage. (le voyage : ssfer)",r=["bch7al t9am_3lik ssfer? || Combien| t’a coûté| le voyage ?","ch7al t9am_3lik ssfer? || Combien| t’a coûté| le voyage ?"])
E(2,'replique',Q,'n:prix-cout','vocabulaire',"Tale3 critique le prix, sans critiquer le vendeur.",x="Un vendeur te propose un sac à cinq cents dirhams. Tu trouves que c’est trop.",c=[("t9am_3liya ghali. || Ça m’a coûté| cher.",False,"Tu n’as pas encore acheté."),("ttaman Tale3 bezzaf. wach kayn chi ta5fiD{une_remise}? || Le prix| est |2très |1élevé.| Est-ce qu’|il y a|5,6 une remise ?",True,"Oui : tu juges le prix, puis tu demandes un geste."),("had ttaman mounasib. || Ce| prix| est convenable.",False,"C’est le contraire de ce que tu penses.")])
E(2,'saisie',R,'t9am-3liya','vocabulaire',"t9am 3liya, puis la somme.",e="On te demande : « bch7al t9am 3lik had sserwal? » Réponds qu’il t’a coûté deux cents dirhams.",r=["t9am_3liya mitayn derhem. || Ça m’a coûté| deux cents| dirhams.","t9am_3liya b mitayn derhem. || Ça m’a coûté|1,2 deux cents| dirhams.","mitayn derhem. || Deux cents| dirhams.","b mitayn derhem. || À| deux cents| dirhams.","chritou b mitayn derhem. || Je l’ai acheté| à| deux cents| dirhams."])
u.lecon(2,"Tout est cher !","demander un prix et dire s’il me convient.",(4,8),['dara2ib t9edya t9am-3liya','kayswa dayer tale3 mounasib'],"Repère les mots du prix : avant d’acheter, ou après ?",'prix-cout-p-1 prix-cout-p-2 prix-cout-p-4',
 ("« Ça m’a coûté cher » se dit :",["t9am ana ghali","t9am 3liya ghali","kayswa liya ghali"],1,"t9am, puis 3liya, puis ghali."),'prix-cout',"Demander un prix et donner ton avis.")
# 3
E(3,'qcm',C,'redd/passe','temps',"reddit : « j’ai rendu ».",p="reddit lflous l karim. || J’ai rendu| l’argent| à| Karim.",c=["J’ai rendu l’argent à Karim.","J’ai prêté l’argent à Karim.","Karim m’a rendu l’argent."],b=0)
E(3,'trou',"Compléter : j’ai touché",'n:verbes-doubles','temps',"Au passé, avec « je » : chedd + i + t.",p="cheddit SSalir lbare7. || J’ai touché| mon salaire| hier.",s=0,d=['kanchedd','chedd'])
E(3,'transformation',"Dire la même chose de Salma",'n:verbes-doubles','affixe',"Avec « elle », pas de i : reddat.",p="reddit SSerf. || J’ai rendu| la monnaie.",r=["salma reddat SSerf. || Salma| a rendu| la monnaie.","reddat SSerf. || Elle a rendu| la monnaie.","reddat salma SSerf. || 0,1Salma a rendu| la monnaie."])
E(3,'ordre',O,'n:verbes-doubles','ordre',"wach, le verbe, puis la chose.",p="wach redditi lktab? || Est-ce que| tu as rendu| le livre ?",o=[])
E(3,'conjugaison',"Conjuguer « rendre » au passé, avec « ils »",'redd/passe','personne',"« Ils » : reddou.",v=('redd','passe','3p','affirmatif'),p="reddou liya lflous. || 0Ils |1m’|0ont rendu |2l’argent.")
E(3,'association',"Relier chaque mot à son sens",'kansewwer msouldi ta5fid lakes kafi','vocabulaire',"kanSewwer : gagner de l’argent, dans la langue familière.",a=[('kansewwer','je gagne (de l’argent)'),('msouldi','soldé, en promotion'),('ta5fid','remise, réduction'),('lakes','la caisse'),('kafi','suffisant')])
E(3,'trou',"Compléter : soldé",'msouldi','vocabulaire',"msouldi vient du français « soldé ».",p="wach had SSak msouldi? || Est-ce que| ce| sac| est soldé ?",s=3,d=['kafi','fa9ir'])
E(3,'saisie',W,'chedd','temps',"cheddit, avec le i.",e="Dis que tu as touché ton salaire hier.",r=["cheddit SSalir lbare7. || J’ai touché| mon salaire| hier.","cheddit SSalir dyali lbare7. || J’ai touché|2 mon |1salaire| hier.","lbare7 cheddit SSalir. || Hier,| j’ai touché| mon salaire.","cheddit l5elSa lbare7. || J’ai touché| la paie| hier.","lbare7 cheddit l5elSa. || Hier,| j’ai touché| la paie."])
E(3,'saisie',W,'ta5fid','vocabulaire',"wach kayn, puis chi ta5fiD.",e="Dans un magasin, demande s’il y a une remise.",r=["wach kayn chi ta5fiD? || Est-ce qu’|il y a|2,3 une remise ?","wach kayn tta5fiD? || Est-ce qu’|il y a| une remise ?","wach kayn chi Sould? || Est-ce qu’|il y a|2,3 des soldes ?","kayn chi ta5fiD? || Il y a|1,2 une remise ?","wach 3endkoum chi ta5fiD? || Est-ce que| vous avez|2,3 une remise ?","wach dayrin chi ta5fiD? || Est-ce que| vous faites|2,3 une remise ?"])
E(3,'replique',Q,'lakes','vocabulaire',"On cherche un lieu : fin kayna.",x="Dans un grand magasin, tu veux payer. Tu ne trouves pas où.",c=[("bch7al dayra lakes? || À combien| est| la caisse ?",False,"Tu demandes le prix de la caisse !"),("smou7at, fin kayna lakes? || Excusez-moi,| où| se trouve| la caisse ?",True,"Oui : une question claire et polie."),("reddit lakes. || J’ai rendu| la caisse.",False,"Cela n’a pas de sens ici.")])
E(3,'saisie',R,'redd/passe','temps',"reddit, puis lflous. Déjà fait : le passé.",e="On te demande : « wach redditi lflous l karim? » Réponds que oui, tu les as rendus hier.",r=["iyeh, reddithoum lbare7. || Oui,| je les ai rendus| hier.","iyeh, reddithoum lih lbare7. || Oui,| je les |2lui |1ai rendus| hier.","iyeh, reddit lflous lbare7. || Oui,| j’ai rendu| l’argent| hier.","iyeh, reddit lih lflous lbare7. || Oui,|1 je |2lui |1ai rendu| l’argent| hier.","iyeh, lbare7. || Oui,| hier."])
u.lecon(3,"La machine à café","parler d’un achat et rendre de l’argent.",(9,12),['redd chedd kansewwer','msouldi ta5fid lakes'],"Repère le i qui s’ajoute au passé : avec qui ?",'verbes-doubles-p-1 verbes-doubles-p-2 verbes-doubles-p-3',
 ("« J’ai rendu » se dit :",["reddt","redd","reddit"],2,"Verbe doublé : un i, puis le t de « je »."),'verbes-doubles',"Raconter un achat en promotion.")
# 4
E(4,'qcm',C,'t5ellest','vocabulaire',"5elleS : payer. t5elleS : être payé.",p="mazal ma_t5elleStch had chchher. || 0,1Je n’ai pas encore été payé| ce| mois-ci.",c=["Je n’ai pas encore payé ce mois-ci.","Je n’ai pas encore été payé ce mois-ci.","On m’a payé ce mois-ci."],b=1)
E(4,'trou',"Compléter : changer (de l’argent)",'nserref','vocabulaire',"nSerref : des devises, ou un gros billet.",p="fin n9der nSerref lflous? || Où| puis-je| changer| de l’argent ?",s=2,d=['nchedd','n7seb'])
E(4,'transformation',"Dire la même chose au futur, avec « demain »",'redd','temps',"ghadi, puis la forme courte : ghadi nredd.",p="reddit lik lflous. || 0Je |1t’|0ai rendu |2l’argent.",r=["ghadi_nredd lik lflous ghedda. || 0Je |1te |0rendrai |2l’argent| demain.","ghadi_nredd lik ghedda lflous. || 0Je |1te |0rendrai |3l’argent |2demain.","ghedda nredd lik lflous. || Demain,|1 je |2te |1rends |3l’argent.","ghedda ghadi_nredd lik lflous. || Demain,|1 je |2te |1rendrai |3l’argent."])
E(4,'ordre',O,'n:verbes-doubles kount','ordre',"Le verbe, le nom, puis le lieu.",p="7ellina kount f lbanka. || Nous avons ouvert| un compte| à| la banque.",o=[[2,3,0,1]])
E(4,'trou',"Compléter : la paie",'5elsa','vocabulaire',"l5elSa : l’argent que l’on touche.",p="ma_cheddinach l5elSa. || Nous n’avons pas touché| la paie.",s=1,d=['lkount','tt9edya'])
E(4,'association',"Relier chaque mot à son sens",'lakart-bounkir kach kount 9aren 5elsa','vocabulaire',"b lkach ou b lakart : deux façons de payer.",a=[('lakart-bounkir','la carte bancaire'),('kach','espèces, argent liquide'),('kount','compte (à la banque)'),('9aren','compare'),('5elsa','paie')])
E(4,'conjugaison',"Conjuguer « toucher (de l’argent) » au présent, avec « nous »",'chedd/present','personne',"« Nous » : kancheddou.",v=('chedd','present','1p','affirmatif'),p="melli kancheddou l5elSa, kan5ellSou lkra. || Quand| nous touchons| la paie,| nous payons| le loyer.")
E(4,'saisie',W,'lakart-bounkir','vocabulaire',"wach n9der n5elleS b lakart.",e="À la caisse, demande si tu peux payer par carte.",r=["wach n9der n5elleS b lakart_bounkir? || Est-ce que| je peux| payer| par| carte bancaire ?","wach n9der n5elleS b lakart{la_carte#nom-}? || Est-ce que| je peux| payer| par| carte ?","wach n9der n5elleS b lkarTa{la_carte#nom-}? || Est-ce que| je peux| payer| par| carte ?","n9der n5elleS b lakart{la_carte#nom-}? || Je peux| payer| par| carte ?","n9der n5elleS b lkarTa{la_carte#nom-}? || Je peux| payer| par| carte ?","wach moumkin n5elleS b lakart{la_carte#nom-}? || Est-ce qu’|il est possible| de payer| par| carte ?"])
E(4,'saisie',W,'9aren','vocabulaire',"9aren, puis 9bel ma techri.",e="Conseille à un ami de comparer les prix avant d’acheter. (acheter, avec « tu » : techri)",r=["9aren ttaman 9bel_ma techri. || Compare| les prix| avant d’|acheter.","9aren l2atmina 9bel_ma techri. || Compare| les prix| avant d’|acheter.","9bel_ma techri, 9aren ttaman. || Avant d’|acheter,| compare| les prix.","5aSSek t9aren ttaman 9bel_ma techri. || 0Tu dois| comparer| les prix| avant d’|acheter."])
E(4,'replique',Q,'kach lakart-bounkir','vocabulaire',"Proposer une solution, pas une excuse.",x="La caissière te dit : « smou7at, lmakina ma 5eddamach. » Tu as des billets sur toi.",c=[("ma_b9ach 3endi lkach. || 0,1Je n’ai plus| d’espèces.",False,"Si, tu as des billets sur toi."),("wa5a, n5elleS b lkach. || D’accord,| je paie| en| espèces.",True,"Oui : tu changes de moyen de paiement."),("fte7t kount f lbanka. || J’ai ouvert| un compte| à| la banque.",False,"Cela ne règle pas l’achat.")])
E(4,'saisie',R,'kach','vocabulaire',"b lkach suffit.",e="On te demande : « kach wella lakart? » Réponds que tu paies en espèces.",r=["b lkach. || En| espèces.","kach. || En espèces.","kach, 3afak. || En espèces,| s’il vous plaît.","b lkach, 3afak. || En| espèces,| s’il vous plaît.","ghadi n5elleS b lkach. || Je vais| payer| en| espèces.","n5elleS b lkach. || Je paie| en| espèces.","kan5elleS b lkach. || Je paie| en| espèces."])
u.lecon(4,"Carte ou espèces ?","payer, changer de l’argent et parler de ma paie.",(13,15),['lakart-bounkir kach nserref 9aren','kount 5elsa t5ellest'],"Repère les verbes doublés : 7ell, chedd, 7eTT.",'verbes-doubles-p-4 verbes-doubles-p-6 verbes-doubles-p-7',
 ("« J’ai mis l’argent sur le compte » se dit :",["7eTTit lflous f lkount","7eTTt lflous f lkount","7eTTat lflous f lkount"],0,"7eTT est un verbe doublé : 7eTTit, avec un i."),'verbes-doubles',"Payer de deux façons différentes.")
# 5
E(5,'qcm',C,'kanjme3-lflous','vocabulaire',"kanjme3 lflous : mot à mot « je ramasse l’argent ».",p="kanjme3_lflous bach nsafer. || J’économise| pour| voyager.",c=["Je dépense tout en voyage.","J’ai besoin d’argent pour voyager.","J’économise pour voyager."],b=2)
E(5,'trou',"Compléter : partageons",'n9esmou','personne',"yallah, puis la forme de « nous » : n9esmou.",p="yallah n9esmou l7sab! || Allez,| partageons| l’addition !",s=1,d=['9semna','n7seb'])
E(5,'transformation',"Passer à « il ne reste plus »",'n:reste','negation',"ba9i devient ma b9ach.",p="ba9i_3endna lkach. || Il nous reste| des espèces.",r=["ma_b9ach 3endna lkach. || 0,1Nous n’avons plus| d’espèces."])
E(5,'ordre',O,'n:reste','ordre',"ila introduit la condition. jme3, à un homme : « mets de côté ».",p="ila ba9i_3endek lflous, jme3{mets_de_côté@kanjme3-lflous} chwiya. || S’|il te reste| de l’argent,|3 mets-en |4un peu |3de côté.",o=[[3,4,0,1,2]])
E(5,'trou',"Compléter : la dette",'din','vocabulaire',"ddin : l’argent que l’on doit.",p="mazal ma_5elleSch ddin. || 0,1Il n’a pas encore payé| la dette.",s=2,d=['ttaman','SSerf'])
E(5,'association',"Relier chaque mot à son sens",'fa9ir kantberre3 din n9esmou kanjme3-lflous','vocabulaire',"kantberre3 b lflous : tu donnes de l’argent à ceux qui en ont besoin.",a=[('fa9ir','pauvre'),('kantberre3','je fais un don'),('din','dette'),('n9esmou','partager (avec « nous »)'),('kanjme3-lflous','j’économise, je mets de l’argent de côté')])
E(5,'conjugaison',"Conjuguer « rendre » au futur, avec « nous »",'redd/futur','personne',"« Nous » : ghadi nreddou.",v=('redd','futur','1p','affirmatif'),p="ghadi_nreddou lkridi had l3am. || Nous allons rembourser| le crédit| cette| année.")
E(5,'saisie',W,'kanjme3-lflous','vocabulaire',"kanjme3 lflous, puis bach nsafer.",e="Dis que tu économises pour voyager.",r=["kanjme3_lflous bach nsafer. || J’économise| pour| voyager.","ana kanjme3_lflous bach nsafer. || Moi,| j’économise| pour| voyager.","kanjme3 flous bach nsafer. || 0J’économise| de l’argent| pour| voyager.","kanjme3_lflous l ssfer. || J’économise| pour| le voyage."])
E(5,'saisie',W,'n9esmou','vocabulaire',"yallah n9esmou, puis l7sab.",e="Au restaurant avec des amis, propose de partager l’addition.",r=["yallah n9esmou l7sab. || Allez,| partageons| l’addition.","n9esmou l7sab? || On partage| l’addition ?","wach n9esmou l7sab? || Est-ce qu’|on partage| l’addition ?","yallah n9essmou l7sab. || Allez,| partageons| l’addition.","n9essmou l7sab? || On partage| l’addition ?"])
E(5,'replique',Q,'redd n:reste','vocabulaire',"Promettre une date rassure celui qui a prêté.",x="Un ami t’a prêté de l’argent. Il te demande gentiment quand tu le rendras. Tu seras payé vendredi.",c=[("ma_5elleSch ddin. || Il n’a pas payé| la dette.",False,"On parle de toi, pas de lui."),("yallah n9esmou l7sab! || Allez,| partageons| l’addition !",False,"Vous n’êtes pas au restaurant."),("ghadi_nredd lik lflous nhar jjem3a, melli nchedd l5elSa. || 0Je |1te |0rendrai |2l’argent|3,4 vendredi,| quand| je toucherai| la paie.",True,"Oui : une date précise et la raison.")])
E(5,'saisie',R,'redd','temps',"ghadi nredd lik lflous, puis le jour.",e="Un ami te demande : « imta ghadi tredd liya lflous? » Réponds : « Demain, si Dieu veut. »",r=["ghedda, nchallah. || Demain,| si Dieu veut.","ghedda nchallah. || Demain,| si Dieu veut.","ghadi_nredd lik lflous ghedda, nchallah. || 0Je |1te |0rendrai |2l’argent| demain,| si Dieu veut.","ghadi_nreddhoum lik ghedda, nchallah. || 0Je |1te |0les rendrai |2demain,| si Dieu veut."])
u.lecon(5,"Le mois est long","mettre de l’argent de côté et rembourser quelqu’un.",(16,19),['kanjme3-lflous n9esmou din','fa9ir kantberre3'],"Repère ce qui reste, et à qui.",'reste-p-3 reste-p-4 reste-p-12',
 ("« Il nous reste deux cents dirhams » se dit :",["kanb9aw mitayn derhem","ba9i 3endna mitayn derhem","ba9i 3endi mitayn derhem"],1,"ba9i ne change pas avec la personne. On la dit après 3end- : 3endna."),'reste',"Faire le budget de ta semaine.",True)
u.defs('''
kat9bel ; كتقبل ; verbe ; - ; kat.كت.p+9bel.قبل.r ; tu acceptes
kat9eblou ; كتقبلو ; verbe ; - ; kat.كت.p+9ebl.قبل.r+ou.و.s ; vous acceptez
ddoular ; الدولار ; nom ; - ; d.ال.a+doular.دولار.r ; le dollar, les dollars
settin ; ستّين ; nombre ; - ; - ; soixante
jme3ti ; جمعتي ; verbe ; kanjme3-lflous ; jme3.جمع.r+ti.تي.s ; tu as mis de côté
katjme3 ; كتجمع ; verbe ; kanjme3-lflous ; kat.كت.p+jme3.جمع.r ; tu mets de côté
ddemm ; الدمّ ; nom ; a2-23-demm ; d.ال.a+demm.دمّ.r ; le sang
ghatt5elleS ; غاتتخلّص ; verbe ; t5ellest ; ghat.غات.p+t5elleS.تخلّص.r ; tu vas être payé
kanDenn ; كنضنّ ; verbe ; b1-39-denn ; - ; je crois
5aSSou ; خاصّو ; verbe ; a1-16-5assni ; 5aSS.خاصّ.r+ou.و.o ; il doit, il lui faut
ykoun ; يكون ; verbe ; a1-02-kan ; y.ي.p+koun.كون.r ; être, avec « il »
ma7allat ; محلّات ; nom ; a2-19-ma7al ; ma7all.محلّ.r+at.ات.s ; magasins
dyour ; ديور ; nom ; - ; - ; maisons
Tel3ou ; طلعو ; verbe ; a1-16-tle3 ; Tel3.طلع.r+ou.و.s ; ils ont monté
doular ; دولار ; nom ; - ; - ; dollar
katneDDem ; كتنظّم ; verbe ; b1-41-neddem ; kat.كت.p+neDDem.نظّم.r ; tu organises
flousek ; فلوسك ; nom ; a1-03-flous ; flous.فلوس.r+ek.ك.o ; ton argent
flousou ; فلوسو ; nom ; a1-03-flous ; flous.فلوس.r+ou.و.o ; son argent
l9mer ; القمر ; nom ; - ; l.ال.a+9mer.قمر.r ; le jeu, les jeux d’argent
hahiya ; هاهيا ; expression ; - ; - ; la voici
weSlat ; وصلات ; verbe ; a1-05-wselna ; weSl.وصل.r+at.ات.s ; elle est arrivée, elle s’élève
5emsTach ; خمسطاش ; nombre ; - ; - ; quinze
3Taha ; عطاها ; verbe ; a2-32-3ta ; 3Ta.عطا.r+ha.ها.o ; il lui a donné
tsellefni ; تسلّفني ; verbe ; b1-38-sellef ; t.ت.p+sellef.سلّف.r+ni.ني.o ; me prêter, avec « tu »
ysellefni ; يسلّفني ; verbe ; b1-38-sellef ; y.ي.p+sellef.سلّف.r+ni.ني.o ; me prêter, avec « il »
ma_bghach ; ما بغاش ; verbe ; a1-03-bgha ; - ; il n’a pas voulu
ghanjib ; غانجيب ; verbe ; a2-17-jab ; ghan.غان.p+jib.جيب.r ; je vais apporter, je vais trouver
ma_3endouch ; ما عندوش ; verbe ; a1-02-3endi ; - ; il n’a pas
5serti ; خسرتي ; verbe ; a2-31-5ser ; 5ser.خسر.r+ti.تي.s ; tu as dépensé, tu as perdu
5sert ; خسرت ; verbe ; a2-31-5ser ; 5ser.خسر.r+t.ت.s ; j’ai dépensé, j’ai perdu
5ser ; خسر ; verbe ; a2-31-5ser ; - ; il a perdu
ghadi_ytzadou ; غادي يتزادو ; verbe ; - ; - ; ils vont augmenter
rizou ; ريزو ; nom ; a1-14-rizou ; - ; réseau
ttilifoun ; التيليفون ; nom ; a1-14-tilifoun ; - ; le téléphone
ma_ghaliyach ; ما غالياش ; adjectif ; a1-04-ghali ; - ; elle n’est pas chère
r5iSa ; رخيصة ; adjectif ; a1-04-r5is ; r5iS.رخيص.r+a.ة.s ; bon marché
ma_kan9eblouch ; ما كنقبلوش ; verbe ; - ; - ; nous n’acceptons pas
sme7 ; سمح ; verbe ; b1-42-sme7 ; - ; pardonne, excuse
n9essem ; نقسّم ; verbe ; n9esmou ; n.ن.p+9essem.قسّم.r ; partager, avec « je »
n5ellSouh ; نخلّصوه ; verbe ; a2-28-5elles ; n.ن.p+5ellS.خلّص.r+ou.و.s+h.ه.o ; le payer, avec « nous »
n5ellSou ; نخلّصو ; verbe ; a2-28-5elles ; n.ن.p+5ellS.خلّص.r+ou.و.s ; payer, avec « nous »
la5our ; لاخور ; adjectif ; a2-17-a5our ; - ; l’autre
chekrat ; شكرات ; verbe ; - ; chekr.شكر.r+at.ات.s ; elle a remercié
lproudwi ; الپرودوي ; nom ; - ; l.ال.a+proudwi.پرودوي.r ; le produit
chrah ; شراه ; verbe ; a1-04-chra ; chra.شرا.r+h.ه.o ; il l’a acheté
sellmat ; سلّمات ; verbe ; a2-32-sellem ; sellm.سلّم.r+at.ات.s ; elle a salué
btisama ; بتسامة ; nom ; - ; - ; sourire
ma_bin ; ما بين ; preposition ; a1-10-bin ; - ; entre
ma7allat ; محلّات ; nom ; a2-19-ma7al ; ma7all.محلّ.r+at.ات.s ; magasins
lma7allat ; المحلّات ; nom ; a2-19-ma7al ; l.ال.a+ma7allat.محلّات.r ; les magasins
ttamanat ; التمنات ; nom ; a1-04-taman ; t.ال.a+tamanat.تمنات.r ; les prix
ghay5aSSni ; غيخصّني ; verbe ; a1-16-5assni ; ghay.غي.p+5aSS.خصّ.r+ni.ني.o ; je vais devoir
ma_mezyanach ; ما مزياناش ; adjectif ; a1-01-mezyan ; - ; pas bonne
SSTouk ; السطوك ; nom ; - ; S.ال.a+STouk.سطوك.r ; le stock
tayban ; تيبان ; verbe ; b1-39-ban ; tay.تي.p+ban.بان.r ; il semble
nchedd ; نشدّ ; verbe ; chedd ; n.ن.p+chedd.شدّ.r ; prendre, avec « je »
tchedd ; تشدّ ; verbe ; chedd ; t.ت.p+chedd.شدّ.r ; tenir, avec « tu »
tilifounek ; تيليفونك ; nom ; a1-14-tilifoun ; tilifoun.تيليفون.r+ek.ك.o ; ton téléphone
rrizou ; الريزو ; nom ; a1-14-rizou ; r.ال.a+rizou.ريزو.r ; le réseau
redditih ; ردّيتيه ; verbe ; redd ; reddi.ردّي.r+ti.تي.s+h.ه.o ; tu l’as rendu
bayen ; باين ; adjectif ; b1-39-ban ; - ; clair, visible
t5elleS ; تخلّص ; verbe ; a2-28-5elles ; t.ت.p+5elleS.خلّص.r ; payer, avec « tu »
ma_kayna ; ما كاينة ; negation ; a1-07-kayn ; - ; il n’y a
rrestoura ; الريسطورا ; nom ; a1-08-restoura ; - ; le restaurant
''')
ec=u.ec
for r,t in [
(1223,"wach 3endek flous kafyin? || Est-ce que| tu as |3assez d’|2argent ?"),
(1158,"wach hadchi kafi? || Est-ce que| ça| suffit ?"),
(1195,"hadchi kafi. || Ça| suffit."),
(2107,"wach 3aref ch7al kayswa? || Est-ce que| tu sais| combien| ça coûte ?"),
(2462,"kayswa 3echrin derhem l ssa3a. || Ça coûte| vingt| dirhams|3,4 de l’heure."),
(2330,"fin n9der nSerref ddoular? || Où| puis-je| changer| des dollars ?"),
(8114,"houwa fa9ir. || Il| est pauvre."),
(12529,"n9der n5elleS b lkarTa{la_carte@lakart-bounkir}? || Je peux| payer| par| carte ?"),
(1272,"wach kat9bel lakart_bounkir? || Est-ce que| tu acceptes| la carte bancaire ?"),
(1293,"sme7 lina, ma_kan9eblouch lakart_bounkir. || 0Excuse|1-nous,| nous n’acceptons pas| la carte bancaire."),
(2353,"wach kat9eblou ddoular? || Est-ce que| vous acceptez| les dollars ?"),
(12536,"wach n9der n9essem ttaman, neSS n5ellSouh b lkarTa{la_carte@lakart-bounkir} w neSS la5our kach? || Est-ce que| je peux| partager| le prix :| la moitié| payée| par| carte,| et|10 l’autre |9moitié|11 en espèces ?"),
(7434,"wach dayrin ta5fiD? || Est-ce que| vous faites| une remise ?"),
(2534,"3afak 7seb liya hadchi. || S’il te plaît,|1 compte|2-moi| ça."),
(1297,"kay7esbou mitayn w settin derhem l nnhar. || Ils comptent| deux cent|2,3 soixante| dirhams|5,6 par jour."),
(9459,"DDara2ib ghadi_ytzadou. || Les impôts| vont augmenter."),
(7334,"fte7t kount f lbanka. || J’ai ouvert| un compte| à| la banque."),
(9457,"ma_5elleSch ddin. || Il n’a pas payé| la dette."),
(9000,"bch7al dayer had sserwal? || À combien| est| ce| pantalon ?"),
(1276,"ch7al dayra? || Combien| ça coûte ?"),
(7864,"had ttaman mounasib. || Ce| prix| est convenable."),
(1278,"ch7al katSewwer d lflous? || 0Combien |2d’|3argent |1gagnes-tu ?"),
(7732,"9eT3ou_liya men SSalir. || On m’a fait une retenue| sur| le salaire."),
(7628,"t9am_3liya ghali. || Ça m’a coûté| cher."),
(7629,"t9am_3liya r5iS. || Ça m’a coûté| peu cher."),
(11891,"moulat_lakes chekrat lkliyan 3la lproudwi lli chrah. || La caissière| a remercié| le client| pour| le produit| qu’|il a acheté."),
(11875,"moulat_lakes sellmat 3la lkliyan b btisama kbira. || La caissière|1,2 a salué| le client| avec|6 un grand |5sourire."),
(12544,"kanDenn 5aSSou ykoun msouldi. || Je crois| qu’il devrait| être| soldé."),
(11888,"lkliyan 9aren{il_a_comparé} l2atmina ma_bin bezzaf d lma7allat. || Le client| a comparé| les prix| entre| beaucoup| de| magasins."),
(11876,"ttaman kan Tale3 chwiya. || Le prix| était |3un peu |2élevé."),
(11697,"ttamanat d ddyour Tel3ou had l3am. || Les prix| des|2 maisons| ont monté| cette| année."),
(2195,"yallah n9esmou! || Allez,| partageons !"),
(11600,"lkliyan 5elleS mitayn doular. || Le client| a payé| deux cents| dollars."),
(7957,"kifach katjme3 lflous? || Comment| mets-tu de côté| de l’argent ?"),
(7958,"wach jme3ti chi flous? || Est-ce que| tu as mis de côté|2,3 de l’argent ?"),
(9456,"tberre3t b ddemm. || J’ai donné|1,2 mon sang."),
(7222,"mazal ma_t5elleStch. || 0,1Je n’ai pas encore été payé."),
(7223,"imta ghatt5elleS? || Quand| seras-tu payé ?"),
(5833,"ghay5aSSni ngoul belli l5elSa ma_mezyanach hna. || Je dois| dire| que| la paie| n’est pas bonne| ici."),
(12091,"5aSSni nechri chi t9edya men_be3d. || Je dois| acheter|2,3 des provisions| plus tard."),
(2250,"bghit nmchi nt9edda. || Je veux| aller| faire les courses."),
(7101,"ghanmchi nt9edda daba. || Je vais| faire les courses| maintenant."),
(12054,"kifach katneDDem flousek? || Comment| organises-tu| ton argent ?"),
(2865,"ba9i_3endi lflous men 3id_miladi. || Il me reste| de l’argent| de| mon anniversaire."),
(6307,"hahiya lfaktoura dyalek, weSlat 5emsTach derhem. || Voici|2 ta |1facture,| elle s’élève à| quinze| dirhams."),
(7627,"5sert bezzaf d lflous. || J’ai dépensé| beaucoup| d’|argent."),
(7737,"fin 5serti SSalir dyalek? || Où| as-tu dépensé|3 ton |2salaire ?"),
(8356,"ma_3endouch flous daba. || Il n’a pas| d’argent| en ce moment."),
(2345,"wa5a tsellefni chi flous? || Tu veux bien| me prêter|2,3 de l’argent ?"),
(7801,"ma_bghach ysellefni. || Il n’a pas voulu| me prêter d’argent."),
(7800,"mnin ghanjib lflous? || D’où| vais-je sortir| l’argent ?"),
(11625,"chkoun lli 3Taha lflous? || Qui| est-ce qui| lui a donné| l’argent ?"),
(9400,"5ser flousou f l9mer. || Il a perdu| son argent| au|3 jeu."),
(8044,"ma_b9ach 3endi lwe9t. || 0,1Je n’ai plus| le temps."),
(1872,"ma_b9a walou. || 0Il ne reste |1rien."),
(7315,"ma_b9ach atay. || Il n’y a plus| de thé."),
(9684,"ma_b9ach f SSTouk. || Il n’y en a plus| en| stock."),
(8057,"ba9i_3endi l5edma bezzaf. || J’ai encore |2beaucoup de |1travail."),
(2105,"wa5a tchedd hadi? || Tu veux bien| tenir| ça ?"),
(428,"chefti wach tilifounek chedd{il_a_pris} rrizou? || Tu as vu| si| ton téléphone| a pris| le réseau ?"),
(481,"choukran 7it redditih{tu_l’as_rendu} bayen. || Merci| de| l’avoir rendu| clair."),
(6330,"ma_3reftch chkoun ghadi_y5elleS. || Je ne sais pas| qui| va payer."),
(1898,"machi mouchkil 3endek t5elleS 3liya, yak? || 0,1Ça ne |2te |1gêne pas| de payer| pour moi,| n’est-ce pas ?"),
(1271,"3endek chi_7aja r5iSa? || Tu as| quelque chose| de moins cher ?"),
(7190,"bch7al chriti had TToumoubil? || Combien| as-tu acheté| cette| voiture ?"),
(9561,"ma_kayna 7tta_7aja fabour. || 0Il n’y a |1rien |2de gratuit."),
(1294,"dik rrestoura ma_ghaliyach. || Ce| restaurant| n’est pas cher."),
]: ec(r,t)

from u57c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
''')
# 1
E(1,'qcm',C,'n:ne-veut-pas','vocabulaire',"ma bghach : il refuse de marcher.",p="lmouTour ma_bghach ydimari. || La moto| ne veut pas| démarrer.",c=["La moto a démarré.","La moto ne veut pas démarrer.","Il ne veut pas de moto."],b=1)
E(1,'trou',"Compléter : tordue",'m3ewwej','vocabulaire',"m3ewwja : elle n’est plus droite.",p="rrwiDa m3ewwja. || La roue| est tordue.",s=1,d=['t9ila','jdida'])
E(1,'transformation',"Même phrase, mais pour la voiture",'n:ne-veut-pas','accord',"TToumoubil est féminin : ma bghatch, tdimari.",p="lmouTour ma_bghach ydimari. || La moto| ne veut pas| démarrer.",r=["TToumoubil ma_bghatch tdimari. || La voiture| ne veut pas| démarrer."])
E(1,'ordre',O,'n:ne-veut-pas','ordre',"La chose, ma bghach, puis la forme courte.",p="lbab ma_bghach yt7ell. || La porte| ne veut pas| s’ouvrir.",o=[[1,2,0],[1,0,2]])
E(1,'association',A,'moutour m3ewwej t7errek dreb dimari','vocabulaire',"dimari : on démarre ; t7errek : cela bouge.",a=[('moutour','moto, mobylette'),('m3ewwej','tordu, de travers'),('t7errek','il a bougé, il s’est mis en marche'),('dreb','il a frappé, il a cogné'),('dimari','démarre (un moteur)')])
E(1,'trou',"Compléter : démarrer, avec « elle »",'dimari','temps',"Après ma bghatch, la forme courte : tdimari.",p="TToumoubil ma_bghatch tdimari f SSba7. || La voiture| ne veut pas| démarrer| le| matin.",s=2,d=['kaydimari','dimarit'])
E(1,'conjugaison',"Conjuguer « réparer » à l’impératif, avec « tu »",'sle7/imperatif','personne',"À un homme : Sle7.",v=('sle7','imperatif','2sm','affirmatif'),p="Sle7 lbouTouna, 3afak. || Répare| le bouton,| s’il te plaît.")
E(1,'saisie',W,'moutour n:ne-veut-pas','negation',"lmouTour est masculin : ma bghach.",e="Dis que ta moto ne veut pas démarrer. (démarrer, avec « il » : ydimari)",r=["lmouTour ma_bghach ydimari. || La moto| ne veut pas| démarrer.","lmouTour dyali ma_bghach ydimari. ||1 Ma |0moto| ne veut pas| démarrer.","ma_bghach ydimari lmouTour. ||2 La moto|0 ne veut pas|1 démarrer.","lmouTour dyali ma_bghach ydimari liya. ||1 Ma |0moto|2 ne veut pas|3,4 démarrer."])
E(1,'saisie',W,'n:ne-veut-pas','accord',"TToumoubil est féminin : fiha.",e="Dis que la voiture a un problème. (un problème : chi mouchkil)",r=["TToumoubil fiha chi mouchkil. || La voiture| a| un| problème.","fiha chi mouchkil TToumoubil. ||3 La voiture|0 a|1 un|2 problème.","TToumoubil fiha mouchkil. || La voiture| a| un problème.","TToumoubil 3endha chi mouchkil. || La voiture| a| un| problème.","kayn chi mouchkil f TToumoubil. || Il y a| un| problème| dans| la voiture."])
E(1,'replique',Q,'t7errek n:ne-veut-pas','vocabulaire',"On décrit la panne : ce qui refuse de marcher, puis le bruit.",x="Un mécanicien regarde ta voiture et te demande : « malha? »",c=[("ma_bghatch tdimari, w fiha chi Sda3. || Elle ne veut pas| démarrer,| et| elle fait| un| bruit.",True,"Oui : deux informations utiles pour lui."),("chritha hadi 3amayn. ||0 Je l’ai achetée|1,2 il y a deux ans.",False,"C’est vrai peut-être, mais il demande ce qu’elle a."),("koulchi bda kayt7errek. || Tout| commence| à bouger.",False,"Il demande la panne ; ici, tout bougerait.")])
E(1,'saisie',R,'n:ne-veut-pas','negation',"lbab est masculin : ma bghach yt7ell.",e="On te demande : « 3lach ma d5eltich? » Réponds : « La porte ne veut pas s’ouvrir. » (s’ouvrir, avec « il » : yt7ell)",r=["lbab ma_bghach yt7ell. || La porte| ne veut pas| s’ouvrir.","7it lbab ma_bghach yt7ell. || Parce que| la porte| ne veut pas| s’ouvrir.","ma_bghach yt7ell lbab. ||2 La porte|0 ne veut pas|1 s’ouvrir.","lbab ma_bghach yt7ell liya. || La porte| ne veut pas|2,3 s’ouvrir."])
u.lecon(1,"Elle ne veut pas démarrer !","dire qu’une machine refuse de marcher et décrire ce qu’elle a.",(0,3),['moutour dimari sle7','m3ewwej t7errek dreb'],"Repère ma bghach ou ma bghatch, puis le verbe à la forme courte.",'ne-veut-pas-p-1 ne-veut-pas-p-2 ne-veut-pas-p-6',
 ("« La voiture ne veut pas démarrer » se dit :",["TToumoubil ma bghach ydimari","TToumoubil ma bghatch tdimari","TToumoubil ma bghatch katdimari"],1,"TToumoubil est féminin, puis la forme courte : ma bghatch tdimari."),'ne-veut-pas',"Expliquer une panne au garage.")
# 2
E(2,'qcm',C,'n:faire-reparer','vocabulaire',"3Tit… l 7mida : je l’ai confié à Hmida.",p="3Tit lpisi l 7mida ySle7ou. || J’ai donné| l’ordinateur| à| Hmida| pour qu’il le répare.",c=["J’ai acheté un ordinateur à Hmida.","Hmida m’a donné son ordinateur.","J’ai donné l’ordinateur à Hmida pour qu’il le répare."],b=2)
E(2,'trou',"Compléter : les pièces",'9ita3','vocabulaire',"l9iTa3 dyal lghiyar : les pièces de rechange.",p="5aSSek tTleb l9iTa3 dyal lghiyar. || Il faut que tu| commandes| les pièces| de| rechange.",s=2,d=['lmesmar','l2iSla7'])
E(2,'transformation',"Même phrase, mais pour la voiture",'n:faire-reparer','accord',"TToumoubil est féminin : bach ttSle7.",p="ddit lmouTour l lgaraj bach ytSle7. || J’ai emmené| la moto| au|3 garage| pour| la faire réparer.",r=["ddit TToumoubil l lgaraj bach ttSle7. || J’ai emmené| la voiture| au|3 garage| pour| la faire réparer."])
E(2,'ordre',O,'n:faire-reparer','ordre',"Le verbe, la chose, puis 3end et la personne.",p="Sle7t tilifouni 3end 7mida. || J’ai fait réparer| mon téléphone| chez| Hmida.",o=[[2,3,0,1]])
E(2,'association',A,'9ita3 2isla7 9add tsaweb moutour','vocabulaire',"9add : quelqu’un arrange ; tSaweb : c’est réparé.",a=[('9ita3','pièces (d’un appareil)'),('2isla7','réparation'),('9add','il a arrangé, il a remis en état'),('tsaweb','il a été réparé'),('moutour','moto, mobylette')])
E(2,'trou',"Compléter : pour qu’il la répare",'n:faire-reparer','temps',"Après 3Tat… l karim, la forme courte : ySle7ha.",p="nadia 3Tat lpikala l karim ySle7ha. || Nadia| a donné| le vélo| à| Karim| pour qu’il le répare.",s=5,d=['kaySle7ha','nSle7ha'])
E(2,'conjugaison',"Conjuguer « réparer » au passé, avec « je »",'sle7/passe','personne',"« Je » au passé : Sle7t.",v=('sle7','passe','1s','affirmatif'),p="Sle7t lmouTour lbare7. || J’ai réparé| la moto| hier.")
E(2,'saisie',W,'tsaweb','accord',"TToumoubil est féminin : tSawbat.",e="Annonce que la voiture est réparée. (la voiture : TToumoubil)",r=["TToumoubil tSawbat. || La voiture| est réparée.","tSawbat TToumoubil. ||1 La voiture|0 est réparée.","TToumoubil tSle7at{est_réparée#verbe@b1-57-sle7=تصلحات}. || La voiture| est réparée.","TToumoubil t9addat{est_arrangée#verbe@b1-57-9add=تقادّات}. || La voiture| est réparée.","TToumoubil tSaybat{est_réparée#verbe@b1-57-tsaweb=تصايبات}. || La voiture| est réparée."])
E(2,'saisie',W,'n:faire-reparer sle7/forme_courte','temps',"fin n9der, puis la forme courte : nSle7.",e="Demande où tu peux faire réparer ton téléphone. (je peux : n9der ; mon téléphone : tilifouni)",r=["fin n9der nSle7 tilifouni? || Où| puis-je| faire réparer| mon téléphone ?","fin n9der nSle7 ttilifoun dyali? || Où| puis-je| faire réparer|4 mon |3téléphone ?","fin ymken liya nSle7 tilifouni? || Où|1,2 puis-je| faire réparer| mon téléphone ?","fin n9der nSaweb tilifouni? || Où| puis-je| faire réparer| mon téléphone ?","fin n9der nSle7 tilifouni, 3afak? || Où| puis-je| faire réparer| mon téléphone,| s’il te plaît ?"])
E(2,'replique',Q,'n:faire-reparer 2isla7','vocabulaire',"Pour conseiller : donne-le à quelqu’un qui sait.",x="Un ami te dit : « tilifouni ma bghach ych3el. ma 3reftch ach ndir. »",c=[("koulchi mriggel! || Tout| est nickel !",False,"Son téléphone est en panne : rien n’est en ordre."),("3Tih l lm3ellem ySle7ou. l2iSla7 machi ghali. || Donne-le| au|2 réparateur| pour qu’il le répare.| La réparation|5,6 n’est pas chère.",True,"Oui : une solution, et une raison de ne pas s’inquiéter."),("jbed rridou, 3afak. || Tire| le rideau,| s’il te plaît.",False,"Le rideau n’a rien à voir avec son téléphone.")])
E(2,'saisie',R,'n:faire-reparer','vocabulaire',"La personne chez qui l’on fait réparer : 3end.",e="On te demande : « chkoun Sle7 lik lmagana? » Réponds : « Je l’ai fait réparer chez Hmida. » (je l’ai réparée : Sle7tha)",r=["Sle7tha 3end 7mida. || Je l’ai fait réparer| chez| Hmida.","3Titha l 7mida ySle7ha. || Je l’ai donnée| à| Hmida| pour qu’il la répare.","7mida Sle7ha liya. || Hmida|2 me |1l’a réparée.","7mida lli Sle7ha. || C’est Hmida| qui| l’a réparée.","Sle7t lmagana 3end 7mida. || J’ai fait réparer| la montre| chez| Hmida."])
u.lecon(2,"Donne-le à Hmida","confier un objet à quelqu’un pour qu’il le répare.",(4,7),['9ita3 2isla7','9add tsaweb'],"Repère qui fait quoi : je donne, 3Tit, et l’autre répare, ySle7.",'faire-reparer-p-1 faire-reparer-p-2 faire-reparer-p-3',
 ("« J’ai donné la montre à Hmida pour qu’il la répare » se dit :",["3Tit lmagana l 7mida ySle7ha","3Tit lmagana l 7mida kaySle7ha","dert lmagana Sle7 7mida"],0,"3Tit, la chose, l et la personne, puis la forme courte : ySle7ha."),'faire-reparer',"Faire réparer un objet.")
# 3
E(3,'qcm',C,'n:ch7al-5ass-bach','vocabulaire',"ch7al d lwe9t : combien de temps.",p="ch7al 5aSSek d lwe9t bach tSle7ha? || Combien| te faut-il| de| temps| pour| la réparer ?",c=["Combien de temps te faut-il pour la réparer ?","Combien l’as-tu payée ?","Depuis quand est-elle réparée ?"],b=0)
E(3,'trou',"Compléter : le verre",'zaj','vocabulaire',"zzaj : la vitre ou le verre, la matière.",p="redd_balek, zzaj therres! || Attention,| le verre| s’est cassé !",s=1,d=['lplastik','lmesmar'])
E(3,'transformation',"Même question, mais à propos de l’argent",'n:ch7al-5ass-bach','vocabulaire',"d lwe9t : du temps ; d lflous : de l’argent.",p="ch7al 5aSS d lwe9t bach ttSle7? || Combien| faut-il| de| temps| pour| la faire réparer ?",r=["ch7al 5aSS d lflous bach ttSle7? || Combien| faut-il| d’|3 argent| pour| la faire réparer ?","ch7al d lflous 5aSS bach ttSle7? || Combien| d’|2 argent| faut-il| pour| la faire réparer ?","ch7al 5aSSni d lflous bach ttSle7? || Combien| me faut-il| d’|3 argent| pour| la faire réparer ?"])
E(3,'ordre',O,'n:ch7al-5ass-bach','ordre',"5aSSni, la durée, puis bach et le verbe.",p="5aSSni simana bach nSle7 lmouTour. || Il me faut| une semaine| pour| réparer| la moto.",o=[[2,3,4,0,1]])
E(3,'association',A,'3oudr mou3jiza ghlid zaj plastik','vocabulaire',"zaj casse, plastik beaucoup moins.",a=[('3oudr','excuse'),('mou3jiza','miracle'),('ghlid','gros, épais'),('zaj','verre (la matière), vitre'),('plastik','plastique')])
E(3,'trou',"Compléter : l’excuse",'3oudr','vocabulaire',"l3oudr : la raison donnée pour un retard.",p="chnou l3oudr dyalek lyoum? ||0 Quelle est|2 ton |1excuse| aujourd’hui ?",s=1,d=['lmouTour','rridou'])
E(3,'conjugaison',"Conjuguer « réparer » au futur, avec « je »",'sle7/futur','personne',"« Je » au futur : ghadi nSle7.",v=('sle7','futur','1s','affirmatif'),p="ghadi_nSle7 TTabla ghedda. || Je vais réparer| la table| demain.")
E(3,'saisie',W,'n:ch7al-5ass-bach','temps',"Le nom d’abord, ou bach et la forme courte.",e="Demande combien coûte la réparation. (la réparation : l2iSla7)",r=["bch7al l2iSla7? || Combien| la réparation ?","ch7al l2iSla7? || Combien| la réparation ?","bch7al l2iSla7, 3afak? || Combien| la réparation,| s’il te plaît ?","ch7al ttaman dyal l2iSla7? || Combien|1 le prix| de| la réparation ?","l2iSla7 bch7al? || La réparation,| c’est combien ?"])
E(3,'saisie',W,'n:ch7al-5ass-bach','personne',"« Il me faut » : 5aSSni.",e="Dis qu’il te faut deux jours. (deux jours : youmayn)",r=["5aSSni youmayn. || Il me faut| deux jours.","youmayn. || Deux jours."])
E(3,'replique',Q,'n:ch7al-5ass-bach 3oudr','vocabulaire',"Devant un retard, on redemande un délai précis.",x="Le réparateur te dit pour la troisième fois : « sme7 liya, ghedda nchallah! » Tu veux une réponse claire.",c=[("wa5a, 7ell rridou. || D’accord,| ouvre| le rideau.",False,"Cela ne parle pas du délai."),("hadi mou3jiza! || C’est| un miracle !",False,"Rien n’est encore réparé."),("goul liya ch7al 5aSSek d lwe9t bach tSle7ha. ||0,1 Dis-moi| combien| il te faut| de| temps| pour| la réparer.",True,"Oui : poli, mais précis.")])
E(3,'saisie',R,'n:ch7al-5ass-bach 9ita3','vocabulaire',"5aSSha, puis la durée.",e="On te demande : « ch7al 5aSS TToumoubil? » Réponds : « Il lui faut une semaine. » (une semaine : simana)",r=["5aSSha simana. || Il lui faut| une semaine.","TToumoubil 5aSSha simana. || La voiture,| il lui faut| une semaine.","simana. || Une semaine.","5aSSha wa7ed ssimana. || Il lui faut| environ| une semaine."])
u.lecon(3,"Une semaine, ou deux…","demander un prix et un délai avant de laisser un objet.",(8,11),['3oudr mou3jiza ghlid','zaj plastik'],"Repère la question : ch7al 5aSS, ce qu’on compte, puis bach.",'ch7al-5ass-bach-p-1 ch7al-5ass-bach-p-2 ch7al-5ass-bach-p-3',
 ("« Combien de temps te faut-il pour la réparer ? » se dit :",["ch7al 5aSSek d lwe9t bach katSle7ha?","ch7al 5aSSni d lwe9t bach tSle7ha?","ch7al 5aSSek d lwe9t bach tSle7ha?"],2,"« Te » : 5aSSek ; après bach, la forme courte : tSle7ha."),'ch7al-5ass-bach',"Discuter un prix et un délai.")
# 4
E(4,'qcm',C,'jbed/passe tournouvis','vocabulaire',"jebdat : elle a sorti.",p="jebdat tournouvis men SSendou9. || Elle a sorti| un tournevis| de| la caisse.",c=["Elle a rangé le tournevis dans la caisse.","Elle a sorti un tournevis de la caisse.","Elle cherche la caisse."],b=1)
E(4,'trou',"Compléter : la caisse",'sendou9','vocabulaire',"SSendou9 : on y range les outils.",p="chnou kayn f had SSendou9? || Qu’est-ce qu’| il y a| dans| cette| caisse ?",s=4,d=['lghiyar','l3oudr'])
E(4,'transformation',"Même ordre, mais à une femme",'jbed/imperatif','personne',"À une femme, on ajoute -i : jebdi.",p="jbed had l5iT. || Tire| ce| fil.",r=["jebdi had l5iT. || Tire| ce| fil."])
E(4,'ordre',O,'hezz','ordre',"Le verbe, m3aya, puis la chose.",p="hezz m3aya had SSendou9, 3afak. || Soulève| avec moi| cette| caisse,| s’il te plaît.",o=[[4,0,1,2,3],[0,2,3,1,4],[4,0,2,3,1]])
E(4,'association',A,'sendou9 tournouvis hezz 7re9 serbi','vocabulaire',"hezz : on soulève ; 7re9 : cela brûle.",a=[('sendou9','caisse, boîte, coffre'),('tournouvis','tournevis'),('hezz','il a soulevé, il a porté'),('7re9','il a brûlé'),('serbi','dépêche-toi !')])
E(4,'trou',"Compléter : je me suis brûlé",'7re9','personne',"« Je » au passé : 7re9t.",p="7re9t yeddi f lferran. ||0 Je me suis brûlé|1 la main| dans| le four.",s=0,d=['7re9ti','jbedti'])
E(4,'conjugaison',"Conjuguer « tirer » au présent, avec « il »",'jbed/present','personne',"« Il » au présent : kay-.",v=('jbed','present','3sm','affirmatif'),p="7mida kayjbed lmouTour b yeddou. || Hmida| tire| la moto| avec| sa main.")
E(4,'saisie',W,'jbed/imperatif','vocabulaire',"jbed, puis bchwiya.",e="Dis à un ami : « Tire doucement. » (doucement : bchwiya)",r=["jbed bchwiya. || Tire| doucement.","jbed ghir bchwiya. || Tire| tout| doucement.","bchwiya, jbed. || Doucement,| tire.","jbed bchwiya, 3afak. || Tire| doucement,| s’il te plaît."])
E(4,'saisie',W,'serbi','vocabulaire',"serbi, puis la raison.",e="Dis à un ami de se dépêcher, l’atelier va fermer. (l’atelier : lgaraj ; il va fermer : ghadi ysedd)",r=["serbi, lgaraj ghadi_ysedd! || Dépêche-toi,| l’atelier| va fermer !","serbi, ghadi_ysedd lgaraj! || Dépêche-toi,|2 l’atelier|1 va fermer !","zreb, lgaraj ghadi_ysedd! || Dépêche-toi,| l’atelier| va fermer !"])
E(4,'replique',Q,'hezz sendou9','vocabulaire',"Proposer de porter avec quelqu’un : nhezzou bjouj.",x="Dans l’escalier, ta voisine porte une caisse très lourde. Tu veux l’aider.",c=[("tsennay, nhezzouha{la_porter#verbe@b1-57-hezz=نهزّوها} bjouj. || Attends,| portons-la| tous les deux.",True,"Oui : simple et utile."),("chnou l3oudr dyalek? ||0 Quelle est|2 ton |1excuse ?",False,"C’est un reproche, et elle n’a rien fait de mal."),("ma_bghatch tdimari. || Elle ne veut pas| démarrer.",False,"On dit cela d’une voiture.")])
E(4,'saisie',R,'tournouvis','vocabulaire',"bghit, ou 3Tini, puis l’outil.",e="On te demande : « chnou 5aSSek? » Réponds : « Il me faut un tournevis. »",r=["5aSSni tournouvis. || Il me faut| un tournevis.","5aSSni wa7ed tournouvis. || Il me faut| un| tournevis.","m7taj tournouvis. || J’ai besoin d’| un tournevis.","bghit tournouvis. || Je veux| un tournevis.","tournouvis, 3afak. || Un tournevis,| s’il te plaît."])
u.lecon(4,"Donne-moi un tournevis","demander un outil et donner des consignes simples pour réparer.",(12,15),['jbed sendou9 tournouvis','hezz 7re9 serbi'],"Repère les ordres : à un homme, jbed ; à une femme, jebdi.",'faire-reparer-p-7 ne-veut-pas-p-5 ch7al-5ass-bach-p-10',
 ("Tu demandes à une femme de tirer le fil :",["jbedti l5iT","jebdi l5iT","kayjbed l5iT"],1,"L’ordre à une femme : jebdi."),'ne-veut-pas',"Réparer quelque chose à deux.")
# 5
E(5,'qcm',C,'lse9','vocabulaire',"lSe9 : il est resté collé.",p="Seb3i lSe9 m3a lkoursi! || Mon doigt| est resté collé| à| la chaise !",c=["J’ai collé la chaise.","Mon doigt est resté collé à la chaise !","Je me suis coupé le doigt."],b=1)
E(5,'trou',"Compléter : la colle",'lsa9','vocabulaire',"llSa9 : ce qui sert à coller.",p="had llSa9 ma_kaychedch f lplastik. || Cette| colle| ne tient pas| sur| le plastique.",s=1,d=['lmesmar','lghiyar'])
E(5,'transformation',"Même phrase, au féminin : la chambre",'mriggel','accord',"Au féminin : mrigla.",p="koulchi mriggel! || Tout| est nickel !",r=["lbit mriggel! || La chambre| est nickel !","ddar mrigla! || La maison| est nickel !"])
E(5,'ordre',O,'jre7','ordre',"Le verbe, la personne, puis l’objet avec b.",p="jre7t rasi b zzaj. ||0 Je me suis |1,0coupé| avec| le verre.")
E(5,'association',A,'lse9 jre7 mesmar bouta ridou','vocabulaire',"mesmar : on le plante ; ridou : on le tire.",a=[('lse9','il a collé, il est resté collé'),('jre7','il a blessé, il a coupé'),('mesmar','clou'),('bouta','bouteille de gaz, réchaud à gaz'),('ridou','rideau')])
E(5,'trou',"Compléter : la bouteille de gaz",'bouta','vocabulaire',"Sans lbouTa, on ne peut pas cuisiner.",p="lbouTa 5wat, ma_n9edrouch nTeyybou. || La bouteille de gaz| s’est vidée,| nous ne pouvons pas| cuisiner.",s=0,d=['rridou','lmesmar'])
E(5,'conjugaison',"Conjuguer « tirer » au passé, avec « nous »",'jbed/passe','personne',"« Nous » au passé : -na.",v=('jbed','passe','1p','affirmatif'),p="jbedna lmesmar men l7iT. || Nous avons tiré| le clou| du|3 mur.")
E(5,'saisie',W,'ridou','vocabulaire',"7ell, puis rridou.",e="Demande à un ami d’ouvrir le rideau, poliment. (ouvre : 7ell)",r=["7ell rridou, 3afak. || Ouvre| le rideau,| s’il te plaît.","3afak, 7ell rridou. || S’il te plaît,| ouvre| le rideau.","wa5a t7ell rridou? || Peux-tu| ouvrir| le rideau ?","wach t9der t7ell rridou? || Est-ce que| tu peux| ouvrir| le rideau ?","wach t9der t7ell rridou, 3afak? || Est-ce que| tu peux| ouvrir| le rideau,| s’il te plaît ?"])
E(5,'saisie',W,'bouta','vocabulaire',"lbouTa est féminin : 5wat.",e="Dis que la bouteille de gaz s’est vidée. (elle s’est vidée : 5wat)",r=["lbouTa 5wat. || La bouteille de gaz| s’est vidée.","5wat lbouTa. ||1 La bouteille de gaz|0 s’est vidée.","lbouTa 5wat liya. || La bouteille de gaz|1,2 s’est vidée.","lbouTa dyalna 5wat. ||1 Notre |0bouteille de gaz| s’est vidée."])
E(5,'replique',Q,'mriggel n:faire-reparer','vocabulaire',"Remercier, puis dire que tout marche.",x="Le réparateur te rend ta moto : « jerrebha. » Tu l’essaies : elle marche très bien.",c=[("mriggel! llah_y3Tik_SSe77a, a lm3ellem. || Nickel !| Merci pour ton travail,|2,3 patron.",True,"Oui : llah y3Tik SSe77a remercie quelqu’un pour son travail."),("ma_bghach yt7errek. || Il ne veut pas| bouger.",False,"C’est le contraire : elle marche."),("lbouTa 5wat. || La bouteille de gaz| s’est vidée.",False,"Cela n’a rien à voir avec la moto.")])
E(5,'saisie',R,'jre7 zaj','vocabulaire',"jre7t rasi b, puis l’objet.",e="On te demande : « mal yeddek? » Réponds : « Je me suis coupé avec le verre. » (le verre : zzaj)",r=["jre7t rasi b zzaj. ||0 Je me suis |1,0coupé| avec| le verre.","jre7t yeddi b zzaj. ||0 Je me suis coupé|1 la main| avec| le verre.","jre7ni zzaj. ||1 Le verre |0m’a coupé.","jre7tha b zzaj. || Je l’ai coupée| avec| le verre."])
u.lecon(5,"Frappe-la !","raconter un petit accident de bricolage et dire que tout est réparé.",(16,19),['lsa9 lse9 jre7 mesmar','bouta ridou mriggel'],"Repère les trois idées de l’unité : ma bghach, 3Tit… ySle7ou, et ch7al 5aSS… bach.",'ne-veut-pas-p-7 faire-reparer-p-8 ch7al-5ass-bach-p-8',
 ("« Pour réparer la chaise, il lui faut de la colle » se dit :",["5aSSou lSa9 bach ytSle7","5aSSek lSa9 bach ytSle7","5aSSou lSa9 bach kaytSle7"],0,"« Il lui faut » : 5aSSou ; après bach, la forme courte : ytSle7."),'ch7al-5ass-bach',"Raconter une réparation.",True)
ec=u.ec
for r,t in [
(7570,"3endi mouTour. || J’ai| une moto."),
(7571,"chrit mouTour jdid. || J’ai acheté| une moto| neuve."),
(9102,"dert llSa9 kaml. || J’ai mis|2 toute |1la colle."),
(9103,"dir llSa9. || Mets| la colle."),
(9105,"5aSSni lSa9. || Il me faut| de la colle."),
(9106,"ma_tste3melch bezzaf dyal llSa9. || N’utilise pas| trop| de| colle."),
(9107,"had llSa9 ma_kaychedch f lplastik. || Cette| colle| ne tient pas| sur| le plastique."),
(9104,"tleSS9ou m3a be3Diyyathoum. || Ils sont collés| les uns aux|2 autres."),
(6461,"machi ghalya bezzaf, walakin 5aSSek tTleb l9iTa3 dyal lghiyar. ||0,1 Elle n’est pas chère|2 du tout,| mais| il faut que tu| commandes| les pièces| de| rechange."),
(3131,"rah 3lina 7na bach n5ellSou flous 2iSla7at men SSalirat dyalna. ||0 C’est|1,2 à nous|3 de|4 payer| les frais| de réparation| avec|9 nos |8salaires."),
(420,"yemken ila t9add. ||0,1 Peut-être que| c’est réparé."),
(2348,"wach moumkin t9add hadi? || Est-ce que| tu peux| arranger| ça ?"),
(6457,"mnin nta f ddar daba, kanftareD bila 9additi TToumoubil? || Puisque| tu| es à| la maison| maintenant,| je suppose| que| tu as arrangé| la voiture ?"),
(12100,"kay9add bechkliTtou. || Il arrange| son vélo."),
(11853,"sse77ar jbed 9niya men lkaskiTa. || Le magicien| a sorti| un lapin| de| la casquette."),
(2023,"ghadi_njbed lkarTa dyali men daba d9i9a. || Je vais sortir|2 ma |1carte| d’ici|4,5 une minute."),
(10220,"serbi. || Dépêche-toi."),
(518,"5aSSna nserbiw! || Il faut| nous dépêcher !"),
(307,"t3eTTelti lyoum tani. chnou l3oudr dyalek lyoum? || Tu es en retard| aujourd’hui| encore une fois.| Quelle est|5 ton |4excuse| aujourd’hui ?"),
(330,"lmouhimm, ana tayban liya lmabadi2 dyalek m3ewwja. || Bref,| moi,|2,3 il me semble que|5 tes |4principes| sont tordus."),
(1384,"w b7al chi mou3jiza, ma_3emrou 5ser, w ana fih ba9i. || Et|1,2 comme par| miracle,|4,5 il n’est jamais tombé en panne| pendant que|7 j’étais|9 encore |8dedans."),
(8989,"Dreb yeddih m3a TTabla. || Il s’est cogné| les mains| contre| la table."),
(212,"hezz l9er3a f lyedd l5ra. || Prends| la bouteille| dans|4 l’autre |3main."),
(226,"wach ymken yhezz jouj d nnas? || Est-ce qu’| il peut| porter| deux|4,5 personnes ?"),
(7563,"7re9t yeddi. ||0 Je me suis brûlé|1 la main."),
(9367,"kifach 7re9ti yeddik? || Comment|1 t’es-tu brûlé| les mains ?"),
(11683,"rah lSe9 wa7ed ttSwira f l7iT. ||0,1 Il a collé| une| photo| au| mur."),
(5220,"5aSSna nt7errkou. || Il faut| nous bouger."),
(10924,"mriggel. || Nickel."),
(11502,"n9der n7ell rridou? || Je peux| ouvrir| le rideau ?"),
(7549,"ch3el lbouTa. || Allume| le réchaud."),
(4088,"l7youTa ma_ghlaDch bezzaf. || Les murs| ne sont pas|2 très |1épais."),
(1429,"jre7t rkebti b wa7ed l3erch, w 9mecht rasi 7tta houwa. ||0 Je me suis blessé|1 au genou| avec| une| branche,| et| je me suis griffé| la tête|8,9 aussi."),
(2973,"SSendou9 kay3tamed 3lih. || La caisse| repose| dessus."),
(8749,"5ella TToumoubil f lgaraj. || Il a laissé| la voiture| au| garage."),
(2542,"dimari TToumoubil. || Démarre| la voiture."),
(2548,"TToumoubil tSawbat. || La voiture| est réparée."),
(6460,"ch7al 5aSSat lflous bach tSayeb ssiyyara? || Combien| faut-il| d’argent| pour| réparer| la voiture ?"),
(3387,"la, TToumoubil kayna f lgaraj, kattSle7. || Non,| la voiture| est| au| garage,| on la répare."),
(3388,"kanDenn belli ghadi_ykoun ghali bach tSle7ha. || Je pense| que| ce sera| cher| de| la réparer."),
(11308,"Saybt tilifouni. || J’ai réparé| mon téléphone."),
(6453,"had SSba7 5esrat liya TToumoubilti. || Ce| matin,|4 ma voiture |2,3est tombée en panne."),
]: ec(r,t)

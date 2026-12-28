from u49c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:expliquer-tradition','vocabulaire',"t9lid : une tradition. 9dim : ancien.",p="hada t9lid 9dim. || C’est| une tradition| ancienne.",c=["C’est un vieux marché.","C’est une tradition ancienne.","C’est une nouvelle fête."],b=1)
E(1,'qcm',C,'n:reciproque tzewwej/passe','affixe',"tzewwjou : « ils se sont mariés ». Le t- dit « l’un l’autre ».",p="karim w hajar tzewwjou. || Karim| et| Hajar| se sont mariés.",c=["Karim et Hajar se sont séparés.","Karim et Hajar cherchent une salle.","Karim et Hajar se sont mariés."],b=2)
E(1,'trou',"Compléter : les adouls",'3adoul','vocabulaire',"l3doul : les notaires qui établissent l’acte de mariage.",p="mchaw 3end l3doul ssimana_lli_fatet. || Ils sont allés| chez| les adouls| la semaine dernière.",s=2,d=['TTbib','l9a3a'])
E(1,'transformation',"Dire la même chose avec « karim » seul, puis m3a",'n:reciproque','accord',"Une seule personne agit : tla9a, au singulier, puis m3a.",p="karim w hajar tla9aw. || Karim| et| Hajar| se sont rencontrés.",r=["karim tla9a m3a hajar. || Karim| a rencontré|2,3 Hajar."])
E(1,'ordre',O,'n:des-que','ordre',"ghir, le verbe, puis ce qui arrive tout de suite après.",p="ghir wSelna, bda l3ers. || À peine| sommes-nous arrivés|3 que le mariage |2a commencé.",o=[[0,1,3,2],[2,3,0,1],[3,2,0,1]])
E(1,'association',"Relier chaque mot à son sens",'me5toub 3adoul walidin 9a3a nlghi','vocabulaire',"walidin : le père et la mère. walidik : « tes parents ».",a=[('me5toub','fiancé'),('3adoul','les adouls (notaires qui établissent l’acte de mariage)'),('walidin','les parents (père et mère)'),('9a3a','salle (de fête, de réunion)'),('nlghi','annuler (avec « je »)')])
E(1,'trou',"Compléter : fiancée",'me5toub','accord',"« Ma sœur » : féminin, me5Touba.",p="5ti me5Touba. || Ma sœur| est fiancée.",s=1,d=['me5Toub','me5Toubin'])
E(1,'trou',"Compléter : la salle",'9a3a','vocabulaire',"l9a3a : la salle louée pour la fête.",p="l9a3a 3amra b nnas. || La salle| est pleine| de| monde.",s=0,d=['l3doul','lwalidin'])
E(1,'saisie',W,'n:reciproque','affixe',"tla9aw : ils se sont rencontrés.",e="Dis qu’ils se sont rencontrés au travail. (au travail : f l5edma)",r=["tla9aw f l5edma. || Ils se sont rencontrés| au|2 travail.","houma tla9aw f l5edma. || Eux,| ils se sont rencontrés| au|3 travail.","karim w hajar tla9aw f l5edma. || Karim| et| Hajar| se sont rencontrés| au|5 travail."])
E(1,'saisie',W,'nlghi','vocabulaire',"bghit, puis la forme courte nlghi.",e="Au téléphone, dis que tu veux annuler le rendez-vous. (le rendez-vous : rrandivou)",r=["bghit nlghi rrandivou. || Je veux| annuler| le rendez-vous.","bghit nlghi rrandivou, 3afak. || Je veux| annuler| le rendez-vous,| s’il vous plaît.","3afak, bghit nlghi rrandivou. || S’il vous plaît,| je veux| annuler| le rendez-vous.","bghit nlghi lmaw3id. || Je veux| annuler| le rendez-vous."])
E(1,'replique',Q,'tzewwej/passe','vocabulaire',"À une bonne nouvelle, on répond par une formule de fête.",x="Un collègue te dit : « tzewwejt ssimana lli fatet! »",c=[("bghit nlghi rrandivou. || Je veux| annuler| le rendez-vous.",False,"Cela n’a rien à voir avec sa nouvelle."),("mbarek_mes3oud! w fin dertou l3ers? || Félicitations !| Et| où| avez-vous fait| le mariage ?",True,"Oui : la formule de félicitations, puis une question."),("lbaraka f raskoum. ||0,1,2 Toutes mes condoléances.",False,"C’est la formule d’un enterrement !")])
E(1,'saisie',R,'n:reciproque tzewwej/passe','personne',"tzewwjou : « ils se sont mariés », puis le moment.",e="On te demande : « wach karim w hajar tzewwjou? » Réponds que oui, ils se sont mariés la semaine dernière.",r=["iyeh, tzewwjou ssimana_lli_fatet. || Oui,| ils se sont mariés| la semaine dernière.","tzewwjou ssimana_lli_fatet. || Ils se sont mariés| la semaine dernière.","iyeh, ssimana_lli_fatet tzewwjou. || Oui,| la semaine dernière,| ils se sont mariés.","iyeh, Safi tzewwjou ssimana_lli_fatet. || Oui,|1,2 ils se sont déjà mariés| la semaine dernière.","ah, tzewwjou ssimana_lli_fatet. || Oui,| ils se sont mariés| la semaine dernière."])
u.lecon(1,"Huit heures, c’est dix heures","dire que deux personnes se sont rencontrées ou mariées.",(0,3),['tzewwej me5toub 3adoul','walidin 9a3a nlghi'],"Repère qui a rencontré qui, et qui est invité aujourd’hui.",'reciproque-p-1 reciproque-p-2 des-que-p-11',
 ("« Karim a rencontré Hajar » se dit :",["karim tla9a m3a hajar","karim tla9a hajar","karim tla9aw m3a hajar"],0,"Une seule personne agit : tla9a, puis m3a."),'reciproque',"Arriver le premier à une fête.")
# 2
E(2,'qcm',C,'neggafa','vocabulaire',"katlebbesha : « elle l’habille ».",p="nneggafa hiya lli katlebbesha. || La neggafa,| c’est elle| qui| l’habille.",c=["C’est la neggafa qui prépare le dîner.","C’est la neggafa qui l’habille.","La neggafa n’est pas venue."],b=1)
E(2,'trou',"Compléter : une takchita",'tekchita','vocabulaire',"tekchiTa : la tenue de fête des femmes, en plusieurs pièces.",p="l3rousa labsa tekchiTa 7emra. || La mariée| porte| une takchita| rouge.",s=2,d=['kousTim','Terbouch'])
E(2,'transformation',"Dire la même chose de la mariée",'tekchita','accord',"La mariée : féminin, labsa.",p="l3ris labes lbyeD. || Le marié| est habillé| en blanc.",r=["l3rousa labsa lbyeD. || La mariée| est habillée| en blanc."])
E(2,'ordre',O,'taloun','ordre',"La négation entoure le verbe, puis l’action, puis b.",p="ma_kan3refch ntmechcha b TTaloun. || Je ne sais pas| marcher| avec| des talons.",o=[[2,3,0,1]])
E(2,'conjugaison',"Conjuguer « se marier » au passé, avec « elle »",'tzewwej/passe','accord',"« Elle » au passé : -at. tzewwjat.",v=('tzewwej','passe','3sf','affirmatif'),p="5tou tzewwjat f SSif. || Sa sœur| s’est mariée| en| été.")
E(2,'association',"Relier chaque mot à son sens",'neggafa taloun lmakyaj koustim malaki','vocabulaire',"malaki vient de lmalik, « le roi ».",a=[('neggafa','neggafa (femme qui habille la mariée et dirige la cérémonie)'),('taloun','talon (de chaussure)'),('lmakyaj','le maquillage'),('koustim','costume (d’homme)'),('malaki','royal')])
E(2,'trou',"Compléter : un fez",'terbouch','vocabulaire',"Terbouch : le chapeau rouge.",p="jeddi labes Terbouch 7mer. || Mon grand-père| porte| un fez| rouge.",s=2,d=['Taloun','tekchiTa'])
E(2,'saisie',W,'koustim','accord',"labes pour un homme, puis le vêtement et la couleur.",e="Décris le marié : il porte un costume noir. (noir : k7el)",r=["l3ris labes kousTim k7el. || Le marié| porte| un costume| noir.","labes kousTim k7el. || Il porte| un costume| noir.","houwa labes kousTim k7el. || Il| porte| un costume| noir.","l3ris labes wa7ed lkousTim k7el. || Le marié| porte|2,3 un costume| noir."])
E(2,'saisie',W,'n:pendant-que','temps',"w, la personne, puis le présent, même si le début est au passé.",e="Raconte : « Elle est venue en riant. » (elle rit : katD7ek)",r=["jat w hiya katD7ek. || Elle est venue|1,2,3 en riant.","hiya jat w hiya katD7ek. || Elle| est venue|2,3,4 en riant.","jat katD7ek. || Elle est venue| en riant."])
E(2,'replique',Q,'tekchita','vocabulaire',"Un compliment, avec la formule qui protège.",x="Avant la fête, ton amie te montre sa takchita : « kifach jatni? »",c=[("ghalya bezzaf! || Elle est| très |0chère !",False,"Elle attend ton avis, pas une remarque sur le prix."),("l9a3a 3amra. || La salle| est pleine.",False,"Elle te parle de sa tenue."),("tbarkellah, jat m3ak bezzaf! || Quelle merveille,|1,2 elle te va| très bien !",True,"Oui : tbarkellah, puis le compliment jat m3ak.")])
E(2,'saisie',R,'malaki','vocabulaire',"3ers malaki : un mariage royal.",e="On te demande : « kidaz l3ers? » Réponds, impressionné : « C’était un mariage royal ! » (c’était : kan)",r=["kan 3ers malaki! || C’était| un mariage| royal !","kan wa7ed l3ers malaki! || C’était|1,2 un mariage| royal !","l3ers kan malaki! || Le mariage| était| royal !","3ers malaki! || Un mariage| royal !"])
u.lecon(2,"Cinq tenues","décrire les tenues et ceux qui les portent.",(4,8),['neggafa tekchita taloun lmakyaj','koustim terbouch malaki'],"Repère qui fait quoi pendant que les gens mangent.",'pendant-que-p-10 pendant-que-p-2 pendant-que-p-9',
 ("« Elle est venue en riant » se dit :",["jat w D7ekat","jat w hiya katD7ek","jat w katD7ek hiya"],1,"w, la personne, puis le présent : w hiya katD7ek."),'pendant-que',"Complimenter une amie sur sa tenue.")
# 3
E(3,'qcm',C,'3emmariya n:pendant-que','vocabulaire',"w houwa kayD7ek : « et lui en train de rire ».",p="hezzou karim f l3emmariya w houwa kayD7ek. || Ils ont soulevé| Karim| dans| l’amariya|4,5,6 et il riait.",c=["On a soulevé Karim dans l’amariya et il riait.","Karim est tombé de l’amariya.","Karim ne veut pas monter dans l’amariya."],b=0)
E(3,'trou',"Compléter : l’orchestre",'jew9','vocabulaire',"jjew9 : les musiciens de la fête.",p="d5lat l3rousa w jjew9 kayl3eb. || 1La mariée |0est entrée| pendant que| l’orchestre| jouait.",s=3,d=['ttaj','l9a3a'])
E(3,'transformation',"Dire que c’est en même temps : « pendant que »",'n:pendant-que','temps',"Après w, le présent : kaychT7ou.",p="wSelna, w men_be3d nnas chT7ou. || Nous sommes arrivés,| et| ensuite| les gens| ont dansé.",r=["wSelna w nnas kaychT7ou. || Nous sommes arrivés| pendant que| les gens| dansaient."])
E(3,'ordre',O,'zgharit n:pendant-que','ordre',"Le verbe, puis w, la personne et le présent.",p="d5lat l3rousa w nnas kayghenniw. || 1La mariée |0est entrée| pendant que| les gens| chantaient.",o=[[1,0,2,3,4]])
E(3,'conjugaison',"Conjuguer « assister à » au présent, avec « nous »",'7der/present','personne',"« Nous » au présent : kan-…-ou.",v=('7der','present','1p','affirmatif'),p="koul 3am kan7eDrou l had l7efla. || Chaque| année,| nous assistons| à| cette| fête.")
E(3,'association',"Relier chaque mot à son sens",'3emmariya zgharit jew9 taj mejmou3a','vocabulaire',"zgharit : le cri de joie des femmes.",a=[('3emmariya','amariya (siège où l’on porte les mariés)'),('zgharit','youyous (cris de joie)'),('jew9','orchestre (de fête)'),('taj','couronne'),('mejmou3a','groupe')])
E(3,'trou',"Compléter : une princesse",'2amira','vocabulaire',"2amira : une princesse.",p="katban b7al chi 2amira. || Elle a l’air| d’|une| princesse.",s=3,d=['neggafa','mejmou3a'])
E(3,'saisie',W,'7der/passe','vocabulaire',"7Dert, souvent suivi de l : j’ai assisté à.",e="Dis que tu as assisté au mariage de ta sœur. (ma sœur : 5ti)",r=["7Dert l l3ers d 5ti. || J’ai assisté|1 au| mariage| de| ma sœur.","7Dert l l3ers dyal 5ti. || J’ai assisté|1 au| mariage| de| ma sœur.","ana 7Dert l l3ers d 5ti. || Moi,| j’ai assisté|2 au| mariage| de| ma sœur.","7Dert l 3ers 5ti. || J’ai assisté| au| mariage de| ma sœur.","7Dert l3ers d 5ti. || J’ai assisté| au mariage| de| ma sœur.","7Dert 3ers 5ti. || J’ai assisté| au mariage de| ma sœur."])
E(3,'saisie',W,'n:pendant-que','temps',"w nnas, puis le présent : kaychT7ou.",e="Raconte : « Nous sommes arrivés pendant que les gens dansaient. » (nous sommes arrivés : wSelna)",r=["wSelna w nnas kaychT7ou. || Nous sommes arrivés| pendant que| les gens| dansaient.","7na wSelna w nnas kaychT7ou. || Nous,| nous sommes arrivés| pendant que| les gens| dansaient.","melli wSelna, nnas kanou kaychT7ou. || Quand| nous sommes arrivés,| les gens|3,4 dansaient."])
E(3,'replique',Q,'zgharit','vocabulaire',"Explique le bruit, puis invite à regarder.",x="Un ami français sursaute au mariage : « nari, chnou had SSda3? »",c=[("hadou zzgharit! l3rousa d5lat, chouf! || Ce sont| les youyous !| La mariée| est entrée,| regarde !",True,"Oui : tu nommes les youyous et tu dis ce qui se passe."),("bghit nlghi l3ers. || Je veux| annuler| le mariage.",False,"Il a seulement été surpris par les cris de joie."),("jarna mTelle9. || Notre voisin| est divorcé.",False,"Ce n’est pas le sujet, et c’est indiscret.")])
E(3,'saisie',R,'n:pendant-que 3emmariya','vocabulaire',"f l3emmariya : dans l’amariya.",e="On te demande : « fin l3ris? » Réponds qu’il est dans l’amariya.",r=["f l3emmariya. || Dans| l’amariya.","houwa f l3emmariya. || Il est| dans| l’amariya.","l3ris f l3emmariya. || Le marié| est dans| l’amariya.","rah f l3emmariya. || Il est| dans| l’amariya.","rah houwa f l3emmariya. || 1Il |0est| dans| l’amariya."])
u.lecon(3,"Karim dans les airs","décrire deux actions en même temps.",(9,12),['3emmariya zgharit jew9 7der','taj 2amira mejmou3a'],"Repère ce qui se passe en même temps : que fait l’orchestre, que font les gens ?",'pendant-que-p-1 pendant-que-p-3 des-que-p-4',
 ("« La mariée est entrée pendant que les gens chantaient » se dit :",["d5lat l3rousa w nnas ghennaw","d5lat l3rousa ghir nnas kayghenniw","d5lat l3rousa w nnas kayghenniw"],2,"Après w, le présent, même dans une histoire au passé."),'pendant-que',"Commenter la fête en direct.")
# 4
E(4,'qcm',C,'tritour','negation',"mazal ma bda : « n’a pas encore commencé ».",p="ttriTour mazal ma_bda. || Le traiteur|2 n’a pas |1encore |2commencé.",c=["Le traiteur a déjà fini.","Le traiteur est parti.","Le traiteur n’a pas encore commencé."],b=2)
E(4,'trou',"Compléter : les cadeaux à la mariée",'dfou3','vocabulaire',"ddfou3 : les cadeaux apportés en cortège chez la mariée.",p="jabou ddfou3 l dar_l3rousa. || Ils ont apporté| les cadeaux|2,3 chez la mariée.",s=1,d=['ddyour','nnsab'])
E(4,'transformation',"Parler de plus tard : ce n’est pas encore arrivé",'n:des-que','temps',"Pour l’avenir : ghir et la forme courte.",p="ghir salit, 3eyyeTt lik. || Dès que| j’ai fini,|2,3 je t’ai appelé.",r=["ghir nsali, n3eyyeT lik. || Dès que| je finis,|2,3 je t’appelle.","ghir nsali, ghadi_n3eyyeT lik. || Dès que| je finis,|2,3 je vais t’appeler."])
E(4,'ordre',O,'n:des-que','ordre',"ghir et son verbe d’abord, puis la suite.",p="ghir d5lat l3rousa, nnas w9fou. || Dès que|2 la mariée |1est entrée,| les gens| se sont levés.",o=[[0,1,2,4,3],[3,4,0,1,2],[4,3,0,1,2]])
E(4,'trou',"Compléter : la bague",'5atem','vocabulaire',"l5atem : la bague.",p="karim chra l5atem l hajar. || Karim| a acheté| la bague| pour| Hajar.",s=2,d=['ttaj','jjew9'])
E(4,'association',"Relier chaque mot à son sens",'tritour nsab dfou3 5atem 7amla','vocabulaire',"nsab : la famille du mari ou de la femme.",a=[('tritour','traiteur'),('nsab','belle-famille, beaux-parents'),('dfou3','cadeaux offerts à la mariée'),('5atem','bague, alliance'),('7amla','enceinte')])
E(4,'conjugaison',"Conjuguer « se marier » au futur, avec « nous »",'tzewwej/futur','personne',"« Nous » au futur : ghadi n-…-ou.",v=('tzewwej','futur','1p','affirmatif'),p="ghadi_ntzewwjou l3am_jjay. || Nous allons nous marier| l’an prochain.")
E(4,'saisie',W,'n:des-que','temps',"ghir, puis la forme courte, sans ghadi.",e="Au téléphone, dis : « Dès que je finis, je t’appelle. » (je t’appelle : n3eyyeT lik)",r=["ghir nsali, n3eyyeT lik. || Dès que| je finis,|2,3 je t’appelle.","ghir nsali, ghadi_n3eyyeT lik. || Dès que| je finis,|2,3 je vais t’appeler.","ghir nsali n3eyyeT lik. || Dès que| je finis,|2,3 je t’appelle.","n3eyyeT lik ghir nsali. ||0,1 Je t’appelle| dès que| je finis."])
E(4,'saisie',W,'7amla','accord',"7amla : enceinte.",e="Dis que ta sœur est enceinte. (ma sœur : 5ti)",r=["5ti 7amla. || Ma sœur| est enceinte.","rah 5ti 7amla. || 1Ma sœur |0est| enceinte.","5ti rah 7amla. || Ma sœur| est| enceinte.","5ti, hiya 7amla. || Ma sœur,| elle| est enceinte."])
E(4,'replique',Q,'7bibi tritour','vocabulaire',"Refuser avec un compliment et une bénédiction.",x="À une heure du matin, on te sert un énorme plat : « koul, koul a 7bibi! »",c=[("la, lmakla 5ayba. || Non,| la nourriture| est mauvaise.",False,"Ce serait blessant pour tes hôtes."),("tbarkellah, bnin bezzaf, walakin chbe3t! || Bravo,|2 c’est très |1bon,| mais| je n’ai plus faim !",True,"Oui : tu remercies, tu complimentes, puis tu refuses."),("fin l3doul? || Où sont| les adouls ?",False,"On te parle du plat.")])
E(4,'saisie',R,'n:des-que','temps',"ghir, puis ysaliw.",e="On te demande : « imta l3cha? » Réponds : « Dès qu’ils finissent. » (ils finissent : ysaliw)",r=["ghir ysaliw. || Dès qu’|ils finissent.","ghir ysaliw, kayn l3cha. || Dès qu’|ils finissent,| il y a| le dîner.","l3cha ghir ysaliw. || Le dîner,| dès qu’|ils finissent.","melli ysaliw. || Quand| ils finissent."])
u.lecon(4,"Un dîner à une heure","dire ce qui se passe dès qu’une chose est finie.",(13,15),['tritour nsab dfou3','7bibi 7amla 5atem'],"Repère ghir : qu’est-ce qui arrive juste après ?",'des-que-p-1 des-que-p-3 des-que-p-6',
 ("« Dès que je finis, je t’appelle » se dit :",["ghir ghadi nsali, n3eyyeT lik","ghir l5edma, n3eyyeT lik","ghir nsali, n3eyyeT lik"],2,"ghir, puis la forme courte, sans ghadi."),'des-que',"Refuser un plat de trop avec élégance.")
# 5
E(5,'qcm',C,'chher-l3sel','vocabulaire',"chher l3sel : « le mois du miel ».",p="ghadi_ydewzou chher_l3sel f chefchawen. || Ils vont passer| leur lune de miel| à| Chefchaouen.",c=["Ils vont acheter du miel à Chefchaouen.","Ils vont passer leur lune de miel à Chefchaouen.","Ils habitent à Chefchaouen depuis un mois."],b=1)
E(5,'trou',"Compléter : heureux (dans les vœux)",'sa3id','vocabulaire',"3ers sa3id : heureux mariage.",p="3ers sa3id a 7bibi! ||1 Heureux |0mariage,|2,3 mon cher !",s=1,d=['mTelle9','3amer'])
E(5,'transformation',"Dire la même chose avec « nous »",'n:reciproque','personne',"« Nous » au passé : -na. tla9ina.",p="tla9aw f wa7ed l3ers. || Ils se sont rencontrés| à|2 un |3mariage.",r=["tla9ina f wa7ed l3ers. || Nous nous sommes rencontrés| à|2 un |3mariage.","7na tla9ina f wa7ed l3ers. || Nous,| nous nous sommes rencontrés| à|3 un |4mariage."])
E(5,'ordre',O,'n:des-que','ordre',"ghir et le premier verbe, puis ce qui a suivi.",p="ghir chafha, 3ejbatou. || Dès qu’|il l’a vue,| elle lui a plu.",o=[[2,0,1]])
E(5,'conjugaison',"Conjuguer « assister à » au passé, avec « elle »",'7der/passe','accord',"« Elle » au passé : -at. Le e change de place : 7eDrat.",v=('7der','passe','3sf','affirmatif'),p="salma 7eDrat l l3ers. || Salma| a assisté| au| mariage.")
E(5,'association',"Relier chaque mot à son sens",'chher-l3sel kan7ebbek sda9 mtelle9 tla9','vocabulaire',"mTelle9 : la personne. TTla9 : l’événement.",a=[('chher-l3sel','lune de miel'),('kan7ebbek','je t’aime'),('sda9','dot (ce que le marié donne à la mariée)'),('mtelle9','divorcé'),('tla9','divorce')])
E(5,'trou',"Compléter : la dot",'sda9','vocabulaire',"SSda9 : la somme que le marié donne à la mariée.",p="ktbou SSda9 f l3e9d. || Ils ont écrit| la dot| dans| le contrat.",s=1,d=['TTla9','jjew9'])
E(5,'saisie',W,'n:pendant-que n:des-que','temps',"ghir d5lat, puis le passé : w9fou.",e="Raconte : « Dès que la mariée est entrée, les gens se sont levés. » (se sont levés : w9fou)",r=["ghir d5lat l3rousa, nnas w9fou. || Dès que|2 la mariée |1est entrée,| les gens| se sont levés.","ghir d5lat l3rousa, w9fou nnas. || Dès que|2 la mariée |1est entrée,|4 les gens |3se sont levés.","ghir d5lat l3rousa w9fou nnas. || Dès que|2 la mariée |1est entrée,|4 les gens |3se sont levés.","nnas w9fou ghir d5lat l3rousa. || Les gens| se sont levés| dès que|4 la mariée |3est entrée."])
E(5,'saisie',W,'n:reciproque','vocabulaire',"kaybghiw, puis b3Diyathoum.",e="Parle de Karim et Hajar : dis qu’ils s’aiment beaucoup. (l’un l’autre : b3Diyathoum)",r=["kaybghiw b3Diyathoum bezzaf. ||0,1 Ils s’aiment| beaucoup.","houma kaybghiw b3Diyathoum bezzaf. || Eux,|1,2 ils s’aiment| beaucoup.","karim w hajar kaybghiw b3Diyathoum bezzaf. || Karim| et| Hajar|3,4 s’aiment| beaucoup.","kaybghiw bezzaf b3Diyathoum. ||0,2 Ils s’aiment |1 beaucoup."])
E(5,'replique',Q,'n:voeux','vocabulaire',"Aux mariés et à leurs parents : une formule de bonheur.",x="À la sortie, tu salues la mère de Karim, très émue.",c=[("mbarek_mes3oud! llah ykemmel b_l5ir. || Félicitations !| Que Dieu| mène cela| à bien.",True,"Oui : ce sont les vœux que l’on dit à la famille."),("ch7al 5elleStou l ttriTour? || Combien| avez-vous payé| au|3 traiteur ?",False,"On ne parle pas d’argent ce soir-là."),("wach nti mTell9a? || Est-ce que| tu| es divorcée ?",False,"Question très indiscrète !")])
E(5,'saisie',R,'n:des-que','personne',"« Je ne sais pas encore » : mazal ma 3reft, ou une plaisanterie avec ghir.",e="On te taquine : « imta nfer7ou bik? » Réponds : « Dès que je finis le poulet ! » (le poulet : ddjaj)",r=["ghir nsali ddjaj! || Dès que| je finis| le poulet !","ghir nsali ddjaj, nfekker! || Dès que| je finis| le poulet,| j’y réfléchis !","ana? ghir nsali ddjaj! || Moi ?| Dès que| je finis| le poulet !"])
u.lecon(5,"Et toi, quand ?","raconter une rencontre et souhaiter le bonheur.",(16,19),['chher-l3sel sa3id kan7ebbek','sda9 mtelle9 tla9'],"Repère comment ils se sont rencontrés, et ce qui a suivi.","reciproque-p-10 des-que-p-2 des-que-p-8",
 ("« Dès qu’il l’a vue, elle lui a plu » se dit :",["ghir ychoufha, 3ejbatou","ghir chafha, 3ejbatou","ghir houwa, 3ejbatou"],1,"Pour une histoire passée : ghir, puis le passé."),'des-que',"Raconter une rencontre.",True)
u.defs('''
ghatzewwej ; غتزوّج ; verbe ; tzewwej ; gha.غ.p+t.ت.p+zewwej.زوّج.r ; elle va se marier, tu vas te marier
ghatzewwji ; غتزوّجي ; verbe ; tzewwej ; gha.غ.p+t.ت.p+zewwj.زوّج.r+i.ي.s ; tu vas te marier, à une femme
Sghar ; صغار ; adjectif ; a1-02-sghir ; - ; jeunes
mou7amiya ; محامية ; nom ; - ; - ; avocate
Tanja ; طنجة ; nom ; - ; - ; Tanger
ghat7Der ; غتحضر ; verbe ; 7der ; gha.غ.p+t.ت.p+7Der.حضر.r ; tu vas assister
nbdaw ; نبداو ; verbe ; a1-12-kanbda ; n.ن.p+bda.بدا.r+w.و.s ; commencer, avec « nous »
nwejjdou ; نوجّدو ; verbe ; a2-20-wejjed ; n.ن.p+wejjd.وجّد.r+ou.و.s ; préparer, avec « nous »
beddel_liya ; بدّل ليا ; expression ; a2-21-beddel ; - ; il m’a changé
rje3t ; رجعت ; verbe ; a2-18-rje3 ; rje3.رجع.r+t.ت.s ; je suis rentré
SebbaT ; صبّاط ; nom ; a1-11-sebbat ; - ; chaussures
nelbes ; نلبس ; verbe ; a1-11-lbes ; ne.ن.p+lbes.لبس.r ; porter, avec « je »
kanTaleb ; كنطالب ; verbe ; - ; kan.كن.p+Taleb.طالب.r ; je demande, j’exige
moutabadal ; متبادل ; adjectif ; - ; - ; mutuel
5ellit ; خلّيت ; verbe ; - ; 5elli.خلّي.r+t.ت.s ; j’ai laissé
mousi9iya ; موسيقية ; adjectif ; a1-15-mousi9a ; - ; musicale, de musique
2awwel ; أوّل ; adjectif ; a1-10-lewwel ; - ; première
bba ; با ; nom ; a1-02-baba ; - ; mon père
gelt ; ڭلت ; verbe ; b1-38-gal ; gel.ڭل.r+t.ت.s ; j’ai dit
mhewwer ; مهوّر ; adjectif ; - ; - ; très généreux
bezzez_mennek ; بزّز منّك ; expression ; - ; - ; malgré toi, tu es forcé
t5elleS ; تخلّص ; verbe ; a2-28-5elles ; t.ت.p+5elleS.خلّص.r ; payer, avec « tu »
nnafa9a ; النفقة ; nom ; - ; - ; la pension
ghaymchiw ; غيمشيو ; verbe ; a1-05-mcha ; gha.غ.p+y.ي.p+mchi.مشي.r+w.و.s ; ils vont aller
kay7taflou ; كيحتافلو ; verbe ; b1-48-7tafel ; kay.كي.p+7tafl.حتافل.r+ou.و.s ; ils fêtent
l3raSat ; العراسات ; nom ; a2-18-3ers ; - ; les mariages
ghbourat ; غبورات ; nom ; - ; - ; une longue absence
lwalidin ; الوالدين ; nom ; walidin ; l.ال.a+walidin.والدين.r ; les parents
5eddamin ; خدّامين ; adjectif ; a2-26-5eddam ; - ; qui travaillent
ghadi_telbes ; غادي تلبس ; verbe ; a1-11-lbes ; - ; tu vas porter
l7mer ; الحمر ; adjectif ; a1-11-7mer ; l.ال.a+7mer.حمر.r ; le rouge
7ayat ; حياة ; nom ; a2-26-7ayat ; - ; vie
zewjiya ; زوجية ; adjectif ; - ; - ; de couple
katjib ; كتجيب ; verbe ; a2-17-jab ; kat.كت.p+jib.جيب.r ; tu apportes
Saweb ; صاوب ; verbe ; - ; - ; il a fabriqué
ghatlebsi ; غتلبسي ; verbe ; a1-11-lbes ; gha.غ.p+t.ت.p+lebs.لبس.r+i.ي.s ; tu vas porter, à une femme
lebsi ; لبسي ; verbe ; a1-11-lbes ; lebs.لبس.r+i.ي.s ; habille-toi, à une femme
9a3at_lijtima3at ; قاعة الإجتماعات ; expression ; 9a3a ; - ; la salle de réunion
ntla9aw ; نتلاقاو ; verbe ; a1-06-tla9a ; n.ن.p+tla9a.تلاقا.r+w.و.s ; nous retrouver
wellit ; ولّيت ; verbe ; a2-36-wella ; welli.ولّي.r+t.ت.s ; je suis devenu
3eyyeTti ; عيّطتي ; verbe ; a1-14-3eyyet ; - ; tu as appelé
kayDerbou ; كيضربو ; verbe ; - ; kay.كي.p+Derb.ضرب.r+ou.و.s ; ils jouent (d’un instrument)
lbanjou ; البانجو ; nom ; - ; l.ال.a+banjou.بانجو.r ; le banjo
lakourdiyoun ; لاكورديون ; nom ; - ; - ; l’accordéon
lmousajjil ; المسجّل ; nom ; - ; l.ال.a+mousajjil.مسجّل.r ; le magnétophone
2anna ; أن ; connecteur ; - ; - ; que
l2afkar ; الأفكار ; nom ; a1-15-fikra ; l.ال.a+2afkar.أفكار.r ; les idées
kayjiwni ; كيجيوني ; verbe ; a1-05-ja ; kay.كي.p+ji.جي.r+w.و.s+ni.ني.o ; ils me viennent
kan3oum ; كنعوم ; verbe ; - ; kan.كن.p+3oum.عوم.r ; je nage, je me lave
2a7san ; أحسن ; adjectif ; a1-15-a7sen ; - ; les meilleures
''')
ec=u.ec
for r,t in [
(41,"rah ghatzewwej ssimana_jjayya. ||0,1 Elle va se marier | la semaine prochaine."),
(42,"tzewwjou Sghar bezzaf. || Ils se sont mariés|2 très |1jeunes."),
(43,"houwa mzewwej b mou7amiya men Tanja. || Il| est marié| à| une avocate| de| Tanger."),
(7113,"imta ghatzewwej? || Quand| vas-tu te marier ?"),
(7114,"imta ghatzewwji? || Quand| vas-tu te marier ?"),
(7053,"5ti ghatzewwej. || Ma sœur| va se marier."),
(1149,"ana mzewwej. || Je| suis marié."),
(2340,"wach ghat7Der l l3ers dyalhoum? || Est-ce que| tu vas assister| à|4 leur |3mariage ?"),
(3318,"5aSSna nbdaw nwejjdou l l3ers! || Nous devons| commencer|2,3 à préparer|4 le mariage !"),
(3359,"yallah nlghiw l3ers. || Allez,| annulons| le mariage."),
(6644,"hiya me5Touba. || Elle| est fiancée."),
(3553,"ah, chher_l3sel beddel_liya 7yati. || Ah,| la lune de miel| a changé| ma vie."),
(3536,"ah, yallah{à_peine,_juste#adverbe-} rje3t ghir{seulement#adverbe} men chher_l3sel dyali f chefchawen. || Oui,|1,3 je viens juste |2de rentrer| de|6 ma |5lune de miel| à| Chefchaouen."),
(9181,"chher_l3sel. || La lune de miel."),
(7423,"kandir lmakyaj. || Je me mets| du maquillage."),
(3435,"3endi Sa7bi f jew9 d lmousi9a. || J’ai| un ami| dans| un orchestre| de| musique."),
(3434,"3endi Sa7bi f mejmou3a mousi9iya. || J’ai| un ami| dans| un groupe| de musique."),
(3592,"ana fer7an bezzaf melli wellit m3a lmejmou3a. || Je| suis|2 très |1 content| d’|être |5 avec |6 le groupe."),
(9147,"3ers malaki. || Un mariage| royal."),
(9028,"kan labes Terbouch f l7mer. ||0,1 Il portait| un fez|3,4 rouge."),
(9054,"kan labes SebbaT dyal TTaloun. || 0,1Il portait| des chaussures| à| talons."),
(9056,"2awwel merra nelbes TTaloun. || C’est la première| fois| que je porte| des talons."),
(4219,"kanTaleb b l7tiram moutabadal f zzwaj. ||0,1 Je demande| un respect| mutuel| dans| le mariage."),
(9463,"men_be3d TTla9, bezzez_mennek t5elleS nnafa9a. || Après| le divorce,| tu es forcé| de payer| la pension."),
(9464,"5ellit liha Sda9 mhewwer. ||0,1 Je lui ai laissé| une dot| très généreuse."),
(8139,"ana mTelle9. || Je| suis divorcé."),
(8643,"houwa mTelle9. || Il| est divorcé."),
(6782,"mmi w bba mTell9in. || Ma mère| et| mon père| sont divorcés."),
(9757,"5aSSni 5atem jdid. || Il me faut| une bague| neuve."),
(12150,"ghaymchiw l wa7ed l3ers. || Ils vont| à|2 un |3mariage."),
(12165,"kifach kay7taflou nnas b l3raSat f had lblad? || Comment|2 les gens |1fêtent-ils|3,4 les mariages| dans| ce| pays ?"),
(1753,"salam 7bibi, ghbourat hadi! || Salut| mon cher,|2,3 ça fait longtemps !"),
(816,"3id_milad sa3id! || 1Joyeux |0anniversaire !"),
(9907,"kantmenna lik 7ayat zewjiya sa3ida. ||0,1 Je te souhaite| une vie| de couple| heureuse."),
(2446,"fach 5eddamin walidik? || Dans quoi| travaillent| tes parents ?"),
(2488,"kidayrin lwalidin dyalek? || Comment vont|2 tes |1parents ?"),
(11472,"nta katjib lfer7a l 7yati. || Tu| apportes| de la joie| dans| ma vie."),
(6431,"wach ghadi_telbes taj dyal 2amira? || Est-ce que| tu vas porter| une couronne| de| princesse ?"),
(11612,"l5eyyaT Saweb wa7ed lkeswa l l2amira. || Le tailleur| a fait|2,3 une robe| pour| la princesse."),
(1693,"gelt lik lebsi mezyan. ||0,1 Je t’ai dit| de t’habiller| bien."),
(8958,"3ejbatni lkeswa dyalek. || J’aime|2 ta |1robe."),
(7898,"kaylbes mezyan. || Il s’habille| bien."),
(7083,"ana 7amla. || Je| suis enceinte."),
(1138,"kan7ebbek. || Je t’aime."),
(11240,"5ellina ntla9aw f 9a3at_lijtima3at. || Et si on| se retrouvait| dans| la salle de réunion ?"),
(3362,"3eyyeT 3la l3rousa w l3ris! ||0,1 Appelle| la mariée| et| le marié !"),
(3442,"kayDerbou lakourdiyoun, lbanjou, TTbel w lmousajjil! || Ils jouent| de l’accordéon,| du banjo,| du tambour| et| du magnétophone !"),
(12253,"ana m9tane3 2anna 2a7san l2afkar kayjiwni w ana kan3oum. || Je| suis convaincu| que| les meilleures| idées| me viennent|6,7,8 pendant que je me lave."),
]: ec(r,t)

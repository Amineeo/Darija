from u37c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:enfance sghouri','vocabulaire',"f Sghouri : « dans mon enfance ». Sghouri vient de Sghir, « petit ».",p="f Sghouri, kount 7echman. || Dans| mon enfance,| j’étais| timide.",c=["Mon petit frère est timide.","Dans mon enfance, j’étais timide.","Je suis timide avec les enfants."],b=1)
E(1,'trou',"Compléter : quand j’étais petit",'n:enfance','temps',"Dans le passé, « être » se dit : kount. ghadi nkoun est « je serai ».",p="melli kount Sghir, kount kan5af men lkelb. || Quand| j’étais| petit,|3,4 j’avais peur|5 du| chien.",s=1,d=['ghadi_nkoun','kankoun'])
E(1,'transformation',"Faire parler une femme",'n:enfance','accord',"Au féminin, l’adjectif prend -a : Sghira.",p="melli kount Sghir, kount mfechchech. || Quand| j’étais| petit,| j’étais| gâté.",r=["melli kount Sghira, kount mfechchcha. || Quand| j’étais| petite,| j’étais| gâtée.","melli kount Sghira, kount mfechcha. || Quand| j’étais| petite,| j’étais| gâtée."])
E(1,'ordre',O,'n:enfance kber','ordre',"Le verbe d’abord. Le lieu et la compagnie peuvent s’échanger.",p="kbert f kaza m3a jeddi. || J’ai grandi| à| Casablanca| avec| mon grand-père.",o=[[0,3,4,1,2]])
E(1,'trou',"Compléter : la maîtresse était gentille",'drif mou3ellima','accord',"lmou3ellima est une femme : Drifa. Drifin est le pluriel.",p="lmou3ellima dyali kant Drifa. || 1Ma |0maîtresse| était| gentille.",s=3,d=['Drif','Drifin'])
E(1,'association',"Relier chaque mot à son sens",'drif 9bi7 7echman mfechchech mou3ellima','vocabulaire',"Drif et 9bi7 sont des contraires.",a=[('drif','gentil'),('9bi7','méchant, vilain'),('7echman','timide, intimidé'),('mfechchech','gâté (un enfant)'),('mou3ellima','maîtresse, institutrice')])
E(1,'conjugaison',"Conjuguer « grandir » au passé, avec « tu »",'kber/passe','personne',"« Tu » : -ti, kberti. kbert est « j’ai grandi ».",v=('kber','passe','2sm','affirmatif'),p="wach kberti f lmeghrib? || Est-ce que| tu as grandi| au| Maroc ?")
E(1,'saisie',W,'n:enfance 7echman','temps',"kount deux fois : pour l’âge, puis pour le caractère.",e="Karim raconte : quand il était petit, il était timide. Écris sa phrase, avec « je ».",r=["melli kount Sghir, kount 7echman. || Quand| j’étais| petit,| j’étais| timide.","fach kount Sghir, kount 7echman. || Quand| j’étais| petit,| j’étais| timide.","mnin{quand} kount Sghir, kount 7echman. || Quand| j’étais| petit,| j’étais| timide.","kount 7echman melli kount Sghir. || J’étais| timide| quand| j’étais| petit.","kount 7echman fach kount Sghir. || J’étais| timide| quand| j’étais| petit.","kount 7echman mnin{quand} kount Sghir. || J’étais| timide| quand| j’étais| petit.","f Sghouri, kount 7echman. || Dans| mon enfance,| j’étais| timide."])
E(1,'saisie',W,'9bi7 drif','vocabulaire',"kan pour l’état passé ; walakin pour « mais ».",e="Parle de ton frère : il était insupportable, mais gentil.",r=["5ouya kan 9bi7, walakin Drif. || Mon frère| était| insupportable,| mais| gentil.","5ouya kan 9bi7 walakin Drif. || Mon frère| était| insupportable| mais| gentil.","kan 5ouya 9bi7, walakin Drif. || 1Mon frère |0était|2 insupportable,| mais| gentil.","kan 9bi7, walakin Drif. || Il était| insupportable,| mais| gentil.","kan 9bi7 walakin Drif. || Il était| insupportable| mais| gentil."])
E(1,'replique',Q,'kber','vocabulaire',"fin kberti? demande la ville où tu as grandi.",x="Dans le train, ta voisine te demande : « fin kberti? »",c=[("kount mfechchech. || J’étais| gâté.",False,"Elle demande un lieu."),("ghadi nmchi l kaza. || 0,1Je vais aller|2 à| Casablanca.",False,"C’est l’avenir, pas ton enfance."),("kbert f wa7ed lmdina Sghira. || J’ai grandi| dans| une |4petite |3ville.",True,"Oui : le verbe, puis le lieu.")])
E(1,'saisie',R,'sghouri n:enfance','vocabulaire',"kifach kounti demande comment tu étais. Réponds avec kount et un adjectif.",e="On te demande : « kifach kounti f Sghourek? » Réponds, si tu es un homme : timide, mais heureux.",r=["kount 7echman, walakin fer7an. || J’étais| timide,| mais| heureux.","kount 7echman walakin fer7an. || J’étais| timide| mais| heureux.","f Sghouri, kount 7echman, walakin fer7an. || Dans| mon enfance,| j’étais| timide,| mais| heureux."])
u.lecon(1,"Quand j’étais petit","dire où j’ai grandi et comment j’étais.",(0,3),['sghouri kber drif 9bi7','7echman mfechchech mou3ellima'],"Regarde le mot placé devant Sghir : kount, « j’étais », devient kounti avec « tu ».",'enfance-p-1 enfance-p-13 enfance-p-7',
 ("Comment dit-on « quand j’étais petite » ?",["melli ana Sghira","melli kount Sghira","imta kount Sghira"],1,"melli, kount, puis l’adjectif au féminin."),'enfance',"Répondre à quelqu’un qui te demande où tu as grandi.")
# 2
E(2,'qcm',C,'n:kan-imparfait kach-kach','temps',"kounna kanle3bou : deux verbes à « nous », une habitude passée.",p="kounna kanle3bou kach_kach. || 0,1Nous jouions|2 à cache-cache.",c=["Nous allons jouer à cache-cache.","Nous jouions à cache-cache.","Nous jouons à cache-cache."],b=1)
E(2,'trou',"Compléter : je jouais tous les jours",'n:kan-imparfait','temps',"Après kount, pour une habitude : kanl3eb. l3ebt raconte un fait terminé.",p="koul_nhar kount kanl3eb f zzen9a. || Tous les jours,|1,2 je jouais|3 dans| la rue.",s=2,d=['l3ebt','nl3eb'])
E(2,'transformation',"Passer à l’habitude passée",'n:kan-imparfait kanne99ez','temps',"On met kount devant, et le présent ne change pas.",p="kanne99ez men lkoursi. || Je saute| de| la chaise.",r=["kount kanne99ez men lkoursi. || 0,1Je sautais|2 de| la chaise."])
E(2,'ordre',O,'n:kan-imparfait kantselle9 weld-3emmi','ordre',"kount et kantselle9 restent côte à côte.",p="kount kantselle9 chchejra m3a weld_3emmi. || 0,1Je grimpais|2 à l’arbre| avec| mon cousin.",o=[[0,1,3,4,2]])
E(2,'trou',"Compléter : les deux verbes ensemble",'n:kan-imparfait','personne',"kanou est « ils » : le second verbe aussi, kayt5asmou.",p="kanou kayt5asmou 3la tilikoumand. || 0,1Ils se disputaient|2 pour| la télécommande.",s=1,d=['kant5asem','kant5asmou'])
E(2,'association',"Relier chaque mot à son sens",'kach-kach mounika tilikoumand weld-3emmi kantselle9','vocabulaire',"Deux mots viennent du français : kach kach et tilikoumand.",a=[('kach-kach','cache-cache'),('mounika','poupée'),('tilikoumand','télécommande'),('weld-3emmi','mon cousin'),('kantselle9','je grimpe')])
E(2,'transformation',"Dire le contraire",'n:kan-imparfait','negation',"C’est kan qui porte la négation : ma kountch.",p="kount kanl3eb blmounika. || 0,1Je jouais|2 à la poupée.",r=["ma_kountch kanl3eb blmounika. || 0,1Je ne jouais pas|2 à la poupée."])
E(2,'saisie',W,'n:kan-imparfait weld-3emmi','temps',"kount kanl3eb, puis m3a.",e="Raconte ton enfance : tu jouais avec ton cousin (côté père), dans la rue.",r=["kount kanl3eb m3a weld_3emmi f zzen9a. || 0,1Je jouais|2 avec| mon cousin| dans| la rue.","kount kanl3eb f zzen9a m3a weld_3emmi. || 0,1Je jouais|2 dans| la rue| avec| mon cousin.","ana kount kanl3eb m3a weld_3emmi f zzen9a. || Moi,|1,2 je jouais|3 avec| mon cousin| dans| la rue."])
E(2,'saisie',W,'n:kan-imparfait kant5asem','personne',"kounna, puis kan-…-ou : kounna kant5asmou.",e="Dis que ton frère et toi, vous vous disputiez beaucoup. Commence par ana w 5ouya.",r=["ana w 5ouya kounna kant5asmou bezzaf. || 0Moi| et|2 mon frère,|3,4 nous nous disputions|5 beaucoup.","ana w 5ouya, kounna kant5asmou bezzaf. || Moi| et| mon frère,|3,4 nous nous disputions|5 beaucoup."])
E(2,'replique',Q,'n:kan-imparfait','temps',"chnou kounti katdir demande une habitude : réponds avec kount et ka-.",x="Salma te demande : « chnou kounti katdir f SSif, melli kounti Sghir? »",c=[("mchit llb7er lbare7. || Je suis allé| à la mer| hier.",False,"C’est une seule fois, et c’était hier."),("kount kanmchi llb7er koul_nhar. || 0,1J’allais|2 à la mer| tous les jours.",True,"Oui : une habitude de ton enfance."),("ghadi nmchi llb7er. || 0,1Je vais aller|2 à la mer.",False,"Elle parle du passé.")])
E(2,'saisie',R,'n:kan-imparfait a2-30-lou3ba','temps',"La question a kounti katle3bi… ou katl3eb : réponds avec kount kanl3eb.",e="On te demande : « bach kounti katl3eb? » (avec quoi jouais-tu ?) Réponds : au ballon, avec ton frère.",r=["kount kanl3eb lkoura m3a 5ouya. || 0,1Je jouais|2 au ballon| avec| mon frère.","kount kanl3eb blkoura m3a 5ouya. || 0,1Je jouais|2 au ballon| avec| mon frère.","kount kanl3eb m3a 5ouya lkoura. || 0,1Je jouais|2 avec| mon frère|4 au ballon.","blkoura, m3a 5ouya. || Au ballon,| avec| mon frère."])
u.lecon(2,"On jouait dans la rue","raconter ce que je faisais tous les jours.",(1,5),['kach-kach mounika kanne99ez kantselle9','weld-3emmi kant5asem tilikoumand'],"Compte les verbes : il y en a deux, à la même personne.",'kan-imparfait-p-1 kan-imparfait-p-2 kan-imparfait-p-3',
 ("Comment dit-on « je jouais » (tous les jours) ?",["kount l3ebt","kan kanl3eb","kount kanl3eb"],2,"kount et kanl3eb : les deux sont à « je »."),'kan-imparfait',"Comparer nos jeux d’enfants.")
# 3
E(3,'qcm',C,'n:souvenir 3a9el','vocabulaire',"ba9i ajoute « encore » ; 3a9el 3la est « se souvenir de ».",p="wach ba9i 3a9el 3la jedda? || Est-ce que|1,2 tu te souviens encore|3 de| ma grand-mère ?",c=["Est-ce que ma grand-mère se souvient ?","Est-ce que tu te souviens encore de ma grand-mère ?","Est-ce que tu as oublié ma grand-mère ?"],b=1)
E(3,'trou',"Compléter : se souvenir de",'n:souvenir','vocabulaire',"39el se construit avec 3la. men et dyal traduisent d’autres « de ».",p="39elt 3la had ddar. || Je me souviens| de| cette| maison.",s=1,d=['men','dyal'])
E(3,'transformation',"Faire parler une femme",'n:souvenir ba9i','accord',"Deux mots s’accordent : ba9a et 3a9la.",p="ba9i 3a9el 3la koulchi. || 0,1Je me souviens encore|2 de| tout.",r=["ba9a 3a9la 3la koulchi. || 0,1Je me souviens encore|2 de| tout."])
E(3,'ordre',O,'n:souvenir me9leb','ordre',"39elti ouvre la question ; melli relie le souvenir.",p="39elti melli derna me9leb l karim? || Tu te souviens| quand| nous avons fait| une farce| à| Karim ?",o=[[0,1,2,4,5,3]])
E(3,'conjugaison',"Conjuguer « se souvenir » au passé, avec « tu »",'39el/passe n:souvenir','personne',"« Tu » : 39elti. Le français dirait « tu te souviens », au présent.",v=('39el','passe','2sm','affirmatif'),p="wach 39elti 3la lmou3ellima? || Est-ce que| tu te souviens| de| la maîtresse ?")
E(3,'trou',"Compléter : cette odeur me rappelle…",'kayfekkerni n:souvenir','accord',"rri7a est féminin : katfekkerni. katfekkrek serait « te rappelle ».",p="had rri7a katfekkerni f jedda. || Cette| odeur|2,3 me rappelle|4 ma grand-mère.",s=2,d=['kayfekkerni','katfekkrek'])
E(3,'trou',"Compléter : plein de fois",'ch7al-men-merra','vocabulaire',"ch7al men merra : « combien de fois ! », donc « plein de fois ».",p="ch7al_men_merra tleft f had lmdina! || Plein de fois,| je me suis perdu| dans| cette| ville !",s=0,d=['ma3emmri','dak_lwe9t'])
E(3,'saisie',W,'n:souvenir 39el/passe','vocabulaire',"39elti, sans « te » : le verbe suffit. Puis 3la.",e="Montre une photo à Karim : demande-lui s’il se souvient de cette maison.",r=["39elti 3la had ddar? || Tu te souviens| de| cette| maison ?","wach 39elti 3la had ddar? || Est-ce que| tu te souviens| de| cette| maison ?","kat39el 3la had ddar? || Tu te souviens| de| cette| maison ?","wach kat39el 3la had ddar? || Est-ce que| tu te souviens| de| cette| maison ?","wach ba9i 3a9el 3la had ddar? || Est-ce que|1,2 tu te souviens encore|3 de| cette| maison ?","ba9i 3a9el 3la had ddar? || 0,1Tu te souviens encore|2 de| cette| maison ?","wach 3a9el 3la had ddar? || Est-ce que| tu te souviens| de| cette| maison ?"])
E(3,'saisie',W,'kayfekkerni','vocabulaire',"tSwira est féminin : katfekkerni f…",e="Dis que cette photo te rappelle ton enfance.",r=["had ttSwira katfekkerni f Sghouri. || Cette| photo|2,3 me rappelle|4 mon enfance.","had ttSwira katfekkerni b Sghouri. || Cette| photo|2,3 me rappelle|4 mon enfance.","had ttSwira katfekkerni bSghouri. || Cette| photo| me rappelle| mon enfance."])
E(3,'replique',Q,'n:souvenir','vocabulaire',"Si tu ne te souviens pas, dis-le simplement : ma 39eltch.",x="Au café, un homme te dit : « wach 39elti 3liya? » Son visage ne te dit rien.",c=[("sme7_liya, ma_39eltch 3lik{de_toi}. || Pardon,| je ne me souviens pas| de toi.",True,"Oui : poli et franc."),("derna me9leb. || Nous avons fait| une farce.",False,"Tu ne réponds pas à sa question."),("ma_39eltch 3liya{de_moi}. || Je ne me souviens pas| de moi.",False,"Tu parles de toi ! « De toi » : 3lik.")])
E(3,'saisie',R,'n:souvenir jedda','accord',"ba9i 3a9el pour un homme, ba9a 3a9la pour une femme.",e="On te demande : « 3la chnou ba9i 3a9el? » Réponds : de ta grand-mère et de sa maison.",r=["ba9i 3a9el 3la jedda w ddar dyalha. || 0,1Je me souviens encore|2 de| ma grand-mère| et|6 de sa |5maison.","ba9a 3a9la 3la jedda w ddar dyalha. || 0,1Je me souviens encore|2 de| ma grand-mère| et|6 de sa |5maison.","39elt 3la jedda w ddar dyalha. || Je me souviens| de| ma grand-mère| et|5 de sa |4maison.","ba9i 3a9el 3la jedda w 3la ddar dyalha. || 0,1Je me souviens encore|2 de| ma grand-mère| et| de|7 sa |6maison.","ba9a 3a9la 3la jedda w 3la ddar dyalha. || 0,1Je me souviens encore|2 de| ma grand-mère| et| de|7 sa |6maison.","39elt 3la jedda w 3la ddar dyalha. || Je me souviens| de| ma grand-mère| et| de|6 sa |5maison.","kan39el 3la jedda w ddar dyalha. || Je me souviens| de| ma grand-mère| et|5 de sa |4maison.","3la jedda w ddar dyalha. || De| ma grand-mère| et|4 de sa |3maison."])
u.lecon(3,"Tu te souviens ?","évoquer un souvenir précis.",(6,8),['39el 3a9el ba9i jedda','kayfekkerni me9leb ch7al-men-merra'],"Regarde le petit mot qui suit « se souvenir ».",'souvenir-p-1 souvenir-p-2 souvenir-p-4',
 ("Comment dit-on « je me souviens de toi » ?",["39elt mennek","39elt 3lik","39elt lik"],1,"39el se construit avec 3la : 3lik, « de toi »."),'souvenir',"Regarder de vieilles photos avec des amis.")
# 4
E(4,'qcm',C,'kay7sab-liya bou3ou','vocabulaire',"kan kay7sab liya : on y croyait, et c’était faux.",p="kan_kay7sab_liya bou3ou te7t nnamousiya. || Je croyais que| le monstre était| sous| le lit.",c=["Le monstre était sous mon lit hier.","Je ne crois pas aux monstres.","Je croyais que le monstre était sous le lit."],b=2)
E(4,'trou',"Compléter : je pleurais",'kanbki n:kan-imparfait','personne',"kount demande un verbe à « je » : kanbki. katbki est « tu » ou « elle ».",p="kount kanbki 7it kan5af men bou3ou. || 0,1Je pleurais|2 parce que| j’ai peur| du| croque-mitaine.".replace("7it kan5af men bou3ou. || 0,1Je pleurais|2 parce que| j’ai peur| du| croque-mitaine","koul{chaque#autre-=كل} Sba7 f lmdrasa. || 0,1Je pleurais|2 tous les| matins| à| l’école"),s=1,d=['katbki','kaybki'])
E(4,'transformation',"Passer à l’habitude passée",'n:kan-imparfait 7jaya','personne',"jedda est « elle » : kant, puis kat3awed sans changement.",p="jedda kat3awed l7jayat. || Grand-mère| raconte| les contes.",r=["jedda kant kat3awed l7jayat. || Grand-mère|1,2 racontait|3 les contes.","kant jedda kat3awed l7jayat. || 1Grand-mère|0,2 racontait|3 les contes."])
E(4,'ordre',O,'b7al-ila','ordre',"b7al ila relie deux phrases : « je me sens », puis « j’ai oublié ».",p="kan7ess b7al_ila nsit chi_7aja. || J’ai l’impression| -| d’avoir oublié| quelque chose.".replace("| -| d’avoir oublié","|1,2 d’avoir oublié"))
E(4,'trou',"Compléter : des larmes",'dmou3','vocabulaire',"ddmou3 coulent des yeux. DDe7ka est « le rire ».",p="mama kanou ddmou3 f 3iniha. || Maman| avait| des larmes| dans| les yeux.",s=2,d=['DDe7ka','lmounika'])
E(4,'association',"Relier chaque mot à son sens",'bou3ou 7jaya kanbki dmou3 b7al-ila','vocabulaire',"dmou3 et kanbki vont ensemble : les larmes, pleurer.",a=[('bou3ou','croque-mitaine'),('7jaya','conte'),('kanbki','je pleure'),('dmou3','larmes'),('b7al-ila','comme si')])
E(4,'trou',"Compléter : tu croyais ça ?",'kay7sab-liya','personne',"On parle à « tu » : lik, « à toi ».",p="kan_kay7sab_lik ana mou3ellim? || Tu croyais que| j’étais| maître d’école ?",s=0,d=['kan_kay7sab_liya','kan_kay7sab_lina'])
E(4,'saisie',W,'kay7sab-liya','vocabulaire',"kan kay7sab liya, puis la phrase telle quelle, sans « que ».",e="Dis que tu croyais que la darija était facile.",r=["kan_kay7sab_liya ddarija sahla. || Je croyais que| la darija était| facile.","kan_kays7ab_liya ddarija sahla. || Je croyais que| la darija était| facile.","kan_kays7ab_liya belli ddarija sahla. || Je croyais| que| la darija était| facile.","kan_kay7sab_liya belli ddarija sahla. || Je croyais| que| la darija était| facile.","kount kanDenn ddarija sahla. || 0,1Je croyais que|2 la darija était| facile.","kount kanDenn belli ddarija sahla. || 0,1Je croyais|2 que| la darija était| facile."])
E(4,'saisie',W,'n:kan-imparfait 7jaya','personne',"kant avec jedda, et lina pour « nous ».",e="Raconte : ta grand-mère vous racontait des contes, à toi et à ton frère. Utilise lina.",r=["jedda kant kat3awed lina l7jayat. || Grand-mère|1,2,3 nous racontait|4 des contes.","jedda dyali kant kat3awed lina l7jayat. || 1Ma |0grand-mère|2,3,4 nous racontait|5 des contes.","kant jedda kat3awed lina l7jayat. || 1Grand-mère|0,2,3 nous racontait|4 des contes.","jedda kant kat3awed lina 7jayat. || Grand-mère|1,2,3 nous racontait|4 des contes.","jedda kant kat7ki lina l7jayat. || Grand-mère|1,2,3 nous racontait|4 des contes."])
E(4,'replique',Q,'kanbki','vocabulaire',"Pour consoler : meskina!, puis la question avec 3lach, « pourquoi ».",x="Tu trouves la petite sœur de Karim en larmes. Tu veux la consoler.",c=[("meskina! 3lach katbki? || La pauvre !| Pourquoi| pleures-tu ?",True,"Oui : un mot tendre, puis la question."),("nti mfechchcha! || Tu| es gâtée !",False,"Elle va pleurer encore plus."),("bou3ou te7t nnamousiya. || Le monstre est| sous| le lit.",False,"Tu lui fais peur !")])
E(4,'saisie',R,'n:kan-imparfait bou3ou','temps',"chnou kounti kat5af mennou veut dire « de quoi avais-tu peur ». Réponds avec kount kan5af men.",e="Karim te demande de quoi tu avais peur quand tu étais petit. Réponds : du croque-mitaine.",r=["kount kan5af men bou3ou. || 0,1J’avais peur|2 du| croque-mitaine.","melli kount Sghir, kount kan5af men bou3ou. || Quand| j’étais| petit,|3,4 j’avais peur|5 du| croque-mitaine.","melli kount Sghira, kount kan5af men bou3ou. || Quand| j’étais| petite,|3,4 j’avais peur|5 du| croque-mitaine.","fach kount Sghir, kount kan5af men bou3ou. || Quand| j’étais| petit,|3,4 j’avais peur|5 du| croque-mitaine.","fach kount Sghira, kount kan5af men bou3ou. || Quand| j’étais| petite,|3,4 j’avais peur|5 du| croque-mitaine.","mnin{quand} kount Sghir, kount kan5af men bou3ou. || Quand| j’étais| petit,|3,4 j’avais peur|5 du| croque-mitaine.","mnin{quand} kount Sghira, kount kan5af men bou3ou. || Quand| j’étais| petite,|3,4 j’avais peur|5 du| croque-mitaine.","f Sghouri, kount kan5af men bou3ou. || Dans| mon enfance,|2,3 j’avais peur|4 du| croque-mitaine.","men bou3ou. || Du| croque-mitaine."])
u.lecon(4,"Le monstre sous le lit","dire ce que je croyais et ce qui me faisait peur.",(10,13),['bou3ou 7jaya kay7sab-liya b7al-ila','kanbki dmou3'],"Regarde qui fait l’action : les deux verbes changent ensemble.",'kan-imparfait-p-5 kan-imparfait-p-9 kan-imparfait-p-7',
 ("Où se met la négation dans « je ne pleurais pas » ?",["kount ma kanbki","ma kountch kanbki","kount kanbkich"],1,"De préférence sur kan : ma kountch kanbki."),'kan-imparfait',"Rire de nos peurs d’enfant.")
# 5
E(5,'qcm',C,'zman tbeddel','vocabulaire',"zzman tbeddel : « les temps ont changé ». On le dit souvent en soupirant.",p="zzman tbeddel, w l3icha tbeddlat. || Les temps| ont changé,| et| la vie| a changé.",c=["Les temps ont changé, et la vie a changé.","Il fait beau, et la vie est belle.","Je n’ai pas le temps de changer de vie."],b=0)
E(5,'trou',"Compléter : à cette époque-là",'dak-lwe9t n:enfance','vocabulaire',"dak lwe9t renvoie au passé. daba est « maintenant », ghedda « demain ».",p="dak_lwe9t, l3icha kant bsiTa. || À cette époque-là,| la vie| était| simple.",s=0,d=['daba','ghedda'])
E(5,'transformation',"Passer au temps d’autrefois",'n:enfance bsit','temps',"Dans une phrase sans verbe, le passé s’ajoute avec kan : ici kant, car l3icha est féminin.",p="l3icha sahla. || La vie| est facile.",r=["l3icha kant sahla. || La vie| était| facile.","kant l3icha sahla. || 1La vie |0était |2facile."])
E(5,'ordre',O,'llah-yre7mou mat','ordre',"La formule se glisse juste après le nom du défunt.",p="jeddi, llah_yre7mou, kan Drif. || Mon grand-père,| paix à son âme,| était| gentil.",o=[[0,2,3,1]])
E(5,'trou',"Compléter : les voisins étaient gentils",'jiran drif','accord',"jjiran est un pluriel : Drifin.",p="jjiran dyalna kanou Drifin. || 1Nos |0voisins| étaient| gentils.",s=3,d=['Drif','Drifa'])
E(5,'conjugaison',"Conjuguer « grandir » au futur, avec « ils »",'kber/futur','personne',"« Ils » : ghadi ykebrou. ghadi ykber est « il va grandir ».",v=('kber','futur','3p','affirmatif'),p="ddrari ghadi_ykebrou dghya. || Les enfants| vont grandir| vite.")
E(5,'association',"Relier chaque expression à son sens",'llah-yre7mou 3emmri-ma-nensa dak-lwe9t mat 3icha','vocabulaire',"mat, puis llah yre7mou : on ajoute la formule dès qu’on parle d’un proche disparu.",a=[('llah-yre7mou','paix à son âme'),('3emmri-ma-nensa','je n’oublierai jamais'),('dak-lwe9t','à cette époque-là'),('mat','il est mort'),('3icha','vie, façon de vivre')])
E(5,'saisie',W,'n:enfance tbeddel','temps',"daba, « maintenant », puis koulchi tbeddel, « tout a changé ».",e="Dis que maintenant, tout a changé.",r=["daba koulchi tbeddel. || Maintenant,| tout| a changé.","daba tbeddel koulchi. || Maintenant,|2 tout |1a changé.","koulchi tbeddel daba. || Tout| a changé| maintenant."])
E(5,'saisie',W,'3emmri-ma-nensa','negation',"3emmri ma nensa suffit : il porte déjà « jamais » et « je ».",e="La journée se termine. Dis que tu n’oublieras jamais ce jour.",r=["3emmri_ma_nensa had nnhar. || Je n’oublierai jamais| ce| jour.","ma3emmerni nensa had nnhar. || 0,1Je n’oublierai jamais|2 ce| jour.","ma3emmri nensa had nnhar. || 0,1Je n’oublierai jamais|2 ce| jour.","3emmerni_ma_nensa had nnhar. || Je n’oublierai jamais| ce| jour.","had nnhar 3emmri_ma_nensah{je_ne_l'oublierai_jamais#expression-}. || Ce| jour,| je ne l’oublierai jamais."])
E(5,'replique',Q,'llah-yre7mou','vocabulaire',"Quand quelqu’un nomme un proche disparu, on répond par la formule.",x="La grand-mère de Karim te montre une photo : « hada rajli. mat hadi 3amayn. »",c=[("3emmri_ma_nensa! || Je n’oublierai jamais !",False,"Tu ne l’as pas connu."),("llah_yre7mou. || Paix à son âme.",True,"Oui : c’est la réponse attendue, simple et respectueuse."),("mebrouk! || Félicitations !",False,"Surtout pas : on le dit pour une bonne nouvelle.")])
E(5,'saisie',R,'n:enfance 3icha','temps',"kifach kant demande un état passé : kant bsiTa.",e="Un enfant te demande : « kifach kant l3icha melli kounti Sghir? » Réponds qu’elle était simple.",r=["kant bsiTa. || Elle était| simple.","l3icha kant bsiTa. || La vie| était| simple.","kant l3icha bsiTa. || 1La vie |0était |2simple.","dak_lwe9t, l3icha kant bsiTa. || À cette époque-là,| la vie| était| simple.","melli kount Sghir, l3icha kant bsiTa. || Quand| j’étais| petit,| la vie| était| simple.","melli kount Sghira, l3icha kant bsiTa. || Quand| j’étais| petite,| la vie| était| simple.","fach kount Sghir, l3icha kant bsiTa. || Quand| j’étais| petit,| la vie| était| simple.","fach kount Sghira, l3icha kant bsiTa. || Quand| j’étais| petite,| la vie| était| simple."])
u.lecon(5,"Autrefois et maintenant","comparer le passé et aujourd’hui.",(14,19),['dak-lwe9t zman 3icha bsit','jiran tbeddel','mat llah-yre7mou 3emmri-ma-nensa'],"Relève les mots qui datent : autrefois, à cette époque, maintenant.",'enfance-p-5 enfance-p-9 enfance-p-10',
 ("Comment ajoute-t-on le passé à « l3icha bsiTa » ?",["l3icha kant bsiTa","l3icha bsiTa daba","l3icha ghadi tkoun bsiTa"],0,"kant, car l3icha est féminin."),'enfance',"Écouter une personne âgée et lui répondre.",True)
u.defs('''
ghadi_nkoun ; غادي نكون ; verbe ; a1-02-kan ; - ; je serai
kankoun ; كنكون ; verbe ; a1-02-kan ; - ; je suis d’habitude
blkoura ; بالكورة ; nom ; a1-15-koura ; - ; au ballon
bSghouri ; بصغري ; nom ; sghouri ; - ; à mon enfance
3emmri_ma_nensah ; عمّري ما ننساه ; expression ; 3emmri-ma-nensa ; - ; je ne l’oublierai jamais
fSghourek ; فصغرك ; nom ; sghouri ; f.ف.P+Sghour.صغر.r+ek.ك.o ; de ton enfance
fSSghour ; فالصغر ; nom ; sghouri ; - ; dans l’enfance
men_SSghour ; من الصغر ; nom ; sghouri ; - ; de l’enfance
men_Sghourna ; من صغرنا ; nom ; sghouri ; - ; depuis notre enfance
ina ; إينا ; interrogatif ; - ; - ; quel, quelle
kbar ; كبار ; adjectif ; a1-02-kbir ; - ; grands
lkbar ; الكبار ; nom ; a1-02-kbir ; - ; les grands
lajwiba ; الأجوبة ; nom ; - ; - ; les réponses
ki7sabna ; كيحسابنا ; expression ; kay7sab-liya ; - ; nous croyions
kansougou ; كنسوڭو ; verbe ; - ; - ; nous conduisons
lmouter ; الموطر ; nom ; - ; - ; la mobylette
lpyanou ; البيانو ; nom ; - ; - ; le piano
kanfre7 ; كنفرح ; verbe ; - ; - ; je me réjouis
liyam ; ليّام ; nom ; - ; - ; les jours
katjini ; كتجيني ; verbe ; - ; - ; elle me vient
lou3ba ; لعبة ; nom ; a2-30-lou3ba ; - ; jouet
lla3bin ; لاعبين ; verbe ; - ; - ; en train de jouer
la3bin ; لاعبين ; verbe ; - ; - ; en train de jouer
kant7eddaw ; كنتحدّاو ; verbe ; - ; - ; nous nous lancions des défis
b3Diyatna ; بعضياتنا ; pronom ; - ; - ; les uns les autres
flghna ; فالغنا ; nom ; - ; - ; en chant
fga3 ; فڭاع ; preposition ; - ; - ; à tous
law9at ; الأوقات ; nom ; a1-12-we9t ; - ; les moments
kayghenni ; كيغنّي ; verbe ; a1-15-kanghenni ; - ; il chante
fne3asou ; فنعاسو ; nom ; - ; - ; dans son sommeil
flmdrasa ; فالمدرسة ; nom ; a1-10-mdrasa ; - ; à l’école
kay9emmer ; كيقمّر ; verbe ; - ; - ; il joue de l’argent
fi3a2ila ; فعائلة ; nom ; a1-02-3a2ila ; - ; dans une famille
labas_3liha ; لاباس عليها ; expression ; - ; - ; aisée
labas ; لاباس ; expression ; - ; - ; bien
t39el ; تعقل ; verbe ; 39el ; - ; tu te souviens
jjilali ; الجيلالي ; autre ; - ; - ; Jilali
jouliya ; جوليا ; autre ; - ; - ; Julia
a5ir ; آخر ; autre ; - ; - ; la dernière
achnahiya ; أشناهيا ; interrogatif ; - ; - ; quelle est
l9ayma ; القايمة ; nom ; - ; - ; la carte
bent_3emmi ; بنت عمّي ; expression ; weld-3emmi ; - ; ma cousine
krehet ; كرهت ; verbe ; - ; - ; j’ai détesté
kant ; كانت ; verbe ; a1-02-kan ; - ; elle était
3emmerkoum ; عمّركم ; adverbe ; a2-30-ma3emmri ; - ; jamais, vous
machakil ; مشاكل ; nom ; a1-14-mouchkil ; - ; des problèmes
l9dam ; القدام ; adjectif ; a1-05-9dim ; - ; anciens
diksa3 ; ديك الساع ; adverbe ; - ; - ; à ce moment-là
5ayef ; خايف ; adjectif ; a2-18-5eft ; - ; inquiet, qui a peur
t5asemt ; تخاصمت ; verbe ; kant5asem ; - ; je me suis disputé
ma3emmri ; ما عمّري ; adverbe ; a2-30-ma3emmri ; - ; jamais, moi
lbeTT ; البطّ ; nom ; - ; - ; les canards
lwezz ; الوزّ ; nom ; - ; - ; les oies
kaykoun ; كيكون ; verbe ; a1-02-kan ; - ; il est d’habitude
3ziz ; عزيز ; adjectif ; - ; - ; cher
katghouch ; كتغشّ ; verbe ; - ; - ; tu triches
fechechtih ; فشّشتيه ; verbe ; mfechchech ; - ; tu l’as gâté
y3Tiwna ; يعطيونا ; verbe ; - ; - ; ils vont nous donner
SSouba ; الصوبا ; nom ; - ; - ; la soupe
9ase7 ; قاصح ; adjectif ; - ; - ; dur
b7al_ella ; بحال إلا ; connecteur ; b7al-ila ; - ; comme si
tweDDerna ; توضّرنا ; verbe ; - ; - ; nous nous sommes perdus
katfekkrek ; كتفكّرك ; verbe ; kayfekkerni ; - ; elle te rappelle
bch7al ; فشحال ; interrogatif ; - ; - ; combien
fch7al ; فشحال ; interrogatif ; - ; - ; combien
fhad ; فهاد ; preposition ; - ; - ; dans ce
ddenya ; الدنيا ; nom ; - ; - ; le monde, la vie
tkoun ; تكون ; verbe ; a1-02-kan ; - ; être
tfekkerti ; تفكّرتي ; verbe ; a2-18-tfekkert ; - ; tu t’es souvenu
7aja ; حاجة ; nom ; - ; - ; chose
tiknouloujya ; تيكنولوجيا ; nom ; - ; - ; la technologie
ma_yemkench ; ما يمكنش ; verbe ; - ; - ; ce n’est pas possible
hadaf ; هدف ; nom ; - ; - ; but, objectif
n5elliwha ; نخلّيوها ; verbe ; - ; - ; laissons-la
ma3emmerni_mansa ; ما عمّرني ما نسا ; expression ; 3emmri-ma-nensa ; - ; je n’oublierai jamais
kay2etter ; كيأتّر ; verbe ; - ; - ; il influence
ljew ; الجوّ ; nom ; - ; - ; le temps, le climat
rasek ; راسك ; nom ; - ; - ; toi-même
ywerri ; يورّي ; verbe ; - ; - ; montrer, avec « il »
koull ; كلّ ; autre ; - ; - ; chaque
mou3ellim ; معلّم ; nom ; mou3ellima ; - ; maître
kayt5eSSeS ; كيتخصّص ; verbe ; - ; - ; il se spécialise
fmadda ; فمادّة ; nom ; - ; - ; dans une matière
kanDDarbou ; كنضّاربو ; verbe ; - ; - ; nous nous battons
koulla ; كلّ ; autre ; - ; - ; chaque
3chiya ; عشية ; nom ; a1-06-3chiya ; - ; soir
fkaren ; فكارن ; nom ; - ; - ; des tortues
Dherha ; ضهرها ; nom ; - ; - ; son dos
katdir ; كتدير ; verbe ; a1-01-dar ; - ; elle fait
krehet ; كرهت ; verbe ; - ; - ; j’ai détesté
sir ; سير ; verbe ; a1-05-mcha ; - ; va
ddi ; دّي ; verbe ; - ; - ; emmène
brahech ; براهش ; nom ; - ; - ; gamins
ne99ez ; نقّز ; verbe ; kanne99ez ; - ; saute
ghanb9a ; غنبقا ; verbe ; - ; - ; je vais rester
lma9lab ; المقلب ; nom ; me9leb ; l.ال.a+ma9lab.مقلب.r ; la farce
l5aTir ; الخطير ; adjectif ; - ; - ; terrible
lmama ; لماما ; nom ; - ; - ; à maman
''')
ec=u.ec
for r,t in [
(11727,"melli kounna Sghar, kounna kansougou lmouter koul_nhar. || Quand| nous étions| petits,|3,4 nous conduisions|5 la mobylette| tous les jours."),
(12464,"melli kount Sghir, kount kandir lpyanou. || Quand| j’étais| petit,|3,4 je faisais|5 du piano."),
(12256,"twe77echt liyam melli kount kanfre7 melli katjini lou3ba jdida. || 0Je regrette| les jours| où|3,4 je me réjouissais|5 quand|6 je recevais|8 un nouveau |7jouet."),
(12236,"39elti melli kounna kanb9aw sehranin lila kamla kanle3bou? || Tu te souviens| quand|2,3 nous restions|4 éveillés|6 toute |5la nuit|7 à jouer ?"),
(12436,"39elti melli kounna kant7eddaw b3Diyatna flghna? || Tu te souviens| quand|2,3 nous nous défiions|4 l’un l’autre| au chant ?"),
(2991,"kan kayghenni fga3 law9at. || 0,1Il chantait|2,3 à tout moment."),
(2994,"kan kayghenni 7tta{même} fne3asou. || 0,1Il chantait|2 même| dans son sommeil."),
(6896,"rah{particule_d’insistance} kount kanjri bezzaf flmdrasa. || 0,1,2Je courais|3 beaucoup| à l’école."),
(9398,"kan kay9emmer bezzaf. || 0,1Il jouait de l’argent,|2 beaucoup."),
(4662,"kount kanbki bezzaf. || 0,1Je pleurais|2 beaucoup."),
(7592,"dima kaybki. || 1Il pleure |0toujours."),
(8334,"kaybki 3la{pour} lou3ba. || Il pleure| pour| un jouet."),
(7696,"baba mat fach kount Sghir. || Mon père| est mort| quand| j’étais| petit."),
(7075,"jeddi mat. || Mon grand-père| est mort."),
(7076,"jedda matet. || Ma grand-mère| est morte."),
(7077,"twe77echt jedda. || 1Ma grand-mère |0me manque."),
(7211,"llah_yre7mou. || Paix à son âme."),
(9658,"dghya kber. || 1Il a grandi |0vite."),
(8905,"kber fi3a2ila labas_3liha. || Il a grandi| dans une famille| aisée."),
(8902,"wach 39elti? || Est-ce que| tu t’es souvenu ?"),
(7955,"wach 39elti 3lih{de_lui}? || Est-ce que| tu te souviens| de lui ?"),
(9615,"ma_39eltch. || Je ne me souviens pas."),
(9661,"kan39el 3lih{de_lui} mezyan. || Je me souviens |2bien |1de lui."),
(1771,"t39el 3la jjilali? || Tu te souviens| de| Jilali ?"),
(1778,"ayeh, 3a9el 3la hadchi! || Oui,| je me souviens| de| ça !"),
(4663,"ana 3a9el 3la hadchi. || Moi,| je me souviens| de| ça."),
(2686,"wach ba9i 3a9el 3la jouliya? || Est-ce que|1,2 tu te souviens encore|3 de| Julia ?"),
(3287,"achnahiya a5ir 7aja 3a9el 3liha{dont,_d’elle}? || Quelle est| la dernière| chose|3 dont tu te souviens ?|4 -".replace("|3 dont tu te souviens ?|4 -","|3,4 dont tu te souviens ?")),
(12315,"39elti dak lma9lab l5aTir lli derna lmama? || Tu te souviens de| cette |3énorme |2farce| que|5 nous avons faite| à maman ?".replace("| que|5 nous","|4 que| nous")),
(7390,"t5asemt m3ah. || Je me suis disputé| avec lui."),
(4899,"kanji lhna{ici} ch7al_men_merra w ma3emmri cheftek! || Je viens| ici| très souvent| et|4,5 je ne t’ai jamais vu !"),
(1496,"ana kanfeDDel lbeTT, lwezz chi_merrat kaykoun 9bi7. || Moi,| je préfère| les canards ;|4 parfois,|3 les oies|5 sont| méchantes."),
(803,"rak ba9i Drif, nta 3ziz 3liya{pour_moi} wa5a{même_si} katghouch! || 0,1Tu es encore|2 gentil,|3,4,5 je t’aime bien|6 même si| tu triches !"),
(1704,"ma_kanch hakka, fechechtih bezzaf! || Il n’était pas| comme ça,| tu l’as |3trop |2gâté !".replace("tu l’as |3trop |2gâté","2tu l’as gâté|3 beaucoup trop") if 0 else "ma_kanch hakka, fechechtih bezzaf! || Il n’était pas| comme ça,|2 tu l’as |3trop |2gâté !"),
(11539,"ana 7echman{honteux,_gêné} bezzaf 3la chnou dert. || J’|1ai |2très |1honte|3 de| ce que| j’ai fait."),
(12258,"39elti fach kan_kay7sab_lina lkbar 3endhoum ga3 lajwiba? || Tu te souviens| quand| nous croyions que| les grands| avaient| toutes| les réponses ?"),
(1785,"kan_kay7sab_liya wach{que} ghadi y3Tiwna ghir SSouba w l5oubz 9ase7! || Je croyais|1 qu’|2,3ils nous donneraient|4 seulement| de la soupe| et| du pain| dur !"),
(6984,"kan7ess b7al_ila tweDDerna. || J’ai l’impression| que| nous sommes perdus."),
(12677,"kayfekkerni fch7al 7na Sghar fhad ddenya. || Ça me rappelle| combien| nous| sommes petits| dans ce| monde."),
(12313,"3emmrek tfekkerti ch7al men 7aja tbeddlat melli kounna Sghar? || 0T’es-tu déjà |1rappelé| combien| de| choses| ont changé| depuis que| nous étions| petits ?"),
(12272,"ma_yemkench ch7al tiknouloujya tbeddlat men_Sghourna! || C’est incroyable| comme| la technologie| a changé| depuis notre enfance !"),
(353,"kan 3endi hadaf bsiT. || 0,1J’avais|2 un objectif| simple."),
(8190,"7aja bsiTa. || Une chose| simple."),
(4972,"yallah n5elliwha bsiTa. || Allez,| laissons ça| simple."),
(11781,"ma3emmerni_mansa had nnhar. || Je n’oublierai jamais| ce| jour."),
(12160,"kifach kay2etter ljew 3la l3icha hna? || Comment| influe|2 le climat|3 sur| la vie| ici ?".replace("| influe|2 le climat|3 sur","| le climat |1influe|3 sur") if 0 else "kifach kay2etter ljew 3la l3icha hna? || Comment |2le climat |1influe|3 sur| la vie| ici ?"),
(9763,"ghir 5elli zzman ywerri lik. || 1Laisse |0simplement|2 le temps|3,4 te le montrer."),
(3830,"koull mou3ellim kayt5eSSeS fmadda. || Chaque| maître| se spécialise| dans une matière."),
(215,"sir, ddi m3ak jouj brahech, ne99ez, ana ghanb9a hna. || Va,| emmène|2 avec toi| deux| gamins,| saute,|6,7 moi, je reste|8 ici."),
(12152,"la3bin kach_kach. || Ils sont en train de jouer| à cache-cache."),
(5050,"wella nta 5ayef 3la jjiran? || Ou alors| tu| t’inquiètes| pour| les voisins ?"),
(12433,"39elti melli kounna kanDDarbou 3la{pour} tilikoumand koulla 3chiya? || Tu te souviens| quand|2,3 nous nous battions|4 pour| la télécommande| chaque| soir ?"),
(12266,"39elti melli kan ki7sabna kayn bou3ou te7t men nnamousiya? || Tu te souviens| quand|2,3 nous croyions|4 qu’il y avait| un monstre|6,7 sous| le lit ?"),
(3185,"fach kount Sghir, krehet bent_3emmi, kant katdir fkaren fou9 Dherha. || Quand| j’étais| petit,| je détestais| ma cousine,|5,6 elle mettait|7 des tortues| sur| son dos."),
]: ec(r,t)

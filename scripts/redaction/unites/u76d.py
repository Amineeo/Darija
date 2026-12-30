from u76c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'n:plus-que-parfait','temps',"kan, puis le passé : ce qui était déjà fait.",p="melli wSelt, kanou mchaw. || Quand| je suis arrivé,|2,3 ils étaient partis.",c=["Quand je suis arrivé, ils partaient.","Quand je suis arrivé, ils étaient partis.","Quand j’arriverai, ils partiront."],b=1)
E(1,'trou',"Compléter : l’arbre généalogique",'chejrat-l3a2ila','vocabulaire',"Des racines, des branches, et des cousins partout.",p="adam rsem chejrat_l3a2ila. || Adam| a dessiné| l’arbre généalogique.",s=2,d=['rDa_lwalidin','3am_lboun'])
E(1,'transformation',"Même phrase, avec « elle » (ma grand-mère)",'n:plus-que-parfait','personne',"kan et le verbe changent tous les deux.",p="jeddi kan mat. || Mon grand-père|1,2 était mort.",r=["jeddati kanet matet. || Ma grand-mère|1,2 était morte.","jedda kanet matet. || Grand-mère|1,2 était morte."])
E(1,'ordre',O,'n:plus-que-parfait','ordre',"Qui, kan, le verbe au passé, puis 9bel.",p="jeddi kan mat 9bel l2isti9lal. || Mon grand-père|1,2 était mort| avant| l’indépendance.",o=[[1,2,0,3,4],[3,4,0,1,2]])
E(1,'association',A,'chejrat-l3a2ila 3eskri isti9lal 7fid b1-48-jdoud','vocabulaire',"De quoi commenter une vieille photo.",a=[('chejrat-l3a2ila','arbre généalogique'),('3eskri','soldat'),('isti9lal','indépendance'),('7fid','petit-fils'),('b1-48-jdoud','ancêtres')])
E(1,'trou',"Compléter : soldat",'3eskri','vocabulaire',"Sur la photo, il porte un uniforme.",p="jedd baba kan 3eskri. || Le grand-père de| mon père| était| soldat.",s=3,d=['twam','yatim'])
E(1,'trou',"Compléter : mon petit-fils",'7fid','vocabulaire',"Le fils de mon fils, ou de ma fille.",p="7fidi bda lmedraSa lyoum. || Mon petit-fils| a commencé| l’école| aujourd’hui.",s=0,d=['nsibi','3gouzti'])
E(1,'saisie',W,'isti9lal','vocabulaire',"tzad, 9bel, puis l2isti9lal.",e="On te demande l’âge de ton grand-père. Personne ne le sait au juste. Dis : « Mon grand-père est né avant l’indépendance. » (il est né : tzad)",r=["jeddi tzad 9bel l2isti9lal. || Mon grand-père| est né| avant| l’indépendance.","jeddi twled 9bel l2isti9lal. || Mon grand-père| est né| avant| l’indépendance.","jeddi kan tzad 9bel l2isti9lal. || Mon grand-père|1,2 était né| avant| l’indépendance."])
E(1,'saisie',W,'n:plus-que-parfait','temps',"kount, puis nsit.",e="Lalla Fetna attend, et son nom t’échappe. Plus tard, avoue à Salma : « J’avais oublié son nom. » (j’ai oublié : nsit ; son nom, à elle : smiytha)",r=["kount nsit smiytha. ||0,1 J’avais oublié| son nom.","ana kount nsit smiytha. || Moi,|1,2 j’avais oublié| son nom."])
E(1,'replique',Q,'7fid','vocabulaire',"Répondre à une grand-mère fière.",x="Dans le train, une dame te montre quarante-deux photos du même bébé. Elle attend, les yeux brillants.",c=[("hada 7fidek? tbarkellah! || C’est| ton petit-fils ?| Que Dieu le protège !",True,"Oui. Prépare-toi : il y a une deuxième pochette."),("hada 3eskri. || C’est| un soldat.",False,"Avec une tétine ?"),("kan mat 9bel l2isti9lal. ||0,1 Il était mort| avant| l’indépendance.",False,"Relis la phrase, puis présente tes excuses.")])
E(1,'saisie',R,'3eskri','vocabulaire',"jeddi kan 3eskri.",e="Jedda te demande : « chnou kan kaydir jeddek? » Réponds : « Mon grand-père était soldat. »",r=["jeddi kan 3eskri. || Mon grand-père| était| soldat.","kan 3eskri. || Il était| soldat.","houwa kan 3eskri. || Lui,| il était| soldat."])
u.lecon(1,"Une feuille ne suffit pas","raconter ce qui s’était passé avant.",(0,4),['chejrat-l3a2ila 3eskri','isti9lal 7fid'],"Repère kan et le verbe qui le suit : à quel temps est ce verbe ?",'plus-que-parfait-p-1 plus-que-parfait-p-2 plus-que-parfait-p-3',
 ("« J’avais oublié » se dit :",["kount kannsa","kan nsit","kount nsit"],2,"kan suit la personne, puis le verbe est au passé."),'plus-que-parfait',"Commenter une vieille photo de famille.")
# 2
E(2,'qcm',C,'tsal7ou','vocabulaire',"tSal7ou : ils ont fait la paix.",p="t5aSmou 3am, w men_be3d tSal7ou. || Ils ont été fâchés| un an,| et| ensuite| ils se sont réconciliés.",c=["Ils ont été fâchés un an, puis ils se sont réconciliés.","Ils ont travaillé un an, puis ils se sont mariés.","Ils se sont perdus un an, puis ils sont rentrés."],b=0)
E(2,'trou',"Compléter : l’héritage",'wert','vocabulaire',"Trois hectares, sept frères, et un notaire.",p="t5aSmou 3la lwert. || Ils se sont disputés| pour| l’héritage.",s=2,d=['l9bila','ttwam'])
E(2,'transformation',"Même phrase, avec « elle » (« ma sœur » : 5ti)",'n:ecart-age','accord',"kber ne change pas.",p="5ouya kber menni b 3amayn. || Mon frère| est plus âgé| que moi| de| deux ans.",r=["5ti kber menni b 3amayn. || Ma sœur| est plus âgée| que moi| de| deux ans."])
E(2,'ordre',O,'n:ecart-age','ordre',"Qui, kber, men, puis l’écart avec b.",p="3emmi Sgher men baba b 3am. || Mon oncle| est plus jeune| que| mon père| d’| un an.",o=[])
E(2,'association',A,'twam wert tsal7ou 9bila mazouzi','vocabulaire',"Une histoire de frères, en cinq mots.",a=[('twam','jumeaux'),('wert','héritage'),('tsal7ou','ils se sont réconciliés'),('9bila','tribu'),('mazouzi','petit dernier')])
E(2,'trou',"Compléter : des jumeaux",'twam','vocabulaire',"Deux d’un coup.",p="3emmi w baba twam. || Mon oncle| et| mon père| sont jumeaux.",s=3,d=['3eskri','yatim'])
E(2,'conjugaison',"Conjuguer « se disperser » au passé, avec « elle »",'tferre9/passe','personne',"« Elle » au passé : -at.",v=('tferre9','passe','3sf','affirmatif'),p="l3a2ila tferr9at f 3am_lboun. || La famille| s’est dispersée| pendant| l’année de la famine.")
E(2,'saisie',W,'mazouzi','vocabulaire',"ana, puis lmazouzi.",e="Tes frères t’accusent d’avoir toujours eu la plus grosse part de gâteau. Explique : « Je suis le petit dernier. »",r=["ana lmazouzi. || Je suis| le petit dernier.","ana houwa lmazouzi. || Moi,| je suis| le petit dernier.","ana lmazouziya. || Je suis| la petite dernière.","ana hiya lmazouziya. || Moi,| je suis| la petite dernière."])
E(2,'saisie',W,'n:ecart-age','vocabulaire',"Sgher, menni, puis b.",e="On vous prend pour des jumelles, ta sœur et toi. Précise : « Ma sœur est plus jeune que moi d’un an. » (plus jeune : Sgher)",r=["5ti Sgher menni b 3am. || Ma sœur| est plus jeune| que moi| d’| un an.","5ti Sghira 3liya b 3am. || Ma sœur| est plus jeune| que moi| d’| un an."])
E(2,'replique',Q,'tsal7ou','vocabulaire',"Annoncer une bonne nouvelle.",x="Tes deux oncles ne se parlaient plus depuis l’histoire du chameau. Ce matin, tu les as vus partager un thé.",c=[("tferr9ou men_be3d{après#preposition} l3ers. || Ils se sont séparés| après| la noce.",False,"C’est le contraire que tu viens de voir."),("3mami tSal7ou! l7emdoullah! || Mes oncles| se sont réconciliés !| Dieu merci !",True,"Oui. Reste à savoir qui garde le chameau."),("ana lmazouzi. || Je suis| le petit dernier.",False,"Vrai ou faux, cela n’explique pas le thé.")])
E(2,'saisie',R,'n:ecart-age','vocabulaire',"kber menni, puis b 3amayn.",e="Lalla Fetna te demande : « b ch7al kber mennek 5ouk? » Réponds : « Il est plus âgé que moi de deux ans. »",r=["kber menni b 3amayn. || Il est plus âgé| que moi| de| deux ans.","houwa kber menni b 3amayn. || Lui,| il est plus âgé| que moi| de| deux ans.","5ouya kber menni b 3amayn. || Mon frère| est plus âgé| que moi| de| deux ans.","kbir 3liya b 3amayn. || Il est plus âgé| que moi| de| deux ans.","houwa kbir 3liya b 3amayn. || Lui,| il est plus âgé| que moi| de| deux ans.","5ouya kbir 3liya b 3amayn. || Mon frère| est plus âgé| que moi| de| deux ans.","b 3amayn. || De| deux ans."])
u.lecon(2,"Les jumeaux et le chameau","comparer des âges, et raconter une brouille.",(4,7),['twam mazouzi wert','tsal7ou 9bila tferre9'],"Cherche l’écart d’âge : quel petit mot le précède ?",'ecart-age-p-1 ecart-age-p-2 ecart-age-p-6',
 ("« Plus âgé que moi de deux ans » se dit :",["kber menni f 3amayn","kber menni b 3amayn","kber menni 3la 3amayn"],1,"kber, men, puis b pour l’écart."),'ecart-age',"Présenter tes frères et sœurs.")
# 3
E(3,'qcm',C,'n:chaine-parente','vocabulaire',"bent : la fille de ; weld 3emmi : le fils de mon oncle.",p="hadi bent weld 3emmi. || C’est| la fille du| fils de| mon oncle.",c=["C’est la fille de ma tante.","C’est la femme de mon cousin.","C’est la fille du fils de mon oncle."],b=2)
E(3,'trou',"Compléter : ma belle-mère",'3gouza','vocabulaire',"La mère de l’autre moitié.",p="3gouzti kaTTeyyeb mezyan! || Ma belle-mère| cuisine| bien !",s=0,d=['nsibi','lwSiya'])
E(3,'transformation',"Dire « la femme de mon oncle » (3emmi)",'n:chaine-parente','ordre',"mrat, puis le nom, sans dyal.",p="hadi mrat 5ouya. || C’est| la femme de| mon frère.",r=["hadi mrat 3emmi. || C’est| la femme de| mon oncle."])
E(3,'ordre',O,'n:chaine-parente','ordre',"Du plus proche au plus lointain, avec « mon » à la fin.",p="hadik mrat weld 5ali. || Celle-là,| c’est la femme du| fils de| mon oncle.",o=[])
E(3,'association',A,'3gouza nsib lousa 2armla a2-25-3ris','vocabulaire',"La famille que l’on gagne en se mariant.",a=[('3gouza','belle-mère'),('nsib','beau-frère, gendre'),('lousa','sœur de mon mari'),('2armla','veuve'),('a2-25-3ris','marié')])
E(3,'trou',"Compléter : veuve",'2armla','vocabulaire',"Son mari est mort.",p="jeddati wellat 2armla Sghira. || Ma grand-mère| est devenue| veuve| jeune.",s=2,d=['lmazouziya','3gouza'])
E(3,'trou',"Compléter : mon beau-frère",'nsib','vocabulaire',"Le mari de ma sœur, par exemple.",p="nsibi 5eddam f warzazat. || Mon beau-frère| travaille| à| Ouarzazate.",s=0,d=['lousti','7fidi'])
E(3,'saisie',W,'n:chaine-parente','accord',"bent, puis 5ti.",e="Une petite fille court vers toi au parc. Explique à ton ami : « C’est la fille de ma sœur. »",r=["hadi bent 5ti. || C’est| la fille de| ma sœur.","hadi hiya bent 5ti. ||0,1 C’est| la fille de| ma sœur.","hiya bent 5ti. || C’est| la fille de| ma sœur."])
E(3,'saisie',W,'3gouza','vocabulaire',"3gouzti, puis kaTTeyyeb mezyan.",e="Ton ami goûte le couscous et te demande la recette. Dis fièrement : « Ma belle-mère cuisine bien ! » (elle cuisine : kaTTeyyeb)",r=["3gouzti kaTTeyyeb mezyan! || Ma belle-mère| cuisine| bien !","nsibti kaTTeyyeb mezyan! || Ma belle-mère| cuisine| bien !","7mati kaTTeyyeb mezyan! || Ma belle-mère| cuisine| bien !","3gouzti kaTTeyyeb mezyan bezzaf! || Ma belle-mère| cuisine|3 très |2bien !"])
E(3,'replique',Q,'n:chaine-parente','vocabulaire',"Situer quelqu’un dans la famille.",x="Au mariage, un inconnu te serre dans ses bras, te remet un billet dans la poche et disparaît. Ta cousine te demande qui c’est.",c=[("wa9ila hada weld 5t jeddi! || Peut-être que| c’est| le fils de| la sœur de| mon grand-père !",True,"Oui. Et s’il ne l’est pas, le billet, lui, est bien réel."),("lousti kber menni. || Ma belle-sœur| est plus âgée| que moi.",False,"Elle a une moustache, maintenant ?"),("hadi chejra. || C’est| un arbre.",False,"Il serrait fort, d’accord, mais tout de même.")])
E(3,'saisie',R,'n:chaine-parente','vocabulaire',"weld, puis 5alti.",e="On te demande : « chkoun hadak? » C’est le fils de ta tante, la sœur de ta mère. Réponds : « C’est le fils de ma tante. »",r=["hadak weld 5alti. || C’est| le fils de| ma tante.","hada weld 5alti. || C’est| le fils de| ma tante.","weld 5alti. || Le fils de| ma tante.","houwa weld 5alti. || C’est| le fils de| ma tante."])
u.lecon(3,"La maison de la belle-mère","dire qui est qui dans la famille.",(8,13),['3gouza nsib','lousa 2armla'],"Où se trouve « mon » dans ces chaînes : au premier mot, ou au dernier ?",'chaine-parente-p-1 chaine-parente-p-4 chaine-parente-p-7',
 ("« Le fils de ma tante » se dit :",["weld 5alti","lweld 5alti","weldi 5alti"],0,"Un seul possessif, à la fin, et pas d’article."),'chaine-parente',"Nommer les personnes d’une photo de mariage.")
# 4
E(4,'qcm',C,'trebbit','vocabulaire',"3end : chez.",p="ana trebbit 3end jeddati. || Moi,| j’ai été élevé| chez| ma grand-mère.",c=["J’ai rendu visite à ma grand-mère.","J’ai été élevé chez ma grand-mère.","Ma grand-mère m’a appelé."],b=1)
E(4,'trou',"Compléter : orphelin",'yatim','vocabulaire',"Il a perdu ses parents.",p="jeddi trebba 3end 5altou, 7it kan yatim. || Mon grand-père| a été élevé| chez| sa tante,| parce qu’| il était| orphelin.",s=6,d=['3eskri','twam'])
E(4,'transformation',"Même phrase, avec « nous »",'tferre9','personne',"« Nous » au passé : -na.",p="tferr9ou f lma7eTTa. || Ils se sont séparés| à| la gare.",r=["tferre9na f lma7eTTa. || Nous nous sommes séparés| à| la gare.","7na tferre9na f lma7eTTa. || Nous,| nous nous sommes séparés| à| la gare."])
E(4,'ordre',O,'3am-lboun','ordre',"Quand, qui, puis quoi.",p="f 3am_lboun l3a2ila tferr9at. || Pendant| l’année de la famine,| la famille| s’est dispersée.",o=[[2,3,0,1],[3,2,0,1],[0,1,3,2],[2,0,1,3]])
E(4,'association',A,'trebbit yatim 3am-lboun la9ab b1-37-llah-yre7mou','vocabulaire',"Les mots d’une enfance difficile.",a=[('trebbit','j’ai été élevé'),('yatim','orphelin'),('3am-lboun','année de la famine'),('la9ab','surnom'),('b1-37-llah-yre7mou','que Dieu ait son âme')])
E(4,'trou',"Compléter : un surnom",'la9ab','vocabulaire',"Le nom que l’état civil ne connaît pas.",p="jeddi kan 3endou la9ab: « jjmel ». || Mon grand-père|1,2 avait| un surnom :| « le chameau ».",s=3,d=['lwSiya','7fid'])
E(4,'conjugaison',"Conjuguer « nommer » au passé, avec « nous »",'semma/passe','personne',"« Nous » au passé : -ina.",v=('semma','passe','1p','affirmatif'),p="semmina weldna 3la jeddou. || Nous avons nommé| notre fils| comme| son grand-père.")
E(4,'saisie',W,'trebbit','vocabulaire',"trebbit, puis 3end.",e="On admire ton accent du Sud. Explique : « J’ai été élevé chez ma grand-mère. » (chez : 3end)",r=["trebbit 3end jeddati. || J’ai été élevé| chez| ma grand-mère.","ana trebbit 3end jeddati. || Moi,| j’ai été élevé| chez| ma grand-mère.","trebbit 3end jedda. || J’ai été élevé| chez| grand-mère."])
E(4,'saisie',W,'la9ab','vocabulaire',"3endou, puis la9ab.",e="Au souk, personne ne connaît « Monsieur Alaoui ». Demande plutôt : « Est-ce qu’il a un surnom ? »",r=["wach 3endou la9ab? || Est-ce qu’| il a| un surnom ?","wach 3endou chi la9ab? || Est-ce qu’| il a|2 un |3surnom ?","3endou la9ab? || Il a| un surnom ?","3endou chi la9ab? || Il a|1 un |2surnom ?"])
E(4,'replique',Q,'3am-lboun','vocabulaire',"Réagir à un souvenir grave.",x="Le vieil épicier garde un sac de farine sous son lit. Il t’explique qu’enfant, il a eu faim longtemps.",c=[("lmazouzi dima mfechchech. || Le petit dernier| est toujours| gâté.",False,"Ce n’est pas le moment."),("chejrat_l3a2ila kbira. || L’arbre généalogique| est grand.",False,"Son histoire à lui parle de pain, pas d’arbre."),("wach 39elti 3la 3am_lboun? || Est-ce que|1,2 tu te souviens de|3 l’année de la famine ?",True,"Oui. Assieds-toi : ce souvenir-là mérite du temps.")])
E(4,'saisie',R,'trebbit','personne',"trebba, au masculin, puis f warzazat.",e="Lalla Fetna te demande : « fin trebba jeddek? » Réponds : « Il a grandi à Ouarzazate. »",r=["trebba f warzazat. || Il a grandi| à| Ouarzazate.","jeddi trebba f warzazat. || Mon grand-père| a grandi| à| Ouarzazate.","houwa trebba f warzazat. || Lui,| il a grandi| à| Ouarzazate.","f warzazat. || À| Ouarzazate."])
u.lecon(4,"L’homme au milieu de la photo","raconter une enfance et une séparation.",(14,17),['trebbit yatim 3am-lboun','la9ab semma'],"Dans chaque phrase, qu’est-ce qui s’est passé en premier ?",'plus-que-parfait-p-4 plus-que-parfait-p-5 plus-que-parfait-p-9',
 ("« La famille s’était dispersée » se dit :",["l3a2ila kanet kattferre9","l3a2ila kanet tferr9at","l3a2ila ghadi ttferre9"],1,"kanet, puis le passé : tferr9at."),'plus-que-parfait',"Raconter l’histoire d’un grand-père.")
# 5
E(5,'qcm',C,'rda-lwalidin','vocabulaire',"7sen men : mieux que.",p="rDa_lwalidin 7sen men lflous. || La bénédiction des parents|1,2 vaut mieux que| l’argent.",c=["La bénédiction des parents vaut mieux que l’argent.","Les parents ont besoin d’argent.","Les parents aiment recevoir des cadeaux."],b=0)
E(5,'trou',"Compléter : de génération en génération",'men-jil-l-jil','vocabulaire',"jil : une génération.",p="had l9iSSa kaddouz men_jil_l_jil. || Cette| histoire| passe| de génération en génération.",s=3,d=['chejrat_l3a2ila','rDa_lwalidin'])
E(5,'transformation',"Reculer d’un cran : « j’avais oublié »",'n:plus-que-parfait','temps',"kount devant, et le verbe ne bouge pas.",p="nsit lwSiya. || J’ai oublié| la dernière volonté.",r=["kount nsit lwSiya. ||0,1 J’avais oublié| la dernière volonté.","ana kount nsit lwSiya. || Moi,|1,2 j’avais oublié| la dernière volonté."])
E(5,'ordre',O,'wsiya','ordre',"Quand ils ont trouvé, ils s’étaient déjà disputés.",p="melli l9aw lwSiya, kanou t5aSmou. || Quand| ils ont trouvé| le testament,|3,4 ils s’étaient déjà disputés.",o=[[3,4,0,1,2]])
E(5,'association',A,'men-jil-l-jil rda-lwalidin wsiya lli-5ella-ma-mat a2-36-dikra','vocabulaire',"Ce qui reste quand les gens sont partis.",a=[('men-jil-l-jil','de génération en génération'),('rda-lwalidin','bénédiction des parents'),('wsiya','dernière volonté'),('lli-5ella-ma-mat','qui laisse un enfant ne meurt pas'),('a2-36-dikra','souvenir')])
E(5,'trou',"Compléter : qui laisse un enfant ne meurt pas",'lli-5ella-ma-mat','vocabulaire',"Même nez, même rire, même mauvaise foi.",p="nta katchbeh{tu_ressembles_à} l jeddek. lli_5ella_ma_mat! || Tu| ressembles| à| ton grand-père.| Qui laisse un enfant ne meurt pas !",s=4,d=['men_jil_l_jil','llah_yr7emha'])
E(5,'conjugaison',"Conjuguer « se disperser » au passé négatif, avec « ils »",'tferre9/passe','negation',"ma, tferr9ou, puis -ch.",v=('tferre9','passe','3p','negatif'),p="l5out ma_tferr9ouch. || Les frères| ne se sont pas séparés.")
E(5,'saisie',W,'men-jil-l-jil','vocabulaire',"kaddouz : elle passe.",e="Tu tiens une vieille théière bosselée. Dis d’un ton solennel : « Cette histoire passe de génération en génération. » (elle passe : kaddouz)",r=["had l9iSSa kaddouz men_jil_l_jil. || Cette| histoire| passe| de génération en génération."])
E(5,'saisie',W,'wsiya','vocabulaire',"hadi, wSiya dyal, puis jeddi.",e="Tu as juré de ne jamais vendre le vieux chameau de la famille. Justifie-toi : « C’est une dernière volonté de mon grand-père. »",r=["hadi wSiya dyal jeddi. || C’est| une dernière volonté| de| mon grand-père.","hadi hiya wSiya dyal jeddi. ||0,1 C’est| une dernière volonté| de| mon grand-père.","hadi wSiyet jeddi.".replace("wSiyet jeddi","lwSiya dyal jeddi")+" || C’est| la dernière volonté| de| mon grand-père."])
E(5,'replique',Q,'lli-5ella-ma-mat','vocabulaire',"Dire une ressemblance avec tendresse.",x="Le petit Yassine éternue très fort, exactement comme son arrière-grand-père. Toute la table se tait, émue.",c=[("chkoun hreb? || Qui| s’est enfui ?",False,"Personne. Même le chat a reconnu l’éternuement."),("lli_5ella_ma_mat! || Qui laisse un enfant ne meurt pas !",True,"Oui. Et à tes souhaits au petit."),("lwert dyali! || L’héritage| est à moi !",False,"Personne ne te dispute cet éternuement.")])
E(5,'saisie',R,'lli-5ella-ma-mat','vocabulaire',"kanchbeh l, puis jeddi.",e="Lalla Fetna te demande : « l men katchbeh f l3a2ila? » Réponds : « Je ressemble à mon grand-père. »",r=["kanchbeh l jeddi. || Je ressemble| à| mon grand-père.","ana kanchbeh l jeddi. || Moi,| je ressemble| à| mon grand-père.","kanchbeh jeddi. || Je ressemble à| mon grand-père.","l jeddi. || À| mon grand-père.","jeddi. || Mon grand-père."])
u.lecon(5,"À côté du chameau","raconter l’histoire d’une famille, et ce qu’elle transmet.",(17,19),['men-jil-l-jil rda-lwalidin','wsiya lli-5ella-ma-mat'],"Qui est le plus âgé dans chaque phrase ?",'ecart-age-p-3 ecart-age-p-8 ecart-age-p-12',
 ("Un enfant ressemble beaucoup à son grand-père disparu. Tu dis :",["t5aSmou 3la lwert","f 3am lboun","lli 5ella ma mat"],2,"« Celui qui a laissé n’est pas mort » : il revit dans l’enfant."),'chaine-parente',"Raconter une histoire de famille à table.",True)
ec=u.ec
for r,t in [
(1599,"hadchi zwin bezzaf, lli dar 7fidek. || C’est|2 très |1beau,| ce qu’| a fait| ton petit-fils."),
(4158,"kidayrin 7fadek zwinin? || Comment vont| tes petits-enfants,| si beaux ?"),
(4163,"7fadi labas 3lihoum. || Mes petits-enfants|1,2 vont bien."),
(5737,"tta ana 3endi 7fad. ||0,1 Moi aussi,| j’ai| des petits-enfants."),
(5730,"ch7al f 3mer l2a7fad dyalek? ||0,1,2 Quel âge ont|4 tes |3petits-enfants ?"),
(9482,"houwa 2armal. || Il| est veuf."),
(9484,"houwa yatim. || Il| est orphelin."),
(11078,"3endi jouj 5out twam. || J’ai| deux| frères| jumeaux."),
(7694,"baba mat. || Mon père| est mort."),
(7678,"mat lbare7. || Il est mort| hier."),
(2199,"jedda tweffat l3am lli_fat. || Grand-mère| est décédée| l’année| dernière."),
(7073,"jedda mriDa. || Grand-mère| est malade."),
(7023,"ana twledt f agadir. || Moi,| je suis né| à| Agadir."),
(7759,"b7al had lyoum twledt. || Comme| ce| jour,| je suis né.".replace("|| Comme| ce| jour,| je suis né","||3 Je suis né|0 comme|1,2 aujourd’hui")),
(2423,"katchbehi l 5ti. || Tu ressembles| à| ma sœur."),
(8289,"3endi 5ouya w jouj 5watat. || J’ai| un frère| et| deux| sœurs."),
(6792,"5ouya SSghir kay9ra. ||1 Mon petit |0frère| étudie."),
(3844,"moura l7erb l3alamiya llewla. || Après| la guerre|3 première |2mondiale.".replace("| la guerre|3 première |2mondiale","|3 la première |1guerre |2mondiale")),
(2640,"ghadi_njerreb ntfekker mnin kount Sghir. || Je vais essayer de| me souvenir de| quand| j’étais| petit."),
(9225,"dewwez TToufoula dyalou f 2ifri9ya. || Il a passé|2 son |1enfance| en| Afrique."),
(7401,"ch7al men 3am w nta mzewwej? || Combien| d’| années|3,4 es-tu resté|5 marié ?".replace("|| Combien| d’| années|3,4 es-tu resté|5 marié","||0,1,2 Depuis combien d’années|3,4 es-tu|5 marié")),
(2197,"lwalid kan hna. || Mon père| était| ici."),
(9229,"3emmi msafer. || Mon oncle| est en voyage."),
(2173,"ch7al d nnas 3endek f 3a2iltek? || Combien| de| personnes| as-tu| dans| ta famille ?"),
(9688,"ba9i Sghir. || Il est encore| petit."),
(2491,"jit m3a ddar. || Je suis venu| avec| ma famille."),
(6608,"5aSSna nmchiw 3end nsibtek. || Nous devons| aller| chez| ta belle-mère."),
(9312,"tjawezti l7oudoud dyalek. || Tu as dépassé|2 tes |1limites."),
(9270,"chchta 5iT men ssma. ||0,1,2,3 Il pleut des cordes."),
(6265,"rah zwin b7al hakka, 5fif w Tayeb. || C’est| bon| comme| ça,| léger| et| bien cuit."),
(8847,"ma_3endich m3a lmakla l7arra. || Je n’aime pas trop|1,2 la nourriture| épicée."),
(10967,"hreb lih. ||0,1 Il a perdu la tête."),
(8821,"bach yserre7 l9wades. || Pour| déboucher| les tuyaux."),
(1588,"ma_kanDennch annahou mouchkil dyal l3mer, hadi mas2ala dyal l3e9liya. || Je ne pense pas| que ce soit| un problème| d’| âge,| c’est| une question| de| mentalité."),
(4256,"ana me7taja l rajel 7a9i9i lli ymken lih y3tani b chchrik dyalou. || Moi,| j’ai besoin| d’| un homme| vrai| qui|6,7 peut| prendre soin| de|11 sa |10partenaire."),
(3587,"ewa ya3ni ghadi ne7tajou nser9ou flous men lbanka. || Bon,| c’est-à-dire| que nous allons| avoir besoin de| voler| de l’argent| à| la banque."),
(4605,"l2aghlabiya dyal nnas l9dam ma_kay3erfouch ach lyoum, w ma_ghadich yla7Dou, w dakchi kima kan l7al. || La plupart| des| gens| âgés| ne savent pas|5,6 quel jour on est,|7 et|10,11,12,13,14 de toute façon|8 ils ne vont pas|9 le remarquer."),
(938,"ki daz nharek? ||0 Comment|1 s’est passée|2 ta journée ?"),
(279,"3lach kounna niya bezzaf? || Pourquoi| étions-nous|3 si |2naïfs ?"),
(2770,"tSabt b lmerD lfaranSi lli kayban melli kayb9aw rejlik ytmelmlou. || J’ai attrapé|1,2 la maladie| française,| celle qui| se voit| quand|8 tes jambes|7 n’arrêtent pas|9 de gigoter."),
]: ec(r,t)

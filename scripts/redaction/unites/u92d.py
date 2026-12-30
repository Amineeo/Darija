from u92c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'ba9i-3a9el','vocabulaire',"tlefna : nous nous sommes perdus.",p="ba9i_3a9el melli tlefna f fas? || Tu te souviens| quand| nous nous sommes perdus| à| Fès ?",c=["Tu sais comment aller à Fès ?","Tu te souviens quand nous nous sommes perdus à Fès ?","Tu as oublié ton sac à Fès ?"],b=1)
E(1,'trou',"Compléter : comme chez toi",'b7ala-f-darkoum','vocabulaire',"Il a déjà ouvert le frigo. L’hôtesse, elle, n’a encore rien dit.",p="dir rasek b7ala_f_darkoum. ||0,1 Fais|2 comme chez toi.",s=2,d=['men_9elbi','f_7yati'])
E(1,'transformation',"Même phrase, à une femme",'ba9i-3a9el','accord',"Les deux mots changent : ba9a, puis 3a9la.",p="ba9i_3a9el melli tlefna f fas? || Tu te souviens| quand| nous nous sommes perdus| à| Fès ?",r=["ba9a_3a9la melli tlefna f fas? || Tu te souviens| quand| nous nous sommes perdus| à| Fès ?"])
E(1,'ordre',O,'f-7yati','ordre',"C’est, la première fois, de ma vie.",p="hadi awwel_merra f_7yati! || C’est| la première fois| de ma vie !",o=[])
E(1,'association',A,'b7ala-f-darkoum lwe9t-kaytir ba9i-3a9el f-7yati','vocabulaire',"Deux vieux amis, une terrasse, et le café qui refroidit.",a=[('b7ala-f-darkoum','comme chez toi'),('lwe9t-kaytir','le temps file'),('ba9i-3a9el','tu te souviens ?'),('f-7yati','de ma vie'),('a2-36-dikra','souvenir')])
E(1,'trou',"Compléter : de ma vie",'f-7yati','vocabulaire',"Soixante ans, un maillot neuf, et la mer jusqu’aux chevilles.",p="hadi awwel_merra f_7yati! || C’est| la première fois| de ma vie !",s=2,d=['f_7yatek','b7ala_f_darkoum'])
E(1,'trou',"Compléter : le temps file",'lwe9t-kaytir','vocabulaire',"Le bébé d’hier te demande les clés de la voiture.",p="ah, lwe9t_kayTir! || Ah,| le temps file !",s=1,d=['kimma_kan_l7al','sa3a_sa3ida'])
E(1,'saisie',W,'b7ala-f-darkoum','vocabulaire',"dir rasek, puis b7ala f darkoum.",e="Ton invité est assis au bord du canapé, le manteau fermé, son verre à la main. Détends-le : « Fais comme chez toi. »",r=["dir rasek b7ala_f_darkoum. ||0,1 Fais|2 comme chez toi.","diri rasek b7ala_f_darkoum. ||0,1 Fais|2 comme chez toi."])
E(1,'saisie',W,'f-7yati','vocabulaire',"hadi, awwel merra, puis f 7yati.",e="Premier feu de cheminée. La pièce est pleine de fumée, les pompiers prennent un thé. Explique-toi : « C’est la première fois de ma vie ! »",r=["hadi awwel_merra f_7yati! || C’est| la première fois| de ma vie !","awwel_merra f_7yati! || C’est la première fois| de ma vie !"])
E(1,'replique',Q,'lwe9t-kaytir','vocabulaire',"Dire que le temps passe vite.",x="Vous deviez rester dix minutes. Les chaises sont sur les tables, et le serveur éteint les lampes une à une.",c=[("hadi awwel_merra f_7yati! || C’est| la première fois| de ma vie !",False,"Le serveur en doute. Tu étais là hier."),("dir rasek b7ala_f_darkoum. ||0,1 Fais|2 comme chez toi.",False,"C’est lui qui travaille ici. Il aimerait rentrer chez lui, justement."),("ah, lwe9t_kayTir! || Ah,| le temps file !",True,"Oui. Il garde la dernière lampe allumée, le temps d’un manteau.")])
E(1,'saisie',R,'tfekker','personne',"iyeh, tfekkert, puis smiytou.",e="Tu croises quelqu’un, tu souris, vous parlez dix minutes. Ton amie murmure ensuite : « wach tfekkerti smiytou? » Victoire : « Oui, je me suis souvenu de son nom. »",r=["iyeh, tfekkert smiytou. || Oui,| je me suis souvenu de| son nom.","ayeh, tfekkert smiytou. || Oui,| je me suis souvenu de| son nom."])
u.lecon(1,"Tu te souviens ?","évoquer un souvenir partagé.",(0,4),['b7ala-f-darkoum lwe9t-kaytir','ba9i-3a9el f-7yati','tfekker'],"Laquelle évoque un souvenir, laquelle une première fois, laquelle le temps qui passe ?",'mesurer-chemin-p-5 mesurer-chemin-p-8 mesurer-chemin-p-10',
 ("À une amie, « tu te souviens ? » se dit :",["ba9i 3a9el?","ba9a 3a9la?","ba9yin 3a9lin?"],1,"Au féminin : ba9a, puis 3a9la."),'mesurer-chemin',"Fêter une première fois, et retrouver un nom.")
# 2
E(2,'qcm',C,'kimma-kan-l7al','vocabulaire',"Une façon de clore un détour.",p="kimma_kan_l7al, lmakla wajda! || De toute façon,| le repas| est prêt !",c=["Comment va le repas ?","Le repas était meilleur hier.","De toute façon, le repas est prêt !"],b=2)
E(2,'trou',"Compléter : tu me fais penser",'fekkertini','vocabulaire',"Un mot, et la mémoire démarre comme une vieille moto.",p="fekkertini, 5aSSni n3eyyeT l mama! || Tu me fais penser,|1,2,3,4 il faut que j’appelle maman !",s=0,d=['ferre7tini','kimma_kan_l7al'])
E(2,'conjugaison',"Conjuguer « se souvenir » au passé, avec « nous »",'tfekker/passe','personne',"« Nous » au passé : -na.",v=('tfekker','passe','1p','affirmatif'),p="tfekkerna l7efla, w De7kna. || Nous nous sommes souvenus de| la fête,| et| nous avons ri.")
E(2,'ordre',O,'lmawadi3','ordre',"Nous avons parlé, de, beaucoup, de, sujets.",p="hDerna f bezzaf dyal lmawaDi3. || Nous avons parlé| de|2,3 beaucoup de| sujets.",o=[])
E(2,'association',A,'fekkertini kimma-kan-l7al lmawadi3 ba9i-3a9el lwe9t-kaytir','vocabulaire',"Comment une soirée saute de la météo aux chameaux.",a=[('fekkertini','tu me fais penser'),('kimma-kan-l7al','quoi qu’il en soit'),('lmawadi3','les sujets'),('ba9i-3a9el','tu te souviens ?'),('lwe9t-kaytir','le temps file')])
E(2,'trou',"Compléter : les sujets",'lmawadi3','vocabulaire',"Le coiffeur a tout abordé : le foot, le blé, ton oreille gauche.",p="hDerna f bezzaf dyal lmawaDi3. || Nous avons parlé| de|2,3 beaucoup de| sujets.",s=4,d=['ghelTati','liyam'])
E(2,'transformation',"Même phrase, avec « je »",'n:changer-sujet','personne',"« Je » : sans -ou à la fin.",p="kimma_kan_l7al, ghadi nrej3ou{revenir,_avec_«_nous_»#verbe@a2-18-rje3}. || Quoi qu’il en soit,|1,2 nous reviendrons.",r=["kimma_kan_l7al, ghadi nerje3. || Quoi qu’il en soit,|1,2 je reviendrai."])
E(2,'saisie',W,'n:changer-sujet','vocabulaire',"nbedlou, lmawDou3, puis 3afak.",e="Il raconte son opération du genou. Le plat arrive : c’est un jarret. Supplie-le : « Changeons de sujet, s’il te plaît. »",r=["nbedlou lmawDou3, 3afak. || Changeons| de sujet,| s’il te plaît.","3afak, nbedlou lmawDou3. || S’il te plaît,| changeons| de sujet."])
E(2,'saisie',W,'kimma-kan-l7al','vocabulaire',"kimma kan l7al, puis ghadi nerje3.",e="Le train part, tu cries par la fenêtre, le vent mange la moitié des mots. Garde les meilleurs : « Quoi qu’il en soit, je reviendrai. »",r=["kimma_kan_l7al, ghadi nerje3. || Quoi qu’il en soit,|1,2 je reviendrai.","kimma_kan_l7al, ghanrje3. || Quoi qu’il en soit,| je reviendrai.","3la_koul_7al, ghadi nerje3. || De toute façon,|1,2 je reviendrai."])
E(2,'replique',Q,'fekkertini','vocabulaire',"Rebondir sur un mot de l’autre.",x="Ton voisin de bus parle de l’eau trop chère. Et toi, d’un coup, tu revois ton robinet, ce matin. Il coulait.",c=[("fekkertini! 5aSSni nerje3 l ddar! || Tu me fais penser !|1,2 Il faut que je rentre|3 à|4 la maison !",True,"Oui. Tu descends en marche, ou presque. Ta baignoire a de l’ambition."),("sa3a_sa3ida! || Quel plaisir !",False,"Il te serre la main. L’eau coule toujours."),("hDerna f bezzaf dyal lmawaDi3. || Nous avons parlé| de|2,3 beaucoup de| sujets.",False,"D’un seul, en fait. L’eau. L’eau !")])
E(2,'saisie',R,'n:changer-sujet','vocabulaire',"fekkertini, puis f wa7ed nnhar, f kaza.",e="Une amie te raconte son taxi en panne sous la pluie, la valise ouverte. Tu as mieux, et plus mouillé. Enchaîne : « Tu me rappelles un jour à Casablanca. »",r=["fekkertini f wa7ed nnhar f kaza. ||0,1 Tu me rappelles|2 un jour|3 à|4 Casablanca.".replace("||0,1 Tu me rappelles|2 un jour|3 à|4 Casablanca.","||0,1 Tu me rappelles|2,3 un jour|4 à|5 Casablanca."),"katfekkerni{tu_me_rappelles#verbe@b1-37-kayfekkerni} f wa7ed nnhar f kaza. ||0,1 Tu me rappelles|2,3 un jour|4 à|5 Casablanca."])
u.lecon(2,"Du coq à l’âne","passer d’un sujet à l’autre sans perdre le fil.",(5,8),['fekkertini kimma-kan-l7al','lmawadi3'],"Laquelle rebondit, laquelle change tout, laquelle revient ?",'changer-sujet-p-1 changer-sujet-p-4 changer-sujet-p-5',
 ("« Tu me fais penser… » se dit :",["fekkertini…","fekkertek…","tfekkert…"],0,"Au passé, avec -ni : « à moi »."),'changer-sujet',"Sauver une baignoire, puis raconter mieux.")
# 3
E(3,'qcm',C,'n:mesurer-chemin','negation',"ma kount… walou : je ne… rien.",p="f lbdaya, ma_kount kanfhem walou. || Au| début,|2,3 je ne comprenais| rien.",c=["Au début, je ne comprenais rien.","À la fin, je n’ai rien compris.","Au début, personne ne me comprenait."],b=0)
E(3,'trou',"Compléter : je peux parler",'kan9der-nhder','vocabulaire',"Il commande, il plaisante, il négocie. Le vendeur demande de quel quartier il vient.",p="daba kan9der_nhDer m3a nnas. || Maintenant,| je peux parler| avec| les gens.",s=1,d=['ma_kount_kan9der_nhDer','ba9i_3a9el'])
E(3,'conjugaison',"Conjuguer « se souvenir » au passé, avec « je »",'tfekker/passe','personne',"« Je » au passé : -t.",v=('tfekker','passe','1s','affirmatif'),p="tfekkert nhar jit l lmeghrib. || Je me souviens du| jour| où je suis venu| au| Maroc.")
E(3,'ordre',O,'n:mesurer-chemin','ordre',"J’ai appris, petit à petit.",p="t3ellemt chwiya_bchwiya, m3a nnas. || J’ai appris| petit à petit,| avec| les gens.",o=[[0,2,3,1],[2,3,0,1]])
E(3,'association',A,'kan9der-nhder lmawadi3 f-7yati kimma-kan-l7al ba9i-3a9el','vocabulaire',"Ce que l’on se dit après un an de leçons.",a=[('kan9der-nhder','je peux parler'),('lmawadi3','les sujets'),('f-7yati','de ma vie'),('kimma-kan-l7al','quoi qu’il en soit'),('ba9i-3a9el','tu te souviens ?')])
E(3,'trou',"Compléter : mes erreurs",'n:mesurer-chemin','accord',"« Mes » : -i à la fin.",p="daba, kanD7ek 3la ghelTati! || Maintenant,| je ris| de| mes erreurs !",s=3,d=['ghelTat','lmawaDi3'])
E(3,'transformation',"Même phrase, au passé",'kan9der-nhder','temps',"Au passé, avec la négation : ma kount, puis kan9der nhDer.",p="ma_kan9derch nhDer. || Je ne peux pas| parler.",r=["ma_kount_kan9der_nhDer. || Je ne pouvais pas parler.","ma_kountch kan9der nhDer. || Je ne|1 pouvais|0 pas|2 parler."])
E(3,'saisie',W,'n:mesurer-chemin','negation',"mazal kanghleT, walakin, puis ma kan5afch.",e="On te félicite pour ton darija. Tu viens de souhaiter bon anniversaire à une veuve. Reste digne : « Je me trompe encore, mais je n’ai pas peur. »",r=["mazal kanghleT, walakin ma_kan5afch. ||0,1 Je me trompe encore,|2 mais| je n’ai pas peur.","ba9i kanghleT, walakin ma_kan5afch. ||0,1 Je me trompe encore,|2 mais| je n’ai pas peur."])
E(3,'saisie',W,'kan9der-nhder','vocabulaire',"daba, kan9der nhDer, puis m3a nnas.",e="Tu relis ta première page de cahier : trois mots, deux fautes. Referme-le, et dis simplement : « Maintenant, je peux parler avec les gens. »",r=["daba kan9der_nhDer m3a nnas. || Maintenant,| je peux parler| avec| les gens.","daba n9der nhDer m3a nnas. || Maintenant,| je peux| parler| avec| les gens."])
E(3,'replique',Q,'n:mesurer-chemin','vocabulaire',"Expliquer comment tu as appris.",x="Au marché, la vendeuse arrête de peser. « fin t3ellemti ddarija? » Derrière toi, la file se penche pour entendre.",c=[("ma_kount_kan9der_nhDer m3a 7tta_wa7ed. || Je ne pouvais parler| avec| personne.",False,"Triste début. La file attend la suite."),("chwiya_bchwiya, m3a nnas. || Petit à petit,| avec| les gens.",True,"Oui. Elle ajoute deux pommes, pour le professeur : toute la file."),("nbedlou lmawDou3, 3afak. || Changeons| de sujet,| s’il te plaît.",False,"D’accord, dit-elle : quatre-vingts dirhams.")])
E(3,'saisie',R,'n:mesurer-chemin','temps',"f lbdaya kanet S3iba, puis daba sahla.",e="Un débutant te regarde commander, l’air écrasé. « ddarija sahla? » Rassure-le sans mentir : « Au début, c’était difficile, maintenant, c’est facile. »",r=["f lbdaya kanet S3iba, daba sahla. || Au| début,|2,3 c’était difficile,|4 maintenant,|5 c’est facile.","f lbdaya kan S3ib, daba sahel. || Au| début,|2,3 c’était difficile,|4 maintenant,|5 c’est facile.","lla, f lbdaya kanet S3iba, daba sahla. || Non,| au| début,|3,4 c’était difficile,|5 maintenant,|6 c’est facile."])
u.lecon(3,"Le chemin parcouru","comparer mes débuts et aujourd’hui.",(9,13),['kan9der-nhder'],"Laquelle parle d’avant, lesquelles d’aujourd’hui ?",'mesurer-chemin-p-1 mesurer-chemin-p-2 mesurer-chemin-p-3',
 ("« Je ne pouvais pas parler » se dit :",["ma kan9derch nhDer","ma ghadich n9der nhDer","ma kount kan9der nhDer"],2,"Le décor passé : ma kount, puis kan-."),'mesurer-chemin',"Répondre au marché, puis rassurer un débutant.")
# 4
E(4,'qcm',C,'tmetta3','vocabulaire',"tmetta3 b : profiter de.",p="tmetta3 b 7yatek! || Profite| de| ta vie !",c=["Raconte ta vie !","Profite de ta vie !","Change de vie !"],b=1)
E(4,'trou',"Compléter : de tout cœur",'men-9elbi','vocabulaire',"Elle a retrouvé ton portefeuille, ton chat, et ta patience.",p="choukran, men_9elbi! || Merci,| de tout cœur !",s=1,d=['f_7yati','lwe9t_kayTir'])
E(4,'conjugaison',"Conjuguer « faire plaisir » au passé, avec « nous »",'ferre7/passe','personne',"« Nous » au passé : -na.",v=('ferre7','passe','1p','affirmatif'),p="ferre7na jjiran b l7elwa. || Nous avons fait plaisir| aux voisins| avec| des gâteaux.")
E(4,'ordre',O,'sada9a','ordre',"L’amitié, est importante, dans, la vie.",p="SSada9a mouhimma f l7ayat. || L’amitié| est importante| dans| la vie.",o=[])
E(4,'association',A,'sa3a-sa3ida men-9elbi tmetta3 sada9a 7edd-sa3id','vocabulaire',"Les mots d’une carte postale, avec une tache de café.",a=[('sa3a-sa3ida','quel plaisir'),('men-9elbi','de tout cœur'),('tmetta3','profite'),('sada9a','amitié'),('7edd-sa3id','bonne chance')])
E(4,'trou',"Compléter : bonne chance",'7edd-sa3id','vocabulaire',"Il a mis une cravate, puis une autre cravate. L’entretien est à dix heures.",p="7eDD_sa3id f l5edma! || Bonne chance|1 au|2 travail !",s=0,d=['sa3a_sa3ida','b7ala_f_darkoum'])
E(4,'transformation',"Même phrase, à une femme",'tmetta3','accord',"À une femme : -i à la fin.",p="tmetta3 b 7yatek! || Profite| de| ta vie !",r=["tmett3i b 7yatek! || Profite| de| ta vie !"])
E(4,'saisie',W,'sa3a-sa3ida','vocabulaire',"sa3a sa3ida, melli, puis cheftek.",e="Dix ans après, au coin d’une rue, la même écharpe et le même rire. Ouvre les bras : « Quel plaisir de te voir ! »",r=["sa3a_sa3ida melli cheftek! || Quel plaisir| de| te voir !","sa3a_sa3ida! || Quel plaisir !"])
E(4,'saisie',W,'men-9elbi','vocabulaire',"choukran, puis men 9elbi.",e="Toute la rue a poussé ta voiture jusqu’au garage, en montée. Personne ne sent plus ses bras. Dis-leur : « Merci, de tout cœur ! »",r=["choukran, men_9elbi! || Merci,| de tout cœur !","choukran likoum, men_9elbi! || Merci|1 à vous,|2 de tout cœur !","choukran bezzaf, men_9elbi! || Merci|1 beaucoup,|2 de tout cœur !"])
E(4,'replique',Q,'7edd-sa3id','vocabulaire',"Encourager quelqu’un avant une épreuve.",x="Ta cousine passe son permis pour la cinquième fois. L’examinateur attache déjà sa ceinture, puis la vérifie.",c=[("sa3a_sa3ida melli cheftek! || Quel plaisir| de| te voir !",False,"L’examinateur ne partage pas ce plaisir."),("SSada9a mouhimma f l7ayat. || L’amitié| est importante| dans| la vie.",False,"Oui, mais là, c’est le frein qui est important."),("7eDD_sa3id! || Bonne chance !",True,"Oui. Elle l’a, cette fois. L’examinateur embrasse le trottoir.")])
E(4,'saisie',R,'ferre7','accord',"iyeh, ferre7tini, puis bezzaf.",e="Ton neveu a peint ton portrait. Tu as trois yeux et un chapeau. Il demande : « 3ejbek? » Réponds : « Oui, tu m’as fait très plaisir. »",r=["iyeh, ferre7tini bezzaf. || Oui,| tu m’as fait|2 très|1 plaisir.","ayeh, ferre7tini bezzaf. || Oui,| tu m’as fait|2 très|1 plaisir.","iyeh, ferre7tini bezzaf, choukran! || Oui,| tu m’as fait|2 très|1 plaisir,|3 merci !"])
u.lecon(4,"De tout cœur","dire mon amitié et mes vœux.",(14,17),['sa3a-sa3ida men-9elbi','tmetta3 sada9a 7edd-sa3id','ferre7'],"Laquelle remercie, laquelle souhaite, laquelle accueille ?",'se-quitter-p-1 se-quitter-p-4 se-quitter-p-5',
 ("« Profite de ta vie » se dit :",["tmetta3 b 7yatek","tmetta3 7yatek","tmetta3 f 7yati"],0,"Devant un nom, tmetta3 demande b."),'se-quitter',"Souhaiter bonne chance, puis aimer un portrait.")
# 5
E(5,'qcm',C,'ma-tterddedch','vocabulaire',"Un encouragement, avec ma… ch.",p="ma_tterddedch, hDer! || N’hésite pas,| parle !",c=["Ne crie pas, parle !","Tais-toi, écoute !","N’hésite pas, parle !"],b=2)
E(5,'trou',"Compléter : très bientôt",'f-l9arib-l3ajil','vocabulaire',"Le message a trois cœurs, deux fautes, et une promesse.",p="nchallah trje3 f_l9arib_l3ajil. || J’espère que| tu reviendras| très bientôt.",s=2,d=['chwiya_bchwiya','f_7yatek'])
E(5,'transformation',"Même phrase, à plusieurs personnes",'ma-tterddedch','accord',"À plusieurs : -ou avant ch, et ajiw.",p="ma_tterddedch, aji m3ana! || N’hésite pas,| viens| avec nous !",r=["ma_tterdddouch, ajiw m3ana! || N’hésitez pas,| venez| avec nous !"])
E(5,'ordre',O,'n:se-quitter','ordre',"Si, tu viens, en, France, viens me voir.",p="ila jiti l fransa, aji_zourni. || Si| tu viens| en| France,| viens me voir.",o=[[4,0,1,2,3]])
E(5,'association',A,'aji-zourni ma-tterddedch f-l9arib-l3ajil 7edd-sa3id lwe9t-kaytir','vocabulaire',"Sur le quai, il reste une minute et cinq choses à dire.",a=[('aji-zourni','viens me voir'),('ma-tterddedch','n’hésite pas'),('f-l9arib-l3ajil','très bientôt'),('7edd-sa3id','bonne chance'),('lwe9t-kaytir','le temps file')])
E(5,'trou',"Compléter : viens me voir",'aji-zourni','accord',"« Me » : -ni à la fin.",p="aji_zourni merra_5ra! || Viens me voir| une autre fois !",s=0,d=['aji_zourna','ajiw_zourouni'])
E(5,'trou',"Compléter : ne nous oublie pas",'n:se-quitter','accord',"« Nous » : -na, avant ch.",p="ma_tensanach! || Ne nous oublie pas !",s=0,d=['ma_tensawnich','ma_tensach'])
E(5,'saisie',W,'aji-zourni','vocabulaire',"ila jiti, l fransa, puis aji zourni.",e="Le taxi klaxonne, Hammou ne lâche pas ta main. Donne-lui ton adresse, et une raison : « Si tu viens en France, viens me voir. »",r=["ila jiti l fransa, aji_zourni. || Si| tu viens| en| France,| viens me voir.","ila jiti l fransa, aji_w_zourni. || Si| tu viens| en| France,| viens me voir.","aji_w_zourni ila jiti l fransa. || Viens me voir| si| tu viens| en| France.","aji_zourni ila jiti l fransa. || Viens me voir| si| tu viens| en| France."])
E(5,'saisie',W,'f-l9arib-l3ajil','vocabulaire',"nchallah, trej3i, puis f l9arib l3ajil.",e="Ton amie ferme sa valise, assise dessus. Elle rit, toi un peu moins. Écris-lui un mot à glisser dans la poche : « J’espère que tu reviendras très bientôt. »",r=["nchallah trej3i f_l9arib_l3ajil. || J’espère que| tu reviendras| très bientôt.","nchallah trje3 f_l9arib_l3ajil. || J’espère que| tu reviendras| très bientôt."])
E(5,'replique',Q,'ma-tterddedch','vocabulaire',"Encourager un débutant.",x="Il a préparé sa phrase tout l’après-midi. Devant le serveur, sa bouche s’ouvre, puis se referme, comme celle d’un poisson.",c=[("ma_tterddedch, hDer! || N’hésite pas,| parle !",True,"Oui. Il commande un café. Il en reçoit deux. C’est un triomphe."),("nchallah trje3 f_l9arib_l3ajil. || J’espère que| tu reviendras| très bientôt.",False,"Il croit que c’est fini, et prend son manteau."),("lwe9t_kayTir! || Le temps file !",False,"Merci, il transpirait déjà.")])
E(5,'saisie',R,'n:se-quitter','vocabulaire',"wa5a, nchallah, ghadi nerje3, puis f l9arib l3ajil.",e="Dernière page. L’Hajja te tient par les deux joues : « ma tensanach! » Promets-lui : « D’accord, si Dieu veut, je reviendrai très bientôt. »",r=["wa5a, nchallah ghadi nerje3 f_l9arib_l3ajil. || D’accord,| si Dieu veut,|2,3 je reviendrai|4 très bientôt.","wa5a, nchallah ghanrje3 f_l9arib_l3ajil. || D’accord,| si Dieu veut,| je reviendrai| très bientôt.","nchallah ghadi nerje3 f_l9arib_l3ajil. || Si Dieu veut,|1,2 je reviendrai|3 très bientôt."])
u.lecon(5,"À bientôt, ici ou là-bas","quitter mes amis sans fermer la porte.",(18,20),['ma-tterddedch aji-zourni','f-l9arib-l3ajil'],"Laquelle invite, laquelle espère, laquelle demande une promesse ?",'se-quitter-p-2 se-quitter-p-3 se-quitter-p-7',
 ("À plusieurs amis, « venez me voir » se dit :",["aji zourni","aji zourna","ajiw zourouni"],2,"Les deux verbes passent au pluriel."),'se-quitter',"Lancer un débutant, puis promettre de revenir.")
u.defs('''
chefnak ; شفناك ; verbe ; a1-02-chaf ; chefna.شفنا.r+k.ك.o ; nous t’avons vu
kanstemte3 ; كنستمتع ; verbe ; - ; - ; je profite (de, avec b)
katferr7ek ; كتفرّحك ; verbe ; b2-92-ferre7 ; - ; elle te fait plaisir
l2anglais ; الإنجليزية ; nom ; - ; - ; l’anglais
lkou5 ; الكوخ ; nom ; - ; - ; la cabane
zourni ; زورني ; verbe ; a2-32-zar ; zour.زور.r+ni.ني.o ; rends-moi visite
ma_tkounch ; ما تكونش ; verbe ; - ; - ; que tu ne sois pas
3reDti ; عرضتي ; verbe ; a2-25-3red ; - ; tu as invité
rachid ; رشيد ; nom ; - ; - ; Rachid
wa_yamat ; ويامات ; expression ; - ; - ; c’était le bon temps
lma3icha ; المعيشة ; nom ; - ; - ; la vie, la façon de vivre
Taret ; طارت ; verbe ; - ; - ; elle s’est envolée
De3na ; ضعنا ; verbe ; - ; - ; nous nous sommes perdus
SSfer ; السفر ; nom ; - ; - ; le voyage
aTwel ; أطول ; adjectif ; - ; - ; la plus longue
dewwezTiha ; دوّزتيها ; verbe ; - ; - ; tu l’as vécue
kanl3eb ; كنلعب ; verbe ; a1-15-l3eb ; - ; je joue
llou3ba ; اللعبة ; nom ; - ; - ; le jeu
annak ; أنّك ; connecteur ; - ; - ; que tu
rahoum ; راهم ; expression ; - ; - ; ce sont
mawaDi3 ; المواضيع ; nom ; lmawadi3 ; - ; les sujets
kaTTeyyebch ; كتطيّبش ; verbe ; - ; - ; tu ne cuisines pas
''')
ec=u.ec
for r,t in [
(10844,"kimma_kan_l7al. || Quoi qu’il en soit."),
(4343,"kimma_kan_l7al, chef dyalek kan dima mezyan m3ak. || De toute façon,|2 ton|1 chef|3 a|4 toujours|3 été|5 correct|6 avec toi."),
(1830,"fekkertini, kantmenna ma_tkounch 3reDti 3la rachid. || Tu me fais penser,| j’espère| que tu|3,4 n’as pas invité|5 Rachid."),
(3528,"sa3a_sa3ida melli chefnak. || Quel plaisir| de| te voir."),
(12232,"ba9i_3a9el melli De3na f SSfer? wa_yamat! || Tu te souviens| quand| nous nous sommes perdus|3 pendant|4 le voyage ?|5 C’était le bon temps !"),
(12447,"ah, rah lwe9t_kayTir! 3endek chi blan dyal SSfer? || Ah,|1,2 le temps file !|3 As-tu|4,5 un projet|6 de|7 voyage ?"),
(4072,"3afak, dir rasek b7ala_f_darkoum. || S’il te plaît,|1,2 fais|3 comme chez toi."),
(4264,"tmetta3 b l7ayat. || Profite| de| la vie."),
(4508,"nchallah trje3 merra_5ra f_l9arib_l3ajil. || J’espère que| tu reviendras| encore une fois| très bientôt."),
(4205,"7eDD_sa3id! w aji w zourni merra_5ra. || Bonne chance !| Et|2,3,4 viens me voir|5 une autre fois."),
(12349,"3awed liya 3la aTwel Sada9a dewwezTiha. ||0,1,2 Raconte-moi|3 la plus longue|4 amitié|5 que tu as vécue."),
(659,"lla, hadi awwel_merra f_7yati kanl3eb had llou3ba! || Non,| c’est| la première fois| de ma vie| que je joue à| ce| jeu !"),
(4874,"ma_tterddedch annak trje3. || N’hésite pas| à| revenir."),
(9938,"kan9der_nhDer. || Je peux parler."),
(12488,"rahoum Tari9a zwina bach tt3ellem f bezzaf dyal lmawaDi3. || C’est|2 une belle|1 façon|3 de|4,5 découvrir|6,7 beaucoup de|8 sujets."),
(6090,"wach tfekkerti tjib l5ariTa? || Est-ce que| tu t’es souvenu d’| apporter| la carte ?"),
(8333,"ferre7ni lyouma. || Il m’a fait plaisir| aujourd’hui."),
(12360,"chnou hiya l7aja lli dima katferr7ek{elle_te_fait_plaisir#verbe@b2-92-ferre7}? || Quelle| est| la chose| qui|5 te fait|4 toujours|5 plaisir ?"),
(839,"kanstemte3 b lma3icha hna. || Je profite| de| la vie| ici."),
(5629,"kan39el melli kounna 9eddam lkou5. || Je me souviens| quand| nous étions| devant| la cabane."),
(3722,"fin t3ellemti ddir hadchi? || Où| as-tu appris à| faire| ça ?"),
(2220,"fin t3ellemti l2anglais? || Où| as-tu appris| l’anglais ?"),
(1121,"ma_kanhDerch mezyan. || Je ne parle pas| bien."),
(9344,"thella_f_rasek. || Prends soin de toi."),
(4503,"kantmenna n9der nrje3 9rib. || J’espère| pouvoir| revenir| bientôt."),
(3029,"walakin kan zwin annani nchoufek! || Mais| c’était| un plaisir| de| te voir !"),
]: ec(r,t)

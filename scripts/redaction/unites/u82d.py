from u82c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'msaweb','vocabulaire',"mSaweb men : fait en ; l5cheb : le bois.",p="lbirou mSaweb men l5cheb. || Le bureau| est fait| en| bois.",c=["Le bureau est derrière la forêt.","Il faut réparer le bureau.","Le bureau est fait en bois."],b=2)
E(1,'trou',"Compléter : la laine",'souf','vocabulaire',"Le mouton la prête une fois par an.",p="jellaba dyal SSouf dafya. || Une djellaba| en| laine| est chaude.",s=2,d=['nn7as','TTin'])
E(1,'transformation',"Même phrase, pour un tapis en laine",'n:fait-en','accord',"zerbiya est féminin : mSawba.",p="had lkoursi mSaweb men l5cheb. || Cette| chaise| est faite| en| bois.",r=["had zzerbiya mSawba men SSouf. || Ce| tapis| est fait| en| laine."])
E(1,'ordre',O,'n:fait-en','ordre',"La question d’abord, la chose à la fin.",p="mnach mSawba had zzerbiya? || En quoi| est fait| ce| tapis ?",o=[[2,3,0,1]])
E(1,'association',A,'souf tin n7as msaweb a2-19-5cheb','vocabulaire',"Dans le magasin de matières premières.",a=[('souf','laine'),('tin','argile'),('n7as','cuivre'),('msaweb','fabriqué'),('a2-19-5cheb','bois')])
E(1,'trou',"Compléter : la terre, l’argile",'tin','vocabulaire',"Des châteaux entiers, avec un peu d’eau et beaucoup de patience.",p="l9eSba mebniya b TTin. || La casbah| est construite| en| terre.",s=3,d=['SSouf','nn7as'])
E(1,'trou',"Compléter : le cuivre",'n7as','vocabulaire',"Il brille le premier jour. Ensuite, il faut frotter.",p="siniya dyal nn7as t9ila. || Un plateau| en| cuivre| est lourd.",s=2,d=['TTin','SSouf'])
E(1,'saisie',W,'n:fait-en','vocabulaire',"mnach, mSawba, had, puis zzerbiya.",e="Tes pieds nus sur ce tapis n’ont plus envie de partir. Demande : « En quoi est fait ce tapis ? » (en quoi : mnach)",r=["mnach mSawba had zzerbiya? || En quoi| est fait| ce| tapis ?","had zzerbiya mnach mSawba? || Ce| tapis,| en quoi| est-il fait ?","mnach mSnou3a had zzerbiya? || En quoi| est fabriqué| ce| tapis ?"])
E(1,'saisie',W,'nsej','personne',"« Tu », à une femme : kat- au début, -i à la fin.",e="Lalla Yamna a encore de la laine sur les épaules, et il est minuit. Demande-lui : « Est-ce que tu tisses la nuit ? » (la nuit : f llil)",r=["wach katnesji f llil? || Est-ce que| tu tisses| la| nuit ?","katnesji f llil? || Tu tisses| la| nuit ?"])
E(1,'replique',Q,'n7as','vocabulaire',"Répondre à une question sur la matière.",x="Un client soulève ton plateau avec une grimace : « mnach mSawba had siniya? »",c=[("men nn7as, dakchi_3lach t9ila. || En| cuivre,| c’est pour ça qu’| il est lourd.",True,"Oui. Il le repose avec respect, et avec les deux mains."),("mSawba b_liddin. || Il est fait| à la main.",False,"C’est vrai, mais il demande la matière."),("jellaba dyal SSouf dafya. || Une djellaba| en| laine| est chaude.",False,"Un plateau ne se porte pas. Enfin, si, mais pas comme ça.")])
E(1,'saisie',R,'souf','vocabulaire',"men, puis SSouf.",e="Ta voisine tâte ta djellaba : « mnach mSawba? » Réponds : « Elle est faite en laine. »",r=["mSawba men SSouf. || Elle est faite| en| laine.","men SSouf. || En| laine.","hadi mSawba men SSouf. || Celle-ci| est faite| en| laine."])
u.lecon(1,"Les mains dans les poches","demander et dire en quoi une chose est faite.",(0,3),['msaweb souf nsej','tin n7as'],"Quel petit mot relie « fait » et la matière ?",'fait-en-p-1 fait-en-p-3 fait-en-p-5',
 ("« Ce tapis est fait en laine » se dit :",["had zzerbiya mSaweb men SSouf","had zzerbiya mSawba men SSouf","had zzerbiya mSawba f SSouf"],1,"zzerbiya est féminin : mSawba. Et la matière vient après men."),'fait-en',"Dire en quoi sont faites trois choses autour de toi.")
# 2
E(2,'qcm',C,'met3ellem','vocabulaire',"kayt3ellem : apprend ; lm3ellem : le maître.",p="lmet3ellem kayt3ellem men lm3ellem. || L’apprenti| apprend| du| maître.",c=["L’apprenti apprend auprès du maître.","Le maître cherche un apprenti.","L’apprenti est devenu maître."],b=0)
E(2,'trou',"Compléter : les ciseaux",'m9ess','vocabulaire',"Toujours rangés à leur place. C’est-à-dire jamais là.",p="3Tini lm9eSS 3afak. || Donne-moi| les ciseaux,| s’il te plaît.",s=1,d=['lmet3ellem','TTin'])
E(2,'conjugaison',"Conjuguer « tisser » au futur, avec « je »",'nsej/futur','temps',"ghadi, puis n- devant le verbe.",v=('nsej','futur','1s','affirmatif'),p="ghadi nnsej wa7ed zzerbiya Sghira. ||0,1 Je vais tisser|2 un|4 petit|3 tapis.")
E(2,'ordre',O,'n:montrer-comment','ordre',"Montre-moi, puis comment, puis le geste.",p="werrini kifach katnsej. || Montre-moi| comment| tu tisses.",o=[])
E(2,'association',A,'met3ellem moubtadi2 m9ess madi b1-48-m3ellem','vocabulaire',"Premier jour à l’atelier. Doigts : encore dix.",a=[('met3ellem','apprenti'),('moubtadi2','débutant'),('m9ess','ciseaux'),('madi','tranchant'),('b1-48-m3ellem','maître artisan')])
E(2,'trou',"Compléter : débutant",'moubtadi2','vocabulaire',"Un état provisoire, si l’on insiste.",p="ana moubtadi2, Sber{sois_patient} m3aya! || Je| suis débutant,| sois patient| avec moi !",s=1,d=['maDi','mSaweb'])
E(2,'trou',"Compléter : tranchant",'madi','vocabulaire',"Se dit du couteau, avant. Pas après.",p="redd_lbal, had lmous maDi! || Attention,| ce| couteau| est tranchant !",s=3,d=['moubtadi2','mSaweb'])
E(2,'saisie',W,'n:montrer-comment','vocabulaire',"werrini, kifach, puis katnsej.",e="Ses mains vont si vite que tu ne vois que du vent. Demande à l’artisan : « Montre-moi comment tu tisses. »",r=["werrini kifach katnsej. || Montre-moi| comment| tu tisses.","werrini kifach katnesji. || Montre-moi| comment| tu tisses.","3afak werrini kifach katnsej. || S’il te plaît,| montre-moi| comment| tu tisses."])
E(2,'saisie',W,'m9ess','vocabulaire',"3Tini, lm9eSS, puis 3afak.",e="Tu tiens le fil avec les dents, les deux mains prises. Articule quand même : « Donne-moi les ciseaux, s’il te plaît. » (donne-moi : 3Tini)",r=["3Tini lm9eSS 3afak. || Donne-moi| les ciseaux,| s’il te plaît.","3afak 3Tini lm9eSS. || S’il te plaît,| donne-moi| les ciseaux."])
E(2,'replique',Q,'moubtadi2','vocabulaire',"Reconnaître que l’on débute.",x="Premier essai. Ton tapis ressemble à une serpillière. Lalla Yamna le regarde, puis te regarde.",c=[("lm9eSS maDi. || Les ciseaux| sont affûtés.",False,"Elle va croire que tu veux tout découper."),("3Tini berrad dyal nn7as. || Donne-moi| une théière| en| cuivre.",False,"Ce n’est pas encore l’heure du thé."),("ana moubtadi2, Sberi m3aya! || Je| suis débutant,| sois patiente| avec moi !",True,"Oui. Elle sourit, défait trois rangs, et te rend le fil.")])
E(2,'saisie',R,'n:montrer-comment','temps',"bghit nchouf, kifach, puis katSaweb TTin.".replace("katSaweb TTin","katnesji"),e="Lalla Yamna s’étonne de te voir encore là : « chnou bghiti? » Réponds : « Je veux voir comment tu tisses. » (voir : nchouf)",r=["bghit nchouf kifach katnesji. || Je veux| voir| comment| tu tisses.","bghit nchouf kifach katnsej. || Je veux| voir| comment| tu tisses."])
u.lecon(2,"Avec lui, six mois","demander à un artisan de me montrer son geste.",(4,7),['met3ellem moubtadi2','m9ess madi'],"Que devient le verbe quand on veut apprendre à faire, et pas seulement regarder ?",'montrer-comment-p-1 montrer-comment-p-2 montrer-comment-p-8',
 ("« Apprends-moi à tisser » se dit :",["3ellemni kifach kannsej","3ellemni ch7al nnsej","3ellemni kifach nnsej"],2,"kifach, puis le verbe court : nnsej."),'montrer-comment',"Demander à quelqu’un de te montrer un geste de sa cuisine.")
# 3
E(3,'qcm',C,'chkel','vocabulaire',"chchkel : la forme ; 9dim : ancien.",p="chchkel dyal had lberrad 9dim. || La forme| de| cette| théière| est ancienne.",c=["Cette théière est cassée.","La forme de cette théière est ancienne.","J’ai acheté une théière ancienne."],b=1)
E(3,'trou',"Compléter : la gravure",'ne9ch','vocabulaire',"Des heures de travail, tenues dans une paume.",p="nne9ch f had l5cheb zwin. || La gravure| sur| ce| bois| est belle.",s=0,d=['lm9eSS','lmet3ellem'])
E(3,'transformation',"Même phrase, avec une table",'mdewwer','accord',"TTabla est féminin : mdewwra.",p="bghit wa7ed lberrad mdewwer. || Je veux|1,2 une théière| ronde.",r=["bghit wa7ed TTabla mdewwra. || Je veux|1,2 une table| ronde."])
E(3,'ordre',O,'sne3','ordre',"Qui, l’action, la chose, puis la matière.",p="lm3ellem Sne3 berrad men nn7as. || Le maître| a fabriqué| une théière| en| cuivre.",o=[])
E(3,'association',A,'chkel mdewwer ne9ch nadir b1-48-siniya','vocabulaire',"Décrire un objet sans le montrer du doigt.",a=[('chkel','forme'),('mdewwer','rond'),('ne9ch','gravure'),('nadir','rare'),('b1-48-siniya','plateau')])
E(3,'trou',"Compléter : rare",'nadir','vocabulaire',"Le mot préféré des vendeurs. Et parfois, c’est vrai.",p="had lloun nadir. || Cette| couleur| est rare.",s=2,d=['mdewwer','maDi'])
E(3,'conjugaison',"Conjuguer « fabriquer » au présent, avec « ils »",'sne3/present','personne',"kay- au début, -ou à la fin.",v=('sne3','present','3p','affirmatif'),p="f warzazat, kaySen3ou zzrabi. || À| Ouarzazate,| on fabrique| des tapis.")
E(3,'saisie',W,'sne3','vocabulaire',"chnou, katSne3, puis hna.",e="Des copeaux partout, une odeur de cèdre, un monsieur concentré. Demande : « Qu’est-ce que tu fabriques ici ? »",r=["chnou katSne3 hna? || Qu’est-ce que| tu fabriques| ici ?","ach katSne3 hna? || Qu’est-ce que| tu fabriques| ici ?"])
E(3,'saisie',W,'mdewwer','accord',"bghit, wa7ed TTabla, puis mdewwra.",e="Ta cuisine a quatre coins de trop. Explique au menuisier : « Je veux une table ronde. »",r=["bghit wa7ed TTabla mdewwra. || Je veux|1,2 une table| ronde.","bghit Tabla mdewwra. || Je veux| une table| ronde.","bghit chi Tabla tkoun mdewwra. || Je veux| une| table| qui soit| ronde."])
E(3,'replique',Q,'nadir','vocabulaire',"Faire un compliment sans mentir.",x="Nabil te montre fièrement son œuvre : un palmier à quatre pattes. Il attend ton avis, les yeux brillants.",c=[("taSmim nadir! || Un modèle| rare !",True,"Oui. C’est gentil, et c’est rigoureusement exact."),("bghit wa7ed TTabla mdewwra. || Je veux|1,2 une table| ronde.",False,"Il est tisseur, et il attend toujours ton avis."),("9eTTe3ha b lm9eSS! || Coupe-la| avec| les ciseaux !",False,"Il a mis deux semaines. Un peu de cœur.")])
E(3,'saisie',R,'sne3','personne',"Sne3t, hadi, puis b yeddi.",e="Ton ami examine le bol, un peu penché, que tu poses sur la table : « mnin chritiha? » Réponds : « Je l’ai fabriqué de ma main ! » (mot à mot : j’ai fabriqué celle-ci)",r=["Sne3t hadi b yeddi! || J’ai fabriqué| celle-ci| de| ma main !","ana lli Sne3t hadi! ||0,1 C’est moi qui|2 ai fabriqué|3 celle-ci !","Sne3t hadi b_liddin! || J’ai fabriqué| celle-ci| à la main !"])
u.lecon(3,"Le puits, le chemin, et l’âne","décrire la forme d’un objet, et dire qui l’a fait.",(8,12),['chkel mdewwer ne9ch','sne3 nadir'],"Dans ces phrases, qui fait le geste : celui qui parle, ou l’autre ?",'montrer-comment-p-3 montrer-comment-p-5 montrer-comment-p-9',
 ("Tu veux voir le maître fabriquer une théière. Tu dis :",["bghit nchouf kifach katSne3 lberrad","bghit nchouf kifach kanSne3 lberrad","bghit nchouf lberrad kifach"],0,"C’est l’autre qui fait le geste : katSne3."),'montrer-comment',"Décrire un objet de chez toi à quelqu’un qui ne le voit pas.")
# 4
E(4,'qcm',C,'reteb','vocabulaire',"ttoub : le tissu ; reTeb : doux au toucher.",p="had ttoub reTeb bezzaf. || Ce| tissu| est|3 très|2 doux.",c=["Ce tissu est très cher.","Ce tissu est très doux.","Ce tissu est trop court."],b=1)
E(4,'trou',"Compléter : le panier",'sella','vocabulaire',"On part avec lui vide, on revient avec lui lourd.",p="3emmret ssella b l5ouDra. || Elle a rempli| le panier| de| légumes.",s=1,d=['nne9ch','SSouf'])
E(4,'transformation',"Même idée : décrire ce que l’on cherche",'n:qui-soit','accord',"Après la chose, tkoun. Et pas de lli.",p="bghit zerbiya Sghira. || Je veux| un tapis| petit.",r=["bghit chi zerbiya tkoun Sghira. || Je veux| un| tapis| qui soit| petit.","bghit zerbiya tkoun Sghira. || Je veux| un tapis| qui soit| petit."])
E(4,'ordre',O,'n:qui-soit','ordre',"La chose, tkoun, puis la qualité.",p="bghit chi hdiya tkoun mSawba b_liddin. || Je veux| un| cadeau| qui soit| fait| à la main.",o=[])
E(4,'association',A,'mlewwen reteb tasmim sella a1-11-loun','vocabulaire',"La liste d’un client qui sait ce qu’il veut.",a=[('mlewwen','coloré'),('reteb','doux au toucher'),('tasmim','modèle'),('sella','panier'),('a1-11-loun','couleur')])
E(4,'trou',"Compléter : le modèle",'tasmim','vocabulaire',"On l’a dans la tête, puis il faut l’expliquer.",p="3jebni ttaSmim dyal had SSak. || J’ai aimé| le modèle| de| ce| sac.",s=1,d=['ssella','lm9eSS'])
E(4,'trou',"Compléter : coloré",'mlewwen','accord',"zzerbiya est féminin : mlewwna.",p="had zzerbiya mlewwna. || Ce| tapis| est coloré.",s=2,d=['reTeb','mlewwen'])
E(4,'saisie',W,'n:qui-soit','accord',"bghit, chi zerbiya, tkoun, puis Sghira.",e="Le marchand déroule un tapis grand comme un terrain de foot. Précise : « Je veux un tapis qui soit petit. »",r=["bghit chi zerbiya tkoun Sghira. || Je veux| un| tapis| qui soit| petit.","bghit zerbiya tkoun Sghira. || Je veux| un tapis| qui soit| petit.","bghit wa7ed zzerbiya tkoun Sghira. || Je veux|1,2 un tapis| qui soit| petit."])
E(4,'saisie',W,'tasmim','vocabulaire',"3jebni, ttaSmim, dyal, had, puis SSak.",e="Une inconnue porte un sac en cuir superbe. Ose : « J’ai aimé le modèle de ce sac. » (j’ai aimé : 3jebni)",r=["3jebni ttaSmim dyal had SSak. || J’ai aimé| le modèle| de| ce| sac.","had SSak 3jebni ttaSmim dyalou. || Ce| sac,| j’ai aimé|4 son|3 modèle."])
E(4,'replique',Q,'mlewwen','vocabulaire',"Décrire un cadeau à un vendeur patient.",x="Tout est beau. Le vendeur a déjà déplié vingt couvertures. Il s’assoit : « goul liya, kif bghitiha? »",c=[("3emmret ssella. || Elle a rempli| le panier.",False,"Il regarde autour de lui, inquiet pour ses paniers."),("koulchi zwin! || Tout| est beau !",False,"Aimable. Il repart pour vingt autres."),("bghit chi_7aja tkoun mlewwna w reTba. || Je veux| quelque chose| qui soit| coloré| et| doux.",True,"Oui. Deux critères clairs : il se lève et va droit au bon rayon.")])
E(4,'saisie',R,'reteb','accord',"hadi, reTba, puis bezzaf.",e="On te fait toucher une écharpe : « kif jatek? » Réponds : « Elle est très douce ! »",r=["reTba bezzaf! ||1 Elle est très|0 douce !","hadi reTba bezzaf! || Celle-ci| est|2 très|1 douce !".replace("|| Celle-ci| est|2 très|1 douce","|| Celle-ci|2 est très|1 douce"),"hiya reTba bezzaf! || Elle|2 est très|1 douce !"])
u.lecon(4,"Un cadeau pour ma mère","décrire ce que je cherche avant de l’avoir trouvé.",(13,16),['mlewwen reteb tasmim','sella'],"Quel mot suit la chose cherchée, à la place de lli ?",'qui-soit-p-1 qui-soit-p-3 qui-soit-p-9',
 ("Tu cherches un panier, grand, sans en avoir vu. Tu dis :",["kan9elleb 3la chi sella tkoun kbira","kan9elleb 3la chi sella lli tkoun kbira","kan9elleb 3la chi sella ykoun kbir"],0,"Pas de lli, et sella est féminin : tkoun kbira."),'qui-soit',"Commander l’objet de tes rêves à un artisan.")
# 5
E(5,'qcm',C,'di99a','vocabulaire',"5aSSha : demande, a besoin de ; ddi99a : la précision.",p="had l5edma 5aSSha ddi99a. || Ce| travail| demande| de la précision.",c=["Ce travail prend une minute.","Ce travail est mal payé.","Ce travail demande de la précision."],b=2)
E(5,'trou',"Compléter : des boucles d’oreilles",'7ala9at','vocabulaire',"Elles vont par deux, jusqu’au jour du déménagement.",p="chrit 7ala9at l 5ti. || J’ai acheté| des boucles d’oreilles| pour| ma sœur.",s=1,d=['lbraSli','lfenn'])
E(5,'trou',"Compléter : du vrai cuir",'asli','vocabulaire',"La question que l’on pose avec le nez.",p="wach had jjeld 2aSli? || Est-ce que| ce| cuir| est du vrai ?",s=3,d=['mdewwer','mlewwen'])
E(5,'ordre',O,'n:qui-soit','ordre',"Ce que l’on veut, tkoun, puis la qualité.",p="bghina chi_7aja tkoun 2aSliya. || Nous voulons| quelque chose| qui soit| authentique.",o=[])
E(5,'association',A,'asli fenn di99a 7ala9at brasli','vocabulaire',"La vitrine du bijoutier, et ce qu’il en dit.",a=[('asli','authentique'),('fenn','art'),('di99a','précision'),('7ala9at','boucles d’oreilles'),('brasli','bracelet')])
E(5,'trou',"Compléter : un art",'fenn','vocabulaire',"Le mot qui fait lever la tête à l’artisan.",p="zzerbiya fenn, machi ghir 7aja l larD. || Un tapis| est un art,| pas| seulement| une chose| pour| le sol.",s=1,d=['di99a','taSmim'])
E(5,'trou',"Compléter : un bracelet",'brasli','vocabulaire',"Il tinte quand elle fait la cuisine. Toute la maison sait où elle est.",p="jedda 3Tatni wa7ed lbraSli. || Ma grand-mère| m’a donné|2,3 un bracelet.",s=3,d=['lfenn','ddi99a'])
E(5,'saisie',W,'7ala9at','vocabulaire',"chrit, 7ala9at, l, puis 5ti.",e="Le paquet est minuscule, le prix ne l’était pas. Annonce : « J’ai acheté des boucles d’oreilles pour ma sœur. »",r=["chrit 7ala9at l 5ti. || J’ai acheté| des boucles d’oreilles| pour| ma sœur.","chrit l 5ti 7ala9at. || J’ai acheté|1 à|2 ma sœur| des boucles d’oreilles.","chrit l7ala9at l 5ti. || J’ai acheté| les boucles d’oreilles| pour| ma sœur."])
E(5,'saisie',W,'asli','vocabulaire',"wach, had, jjeld, puis 2aSli.",e="Le sac est magnifique, et étrangement bon marché. Demande : « Est-ce que ce cuir est du vrai ? »",r=["wach had jjeld 2aSli? || Est-ce que| ce| cuir| est du vrai ?","had jjeld 2aSli? || Ce| cuir| est du vrai ?","wach jjeld 2aSli? || Est-ce que| le cuir| est du vrai ?"])
E(5,'replique',Q,'fenn','vocabulaire',"Saluer un travail, avant de parler prix.",x="Driss te tend un bracelet gravé de fleurs plus petites qu’un grain de riz. Il a passé la semaine dessus.",c=[("ghali! || C’est cher !",False,"Il n’a pas encore donné le prix."),("hada fenn! 5aSSha ddi99a, had l5edma. || C’est| de l’art !| Il faut| de la précision,| pour ce| travail.",True,"Oui. Il rougit un peu, et te raconte la fleur du milieu."),("dyal lblaSTik? || En| plastique ?",False,"Le silence qui suit pèse plus lourd que l’argent.")])
E(5,'saisie',R,'n:qui-soit','accord',"bghit, chi 7aja, tkoun, puis 2aSliya.",e="Le vendeur demande : « 3la chnou kat9elleb? » Réponds : « Je veux quelque chose qui soit authentique. »",r=["bghit chi_7aja tkoun 2aSliya. || Je veux| quelque chose| qui soit| authentique.","kan9elleb 3la chi_7aja tkoun 2aSliya. ||0,1 Je cherche| quelque chose| qui soit| authentique."])
u.lecon(5,"L’erreur qui fait le tapis","reconnaître et saluer un travail fait à la main.",(17,20),['asli fenn di99a','7ala9at brasli'],"Quand la chose cherchée est au pluriel, que devient tkoun ?",'qui-soit-p-4 qui-soit-p-7 qui-soit-p-10',
 ("« Est-ce que tu as des boucles d’oreilles qui soient petites ? » se dit :",["wach 3endek chi 7ala9at ykoun Sghir?","wach 3endek chi 7ala9at ykounou Sghar?","wach 3endek chi 7ala9at lli Sghar?"],1,"Au pluriel : ykounou Sghar."),'qui-soit',"Choisir un cadeau avec un artisan.",True)
ec=u.ec
for r,t in [
(9091,"wach 3endek lm9eSS? || Est-ce que| tu as| les ciseaux ?"),
(9094,"3Tini dak lm9eSS. || Donne-moi| ces| ciseaux."),
(9095,"had lm9eSS kay9eTTe3 mezyan. || Ces| ciseaux| coupent| bien."),
(9096,"had lm9eSS ma_maDich. || Ces| ciseaux| ne sont pas tranchants."),
(2575,"had lmeS3ad kay5esser{il_tombe_en_panne} bezzaf_dyal_lmerrat. || Cet| ascenseur| tombe en panne| souvent."),
(1848,"5oud ssella. || Prends| le panier."),
(1851,"ghadi na5oud ssella ila kanet 3amra! ||0,1 Je vais prendre| le panier| s’|4 il est|5 plein !"),
(5950,"chi_7aja 7elwa{sucrée}, w chi_7aja mlewwna ghadi_tkoun mezyana. || Quelque chose| de sucré,| et| quelque chose| de coloré,| ce serait| bien."),
(6289,"rah 2aSli bezzaf. || C’est|2 très|1 original."),
(3519,"fikra mezyana, 2aSliya, ghadi nstamt3ou biha. ||1 Une bonne|0 idée,| originale,|3,4,5 nous allons en profiter."),
(4532,"wach saferti l bouldan b3ida bach tchouf{voir,_avec_«_tu_»} 2anwa3 nadira bezzaf w tsme3 liha? || Est-ce que| tu as voyagé| dans| des pays| lointains| pour| voir| des espèces|9 très|8 rares| et|11,12 les écouter ?"),
(8713,"lpanda daba wellat 7ayawan nadir. || Le panda,| maintenant,| est devenu| un animal| rare."),
(8301,"3jebni ttaSmim. || J’ai aimé| le modèle."),
(3900,"choukran 3la ddi99a. || Merci| pour| la précision."),
(7904,"yeddi reTbin. || Mes mains| sont douces."),
(8919,"3endou ch3er reTeb. || Il a| les cheveux| doux."),
(8097,"7ala9at dyal ddheb. || Des boucles d’oreilles| en| or."),
(11428,"jeddatha 3Tatha had lbraSliyat. || Sa grand-mère| lui a donné| ces| bracelets."),
(11767,"jeddatha 3Tatha wa7ed lbraSli. || Sa grand-mère| lui a donné|2,3 un bracelet."),
(2252,"ana moubtadi2. || Je| suis débutant."),
(5490,"y9der ykoun chchkel lmdewwer lli kayz3ej TTalaba, machi nnDaDer. ||0,1 C’est peut-être| la forme| ronde| qui| dérange| les élèves,| pas| les lunettes."),
(7703,"TTabla mdewwra. || La table| est ronde."),
(9070,"lmekteb mSaweb men l5cheb. || Le bureau| est fait| en| bois."),
(271,"kay3ni annaha tSen3at mezyan. || Cela veut dire| qu’elle| a été| bien fabriquée.".replace("|| Cela veut dire| qu’elle| a été| bien fabriquée","|| Cela veut dire| qu’elle|2 a été fabriquée|3 bien")),
(11911,"ttechji3 dyal ljemhour Sne3 jew ma_kaynch. || Les encouragements| du| public| ont créé| une ambiance| incroyable."),
(12171,"chnou kayste3mlou bach ySen3ou l7wayej? || Qu’est-ce qu’| ils utilisent| pour| fabriquer| les vêtements ?"),
(3880,"7it lyoum mazal ma_kan3erfouch kifach nSen3ouha bla_ma nlewwtou. || Parce qu’| aujourd’hui| encore,| nous ne savons pas| comment| la fabriquer| sans| polluer."),
(10499,"bi3_w_chra. || Le commerce."),
(11905,"rrifliks dyal l7aris 5ellah yjbed chi kwari S3ab. || Le réflexe| du| gardien| lui a permis| de sortir| des| ballons| difficiles."),
(4407,"yemken liya n3Tik chwiya dyal moudadat l2ikti2ab. ||0,1 Je peux| te donner|3,4 quelques|5,6 antidépresseurs."),
(11749,"fih ghir mitrou w tmanin santim. || Il fait| seulement|2,3,4,5 un mètre quatre-vingts."),
(11009,"wach kayn hada f loun a5our? || Est-ce qu’| il existe|3 -|2 celui-ci| dans|5 une autre|4 couleur ?".replace("|3 -|2 celui-ci| dans|5 une autre|4 couleur","|2 celui-ci|3 dans|5 une autre|4 couleur")),
]: ec(r,t)

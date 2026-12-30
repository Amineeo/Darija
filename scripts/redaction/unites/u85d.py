from u85c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'mberre3','vocabulaire',"ana : moi, je.",p="ana mberre3, choukran. || Je vais| super,| merci.",c=["Je vais super, merci.","Je suis pressé, merci.","Je n’ai plus faim, merci."],b=0)
E(1,'trou',"Compléter : pote",'sat','vocabulaire',"Il te doit vingt dirhams et il t’appelle quand même ainsi.",p="kidayer, a sat? || Comment ça va,|1,2 mon pote ?",s=2,d=['zga','dirikt'])
E(1,'transformation',"Même phrase, avec « la cuisine » (lmakla)",'n:ki-jak','accord',"lmakla est au féminin : kidayra.",p="kidayer lfilm? || Comment est| le film ?",r=["kidayra lmakla? || Comment est| la cuisine ?"])
E(1,'ordre',O,'ghzal','ordre',"Ce, chocolat, puis le compliment.",p="had chchklaT ghzal! || Ce| chocolat| est magnifique !",o=[[2,0,1]])
E(1,'association',A,'sat mberre3 zga ghzal dirikt','vocabulaire',"Entendu à la sortie du lycée.",a=[('sat','pote'),('mberre3','impeccable'),('zga','calme-toi'),('ghzal','magnifique'),('dirikt','franchement')])
E(1,'trou',"Compléter : calme-toi",'zga','vocabulaire',"Il a perdu à la console. La manette vole déjà.",p="zga, a sat! || Calme-toi,|1,2 mon pote !",s=0,d=['ghzal','mberre3'])
E(1,'trou',"Compléter : magnifique",'ghzal','vocabulaire',"Se dit d’un chocolat, d’une voiture, d’un coucher de soleil.",p="had chchklaT ghzal! || Ce| chocolat| est magnifique !",s=2,d=['zga','sat'])
E(1,'saisie',W,'dirikt','vocabulaire',"bach njik dirikt, lfilm, puis 5ayeb.",e="Deux heures de film, dont une de générique. Ton ami attend ton avis. Lance-toi : « Pour te parler franchement, le film est mauvais. »",r=["bach_njik_dirikt, lfilm 5ayeb. || Pour te parler franchement,| le film| est mauvais.","bach_njik_dirikt lfilm 5ayeb. || Pour te parler franchement,| le film| est mauvais.","bach_njik_nichan, lfilm 5ayeb. || Pour te parler franchement,| le film| est mauvais.","bach_njik_dirikt, had lfilm 5ayeb. || Pour te parler franchement,| ce| film| est mauvais."])
E(1,'saisie',W,'sat','vocabulaire',"kidayer, puis a sat.",e="Ton ami d’enfance traverse la place, casque sur les oreilles. Crie : « Comment ça va, mon pote ? »",r=["kidayer, a sat? || Comment ça va,|1,2 mon pote ?","kidayer a sat? || Comment ça va,|1,2 mon pote ?","labas, a sat? || Ça va,|1,2 mon pote ?"])
E(1,'replique',Q,'zga','vocabulaire',"Calmer un ami, entre jeunes.",x="Le match dure depuis trois minutes. Rayan est debout sur le canapé et insulte l’arbitre à travers l’écran.",c=[("had chchklaT ghzal! || Ce| chocolat| est magnifique !",False,"Sans doute. Il vient de marcher dessus."),("zga, a sat! || Calme-toi,|1,2 mon pote !",True,"Oui. Il s’assoit. Il reste quatre-vingt-sept minutes."),("kidayer, a sat? || Comment ça va,|1,2 mon pote ?",False,"Cela se voit, et s’entend jusque dans la rue.")])
E(1,'saisie',R,'mberre3','vocabulaire',"mberre3 (ou ana mberre3), puis choukran.",e="Inas te demande : « kidayer lyoum? » Le soleil brille, le café est bon. Réponds : « Je vais super, merci. »",r=["ana mberre3, choukran. || Je vais| super,| merci.","mberre3, choukran. || Super,| merci.","mberr3a, choukran. || Super,| merci.","ana mberr3a, choukran. || Je vais| super,| merci.","lyoum ana mberre3, choukran. || Aujourd’hui,| je vais| super,| merci."])
u.lecon(1,"« Kidayer, a sat ? »","saluer un ami et réagir comme un jeune.",(0,3),['sat mberre3 zga','ghzal dirikt'],"Quel petit mot, au début, veut dire « comment » ?",'ki-jak-p-5 ki-jak-p-6 ki-jak-p-7',
 ("« Comment s’est passé… ? » commence par :",["ki-","ka-","ma"],0,"ki- veut dire « comment » : kidaz, kidazt."),'ki-jak',"Saluer un ami et lui demander des nouvelles.")
# 2
E(2,'qcm',C,'lamoud','vocabulaire',"hadi hiya : c’est ça.",p="hadi hiya lamoud! ||1 C’est|0 ça,|2 la mode !",c=["C’est trop cher !","C’est ça, la mode !","Ce n’est pas ma taille !"],b=1)
E(2,'trou',"Compléter : la tenue",'lebsa','vocabulaire',"Trois heures devant l’armoire pour arriver à ça.",p="kijatek llebsa dyali? ||0 Comment tu trouves|2 ma|1 tenue ?",s=1,d=['chch3er','lamoud'])
E(2,'transformation',"Même phrase, avec « la tenue » (llebsa)",'n:ki-jak','accord',"Au féminin : kijatek.",p="kijak had SSebbaT? || Comment tu trouves| ces| chaussures ?",r=["kijatek had llebsa? || Comment tu trouves| cette| tenue ?"])
E(2,'ordre',O,'ch3er','ordre',"Le nom, dyalek, puis l’avis.",p="chch3er dyalek jani wa3er! ||1 Tes|0 cheveux,|2 je les trouve|3 géniaux !",o=[[2,3,0,1]])
E(2,'association',A,'lebsa lamoud mbouges bougous ch3er','vocabulaire',"Dans la vitrine d’un salon de coiffure très ambitieux.",a=[('lebsa','tenue'),('lamoud','mode'),('mbouges','stylé'),('bougous','beau gosse'),('ch3er','cheveux')])
E(2,'trou',"Compléter : stylées",'mbouges','vocabulaire',"Elles serrent, elles glissent, mais quelle allure.",p="had SSebbaT mbougeS. || Ces| chaussures| sont stylées.",s=2,d=['lamoud','llebsa'])
E(2,'trou',"Compléter : beau gosse",'bougous','vocabulaire',"Il se regarde dans chaque vitrine. Même celle du boucher.",p="houwa bougous. || Il est| beau gosse.",s=1,d=['chch3er','lamoud'])
E(2,'saisie',W,'mbouges','vocabulaire',"had, SSebbaT, puis mbougeS.",e="Ton ami a mis deux semaines de salaire dans une paire de baskets. Rassure-le : « Ces chaussures sont stylées. »",r=["had SSebbaT mbougeS. || Ces| chaussures| sont stylées.","had SSebbaT mbougeS bezzaf. || Ces| chaussures| sont|3 très|2 stylées.".replace("| sont|3 très|2 stylées","|2 sont|3 très|2 stylées"),"mbougeS had SSebbaT! || Stylées,| ces| chaussures !"])
E(2,'saisie',W,'n:ki-jak','accord',"kijatek, llebsa, puis dyali.",e="Premier jour de travail. Tu tournes sur toi-même devant ta colocataire. Demande : « Comment tu trouves ma tenue ? »",r=["kijatek llebsa dyali? ||0 Comment tu trouves|2 ma|1 tenue ?","kijatek had llebsa dyali? ||0 Comment tu trouves|3 ma|2 tenue ?","llebsa dyali, kijatek? ||1 Ma|0 tenue,|2 comment tu la trouves ?"])
E(2,'replique',Q,'lamoud','vocabulaire',"Répondre à un oncle étonné par un pantalon troué.",x="Ton oncle regarde les trous de ton pantalon. Il cherche déjà une aiguille : « sserwal dyalek m9eTTe3! »",c=[("chch3er dyali Twil. ||1 Mes|0 cheveux| sont longs.",False,"Il parlait des genoux."),("houwa bougous. || Il est| beau gosse.",False,"Le pantalon ? Possible. Ton oncle enfile quand même son aiguille."),("hadi hiya lamoud, a 3emmi! ||1 C’est|0 ça,|2 la mode,|3,4 mon oncle !",True,"Oui. Il range l’aiguille, mais il garde le fil à portée de main.")])
E(2,'saisie',R,'ch3er','vocabulaire',"choukran, che3rek, 7tta houwa, puis zwin.",e="Hind te dit : « che3rek zwin! » Rends-lui son compliment : « Merci ! Tes cheveux aussi sont beaux. »",r=["choukran! 7tta nti che3rek zwin. || Merci !|2 Toi|1 aussi,|3 tes cheveux|4 sont beaux.","choukran! 7tta che3rek zwin. || Merci !|2 Tes cheveux|1 aussi|3 sont beaux.","choukran! che3rek 7tta houwa{lui} zwin. || Merci !| Tes cheveux|2,3 aussi|4 sont beaux.","choukran! 7tta chch3er dyalek zwin. || Merci !|3 Tes|2 cheveux|1 aussi|4 sont beaux."])
u.lecon(2,"Une histoire de style","parler de vêtements et de cheveux, et donner mon avis.",(4,7),['lebsa lamoud','mbouges bougous ch3er'],"Compare les fins de kijak, kijatek et jani : de qui parlent-elles ?",'ki-jak-p-1 ki-jak-p-2 ki-jak-p-3',
 ("« Je la trouve magnifique » se dit :",["jani ghzal","jatni ghzala","kijatek ghzala"],1,"Une chose au féminin : jatni, puis ghzala."),'ki-jak',"Demander un avis sur ses vêtements.")
# 3
E(3,'qcm',C,'tserkila','vocabulaire',"yallah : allez.",p="yallah nDerbou tserkila! || Allez,| on fait| un tour !",c=["Allez, on rentre !","Allez, on mange !","Allez, on fait un tour !"],b=2)
E(3,'trou',"Compléter : un coup d’œil",'tlila','vocabulaire',"Juste une seconde. Vingt minutes plus tard, tu y es encore.",p="blati, nDreb Tlila 3la lmisaj. || Attends,| je jette| un coup d’œil| au| message.",s=2,d=['tserkila','llebsa'])
E(3,'conjugaison',"Conjuguer « se balader » au passé, avec « nous »",'tserkel/passe','personne',"« Nous » au passé : -na.",v=('tserkel','passe','1p','affirmatif'),p="tserkelna f lmdina 7tta l llil. || Nous avons traîné| en| ville| jusqu’|4,5 au soir.")
E(3,'ordre',O,'n:dreb-nom','ordre',"Chaque soir d’abord, puis le verbe, puis le tour.",p="koul 3chiya, kanDerbou tserkila. || Chaque| soir,| nous faisons| un tour.",o=[[2,3,0,1]])
E(3,'association',A,'tserkila tlila dirikt lebsa sat','vocabulaire',"Samedi après-midi, sans projet et sans argent.",a=[('tserkila','tour, virée'),('tlila','coup d’œil'),('dirikt','franchement'),('lebsa','tenue'),('sat','pote')])
E(3,'trou',"Compléter : un tour",'tserkila','vocabulaire',"On part acheter du pain. On revient deux heures après, sans pain.",p="Drebna tserkila f lkournich. || Nous avons fait| un tour| sur| la corniche.",s=1,d=['Tlila','lamoud'])
E(3,'transformation',"Même phrase, avec « nous »",'n:dreb-nom','radical',"Avec « nous », au présent : kan-, et -ou à la fin.",p="koul 3chiya, kanDreb{je_fais} tserkila. || Chaque| soir,| je fais| un tour.",r=["koul 3chiya, kanDerbou tserkila. || Chaque| soir,| nous faisons| un tour."])
E(3,'saisie',W,'tserkel','vocabulaire',"ma krehtch, ntserkel, puis chwiya.",e="Bureau, dix-sept heures, ciel bleu derrière la vitre. Soupire : « J’aimerais bien me balader un peu. » (j’aimerais bien : ma krehtch)",r=["ma_krehtch ntserkel chwiya. || J’aimerais bien| me balader| un peu.","ma_krehtch nDreb tserkila. || J’aimerais bien| faire| un tour.","ma_krehtch ntsara chwiya. || J’aimerais bien| me promener| un peu."])
E(3,'saisie',W,'tserkila','vocabulaire',"yallah, nDerbou, puis tserkila.",e="La sieste est finie, le thé aussi. Réveille la compagnie : « Allez, on fait un tour ! »",r=["yallah nDerbou tserkila! || Allez,| on fait| un tour !","yallah, nDerbou tserkila! || Allez,| on fait| un tour !","yallah nDerbou wa7ed ttserkila! || Allez,| on fait|2,3 un tour !","yallah nDerbou chi tserkila! || Allez,| on fait|2,3 un petit tour !","yallah ntserklou! || Allez,| on va se balader !"])
E(3,'replique',Q,'tlila','vocabulaire',"Demander une seconde pour regarder son téléphone.",x="Tout le monde est debout, les clés à la main. Ton téléphone vibre. Rayan demande : « yallah? »",c=[("tserkelna f lmdina 7tta l llil. || Nous avons traîné| en| ville| jusqu’|4,5 au soir.",False,"C’était hier. Ils sont toujours debout."),("blati, nDreb Tlila 3la lmisaj. || Attends,| je jette| un coup d’œil| au| message.",True,"Oui. Une seconde, promis. Rayan se rassoit : il te connaît."),("ma_Drebnach tserkila: l7al bared. || Nous n’avons pas fait| de tour :| il fait| froid.",False,"Vous n’êtes même pas encore sortis.")])
E(3,'saisie',R,'tserkel','personne',"tserkelna (ou Drebna tserkila), f, puis lmdina.",e="Ta mère demande : « fin kountou? » Il est minuit. Réponds : « Nous avons traîné en ville. »",r=["kounna kantserklou f lmdina. ||0,1 Nous traînions| en| ville.","tserkelna f lmdina. || Nous avons traîné| en| ville.","Drebna tserkila f lmdina. || Nous avons fait| un tour| en| ville.","kounna f lmdina, tserkelna chwiya. || Nous étions| en| ville,| nous avons traîné| un peu."])
u.lecon(3,"Un tour, sans but","proposer une promenade et jeter un coup d’œil.",(8,12),['tserkila tserkel','tlila'],"Quel verbe revient, et frappe-t-il vraiment quelqu’un ?",'dreb-nom-p-2 dreb-nom-p-3 dreb-nom-p-5',
 ("« J’ai fait un tour » se dit :",["ana Dreb tserkila","kanDerbou tserkila","Drebt tserkila"],2,"« Je », au passé : Drebt."),'dreb-nom',"Proposer une balade à un ami.")
# 4
E(4,'qcm',C,'kay7emme9','vocabulaire',"l7elwa : le gâteau.",p="had l7elwa kat7emme9! || Ce| gâteau| est à tomber !",c=["Ce gâteau est à tomber !","Ce gâteau est tombé !","Ce gâteau rend malade !"],b=0)
E(4,'trou',"Compléter : accro",'mebli','vocabulaire',"Il connaît le poids de l’avant-centre, mais pas l’anniversaire de sa sœur.",p="ana mebli b lkoura. || Je suis| accro| au| foot.",s=1,d=['mberre3','bougous'])
E(4,'conjugaison',"Conjuguer « faire l’idiot » au présent, avec « je »",'tberhech/present','personne',"kan- au début.",v=('tberhech','present','1s','affirmatif'),p="ana ghir kantberhech. ||2 Je fais|1 juste|2 l’idiot.")
E(4,'ordre',O,'msetti','ordre',"Le match, était, puis l’adjectif.",p="lmaTch kan mseTTi! || Le match| était| dingue !",o=[[1,0,2],[1,2,0]])
E(4,'association',A,'mebli msetti kay7emme9 mberre3 zga','vocabulaire',"Commentaires sous une vidéo de but.",a=[('mebli','accro'),('msetti','dingue'),('kay7emme9','c’est à tomber'),('mberre3','impeccable'),('zga','calme-toi')])
E(4,'trou',"Compléter : dingue",'msetti','vocabulaire',"Quatre à trois, à la dernière minute, sous la grêle.",p="lmaTch kan mseTTi! || Le match| était| dingue !",s=2,d=['mebli','zga'])
E(4,'transformation',"Même phrase, au féminin (une femme parle)",'mebli','accord',"Au féminin : -ya à la fin.",p="ana mebli b lkoura. || Je suis| accro| au| foot.",r=["ana mebliya b lkoura. || Je suis| accro| au| foot."])
E(4,'saisie',W,'mebli','vocabulaire',"ana, mebli ou mebliya, b, puis chchklaT.",e="Tiroir de gauche, tiroir de droite, boîte à chaussures : il y en a partout. Avoue : « Je suis accro au chocolat. »",r=["ana mebli b chchklaT. || Je suis| accro| au| chocolat.","ana mebliya b chchklaT. || Je suis| accro| au| chocolat."])
E(4,'saisie',W,'kay7emme9','vocabulaire',"had, l7elwa, puis kat7emme9.",e="Première bouchée. Tu fermes les yeux. Dis à Inas, qui l’a préparé : « Ce gâteau est à tomber ! »",r=["had l7elwa kat7emme9! || Ce| gâteau| est à tomber !","had l7elwa mseTTiya! || Ce| gâteau| est dingue !","had l7elwa ghzala! || Ce| gâteau| est magnifique !"])
E(4,'replique',Q,'tberhech','vocabulaire',"S’excuser d’une bêtise auprès d’un professeur.",x="Le professeur se retourne. Tu as deux stylos dans les narines. Toute la classe se tait.",c=[("zga, a sat! || Calme-toi,|1,2 mon pote !",False,"À ton professeur ? Prépare ton sac."),("ana mebli b lkoura. || Je suis| accro| au| foot.",False,"Cela n’explique pas les stylos."),("sme7_liya, a oustad. ghir kantberhech. || Pardon,|1,2 professeur.|4 Je fais|3 juste|4 l’idiot.",True,"Oui. Il soupire, et te laisse un seul stylo.")])
E(4,'saisie',R,'msetti','vocabulaire',"lmaTch, kan, puis mseTTi.",e="Rayan a raté la rencontre d’hier. Il demande : « kidaz lmaTch? » Réponds : « Le match était dingue ! »",r=["lmaTch kan mseTTi! || Le match| était| dingue !","kan lmaTch mseTTi! ||1 Le match|0 était|2 dingue !","kan kay7emme9! || Il était| dingue !","kan mseTTi! || Il était| dingue !","lmaTch kan kay7emme9! || Le match| était| dingue !"])
u.lecon(4,"« Hadchi kay7emme9 ! »","m’enthousiasmer, et doser mes mots.",(13,16),['mebli msetti kay7emme9','tberhech'],"Ces phrases parlent-elles d’une chose ou d’une personne ?",'jeune-neutre-p-5 jeune-neutre-p-6 jeune-neutre-p-2',
 ("« mseTTi » est un compliment quand on parle :",["d’un professeur","d’un match","d’un voisin"],1,"Pour une chose, oui. Pour une personne, cela peut blesser."),'jeune-neutre',"Raconter un match ou un concert.")
# 5
E(5,'qcm',C,'msa7eb','vocabulaire',"m3a : avec.",p="rayan mSa7eb m3a hind. || Rayan| est en couple| avec| Hind.",c=["Rayan s’est fâché avec Hind.","Rayan est en couple avec Hind.","Rayan travaille avec Hind."],b=1)
E(5,'trou',"Compléter : le tatouage",'lwachm','vocabulaire',"Un prénom, une date, et une faute d’orthographe pour la vie.",p="kijak had lwachm? || Comment tu trouves| ce| tatouage ?",s=2,d=['ttanammour','chch3er'])
E(5,'trou',"Compléter : le harcèlement",'ttanammour','vocabulaire',"On dit que c’est pour rire. Un seul rit.",p="ttanammour machi De7k. || Le harcèlement,| ce n’est pas| de la rigolade.",s=0,d=['lwachm','llebsa'])
E(5,'ordre',O,'lwachm','ordre',"Elle a, la chose, sa taille, puis l’endroit.",p="3endha wachm Sghir f yeddha. || Elle a|2 un petit|1 tatouage|3 sur|4 la main.",o=[[3,4,0,1,2]])
E(5,'association',A,'msa7eb lwachm ttanammour mebli bougous','vocabulaire',"Entendu dans la cour du lycée.",a=[('msa7eb','en couple'),('lwachm','tatouage'),('ttanammour','harcèlement'),('mebli','accro'),('bougous','beau gosse')])
E(5,'trou',"Compléter : en couple",'msa7eb','vocabulaire',"Ils partagent les mêmes écouteurs. Un chacun.",p="rayan mSa7eb m3a hind. || Rayan| est en couple| avec| Hind.",s=1,d=['mebli','mbougeS'])
E(5,'trou',"Compléter : mon pote",'n:jeune-neutre','vocabulaire',"Le mot que ta grand-mère n’entendra jamais. En principe.",p="m3a jeddati, ma_kangoulch « a sat ». || Avec| ma grand-mère,| je ne dis pas|3,4 « mon pote ».",s=4,d=['lwachm','Tlila'])
E(5,'saisie',W,'lwachm','vocabulaire',"kijak, had, puis lwachm.",e="Inas sort de chez le tatoueur avec un scorpion sur le bras. Elle le montre à Sara et demande : « Comment tu trouves ce tatouage ? »",r=["kijak had lwachm? || Comment tu trouves| ce| tatouage ?","kijak had lwachm dyali? || Comment tu trouves| ce| tatouage|3 à moi ?"])
E(5,'saisie',W,'ttanammour','vocabulaire',"ttanammour, machi, puis De7k.",e="Dans le groupe de la classe, les blagues sur les lunettes d’un élève s’accumulent. Écris : « Le harcèlement, ce n’est pas de la rigolade. »",r=["ttanammour machi De7k. || Le harcèlement,| ce n’est pas| de la rigolade.","ttanammour, machi De7k! || Le harcèlement,| ce n’est pas| de la rigolade !"])
E(5,'replique',Q,'n:jeune-neutre','vocabulaire',"Parler à une personne âgée.",x="Le grand-père de Rayan s’énerve contre la télécommande. Il appuie, il souffle, il la secoue. Tu veux l’apaiser.",c=[("thedden, a jeddi. ana n3awnek{je_t’aide}. || Calme-toi,|1,2 grand-père.| Je| vais t’aider.",True,"Oui. Il te tend la télécommande. Elle était à l’envers."),("zga, a sat! || Calme-toi,|1,2 mon pote !",False,"Silence. Il pose la télécommande et te regarde, toi."),("nta mseTTi! || Tu es| fou !",False,"Pour une chose, c’est un compliment. Pour un grand-père, non.")])
E(5,'saisie',R,'msa7eb','vocabulaire',"lla, 7na, ghir, puis S7ab.",e="On t’a vu deux fois au café avec Nadia. La question tombe : « wach ntouma mSa7bin? » Réponds : « Non, nous sommes juste amis. »",r=["lla, 7na ghir S7ab. || Non,| nous sommes| juste| amis.","lla, ghir S7ab. || Non,| juste| amis.","lla, machi mSa7bin, ghir S7ab. || Non,| nous ne sommes pas| en couple,| juste| amis.","lla, ma_mSa7binch, ghir S7ab. || Non,| nous ne sommes pas en couple,| juste| amis."])
u.lecon(5,"À qui le dire ?","choisir mes mots selon la personne.",(17,20),['msa7eb lwachm','ttanammour'],"Pour chaque phrase : à un ami, ou à un aîné ?",'jeune-neutre-p-3 jeune-neutre-p-4 jeune-neutre-p-10',
 ("À un grand-père énervé, on dit :",["zga, a sat","nta mseTTi","thedden, a jeddi"],2,"thedden est doux, et a jeddi respectueux."),'jeune-neutre',"Dire la même chose à un ami, puis à un aîné.",True)
ec=u.ec
for r,t in [
(10940,"sat. || Mec."),
(8950,"houwa bougous. || Il est| beau gosse."),
(671,"wach sewwelti dak l2oustad lbougous? || Est-ce que| tu as demandé| à ce| professeur| beau gosse ?"),
(2519,"kayban_liya had SSebbaT mbougeS. || Je trouve que| ces| chaussures| sont stylées."),
(2796,"ay5elli nnas ybanou mbougSin. || Cela donnera| aux gens| l’air| stylé."),
(12422,"chnou hiya a7sen lebsa 3endek? ||0,1 Quelle est|4 ta|3 tenue|2 préférée ?"),
(7063,"fin chriti had llebsa? || Où| as-tu acheté| cette| tenue ?"),
(12013,"wach kat3ejbek lamoud? || Est-ce que| tu aimes| la mode ?"),
(7918,"ana mebli bih. ||0 J’|2 y|1 suis accro."),
(4197,"wa5a_hakkak, rah 7na kan3ichou f_aw9at msaTya, msaTya! || Malgré tout,|2 nous|3 vivons|4 à une époque| folle,| folle !"),
(1186,"zga! || Arrête !"),
(2507,"ana mberre3, choukran. || Je vais| super,| merci."),
(417,"hadchi mberre3. || C’est| super."),
(2784,"wa hadchi ghadi_ykoun ghzal. || Oh,| ce| sera| magnifique."),
(516,"dak chchklaT ghzal. || Ce| chocolat| est magnifique."),
(2422,"3endek Toumoubil ghzala. || Tu as| une voiture| magnifique."),
(873,"yallah nDerbou tserkila. || Allez,| on fait| un tour."),
(1169,"yallah nDerbou Tlila. || Allez,| on jette| un coup d’œil."),
(5795,"walakin blati nDerbou Tlila 3lih. || Mais| attends,| on jette| un coup d’œil| dessus."),
(5507,"ana ghir kantberhech. ||2 Je fais|1 juste|2 l’idiot."),
(785,"ma_krehtch ntserkel chwiya f chchemch, wa7ed chwiya mazal. || J’aimerais bien| me balader| un peu| au| soleil,|5,6,7 encore un petit moment."),
(7274,"che3rek zwin. || Tes cheveux| sont beaux."),
(7539,"che3ri Twil. || Mes cheveux| sont longs."),
(4305,"ana kanfeDDel babagha2 b lwachm. || Moi,| je préfère| un perroquet| avec| un tatouage."),
(5461,"wa7ed men S7abi kayt3erreD l ttanammour 7it kaylbes nDaDer. || Un| de| mes amis| subit|4,5 du harcèlement| parce qu’| il porte| des lunettes."),
(6883,"kounna mSa7bin chi 3am hadi{ça_fait_(une_durée)} daba. ||4 Ça fait|5 maintenant|2 environ|3 un an que|0 nous sommes|1 en couple."),
(9481,"mSa7bin. || Ils sont en couple."),
(2585,"hadi awwel merra liya, 7tta ana. hadchi kay7emme9! || C’est| la première| fois| pour moi|4,5 aussi.|6 C’est| dingue !"),
(2556,"kijak had SSebbaT? || Comment tu trouves| ces| chaussures ?"),
(7926,"chouf hada ch7al_zwin! || Regarde| celui-ci,| que c’est beau !"),
(5667,"bach_njik_dirikt… || Pour te parler franchement…"),
]: ec(r,t)

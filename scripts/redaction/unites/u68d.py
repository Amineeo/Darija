from u68c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'n:nominalisations','vocabulaire',"TTyab : l’activité de cuisiner, avec l’article.",p="TTyab S3ib. || Cuisiner| est difficile.",c=["Je cuisine mal.","Cuisiner est difficile.","La cuisine est petite."],b=1)
E(1,'trou',"Compléter : l’égalité",'mousawat','vocabulaire',"mousawat : les mêmes droits pour tous.",p="5aSSna lmousawat. || Nous avons besoin| de l’égalité.",s=1,d=['nnti9ad','lktaba'])
E(1,'transformation',"Dire la même chose avec le nom de l’activité : « j’aime la cuisine »",'n:nominalisations','radical',"Tiyyeb donne TTyab.",p="kay3jebni nTiyyeb. || J’aime| cuisiner.",r=["kay3jebni TTyab. || J’aime| cuisiner.","TTyab kay3jebni. || Cuisiner,| j’aime ça.","kanbghi TTyab. || J’aime| cuisiner.","3ziz 3liya TTyab. ||0,1 J’adore| cuisiner.","TTyab 3ziz 3liya. || Cuisiner,|1,2 j’adore ça."])
E(1,'ordre',O,'n:nominalisations','ordre',"Le nom, l’adjectif, puis « très ».",p="l9raya mouhimma bezzaf. || Étudier,|2 c’est très |1important.",o=[[1,2,0]])
E(1,'association',A,'mousawat tyab 3e9liya 7ou9ou9 b1-58-moujtama3','vocabulaire',"3e9liya, la mentalité ; mousawat, l’égalité.",a=[('mousawat','égalité'),('tyab','cuisine, le fait de cuisiner'),('3e9liya','mentalité'),('7ou9ou9','droits'),('b1-58-moujtama3','société')])
E(1,'trou',"Compléter : cette mentalité",'3e9liya','vocabulaire',"3e9liya vient de l3e9l, « l’esprit ».",p="beddel had l3e9liya! || Change| cette| mentalité !",s=2,d=['lktaba','ddewr'])
E(1,'conjugaison',"Conjuguer « évoluer » au passé, avec « elle »",'ttewwer/passe','personne',"« Elle » au passé : -at. lmdina est féminin.",v=('ttewwer','passe','3sf','affirmatif'),p="lmdina tTewwrat bezzaf. || La ville|2 a beaucoup |1évolué.")
E(1,'saisie',W,'n:nominalisations','accord',"lktaba est féminin : S3iba.",e="Tu apprends les lettres arabes et tu as mal à la main. Dis : « Écrire, c’est difficile. » (écrire : lktaba ; difficile : S3ib, à accorder)",r=["lktaba S3iba. || Écrire,| c’est difficile.","lktaba S3iba bezzaf. || Écrire,|2 c’est très |1difficile.","S3iba lktaba. || C’est difficile,| d’écrire.","lktaba machi sahla. || Écrire,|1,2 ce n’est pas facile.","lktaba rah S3iba. || Écrire,|1,2 c’est difficile."])
E(1,'saisie',W,'mousawat','vocabulaire',"5aSSna, puis le nom avec l’article.",e="Dans un débat, dis : « Nous avons besoin de l’égalité. » (nous avons besoin de : 5aSSna)",r=["5aSSna lmousawat. || Nous avons besoin| de l’égalité.","7na 5aSSna lmousawat. || Nous,| nous avons besoin| de l’égalité.","7na m7tajin lmousawat. || Nous,| nous avons besoin| de l’égalité.","m7tajin lmousawat. || Nous avons besoin| de l’égalité."])
E(1,'replique',Q,'3e9liya','vocabulaire',"Contredire une idée ancienne.",x="Un voisin affirme que les hommes ne savent pas laver une assiette. Il parle sérieusement.",c=[("ma_kan7emlch nti9ad! || Je ne supporte pas| la critique !",False,"Ce n’est pas toi qu’il critique… ou peut-être que si ?"),("lktaba S3iba. || Écrire,| c’est difficile.",False,"On parle d’assiettes, pas de stylos."),("had l3e9liya 5aSSha ttbeddel! || Cette| mentalité| doit| changer !",True,"Oui : tu attaques l’idée, pas la personne.")])
E(1,'saisie',R,'tyab','vocabulaire',"TTyab, puis l’adjectif au masculin.",e="On te demande : « wach TTyab sahel? » Réponds : « Non, cuisiner est difficile. » (difficile : S3ib)",r=["la, TTyab S3ib. || Non,| cuisiner| est difficile.","la, TTyab S3ib bezzaf. || Non,| cuisiner|3 est très |2difficile.","la, S3ib. || Non,| c’est difficile.","la, machi sahel. || Non,|1,2 ce n’est pas facile.","la, S3ib bezzaf. || Non,|2 c’est très |1difficile.","la, TTyab machi sahel. || Non,| cuisiner| n’est pas| facile."])
u.lecon(1,"Qui cuisine ?","parler d’une activité, et la juger.",(0,5),['mousawat tyab ttewwer','3e9liya 7ou9ou9'],"Repère TTyab : c’est le nom d’une activité, avec son article.",'nominalisations-p-1 nominalisations-p-2 nominalisations-p-4',
 ("« Étudier, c’est important » se dit :",["kan9ra mouhimm","9raya mouhimm","l9raya mouhimma"],2,"Le nom de l’activité, avec l’article, et l’adjectif au féminin : l9raya mouhimma."),'nominalisations',"Donner son avis sur une activité.")
# 2
E(2,'qcm',C,'n:influence','vocabulaire',"2etter 3la : avoir un effet sur.",p="ttilifoun kay2etter 3la nn3as. || Le téléphone|1,2 a un effet sur| le sommeil.",c=["Le téléphone a un effet sur le sommeil.","Le téléphone a sonné pendant mon sommeil.","Je dors avec mon téléphone."],b=0)
E(2,'trou',"Compléter : un adolescent",'mourahi9','vocabulaire',"mourahi9 : entre l’enfance et l’âge adulte.",p="rayan mourahi9, dima na3es! || Rayan| est un adolescent,| toujours| endormi !",s=1,d=['2ijabi','moujrim'])
E(2,'transformation',"Même phrase, au négatif : « n’a pas d’effet sur moi »",'2etter','negation',"ma devant, -ch à la fin du verbe : ma kay2etterch.",p="hadchi kay2etter 3liya. || Ça|1,2 a un effet sur moi.",r=["hadchi ma_kay2etterch 3liya. || Ça|1,2 n’a pas d’effet sur moi."])
E(2,'ordre',O,'n:influence','ordre',"Qui joue, le verbe, le rôle, puis l’adjectif.",p="l3a2ila katl3eb dewr kbir. || La famille| joue|3 un grand |2rôle.",o=[[1,0,2,3]])
E(2,'association',A,'dewr mourahi9 sou3ouba 2ananiya b1-48-jil','vocabulaire',"dewr, le rôle ; jil, la génération.",a=[('dewr','rôle'),('mourahi9','adolescent'),('sou3ouba','difficulté'),('2ananiya','égoïsme'),('b1-48-jil','génération')])
E(2,'trou',"Compléter : des difficultés",'sou3ouba','vocabulaire',"Sou3ouba, au pluriel Sou3oubat, vient de S3ib.",p="3endi Sou3oubat f lktaba. || J’ai| des difficultés| à| écrire.",s=1,d=['mma3en','2afrad'])
E(2,'conjugaison',"Conjuguer « influencer » au présent, avec « elle »",'2etter/present','personne',"« Elle » au présent : kat-. ttelfaza est féminin.",v=('2etter','present','3sf','affirmatif'),p="ttelfaza kat2etter 3la ddrari. || La télévision|1,2 influence| les enfants.")
E(2,'saisie',W,'dewr','accord',"3endou, puis dewr et l’adjectif au masculin.",e="On minimise le travail de ton ami. Défends-le : « Il a un grand rôle. » (il a : 3endou ; grand : kbir)",r=["3endou dewr kbir. || Il a|2 un grand |1rôle.","kayl3eb dewr kbir. || Il joue|2 un grand |1rôle.","houwa 3endou dewr kbir. || Lui,| il a|3 un grand |2rôle.","3endou wa7ed ddewr kbir. || Il a|1,3 un grand |2rôle.","rah 3endou dewr kbir. ||0,1 Il a|3 un grand |2rôle."])
E(2,'saisie',W,'2etter','vocabulaire',"kay2etter 3la, puis la chose touchée.",e="Tu dors mal, et tu as trouvé le coupable. Dis : « Le téléphone a un effet sur le sommeil. » (avoir un effet sur : 2etter 3la ; le sommeil : nn3as)",r=["ttilifoun kay2etter 3la nn3as. || Le téléphone|1,2 a un effet sur| le sommeil.","ttilifoun 3endou 2atar 3la nn3as. || Le téléphone| a| un effet| sur| le sommeil.","rah ttilifoun kay2etter 3la nn3as. ||0,1 Le téléphone|2,3 a un effet sur| le sommeil.","nn3as kay2etter 3lih ttilifoun. || Le sommeil,|3 le téléphone|1,2 a un effet dessus."])
E(2,'replique',Q,'2ananiya','vocabulaire',"Nommer un défaut.",x="Ton colocataire a mangé tout le tajine, puis il t’a laissé l’assiette vide à laver.",c=[("l3a2ila katl3eb dewr kbir. || La famille| joue|3 un grand |2rôle.",False,"Ta famille n’a pas mangé le tajine."),("hadi ghir 2ananiya! || Ça, c’est|2 de l’égoïsme |1pur !",True,"Oui : le mot est juste, et l’assiette est vide."),("rayan mourahi9, dima na3es! || Rayan| est un adolescent,| toujours| endormi !",False,"Personne ne dort, ici : on digère.")])
E(2,'saisie',R,'2etter','negation',"ma kay2etterch 3liya.",e="On te demande : « wach had l5bar kay2etter 3lik? » Réponds : « Non, il n’a pas d’effet sur moi. » (sur moi : 3liya)",r=["la, ma_kay2etterch 3liya. || Non,|1,2 il n’a pas d’effet sur moi.","la, had l5bar ma_kay2etterch 3liya. || Non,| cette| nouvelle|3,4 n’a pas d’effet sur moi.","la, hadchi ma_kay2etterch 3liya. || Non,| ça|2,3 n’a pas d’effet sur moi.","la, ma_kay2etterch. || Non,| il n’a pas d’effet.","la, ma_2etterch 3liya. || Non,|1,2 il n’a pas eu d’effet sur moi."])
u.lecon(2,"Les yeux sur le téléphone","dire ce qui nous influence.",(6,10),['mourahi9 2etter dewr','sou3ouba 2ananiya'],"Repère 3la : il suit toujours 2etter.",'influence-p-1 influence-p-7 influence-p-4',
 ("« Il m’influence » se dit :",["kay2etterni","kay2etter 3liya","kay2etter ana"],1,"La personne suit 3la : 3liya, 3lik, 3lina."),'influence',"Dire ce qui pèse sur une décision.")
# 3
E(3,'qcm',C,'n:droit','vocabulaire',"3endek l7e99 suivi d’un verbe : le droit de.",p="ma_3endekch l7e99 tgles hna. ||0,1 Tu n’as pas le droit| de t’asseoir| ici.",c=["Tu as tort de rester debout.","Tu n’as pas envie de t’asseoir ici.","Tu n’as pas le droit de t’asseoir ici."],b=2)
E(3,'trou',"Compléter : tu as le droit",'men-7e99','vocabulaire',"men 7e99ek : c’est ton droit.",p="men_7e99ek tgoul la. ||0 Tu as le droit| de dire| non.",s=0,d=['l_sou2_l7eDD','bidoun_te3li9'])
E(3,'transformation',"Même phrase, en parlant à lui : « tu as le droit… »",'men-7e99','personne',"La personne change trois fois : men 7e99ek, tbeddel, ra2yek.",p="men_7e99i nbeddel ra2yi. ||0 J’ai le droit| de changer| d’avis.",r=["men_7e99ek tbeddel ra2yek. ||0 Tu as le droit| de changer| d’avis.","3endek l7e99 tbeddel ra2yek. ||0,1 Tu as le droit| de changer| d’avis."])
E(3,'ordre',O,'n:droit','ordre',"Qui a le droit, puis le verbe court.",p="koul_wa7ed 3endou l7e99 yhDer. || Chacun|1,2 a le droit| de parler.")
E(3,'association',A,'men-7e99 dar-l3ajaza charef 3amal-tatawou3i b1-48-jdoud','vocabulaire',"dar l3ajaza, la maison de retraite ; jdoud, les ancêtres.",a=[('men-7e99','c’est ton droit, tu as le droit'),('dar-l3ajaza','maison de retraite'),('charef','vieux, âgé'),('3amal-tatawou3i','bénévolat'),('b1-48-jdoud','ancêtres')])
E(3,'trou',"Compléter : à la maison de retraite",'dar-l3ajaza','vocabulaire',"dar l3ajaza : la maison des personnes âgées.",p="nadia kat5dem f_dar_l3ajaza. || Nadia| travaille| à la maison de retraite.",s=2,d=['f_l9ahwa','3amal_tatawou3i'])
E(3,'conjugaison',"Conjuguer « influencer » au passé, avec « il »",'2etter/passe','personne',"« Il » au passé : la forme sans rien.",v=('2etter','passe','3sm','affirmatif'),p="l7sen 2etter 3lina kamlin. || Lahcen|1,2 nous a influencés| tous.")
E(3,'saisie',W,'n:droit','temps',"3endi l7e99, puis le verbe court : nerta7.",e="On te réveille pendant ta sieste. Dis : « J’ai le droit de me reposer ! » (me reposer : nerta7)",r=["3endi l7e99 nerta7! ||0,1 J’ai le droit| de me reposer !","men_7e99i nerta7! ||0 J’ai le droit| de me reposer !","ana 3endi l7e99 nerta7! || Moi,|1,2 j’ai le droit| de me reposer !","ana men_7e99i nerta7! || Moi,|1 j’ai le droit| de me reposer !"])
E(3,'saisie',W,'charef','negation',"machi, puis charef.",e="Un jeune te laisse sa place dans le bus. Proteste en riant : « Moi, je ne suis pas vieux ! » (vieux : charef, ou charfa pour une femme)",r=["ana machi charef! || Moi,| je ne suis pas| vieux !","ana machi charfa! || Moi,| je ne suis pas| vieille !","machi charef! || Je ne suis pas| vieux !","machi charfa! || Je ne suis pas| vieille !"])
E(3,'replique',Q,'men-7e99','vocabulaire',"Reconnaître un droit.",x="Ton amie s’excuse : elle a changé d’avis et ne viendra pas à la fête.",c=[("men_7e99ek tbeddli ra2yek. ||0 Tu as le droit| de changer| d’avis.",True,"Oui : elle respire, et vous restez amies ou amis."),("ma_3endekch l7e99 tgles hna. ||0,1 Tu n’as pas le droit| de t’asseoir| ici.",False,"Elle ne vient pas : elle ne risque pas de s’asseoir."),("nadia kat5dem f_dar_l3ajaza. || Nadia| travaille| à la maison de retraite.",False,"C’est vrai, mais quel rapport ?")])
E(3,'saisie',R,'3amal-tatawou3i','vocabulaire',"derti devient dert.",e="On te demande : « 3emmrek derti chi 3amal tatawou3i? » Réponds : « Oui, à la maison de retraite. » (à la maison de retraite : f dar l3ajaza)",r=["iyeh, f_dar_l3ajaza. || Oui,| à la maison de retraite.","ah, f_dar_l3ajaza. || Oui,| à la maison de retraite.","iyeh, dertou f_dar_l3ajaza. || Oui,| j’en ai fait| à la maison de retraite.","iyeh, dert 3amal_tatawou3i f_dar_l3ajaza. || Oui,| j’ai fait| du bénévolat| à la maison de retraite."])
u.lecon(3,"C’est mon droit !","dire ce qu’on a le droit de faire.",(11,13),['men-7e99 charef','dar-l3ajaza 3amal-tatawou3i'],"Compare 3endek l7e99 tout seul, et 3endek l7e99 suivi d’un verbe.",'droit-p-3 droit-p-4 droit-p-2',
 ("« J’ai le droit de me reposer » se dit :",["3endi l7e99 nerta7","3endi l7e99 kanerta7","3endi l7e99 rta7it"],0,"Après l7e99, le verbe court : nerta7."),'droit',"Défendre ses droits, avec le sourire.")
# 4
E(4,'qcm',C,'n:droit','vocabulaire',"nefs l7ou9ou9 : les mêmes droits.",p="nnsa w rrjal 3endhoum nefs l7ou9ou9. || Les femmes| et| les hommes| ont| les mêmes| droits.",c=["Les femmes et les hommes ont les mêmes droits.","Les femmes et les hommes ont le même travail.","Les femmes ont plus de droits que les hommes."],b=0)
E(4,'trou',"Compléter : un membre",'ferd','vocabulaire',"ferd : une personne dans un groupe.",p="koul ferd f l3a2ila 3endou dewr. || Chaque| membre| de| la famille| a| un rôle.",s=1,d=['kawkab','te7addi'])
E(4,'transformation',"Même phrase, au passé : « les voisins ont joué… »",'n:influence','temps',"Au passé : l3bou.",p="ljiran kayl3bou dewr mouhimm. || Les voisins| jouent| un rôle| important.",r=["ljiran l3bou dewr mouhimm. || Les voisins| ont joué| un rôle| important."])
E(4,'ordre',O,'solouk','ordre',"had, le nom avec l’article, puis l’adjectif.",p="had ssoulouk ma_m9boulch. || Ce| comportement| est inacceptable.",o=[[2,0,1]])
E(4,'association',A,'ferd solouk nti9ad te7addi b1-42-7tiram','vocabulaire',"nti9ad, la critique ; te7addi, le défi.",a=[('ferd','membre, individu'),('solouk','comportement'),('nti9ad','critique'),('te7addi','défi'),('b1-42-7tiram','respect')])
E(4,'trou',"Compléter : la critique",'nti9ad','vocabulaire',"nti9ad : un reproche, une critique.",p="ma_kan7emlch nti9ad! || Je ne supporte pas| la critique !",s=1,d=['mousawat','ktaba'])
E(4,'conjugaison',"Conjuguer « évoluer » au passé, avec « nous »",'ttewwer/passe','personne',"« Nous » au passé : -na.",v=('ttewwer','passe','1p','affirmatif'),p="wach tTewwerna, wella la? || Est-ce que| nous avons évolué,| ou| non ?")
E(4,'saisie',W,'te7addi','accord',"te7addi est masculin : hada, kbir.",e="Ton amie va traverser le désert à vélo. Dis : « C’est un grand défi ! » (c’est : hada ; grand : kbir)",r=["hada te7addi kbir! || C’est|2 un grand |1défi !","hada wa7ed tte7addi kbir! || C’est|1,3 un grand |2défi !","rah hada te7addi kbir! ||0,1 C’est|3 un grand |2défi !","te7addi kbir! ||1 Un grand |0défi !"])
E(4,'saisie',W,'ferd','ordre',"koul, sans article, puis f l3a2ila.",e="Répartis les tâches du dimanche. Dis : « Chaque membre de la famille a un rôle. » (chaque : koul ; dans la famille : f l3a2ila)",r=["koul ferd f l3a2ila 3endou dewr. || Chaque| membre| de| la famille| a| un rôle.","koul ferd men l3a2ila 3endou dewr. || Chaque| membre| de| la famille| a| un rôle.","koul ferd dyal l3a2ila 3endou dewr. || Chaque| membre| de| la famille| a| un rôle.","koul ferd f l3a2ila 3endou ddewr dyalou. || Chaque| membre| de| la famille| a|6 son |5rôle.","koul_wa7ed f l3a2ila 3endou dewr. || Chacun| dans| la famille| a| un rôle."])
E(4,'replique',Q,'solouk','vocabulaire',"Condamner un comportement.",x="Au cinéma, un homme téléphone à voix haute depuis un quart d’heure. Tout le monde te regarde.",c=[("wach tTewwerna, wella la? || Est-ce que| nous avons évolué,| ou| non ?",False,"Belle question, mais le film continue."),("koun 2ijabi chwiya! || Sois|2 un peu |1positif !",False,"Il est déjà très content de lui."),("had ssoulouk ma_m9boulch! || Ce| comportement| est inacceptable !",True,"Oui : net et poli. La salle applaudit presque.")])
E(4,'saisie',R,'n:influence','vocabulaire',"3endi dewr, puis f ddar.",e="On te demande : « wach 3endek chi dewr f ddar? » Réponds : « Oui, la vaisselle ! » (la vaisselle : lmma3en)",r=["iyeh, lmma3en! || Oui,| la vaisselle !","ah, lmma3en! || Oui,| la vaisselle !","iyeh, kanghsel lmma3en! || Oui,| je lave| la vaisselle !","iyeh, 3endi lmma3en! || Oui,| j’ai| la vaisselle !"])
u.lecon(4,"Chacun son rôle","décrire le rôle de chacun, et critiquer un comportement.",(14,16),['ferd solouk','nti9ad te7addi'],"Repère ce que chacun fait pour les autres.",'influence-p-5 influence-p-11 influence-p-12',
 ("« Jouer un rôle » se dit :",["gal dewr f…","l3eb dewr f…","2etter dewr f…"],1,"Comme en français, on « joue » un rôle : l3eb dewr, puis f."),'influence',"Répartir les tâches.")
# 5
E(5,'qcm',C,'kawkab','vocabulaire',"zzbel : les ordures. lkawkab : la planète.",p="zzbel kay2etter 3la lkawkab. || Les ordures|1,2 ont un effet sur| la planète.",c=["La planète est pleine de monde.","Il faut sortir les ordures.","Les ordures ont un effet sur la planète."],b=2)
E(5,'trou',"Compléter : positif",'2ijabi','vocabulaire',"2ijabi : positif. Le contraire : silbi.",p="koun 2ijabi chwiya! || Sois|2 un peu |1positif !",s=1,d=['charef','me7rou9'])
E(5,'transformation',"Même phrase, au féminin : parle de « lmakla », la nourriture",'2atar','personne',"lmakla est féminin : 3endha.",p="nn3as 3endou 2atar 3la SSe77a. || Le sommeil| a| un effet| sur| la santé.",r=["lmakla 3endha 2atar 3la SSe77a. || La nourriture| a| un effet| sur| la santé."])
E(5,'ordre',O,'n:nominalisations','ordre',"Le nom de l’activité ouvre la phrase.",p="nn3as mezyan l SSe77a. || Dormir,| c’est bon| pour| la santé.",o=[[1,0,2,3]])
E(5,'association',A,'2atar 2ijabi silbiyat ktaba kawkab','vocabulaire',"silbiyat, les mauvais côtés ; 2atar, l’effet.",a=[('2atar','effet, influence, trace'),('2ijabi','positif'),('silbiyat','mauvais côtés, inconvénients'),('ktaba','écriture, le fait d’écrire'),('kawkab','planète')])
E(5,'trou',"Compléter : de mauvais côtés",'silbiyat','vocabulaire',"silbiyat : ce qui est négatif.",p="ttilifoun 3endou silbiyat. || Le téléphone| a| de mauvais côtés.",s=2,d=['7ou9ou9','2afrad'])
E(5,'conjugaison',"Conjuguer « évoluer » au présent, avec « il »",'ttewwer/present','personne',"« Il » au présent : kay-. lmoujtama3 est masculin.",v=('ttewwer','present','3sm','affirmatif'),p="lmoujtama3 kaytTewwer. || La société| évolue.")
E(5,'saisie',W,'2ijabi','vocabulaire',"koun, puis l’adjectif.",e="Ton ami voit tout en noir. Dis-lui : « Sois un peu positif ! » (sois : koun ; un peu : chwiya)",r=["koun 2ijabi chwiya! || Sois|2 un peu |1positif !","koun chwiya 2ijabi! || Sois| un peu| positif !","koun 2ijabi! || Sois| positif !"])
E(5,'saisie',W,'2atar','accord',"l3a2ila est féminin : 3endha.",e="Tu parles de ton éducation. Dis : « La famille a une grande influence. » (la famille : l3a2ila ; influence : 2atar ; grand : kbir)",r=["l3a2ila 3endha 2atar kbir. || La famille| a|3 une grande |2influence.","l3a2ila 3endha wa7ed l2atar kbir. || La famille| a|2,4 une grande |3influence.","l3a2ila 3endha 2atar kbir 3liya. || La famille| a|3 une grande |2influence| sur moi.","l3a2ila 3endha 2atar kbir 3lina. || La famille| a|3 une grande |2influence| sur nous.","l3a2ila kat2etter bezzaf. || La famille|2 a beaucoup |1d’influence.","l3a2ila kat2etter 3lina bezzaf. || La famille|1,2 nous influence| beaucoup."])
E(5,'replique',Q,'silbiyat','vocabulaire',"Donner un avis nuancé.",x="On te demande si vivre dans une grande ville est une bonne chose. Tu es partagé.",c=[("5aSSna lmousawat. || Nous avons besoin| de l’égalité.",False,"Noble, mais on parle de la ville."),("mezyana, walakin 3endha silbiyat. || C’est bien,| mais| ça a| de mauvais côtés.",True,"Oui : un bon point, une réserve. Tu sais débattre."),("hadi ghir 2ananiya! || Ça, c’est|2 de l’égoïsme |1pur !",False,"La ville ne l’a pas fait exprès.")])
E(5,'saisie',R,'ttewwer','personne',"lmdina est féminin : tTewwrat.",e="On te demande : « wach lmdina tbeddlat? » Réponds : « Oui, elle a beaucoup évolué. » (évoluer : tTewwer ; beaucoup : bezzaf)",r=["iyeh, tTewwrat bezzaf. || Oui,|2 elle a beaucoup |1évolué.","ah, tTewwrat bezzaf. || Oui,|2 elle a beaucoup |1évolué.","iyeh, lmdina tTewwrat bezzaf. || Oui,| la ville|3 a beaucoup |2évolué.","iyeh, bezzaf. || Oui,| beaucoup."])
u.lecon(5,"Et la vaisselle ?","peser le bon et le mauvais côté d’un sujet.",(17,18),['2ijabi silbiyat','2atar ktaba kawkab'],"Repère l’accord : 3endou pour un nom masculin, 3endha pour un nom féminin.",'influence-p-3 influence-p-8 droit-p-7',
 ("« La nourriture a un effet sur la santé » se dit :",["lmakla 3endou 2atar f SSe77a","lmakla 3endha 2atar 3la SSe77a","lmakla 2atar SSe77a"],1,"lmakla est féminin, donc 3endha ; et l’effet s’exerce 3la."),'influence',"Tenir un débat du début à la fin.",True)
u.defs('''
lfenn ; الفنّ ; nom ; - ; - ; l’art
katt3amel ; كتّعامل ; verbe ; - ; - ; tu réagis
kanelbes ; كنلبس ; verbe ; - ; - ; je porte
l9oubbiyat ; القبّيات ; nom ; - ; - ; les pulls à capuche
yngrou ; ينڭرو ; verbe ; - ; - ; qu’ils râlent
ytchekkaw ; يتشكّاو ; verbe ; - ; - ; qu’ils se plaignent
l2afDal ; الأفضل ; nom ; - ; - ; le mieux
ma_derti ; ما درتي ; verbe ; - ; - ; tu n’as pas fait
kateb9a ; كتبقى ; verbe ; - ; - ; tu restes
ma_kat3ellemnach ; ما كتعلّمناش ; verbe ; - ; - ; elle ne nous apprend pas
ddyoun ; الديون ; nom ; - ; - ; les dettes
bel_fi3l ; بالفعل ; expression ; - ; - ; en effet, vraiment
l3aTifiya ; العاطفية ; adjectif ; - ; - ; émotionnel
l3amma ; العامّة ; adjectif ; - ; - ; général
2a3da2 ; أعداء ; nom ; - ; - ; ennemis
chab ; شابّ ; adjectif ; - ; - ; jeune
ma_kay3ejbekch ; ما كيعجبكش ; verbe ; - ; - ; ça ne te plaît pas
Tyabi ; طيابي ; nom ; tyab ; Tyab.طياب.r+i.ي.o ; ma cuisine
ma_kaychfe3ch ; ما كيشفعش ; verbe ; - ; - ; il n’excuse pas
''')
ec=u.ec
for r,t in [
(7924,"5aSSna lmousawat. || Nous avons besoin| de l’égalité."),
(12164,"chnahouwa ddewr lli kayl3eb lfenn f had lblad? || Quel est| le rôle| que| joue| l’art| dans| ce| pays ?"),
(12227,"kifach katt3amel m3a nnti9ad? || Comment| réagis-tu| à| la critique ?"),
(11997,"kifach katt3amel m3a tte7addiyat? || Comment| réagis-tu| face| aux défis ?"),
(9061,"kent kanelbes l9oubbiyat fach kent mourahi9. ||0,1 Je portais| des pulls à capuche| quand| j’étais| adolescent."),
(1589,"ma_3reftch 3lach chi nas charfin dima 5aSShoum yngrou w ytchekkaw bezzaf. || Je ne sais pas| pourquoi| certaines| personnes| âgées|6,5 doivent toujours| râler| et| se plaindre| autant."),
(7510,"houwa charef. || Il| est vieux."),
(7680,"mratou charfa. || Sa femme| est âgée."),
(1667,"bent Sghira 5eddama f_dar_l3ajaza? || Une fille| jeune| qui travaille| à la maison de retraite ?"),
(3862,"bghit n9ra kter 3la lkawkab, w kifach n9edrou nbeddlou ssoulouk dyalna l l2afDal. || Je veux| en apprendre| davantage| sur| la planète,| et| comment| nous pouvons| changer|10 notre |9comportement| en| mieux."),
(12056,"3emmrek ma_derti chi 3amal_tatawou3i? || As-tu déjà| fait| du| bénévolat ?"),
(5374,"dakchi 3lach hiya moumti3a l ga3 2afrad l3a2ila. || C’est| pour ça| que c’est| amusant| pour| tous| les membres| de la famille."),
(12016,"kifach kateb9a 2ijabi? || Comment| restes-tu| positif ?"),
(3828,"3lach ma_kat3ellemnach lmedrasa ssilbiyat dyal ddyoun? || Pourquoi|1,2 l’école ne nous apprend-elle pas| les mauvais côtés| des| dettes ?"),
(12040,"wach kat3ejbek lktaba? || Est-ce que| tu aimes| écrire ?"),
(8842,"TTyab houwa lhiwaya dyalou. || Cuisiner,| c’est|3 son |2passe-temps."),
(2691,"walakin hna, TTyab yemken ykoun mezyan bezzaf. || Mais| ici,| la cuisine| peut| être|6 très |5bonne."),
(9644,"ma_kay2etterch 3liya. ||0,1 Ça n’a pas d’effet sur moi."),
(104,"DDeghT bel_fi3l 2etter 3la l7ala l3aTifiya l3amma dyalek. || La pression|1 a vraiment|2 eu un effet| sur|7 ton |4état |5émotionnel |6général."),
(603,"lmakla y9der tkoun 3endha 2atar kbir 3la kifach kat7ess, f_rasek. || La nourriture| peut|2,3 avoir|5 un grand |4effet| sur| la façon dont| tu te sens,| tu le sais."),
(5116,"3endi Sou3oubat f nn3as. || J’ai| des difficultés| à| dormir."),
(9852,"ma_3endekch l7e99 tgles hna. ||0,1 Tu n’as pas le droit| de t’asseoir| ici."),
(8367,"l9raya ghadi_tebda ssimana jjaya. || Les cours|1 vont commencer| la semaine| prochaine."),
(12155,"kidayra l9raya f had lblad? || Comment sont| les études| dans| ce| pays ?"),
(12319,"3emmrek fekkerti kifach tTewwerna men 2a3da2 l S7ab? || As-tu déjà| réfléchi| à la façon dont| nous avons évolué,| d’| ennemis| à| amis ?"),
(5102,"choukran 3la lheDra. || Merci| pour| la discussion."),
(8845,"ma_kay3ejbekch Tyabi. || Tu n’aimes pas| ma cuisine."),
(1939,"mazal chab, walakin hadchi ma_kaychfe3ch lih 3la dik l2ananiya dyalou. || Il est encore| jeune,| mais| ça|4,5 ne l’excuse pas| de|7 cet |8égoïsme| à lui."),
]: ec(r,t)

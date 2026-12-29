from u54c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
lou7ou ; لوحو ; verbe ; nlou7 ; lou7.لوح.r+ou.و.o ; jette-le
ma_nghewwtouch ; ما نغوّتوش ; verbe ; b1-38-kanghewwet ; - ; ne crions pas
hi ; هي ; adverbe ; - ; - ; seulement
zbel ; زبل ; nom ; b1-52-zbel ; - ; ordures, n’importe quoi
mouss5a ; موسّخة ; adjectif ; a2-21-mousse5 ; mouss5.موسّخ.r+a.ة.s ; sale, au féminin
zad ; زاد ; verbe ; a2-17-zid ; - ; il a augmenté
taghayyour ; تغيّر ; nom ; - ; - ; changement
llista ; الليستا ; nom ; b1-41-lista ; l.ال.a+lista.ليستا.r ; la liste
ma_bghat ; ما بغات ; verbe ; - ; - ; elle n’a pas voulu
nnabatat ; النباتات ; nom ; nebta ; n.ال.a+nabatat.نباتات.r ; les plantes
ma_7eddek ; ما حدّك ; connecteur ; - ; - ; tant que tu es, puisque tu es
redd_balek ; ردّ بالك ; verbe ; - ; - ; fais attention
dewwez ; دوّز ; verbe ; a2-18-dewwezt ; - ; il a passé
chta ; شتا ; nom ; a1-13-chta ; - ; pluie
kaTTi7 ; كاطّيح ; verbe ; - ; ka.كا.p+TTi7.طّيح.r ; elle tombe
d5elna ; دخلنا ; verbe ; a2-22-d5el ; d5el.دخل.r+na.نا.s ; nous sommes entrés
talef ; تالف ; adjectif ; - ; - ; perdu
5emmel ; خمّل ; verbe ; - ; - ; il a nettoyé
5errej ; خرّج ; verbe ; - ; - ; il a sorti
kayfekker ; كيفكّر ; verbe ; a2-19-nfekker ; kay.كي.p+fekker.فكّر.r ; il pense
Terf ; طرف ; nom ; - ; - ; morceau
tbi3houm ; تبيعهم ; verbe ; - ; t.ت.p+bi3.بيع.r+houm.هم.o ; les vendre, avec « tu »
mouz3ij ; مزعج ; adjectif ; - ; - ; dérangeant
9echchabtou ; قشّابتو ; nom ; b1-51-9echchabtou-wes3a ; 9echchabt.قشّابت.r+ou.و.o ; sa tunique
9eTra ; قطرة ; nom ; - ; - ; goutte
kay7mel ; كيحمل ; verbe ; - ; kay.كي.p+7mel.حمل.r ; il déborde
sberdilat ; سبرديلات ; nom ; a2-31-sberdila ; sberdil.سبرديل.r+at.ات.s ; baskets
sspour ; السبور ; nom ; - ; s.ال.a+spour.سبور.r ; le sport
3enne9ni ; عنّقني ; verbe ; b1-42-3enne9 ; 3enne9.عنّق.r+ni.ني.o ; serre-moi dans tes bras
ghadi_nhebTou ; غادي نهبطو ; verbe ; - ; - ; nous allons descendre
ssalam ; السلام ; nom ; - ; s.ال.a+salam.سلام.r ; la paix
femmi ; فمّي ; nom ; a1-09-fomm ; femm.فمّ.r+i.ي.o ; ma bouche
ma_bghatch ; ما بغاتش ; verbe ; - ; - ; elle n’a pas voulu
Siyd ; صيد ; nom ; - ; - ; pêche
dourat ; دورات ; nom ; a2-30-doura ; - ; tours
dar_ta9a3oud ; دار التقاعد ; nom ; - ; - ; maison de retraite
terwa ; ثروة ; nom ; - ; - ; fortune
y5eSSni ; يخصّني ; verbe ; a1-16-5assni ; y.ي.p+5eSS.خصّ.r+ni.ني.o ; me falloir
nna9ech ; نناقش ; verbe ; b1-41-kanna9ech ; n.ن.p+na9ech.ناقش.r ; discuter, avec « je »
ntjem3ou ; نتجمعو ; verbe ; a2-32-kantjem3ou ; n.ن.p+tjem3.تجمع.r+ou.و.s ; nous réunir
ntferrjou ; نتفرّجو ; verbe ; a1-12-kantferrej ; n.ن.p+tferrj.تفرّج.r+ou.و.s ; regarder, avec « nous »
kay3ejbouna ; كيعجبونا ; verbe ; - ; kay.كي.p+3ejb.عجب.r+ou.و.s+na.نا.o ; ils nous plaisent
9eSbat ; قصبة ; nom ; a2-36-9esba ; - ; Kasba
tadla ; تادلة ; nom ; - ; - ; Tadla, une région du centre
lproudwi ; البرودوي ; nom ; - ; l.ال.a+proudwi.برودوي.r ; le produit
ghadi_ndebber ; غادي ندبّر ; verbe ; b1-40-debber ; - ; je vais me procurer
tahiya ; تا هي ; pronom ; - ; - ; elle aussi
youtoub ; يوتوب ; nom ; - ; - ; YouTube
5eddemna ; خدّمنا ; verbe ; - ; 5eddem.خدّم.r+na.نا.s ; nous avons utilisé
DDaSrin ; الضاصرين ; adjectif ; b1-53-daser ; D.ال.a+DaSr.ضاصر.r+in.ين.s ; insolents
kaykenniw ; كيكنّيو ; verbe ; - ; kay.كي.p+kenni.كنّي.r+w.و.s ; ils surnomment
kniyat ; كنيات ; nom ; - ; - ; surnoms
ma_9adrach ; ما قادراش ; expression ; - ; - ; je ne peux pas, au féminin
biDa ; بيضا ; adjectif ; - ; - ; blanche
9Soura ; قصورة ; nom ; - ; - ; châteaux
t5el3at ; تخلعات ; verbe ; - ; t5el3.تخلع.r+at.ات.s ; elle a pris peur
l3eTSa ; العطسة ; nom ; - ; l.ال.a+3eTSa.عطسة.r ; l’éternuement
biTa9at ; بطاقات ; nom ; - ; - ; cartes
''')
# 1
E(1,'qcm',C,'nlou7 berkasa','vocabulaire',"lou7 : jette. lberkasa : la benne de la rue.",p="lou7 zzbel f lberkasa. || Jette| les ordures| dans| la benne.",c=["Il y a une benne dans la rue.","Ne jette rien dans la rue.","Jette les ordures dans la benne."],b=2)
E(1,'trou',"Compléter : le plastique",'plastik','vocabulaire',"d lplastik : en plastique.",p="9er3a d lplastik. || Une bouteille| en| plastique.",s=2,d=['remla','lwse5'])
E(1,'transformation',"Même ordre, à la forme négative",'nlou7','negation',"Pour interdire : ma t…ch.",p="lou7 zzbel hna. || Jette| les ordures| ici.",r=["ma_tlou7ch zzbel hna. || Ne jette pas| les ordures| ici."])
E(1,'ordre',O,'n:au-lieu-de','ordre',"L’action, l’objet choisi, puis f blaSt et l’objet refusé.",p="chrit 9effa f_blaSt lmika. || J’ai acheté| un panier| à la place| du sac plastique.",o=[[2,3,0,1]])
E(1,'association',A,'mika plastik berkasa wse5 ndafa','vocabulaire',"nnDafa est le contraire de lwse5.",a=[('mika','sac plastique'),('plastik','plastique'),('berkasa','benne, bac à ordures (dans la rue)'),('wse5','saleté'),('ndafa','propreté')])
E(1,'trou',"Compléter : au lieu de",'n:au-lieu-de','vocabulaire',"Devant un verbe : f blaSt ma.",p="f_blaSt_ma tlou7ha, 3Tiha liya. || Au lieu de| la jeter,| donne-la|3 -moi.",s=0,d=['f_blaSt','f_blaStha'])
E(1,'conjugaison',"Conjuguer « protéger » au présent, avec « il »",'7ma/present','personne',"« Il » au présent : kay-…-i.",v=('7ma','present','3sm','affirmatif'),p="chkoun kay7mi lbi2a? || Qui| protège| l’environnement ?")
E(1,'saisie',W,'mika','vocabulaire',"ma bghitch lmika, puis 3endi 9effa.",e="Au marché, dis que tu ne veux pas de sac plastique, que tu as un panier. (un panier : 9effa)",r=["ma_bghitch lmika, 3endi 9effa. || Je ne veux pas| le sac plastique,| j’ai| un panier.","ma_bghitch mika, 3endi 9effa. || Je ne veux pas| de sac plastique,| j’ai| un panier.","la choukran, ma_bghitch lmika, 3endi 9effa. || Non| merci,| je ne veux pas| le sac plastique,| j’ai| un panier.","ma_bghitch lmika, 3endi l9effa. || Je ne veux pas| le sac plastique,| j’ai| le panier."])
E(1,'saisie',W,'nlou7','vocabulaire',"fin n9der, puis nlou7 zzbel.",e="Demande où tu peux jeter les ordures. (jeter, avec « je » : nlou7)",r=["fin n9der nlou7 zzbel? || Où| puis-je| jeter| les ordures ?","fin nlou7 zzbel? || Où| jeter| les ordures ?","3afak, fin n9der nlou7 zzbel? || S’il te plaît,| où| puis-je| jeter| les ordures ?","sme7_liya, fin n9der nlou7 zzbel? || Pardon,| où| puis-je| jeter| les ordures ?"])
E(1,'replique',Q,'n:au-lieu-de mika','vocabulaire',"Dire ce que tu préfères à la place.",x="L’épicier te tend un sac plastique : « ha lmika! » Tu préfères ton panier.",c=[("rremla s5ouna bezzaf! || Le sable| est|2 très |1chaud !",False,"Tu n’es pas à la plage."),("la choukran, 3endi 9effa f_blaStha. || Non| merci,| j’ai| un panier| à la place.",True,"Oui : tu refuses poliment et tu montres ton panier."),("lou7ha f l2arD! || Jette-la| par|2 terre !",False,"Ce n’est pas très écologique !")])
E(1,'saisie',R,'berkasa','vocabulaire',"f lberkasa, puis le lieu.",e="Un voisin demande : « fin nlou7 zzbel? » Réponds : « Dans la benne, devant l’immeuble. »",r=["f lberkasa, 9eddam l3imara. || Dans| la benne,| devant| l’immeuble.","lou7ou f lberkasa, 9eddam l3imara. || Jette-les| dans| la benne,| devant| l’immeuble.","f lberkasa lli 9eddam l3imara. || Dans| la benne| qui est| devant| l’immeuble.","lberkasa 9eddam l3imara. || La benne| est devant| l’immeuble."])
u.lecon(1,"Un dimanche avec l’association","parler des ordures et proposer un autre geste.",(0,3),['7ma mika plastik berkasa nlou7','wse5 ndafa f-blast'],"Repère ce qui suit f blaSt : un nom, ou bien ma et un verbe.",'au-lieu-de-p-1 au-lieu-de-p-3 au-lieu-de-p-4',
 ("« Au lieu de la jeter » se dit :",["f blaSt tlou7ha","f blaSt ma tlou7ha","f blaSt ma katlou7ha"],1,"Devant un verbe : f blaSt ma, puis la forme courte."),'au-lieu-de',"Refuser un sac plastique au marché.")
# 2
E(2,'qcm',C,'n:de-plus-en-plus','vocabulaire',"ghadi w kayne9S : il va, et il diminue.",p="lma ghadi w kayne9S. || L’eau|1,2,3 diminue de plus en plus.",c=["L’eau diminue de plus en plus.","L’eau va bientôt revenir.","Il n’y a jamais eu d’eau."],b=0)
E(2,'trou',"Compléter : la sécheresse",'jfaf','vocabulaire',"jjfaf : quand il ne pleut pas pendant longtemps.",p="jjfaf S3ib 3la lfella7. || La sécheresse| est dure| pour| le paysan.",s=0,d=['lfayaDan','lma3mel'])
E(2,'transformation',"Même phrase, mais l’eau diminue",'n:de-plus-en-plus','vocabulaire',"kayzid, « il augmente » ; kayne9S, « il diminue ».",p="lma ghadi w kayzid. || L’eau|1,2,3 augmente de plus en plus.",r=["lma ghadi w kayne9S. || L’eau|1,2,3 diminue de plus en plus."])
E(2,'ordre',O,'n:de-plus-en-plus','ordre',"Le sujet, ghadi w kayzid, puis le lieu.",p="ttalawwout ghadi w kayzid f lmdina. || La pollution|1,2,3 augmente de plus en plus| dans| la ville.",o=[[4,5,0,1,2,3]])
E(2,'association',A,'bi2a talawwout jfaf fayadan mouna5','vocabulaire',"jjfaf : trop peu d’eau ; lfayaDan : trop d’eau.",a=[('bi2a','environnement'),('talawwout','pollution'),('jfaf','sécheresse'),('fayadan','inondation'),('mouna5','climat')])
E(2,'conjugaison',"Conjuguer « planter » au futur, avec « nous »",'zre3/futur','personne',"« Nous » au futur : ghadi n-…-ou.",v=('zre3','futur','1p','affirmatif'),p="ghadi_nzer3ou 3echra d chchejrat. || Nous allons planter| dix|2,3 arbres.")
E(2,'trou',"Compléter : grandit",'n:de-plus-en-plus','accord',"lmdina est féminin : ghadya w katkber.",p="lmdina ghadya w katkber. || La ville|1,2,3 grandit de plus en plus.",s=3,d=['kaykber','kaykebrou'])
E(2,'saisie',W,'n:de-plus-en-plus','vocabulaire',"SSehd, puis ghadi w kayzid.",e="Dis que la chaleur augmente de plus en plus. (la chaleur : SSehd)",r=["SSehd ghadi w kayzid. || La chaleur|1,2,3 augmente de plus en plus.","SSehd kayzid koul_3am. || La chaleur| augmente| chaque année.","SSehd kayzid koul_nhar. || La chaleur| augmente| chaque jour.","SSehd ghadi w kayzid koul_3am. || La chaleur|1,2,3 augmente de plus en plus| chaque année."])
E(2,'saisie',W,'zre3/passe','personne',"zre3t, puis ne3na3 f lbalkoun.",e="Dis que tu as planté de la menthe sur le balcon. (de la menthe : ne3na3)",r=["zre3t ne3na3 f lbalkoun. || J’ai planté| de la menthe| sur| le balcon.","zre3t nne3na3 f lbalkoun. || J’ai planté| de la menthe| sur| le balcon.","ana zre3t ne3na3 f lbalkoun. || Moi,| j’ai planté| de la menthe| sur| le balcon.","f lbalkoun zre3t ne3na3. || Sur| le balcon,| j’ai planté| de la menthe."])
E(2,'replique',Q,'jfaf n:de-plus-en-plus','vocabulaire',"Répondre par une observation du même genre.",x="Un paysan te dit : « had l3am, chchta 9lila. »",c=[("koul_wa7ed jab sTel. || Chacun| a apporté| un seau.",False,"Ce n’est pas la question."),("chrit pikala kahraba2iya. || J’ai acheté| un vélo| électrique.",False,"Cela n’a rien à voir."),("iyeh, w lwad ghadi w kaynchef. || Oui,| et| la rivière|3,4,5 s’assèche de plus en plus.",True,"Oui : tu as compris qu’il parle de la sécheresse.")])
E(2,'saisie',R,'n:de-plus-en-plus','accord',"iyeh, puis ghadya w katkber.",e="On te demande : « wach lmdina tbeddlat? » Réponds : « Oui, elle grandit de plus en plus. »",r=["iyeh, ghadya w katkber. || Oui,|1,2,3 elle grandit de plus en plus.","iyeh, lmdina ghadya w katkber. || Oui,| la ville|2,3,4 grandit de plus en plus.","iyeh, tbeddlat, ghadya w katkber. || Oui,| elle a changé,|2,3,4 elle grandit de plus en plus."])
u.lecon(2,"Avant, c’était un jardin","dire ce qui augmente et ce qui diminue.",(4,7),['zre3 bi2a talawwout mouna5','jfaf fayadan'],"Repère les deux verbes : le premier dit que cela continue, le second dit ce qui change.",'de-plus-en-plus-p-1 de-plus-en-plus-p-2 de-plus-en-plus-p-3',
 ("« La ville grandit de plus en plus » se dit :",["lmdina ghadya w katkber","lmdina ghadi w kaykber","lmdina ghadi tkber"],0,"lmdina est féminin : les deux verbes s’accordent."),'de-plus-en-plus',"Comparer hier et aujourd’hui.")
# 3
E(3,'qcm',C,'n:chacun','vocabulaire',"koul wa7ed + forme courte : que chacun…",p="koul_wa7ed ya5oud nebta. || Que chacun| prenne| une plante.",c=["Tout le monde a une plante.","Que chacun prenne une plante.","Il n’y a qu’une plante."],b=1)
E(3,'trou',"Compléter : ne gaspille pas",'kandeyye3','negation',"ma tDeyye3ch : ne gaspille pas.",p="ma_tDeyye3ch lma! || Ne gaspille pas| l’eau !",s=0,d=['ma_tlou7ch','kanDeyye3'])
E(3,'transformation',"Même phrase, avec « chacune »",'n:chacun','accord',"Au féminin : koul we7da jabet.",p="koul_wa7ed jab 9effa. || Chacun| a apporté| un panier.",r=["koul_we7da jabet 9effa. || Chacune| a apporté| un panier."])
E(3,'ordre',O,'n:chacun','ordre',"koul wa7ed, l’action, l’objet, puis « ses ».",p="koul_wa7ed yjme3 zzbel dyalou. || Que chacun| ramasse|3 ses |2ordures.")
E(3,'association',A,'jem3iya kandeyye3 nebta gazoun koul-wa7ed','vocabulaire',"nebta : une plante ; lgazoun : l’herbe d’un jardin.",a=[('jem3iya','association'),('kandeyye3','je gaspille, je perds (du temps, de l’eau)'),('nebta','plante'),('gazoun','pelouse, gazon'),('koul-wa7ed','chacun')])
E(3,'trou',"Compléter : la pelouse",'gazoun','vocabulaire',"lgazoun : l’herbe courte des jardins.",p="mamnou3 tgles fou9 lgazoun. || Il est interdit| de t’asseoir| sur| la pelouse.",s=3,d=['lmouja','ljem3iya'])
E(3,'conjugaison',"Conjuguer « protéger » à la forme courte, avec « nous »",'7ma/forme_courte','personne',"« Nous » : n-…-iw.",v=('7ma','forme_courte','1p','affirmatif'),p="5aSSna n7miw lb7er. || Nous devons| protéger| la mer.")
E(3,'saisie',W,'kandeyye3','negation',"ma tDeyye3ch, puis lma.",e="Ton fils laisse couler l’eau. Dis-lui : « Ne gaspille pas l’eau ! » (tu gaspilles : katDeyye3)",r=["ma_tDeyye3ch lma! || Ne gaspille pas| l’eau !","ma_tDeyye3ch lma, a weldi! || Ne gaspille pas| l’eau,|2,3 mon fils !","3afak, ma_tDeyye3ch lma! || S’il te plaît,| ne gaspille pas| l’eau !","ma_tb9ach tDeyye3 lma! || Arrête| de gaspiller| l’eau !"])
E(3,'saisie',W,'n:chacun','accord',"koul wa7ed, jab au singulier, puis sTel.",e="Raconte : « Chacun a apporté un seau. » (il a apporté : jab)",r=["koul_wa7ed jab sTel. || Chacun| a apporté| un seau.","koul_wa7ed jab m3ah sTel. || Chacun| a apporté|2 avec lui| un seau.","koul_wa7ed jab wa7ed ssTel. || Chacun| a apporté|2,3 un seau.","koul_wa7ed jab sTel dyalou. || Chacun| a apporté|3 son |2seau."])
E(3,'replique',Q,'n:chacun zre3','vocabulaire',"Distribuer le travail avec koul wa7ed.",x="Vous êtes dix, et il y a dix petits arbres à planter. Salma demande : « kifach ndirou? »",c=[("koul_wa7ed ya5oud chejra w yzre3ha. || Que chacun| prenne| un arbre| et| le plante.",True,"Oui : un arbre par personne."),("bnaw ma3mel f_blaSt lghaba. || Ils ont construit| une usine| à la place| de la forêt.",False,"Tu parles d’un autre problème."),("mamnou3 tgles fou9 lgazoun. || Il est interdit| de t’asseoir| sur| la pelouse.",False,"Personne n’est assis.")])
E(3,'saisie',R,'jem3iya','vocabulaire',"iyeh, d5elt l, puis jem3iya.",e="On te demande : « wach nta f chi jem3iya? » Réponds : « Oui, dans une association qui protège l’environnement. » (qui protège : kat7mi)",r=["iyeh, f jem3iya kat7mi lbi2a. || Oui,| dans| une association| qui protège| l’environnement.","iyeh, ana f jem3iya kat7mi lbi2a. || Oui,| je suis| dans| une association| qui protège| l’environnement.","iyeh, f wa7ed ljem3iya kat7mi lbi2a. || Oui,| dans|2,3 une association| qui protège| l’environnement.","iyeh, d5elt l jem3iya kat7mi lbi2a. || Oui,| je suis entré| dans| une association| qui protège| l’environnement."])
u.lecon(3,"Que chacun prenne une plante","répartir les tâches et parler d’économie d’eau.",(8,11),['jem3iya kandeyye3 koul-wa7ed','nebta gazoun'],"Repère le verbe après koul wa7ed : est-il au singulier ou au pluriel ?",'chacun-p-1 chacun-p-2 chacun-p-4',
 ("« Que chacun prenne une plante » se dit :",["koul wa7ed ya5dou nebta","koulchi 5da nebta","koul wa7ed ya5oud nebta"],2,"koul wa7ed est au singulier : ya5oud."),'chacun',"Organiser une matinée de plantation.")
# 4
E(4,'qcm',C,'t9ada','vocabulaire',"t9ada : c’est fini, il n’en reste plus.",p="l5oubz t9ada, nzel tchri. ||0 Le pain,|1 il n’y en a plus,| descends| en acheter.",c=["Il n’y a plus de pain, descends en acheter.","Le pain est prêt, descends manger.","Le pain est cher, n’en achète pas."],b=0)
E(4,'trou',"Compléter : la fumée",'dou55an','vocabulaire',"ddou55an sort d’une cheminée ou d’un feu.",p="mnin jay had ddou55an? || D’où| vient| cette| fumée ?",s=3,d=['zzelzal','l5aTar'])
E(4,'transformation',"Même question, à plusieurs personnes",'zre3/passe','personne',"« Vous » au passé : -tou.",p="chnou zre3ti f jjerda? || Qu’|1 as-tu planté| dans| le jardin ?",r=["chnou zre3tou f jjerda? || Qu’|1 avez-vous planté| dans| le jardin ?"])
E(4,'ordre',O,'ma3mel','ordre',"Le sujet, « travaille », puis le lieu.",p="5ouya 5eddam f ma3mel. || Mon frère| travaille| dans| une usine.",o=[[2,3,1,0],[2,3,0,1],[1,0,2,3]])
E(4,'association',A,'ma3mel dou55an 7acharat ntneffes t9ada','vocabulaire',"La fumée empêche de bien respirer.",a=[('ma3mel','usine'),('dou55an','fumée'),('7acharat','insectes'),('ntneffes','respirer (avec « je »)'),('t9ada','il est épuisé, il n’y en a plus')])
E(4,'trou',"Compléter : les insectes",'7acharat','vocabulaire',"l7acharat est un pluriel.",p="f SSif, l7acharat kaykounou bezzaf. || En| été,| les insectes| sont| nombreux.",s=2,d=['rremla','nnebta'])
E(4,'conjugaison',"Conjuguer « protéger » au passé, avec « il »",'7ma/passe','personne',"« Il » au passé : la forme de base, 7ma.",v=('7ma','passe','3sm','affirmatif'),p="l7iT 7ma ddar men lma. || Le mur| a protégé| la maison| de| l’eau.")
E(4,'saisie',W,'ntneffes','vocabulaire',"ma n9derch, puis ntneffes.",e="Il y a trop de fumée. Dis : « Je ne peux pas respirer. » (je ne peux pas : ma n9derch)",r=["ma_n9derch ntneffes. || Je ne peux pas| respirer.","ma_n9derch ntneffes mezyan. || Je ne peux pas|2 bien |1respirer.","ma_kan9derch ntneffes. || Je ne peux pas| respirer.","ma_9aderch ntneffes. || Je ne peux pas| respirer.","ma_9adrach ntneffes. || Je ne peux pas| respirer.","ma_n9derch ntneffes hna. || Je ne peux pas| respirer| ici."])
E(4,'saisie',W,'t9ada','vocabulaire',"lma, puis t9ada.",e="Tu ouvres la dernière bouteille : elle est vide. Dis : « Il n’y a plus d’eau. » (il n’y en a plus : t9ada)",r=["lma t9ada. ||1 Il n’y a plus |0d’eau.","t9ada lma. || Il n’y a plus| d’eau.","ma_b9ach lma. || Il n’y a plus| d’eau.","t9ada liya lma. ||0,1 Je n’ai plus| d’eau.","ma_b9a lma. || Il n’y a plus| d’eau.","ma_kaynch lma. || Il n’y a pas| d’eau.","rah lma t9ada. ||0,2 Il n’y a plus|1 d’eau."])
E(4,'replique',Q,'dou55an ma3mel','vocabulaire',"Expliquer d’où vient le problème.",x="Ton amie tousse et demande : « mnin jay had ddou55an? »",c=[("l5oubz t9ada. ||0 Le pain,|1 il n’y en a plus.",False,"Elle ne parle pas de pain."),("men lma3mel. sedd chcherjem! || De| l’usine.| Ferme| la fenêtre !",True,"Oui : tu réponds, et tu proposes un geste."),("koul_dar 3endha chejra. || Chaque maison| a| un arbre.",False,"Un arbre ne fait pas de fumée.")])
E(4,'saisie',R,'t9ada','vocabulaire',"la, puis t9ada ou ma b9a walou.",e="Salma demande : « wach ba9i kayn lma f ssToula? » Réponds : « Non, il n’y en a plus. »",r=["la, t9ada. || Non,| il n’y en a plus.","la, lma t9ada. || Non,|2 il n’y a plus |1d’eau.","la, ma_b9a walou. || Non,|1 il ne reste |2rien.","la, ma_b9ach lma. || Non,| il n’y a plus| d’eau.","la, ma_b9ach. || Non,| il n’y en a plus."])
u.lecon(4,"Il n’y a plus d’eau","dire qu’une chose est finie et parler de l’air que l’on respire.",(12,15),['t9ada ntneffes dou55an','ma3mel 7acharat'],"Repère le mot placé juste après koul : a-t-il un article ?",'chacun-p-5 chacun-p-6 chacun-p-8',
 ("« Chaque jour » se dit :",["koul nnhar","koul nhar","nnhar koulou"],1,"Après koul, « chaque », le nom n’a pas d’article. nnhar koulou : « toute la journée »."),'chacun',"Partager ce qui reste.")
# 5
E(5,'qcm',C,'kay5esser','vocabulaire',"kay5esser : il abîme, il détruit.",p="lplastik kay5esser lb7er. || Le plastique| détruit| la mer.",c=["La mer rejette le plastique.","On a perdu le plastique dans la mer.","Le plastique détruit la mer."],b=2)
E(5,'trou',"Compléter : le sable",'remla','vocabulaire',"rremla : on marche dessus à la plage.",p="rremla s5ouna bezzaf! || Le sable| est|2 très |1chaud !",s=0,d=['nnDafa','ttalawwout'])
E(5,'transformation',"Dire la même chose avec « au lieu de crier »",'n:au-lieu-de','temps',"f blaSt ma, puis la forme courte : nghewwtou.",p="ma_nghewwtouch, yallah nn99iw! || Ne crions pas,| allons| nettoyer !",r=["f_blaSt_ma nghewwtou, yallah nn99iw! || Au lieu de| crier,| allons| nettoyer !"])
E(5,'ordre',O,'mouja','ordre',"Le verbe vient d’abord, puis « une grosse vague ».",p="jat wa7ed lmouja kbira! ||1,2 Une |3grosse |2vague|0 est arrivée !",o=[[1,2,3,0]])
E(5,'association',A,'remla mouja zelzal 5atar chemsi','vocabulaire',"chemsi vient de chemch, « soleil ».",a=[('remla','sable'),('mouja','vague'),('zelzal','tremblement de terre'),('5atar','danger'),('chemsi','solaire')])
E(5,'conjugaison',"Conjuguer « planter » au présent, avec « il »",'zre3/present','personne',"« Il » au présent : kay-.",v=('zre3','present','3sm','affirmatif'),p="lfella7 kayzre3 lgme7. || Le paysan| sème| du blé.")
E(5,'trou',"Compléter : électrique",'kahraba2i','accord',"pikala est féminin : kahraba2iya.",p="chrit pikala kahraba2iya. || J’ai acheté| un vélo| électrique.",s=2,d=['kahraba2i','chemsi'])
E(5,'saisie',W,'zelzal','vocabulaire',"7essina b, puis zzelzal f llil.",e="Raconte : « Nous avons senti le tremblement de terre la nuit. » (nous avons senti : 7essina b)",r=["7essina b zzelzal f llil. || Nous avons senti|1,2 le tremblement de terre| la|4 nuit.","f llil 7essina b zzelzal. || La|1 nuit,| nous avons senti|3,4 le tremblement de terre.","7essina f llil b zzelzal. || Nous avons senti| la|2 nuit|3,4 le tremblement de terre.","7essina b zzelzal b llil. || Nous avons senti|1,2 le tremblement de terre| la|4 nuit.","7essina b zzelzal. || Nous avons senti|1,2 le tremblement de terre.","7na 7essina b zzelzal f llil. || Nous,| nous avons senti|2,3 le tremblement de terre| la|5 nuit."])
E(5,'saisie',W,'n:au-lieu-de','temps',"f blaSt ma tji, puis aji f lpikala.",e="Conseille à un ami : « Au lieu de venir en voiture, viens à vélo. » (venir, avec « tu » : tji)",r=["f_blaSt_ma tji f TToumoubil, aji f lpikala. || Au lieu de| venir| en| voiture,| viens| à| vélo.","aji f lpikala f_blaSt_ma tji f TToumoubil. || Viens| à| vélo| au lieu de| venir| en| voiture.","aji f lpikala f_blaSt TToumoubil. || Viens| à| vélo| à la place| de la voiture.","aji b lpikala f_blaSt TToumoubil. || Viens| à| vélo| à la place| de la voiture.","f_blaSt_ma tji b TToumoubil, aji b lpikala. || Au lieu de| venir| en| voiture,| viens| à| vélo.","f_blaSt_ma tji b TToumoubil, aji f lpikala. || Au lieu de| venir| en| voiture,| viens| à| vélo.","f_blaSt_ma tji f TToumoubil, aji b lpikala. || Au lieu de| venir| en| voiture,| viens| à| vélo.","aji b lpikala f_blaSt_ma tji b TToumoubil. || Viens| à| vélo| au lieu de| venir| en| voiture.","aji f lpikala f_blaSt_ma tji b TToumoubil. || Viens| à| vélo| au lieu de| venir| en| voiture.","aji b lpikala f_blaSt_ma tji f TToumoubil. || Viens| à| vélo| au lieu de| venir| en| voiture."])
E(5,'replique',Q,'5atar mouja','vocabulaire',"Prévenir d’un danger, et dire pourquoi.",x="À la plage, un enfant veut nager. La mer est très agitée.",c=[("lmouja kbira, 5aTar 3lik! || La vague| est grosse,| c’est dangereux| pour toi !",True,"Oui : tu expliques le danger."),("TTa9a chchemsiya mezyana. || L’énergie| solaire| est bonne.",False,"C’est vrai, mais il risque de se noyer !"),("lou7 zzbel f lberkasa. || Jette| les ordures| dans| la benne.",False,"Ce n’est pas le danger du moment.")])
E(5,'saisie',R,'kay5esser','vocabulaire',"7it, puis lplastik kay5esser lb7er.",e="Un enfant demande : « 3lach mamnou3 nlou7 lplastik hna? » Réponds : « Parce que le plastique détruit la mer. »",r=["7it lplastik kay5esser lb7er. || Parce que| le plastique| détruit| la mer.","7it kay5esser lb7er. || Parce qu’|1 il détruit| la mer.","lplastik kay5esser lb7er. || Le plastique| détruit| la mer.","7it lplastik kay5esser lbi2a. || Parce que| le plastique| détruit| l’environnement."])
u.lecon(5,"La plante qui ne boit pas","expliquer ce qui abîme la nature et proposer mieux.",(16,19),['kay5esser remla mouja','5atar zelzal chemsi kahraba2i'],"Repère ce que l’on refuse et ce que l’on propose à la place.",'au-lieu-de-p-6 au-lieu-de-p-9 au-lieu-de-p-7',
 ("« À la place du sac plastique » se dit :",["f blaSa lmika","f blaSt ma lmika","f blaSt lmika"],2,"Devant un nom : f blaSt, sans ma."),'au-lieu-de',"Proposer un geste plus propre.",True)
ec=u.ec
for r,t in [
(994,"smou7at, SifeTt misaj b lghalaT. hi zbel! || Pardon,| j’ai envoyé| un message|3,4 par erreur.|5,6 C’est n’importe quoi !"),
(11401,"ch7al mouss5a had TTabla! || Comme| elle est sale,| cette| table !"),
(12172,"kifach nnas hna kay7tarmou TTabi3a? || Comment| les gens| d’ici| respectent-ils| la nature ?"),
(5513,"imkan zad talawwout? || Peut-être que|2 la pollution |1a augmenté ?"),
(5514,"taghayyour lmouna5. || Le changement| climatique."),
(5066,"ma_kan7melch TbaSel dyal plastik. || Je déteste| les assiettes| en| plastique."),
(5063,"n9edrou nchriw TbaSel d plastik. hadchi sahel, wella la? || Nous pouvons| acheter| des assiettes| en| plastique.| C’est| facile,| ou| non ?"),
(11264,"wach 5aTar l3ouman hna? || Est-ce que|1 c’est dangereux| de nager| ici ?"),
(11265,"la, machi 5aTar. || Non,|1 ce n’est pas |2dangereux."),
(9932,"ma_tDeyye3ch we9tek. || Ne perds pas| ton temps."),
(8578,"kayDeyye3 liya we9ti. || Il me fait perdre|1,2 mon temps."),
(9902,"ma_9aderch ntneffes. || Je n’arrive pas| à respirer."),
(1044,"had llista ga3 ma_bghat t9ada. || Cette| liste|3,4,2 ne finit jamais."),
(1518,"t9ada liya l5oubz w mcha l7al. ||0,1 Je n’ai plus de| pain,| et|4,5 il se fait tard."),
(7646,"kanzre3 nnabatat. || Je plante| des plantes."),
(380,"3endi chwiya d lma ila bghiti. || J’ai| un peu| d’|3 eau| si| tu veux."),
(1006,"3ad zid, ma_kaynch lma. ||0,1 En plus,| il n’y a pas| d’eau."),
(1344,"bghit chwiya d lma, 3afak. || Je veux| un peu| d’|3 eau,| s’il te plaît."),
(1909,"walakin, ma_7eddek hna, t9der tmchi tjib liya kas dyal lma? || Mais,| puisque tu es| là,| peux-tu| aller|6 me |5chercher| un verre| d’| eau ?"),
(7789,"lb7er 5aTir. || La mer| est dangereuse."),
(7790,"redd_balek f lb7er. || Fais attention| à| la mer."),
(8764,"dewwez nhar kamel f lb7er. || Il a passé|2 toute |1la journée| à| la mer."),
(8777,"kanfeDDel lb7er 3la lapisin. || Je préfère| la mer| à| la piscine."),
(2467,"chta kaTTi7. || La pluie| tombe."),
(6989,"imkan tl9a lwad. || Peut-être| trouveras-tu| la rivière."),
(8668,"l7ayawanat kay3ichou f lghaba. || Les animaux| vivent| dans| la forêt."),
(1060,"3zaz 3liya l7ayawanat! ||0,1 J’aime beaucoup| les animaux !"),
(5621,"wach 3refti imta d5elna l lghaba? || Est-ce que| tu sais| quand| nous sommes entrés| dans| la forêt ?"),
(3286,"ana talef f lghaba, ma_3reftch ach w9e3. || Je| suis perdu| dans| la forêt,| je ne sais pas| ce qui| s’est passé."),
(8459,"5emmel bitou. || Il a nettoyé| sa chambre."),
(8364,"5errej m3ah zzbel. || Il a sorti|2 les ordures|1 avec lui."),
(7882,"ana n9i. || Je| suis propre."),
(8986,"wach yeddik n9iya? || Est-ce que| ta main| est propre ?"),
(1710,"bghit chchemch. || Je veux| du soleil."),
(8186,"koul_wa7ed kifach kayfekker. || Chacun|1,2 pense à sa façon."),
(985,"wach imken na5oud Terf d ll7em f_blaStha? || Est-ce que| je peux| prendre| un morceau| de| viande| à la place ?"),
(1744,"bghiti njib chi 7aja 5ra f_blaStha? || Tu veux| que j’apporte|3,2,4 autre chose| à la place ?"),
(3635,"5aSSek tbi3houm f_blaSt dakchi. || Tu dois| les vendre| à la place| de cela."),
(5175,"ah, hadchi ghadi w kaywelli mouz3ij bezzaf. || Ah,| ça|2,3,4 devient de plus en plus|5,6 dérangeant."),
(10459,"nhar 3la nhar. || De jour| en| jour."),
(574,"9echchabtou was3a! ||0,1 Il a le sens de l’humour !"),
(11287,"9eTra b 9eTra kay7mel lwad. || Goutte| à| goutte,|4 la rivière |3déborde."),
(7380,"koun kounti f_blaSti. ||0,1 Si tu étais| à ma place."),
(547,"wach hadouk kanou sberdilat d sspour? || Est-ce que| c’|2 étaient| des baskets| de| sport ?"),
(229,"3enne9ni mezyan, w rah ghadi_nhebTou b ssalam mejmou3in. || Serre-moi| fort,| et|3,4 nous atterrirons|7 ensemble|5,6 sans danger."),
(9358,"3endi s5ana f femmi, ma_bghatch tebra. || J’ai| un bouton de fièvre| à| la bouche,| il ne veut pas| guérir."),
(3540,"Siyd f lb7er, dourat b lflouka? || De la pêche| en| mer,| des tours| en| barque ?"),
(11768,"lbes wa7ed lkousTim l l7efla. || Il a mis|1,2 un costume| pour| la fête."),
(9462,"wret terwa. || Il a hérité| d’une fortune."),
(4145,"ghadi y5eSSni ndir ijtima3 bach nna9ech hadchi. ||0,1 Je devrai| faire| une réunion| pour| discuter| de ça."),
(12288,"yallah ntjem3ou ntferrjou f ga3 l2aflam l9dam lli kay3ejbouna. || Allez,| réunissons-nous|2,3 pour regarder| tous| les films| anciens| que| nous aimons."),
(10547,"sir_w_aji. || Va-et-vient."),
(2169,"ch7al hada bach nta f 9eSbat tadla? ||0,1,2 Depuis combien de temps| es-tu| à|5 Kasba| Tadla ?"),
(11884,"ttaman kan houwa hadak m3a lkalite d lproudwi. || Le prix| était|2,3 correct| pour| la qualité| du| produit."),
(2875,"ghadi_ndebber 3la 7elwa tahiya. ||0,1 Je vais prendre| un gâteau| aussi."),
(479,"w hadchi mou7rij, 7it ana lli mkellef b DDou l7mer. || Et| c’|2 est gênant,| parce que| c’est moi| qui| suis chargé|7 du|8 feu| rouge."),
(4192,"tferrej f youtoub, w tsme3 rradyou, hadou sahlin. ||0,1 Regarder| YouTube,|3,4 écouter| la radio,| c’est| facile."),
(184,"kayban_liya hadi hiya lmerra lewla lli 5eddemna fiha had ll3iba. || Je crois que| c’|2 est|4 la première |3fois| que|6,7 nous utilisons| ce| truc."),
(3615,"moura ssansour, 5aSSni nmchi l lbirou dyali bach nTbe3 biTa9at jdida. || Après| l’ascenseur,| je dois| aller| à|6 mon |5bureau| pour| imprimer|10 de nouvelles |9cartes."),
(8778,"rremla kant biDa. || Le sable| était| blanc."),
(11864,"ddrari SSghar bnaw 9Soura dyal rremla f lb7er. ||1 Les petits |0enfants|2 ont construit| des châteaux| de| sable| à| la mer."),
(11772,"t5el3at m3a zzelzal. || Elle a pris peur| avec| le tremblement de terre."),
(9378,"ddou55an jab lih l3eTSa. || La fumée|1,2 l’a fait|3 éternuer."),
(3886,"rah Darouri n7afDou 3la nnDafa. ||0,1 Il est indispensable|2,3 de préserver| la propreté."),
(5469,"ddrari DDaSrin kaykenniw 3lih kniyat. || Les garçons| insolents|2,3 lui donnent| des surnoms."),
]: ec(r,t)

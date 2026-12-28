from u50c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:des-que','temps',"ghir + forme courte : « dès que ».",p="ghir{dès_que#connecteur} nsali, n3eyyeT lik. || Dès que| je finis,|2,3 je t’appelle.",c=["Je n’ai pas fini, rappelle-moi.","Je finis seulement demain.","Dès que je finis, je t’appelle."],b=2)
E(1,'qcm',C,'n:avoir-faim','vocabulaire',"fiya jjou3 : j’ai faim. fiya l3Tech : j’ai soif.",p="fiya jjou3 w fiya l3Tech. ||0,1 J’ai faim| et|3,4 j’ai soif.",c=["J’ai faim et j’ai soif.","J’ai mal au ventre et à la tête.","J’ai froid et j’ai sommeil."],b=0)
E(1,'trou',"Compléter : la soif",'3tech','vocabulaire',"l3Tech : la soif. jjou3 : la faim.",p="lmakla lmal7a katjib l3Tech. || La nourriture| salée| donne| soif.",s=3,d=['TTa9a','jjou3'])
E(1,'transformation',"Dire la même chose de Salma",'n:avoir-faim','personne',"« Elle » : fiha.",p="karim fih jjou3. || Karim|1,2 a faim.",r=["salma fiha jjou3. || Salma|1,2 a faim."])
E(1,'ordre',O,'sam/forme_courte','ordre',"Le verbe « vouloir », l’action, la durée, puis avec qui.",p="bghit nSoum nhar wa7ed m3akoum. || Je veux| jeûner|3 un |2jour| avec vous.",o=[[0,1,4,2,3],[2,3,0,1,4]])
E(1,'association',"Relier chaque mot à son sens",'jou3 3tech ta9a mse5se5 mouslim','vocabulaire',"mse5se5 est plus fort que 3eyyan, « fatigué ».",a=[('jou3','faim'),('3tech','soif'),('ta9a','énergie'),('mse5se5','épuisé'),('mouslim','musulman')])
E(1,'trou',"Compléter : je jeûne",'sam/present','personne',"« Je » au présent : kan-.",p="kanSoum m3a S7abi. || Je jeûne| avec| mes amis.",s=0,d=['kaySoum','katSoum'])
E(1,'trou',"Compléter : épuisée",'mse5se5','accord',"« Ma sœur » : féminin, mse5s5a.",p="5ti mse5s5a lyoum. || Ma sœur| est épuisée| aujourd’hui.",s=1,d=['mse5se5','mse5s5in'])
E(1,'saisie',W,'n:avoir-faim','vocabulaire',"fiya, puis jjou3 et bezzaf.",e="Dis que tu as très faim. (la faim : jjou3)",r=["fiya jjou3 bezzaf. ||0,1 J’ai| très |0faim.","ana fiya jjou3 bezzaf. || Moi,|1,2 j’ai| très |1faim.","ana ji3an bezzaf. || J’ai|2 très |1faim.","fiya bezzaf d jjou3. ||0,3 J’ai|1 très |3,2 faim.","ji3an bezzaf. || 1Très |0faim.","ana ji3ana bezzaf. || J’ai|2 très |1faim."])
E(1,'saisie',W,'ta9a','negation',"ma 3endich : je n’ai pas.",e="Dis que tu n’as pas d’énergie aujourd’hui. (l’énergie : TTa9a)",r=["ma_3endich TTa9a lyoum. || Je n’ai pas| d’énergie| aujourd’hui.","lyoum ma_3endich TTa9a. || Aujourd’hui,| je n’ai pas| d’énergie.","ma_fiyach TTa9a lyoum. || Je n’ai pas| d’énergie| aujourd’hui.","lyoum ma_fiyach TTa9a. || Aujourd’hui,| je n’ai pas| d’énergie."])
E(1,'replique',Q,'mse5se5 sam/passe','vocabulaire',"Encourager quelqu’un qui jeûne.",x="Ton ami jeûne pour la première fois. Il est six heures du soir et il te dit : « ana mse5se5. »",c=[("Sber chwiya, 9rib yedden! || Patiente| un peu,| c’est presque| l’heure de l’appel à la prière !",True,"Oui : tu l’encourages, la fin est proche."),("aji nchrebou 9ahwa daba. || Viens| boire| un café| maintenant.",False,"Il jeûne : ce serait maladroit."),("3gezt n5rej. || J’ai la flemme| de sortir.",False,"Tu parles de toi, pas de lui.")])
E(1,'saisie',R,'sam/passe','personne',"iyeh, puis Semt : « j’ai jeûné ».",e="On te demande : « wach Semti lbare7? » Réponds que oui, tu as jeûné un jour. (un jour : nhar wa7ed)",r=["iyeh, Semt nhar wa7ed. || Oui,| j’ai jeûné|3 un |2jour.","Semt nhar wa7ed. || J’ai jeûné|2 un |1jour.","iyeh, Semt lbare7. || Oui,| j’ai jeûné| hier.","iyeh, Semt wa7ed_nnhar. || Oui,| j’ai jeûné| un jour.","iyeh, Semt ghir nhar wa7ed. || Oui,| j’ai jeûné| seulement|4 un |3jour."])
u.lecon(1,"Le visage pâle d’Adam","dire que l’on a faim, soif ou sommeil.",(0,3),['jou3 3tech sam','ta9a mse5se5 mouslim'],"Repère qui a soif, à qui l’on demande s’il a faim, et ce qui donne soif.",'avoir-faim-p-1 avoir-faim-p-2 avoir-faim-p-4',
 ("« J’ai soif » se dit :",["3endi l3Tech","fiya l3Tech","ana l3Tech"],1,"La soif est « en moi » : fiya."),'avoir-faim',"Dire comment tu te sens.")
# 2
E(2,'qcm',C,'n:sur-le-point','vocabulaire',"9rib + verbe : « bientôt, presque ».",p="9rib yedden. || C’est presque| l’heure de l’appel à la prière.",c=["La mosquée est tout près.","L’appel à la prière est fini.","C’est presque l’heure de l’appel à la prière."],b=2)
E(2,'trou',"Compléter : un embouteillage",'lamboutiyaj','vocabulaire',"lamboutiyaj : des voitures bloquées sur la route.",p="kayn lamboutiyaj f TTri9. || Il y a| un embouteillage| sur| la route.",s=1,d=['wejba','ttaw9it'])
E(2,'transformation',"Dire la même chose avec 9bel ma et un verbe",'n:avant-apres','temps',"9bel ma, puis la forme courte : nfeTrou.",p="9bel lfTour, kanwejjdou TTabla. || Avant| la rupture du jeûne,| nous préparons| la table.",r=["9bel_ma nfeTrou, kanwejjdou TTabla. || Avant| de rompre le jeûne,| nous préparons| la table.","kanwejjdou TTabla 9bel_ma nfeTrou. || Nous préparons| la table| avant| de rompre le jeûne."])
E(2,'ordre',O,'n:avant-apres','ordre',"9bel ma et son verbe, puis ce qu’il faut faire.",p="9bel_ma yedden, 5aSSna nchriw l5oubz. || Avant| l’appel à la prière,| nous devons| acheter| le pain.",o=[[2,3,4,0,1]])
E(2,'conjugaison',"Conjuguer « patienter » au passé, avec « elle »",'sber/passe','accord',"« Elle » au passé : -at. Le e change de place : Sebrat.",v=('sber','passe','3sf','affirmatif'),p="mama Sebrat m3aya. || Ma mère| a été patiente| avec moi.")
E(2,'association',"Relier chaque mot à son sens",'tchehhit mslou9 9lil taw9it wejba','vocabulaire',"tchehhit est au passé en darija, au présent en français.",a=[('tchehhit','j’ai envie de (manger, boire)'),('mslou9','bouilli, dur (un œuf)'),('9lil','rare, peu nombreux'),('taw9it','horaire, horaires'),('wejba','repas')])
E(2,'trou',"Compléter : durs",'mslou9','vocabulaire',"biD mslou9 : des œufs durs. me9li : frit.",p="klit biD mslou9 f lfTour. || J’ai mangé| des œufs| durs| au|4 petit-déjeuner.",s=2,d=['9lil','mse5se5'])
E(2,'saisie',W,'tchehhit','vocabulaire',"tchehhit, puis la chose, sans préposition.",e="Devant la pâtisserie, dis que tu as envie de chebakia. (la chebakia : chebbakiya)",r=["tchehhit chebbakiya. || J’ai envie| de chebakia.","ana tchehhit chebbakiya. || Moi,| j’ai envie| de chebakia.","tchehhit chi chebbakiya. || J’ai envie|1,2 de chebakia."])
E(2,'saisie',W,'sber/imperatif','vocabulaire',"Sber m3a : être patient avec quelqu’un.",e="Un vendeur s’impatiente, car tu cherches tes mots en darija : demande-lui d’être patient avec toi.",r=["Sber m3aya. || Sois patient| avec moi.","3afak, Sber m3aya. || S’il te plaît,| sois patient| avec moi.","Sber m3aya, 3afak. || Sois patient| avec moi,| s’il te plaît.","Sber m3aya chwiya. || Sois patient| avec moi| un peu.","Sber 3liya chwiya. || Sois patient| avec moi| un peu.","Sber m3aya chwiya, 3afak. || Sois patient| avec moi| un peu,| s’il te plaît."])
E(2,'replique',Q,'9lil lamboutiyaj','vocabulaire',"Un conseil utile : éviter l’heure de pointe.",x="Pendant le ramadan, à cinq heures du soir, ton collègue veut traverser la ville en voiture.",c=[("klit biD mslou9. || J’ai mangé| des œufs| durs.",False,"Cela n’a rien à voir."),("Sber! daba lamboutiyaj f koul blaSa. || Patiente !| Maintenant,| il y a des embouteillages| à| chaque| endroit.",True,"Oui : juste avant le repas du soir, tout le monde rentre."),("bSSe7a! || Bon appétit !",False,"Il ne mange pas, il prend sa voiture.")])
E(2,'saisie',R,'n:avant-apres','vocabulaire',"9bel ma, puis yedden.",e="On te demande : « imta 5aSSna nchriw l5oubz? » Réponds : « Avant l’appel à la prière. »",r=["9bel_ma yedden. || Avant| l’appel à la prière.","9bel l2adan. || Avant| l’appel à la prière.","5aSSna nchriw l5oubz 9bel_ma yedden. || Nous devons| acheter| le pain| avant| l’appel à la prière.","5aSSna nchriwh 9bel_ma yedden. || Nous devons| l’acheter| avant| l’appel à la prière."])
u.lecon(2,"Le souk avant le repas","dire ce qu’il faut faire avant une heure précise.",(4,8),['tchehhit lamboutiyaj sber wejba','taw9it mslou9 9lil'],"Repère ce qui se passe juste avant la rupture du jeûne.",'avant-apres-p-1 avant-apres-p-5 sur-le-point-p-6',
 ("« Avant de manger, nous préparons la table » se dit :",["9bel ma nakoulou, kanwejjdou TTabla","9bel ma klina, kanwejjdou TTabla","9bel nakoulou, kanwejjdou TTabla"],0,"9bel ma, puis la forme courte."),'avant-apres',"Faire les courses avant le repas du soir.")
# 3
E(3,'qcm',C,'ni3ma','vocabulaire',"ni3ma : une chose précieuse que l’on a reçue.",p="SSe77a ni3ma. || La santé| est un bienfait.",c=["Le sucre est mauvais pour la santé.","La santé est un bienfait.","Il est en bonne santé."],b=1)
E(3,'trou',"Compléter : le croissant de lune",'hilal','vocabulaire',"lhilal : quand on le voit, le mois commence.",p="chefna lhilal, ghedda remDan! || Nous avons vu| le croissant,| demain| c’est le ramadan !",s=1,d=['l2imam','nneffar'])
E(3,'transformation',"Exagérer : « je meurs presque de faim »",'n:sur-le-point','temps',"9rib, puis la forme courte : nmout.",p="fiya jjou3 bezzaf. ||0,1 J’ai| très |0faim.",r=["9rib nmout b jjou3. || Je suis presque| mort| de| faim.","9rib nmout b jjou3! || Je suis presque| mort| de| faim !"])
E(3,'ordre',O,'n:avant-apres','ordre',"men be3d ma et son verbe, puis la suite.",p="men_be3d_ma Sellina, chrebna atay. || Après| avoir prié,| nous avons bu| du thé.",o=[[2,3,0,1]])
E(3,'conjugaison',"Conjuguer « jeûner » au présent, avec « nous »",'sam/present','personne',"« Nous » au présent : kan-…-ou.",v=('sam','present','1p','affirmatif'),p="7na kanSoumou f remDan. || Nous,| nous jeûnons| pendant| le ramadan.")
E(3,'association',"Relier chaque mot à son sens",'neffar sellou hilal 2imam 9our2an','vocabulaire',"neffar : il souffle dans une longue trompette.",a=[('neffar','neffar (sonneur de trompette qui réveille le quartier)'),('sellou','sellou (douceur d’amandes, de sésame et de farine grillée)'),('hilal','croissant de lune'),('2imam','imam'),('9our2an','Coran')])
E(3,'trou',"Compléter : du sellou",'sellou','vocabulaire',"sellou : une douceur que l’on prépare avant le ramadan.",p="jeddati wejjdat sellou l remDan. || Ma grand-mère| a préparé| du sellou| pour| le ramadan.",s=2,d=['taw9it','hilal'])
E(3,'saisie',W,'n:avant-apres','temps',"men be3d ma, puis le passé : fTerna.",e="Raconte : « Après avoir rompu le jeûne, nous sommes sortis. » (nous sommes sortis : 5rejna)",r=["men_be3d_ma fTerna, 5rejna. || Après| avoir rompu le jeûne,| nous sommes sortis.","5rejna men_be3d_ma fTerna. || Nous sommes sortis| après| avoir rompu le jeûne.","men_be3d_ma fTerna 5rejna. || Après| avoir rompu le jeûne,| nous sommes sortis.","men_be3d{après#preposition} lfTour, 5rejna. || Après| la rupture du jeûne,| nous sommes sortis.","5rejna men_be3d{après#preposition} lfTour. || Nous sommes sortis| après| la rupture du jeûne.","fTerna, w men_be3d 5rejna. || Nous avons rompu le jeûne,| et| ensuite| nous sommes sortis."])
E(3,'saisie',W,'n:sur-le-point','temps',"9rib, puis la forme courte.",e="Le soleil se couche. Dis : « C’est presque l’heure de l’appel à la prière ! » (qu’il appelle à la prière : yedden)",r=["9rib yedden! || C’est presque| l’heure de l’appel à la prière !","rah 9rib yedden! || C’est| presque| l’heure de l’appel à la prière !","9rib ghadi_yedden! || C’est presque| l’heure de l’appel à la prière !","9rib l2adan! || C’est bientôt| l’appel à la prière !","9erreb yedden! || C’est presque| l’heure de l’appel à la prière !","Safi, 9rib yedden! || Ça y est,| c’est presque| l’heure de l’appel à la prière !"])
E(3,'replique',Q,'jou3 tchehhit','vocabulaire',"Un compliment à la cuisinière, avec la formule du repas.",x="Tu romps le jeûne chez des amis. La mère te sert un grand bol de harira.",c=[("fin nneffar? || Où est| le neffar ?",False,"On te sert à manger : remercie d’abord."),("bismillah. llah, ch7al bnina! || Au nom de Dieu.| Oh !|2,3 Comme elle est bonne !",True,"Oui : bismillah avant de manger, puis le compliment."),("ana dayer rrijim. || Je| suis| au régime.",False,"Refuser d’emblée serait dommage.")])
E(3,'saisie',R,'hilal','vocabulaire',"iyeh, puis chefna lhilal.",e="On te demande : « wach ghedda remDan? » Réponds : « Oui, nous avons vu le croissant ! » (nous avons vu : chefna)",r=["iyeh, chefna lhilal! || Oui,| nous avons vu| le croissant !","chefna lhilal! || Nous avons vu| le croissant !","iyeh, ghedda remDan, chefna lhilal! || Oui,| demain| c’est le ramadan,| nous avons vu| le croissant !","iyeh, rah chefna lhilal! || Oui,|1,2 nous avons vu| le croissant !","ah, chefna lhilal! || Oui,| nous avons vu| le croissant !"])
u.lecon(3,"Des dattes et du lait","dire ce que l’on fait juste après.",(9,12),['neffar ni3ma sellou','2imam 9our2an hilal'],"Repère ce qui est déjà fait et ce qui est sur le point d’arriver.",'sur-le-point-p-1 avant-apres-p-4 sur-le-point-p-10',
 ("« Je suis presque mort de faim » se dit :",["9rib nmout b jjou3","nmout 9rib b jjou3","9rib kanmout b jjou3"],0,"9rib, puis la forme courte : nmout."),'sur-le-point',"Rompre le jeûne chez des amis.")
# 4
E(4,'qcm',C,'sehran','vocabulaire',"sehran : qui reste éveillé tard.",p="b9ina sehranin 7ettal tlata. || Nous sommes restés| éveillés| jusqu’à| trois heures.",c=["Nous sommes restés éveillés jusqu’à trois heures.","Nous avons dormi jusqu’à trois heures.","Nous sommes trois à veiller."],b=0)
E(4,'trou',"Compléter : la sieste",'9ayloula','vocabulaire',"l9ayloula : on dort un peu l’après-midi.",p="ghadi_ndir l9ayloula. || Je vais faire| la sieste.",s=1,d=['rrijim','ttarawi7'])
E(4,'transformation',"Dire la même chose avec nn3as et fiya",'n:avoir-faim','vocabulaire',"« J’ai sommeil » : fiya nn3as.",p="bghit nn3es. || Je veux| dormir.",r=["fiya nn3as. ||0,1 J’ai sommeil.","jani nn3as. ||0,1 J’ai sommeil."])
E(4,'ordre',O,'3gezt','ordre',"3gezt, puis l’action à la forme courte, puis la raison.",p="3gezt n5rej, ana mse5se5. || J’ai la flemme| de sortir,| je| suis épuisé.",o=[[2,3,0,1]])
E(4,'trou',"Compléter : un régime",'rijim','vocabulaire',"rrijim : manger moins pour maigrir.",p="weldi dayer rrijim. || Mon fils| fait| un régime.",s=2,d=['ttarawi7','nn3as'])
E(4,'association',"Relier chaque mot à son sens",'n3as tarawi7 9ayloula sehran 3gezt','vocabulaire',"nn3as : le sommeil. l9ayloula : la sieste.",a=[('n3as','sommeil'),('tarawi7','les tarawih (prières du soir pendant le ramadan)'),('9ayloula','sieste'),('sehran','qui veille tard'),('3gezt','j’ai la flemme, j’ai eu la flemme')])
E(4,'conjugaison',"Conjuguer « patienter » au futur, avec « nous »",'sber/futur','personne',"« Nous » au futur : ghadi n-…-ou.",v=('sber','futur','1p','affirmatif'),p="ghadi_nSebrou chwiya. || Nous allons patienter| un peu.")
E(4,'saisie',W,'3gezt','temps',"3gezt, puis la forme courte : n5rej.",e="Un ami t’appelle après le repas. Dis que tu as la flemme de sortir. (sortir : n5rej)",r=["3gezt n5rej. || J’ai la flemme| de sortir.","ana 3gezt n5rej. || Moi,| j’ai la flemme| de sortir.","sme7_liya, 3gezt n5rej. || Désolé,| j’ai la flemme| de sortir.","3gezt n5rej lyoum. || J’ai la flemme| de sortir| aujourd’hui."])
E(4,'saisie',W,'n:avant-apres','temps',"Pour une habitude : men be3d ma nfeTrou, puis le présent.",e="Parle de tes soirées de ramadan : « Après avoir rompu le jeûne, nous sortons. » (rompre le jeûne, avec « nous » : nfeTrou)",r=["men_be3d_ma nfeTrou, kan5erjou. || Après| avoir rompu le jeûne,| nous sortons.","kan5erjou men_be3d_ma nfeTrou. || Nous sortons| après| avoir rompu le jeûne.","men_be3d_ma kanfeTrou, kan5erjou. || Après| avoir rompu le jeûne,| nous sortons.","men_be3d{après#preposition} lfTour, kan5erjou. || Après| la rupture du jeûne,| nous sortons.","kan5erjou men_be3d{après#preposition} lfTour. || Nous sortons| après| la rupture du jeûne."])
E(4,'replique',Q,'tarawi7','vocabulaire',"Proposer un autre moment, avec respect.",x="Tu proposes un café à neuf heures du soir. Ton voisin répond : « kanSelli ttarawi7 f had lwe9t. »",c=[("7it 3gezti! || C’est parce que| tu as la flemme !",False,"Il va prier : ce serait blessant."),("wa5a, ntla9aw men_be3d_ma tSelli. || D’accord,| on se retrouve| après| ta prière.",True,"Oui : tu respectes son programme."),("lyoum kayn seksou. || Aujourd’hui,| il y a| du couscous.",False,"Cela ne répond pas.")])
E(4,'saisie',R,'n:avoir-faim','vocabulaire',"fiya nn3as : « j’ai sommeil ».",e="Il est minuit. On te demande : « malek? » Réponds que tu as sommeil.",r=["fiya nn3as. ||0,1 J’ai sommeil.","jani nn3as. ||0,1 J’ai sommeil.","walou, fiya nn3as. || Rien,|1,2 j’ai sommeil.","walou, ghir fiya nn3as. || Rien,|1 c’est juste que|2,3 j’ai sommeil.","fiya nn3as bezzaf. ||0,1 J’ai| très |0sommeil."])
u.lecon(4,"La nuit commence","raconter ses soirées et dire que l’on a sommeil.",(13,15),['n3as tarawi7 sehran','9ayloula 3gezt rijim'],"Repère ce que chacun fait ou ressent après le repas.",'avant-apres-p-2 avoir-faim-p-3 avant-apres-p-8',
 ("« Après avoir mangé, il a eu sommeil » se dit :",["men be3d kla, jah nn3as","men be3d ma kla, houwa na3es","men be3d ma kla, jah nn3as"],2,"Devant un verbe : men be3d ma. Le sommeil « lui est venu » : jah."),'avant-apres',"Répondre à une invitation tardive.")
# 5
E(5,'qcm',C,'meskin','vocabulaire',"meskin : on plaint la personne.",p="meskin, ma_kla walou! || Le pauvre,|1 il n’a |2rien |1mangé !",c=["Il est pauvre et sans travail.","Le pauvre, il n’a rien mangé !","Il a tout mangé tout seul !"],b=1)
E(5,'trou',"Compléter : réveillés",'fay9','accord',"« Nous » : pluriel, fay9in.",p="7na fay9in 9bel lfjer. || Nous| sommes réveillés| avant| l’aube.",s=1,d=['fay9','fay9a'])
E(5,'transformation',"Dire la même chose avec 9rib : « bientôt »",'n:sur-le-point','temps',"9rib, puis la forme courte : ysali.",p="remDan ghadi_ysali. || Le ramadan| va finir.",r=["remDan 9rib ysali. || Le ramadan| est presque| fini.","9rib ysali remDan. || 0Bientôt,|2 le ramadan |1finit."])
E(5,'ordre',O,'n:sur-le-point','ordre',"9rib avant le verbe, puis b et la cause.",p="9rib nmout b jjou3. || Je suis presque| mort| de| faim.",o=[[2,3,0,1]])
E(5,'conjugaison',"Conjuguer « jeûner » au futur, avec « tu »",'sam/futur','personne',"« Tu » au futur : ghadi t-.",v=('sam','futur','2sm','affirmatif'),p="wach ghadi_tSoum ghedda? || Est-ce que| tu vas jeûner| demain ?")
E(5,'association',"Relier chaque mot à son sens",'s7our fjer 3amal-5ayri zakat lilt-l9der','vocabulaire',"Le s7our se prend avant lfjer, l’aube.",a=[('s7our','repas d’avant l’aube (ramadan)'),('fjer','aube ; prière de l’aube'),('3amal-5ayri','action de charité'),('zakat','aumône obligatoire'),('lilt-l9der','la nuit du Destin (souvent fêtée le 27 du ramadan)')])
E(5,'trou',"Compléter : l’aube",'fjer','vocabulaire',"lfjer : l’aube, quand le jeûne commence.",p="kanfi9 9bel lfjer. || Je me réveille| avant| l’aube.",s=2,d=['l3Tech','lhilal'])
E(5,'saisie',W,'3amal-5ayri','vocabulaire',"charekna f : nous avons participé à.",e="Dis que vous avez participé à une action de charité. (nous avons participé : charekna)",r=["charekna f 3amal_5ayri. || Nous avons participé| à| une action de charité.","7na charekna f 3amal_5ayri. || Nous,| nous avons participé| à| une action de charité.","charekna f wa7ed l3amal_5ayri. || Nous avons participé| à|2,3 une action de charité.","charekna f chi 3amal_5ayri. || Nous avons participé| à|2,3 une action de charité."])
E(5,'saisie',W,'n:sur-le-point','temps',"remDan, puis 9rib et ysali.",e="Dis que le ramadan est presque fini. (qu’il finisse : ysali)",r=["remDan 9rib ysali. || Le ramadan| est presque| fini.","9rib ysali remDan. || 0Bientôt,|2 le ramadan |1finit.","rah remDan 9rib ysali. || 1Le ramadan |0est|2 presque| fini.","remDan 9rib ghadi_ysali. || Le ramadan| est presque| fini.","remDan 9erreb ysali. || Le ramadan| est presque| fini.","Safi, remDan 9rib ysali. || Ça y est,| le ramadan| est presque| fini."])
E(5,'replique',Q,'meskin','vocabulaire',"Plaindre gentiment, puis proposer de l’aide.",x="Ta voisine te dit : « weldi fay9 men lfjer, w 3endou limti7an lyoum. »",c=[("meskin! llah y3awnou. || Le pauvre !|1,2 Que Dieu l’aide.",True,"Oui : tu le plains, puis tu lui souhaites du courage."),("lhilal ban lbare7. || Le croissant| est apparu| hier.",False,"Cela n’a rien à voir."),("tchehhit sellou. || J’ai envie| de sellou.",False,"Elle s’inquiète pour son fils.")])
E(5,'saisie',R,'s7our n:avant-apres','vocabulaire',"9bel lfjer : devant un nom, pas de ma.",e="On te demande : « imta kattse77rou? » Réponds : « Avant l’aube. »",r=["9bel lfjer. || Avant| l’aube.","kantse77rou 9bel lfjer. || Nous mangeons| avant| l’aube.","chwiya 9bel lfjer. || Un peu| avant| l’aube.","dima 9bel lfjer. || Toujours| avant| l’aube."])
u.lecon(5,"Demain, je suis en voyage","parler de la nuit, du partage et de la fin du mois.",(16,19),['s7our fjer fay9 meskin','3amal-5ayri zakat lilt-l9der'],"Repère ce qui arrive bientôt, et ce qu’il faut faire avant l’aube.","avant-apres-p-9 sur-le-point-p-2 avant-apres-p-10",
 ("« Le ramadan est presque fini » se dit :",["remDan 9rib kaysali","remDan yallah sala","remDan 9rib ysali"],2,"9rib, puis la forme courte. yallah sala : « il vient de finir »."),'sur-le-point',"Raconter la fin du ramadan.",True)
u.defs('''
SSber ; الصبر ; nom ; a2-26-sber ; S.ال.a+Sber.صبر.r ; la patience
yeddik ; يدّيك ; verbe ; - ; - ; t’emporter
fTerti ; فطرتي ; verbe ; a1-08-fter ; fTer.فطر.r+ti.تي.s ; tu as pris le petit-déjeuner
tfTer ; تفطر ; verbe ; a1-08-fter ; t.ت.p+fTer.فطر.r ; prendre le petit-déjeuner, avec « tu »
ljamal ; الجمال ; nom ; - ; l.ال.a+jamal.جمال.r ; la beauté
ma_3endouch ; ما عندوش ; verbe ; a1-02-3endi ; - ; il n’a pas
3endhoum ; عندهم ; preposition ; a1-02-3endi ; 3end.عند.P+houm.هم.o ; ils ont
Talabat ; طلبات ; nom ; - ; - ; demandes
m7eddeda ; محدّدة ; adjectif ; - ; - ; précises
charekti ; شاركتي ; verbe ; b1-47-charek ; charek.شارك.r+ti.تي.s ; tu as participé
ma_charektich ; ما شاركتيش ; verbe ; b1-47-charek ; - ; tu n’as (jamais) participé
3emmrek ; عمّرك ; adverbe ; a2-30-ma3emmri ; 3emmr.عمّر.r+ek.ك.o ; as-tu déjà
kaywejdou ; كيوجدو ; verbe ; a2-20-wejjed ; kay.كي.p+wejd.وجد.r+ou.و.s ; ils préparent
kanakoul ; كناكل ; verbe ; a1-04-kla ; kan.كن.p+akoul.اكل.r ; je mange
chouklaT ; شكلاط ; nom ; - ; - ; chocolat
kandirou ; كنديرو ; verbe ; a1-01-dar ; kan.كن.p+dir.دير.r+ou.و.s ; nous faisons
5fifa ; خفيفة ; adjectif ; a2-17-5fif ; - ; légère
kanchoufou ; كنشوفو ; verbe ; a1-02-chaf ; kan.كن.p+chouf.شوف.r+ou.و.s ; nous voyons
wjouh ; وجوه ; nom ; a1-12-wjeh ; - ; visages
lbaghrir ; البغرير ; nom ; - ; l.ال.a+baghrir.بغرير.r ; les baghrir, crêpes mille trous
lmsemmen ; المسمّن ; nom ; - ; l.ال.a+msemmen.مسمّن.r ; les msemmen, crêpes feuilletées
lkarim ; الكريم ; adjectif ; - ; l.ال.a+karim.كريم.r ; le noble
wa ; وا ; expression ; - ; - ; oh
lbar ; البار ; nom ; - ; l.ال.a+bar.بار.r ; le bar
ktir ; كتير ; adjectif ; - ; - ; nombreux, dense
SSoubba ; الصوبّا ; nom ; - ; S.ال.a+Soubba.صوبّا.r ; la soupe
ssnan ; السنان ; nom ; - ; s.ال.a+snan.سنان.r ; les dents
ttranat ; الترانات ; nom ; a1-16-tran ; t.ال.a+tranat.ترانات.r ; les trains
nSelliw ; نصلّيو ; verbe ; a2-32-kanselli ; n.ن.p+Selli.صلّي.r+w.و.s ; prier, avec « nous »
7amza ; حمزة ; nom ; - ; - ; Hamza
ma_kan9derch ; ما كنقدرش ; verbe ; b1-40-9der ; - ; je ne peux pas
t7eTT ; تحطّ ; verbe ; a2-24-7ett ; t.ت.p+7eTT.حطّ.r ; mettre, avec « tu »
5ellak ; خلّاك ; verbe ; a1-14-5elli ; - ; il t’a poussé à
ma_3emmrek ; ما عمّرك ; adverbe ; a2-30-ma3emmri ; - ; tu n’as jamais
ma_charekti ; ما شاركتي ; verbe ; b1-47-charek ; - ; tu n’as pas participé
2awddi ; أودّي ; expression ; - ; - ; eh bien
kaywejjdou ; كيوجّدو ; verbe ; a2-20-wejjed ; kay.كي.p+wejjd.وجّد.r+ou.و.s ; ils préparent
lfemm ; الفم ; nom ; a1-09-fomm ; l.ال.a+femm.فم.r ; la bouche
nban ; نبان ; verbe ; b1-39-ban ; n.ن.p+ban.بان.r ; apparaître, avec « je »
l2amakin ; الأماكن ; nom ; - ; l.ال.a+2amakin.أماكن.r ; les endroits
de9t ; دقت ; verbe ; - ; de9.دق.r+t.ت.s ; j’ai goûté
lbayDa ; البيضة ; adjectif ; - ; - ; blanche
2annahou ; أنّه ; connecteur ; - ; - ; qu’il est
zlayf ; زلايف ; nom ; a2-17-zlafa ; - ; bols
jari ; جاري ; nom ; a1-07-jar ; jar.جار.r+i.ي.o ; mon voisin
sebbaTek ; صبّاطك ; nom ; a1-11-sebbat ; - ; tes chaussures
''')
ec=u.ec
for r,t in [
(535,"fiya jjou3 7ta ana. ||0,1 J’ai faim|2,3 moi aussi."),
(921,"fiya jjou3. ||0,1 J’ai faim."),
(922,"fiya l3Tech. ||0,1 J’ai soif."),
(191,"kayjib_liya jjou3! || Ça me donne| faim !"),
(2147,"fik jjou3? ||0,1 As-tu faim ?"),
(5570,"fik l3Tech? ||0,1 As-tu soif ?"),
(8644,"fih l3Tech. ||0,1 Il a soif."),
(8856,"lmakla lmal7a katjib l3Tech. || La nourriture| salée| donne| soif."),
(8912,"wach jak l3Tech? || Est-ce que|1,2 tu as soif ?"),
(7012,"ma_fiyach jjou3 daba. ||0,1 Je n’ai pas faim| maintenant."),
(11704,"melli kayjini jjou3, kanakoul. || Quand|1,2 j’ai faim,| je mange."),
(8122,"kayjib_liya nn3as. || Ça me donne| sommeil."),
(8495,"y9der yeddik nn3as. || 0Il se peut que |2le sommeil |1t’emporte."),
(9632,"3endi 3ada dyal nn3as bezzaf. || J’ai| l’habitude| de| dormir| beaucoup."),
(6953,"ghadi_ndir l9ayloula dyali men_be3d. || Je vais faire|2 ma |1sieste| plus tard."),
(8876,"dima kana5oud lbiD mslou9 f lfTour. ||1 Je prends |0toujours |2des œufs| durs| au|5 petit-déjeuner."),
(7001,"wach fTerti? || Est-ce que| tu as pris ton petit-déjeuner ?"),
(7014,"fin bghiti tfTer? || Où| veux-tu| prendre ton petit-déjeuner ?"),
(6668,"ma_bghitch nfTer. || Je ne veux pas| prendre de petit-déjeuner."),
(4319,"ah, meskin! || Oh,| le pauvre !"),
(9738,"meskin nta. || Pauvre| de toi."),
(9500,"ana kan9ra l9our2an lkarim. || Je|1 lis |3le noble |2Coran."),
(9503,"ana 2imam. || Je| suis imam."),
(9246,"had jjame3 5aSSou 2imam jdid. || Cette| mosquée| a besoin| d’un |4nouvel |3imam."),
(8129,"SSe77a ni3ma. || La santé| est un bienfait."),
(8128,"ljamal ni3ma. || La beauté| est un bienfait."),
(7565,"ana fay9. || Je| suis réveillé."),
(7498,"kanfi9 m3a l5emsa d SSba7. || Je me réveille| vers| cinq heures| du| matin."),
(12063,"kay3ejbek tb9a sehran? || Aimes-tu| rester| éveillé tard ?"),
(788,"2awddi, rah ma_3endich bezzaf d TTa9a daba. || Eh bien,|1,2 je n’ai pas| beaucoup| d’|énergie| maintenant."),
(6677,"ana mse5se5. || Je| suis épuisé."),
(5806,"walakin lyoum 3gezt! || Mais| aujourd’hui,| j’ai la flemme !"),
(712,"3endhoum Talabat m7eddeda dyal rrijim. || Ils ont| des demandes| précises| de| régime."),
(9849,"Sber m3aya. || Sois patient| avec moi."),
(9586,"ma_tkounch 9lil SSber. || Ne sois pas|1,2 impatient."),
(7255,"houwa ma_3endouch SSber. || Lui,| il n’a pas| de patience."),
(1839,"ma_kan9derch nSber l dakchi! || Je ne peux pas|1,2 supporter| ça !"),
(11966,"ma_3emmrek ma_charekti f chi 3amal_5ayri? ||0,1 N’as-tu jamais participé| à| une| action de charité ?"),
(12101,"kaywejjdou l wa7ed l3amal_5ayri. ||0,1 Ils préparent|2,3 une action de charité."),
(11220,"wach 3endek ttaw9it dyal ttranat? || Est-ce que| tu as| les horaires| des| trains ?"),
(241,"wach nSelliw mejmou3in? || Est-ce que| nous prions| ensemble ?"),
(11349,"tchehhit lmsemmen. || J’ai envie| de msemmen."),
(11371,"tchehhit chouklaT. || J’ai envie| de chocolat."),
(12234,"wa tchehhit chi pitza daba. || Oh,| j’ai envie| d’une| pizza,| là !"),
(4890,"kandirou chi wejbat 5fifa zwina f lbar. || Nous faisons| de|4 bons |2repas |3légers| au|6 bar."),
(9235,"ana mouslim. || Je| suis musulman."),
(12094,"lamboutiyaj ktir. || Il y a beaucoup |0,1 d’embouteillages."),
(4718,"9lil fin{où#connecteur} kanchouf wjouh jdad. ||0,1 Il est rare| que je voie|4 de nouveaux |3visages."),
(311,"sir tn3es bekri. || Va| dormir| tôt."),
(2693,"jari 7amza kayakoul ghir zlayf dyal SSoubba, hadchi S7i7. || Mon voisin| Hamza| mange| seulement| des bols| de| soupe,| c’est| vrai."),
(9799,"kankreh nmchi 3end TTbib dyal ssnan. || Je déteste| aller| chez| le médecin| des| dents."),
(546,"chnou lli 5ellak bghiti t7eTT sebbaTek f lferran? || Qu’est-ce| qui| t’a donné| envie| de mettre| tes chaussures| dans| le four ?"),
(5908,"w m3a ri7a d lfemm 5ayba, mousta7il nban f l2amakin lli fiha nnas. || Et| avec|5 une mauvaise |2odeur |3de |4bouche, |6impossible| de me montrer| dans| les endroits| où| il y a| du monde."),
(2678,"bel3eks, yallah de9t ghir daba l9ahwa dyalek lbayDa. || Au contraire,|1,3,4 je viens juste |2de goûter |6ton |5café |7blanc."),
(569,"zid 3liha 2annahou Sa7bi bezzaf. ||0,1 En plus,|2 c’est|4 un grand|3 ami."),
]: ec(r,t)

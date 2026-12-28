from u48c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:suivre-dossier','vocabulaire',"fin wSel : « où est-il arrivé ? », donc « où en est… ? ».",p="fin wSel ddousi dyali? || 0,1Où en est|3 mon |2dossier ?",c=["Où ai-je mis mon dossier ?","Qui a pris mon dossier ?","Où en est mon dossier ?"],b=2)
# 1
E(1,'qcm',C,'n:expliquer-tradition','vocabulaire',"t9lid : une tradition. 9dim : ancien.",p="hada t9lid 9dim. || C’est| une tradition| ancienne.",c=["Cet homme est très âgé.","C’est une tradition ancienne.","C’est un nouveau plat."],b=1)
E(1,'trou',"Compléter : nos ancêtres",'jdoud','affixe',"-na : « notre, nos ».",p="wretnaha men jdoudna. || Nous l’avons héritée| de| nos ancêtres.",s=2,d=['jdoudkoum','jdoudhoum'])
E(1,'transformation',"Dire la même chose avec 3ada, un mot féminin",'n:expliquer-tradition','accord',"3ada est féminin : hadi, 9dima.",p="hada t9lid 9dim. || C’est| une tradition| ancienne.",r=["hadi 3ada 9dima. || C’est| une coutume| ancienne."])
E(1,'ordre',O,'n:on-general','ordre',"Les gens, le verbe au pluriel, puis le jour.",p="nnas kaytjem3ou nhar jjem3a. || Les gens| se réunissent|2,3 le vendredi.",o=[[2,3,0,1],[1,0,2,3]])
E(1,'association',"Relier chaque mot à son sens",'t9lid jdoud jil l7ajj wret','vocabulaire',"l7ajj : un titre de respect, souvent pour un homme âgé.",a=[('t9lid','tradition'),('jdoud','ancêtres'),('jil','génération'),('l7ajj','Hajj (titre de respect)'),('wret','il a hérité')])
E(1,'trou',"Compléter : mangent",'n:on-general','accord',"nnas est un pluriel : kay-…-ou.",p="nnas kayaklou seksou nhar jjem3a. || Les gens| mangent| du couscous|3,4 le vendredi.",s=1,d=['kayakoul','kanakoul'])
E(1,'trou',"Compléter : la règle",'9a3ida','vocabulaire',"l9a3ida : la règle.",p="ghir seksou lyoum. hadi hiya l9a3ida! || Seulement| du couscous| aujourd’hui.|3,4 C’est| la règle !",s=5,d=['gnaza','rfissa'])
E(1,'saisie',W,'n:origine-tradition','vocabulaire',"mnin jat, puis had l3ada.",e="Demande d’où vient cette coutume. (cette coutume : had l3ada)",r=["mnin jat had l3ada? || D’où| vient| cette| coutume ?","had l3ada mnin jat? || 0Cette |1coutume,| d’où| vient-elle ?","mnin jaya had l3ada? || D’où| vient| cette| coutume ?","mnin jat had l3ada, 3afak? || D’où| vient| cette| coutume,| s’il te plaît ?"])
E(1,'saisie',W,'n:on-general','accord',"nnas, puis kay-…-ou.",e="Dis que les gens se réunissent le vendredi. (se réunissent : kaytjem3ou)",r=["nnas kaytjem3ou nhar jjem3a. || Les gens| se réunissent|2,3 le vendredi.","nhar jjem3a, nnas kaytjem3ou. ||0,1 Le vendredi,| les gens| se réunissent.","nnas kaytjem3ou koul_jjem3a. || Les gens| se réunissent| chaque vendredi.","koul_jjem3a, nnas kaytjem3ou. || Chaque vendredi,| les gens| se réunissent."])
E(1,'replique',Q,'n:expliquer-tradition l7ajj','vocabulaire',"Remercier l’hôte, puis montrer sa curiosité.",x="Ton voisin âgé t’ouvre sa porte : « mer7ba bik! lyoum kayn seksou. »",c=[("hada ghir nne7s. || C’est| seulement| de la malchance.",False,"Ce serait très impoli !"),("llah_ybarek_fik a l7ajj. mnin jat had l3ada? || Merci|1,2 Hajj.| D’où| vient| cette| coutume ?",True,"Oui : tu remercies avec son titre, puis tu t’intéresses."),("5aSSni nmchi l lgnaza. || Je dois| aller| à| l’enterrement.",False,"Cela ne répond pas à son accueil.")])
E(1,'saisie',R,'n:on-general','personne',"3endna, puis kan-…-ou : kanaklou.",e="On te demande : « chnou kataklou nhar jjem3a? » Réponds que vous mangez du couscous.",r=["kanaklou seksou. || Nous mangeons| du couscous.","nhar jjem3a kanaklou seksou. ||0,1 Le vendredi,| nous mangeons| du couscous.","kanaklou seksou nhar jjem3a. || Nous mangeons| du couscous|2,3 le vendredi.","3endna, kanaklou seksou. || Chez nous,| nous mangeons| du couscous.","seksou. || Du couscous.","dima kanaklou seksou. || 1Nous mangeons |0toujours |2du couscous."])
u.lecon(1,"Le vendredi, chez Hajj","parler d’une habitude collective et demander son origine.",(0,3),['t9lid jdoud wret','jil l7ajj 9a3ida'],"Repère ce que l’on mange le vendredi, puis comment on demande d’où vient une coutume.",'on-general-p-1 origine-tradition-p-1 expliquer-tradition-p-1',
 ("« Les gens mangent du couscous » se dit :",["nnas kayaklou seksou","nnas kayakoul seksou","wa7ed kayakoul seksou"],0,"nnas est un pluriel : kayaklou."),'on-general',"Accepter une invitation du vendredi.")
# 2
E(2,'qcm',C,'b-liddin m3ellem','vocabulaire',"b liddin : « avec les mains », donc « à la main ».",p="had SSiniya mSnou3a b_liddin. || Ce| plateau| est fait| à la main.",c=["Ce plateau est très lourd.","Ce plateau est sur la table.","Ce plateau est fait à la main."],b=2)
E(2,'trou',"Compléter : le maître artisan",'m3ellem','vocabulaire',"lm3ellem : celui qui maîtrise un métier manuel.",p="had lm3ellem kay5dem jjeld. || Ce| maître artisan| travaille| le cuir.",s=1,d=['lmalik','lm9raj'])
E(2,'transformation',"Dire la même chose avec « nous »",'7afed/present','personne',"« Nous » au présent : kan-…-ou.",p="nnas kay7afDou 3la tt9alid. || Les gens| préservent|2,3 les traditions.",r=["kan7afDou 3la tt9alid. || Nous préservons|1,2 les traditions.","7na kan7afDou 3la tt9alid. || Nous,| nous préservons|2,3 les traditions."])
E(2,'ordre',O,'wret sen3a','ordre',"Le verbe, la chose, puis men et la personne.",p="wret had SSen3a men bbah. || Il a hérité| ce| savoir-faire| de| son père.",o=[])
E(2,'conjugaison',"Conjuguer « préserver » au passé, avec « elle »",'7afed/passe','accord',"« Elle » au passé : -at.",v=('7afed','passe','3sf','affirmatif'),p="jeddati 7afDat 3la had SSen3a. || Ma grand-mère| a préservé|2,3 ce| savoir-faire.")
E(2,'association',"Relier chaque mot à son sens",'sen3a fe55ar siniya m9raj kan5eyyet','vocabulaire',"m9raj : pour chauffer l’eau. berrad : pour servir le thé.",a=[('sen3a','métier manuel, savoir-faire'),('fe55ar','poterie, terre cuite'),('siniya','plateau (pour le thé)'),('m9raj','bouilloire'),('kan5eyyet','je couds')])
E(2,'trou',"Compléter : pour que",'n:expliquer-tradition','vocabulaire',"bach dit le but.",p="kankebbou atay men_l_fou9 bach tkoun rreghwa. || Nous versons| le thé| d’en haut| pour| qu’il y ait| de la mousse.",s=3,d=['belli','wella'])
E(2,'saisie',W,'b-liddin','vocabulaire',"Le participe mSnou3, puis b liddin.",e="Au souk, demande si c’est fait à la main. (fait, fabriqué : mSnou3)",r=["wach hada mSnou3 b_liddin? || Est-ce que| c’est| fait| à la main ?","wach hadchi mSnou3 b_liddin? || Est-ce que| c’est| fait| à la main ?","wach mSnou3 b_liddin? || Est-ce que| c’est fait| à la main ?","mSnou3 b_liddin? || C’est fait| à la main ?","hada mSnou3 b_liddin? || C’est| fait| à la main ?","hadchi mSnou3 b_liddin? || C’est| fait| à la main ?"])
E(2,'saisie',W,'n:origine-tradition wret','affixe',"wretnaha : wret, -na pour « nous », -ha pour « la ».",e="On parle d’une coutume. Dis que vous l’avez héritée de vos ancêtres : « nous l’avons héritée de nos ancêtres ».",r=["wretnaha men jdoudna. || Nous l’avons héritée| de| nos ancêtres.","7na wretnaha men jdoudna. || Nous,| nous l’avons héritée| de| nos ancêtres.","had l3ada wretnaha men jdoudna. || Cette| coutume,| nous l’avons héritée| de| nos ancêtres.","wretna had l3ada men jdoudna. || Nous avons hérité| cette| coutume| de| nos ancêtres."])
E(2,'replique',Q,'m3ellem sen3a','vocabulaire',"Un compliment sur le travail, puis une question.",x="Dans son atelier, un potier te montre un plat qu’il vient de finir.",c=[("tbarkellah a lm3ellem! ch7al hadi w nta f had SSen3a? || Bravo,|1,2 maître !|3,4 Depuis combien de temps|5,6 es-tu| dans| ce| métier ?",True,"Oui : tu salues son travail et tu t’intéresses à lui."),("l3cha wajed. || Le dîner| est prêt.",False,"Il te montre son travail, pas un repas."),("kan5eyyeT 7wayji. || Je couds| mes vêtements.",False,"On parle de poterie.")])
E(2,'saisie',R,'sen3a wret','vocabulaire',"men, puis la personne : men baba.",e="On te demande : « men 3end men t3ellemti had SSen3a? » Réponds : « De mon père. »",r=["men baba. || De| mon père.","men 3end baba. || De|1,2 mon père.","t3ellemtha men baba. || Je l’ai appris| de| mon père.","t3ellemtha men 3end baba. || Je l’ai appris| de|2,3 mon père.","baba 3ellemni. || Mon père| m’a appris."])
u.lecon(2,"Le plateau du maître","parler d’un objet et de celui qui l’a fait.",(4,8),['m3ellem sen3a b-liddin 7afed','siniya m9raj fe55ar kan5eyyet'],"Repère kay…-ou, bach et men : qui fait l’action, pourquoi, et d’où vient la coutume ?",'origine-tradition-p-4 expliquer-tradition-p-7 origine-tradition-p-10',
 ("« Nous l’avons héritée de nos ancêtres » se dit :",["wretna men jdoudna","wretnaha men jdoudna","wretnaha l jdoudna"],1,"-ha dit « la », et on hérite « de » : men."),'origine-tradition',"Visiter l’atelier d’un artisan.")
# 3
E(3,'qcm',C,'ramz','vocabulaire',"ramz d : « un symbole de ».",p="ttmer w l7lib ramz d mer7ba. || Les dattes| et| le lait| sont un symbole| de| bienvenue.",c=["Les dattes et le lait sont un symbole de bienvenue.","Les dattes et le lait coûtent cher.","Bienvenue, il y a des dattes et du lait."],b=0)
E(3,'trou',"Compléter : naît",'rfissa','vocabulaire',"kaytzad : « il naît ». tzadit : « je suis né ».",p="rfissa kattakel melli kaytzad chi_derri. || La rfissa| se mange| quand| naît| un enfant.",s=3,d=['kaysehrou','kaytjem3ou'])
E(3,'transformation',"Poser la question à un groupe : « mangez-vous »",'n:on-general','personne',"« Vous » : kat-…-ou.",p="imta katakoul rfissa? || Quand| manges-tu| de la rfissa ?",r=["imta kataklou rfissa? || Quand| mangez-vous| de la rfissa ?","fou9ach kataklou rfissa? || Quand| mangez-vous| de la rfissa ?","imta kataklou rrfissa? || Quand| mangez-vous| la rfissa ?"])
E(3,'ordre',O,'n:expliquer-tradition 7tafel/present','ordre',"Le verbe, puis b et la fête.",p="kan7taflou b l3id m3a l3a2ila. || Nous fêtons|1,2 l’Aïd| avec| la famille.",o=[[0,3,4,1,2],[3,4,0,1,2],[1,2,0,3,4]])
E(3,'conjugaison',"Conjuguer « fêter » au présent, avec « ils »",'7tafel/present','personne',"« Ils » au présent : kay-…-ou.",v=('7tafel','present','3p','affirmatif'),p="nnas kay7taflou b ras_l3am. || Les gens| fêtent|2,3 le nouvel an.")
E(3,'association',"Relier chaque mot à son sens",'syam l2adan rfissa diyana d3i','vocabulaire',"d3i : une parole pour demander du bien. L’appel à la prière, c’est l2adan.",a=[('syam','jeûne'),('l2adan','l’appel à la prière'),('rfissa','rfissa (plat de crêpes émiettées et de poulet)'),('diyana','religion'),('d3i','prie, fais une prière (pour quelqu’un)')])
E(3,'trou',"Compléter : le jeûne",'syam','vocabulaire',"SSyam : le jeûne. kanSoum : je jeûne.",p="SSyam S3ib f SSif. || Le jeûne| est difficile| en| été.",s=0,d=['gnawa','rramz'])
E(3,'saisie',W,'n:expliquer-tradition','accord',"kat3ni, car l3ada est féminin.",e="Demande ce que veut dire cette coutume. (veut dire : kat3ni)",r=["chnou kat3ni had l3ada? || Que| veut dire| cette| coutume ?","had l3ada, chnou kat3ni? || Cette| coutume,| que| veut-elle dire ?","ach kat3ni had l3ada? || Que| veut dire| cette| coutume ?","chnou kat3ni had l3ada, 3afak? || Que| veut dire| cette| coutume,| s’il te plaît ?"])
E(3,'saisie',W,'7tafel/present','vocabulaire',"On fête « avec » b : kan7taflou b l3id.",e="Dis que vous fêtez l’Aïd avec la famille : « nous fêtons… ».",r=["kan7taflou b l3id m3a l3a2ila. || Nous fêtons|1,2 l’Aïd| avec| la famille.","7na kan7taflou b l3id m3a l3a2ila. || Nous,| nous fêtons|2,3 l’Aïd| avec| la famille.","kan7taflou m3a l3a2ila b l3id. || Nous fêtons |3,4l’Aïd |1avec |2la famille."])
E(3,'replique',Q,'d3i','vocabulaire',"Quand quelqu’un passe un moment difficile, une parole douce suffit.",x="Une voisine te dit : « weldi mriD bezzaf. d3i m3ah. »",c=[("kan7taflou b l3id. || Nous fêtons|1,2 l’Aïd.",False,"Ce n’est pas le moment de parler de fête."),("hada ghir nne7s. || C’est| seulement| de la malchance.",False,"Cette réponse la blesserait."),("llah_ychafih, nchallah. || Que Dieu le guérisse,| si Dieu veut.",True,"Oui : c’est la phrase que l’on dit pour un malade.")])
E(3,'saisie',R,'n:expliquer-tradition','vocabulaire',"ramz d, puis mer7ba.",e="On te demande : « chnou kay3ni ttmer w l7lib? » Réponds que c’est un symbole de bienvenue.",r=["hada ramz d mer7ba. || C’est| un symbole| de| bienvenue.","ramz d mer7ba. || Un symbole| de| bienvenue.","kay3ni mer7ba. || Cela veut dire| bienvenue.","hadou ramz d mer7ba. || Ce sont| un symbole| de| bienvenue.","ttmer w l7lib ramz d mer7ba. || Les dattes| et| le lait| sont un symbole| de| bienvenue."])
u.lecon(3,"Lait et dattes","expliquer ce que veut dire une coutume.",(9,12),['ramz rfissa 7tafel','syam l2adan diyana d3i'],"Repère comment on demande le sens d’une coutume, puis quand on mange la rfissa.",'expliquer-tradition-p-3 expliquer-tradition-p-9 expliquer-tradition-p-5',
 ("« Nous fêtons l’Aïd » se dit :",["kan7taflou l3id","kan7taflou 3la l3id","kan7taflou b l3id"],2,"On fête « avec » b."),'expliquer-tradition',"Expliquer un geste d’accueil.")
# 4
E(4,'qcm',C,'n:origine-tradition','negation',"ma b9ach : « n’existe plus ».",p="had tt9lid ma_b9ach. || Cette| tradition| n’existe plus.",c=["Cette tradition existe encore.","Cette tradition n’existe plus.","Cette tradition est nouvelle."],b=1)
E(4,'trou',"Compléter : encore",'n:origine-tradition','vocabulaire',"mazal, avant le verbe : « encore ».",p="chchebab mazal kay7afDou 3la tt9alid. || Les jeunes|2 préservent |1encore |3,4les traditions.",s=1,d=['bekri','dghya'])
E(4,'transformation',"Dire le contraire : elle n’existe plus",'n:origine-tradition','accord',"l3ada est féminin : ma b9atch.",p="had l3ada mazal kayna. || Cette| coutume|3 existe |2encore.",r=["had l3ada ma_b9atch. || Cette| coutume| n’existe plus.","had l3ada ma_b9atch kayna. || Cette| coutume|2,3 n’existe plus.","ma_b9atch had l3ada. || 1Cette |2coutume |0n’existe plus."])
E(4,'ordre',O,'7el9a gnawa','ordre',"Le sujet, le verbe, puis le lieu.",p="gnawa kaydirou l7el9a f ssa7a. || Les Gnawa| font| un cercle| sur| la place.",o=[[3,4,0,1,2],[1,0,2,3,4]])
E(4,'trou',"Compléter : je crois",'kan2amen','vocabulaire',"kan2amen b : croire « en ».",p="ma_kanchoufch had l7aja, walakin kan2amen biha. || Je ne vois pas| cette| chose,| mais|4,5 j’y crois.",s=4,d=['kan5eyyeT','kan5dem'])
E(4,'association',"Relier chaque mot à son sens",'chti7 gnawa 7el9a ta9afa kan2amen','vocabulaire',"7el9a : le public debout, en cercle, autour du conteur.",a=[('chti7','danse'),('gnawa','les Gnawa, leur musique'),('7el9a','cercle de spectateurs ; épisode'),('ta9afa','culture'),('kan2amen','je crois (en)')])
E(4,'conjugaison',"Conjuguer « préserver » au futur, avec « nous »",'7afed/futur','personne',"« Nous » au futur : ghadi n-…-ou.",v=('7afed','futur','1p','affirmatif'),p="ghadi_n7afDou 3la had l3ada. || Nous allons préserver|1,2 cette| coutume.")
E(4,'saisie',W,'gnawa','accord',"kat3jebni, car lmousi9a est féminin.",e="Dis que tu aimes la musique des Gnawa. (la musique : lmousi9a)",r=["kat3jebni lmousi9a d gnawa. || J’aime| la musique| des| Gnawa.","kat3jebni lmousi9a dyal gnawa. || J’aime| la musique| des| Gnawa.","lmousi9a d gnawa kat3jebni. || La musique| des| Gnawa| me plaît.","ana kat3jebni lmousi9a d gnawa. || Moi,| j’aime| la musique| des| Gnawa."])
E(4,'saisie',W,'n:origine-tradition','negation',"ma b9ach, car t9lid est masculin.",e="Dis que cette tradition n’existe plus. (cette tradition : had tt9lid)",r=["had tt9lid ma_b9ach. || Cette| tradition| n’existe plus.","had tt9lid ma_b9ach kayn. || Cette| tradition|2,3 n’existe plus.","ma_b9ach had tt9lid. || 1Cette |2tradition |0n’existe plus."])
E(4,'replique',Q,'n:on-general n:origine-tradition','vocabulaire',"Nuance : ni « tous », ni « personne ».",x="Un ami te demande : « wach chchebab f fransa mazal kay7afDou 3la tt9alid? »",c=[("chi iyeh, chi la. ana, kan7tafel dima m3a l3a2ila. || Certains| oui,| d’autres| non.| Moi,|5 je fais |6toujours |5la fête|7 avec| la famille.",True,"Oui : une réponse nuancée, puis ton exemple."),("lm9raj f lkouzina. || La bouilloire| est dans| la cuisine.",False,"Cela ne répond pas."),("nnas kaytjem3ou nhar jjem3a. || Les gens| se réunissent|2,3 le vendredi.",False,"Il te parle des jeunes, en France.")])
E(4,'saisie',R,'n:origine-tradition','accord',"iyeh, mazal kayna : l3ada est féminin.",e="On te demande : « wach had l3ada mazal kayna? » Réponds que oui, encore.",r=["iyeh, mazal kayna. || Oui,|2 elle existe |1encore.","iyeh, mazal. || Oui,| encore.","iyeh, ba9i kayna. || Oui,|2 elle existe |1encore.","iyeh, ba9ya kayna. || Oui,|2 elle existe |1encore.","iyeh, had l3ada mazal kayna. || Oui,| cette| coutume|4 existe |3encore.","mazal kayna. ||1 Elle existe |0encore.","ah, mazal kayna. || Oui,|2 elle existe |1encore."])
u.lecon(4,"Et les jeunes ?","dire si une tradition continue ou disparaît.",(13,15),['ta9afa gnawa chti7 7el9a','kan2amen'],"Repère mazal : qu’est-ce qui continue ?",'origine-tradition-p-4 origine-tradition-p-5 origine-tradition-p-7',
 ("« Cette coutume n’existe plus » se dit :",["had l3ada ma b9atch","had l3ada mazal ma kayna","had l3ada ma b9ach"],0,"l3ada est féminin : ma b9atch. mazal ma… : « pas encore »."),'origine-tradition',"Comparer autrefois et aujourd’hui.")
# 5
E(5,'qcm',C,'lbaraka','vocabulaire',"lbaraka : la bénédiction. baraka! : « ça suffit ».",p="had ddar fiha lbaraka. || 2Il y a |0,1dans cette maison |3une bénédiction.",c=["Cette maison est trop petite.","Dans cette maison, ça suffit !","Il y a une bénédiction dans cette maison."],b=2)
E(5,'trou',"Compléter : connue",'me3rouf','accord',"fas est un nom de ville : féminin, me3roufa.",p="fas me3roufa b jjeld. || Fès| est connue| pour| le cuir.",s=1,d=['me3rouf','me3roufin'])
E(5,'transformation',"Dire la même chose de « nous », chaque année",'7tafel/present','personne',"Pour une habitude : le présent, kan-…-ou.",p="nnas kay7taflou b had nnhar. || Les gens| fêtent|2,3,4 ce jour.",r=["kan7taflou b had nnhar koul_3am. || Nous fêtons|1,2,3 ce jour| chaque année.","koul_3am kan7taflou b had nnhar. || Chaque année,| nous fêtons|2,3,4 ce jour.","koul_3am, 7na kan7taflou b had nnhar. || Chaque année,| nous,| nous fêtons|3,4,5 ce jour."])
E(5,'ordre',O,'n:expliquer-tradition','ordre',"lli et son verbe d’abord, puis ce qu’il doit faire.",p="lli sala lle5er, kayghsel lmma3en. || Celui qui| finit| en dernier| lave| la vaisselle.",o=[])
E(5,'conjugaison',"Conjuguer « fêter » au passé, avec « je »",'7tafel/passe','personne',"« Je » au passé : -t.",v=('7tafel','passe','1s','affirmatif'),p="7tafelt b ras_l3am m3a S7abi. || J’ai fêté|1,2 le nouvel an| avec| mes amis.")
E(5,'association',"Relier chaque mot à son sens",'ne7s gnaza lmalik lbaraka me3rouf','vocabulaire',"ne7s est le contraire de zher, « la chance ».",a=[('ne7s','malchance'),('gnaza','enterrement'),('lmalik','le roi'),('lbaraka','la bénédiction'),('me3rouf','connu')])
E(5,'trou',"Compléter : l’enterrement",'gnaza','vocabulaire',"gnaza : l’enterrement. 3ers : le mariage.",p="mcha l lgnaza d jarou. || Il est allé| à| l’enterrement| de| son voisin.",s=2,d=['l7el9a','lbaraka'])
E(5,'saisie',W,'n:on-general 7tafel/present','personne',"koul 3am, puis le présent avec « nous ».",e="Parle d’une fête de chez toi : dis que vous fêtez ce jour-là chaque année. (ce jour-là : had nnhar)",r=["kan7taflou b had nnhar koul_3am. || Nous fêtons|1,2,3 ce jour-là| chaque année.","koul_3am kan7taflou b had nnhar. || Chaque année,| nous fêtons|2,3,4 ce jour-là.","7na kan7taflou b had nnhar koul_3am. || Nous,| nous fêtons|2,3,4 ce jour-là| chaque année.","koul_3am, 7na kan7taflou b had nnhar. || Chaque année,| nous,| nous fêtons|3,4,5 ce jour-là."])
E(5,'saisie',W,'llah-yr7em-lwalidin','vocabulaire',"La formule vient après la demande, ou seule pour remercier.",e="Un inconnu t’a beaucoup aidé. Remercie-le avec la formule qui bénit ses parents.",r=["llah_yr7em_lwalidin. || Que Dieu bénisse tes parents.","llah_yr7em_lik_lwalidin. || Que Dieu bénisse tes parents.","choukran, llah_yr7em_lik_lwalidin. || Merci,| que Dieu bénisse tes parents.","choukran bezzaf, llah_yr7em_lik_lwalidin. || Merci| beaucoup,| que Dieu bénisse tes parents.","choukran, llah_yr7em_lwalidin. || Merci,| que Dieu bénisse tes parents.","choukran bezzaf, llah_yr7em_lwalidin. || Merci| beaucoup,| que Dieu bénisse tes parents.","llah_yr7em_lwalidin, choukran. || Que Dieu bénisse tes parents,| merci."])
E(5,'replique',Q,'n:expliquer-tradition','vocabulaire',"Une plaisanterie appelle une plaisanterie.",x="Ton hôte te dit en riant : « lli sala lle5er, kayghsel lmma3en! » Tu as fini le dernier.",c=[("ma_kanakoulch seksou. || Je ne mange pas| de couscous.",False,"Tu viens de finir ton assiette !"),("wa5a! hadi hiya l9a3ida. fin SSaboun? || D’accord !|1,2 C’est| la règle.| Où est| le savon ?",True,"Oui : tu joues le jeu, et on rira avec toi."),("hadi fDi7a! || C’est| un scandale !",False,"C’est une blague : ta réponse serait froide.")])
E(5,'saisie',R,'n:origine-tradition','vocabulaire',"men zman : depuis longtemps.",e="On te demande : « men imta kayna had l3ada? » Réponds : « Depuis longtemps. »",r=["men_zman. || Depuis longtemps.","kayna men_zman. || Elle existe| depuis longtemps.","had l3ada kayna men_zman. || Cette| coutume| existe| depuis longtemps.","men_zman, wretnaha men jdoudna. || Depuis longtemps,| nous l’avons héritée| de| nos ancêtres."])
u.lecon(5,"La règle de la vaisselle","raconter une tradition de chez soi.",(16,19),['lbaraka llah-yr7em-lwalidin me3rouf','gnaza ne7s lmalik'],"Repère où se passe chaque coutume : est-ce partout pareil ?","on-general-p-3 on-general-p-12 expliquer-tradition-p-11",
 ("« Chaque année, on fête ce jour » se dit :",["koul 3am 7taflna b had nnhar","koul 3am kan7taflou b had nnhar","koul 3am wa7ed kay7tafel b had nnhar"],1,"Pour une habitude : le présent, avec « nous »."),'on-general',"Présenter une fête de son pays.",True)
u.defs('''
nnida2 ; النداء ; nom ; - ; n.ال.a+nida2.نداء.r ; l’appel
nida2 ; نداء ; nom ; - ; - ; un appel
SSalat ; الصلاة ; nom ; a2-32-sla ; S.ال.a+Salat.صلاة.r ; la prière
2a7san ; أحسن ; adjectif ; a1-15-a7sen ; - ; le meilleur
chnahouma ; شناهما ; interrogatif ; a1-01-chnou ; - ; quels sont
mtebb3inhoum ; متبّعينهم ; adjectif ; b1-46-tebbe3 ; m.م.p+tebb3.تبّع.r+in.ين.s+houm.هم.o ; qui les suivent
l2a3yad ; الأعياد ; nom ; a2-25-3id ; l.ال.a+2a3yad.أعياد.r ; les fêtes
ddiniya ; الدينية ; adjectif ; - ; d.ال.a+diniya.دينية.r ; religieuses
9iSaS ; قصص ; nom ; a2-18-9issa ; - ; histoires
jdad_jdoudhoum ; جداد جدودهم ; expression ; jdoud ; - ; les aïeux de leurs ancêtres
lle3ab ; اللعاب ; nom ; a2-30-lou3ba ; - ; les jeux
tt9lidiyin ; التقليديين ; adjectif ; a2-19-te9lidi ; t.ال.a+t9lidiy.تقليدي.r+in.ين.s ; traditionnels
ghatSoum ; غتصوم ; verbe ; a2-32-kansoum ; - ; tu vas jeûner
SSalib ; الصليب ; nom ; - ; S.ال.a+Salib.صليب.r ; la croix
lmasi7iya ; المسيحية ; nom ; - ; l.ال.a+masi7iya.مسيحية.r ; le christianisme
llah ; الله ; nom ; - ; - ; Dieu
ddin ; الدين ; nom ; - ; - ; la religion
din ; دين ; nom ; - ; - ; religion
2ajyal ; أجيال ; nom ; jil ; - ; générations
ta9afat ; ثقافات ; nom ; ta9afa ; ta9af.ثقاف.r+at.ات.s ; cultures
chchal ; الشال ; nom ; - ; ch.ال.a+chal.شال.r ; le châle
7wayjha ; حوايجها ; nom ; a1-11-7wayej ; 7wayj.حوايج.r+ha.ها.o ; ses vêtements
t2ettert ; تأتّرت ; verbe ; - ; t2etter.تأتّر.r+t.ت.s ; j’ai été ému
chcheT7a ; الشطحة ; nom ; chti7 ; ch.ال.a+cheT7a.شطحة.r ; la danse
cheT7at ; شطحات ; nom ; chti7 ; cheT7.شطح.r+at.ات.s ; pas de danse
katderreb ; كتدرّب ; verbe ; - ; kat.كت.p+derreb.درّب.r ; elle s’entraîne
l5ra ; الخرى ; adjectif ; - ; - ; la dernière
weDDe7na ; وضّحنا ; verbe ; - ; weDDe7.وضّح.r+na.نا.s ; nous avons clarifié
l2asasiya ; الأساسية ; adjectif ; - ; - ; de base
3aDim ; عظيم ; adjectif ; - ; - ; formidable
ssbe3 ; السبع ; nom ; - ; s.ال.a+sbe3.سبع.r ; le lion
mSawba ; مصاوبة ; adjectif ; - ; - ; faite, fabriquée
we9tma ; وقتما ; connecteur ; - ; - ; chaque fois que
chche3bi ; الشعبي ; nom ; a2-22-ch3bi ; ch.ال.a+che3bi.شعبي.r ; le chaâbi
kaykteb ; كيكتب ; verbe ; a2-28-kteb ; kay.كي.p+kteb.كتب.r ; il écrit
kayghliwh ; كيغليوه ; verbe ; - ; - ; on le fait bouillir
kay7eTTouh ; كيحطّوه ; verbe ; a2-24-7ett ; - ; on le met
l5ell ; الخلّ ; nom ; - ; l.ال.a+5ell.خلّ.r ; le vinaigre
Tyab ; طياب ; nom ; - ; - ; cuisine
katSaweb ; كتصاوب ; verbe ; - ; kat.كت.p+Saweb.صاوب.r ; elle fabrique
chchem3at ; الشمعات ; nom ; a2-32-chem3a ; - ; les bougies
Teref ; طرف ; nom ; - ; - ; un morceau
3amal_5ayri ; عمل خيري ; expression ; - ; - ; une action de charité
''')
ec=u.ec
for r,t in [
(9545,"hada t9lid. || C’est| une tradition."),
(12177,"kifach nnas hna kay7afDou 3la 9iSaS men jdad_jdoudhoum? || Comment| les gens| d’ici| préservent-ils|4,5 des histoires| de| leurs lointains ancêtres ?"),
(12178,"chnahouma tt9alid lli mtebb3inhoum hna moura l2a3yad ddiniya? || Quelles sont| les traditions|2,3 suivies| ici| après| les fêtes| religieuses ?"),
(12176,"kifach kay7taflou nnas hna b l2a3yad ddiniya? || Comment|1 fêtent|2 les gens| d’ici|4,5 les fêtes| religieuses ?"),
(12169,"chnahouma lle3ab tt9lidiyin lli me3roufin 3end drari Sghar? || Quels sont| les jeux| traditionnels|3,4 connus| chez|7 les petits |6enfants ?"),
(2804,"w ila kan jjaw mezyan, n9edrou n7taflou f jjerda. || Et| si|3 le temps |2est |4beau,| nous pouvons| fêter ça| dans| le jardin."),
(9960,"ta9afat jdida. || 1De nouvelles |0cultures."),
(761,"l 5emsa d l2ajyal. || Pour| cinq|2,3 générations."),
(9502,"SSalib ramz dyal lmasi7iya. || La croix| est un symbole| du| christianisme."),
(9243,"wach kat2amen b chi din? || Est-ce que| tu crois| en| une| religion ?"),
(9239,"kan2amen b llah. || Je crois| en| Dieu."),
(9238,"ma_3endich 7tta diyana. || Je n’ai| aucune| religion."),
(9499,"l2adan houwa nida2 l SSalat. || L’adan| est| un appel| à| la prière."),
(9253,"SSyam houwa 2a7san dwa. || Le jeûne| est| le meilleur| remède."),
(7196,"wach ghatSoum? || Est-ce que| tu vas jeûner ?"),
(8151,"d3i m3aya. || Prie| pour moi."),
(8150,"kayd3i m3aya. || Il prie| pour moi."),
(3768,"nne7s. || La malchance."),
(12116,"kat5eyyeT wa7ed lkeswa. || Elle coud|1,2 une robe."),
(12140,"kat5eyyeT 7wayjha. || Elle coud| ses vêtements."),
(9038,"5eyyeTt wa7ed chchal. || J’ai cousu|1,2 un châle."),
(11041,"3afak, fin kayn lm3ellem? || S’il vous plaît,| où| se trouve| le maître artisan ?"),
(3547,"t2ettert bezzaf b chcheT7a dyal gnawa, w wellit wa3er fiha. || J’ai été |1très |0touché |2par |3la danse |4des |5Gnawa,| et| je suis devenu| très bon| dedans."),
(12018,"kay3ejbek chchTi7? || Aimes-tu| la danse ?"),
(12131,"katderreb 3la cheT7at dyalha. || Elle s’entraîne| à|3 ses |2pas de danse."),
(12049,"tferrejti f l7el9a l5ra dyal hadak lbarnamaj? || As-tu regardé|1,3 le dernier |2épisode|4 de| cette| émission ?"),
(3889,"3aDim, ana fer7ana 7it weDDe7na l9awa3id l2asasiya. || Formidable,| je| suis contente| parce que| nous avons clarifié| les règles| de base."),
(10204,"l7ajj. || Hajj."),
(10205,"l7ajja. || Hajja."),
(8704,"ssbe3 me3rouf b malik lghaba. || Le lion| est connu| comme| le roi| de la forêt."),
(7797,"houwa me3rouf. || Il| est connu."),
(4940,"rah 3id_miladi, machi gnaza! || C’est| mon anniversaire,| pas| un enterrement !"),
(10808,"m9raj. || Une bouilloire."),
(199,"llah_yr7em_lik_lwalidin. || Que Dieu bénisse tes parents."),
(8755,"TTabla mSawba men l5cheb. || La table| est faite| en| bois."),
(2359,"wach 3refti ach kay3ni hadchi? || Est-ce que| tu sais| ce que| veut dire| ça ?"),
(3841,"ttari5 kayt3awed dima. || L’histoire| se répète| toujours."),
(9148,"kay3jebni ttari5 dyal lmeghrib. || J’aime| l’histoire| du| Maroc."),
(9250,"hada jame3 9dim. || C’est| une mosquée| ancienne."),
(8499,"sme3 l nnas lli_kber mennek. || Écoute|1,2 les gens| plus âgés| que toi."),
(9544,"kanbghi nchTe7 we9tma sme3t chche3bi. || J’aime| danser| chaque fois que| j’entends| du chaâbi."),
(8414,"kaykteb 9iSSa. || Il écrit| une histoire."),
(6564,"f tt9alid, kayghliwh w kay7eTTouh m3a l5ell. || Dans| les traditions,| on le fait bouillir| et| on le met| avec| du vinaigre."),
(8863,"twe77echt Tyab dyal mama. || 1La cuisine |2de |3ma mère |0me manque."),
(12139,"katSaweb f ddar wa7ed chchem3at. || Elle fabrique |3,4des bougies |1à |2la maison."),
(11808,"rah Teref mouhimm men ttari5. || C’est| une partie| importante| de| l’histoire."),
(8428,"mcha l 3amal_5ayri. || Il est allé| à| une action de charité."),
]: ec(r,t)

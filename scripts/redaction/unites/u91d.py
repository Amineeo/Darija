from u91c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'mnin-nbda','vocabulaire',"mnin : par où ; nebda : commencer, avec « je ».",p="ma_3reftch mnin_nebda. || Je ne sais pas| par où commencer.",c=["Je ne sais pas par où commencer.","Je ne sais pas d’où il vient.","Je ne sais pas quand il commence."],b=0)
E(1,'trou',"Compléter : d’abord",'b3da','vocabulaire',"Un pied dans la peinture, l’autre dans le seau. Il fallait une liste.",p="b3da, 5aSSna llista. || D’abord,| il nous faut| la liste.",s=0,d=['men_be3d','7tal_daba'])
E(1,'transformation',"Même phrase, avec « nous »",'mnin-nbda','personne',"« Nous » : n- devant, -w à la fin.",p="mnin_nebda? || Par où commencer ?",r=["mnin_nebdaw? || Par où commençons-nous ?"])
E(1,'ordre',O,'n:lancer-projet','ordre',"Le but, c’est, d’apporter, les livres, aux, enfants.",p="lhadaf houwa nddiw lktouba l lwlad. || Le but,| c’est| d’apporter| les livres| aux| enfants.",o=[])
E(1,'association',A,'mnin-nbda b3da','vocabulaire',"De quoi lancer un projet, ou une vaisselle.",a=[('mnin-nbda','par où commencer'),('b3da','d’abord'),('a2-26-hadaf','but, objectif'),('a2-20-blan','plan, projet'),('b1-41-lista','liste')])
E(1,'trou',"Compléter : le but",'n:lancer-projet','vocabulaire',"Il a mis son pyjama à sept heures. Rien n’est laissé au hasard.",p="lhadaf houwa nn3es bekri. || Le but,| c’est| de dormir| tôt.",s=0,d=['lfaDl','lli9a2'])
E(1,'trou',"Compléter : nous commençons",'n:lancer-projet','personne',"« Nous » : n- devant, -w à la fin.",p="b3da nchrebou atay, men_be3d nebdaw. || D’abord,| nous buvons| un thé,| ensuite| nous commençons.",s=4,d=['nebda','bdina'])
E(1,'saisie',W,'mnin-nbda','vocabulaire',"ma 3reftch, puis mnin nebda.",e="Ton bureau a disparu sous les papiers. Il reste une lampe, comme un phare. Avoue : « Je ne sais pas par où commencer. »",r=["ma_3reftch mnin_nebda. || Je ne sais pas| par où commencer.","ma_kan3refch mnin_nebda. || Je ne sais pas| par où commencer."])
E(1,'saisie',W,'b3da','vocabulaire',"b3da, 5aSSna, puis llista.",e="Ils partent au marché à six, sans savoir pour quoi faire. Bloque la porte : « D’abord, il nous faut la liste. »",r=["b3da, 5aSSna llista. || D’abord,| il nous faut| la liste.","5aSSna llista b3da. || Il nous faut|2 d’abord|1 la liste.","5aSSna b3da llista. || Il nous faut| d’abord| la liste."])
E(1,'replique',Q,'n:lancer-projet','vocabulaire',"Demander par où commencer.",x="Le meuble est livré : quarante vis, une notice sans mots, et une pièce qui ne ressemble à rien. Ton ami te tend le tournevis.",c=[("mnin_nebdaw? || Par où commençons-nous ?",True,"Oui. Par la fin, dit-il. Le meuble penche un peu, comme la tour."),("yallah, koulchi_wajed! || Allons-y,| tout est prêt !",False,"Il regarde le tas de planches, puis toi."),("7tal_daba, koulchi daz mezyan. || Jusqu’à présent,| tout|2,3 s’est bien passé.",False,"Vous n’avez rien fait. En effet, aucun problème.")])
E(1,'saisie',R,'n:lancer-projet','vocabulaire',"b3da, nchrebou, puis atay.",e="Travaux dans la cuisine. Ta tante remonte ses manches : « mnin nebdaw? » Tu connais ses priorités. Réponds : « D’abord, nous buvons un thé. »",r=["b3da, nchrebou atay. || D’abord,| nous buvons| un thé.","b3da nchrebou atay. || D’abord| nous buvons| un thé.","nchrebou atay b3da. || Nous buvons|2 d’abord|1 un thé."])
u.lecon(1,"Par où commencer ?","annoncer un but et commencer.",(0,3),['mnin-nbda b3da'],"Laquelle annonce un but, lesquelles cherchent le début ?",'lancer-projet-p-1 lancer-projet-p-2 lancer-projet-p-3',
 ("« D’abord, une liste » se dit :",["men be3d, lista","b3da, lista","lista, daba"],1,"b3da : d’abord ; men be3d : ensuite."),'lancer-projet',"Monter un meuble, puis une cuisine.")
# 2
E(2,'qcm',C,'l5etwa-jjayya','vocabulaire',"5eTwa : un pas, une étape.",p="chnou l5eTwa_jjayya? || Quelle est| la prochaine étape ?",c=["Quelle est la prochaine gare ?","Quel est le premier problème ?","Quelle est la prochaine étape ?"],b=2)
E(2,'trou',"Compléter : les priorités",'l2awlawiyat','vocabulaire',"La maison prend l’eau. Lui cherche la télécommande.",p="fekkrou f l2awlawiyat! || Pensez| aux| priorités !",s=2,d=['lli9a2','lfaDl'])
E(2,'conjugaison',"Conjuguer « organiser » au passé, avec « nous »",'neddem/passe','personne',"« Nous » au passé : -na.",v=('neddem','passe','1p','affirmatif'),p="neDDemna wa7ed l7efla f ddouwar. || Nous avons organisé|1,2 une fête|3 au| village.")
E(2,'ordre',O,'l5etwa-jjayya','ordre',"La prochaine étape, c’est, la liste.",p="l5eTwa_jjayya hiya llista. || La prochaine étape,| c’est| la liste.",o=[])
E(2,'association',A,'l5etwa-jjayya l2awlawiyat kima-blanit mnin-nbda b3da','vocabulaire',"Le tableau blanc d’une réunion sérieuse. Il n’y a qu’un feutre, et il est sec.",a=[('l5etwa-jjayya','la prochaine étape'),('l2awlawiyat','les priorités'),('kima-blanit','comme je l’avais prévu'),('mnin-nbda','par où commencer'),('b3da','d’abord')])
E(2,'trou',"Compléter : comme je l’avais prévu",'kima-blanit','vocabulaire',"Il pleut, le gâteau est tombé, l’invité s’est trompé de jour. Il sourit quand même.",p="koulchi daz kima_blanit. || Tout| s’est passé| comme je l’avais prévu.",s=2,d=['mnin_nebda','7tal_daba'])
E(2,'transformation',"Même phrase, avec « nous »",'kima-blanit','personne',"« Nous » au passé : -na.",p="koulchi daz kima_blanit. || Tout| s’est passé| comme je l’avais prévu.",r=["koulchi daz kima_blanina. || Tout| s’est passé| comme nous l’avions prévu."])
E(2,'saisie',W,'l5etwa-jjayya','vocabulaire',"chnou, puis l5eTwa jjayya.",e="Le guide de montagne range sa corde, regarde le vide, puis toi. Demande, d’une voix presque normale : « Quelle est la prochaine étape ? »",r=["chnou l5eTwa_jjayya? || Quelle est| la prochaine étape ?","chnou hiya l5eTwa_jjayya? || Quelle| est| la prochaine étape ?","chnahiya l5eTwa_jjayya? || Quelle est| la prochaine étape ?"])
E(2,'saisie',W,'neddem','personne',"L’ordre, à une personne, puis we9tek.",e="Ton ami a trois rendez-vous à midi, dans trois villes. Conseille-le : « Organise ton temps ! »",r=["neDDem we9tek! || Organise| ton temps !","neDDmi we9tek! || Organise| ton temps !"])
E(2,'replique',Q,'l2awlawiyat','vocabulaire',"Rappeler ce qui est urgent.",x="Le train part dans dix minutes. Ton frère, en chaussettes, compare deux chapeaux.",c=[("koulchi daz kima_blanit. || Tout| s’est passé| comme je l’avais prévu.",False,"Il est ravi. Il cherche un troisième chapeau."),("ana mTewwe3 m3a l7ayawanat. || Moi,| je suis bénévole| avec| les animaux.",False,"Il te félicite, toujours en chaussettes."),("fekker f l2awlawiyat! || Pense| aux| priorités !",True,"Oui. Il choisit le chapeau, puis il court. Sans chaussures.")])
E(2,'saisie',R,'l5etwa-jjayya','vocabulaire',"l5eTwa jjayya hiya, puis ssou9.",e="La recette est prête, le frigo est vide. Ton colocataire demande : « chnou l5eTwa jjayya? » Réponds : « La prochaine étape, c’est le souk. »",r=["l5eTwa_jjayya hiya ssou9. || La prochaine étape,| c’est| le souk.","ssou9! || Le souk !"])
u.lecon(2,"La prochaine étape","ordonner les étapes d’un projet.",(4,8),['l5etwa-jjayya l2awlawiyat','kima-blanit','neddem'],"Laquelle regarde devant, laquelle regarde derrière ?",'lancer-projet-p-4 lancer-projet-p-9 lancer-projet-p-11',
 ("« Comme nous l’avions prévu » se dit :",["kima blanina","kima blanit","kima bghiti"],0,"-na : nous."),'lancer-projet',"Rappeler l’urgence, puis remplir un frigo.")
# 3
E(3,'qcm',C,'tkellef','vocabulaire',"tkellef b : s’occuper de.",p="chkoun ghadi ytkellef b lma? || Qui|1,2 va s’occuper|3 de|4 l’eau ?",c=["Qui a bu l’eau ?","Qui va s’occuper de l’eau ?","Qui veut de l’eau ?"],b=1)
E(3,'trou',"Compléter : disponible",'moujoud','vocabulaire',"Tu cherches des bras pour un déménagement. Les téléphones sonnent dans le vide.",p="chkoun moujoud ghedda? || Qui| est disponible| demain ?",s=1,d=['mchToun','koulchi_wajed'])
E(3,'conjugaison',"Conjuguer « s’occuper » au passé, avec « tu »",'tkellef/passe','personne',"« Tu » au passé : -ti.",v=('tkellef','passe','2sm','affirmatif'),p="tkellefti b koulchi, choukran! || Tu t’es occupé| de| tout,| merci !")
E(3,'ordre',O,'n:partager-travail','ordre',"Toi, occupe-toi, de, la nourriture, et, moi, du, thé.",p="nta tkellef b lmakla, w ana b atay. || Toi,| occupe-toi| de| la nourriture,| et| moi,| du| thé.",o=[])
E(3,'association',A,'moujoud msta3edd me7taj l5etwa-jjayya kima-blanit','vocabulaire',"Ce que l’on dit avant de porter un canapé.",a=[('moujoud','disponible'),('msta3edd','prêt, disposé'),('me7taj','qui a besoin'),('l5etwa-jjayya','la prochaine étape'),('kima-blanit','comme je l’avais prévu')])
E(3,'trou',"Compléter : je m’occupe",'tkellef','personne',"« Je » : n- devant le verbe.",p="ana ntkellef b lktouba. || Moi,| je m’occupe| des| livres.",s=1,d=['ytkellef','ttkellef'])
E(3,'transformation',"Même phrase, dite par une femme",'msta3edd','accord',"Au féminin : -a.",p="ana msta3edd. || Je suis| prêt.",r=["ana msta3edda. || Je suis| prête."])
E(3,'saisie',W,'msta3edd','negation',"ana, mazal, puis ma msta3eddch.",e="Le moniteur ouvre la porte de l’avion et montre les nuages, comme on montre un salon. Accroche-toi : « Je ne suis pas encore prêt. »",r=["ana mazal ma_msta3eddch. ||0,2 Je ne suis pas|1 encore|2 prêt.","mazal ma_msta3eddch. ||0,1 Je ne suis pas encore prêt.","ma_msta3eddch mazal. ||0,1 Je ne suis pas encore prêt.","ana ma_msta3eddch mazal. ||0,1 Je ne suis pas|2 encore|1 prêt.","mazal ma_msta3eddach. ||0,1 Je ne suis pas encore prête.","ma_msta3eddach mazal. ||0,1 Je ne suis pas encore prête.","mazal ma_wajedch. ||0,1 Je ne suis pas encore prêt.","ana mazal ma_wajedch. ||0,2 Je ne suis pas|1 encore|2 prêt.","ana mazal ma_msta3eddach. ||0,2 Je ne suis pas|1 encore|2 prête."])
E(3,'saisie',W,'tkellef','vocabulaire',"ana ntkellef, puis b atay.",e="On partage les corvées. Le dernier choisira la vaisselle. Parle vite : « Je m’occupe du thé. »",r=["ana ntkellef b atay. || Moi,| je m’occupe| du| thé.","ntkellef b atay. || Je m’occupe| du| thé.","ana ghadi ntkellef b atay. || Moi,|1,2 je vais m’occuper|3 du| thé.","ghadi ntkellef b atay. ||0,1 Je vais m’occuper|2 du| thé."])
E(3,'replique',Q,'me7taj','vocabulaire',"Proposer ton aide à quelqu’un.",x="Dans l’escalier, un voisin parle à sa machine à laver. Elle est entre le deuxième et le troisième étage. Lui aussi.",c=[("wach me7taj lli y3awnek? || Est-ce que| tu as besoin| de quelqu’un qui| t’aide ?",True,"Oui. À deux, vous arrivez au troisième. Il habitait au deuxième."),("fekker f l2awlawiyat! || Pense| aux| priorités !",False,"Il pense surtout à ses doigts, sous la machine."),("chkoun moujoud ghedda? || Qui| est disponible| demain ?",False,"Demain ? Il préférerait ne pas dormir ici.")])
E(3,'saisie',R,'moujoud','vocabulaire',"iyeh, ana, puis moujoud.",e="Le club cherche un gardien de but. L’entraîneur a déjà demandé au facteur. Il se tourne vers toi : « wach nta moujoud nhar l7edd? » Lance-toi : « Oui, je suis disponible. »",r=["iyeh, ana moujoud. || Oui,| je suis| disponible.","ayeh, ana moujoud. || Oui,| je suis| disponible.","iyeh, moujoud. || Oui,| disponible.","ayeh, moujoud. || Oui,| disponible.","iyeh, moujouda. || Oui,| disponible.","iyeh, ana moujouda. || Oui,| je suis| disponible."])
u.lecon(3,"Je m’en occupe","prendre une tâche et en confier une autre.",(9,12),['moujoud msta3edd','me7taj','tkellef'],"Qui se propose, qui cherche quelqu’un ?",'partager-travail-p-1 partager-travail-p-2 partager-travail-p-4',
 ("« Je m’occupe de l’eau » se dit :",["ana ntkellef lma","ana ytkellef b lma","ana ntkellef b lma"],2,"n- pour « je », et b devant la chose."),'partager-travail',"Aider dans un escalier, puis garder un but.")
# 4
E(4,'qcm',C,'mtewwe3','vocabulaire',"Il aide, et personne ne le paie.",p="ana mTewwe3 m3a l7ayawanat. || Moi,| je suis bénévole| avec| les animaux.",c=["Je suis bénévole avec les animaux.","J’ai peur des animaux.","Je vends des animaux."],b=0)
E(4,'trou',"Compléter : en équipe",'ka-fari9','vocabulaire',"Lui tient l’échelle, elle peint, le chien surveille. L’ampoule est changée.",p="7na kan5edmou ka_fari9. || Nous| travaillons| en équipe.",s=2,d=['kima_blanit','b3da'])
E(4,'transformation',"Même phrase, avec « nous »",'mtewwe3','accord',"À plusieurs : -in.",p="ana mTewwe3 m3a l7ayawanat. || Moi,| je suis bénévole| avec| les animaux.",r=["7na mTewwe3in m3a l7ayawanat. || Nous,| nous sommes bénévoles| avec| les animaux."])
E(4,'ordre',O,'lfadl','ordre',"Le mérite, à vous, tous.",p="lfaDl dyalkoum kamlin. || Le mérite| vous revient| à tous.",o=[])
E(4,'association',A,'lfadl mtewwe3 ka-fari9 me7taj l2awlawiyat','vocabulaire',"L’association du quartier, un samedi matin.",a=[('lfadl','le mérite'),('mtewwe3','bénévole'),('ka-fari9','en équipe'),('me7taj','qui a besoin'),('l2awlawiyat','les priorités')])
E(4,'trou',"Compléter : le mérite",'lfadl','vocabulaire',"Tu as cuisiné six heures. Il a posé le persil. On applaudit le persil.",p="houma kayddiw lfaDl! || Eux,| ils prennent| le mérite !",s=2,d=['lli9a2','l2awlawiyat'])
E(4,'trou',"Compléter : vous avez besoin",'me7taj','accord',"À plusieurs : -in.",p="wach me7tajin l chi_7aja? || Est-ce que| vous avez besoin| de| quelque chose ?",s=1,d=['me7taj','me7taja'])
E(4,'saisie',W,'ka-fari9','vocabulaire',"n5edmou, ka fari9, puis 7sen.",e="Ils creusent chacun leur trou pour planter le même arbre. Interviens : « Travaillons en équipe, c’est mieux. »",r=["n5edmou ka_fari9, 7sen. || Travaillons| en équipe,| c’est mieux.","yallah n5edmou ka_fari9, 7sen. || Allez,| travaillons| en équipe,| c’est mieux.","7sen n5edmou ka_fari9. || Il vaut mieux| travailler| en équipe.","n5edmou mejmou3in, 7sen. || Travaillons| ensemble,| c’est mieux."])
E(4,'saisie',W,'lfadl','vocabulaire',"lfaDl, dyalkoum, puis kamlin.",e="On te remet la coupe du meilleur couscous. Derrière toi, sept cousins épluchent encore. Tourne-toi vers eux : « Le mérite vous revient à tous. »",r=["lfaDl dyalkoum kamlin. || Le mérite| vous revient| à tous.","lfaDl dyalkoum kamlin, choukran! || Le mérite| vous revient| à tous,| merci !","lfaDl dyalkoum. || Le mérite| vous revient.","lfaDl likoum kamlin. || Le mérite| vous revient| à tous."])
E(4,'replique',Q,'mtewwe3','vocabulaire',"Dire que tu aides gratuitement.",x="À la bibliothèque, tu ranges des livres depuis le matin. Une dame te demande combien on te paie pour un travail aussi calme.",c=[("lfaDl dyalkoum kamlin. || Le mérite| vous revient| à tous.",False,"La dame remercie, et cherche qui est derrière elle."),("ana mTewwe3. || Moi,| je suis bénévole.",True,"Oui. Elle te tend son sac de livres. Il est lourd."),("wach me7taj lli y3awnek? || Est-ce que| tu as besoin| de quelqu’un qui| t’aide ?",False,"Elle lisait tranquillement. Elle change de table.")])
E(4,'saisie',R,'n:partager-travail','negation',"3endi l5edma, walakin, n9der, puis n3awnek.",e="Ton voisin arrive avec une échelle et un sourire inquiet : « wach nta moujoud? » Sois honnête, et gentil : « J’ai du travail, mais je peux t’aider. »",r=["3endi l5edma, walakin n9der n3awnek. || J’ai| du travail,| mais| je peux| t’aider.","lla, 3endi l5edma, walakin n9der n3awnek. || Non,| j’ai| du travail,| mais| je peux| t’aider."])
u.lecon(4,"Tous sur l’échelle","travailler à plusieurs et remercier l’équipe.",(13,16),['ka-fari9 mtewwe3','lfadl'],"Laquelle propose, laquelle remercie ?",'partager-travail-p-8 partager-travail-p-9 partager-travail-p-12',
 ("À plusieurs, « nous sommes bénévoles » se dit :",["7na mTewwe3","7na mTewwe3in","7na mTewwe3a"],1,"-in pour plusieurs personnes."),'partager-travail',"Ranger des livres, puis tenir une échelle.")
# 5
E(5,'qcm',C,'lli-3lina','vocabulaire',"Mot à mot : « ce qui est sur nous ».",p="daba, lli_3lina ndirouh houwa llista. || Maintenant,| ce que nous avons à| faire,| c’est| la liste.",c=["Maintenant, il a perdu la liste.","Maintenant, la liste est finie.","Maintenant, ce que nous avons à faire, c’est la liste."],b=2)
E(5,'trou',"Compléter : tout est prêt",'koulchi-wajed','vocabulaire',"La table est mise, les bougies aussi. Le poulet, lui, est encore chez le boucher.",p="yallah, koulchi_wajed! || Allons-y,| tout est prêt !",s=1,d=['7tal_daba','mnin_nebda'])
E(5,'trou',"Compléter : jusqu’à présent",'7tal-daba','vocabulaire',"Il pilote depuis neuf minutes. L’instructeur a rouvert un œil.",p="7tal_daba, koulchi daz mezyan. || Jusqu’à présent,| tout|2,3 s’est bien passé.",s=0,d=['b3da','kima_blanit'])
E(5,'ordre',O,'n:faire-le-point','ordre',"Jusqu’à présent, n’est venu, personne.",p="7tal_daba, ma_ja 7tta_wa7ed. ||0 Jusqu’à présent,|2 personne|1 n’est venu.",o=[[1,2,0]])
E(5,'association',A,'9errebt-nsali 7tal-daba koulchi-wajed lli-3lina lli9a2','vocabulaire',"Cinq minutes avant l’ouverture des portes.",a=[('9errebt-nsali','j’ai presque fini'),('7tal-daba','jusqu’à présent'),('koulchi-wajed','tout est prêt'),('lli-3lina','ce que nous avons à faire'),('lli9a2','la réunion')])
E(5,'trou',"Compléter : la réunion",'lli9a2','vocabulaire',"Deux heures. Trois personnes dorment, dont celle qui parle.",p="kayban liya nsaliw had lli9a2 daba. ||0,1 Je pense|2 que nous finissons|3 cette|4 réunion|5 maintenant.",s=4,d=['lfaDl','lhadaf'])
E(5,'transformation',"Même phrase, avec « nous »",'9errebt-nsali','personne',"Les deux verbes changent : 9errebna, puis nsaliw.",p="tsenna chwiya, 9errebt_nsali. || Attends| un peu,| j’ai presque fini.",r=["tsenna chwiya, 9errebna_nsaliw. || Attends| un peu,| nous avons presque fini."])
E(5,'saisie',W,'9errebt-nsali','vocabulaire',"tsenna chwiya, puis 9errebt nsali.",e="On frappe à la salle de bains. Tu n’as chanté que quatre chansons. Réponds à ton frère : « Attends un peu, j’ai presque fini. »",r=["tsenna chwiya, 9errebt_nsali. || Attends| un peu,| j’ai presque fini.","9errebt_nsali, tsenna chwiya. || J’ai presque fini,| attends| un peu."])
E(5,'saisie',W,'koulchi-wajed','vocabulaire',"yallah, koulchi, puis wajed.",e="Valises fermées, chat confié, gaz coupé. Il est quatre heures du matin et tu es le seul réveillé. Crie quand même : « Allons-y, tout est prêt ! »",r=["yallah, koulchi_wajed! || Allons-y,| tout est prêt !","koulchi_wajed, yallah! || Tout est prêt,| allons-y !"])
E(5,'replique',Q,'n:faire-le-point','vocabulaire',"Dire où en est le travail.",x="Le client appelle : le mur devait être fini ce matin. Il manque une rangée de briques, et le maçon arrose déjà les fleurs.",c=[("mnin_nebdaw? || Par où commençons-nous ?",False,"Long silence au bout du fil. Il prend sa voiture."),("9errebna_nsaliw! || Nous avons presque fini !",True,"Oui. Et pour une fois, c’est vrai."),("ma_ja 7tta_wa7ed. ||1 Personne|0 n’est venu.",False,"Alors qui a construit ce mur ?")])
E(5,'saisie',R,'7tal-daba','vocabulaire',"7tal daba, koulchi, daz, puis mezyan.",e="Premier jour au restaurant. Tu as cassé un verre, un seul. Le chef passe la tête : « kif dayer lyoum? » Réponds : « Jusqu’à présent, tout s’est bien passé. »",r=["7tal_daba, koulchi daz mezyan. || Jusqu’à présent,| tout|2,3 s’est bien passé.","koulchi daz mezyan 7tal_daba. ||0 Tout|1,2 s’est bien passé|3 jusqu’à présent.","7tal_daba, koulchi mezyan. || Jusqu’à présent,| tout| va bien."])
u.lecon(5,"Presque fini","faire le point sur un projet.",(17,20),['9errebt-nsali 7tal-daba','koulchi-wajed lli-3lina lli9a2'],"Où en est-on : fini, presque fini, ou pas encore ?",'faire-le-point-p-1 faire-le-point-p-3 faire-le-point-p-5',
 ("« J’ai presque fini » se dit :",["9errebt salit","salit 9errebt","9errebt nsali"],2,"Après 9errebt, le verbe au présent, sans ka-, à la même personne : 9errebt nsali, 9errebti tsali."),'faire-le-point',"Rassurer un client, puis un chef.")
u.defs('''
lmejmou3a ; المجموعة ; nom ; - ; - ; le groupe
lmelja2 ; الملجأ ; nom ; - ; - ; le refuge
tkemmel ; تكمّل ; verbe ; - ; - ; finir, avec « tu »
l5eTawat ; الخطوات ; nom ; b1-41-5etwa ; - ; les étapes
te9rir ; تقرير ; nom ; a2-28-te9rir ; - ; un rapport
ti99en ; تيقّن ; verbe ; - ; - ; assure-toi
nweSlou ; نوصلو ; verbe ; a1-16-wsel ; - ; arriver, avec « nous »
loundoun ; لوندون ; nom ; - ; - ; Londres
ktabi ; كتابي ; nom ; - ; ktab.كتاب.r+i.ي.o ; mon livre
nnou9aT ; النقاط ; nom ; - ; - ; les points
tsewwel ; تسوّل ; verbe ; a1-10-sewwel ; - ; demander, avec « tu »
kayblaniw ; كيبلانيو ; verbe ; - ; - ; ils prévoient, ils planifient
''')
ec=u.ec
for r,t in [
(9838,"l5eTwa_jjayya hiya… || La prochaine étape,| c’est…"),
(310,"wa ghir sir, fekker f l2awlawiyat dyalek, w ach bghiti t7e99e9. ||0,1,2 Va donc,|3 réfléchis|4 à|6 tes|5 priorités,|7 et|8 à ce que|9 tu veux|10 réaliser."),
(9851,"wach msta3edd l hadchi? || Est-ce que| tu es prêt| pour| ça ?"),
(11495,"ana moujoud, n9der nebda daba? || Je suis| disponible,| je peux| commencer| maintenant ?"),
(3756,"kima_blanit. || Comme je l’avais prévu."),
(1401,"3endi ghir ktabi, w 9errebt_nsalih. || Je n’ai| que| mon livre,| et| je l’ai presque fini."),
(5691,"w 3echra dyal nnou9aT 3la l9oudra 3la l5edma ka_fari9. || Et|1,2 dix|3 points|4 pour|5 la capacité|6 à|7 travailler|8 en équipe."),
(5090,"ma_3reftch mnin_nebda. || Je ne sais pas| par où commencer."),
(5232,"mnin_nebdaw? || Par où commençons-nous ?"),
(1385,"7tal_daba. || Jusqu’à présent."),
(166,"5aSSek tebda b3da tsewwel 3lih. ||0,1 Il te faut commencer|2 d’abord|3,4 par te renseigner là-dessus."),
(1963,"kayban liya nsaliw had lli9a2 daba. ||0,1 Je pense|2 que nous finissons|3 cette|4 réunion|5 maintenant."),
(5669,"w la5rin f lmejmou3a kayddiw lfaDl. || Et| les autres,| dans| le groupe,| prennent| le mérite."),
(7029,"wach me7taj lli y3awnek? || Est-ce que| tu as besoin| de quelqu’un qui| t’aide ?"),
(12503,"ana mTewwe3 f lmelja2 dyal l7ayawanat. || Moi,| je suis bénévole| dans| un refuge| pour| animaux."),
(3449,"daba, lli_3lina ndirouh houwa nSifTou dda3awat. || Maintenant,| ce que nous avons à| faire,| c’est| envoyer| les invitations."),
(882,"koulchi_wajed. || Tout est prêt."),
(6351,"ana ntkellef b lmeT3am, w t3eyyeT 3la S7ab. || Moi,| je m’occupe| du| restaurant,| et| tu appelles|6,7 des amis."),
(5815,"ghadi nneDDem blan kbir f loundoun ssimana_jjayya. ||0,1 Je vais organiser|2,3 un grand projet|4 à| Londres| la semaine prochaine."),
(9843,"mnin{quand#connecteur-} tkemmel ga3 l5eTawat… || Quand| tu auras fini| toutes| les étapes…"),
(12578,"n9edrou n5edmou mejmou3in bach nweSlou l lhadaf dyalna. || Nous pouvons| travailler| ensemble| pour| arriver|5 à|7 notre|6 but."),
(12115,"kayblaniw l7efla. || Ils préparent| la fête."),
(8664,"7awel merra_5ra. || Essaie| encore une fois."),
(181,"koun hani, walakin ti99en annak 3aref chnou kayn ghedda. ||0,1 Sois tranquille,|2 mais| assure-toi| que tu| sais| ce qu’|7 il y a| demain."),
(3774,"w had l3chiya, salit te9rir dyali. || Et| cet| après-midi,| j’ai fini|5 mon|4 rapport."),
]: ec(r,t)

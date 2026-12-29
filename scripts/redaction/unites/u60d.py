from u60c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
fih_inna ; فيه إنّ ; expression ; fiha-inna ; - ; il y a anguille sous roche
kima_kaygoulou ; كيما كيڭولو ; expression ; kif-kaygoulou ; - ; comme on dit
ghadi_t3ref ; غادي تعرف ; verbe ; a1-10-3ref ; - ; tu sauras
njawbek ; نجاوبك ; verbe ; b1-44-jaweb ; n.ن.p+jawb.جاوب.r+ek.ك.o ; te répondre, avec « je »
ssbou3a ; السبوعة ; nom ; sbe3 ; s.ال.a+sbou3a.سبوعة.r ; les lions
nnmoura ; النمورة ; nom ; - ; n.ال.a+nmoura.نمورة.r ; les tigres
SreT ; صرط ; verbe ; - ; - ; il a avalé
jrana ; جرانة ; nom ; - ; - ; grenouille
t9aDa ; تقاضا ; verbe ; - ; - ; il s’est épuisé
katb9ay ; كتبقاي ; verbe ; b1-40-b9a ; kat.كت.p+b9a.بقا.r+y.ي.s ; tu restes, à une femme
Sabra ; صابرة ; adjectif ; - ; - ; patiente
l3eSabiya ; العصبية ; nom ; - ; l.ال.a+3eSabiya.عصبية.r ; le mauvais caractère
ma_3emmer ; ما عمّر ; expression ; - ; - ; jamais
ma_yfout ; ما يفوت ; verbe ; - ; - ; il ne passera
n3awnou ; نعاونو ; verbe ; - ; n.ن.p+3awn.عاون.r+ou.و.o ; l’aider, avec « je »
SSara7a ; الصراحة ; nom ; a2-19-sara7a ; - ; franchement
5ewwaf ; خوّاف ; adjectif ; b1-43-5af ; - ; peureux
ti9 ; تيق ; verbe ; - ; - ; fais confiance
ma_tfe9dch ; ما تفقدش ; verbe ; - ; - ; ne perds pas
''')
# 1
E(1,'qcm',"Choisir le proverbe français le plus proche",'lli-zreb-t3ettel','vocabulaire',"Mot à mot : celui qui s’est pressé a pris du retard.",p="lli_zreb_t3eTTel. || Qui se presse arrive en retard.",c=["Rien ne sert de courir, il faut partir à point.","Petit à petit, l’oiseau fait son nid.","La nuit porte conseil."],b=0)
E(1,'trou',"Compléter : le proverbe",'matal','vocabulaire',"lmatal : le proverbe.",p="chnou kay3ni had lmatal? || Que| veut dire| ce| proverbe ?",s=3,d=['l7bel','sbe3'])
E(1,'transformation',"Même idée, avec tes mots : « celui qui se presse », au présent",'n:celui-qui','temps',"Au présent : lli kayzreb, kayt3eTTel.",p="lli zreb t3eTTel. || Celui qui| se presse| arrive en retard.",r=["lli kayzreb, kayt3eTTel. || Celui qui| se presse| arrive en retard.","lli kayzreb kaywSel m3eTTel. || Celui qui| se presse| arrive| en retard."])
E(1,'ordre',O,'n:celui-qui','ordre',"lli et son verbe, puis le résultat.",p="lli bgha ynje7, 5aSSou y5dem. || Celui qui| veut| réussir| doit| travailler.",o=[[3,4,0,1,2]])
E(1,'association',A,'matal 7ikma lli-zreb-t3ettel lli-fat-mat kif-kaygoulou','vocabulaire',"lli fat mat console ; lli zreb t3eTTel calme.",a=[('matal','proverbe'),('7ikma','sagesse'),('lli-zreb-t3ettel','qui se presse arrive en retard (proverbe)'),('lli-fat-mat','le passé est le passé (proverbe)'),('kif-kaygoulou','comme on dit')])
E(1,'trou',"Compléter : celui qui",'n:celui-qui','vocabulaire',"lli : celui qui, sans nommer personne.",p="lli ma_fhemch, ysewwel. || Celui qui| n’a pas compris,| qu’il demande.",s=0,d=['chkoun','wach'])
E(1,'trou',"Compléter : la sagesse",'7ikma','vocabulaire',"l7ikma : la qualité d’une personne sage.",p="lwalida 3endha l7ikma. || Ma mère| a| de la sagesse.",s=2,d=['lmatal','l7bel'])
E(1,'saisie',"Écrire le proverbe en darija",'lli-fat-mat','vocabulaire',"lli fat mat : trois mots.",e="Ton ami pense toujours à une vieille dispute. Dis-lui le proverbe : « Le passé est le passé. » (ce qui est passé : lli fat)",r=["lli_fat_mat. || Le passé est le passé.","nsa{oublie#verbe@a2-35-nsa}, lli_fat_mat. || Oublie,| le passé est le passé.","nsa{oublie#verbe@a2-35-nsa} hadchi, lli_fat_mat. || Oublie| ça,| le passé est le passé.","kif_kaygoulou: lli_fat_mat. || Comme on dit :| le passé est le passé."])
E(1,'saisie',W,'matal n:placer-proverbe','vocabulaire',"chnou kay3ni, puis had lmatal.",e="Demande ce que veut dire ce proverbe. (veut dire : kay3ni)",r=["chnou kay3ni had lmatal? || Que| veut dire| ce| proverbe ?","chnou ya3ni had lmatal? || Que| veut dire| ce| proverbe ?","had lmatal, chnou kay3ni? || Ce| proverbe,| que| veut-il dire ?","chnou lma3na dyal had lmatal? || Quel est| le sens| de| ce| proverbe ?","chnou m3na had lmatal? || Quel est| le sens| de ce| proverbe ?","ach kay3ni had lmatal? || Que| veut dire| ce| proverbe ?"])
E(1,'replique',Q,'lli-zreb-t3ettel','vocabulaire',"Pour quelqu’un qui va trop vite.",x="Karim s’habille en courant et sort avec deux chaussures différentes. Tu souris et tu lui dis un proverbe.",c=[("lli_fat_mat! || Le passé est le passé !",False,"Celui-là console d’un regret : ici, tout va trop vite."),("lli_zreb_t3eTTel! || Qui se presse arrive en retard !",True,"Oui : il va devoir remonter changer de chaussures."),("7ikma mezyana! ||1 Bonne |0sagesse !",False,"Ce n’est pas un proverbe, et Karim n’a rien dit de sage.")])
E(1,'saisie',R,'n:placer-proverbe lli-zreb-t3ettel','vocabulaire',"kif kaygoulou annonce le proverbe.",e="On te dit : « bghit nsali had l5edma f 5ems d9aye9! » Réponds : « Comme on dit : qui se presse arrive en retard. » (comme on dit : kif kaygoulou)",r=["kif_kaygoulou: lli_zreb_t3eTTel. || Comme on dit :| qui se presse arrive en retard.","lli_zreb_t3eTTel. || Qui se presse arrive en retard.","kima_kaygoulou: lli_zreb_t3eTTel. || Comme on dit :| qui se presse arrive en retard.","lmatal kaygoul: lli_zreb_t3eTTel. || Le proverbe| dit :| qui se presse arrive en retard.","kif_kaygoulou, lli_zreb_t3eTTel! || Comme on dit,| qui se presse arrive en retard !"])
u.lecon(1,"Celui qui se presse","comprendre un proverbe avec lli, et en demander le sens.",(0,3),['matal lli-zreb-t3ettel lli-fat-mat','7ikma kif-kaygoulou'],"Repère lli, « celui qui » : il ouvre beaucoup de proverbes.",'celui-qui-p-1 celui-qui-p-2 celui-qui-p-3',
 ("Dans « lli zreb t3eTTel », de qui parle-t-on ?",["De Karim, hier","De tous ceux qui se pressent","De celui qui pose la question"],1,"lli sans nom : tout le monde. Le passé vaut pour toujours."),'celui-qui',"Placer ton premier proverbe.")
# 2
E(2,'qcm',C,'3edd n:celui-qui','vocabulaire',"3eDDou l7nech : le serpent l’a mordu.",p="lli 3eDDou l7nech kay5af men l7bel. || Celui que|2 le serpent|1 a mordu| a peur| de| la corde.",c=["Le serpent a peur de celui qui a une corde.","Celui que le serpent a mordu a peur de la corde.","Celui qui a une corde ne craint pas le serpent."],b=1)
E(2,'trou',"Compléter : venimeux",'msmoum','vocabulaire',"msmoum : sa morsure est dangereuse.",p="3endak, had l7nech msmoum! || Attention,| ce| serpent| est venimeux !",s=3,d=['7akim','nadem'])
E(2,'transformation',"Même phrase, mais il m’a mordu, moi",'3edd','affixe',"« Moi », après le verbe : -ni.",p="lkelb 3eDDou. || Le chien| l’a mordu.",r=["lkelb 3eDDni. || Le chien| m’a mordu.","3eDDni lkelb. ||1 Le chien |0m’a mordu."])
E(2,'ordre',O,'7akim','ordre',"Le sujet, kan, puis le nom et sa qualité.",p="jeddi kan rajel 7akim. || Mon grand-père| était| un homme| sage.",o=[[1,0,2,3]])
E(2,'association',A,'msmoum 7bel lli-5af-nja 7akim matal','vocabulaire',"7akim : une personne ; 7bel : un objet.",a=[('msmoum','venimeux, empoisonné'),('7bel','corde'),('lli-5af-nja','prudence est mère de sûreté (proverbe)'),('7akim','sage'),('matal','proverbe')])
E(2,'trou',"Compléter : la corde",'7bel','vocabulaire',"l7bel : la corde.",p="3Tini l7bel, 3afak. || Donne-moi| la corde,| s’il te plaît.",s=1,d=['l7ikma','lmatal'])
E(2,'conjugaison',"Conjuguer « mordre » au présent négatif, avec « il »",'3edd/present','negation',"La négation entoure le verbe : ma kay…ch.",v=('3edd','present','3sm','negatif'),p="ma_t5afch, ma_kay3eDDch! || N’aie pas peur,| il ne mord pas !")
E(2,'saisie',W,'3edd/present','personne',"wach, le chien, puis kay3eDD.",e="Demande à un voisin si son chien mord. (ton chien : lkelb dyalek)",r=["wach lkelb dyalek kay3eDD? || Est-ce que|2 ton |1chien| mord ?","lkelb dyalek kay3eDD? ||1 Ton |0chien| mord ?","wach kay3eDD lkelb dyalek? || Est-ce que|3 ton |2chien|1 mord ?","wach had lkelb kay3eDD? || Est-ce que| ce| chien| mord ?","wach kelbek kay3eDD? || Est-ce que| ton chien| mord ?"])
E(2,'saisie',W,'7akim','vocabulaire',"kan rajel 7akim.",e="Dis que ton grand-père était un homme sage. (un homme : rajel)",r=["jeddi kan rajel 7akim. || Mon grand-père| était| un homme| sage.","jeddi kan 7akim. || Mon grand-père| était| sage.","kan jeddi 7akim. ||1 Mon grand-père |0était|2 sage.","kan jeddi rajel 7akim. ||1 Mon grand-père |0était| un homme| sage.","jeddi kan wa7ed rrajel 7akim. || Mon grand-père| était| un| homme| sage."])
E(2,'replique',Q,'lli-5af-nja','vocabulaire',"Conseiller la prudence.",x="Ton ami veut rouler la nuit en moto, sans casque et sans lumière. Tu veux le retenir.",c=[("lbes lkask. lli_5af_nja! || Mets| le casque.| Prudence est mère de sûreté !",True,"Oui : un vrai conseil, puis le proverbe."),("lli_fat_mat! || Le passé est le passé !",False,"Rien n’est encore arrivé."),("l7nech msmoum. || Le serpent| est venimeux.",False,"Il n’y a pas de serpent dans cette histoire.")])
E(2,'saisie',R,'3edd/passe','affixe',"3eDDni, puis le nom de l’animal.",e="On te demande : « malek? 3lach katjri? » Réponds : « Le chien m’a mordu ! » (le chien : lkelb)",r=["lkelb 3eDDni! || Le chien| m’a mordu !","3eDDni lkelb! ||1 Le chien |0m’a mordu !","klani lkelb! ||1 Le chien |0m’a mordu !","lkelb klani! || Le chien| m’a mordu !","3eDDni wa7ed lkelb! ||1,2 Un chien |0m’a mordu !","rah lkelb 3eDDni! ||1 Le chien|0,2 m’a mordu !"])
u.lecon(2,"Le serpent et la corde","parler d’une mauvaise expérience et conseiller la prudence.",(4,7),['3edd msmoum 7bel','lli-5af-nja 7akim'],"Repère qui mord et qui est mordu : la fin du verbe désigne la victime.",'celui-qui-p-4 3edd-p-1 3edd-p-7',
 ("Dans « lkelb 3eDDni », qui a été mordu ?",["Le chien","Lui","Moi"],2,"La fin -ni veut dire « moi »."),'celui-qui',"Raconter une petite mésaventure.")
# 3
E(3,'qcm',"Choisir la bonne situation",'sadi9-we9t-ddi9','vocabulaire',"L’ami, on le reconnaît au moment difficile.",p="SSadi9_we9t_DDi9! || C’est dans le besoin qu’on connaît ses amis !",c=["Un ami t’invite à une fête.","Un ami est toujours en retard.","Un ami vient t’aider quand tout va mal."],b=2)
E(3,'trou',"Compléter : un lion",'sbe3','vocabulaire',"sbe3 : un lion, et une personne courageuse.",p="weldi, sbe3! ma_bkach. || Mon fils,| un lion !| Il n’a pas pleuré.",s=1,d=['7nech','7bel'])
E(3,'transformation',"Même phrase, sans « si » : un ordre, puis le résultat",'n:fais-et-tu-verras','temps',"L’ordre, puis le verbe court : sewwel, t3ref.",p="ila sewwelti, ghadi_t3ref. || Si| tu demandes,| tu sauras.",r=["sewwel, t3ref. || Demande,| tu sauras.","sewwel w t3ref. || Demande| et| tu sauras.","sewwel, ghadi_t3ref. || Demande,| tu sauras."])
E(3,'ordre',O,'seffe9','ordre',"Le verbe, puis b et la main.",p="ma_t9derch tSeffe9 b yedd we7da. || Tu ne peux pas| applaudir| avec|4 une seule |3main.",o=[[2,3,4,0,1]])
E(3,'association',A,'sara7a-ra7a sadi9-we9t-ddi9 sbe3 5irha-f-ghirha 7akim','vocabulaire',"5irha f ghirha : l’occasion est passée, une autre viendra.",a=[('sara7a-ra7a','la franchise soulage (proverbe)'),('sadi9-we9t-ddi9','c’est dans le besoin qu’on connaît ses amis (proverbe)'),('sbe3','lion'),('5irha-f-ghirha','ce sera pour une prochaine fois'),('7akim','sage')])
E(3,'trou',"Compléter : tu sauras",'n:fais-et-tu-verras','temps',"Après l’ordre, le verbe reste court : t3ref.",p="sewwel, t3ref. || Demande,| tu sauras.",s=1,d=['3refti','kat3ref'])
E(3,'conjugaison',"Conjuguer « applaudir » au passé, avec « ils »",'seffe9/passe','personne',"« Ils » au passé : -ou.",v=('seffe9','passe','3p','affirmatif'),p="nnas kamlin Seff9ou. ||1 Tous |0les gens| ont applaudi.")
E(3,'saisie',W,'n:fais-et-tu-verras','temps',"fi9 bekri, puis tl9a.",e="Dis à un ami : « Lève-toi tôt, tu trouveras une place. » (lève-toi : fi9 ; une place : lblaSa)",r=["fi9 bekri, tl9a lblaSa. || Lève-toi| tôt,| tu trouveras| une place.","fi9 bekri, tl9a blaSa. || Lève-toi| tôt,| tu trouveras| une place.","nouD bekri, tl9a blaSa. || Lève-toi| tôt,| tu trouveras| une place.","nouD bekri, tl9a lblaSa. || Lève-toi| tôt,| tu trouveras| une place.","fi9 bekri w tl9a lblaSa. || Lève-toi| tôt| et| tu trouveras| une place.","fi9 bekri, ghadi_tl9a lblaSa. || Lève-toi| tôt,| tu trouveras| une place.","fi9 bekri bach tl9a lblaSa. || Lève-toi| tôt| pour| trouver| une place."])
E(3,'saisie',W,'seffe9/passe','vocabulaire',"Le sujet au pluriel, puis Seff9ou.",e="Dis que les gens ont applaudi. (les gens : nnas)",r=["nnas Seff9ou. || Les gens| ont applaudi.","Seff9ou nnas. ||1 Les gens |0ont applaudi.","nnas kamlin Seff9ou. ||1 Tous |0les gens| ont applaudi.","nnas Seff9ou bezzaf. || Les gens| ont|2 beaucoup |1applaudi."])
E(3,'replique',Q,'5irha-f-ghirha','vocabulaire',"Consoler après une occasion ratée.",x="Ton équipe vient de perdre un match amical. Ton voisin est déçu. Tu veux le consoler.",c=[("lli_5af_nja. || Prudence est mère de sûreté.",False,"Cela conseille la prudence, trop tard pour le match."),("3eDDni lkelb. ||1 Le chien |0m’a mordu.",False,"Cela n’a rien à voir avec le match."),("machi mouchkil, 5irha_f_ghirha! || Pas de| problème,| ce sera pour une prochaine fois !",True,"Oui : une autre occasion viendra.")])
E(3,'saisie',R,'sara7a-ra7a','vocabulaire',"SSara7a ra7a : la franchise repose.",e="On te demande : « wach ngoul lih l7e99? » Réponds : « Oui, la franchise soulage. » (franchise : SSara7a)",r=["iyeh, SSara7a_ra7a. || Oui,| la franchise soulage.","ah, SSara7a_ra7a. || Oui,| la franchise soulage.","SSara7a_ra7a. || La franchise soulage.","iyeh, goul lih l7e99, SSara7a_ra7a. || Oui,|1,2 dis-lui| la vérité,| la franchise soulage.","goul lih l7e99, SSara7a_ra7a. ||0,1 Dis-lui| la vérité,| la franchise soulage."])
u.lecon(3,"Demande, tu sauras","donner un conseil en deux verbes, consoler et remercier un ami.",(8,11),['sbe3 sara7a-ra7a sadi9-we9t-ddi9','seffe9 5irha-f-ghirha'],"Repère l’ordre, puis le résultat : le second verbe est court.",'fais-et-tu-verras-p-1 fais-et-tu-verras-p-4 fais-et-tu-verras-p-9',
 ("« Demande, tu sauras » se dit :",["sewwel, t3ref","sewwel, kat3ref","sewwel, 3refti"],0,"Le résultat se dit avec le verbe court : t3ref."),'fais-et-tu-verras',"Donner un conseil simple.")
# 4
E(4,'qcm',"Choisir la bonne situation",'l3in-basira','vocabulaire',"L’œil voit bien, mais la main est courte.",p="l3in_baSira_w_lyedd_9Sira. || J’aimerais bien, mais je n’ai pas les moyens.",c=["Tu vois mal de loin.","Tu voudrais acheter une voiture trop chère pour toi.","Tu as mal à la main."],b=1)
E(4,'trou',"Compléter : il y a anguille sous roche",'fiha-inna','vocabulaire',"fiha inna : cela cache quelque chose.",p="r5iS bezzaf! fiha_inna. ||1 Trop |0bon marché !| Il y a anguille sous roche.",s=2,d=['smen_w_3sel','5irha_f_ghirha'])
E(4,'transformation',"Même phrase, mais c’est toi qu’il appelle, et toi qui réponds",'n:fais-et-tu-verras','personne',"« Je » : n- devant le verbe.",p="3eyyeT lih daba, yjawbek. ||0,1 Appelle-le| maintenant,| il te répondra.",r=["3eyyeT liya daba, njawbek. ||0,1 Appelle-moi| maintenant,| je te répondrai."])
E(4,'ordre',O,'n:placer-proverbe matal','ordre',"lmatal, le verbe, puis le proverbe.",p="lmatal kaygoul: ljar_9bel_ddar. || Le proverbe| dit :| choisis ton voisin avant ta maison.",o=[[1,0,2]])
E(4,'association',A,'l3in-basira fiha-inna smen-w-3sel sedd-tl9a 9etra-b-9etra','vocabulaire',"sedd tl9a ma t7ell : économiser ; 9eTra b 9eTra : avancer peu à peu.",a=[('l3in-basira','j’aimerais bien, mais je n’ai pas les moyens (proverbe)'),('fiha-inna','il y a anguille sous roche'),('smen-w-3sel','en parfaite entente'),('sedd-tl9a','mets de côté, tu en auras plus tard (proverbe)'),('9etra-b-9etra','petit à petit, l’oiseau fait son nid (proverbe)')])
E(4,'trou',"Compléter : en parfaite entente",'smen-w-3sel','vocabulaire',"smen w 3sel : le smen et le miel vont bien ensemble.",p="7mati w mrati, smen_w_3sel. || Ma belle-mère| et| ma femme| s’entendent à merveille.",s=3,d=['fiha_inna','lli_fat_mat'])
E(4,'conjugaison',"Conjuguer « applaudir » au présent, avec « vous »",'seffe9/present','personne',"« Vous » au présent : kat-…-ou.",v=('seffe9','present','2p','affirmatif'),p="3lach katSeff9ou? || Pourquoi| applaudissez-vous ?")
E(4,'saisie',"Écrire l’expression en darija",'fiha-inna','vocabulaire',"fiha inna : deux mots.",e="Un vendeur propose un téléphone neuf à cent dirhams. Dis que c’est louche : « Il y a anguille sous roche. »",r=["fiha_inna. || Il y a anguille sous roche.","fih_inna. || Il y a anguille sous roche.","r5iS bezzaf, fiha_inna. ||1 Trop |0bon marché,| il y a anguille sous roche.","tilifoun b myat derhem? fiha_inna. || Un téléphone| à| cent| dirhams ?| Il y a anguille sous roche."])
E(4,'saisie',W,'smen-w-3sel','vocabulaire',"ana w jari, puis smen w 3sel.",e="Dis que ton voisin et toi vous vous entendez à merveille. (mon voisin : jari)",r=["ana w jari, smen_w_3sel. ||2 Mon voisin |1et |0moi,|3 nous nous entendons à merveille.","ana w jari smen_w_3sel. ||2 Mon voisin |1et |0moi|3 nous entendons à merveille.","ana w ljar dyali, smen_w_3sel. ||2,3 Mon voisin |1et |0moi,|4 nous nous entendons à merveille.","ana w jari b7al smen_w_3sel. ||2 Mon voisin |1et |0moi,|3,4 nous nous entendons à merveille.","7na smen_w_3sel, ana w jari. || Nous| nous entendons à merveille,|4 mon voisin |3et |2moi.","jari w ana, smen_w_3sel. || Mon voisin| et| moi,| nous nous entendons à merveille."])
E(4,'replique',Q,'9etra-b-9etra','vocabulaire',"Encourager quelqu’un qui avance lentement.",x="Une amie apprend l’arabe : deux lettres par semaine. Elle trouve que c’est trop lent. Tu veux l’encourager.",c=[("fiha_inna! || Il y a anguille sous roche !",False,"Rien n’est louche dans ses progrès."),("9eTra_b_9eTra_kay7mel_lwad! || Petit à petit, l’oiseau fait son nid !",True,"Oui : deux lettres par semaine, et bientôt tout l’alphabet."),("me3za_walaw_Taret! || Quelle tête de mule !",False,"Cela se dit de quelqu’un qui refuse d’admettre l’évidence.")])
E(4,'saisie',R,'l3in-basira','vocabulaire',"D’abord l’envie, puis le proverbe.",e="On te demande : « 3lach ma chritich had TToumoubil? » Réponds par le proverbe : « J’aimerais bien, mais je n’ai pas les moyens. » (l’œil : l3in ; la main : lyedd)",r=["l3in_baSira_w_lyedd_9Sira. || J’aimerais bien, mais je n’ai pas les moyens.","3ejbatni, walakin l3in_baSira_w_lyedd_9Sira. || Elle m’a plu,| mais| je n’ai pas les moyens.","kif_kaygoulou: l3in_baSira_w_lyedd_9Sira. || Comme on dit :| je n’ai pas les moyens.","ghalya bezzaf. l3in_baSira_w_lyedd_9Sira. || Elle est|1 trop |0chère.| Je n’ai pas les moyens."])
u.lecon(4,"L’œil et la main","choisir le bon proverbe pour une envie, un doute ou un projet.",(12,15),['l3in-basira fiha-inna smen-w-3sel','sedd-tl9a walaw-taret 9etra-b-9etra'],"Repère d’abord la situation, puis le proverbe qui la résume.",'placer-proverbe-p-5 placer-proverbe-p-8 placer-proverbe-p-10',
 ("Une affaire te semble louche. Tu dis :",["smen w 3sel","5irha f ghirha","fiha inna"],2,"fiha inna : il y a anguille sous roche."),'placer-proverbe',"Résumer une situation par un proverbe.")
# 5
E(5,'qcm',"Choisir la bonne situation",'kayde99-w-ygoul','vocabulaire',"Il frappe à la porte et demande qui est là.",p="kayde99_w_ygoul_chkoun! || Il fait l’innocent !",c=["Quelqu’un frappe, mais personne ne répond.","Un voisin vient souvent te rendre visite.","Il a mangé le gâteau, et il demande qui l’a mangé."],b=2)
E(5,'trou',"Compléter : ça saute aux yeux",'bayna-l-l3wer','vocabulaire',"bayna l l3wer : même un borgne le verrait.",p="houwa m3eSSeb, bayna_l_l3wer. || Il| est énervé,| ça saute aux yeux.",s=2,d=['kif_kaygoulou','lli_5af_nja'])
E(5,'transformation',"Même phrase, à une femme",'n:fais-et-tu-verras','accord',"À une femme : -i aux deux verbes.",p="sewwel, t3ref. || Demande,| tu sauras.",r=["sewwli, t3erfi. || Demande,| tu sauras."])
E(5,'ordre',O,'ma-3endek-fin-tehreb','ordre',"L’ordre, son complément, puis l’expression.",p="goul l7e99, ma_3endek_fin_tehreb! || Dis| la vérité,| tu n’as pas d’échappatoire !",o=[[2,0,1]])
E(5,'association',A,'kayde99-w-ygoul lfya9-bekri jwabou-3la-nabou bayna-l-l3wer ma-3endek-fin-tehreb','vocabulaire',"jwabou 3la nabou : toujours une réponse prête.",a=[('kayde99-w-ygoul','il fait l’innocent (proverbe)'),('lfya9-bekri','se lever tôt vaut de l’or (proverbe)'),('jwabou-3la-nabou','il a réponse à tout'),('bayna-l-l3wer','ça saute aux yeux'),('ma-3endek-fin-tehreb','tu n’as pas d’échappatoire')])
E(5,'trou',"Compléter : il a réponse à tout",'jwabou-3la-nabou','vocabulaire',"jwabou 3la nabou : la réponse est déjà sur ses dents.",p="Sghir, walakin jwabou_3la_nabou! || Il est petit,| mais| il a réponse à tout !",s=2,d=['lli_fat_mat','5irha_f_ghirha'])
E(5,'conjugaison',"Conjuguer « mordre » au futur, avec « il »",'3edd/futur','temps',"Le futur : ghadi, puis y3eDD.",v=('3edd','futur','3sm','affirmatif'),p="3endak, had lkelb ghadi_y3eDD! || Attention,| ce| chien| va mordre !")
E(5,'saisie',W,'n:placer-proverbe matal','vocabulaire',"kan7feD, puis matal jdid.",e="Dis que tu apprends un nouveau proverbe chaque jour. (j’apprends par cœur : kan7feD ; nouveau : jdid)",r=["kan7feD matal jdid koul_nhar. || J’apprends|2 un nouveau |1proverbe| chaque jour.","kan7feD koul_nhar matal jdid. || J’apprends| chaque jour|3 un nouveau |2proverbe.","koul_nhar kan7feD matal jdid. || Chaque jour,| j’apprends|3 un nouveau |2proverbe.","ana kan7feD matal jdid koul_nhar. || Moi,| j’apprends|3 un nouveau |2proverbe| chaque jour.","kant3ellem matal jdid koul_nhar. || J’apprends|2 un nouveau |1proverbe| chaque jour."])
E(5,'saisie',"Écrire le proverbe en darija",'lfya9-bekri','vocabulaire',"lfya9 bekri, puis b dheb mechri.",e="Ton fils ne veut pas se lever. Dis-lui le proverbe : « Se lever tôt vaut de l’or. » (acheté avec de l’or : b dheb mechri)",r=["lfya9_bekri_b_dheb_mechri. || Se lever tôt vaut de l’or.","nouD! lfya9_bekri_b_dheb_mechri. || Lève-toi !| Se lever tôt vaut de l’or.","nouD a weldi, lfya9_bekri_b_dheb_mechri. || Lève-toi,|1,2 mon fils,| se lever tôt vaut de l’or.","fi9! lfya9_bekri_b_dheb_mechri. || Lève-toi !| Se lever tôt vaut de l’or."])
E(5,'replique',Q,'lli-fat-mat n:placer-proverbe','vocabulaire',"Choisir le proverbe selon ce que ressent la personne.",x="Nadia regrette encore une dispute d’il y a trois ans. Tu veux la consoler.",c=[("lli_fat_mat, a nadia. || Le passé est le passé,|1,2 Nadia.",True,"Oui : il invite à tourner la page."),("lfya9_bekri_b_dheb_mechri. || Se lever tôt vaut de l’or.",False,"L’heure du réveil n’a rien à voir avec sa peine."),("kayde99_w_ygoul_chkoun! || Il fait l’innocent !",False,"C’est un reproche, pas une consolation.")])
E(5,'saisie',R,'kif-kaygoulou 9etra-b-9etra','vocabulaire',"Annonce le proverbe, puis dis-le.",e="On te demande : « kifach t3ellemti ddarija? » Réponds : « Petit à petit, l’oiseau fait son nid. » (goutte à goutte : 9eTra b 9eTra)",r=["9eTra_b_9eTra_kay7mel_lwad. || Petit à petit, l’oiseau fait son nid.","kif_kaygoulou: 9eTra_b_9eTra_kay7mel_lwad. || Comme on dit :| petit à petit, l’oiseau fait son nid.","chwiya b chwiya. 9eTra_b_9eTra_kay7mel_lwad! ||0,1,2 Petit à petit.| La rivière finit par déborder !"])
u.lecon(5,"Il frappe et demande qui est là","placer un proverbe au bon moment, avec le sourire.",(16,19),['kayde99-w-ygoul lfya9-bekri jwabou-3la-nabou','bayna-l-l3wer ma-3endek-fin-tehreb'],"Repère les trois idées de l’unité : lli pour « celui qui », l’ordre et son résultat, kif kaygoulou.",'celui-qui-p-1 fais-et-tu-verras-p-2 placer-proverbe-p-1',
 ("Pour annoncer un proverbe, on dit :",["ma 3endek fin tehreb","kif kaygoulou","bayna l l3wer"],1,"kif kaygoulou : « comme on dit »."),'placer-proverbe',"Consoler, conseiller ou taquiner avec un proverbe.",True)
ec=u.ec
for r,t in [
(10575,"lli_zreb_t3eTTel. || Qui se presse arrive en retard."),
(10576,"lli_fat_mat. || Le passé est le passé."),
(11289,"lli_5af_nja. || Prudence est mère de sûreté."),
(11288,"sedd_tl9a_ma_t7ell. || Mets de côté, tu en auras plus tard."),
(11290,"l3in_baSira_w_lyedd_9Sira. || J’aimerais bien, mais je n’ai pas les moyens."),
(11291,"SSara7a_ra7a. || La franchise soulage."),
(11292,"SSadi9_we9t_DDi9. || C’est dans le besoin qu’on connaît ses amis."),
(11293,"5irha_f_ghirha. || Ce sera pour une prochaine fois."),
(11286,"walaw_Taret_me3za. || Quelle tête de mule !"),
(11285,"kayde99_w_ygoul_chkoun. || Il fait l’innocent."),
(10574,"lfya9_bekri_b_dheb_mechri. || Se lever tôt vaut de l’or."),
(10539,"smen_w_3sel. || En parfaite entente."),
(10552,"fiha_inna. || Il y a anguille sous roche."),
(10538,"jwabou_3la_nabou. || Il a réponse à tout."),
(10540,"bayna_l_l3wer. || Ça saute aux yeux."),
(10544,"ma_3endek_fin_tehreb. || Tu n’as pas d’échappatoire."),
(5375,"kif_kaygoulou! || Comme on dit !"),
(8987,"ma_t9derch tSeffe9 b yedd we7da. || Tu ne peux pas| applaudir| avec|4 une seule |3main."),
(8073,"Seffe9! || Applaudis !"),
(8696,"3eDDou 7nech msmoum. ||1 Un serpent|2 venimeux|0 l’a mordu."),
(9451,"ma_kan3eDDch. || Je ne mords pas."),
(9452,"wach lkelb dyalek kay3eDD? || Est-ce que|2 ton |1chien| mord ?"),
(2090,"chkoun houwa l7akim dyal lghaba? || Qui| est| le sage| de| la forêt ?"),
(9943,"cheft sbe3. || J’ai vu| un lion."),
(2755,"ah, ana kangoul belli hada sbe3. || Oui,| moi,| je dis| que| c’est| un lion."),
(443,"kaynin ssbou3a w nnmoura f had lblaSa. || Il y a| des lions| et| des tigres| dans| cet| endroit."),
(8716,"l7nech SreT jrana. || Le serpent| a avalé| une grenouille."),
(272,"SSber… || La patience…"),
(9480,"t9aDa liya SSber. || Je suis|1 à bout|2 de patience."),
(12577,"kifach katb9ay Sabra 3la l3eSabiya dyali? || Comment| restes-tu| patiente| devant|5 mon |4mauvais caractère ?"),
(9348,"ma_3emmer lwe9t ma_yfout. ||0,1,2 Il n’est jamais trop tard."),
(4580,"fat l7al. ||0,1 C’est trop tard."),
(3381,"wach hadchi 3endou chi m3na? || Est-ce que| ça| a| un| sens ?"),
(12222,"a7sen naSi7a jatek? || Le meilleur| conseil| que tu aies reçu ?"),
(5478,"bghit naSi7a dyalek kifach n3awnou. || Je veux|2 ton |1conseil :| comment| l’aider ?"),
(1399,"wayeh, 7tta ana, SSara7a. || Oui,|1,2 moi aussi,| franchement."),
(7812,"ma_tkounch 5ewwaf. || Ne sois pas| peureux."),
(8604,"bchwiya! || Doucement !"),
(7485,"ti9 fiya. ||0,1 Fais-moi confiance."),
(1447,"ma_tfe9dch l2amal. || Ne perds pas| espoir."),
(9942,"3afak hDer bchwiya. || S’il te plaît,| parle| doucement."),
]: ec(r,t)

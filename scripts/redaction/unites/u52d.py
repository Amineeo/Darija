from u52c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:demander-tact','vocabulaire',"wach yemken lik : « pourrais-tu ». ne99eS men SSout : baisser le son.",p="wach yemken_lik tne99eS_men_SSout? || Est-ce que| tu pourrais| baisser le son ?",c=["Est-ce que tu pourrais baisser le son ?","Est-ce que tu entends ce son ?","Peut-être que le son est trop fort."],b=0)
E(1,'trou',"Compléter : la porte",'de99/passe','personne',"« J’ai frappé » : de99it.",p="de99it f lbab, walakin 7tta_wa7ed ma_jaweb. || J’ai frappé| à| la porte,| mais| personne| n’a répondu.",s=0,d=['de99iti','kayde99'])
E(1,'transformation',"Demander la même chose avec tact, avec yemken lik",'n:demander-tact','temps',"wach yemken lik, puis la forme courte : tsedd.",p="sedd lbab! || Ferme| la porte !",r=["wach yemken_lik tsedd lbab? || Est-ce que| tu pourrais| fermer| la porte ?","wach yemken_lik tsedd lbab, 3afak? || Est-ce que| tu pourrais| fermer| la porte,| s’il te plaît ?","3afak, wach yemken_lik tsedd lbab? || S’il te plaît,| est-ce que| tu pourrais| fermer| la porte ?"])
E(1,'ordre',O,'fou9ani','ordre',"Le voisin, l’étage, l’action, puis son objet.",p="ljar lfou9ani kaydir SSda3. || Le voisin| du dessus| fait| du bruit.")
E(1,'association',"Relier chaque mot à son sens",'yemken-lik fou9ani mjehhed soukkan sandik','vocabulaire',"Le contraire de fou9ani : te7tani, « du dessous ».",a=[('yemken-lik','tu peux, tu pourrais'),('fou9ani','d’en haut, du dessus'),('mjehhed','fort, bruyant (un son)'),('soukkan','habitants, résidents'),('sandik','syndic (de l’immeuble)')])
E(1,'trou',"Compléter : fort",'mjehhed','vocabulaire',"mjehhed : fort, pour un son.",p="SSout{le_son} mjehhed bezzaf. || Le son| est|2 trop |1fort.",s=1,d=['fou9ani','soukkan'])
E(1,'conjugaison',"Conjuguer « frapper » au présent, avec « il »",'de99/present','personne',"« Il » au présent : kay-.",v=('de99','present','3sm','affirmatif'),p="chkoun kayde99 f had lwe9t? || Qui| frappe|2 à |3cette |4heure-ci ?")
E(1,'saisie',W,'n:demander-tact','temps',"wach yemken lik, puis thDer, puis bchwiya.",e="Ton voisin téléphone très fort dans l’escalier. Demande-lui, avec tact, de parler doucement. (parler : thDer)",r=["wach yemken_lik thDer bchwiya? || Est-ce que| tu pourrais| parler| doucement ?","wach yemken_lik thDer bchwiya, 3afak? || Est-ce que| tu pourrais| parler| doucement,| s’il te plaît ?","3afak, wach yemken_lik thDer bchwiya? || S’il te plaît,| est-ce que| tu pourrais| parler| doucement ?","sme7_liya, wach yemken_lik thDer bchwiya? || Pardon,| est-ce que| tu pourrais| parler| doucement ?","wach t9der thDer bchwiya, 3afak? || Est-ce que| tu peux| parler| doucement,| s’il te plaît ?"])
E(1,'saisie',W,'mjehhed','vocabulaire',"SSout, puis mjehhed bezzaf.",e="Dis que le son est trop fort. (le son : SSout)",r=["SSout{le_son} mjehhed bezzaf. || Le son| est|2 trop |1fort.","had SSout{le_son} mjehhed bezzaf. || Ce| son| est|3 trop |2fort.","SSout{le_son} bezzaf mjehhed. || Le son| est trop| fort.","SSout{le_son} mjehhed. || Le son| est fort."])
E(1,'replique',Q,'de99/imperatif n:demander-tact','vocabulaire',"On s’excuse d’abord, puis on parle du problème.",x="Il est onze heures du soir. Ton voisin écoute de la musique très fort. Il ouvre la porte.",c=[("wach nta 7me9? || Est-ce que| tu| es fou ?",False,"La dispute commence tout de suite."),("smou7at 3la SSda3. wach yemken_lik tne99eS_men_SSout? || Pardon| pour| le dérangement.| Est-ce que| tu pourrais| baisser le son ?",True,"Oui : une excuse, puis une demande claire."),("ljar lfou9ani mrebbi. || Le voisin| du dessus| est bien élevé.",False,"Tu ne lui demandes rien.")])
E(1,'saisie',R,'fou9ani','vocabulaire',"ljar, puis lfou9ani.",e="Le syndic te demande : « chkoun kaydir SSda3? » Réponds : « Le voisin du dessus. »",r=["ljar lfou9ani. || Le voisin| du dessus.","ljar lfou9ani kaydir SSda3. || Le voisin| du dessus| fait| du bruit.","ljar lli fou9i. || Le voisin| qui| est au-dessus de moi.","houwa ljar lfou9ani. || C’est| le voisin| du dessus."])
u.lecon(1,"Un bruit chaque nuit","aborder un voisin et lui demander quelque chose avec tact.",(0,3),['yemken-lik fou9ani mjehhed','ne99es-men-ssout soukkan sandik de99'],"Repère le début de chaque demande : wach yemken lik, puis ce que l’on demande.",'demander-tact-p-1 demander-tact-p-3 demander-tact-p-4',
 ("« Pourrais-tu fermer la porte ? », à un homme, se dit :",["wach yemken lik katsedd lbab?","wach yemken lik tsedd lbab?","wach yemken lik sedd lbab?"],1,"yemken lik, puis la forme courte : tsedd."),'demander-tact',"Frapper chez le voisin du dessus.")
# 2
E(2,'qcm',C,'n:ne-plus-faire','vocabulaire',"ma tb9ach + forme courte : « arrête de ».",p="ma_tb9ach tdir SSda3 f llil. || Arrête| de faire| du bruit| la|4 nuit.",c=["Tu ne fais jamais de bruit la nuit.","Il reste du bruit la nuit.","Arrête de faire du bruit la nuit."],b=2)
E(2,'trou',"Compléter : la perceuse",'chnyour','vocabulaire',"chnyour : on perce les murs avec.",p="chkoun kay5eddem chnyour daba? || Qui| utilise| la perceuse| maintenant ?",s=2,d=['mTer9a','SouniT'])
E(2,'transformation',"Même demande, mais à une femme",'n:ne-plus-faire','accord',"À une femme : ma tb9aych, puis le verbe avec -i.",p="ma_tb9ach tghewwet! || Arrête| de crier !",r=["ma_tb9aych tghewwti! || Arrête| de crier !"])
E(2,'ordre',O,'n:soit-soit','ordre',"imma et le premier choix, wella et le second.",p="imma 9bel l3echra, wella nhar ssebt. || Soit| avant| dix heures,| soit|4 le| samedi.",o=[[0,4,5,3,1,2]])
E(2,'association',"Relier chaque mot à son sens",'chnyour mter9a sounit ghwat mdabza','vocabulaire',"lghwat : les cris. lmdabza : la bagarre.",a=[('chnyour','perceuse'),('mter9a','marteau'),('sounit','sonnette'),('ghwat','cris'),('mdabza','bagarre, dispute violente')])
E(2,'conjugaison',"Conjuguer « se mettre d’accord » au passé, avec « nous »",'tfahem/passe','personne',"« Nous » au passé : -na.",v=('tfahem','passe','1p','affirmatif'),p="tfahemna m3a ljiran. || Nous nous sommes mis d’accord| avec| les voisins.")
E(2,'trou',"Compléter : la sonnette",'sounit','vocabulaire',"SSouniT est en panne : il faut frapper.",p="SSouniT 5aser, de99 f lbab. || La sonnette| est en panne,| frappe| à| la porte.",s=0,d=['lmTer9a','lmdabza'])
E(2,'saisie',W,'n:ne-plus-faire','temps',"ma ghadich, puis n3awedha.",e="Tu as fait du bruit cette nuit. Promets : « Je ne le referai pas. » (le refaire, avec « je » : n3awedha)",r=["ma_ghadich n3awedha. ||0,1 Je ne le referai pas.","smou7at, ma_ghadich n3awedha. || Désolé,|1,2 je ne le referai pas.","Safi, ma_ghadich n3awedha. || D’accord,|1,2 je ne le referai pas.","kanwa3dek, ma_ghadich n3awedha. || Je te promets,|1,2 je ne le referai pas.","ma_ghadich n3awed. ||0,1 Je ne recommencerai pas.","ma_ghadich yt3awed. ||0,1 Cela ne se reproduira pas."])
E(2,'saisie',W,'nsedde3','negation',"ma bghitch, puis nSedde3ek.",e="Avant de parler du problème, dis : « Je ne veux pas te déranger. » (te déranger : nSedde3ek)",r=["ma_bghitch nSedde3ek. || Je ne veux pas| te déranger.","sme7_liya, ma_bghitch nSedde3ek. || Pardon,| je ne veux pas| te déranger.","smou7at, ma_bghitch nSedde3ek. || Désolé,| je ne veux pas| te déranger."])
E(2,'replique',Q,'mdabza ghwat','vocabulaire',"Refuser la dispute sans céder.",x="Un voisin énervé crie dans l’escalier et te montre le poing.",c=[("lghwat ma_ghadich y3awen. yallah nhDrou bchwiya. || Les cris|1,2 ne vont pas aider.| Allez,| parlons| doucement.",True,"Oui : tu restes calme, et tu proposes de parler."),("3Tini lmTer9a! || Donne-moi| le marteau !",False,"Il pourrait mal comprendre !"),("goul liya chi noukta. || Dis|1 -moi|2,3 une blague.",False,"Ce n’est pas le moment de rire.")])
E(2,'saisie',R,'n:soit-soit','vocabulaire',"imma, le premier jour, wella, le second.",e="On te demande : « imta n9der n5eddem chnyour? » Réponds : « Soit le samedi, soit le dimanche. »",r=["imma ssebt, wella l7edd. || Soit| samedi,| soit| dimanche.","imma nhar ssebt, wella nhar l7edd. || Soit|1 le| samedi,| soit|4 le| dimanche.","imma ssebt, imma l7edd. || Soit| samedi,| soit| dimanche.","t9der imma ssebt, wella l7edd. || Tu peux,| soit| samedi,| soit| dimanche.","ya_imma ssebt, wella l7edd. || Soit| samedi,| soit| dimanche.","ya_imma ssebt, ya_imma l7edd. || Soit| samedi,| soit| dimanche."])
u.lecon(2,"La perceuse de Mourad","demander d’arrêter et proposer un autre moment.",(4,7),['chnyour mter9a nsedde3 tfahem imma','sounit ghwat mdabza'],"Repère ce que l’on demande d’arrêter, et à qui l’on parle : un homme, une femme ou plusieurs.",'ne-plus-faire-p-1 ne-plus-faire-p-5 ne-plus-faire-p-6',
 ("« Arrête de crier », à un homme, se dit :",["ma tb9ach katghewwet","ma tb9ach tghewwet","ma b9ach kayghewwet"],1,"ma tb9ach, puis la forme courte. ma b9ach kayghewwet : « il ne crie plus »."),'ne-plus-faire',"Demander la fin d’un bruit.")
# 3
E(3,'qcm',C,'kay9ter','vocabulaire',"kay9eTTer : l’eau tombe goutte à goutte.",p="lma kay9eTTer men lfou9. || L’eau| goutte| d’|3 en haut.",c=["Il n’y a plus d’eau en haut.","L’eau goutte d’en haut.","Il boit de l’eau en haut."],b=1)
E(3,'trou',"Compléter : un seau",'stel','vocabulaire',"sTel : on y recueille l’eau.",p="7eTT sTel te7t lma. || Mets| un seau| sous| l’eau.",s=1,d=['s9ef','9adous'])
E(3,'transformation',"Même phrase, avec « nous »",'tfahem/futur','personne',"« Nous » au futur : ghadi n-…-ou.",p="ghadi_ntfahem m3a ljar. || Je vais me mettre d’accord| avec| le voisin.",r=["ghadi_ntfahmou m3a ljar. || Nous allons nous mettre d’accord| avec| le voisin."])
E(3,'ordre',O,'s9ef','ordre',"Il y a, quoi, où.",p="kayn lma f s9ef lkouzina. || Il y a| de l’eau| au| plafond| de la cuisine.",o=[[2,3,4,0,1],[1,0,2,3,4]])
E(3,'association',"Relier chaque mot à son sens",'s9ef 9adous stel kay9ter m39oul','vocabulaire',"L’eau goutte du plafond ; le seau la recueille.",a=[('s9ef','plafond'),('9adous','tuyau, canalisation'),('stel','seau'),('kay9ter','il goutte (l’eau)'),('m39oul','raisonnable, juste')])
E(3,'trou',"Compléter : raisonnable",'m39oul','vocabulaire',"machi m39oul : ce n’est pas juste, pas raisonnable.",p="hadchi machi m39oul! || Ça| n’est pas| raisonnable !",s=2,d=['mjehhed','fou9ani'])
E(3,'conjugaison',"Conjuguer « frapper » au futur, avec « je »",'de99/futur','personne',"« Je » au futur : ghadi n-.",v=('de99','futur','1s','affirmatif'),p="ghadi_nde99 3endou daba. || Je vais frapper| chez lui| maintenant.")
E(3,'saisie',W,'9adous','vocabulaire',"l9adous, puis 5aser ou therres.",e="Appelle le plombier et dis que le tuyau est cassé. (cassé : therres)",r=["l9adous therres. || Le tuyau| est cassé.","l9adous 5aser. || Le tuyau| est abîmé.","l9adous mherres. || Le tuyau| est cassé.","rah l9adous therres. ||1 Le tuyau |0,2est cassé."])
E(3,'saisie',W,'n:demander-tact','vocabulaire',"wach yemken lik, tSle7, puis l9adous.",e="Demande avec tact à ton voisin de réparer le tuyau. (réparer : tSle7)",r=["wach yemken_lik tSle7 l9adous? || Est-ce que| tu pourrais| réparer| le tuyau ?","wach yemken_lik tSle7 l9adous, 3afak? || Est-ce que| tu pourrais| réparer| le tuyau,| s’il te plaît ?","3afak, wach yemken_lik tSle7 l9adous? || S’il te plaît,| est-ce que| tu pourrais| réparer| le tuyau ?","wach yemken_lik tSle7 had l9adous? || Est-ce que| tu pourrais| réparer| ce| tuyau ?","wach t9der tSle7 l9adous, 3afak? || Est-ce que| tu peux| réparer| le tuyau,| s’il te plaît ?"])
E(3,'replique',Q,'kay9ter n:soit-soit','vocabulaire',"Partager les tâches règle souvent le problème.",x="L’eau goutte chez toi. Ton voisin est désolé : « chnou ndirou? »",c=[("nta tSle7 l9adous, w ana nchri sTel. || Toi,| tu répares| le tuyau,| et| moi,| j’achète| un seau.",True,"Oui : chacun fait sa part."),("lma bared lyoum. || L’eau| est froide| aujourd’hui.",False,"Cela ne règle rien."),("ma_tb9ach tghenni. || Arrête| de chanter.",False,"Il ne chante pas !")])
E(3,'saisie',R,'m39oul','vocabulaire',"iyeh, puis m39oul.",e="Ton voisin propose : « ana n5elleS l9adous, w nta tchri sTel. » Réponds : « Oui, c’est raisonnable. »",r=["iyeh, m39oul. || Oui,| c’est raisonnable.","iyeh, hadchi m39oul. || Oui,| c’est| raisonnable.","m39oul, mttafe9. || C’est raisonnable,| d’accord.","iyeh, m39oul, tfahemna. || Oui,| c’est raisonnable,| nous sommes d’accord.","m39oul. || C’est raisonnable."])
u.lecon(3,"Le plafond qui goutte","signaler un dégât et trouver qui fait quoi.",(8,11),['s9ef kay9ter 9adous','stel m39oul'],"Repère comment chaque phrase propose un choix ou partage les tâches.",'soit-soit-p-1 soit-soit-p-4 soit-soit-p-5',
 ("« Soit aujourd’hui, soit demain » se dit :",["imma lyoum, wella ghedda","imma lyoum, w ghedda","wella lyoum, imma ghedda"],0,"imma ouvre le choix, wella le ferme."),'soit-soit',"Régler une fuite avec le voisin.")
# 4
E(4,'qcm',C,'masmou7','vocabulaire',"masmou7 : permis. nblaSi : me garer.",p="wach masmou7 nblaSi hna? || Est-ce qu’|1 il est permis| de me garer| ici ?",c=["Est-ce que je suis bien garé ?","Est-ce que tu vas te garer ici ?","Est-ce qu’il est permis de me garer ici ?"],b=2)
E(4,'trou',"Compléter : le trottoir",'troutwar','vocabulaire',"ttrouTwar : on y marche, on ne s’y gare pas.",p="ma_tblaSich fou9 ttrouTwar! || Ne te gare pas| sur| le trottoir !",s=2,d=['lkoulwar','zzbel'])
E(4,'transformation',"Même phrase, mais à plusieurs personnes",'n:ne-plus-faire','accord',"À plusieurs : ma tb9awch, puis le verbe avec -ou.",p="ma_tb9ach tl3eb f lkoulwar. || Arrête| de jouer| dans| le couloir.",r=["ma_tb9awch tl3bou f lkoulwar. || Arrêtez| de jouer| dans| le couloir."])
E(4,'ordre',O,'zbel','ordre',"Le sujet, « encore », puis le lieu.",p="zzbel ba9i f lkoulwar. || La poubelle| est encore| dans| le couloir.",o=[[1,0,2,3],[0,2,3,1]])
E(4,'association',"Relier chaque mot à son sens",'masmou7 nblasi troutwar zbel koulwar','vocabulaire',"Le contraire de masmou7 : mamnou3.",a=[('masmou7','permis, autorisé'),('nblasi','me garer (avec « je »)'),('troutwar','trottoir'),('zbel','poubelle, ordures'),('koulwar','couloir')])
E(4,'conjugaison',"Conjuguer « se mettre d’accord » au présent, avec « nous »",'tfahem/present','personne',"« Nous » au présent : kan-…-ou.",v=('tfahem','present','1p','affirmatif'),p="7na dima kantfahmou. || Nous,|2 nous nous mettons |1toujours |2d’accord.")
E(4,'trou',"Compléter : le couloir",'koulwar','vocabulaire',"lkoulwar : le passage entre les appartements.",p="nle3bou imma hna, wella f lkoulwar. || Jouons| soit| ici,| soit| dans| le couloir.",s=5,d=['s9ef','ttrouTwar'])
E(4,'saisie',W,'n:ne-plus-faire','temps',"ma tb9ach, puis tblaSi hna.",e="Un voisin se gare toujours devant ta porte. Demande-lui d’arrêter de se garer ici. (te garer : tblaSi)",r=["ma_tb9ach tblaSi hna. || Arrête| de te garer| ici.","3afak, ma_tb9ach tblaSi hna. || S’il te plaît,| arrête| de te garer| ici.","ma_tb9ach tblaSi hna, 3afak. || Arrête| de te garer| ici,| s’il te plaît.","wach yemken_lik ma_tb9ach tblaSi hna? || Est-ce que| tu pourrais| arrêter| de te garer| ici ?","ma_tblaSich hna, 3afak. || Ne te gare pas| ici,| s’il te plaît.","ma_tb9ach tblaSi 9eddam bab ddar. || Arrête| de te garer| devant|3,4 la porte de la maison."])
E(4,'saisie',W,'zbel','vocabulaire',"5errej, puis zzbel.",e="Demande à ton fils de sortir la poubelle, s’il te plaît. (sors : 5errej)",r=["5errej zzbel, 3afak. || Sors| la poubelle,| s’il te plaît.","3afak, 5errej zzbel. || S’il te plaît,| sors| la poubelle.","wach yemken_lik t5errej zzbel, 3afak? || Est-ce que| tu pourrais| sortir| la poubelle,| s’il te plaît ?","5errej zzbel lyoum, 3afak. || Sors| la poubelle| aujourd’hui,| s’il te plaît."])
E(4,'replique',Q,'nblasi masmou7','vocabulaire',"Expliquer, puis proposer une autre place.",x="Une voisine se gare sur le trottoir. Elle te demande : « wach masmou7 nblaSi hna? »",c=[("zzbel ba9i f lkoulwar. || La poubelle| est encore| dans| le couloir.",False,"Elle parle de sa voiture."),("la, mamnou3. blaSi moura l3imara. || Non,| c’est interdit.| Gare-toi| derrière| l’immeuble.",True,"Oui : tu réponds, et tu lui donnes une solution."),("ana lli kanghenni f ddouch. || C’est moi| qui| chante| sous| la douche.",False,"Cela n’a rien à voir.")])
E(4,'saisie',R,'tfahem/passe','vocabulaire',"iyeh, puis tfahemna.",e="Ta femme te demande : « wach tfahemti m3a ljar? » Réponds : « Oui, nous nous sommes mis d’accord. »",r=["iyeh, tfahemna. || Oui,| nous nous sommes mis d’accord.","iyeh, Safi, tfahemna. || Oui,| ça y est,| nous nous sommes mis d’accord.","iyeh, tfahemna m3a_ba3Diyatna. || Oui,| nous nous sommes mis d’accord| ensemble.","tfahemna, l7emdoullah. || Nous nous sommes mis d’accord,| Dieu merci.","iyeh, tfahemt m3ah. || Oui,| je me suis mis d’accord| avec lui."])
u.lecon(4,"Une chose à te dire","écouter un reproche et parler des règles de l’immeuble.",(12,15),['nblasi masmou7 troutwar','zbel koulwar'],"Repère comment on demande un service, une permission ou un moment pour parler.",'demander-tact-p-8 demander-tact-p-9 demander-tact-p-11',
 ("« Est-ce que je peux me garer ici ? » se dit :",["wach mamnou3 nblaSi hna?","wach masmou7 kanblaSi hna?","wach masmou7 nblaSi hna?"],2,"masmou7, puis la forme courte : nblaSi. mamnou3 : interdit."),'demander-tact',"Parler des règles de l’immeuble.")
# 5
E(5,'qcm',C,'n:ne-plus-faire','vocabulaire',"ma b9ach kay- : il a arrêté.",p="daba lkelb ma_b9ach kaynbe7. || Maintenant,| le chien|3 n’aboie |2plus.",c=["Maintenant, le chien n’aboie plus.","Le chien aboie encore.","Maintenant, il n’y a plus de chien."],b=0)
E(5,'trou',"Compléter : curieux",'fdouli','vocabulaire',"fDouli : il veut tout savoir des autres.",p="jarna chwiya fDouli. || Notre voisin| est un peu| curieux.",s=2,d=['mrebbi','masmou7'])
E(5,'transformation',"Même promesse, mais le problème est le sujet",'kayt3awed n:ne-plus-faire','personne',"yt3awed : « cela se reproduit ».",p="ma_ghadich n3awedha. ||0,1 Je ne le referai pas.",r=["ma_ghadich yt3awed. ||0,1 Cela ne se reproduira pas.","hadchi ma_ghadich yt3awed. || Cela|1,2 ne se reproduira pas.","had lmouchkil ma_ghadich yt3awed. || Ce| problème|2,3 ne se reproduira pas."])
E(5,'ordre',O,'n:soit-soit','ordre',"L’accord, sa qualité, puis pour qui.",p="hada ttifa9 mezyan{bon#adjectif} l koulchi. || C’est|1 un |2bon |1accord| pour| tout le monde.")
E(5,'association',"Relier chaque mot à son sens",'kaynbe7 fdouli mrebbi kayt3awed ttifa9','vocabulaire',"mrebbi est un compliment ; fDouli, plutôt un reproche.",a=[('kaynbe7','il aboie'),('fdouli','curieux, indiscret'),('mrebbi','bien élevé, poli'),('kayt3awed','il se répète, cela se reproduit'),('ttifa9','accord, arrangement')])
E(5,'conjugaison',"Conjuguer « frapper » au présent, avec « ils »",'de99/present','personne',"« Ils » au présent : kay-…-ou.",v=('de99','present','3p','affirmatif'),p="ljiran kayde99ou f l7iT. || Les voisins| tapent| au| mur.")
E(5,'trou',"Compléter : bien élevés",'mrebbi','accord',"« Les enfants » : pluriel, mrebbiyin.",p="wlad jari mrebbiyin. || Les enfants| de mon voisin| sont bien élevés.",s=2,d=['mrebbi','mrebbiya'])
E(5,'saisie',W,'kaynbe7','personne',"kelbek, puis kaynbe7 koul lila.",e="Dis à ton voisin que son chien aboie chaque nuit. (ton chien : kelbek)",r=["kelbek kaynbe7 koul_lila{chaque_nuit}. || Ton chien| aboie| chaque nuit.","lkelb dyalek kaynbe7 koul_lila{chaque_nuit}. ||1 Ton |0chien| aboie| chaque nuit.","koul_lila{chaque_nuit} kelbek kaynbe7. || Chaque nuit,| ton chien| aboie.","kelbek kaynbe7 dima f llil. || Ton chien| aboie| toujours| la|4 nuit.","sme7_liya, kelbek kaynbe7 koul_lila{chaque_nuit}. || Pardon,| ton chien| aboie| chaque nuit."])
E(5,'saisie',W,'n:soit-soit','temps',"imma tne99eS…, wella tsedd….",e="Propose un choix à ton voisin : « Soit tu baisses le son, soit tu fermes la porte. » (tu fermes : tsedd)",r=["imma tne99eS_men_SSout, wella tsedd lbab. || Soit| tu baisses le son,| soit| tu fermes| la porte.","imma tne99eS_men_SSout, imma tsedd lbab. || Soit| tu baisses le son,| soit| tu fermes| la porte.","imma tsedd lbab, wella tne99eS_men_SSout. || Soit| tu fermes| la porte,| soit| tu baisses le son.","ya_imma tne99eS_men_SSout, wella tsedd lbab. || Soit| tu baisses le son,| soit| tu fermes| la porte."])
E(5,'replique',Q,'ljar-9bel-ddar kayt3awed','vocabulaire',"Accepter des excuses et tourner la page.",x="Ton voisin s’excuse pour la fête d’hier : « smou7at, ma ghadich yt3awed. »",c=[("nta fDouli! || Tu| es curieux !",False,"Il s’excuse : ce n’est pas le moment de l’attaquer."),("wach masmou7 nblaSi? || Est-ce qu’|1 il est permis| de me garer ?",False,"Cela n’a rien à voir."),("ma3lich. ljar_9bel_ddar! || Ce n’est pas grave.| « Choisis ton voisin avant ta maison ! »",True,"Oui : le proverbe rappelle que le voisin compte plus que tout.")])
E(5,'saisie',R,'ttifa9','vocabulaire',"iyeh, puis hada ttifa9 mezyan.",e="Le syndic demande : « wach mttafe9? » Réponds : « Oui, c’est un bon accord. »",r=["iyeh, hada ttifa9 mezyan{bon#adjectif}. || Oui,| c’est|2 un |3bon |2accord.","iyeh, ttifa9 mezyan{bon#adjectif}. || Oui,|1 c’est un |2bon |1accord.","mttafe9, hada ttifa9 mezyan{bon#adjectif}. || D’accord,| c’est|2 un |3bon |2accord.","iyeh, mttafe9, hada ttifa9 mezyan{bon#adjectif}. || Oui,| d’accord,| c’est|3 un |4bon |3accord."])
u.lecon(5,"Le voisin avant la maison","conclure un accord et rester en bons termes.",(16,19),['kaynbe7 fdouli kayt3awed','mrebbi ttifa9 ljar-9bel-ddar'],"Repère ce que chacun promet, et ce qui a déjà cessé.",'ne-plus-faire-p-3 ne-plus-faire-p-4 ne-plus-faire-p-12',
 ("« Cela ne se reproduira pas » se dit :",["ma ghadich n3awed","ma ghadich yt3awed","ma b9ach kayt3awed"],1,"yt3awed a pour sujet le problème. n3awed : « je recommence »."),'ne-plus-faire',"Conclure un accord entre voisins.",True)
u.defs('''
tlou7 ; تلوح ; verbe ; - ; t.ت.p+lou7.لوح.r ; jeter, avec « tu »
lmeska ; المسكة ; nom ; - ; l.ال.a+meska.مسكة.r ; le chewing-gum
ssi ; السي ; expression ; - ; - ; monsieur
boujem3a ; بوجمعة ; nom ; - ; - ; Boujemaa
l2a3chab ; الأعشاب ; nom ; - ; l.ال.a+2a3chab.أعشاب.r ; les herbes
kayzidou ; كيزيدو ; verbe ; a2-17-zid ; kay.كي.p+zid.زيد.r+ou.و.s ; ils ajoutent
ma_3emmerni ; ما عمّرني ; adverbe ; a2-30-ma3emmri ; - ; jamais, pour moi
t7errek ; تحرّك ; verbe ; - ; t.ت.p+7errek.حرّك.r ; bouger, avec « tu »
ma_tchouf ; ما تشوف ; verbe ; - ; - ; voir (sans voir)
rrekba ; الركبة ; nom ; a1-09-rekba ; r.ال.a+rekba.ركبة.r ; le genou
ma_katbanch ; ما كتبانش ; verbe ; - ; - ; elle ne semble pas
jer7a ; جرحة ; nom ; a2-23-jer7a ; - ; blessure
bli ; بلي ; connecteur ; - ; - ; comme, que
ma_3arefch ; ما عارفش ; verbe ; - ; - ; je ne sais pas
asasan ; أساساً ; adverbe ; - ; - ; au fond
ghadi_t3Tih ; غادي تعطيه ; verbe ; a2-32-3ta ; - ; tu vas lui donner
listi9ala ; الاستقالة ; nom ; b1-44-sti9ala ; l.ال.a+isti9ala.استقالة.r ; la démission
tSennet ; تصنّت ; verbe ; - ; - ; écoute
tsme3 ; تسمع ; verbe ; a2-30-sme3 ; t.ت.p+sme3.سمع.r ; entendre, avec « tu »
ma_tdirch ; ما تديرش ; verbe ; a1-01-dar ; - ; ne fais pas
kay3ayer ; كيعاير ; verbe ; - ; kay.كي.p+3ayer.عاير.r ; il insulte
bila ; بلّي ; connecteur ; - ; - ; que
nwerrek ; نورّك ; verbe ; - ; n.ن.p+werrek.ورّك.r ; appuyer, avec « je »
wa7id ; وحيد ; adjectif ; - ; - ; seul
ban_lik ; بان ليك ; expression ; - ; - ; tu en penses
l5rin ; الخرين ; adjectif ; - ; l.ال.a+5rin.خرين.r ; les autres
kayt9asmou ; كيتقاسمو ; verbe ; b1-45-n9esmou ; kay.كي.p+t9asm.تقاسم.r+ou.و.s ; ils partagent
2afkarkoum ; أفكاركم ; nom ; a1-15-fikra ; 2afkar.أفكار.r+koum.كم.o ; vos idées
2ananas ; أناناس ; nom ; - ; - ; ananas
mSedde3ek ; مصدّعك ; adjectif ; nsedde3 ; mSedde3.مصدّع.r+ek.ك.o ; en train de te déranger
ma_tberzeTnich ; ما تبرزطنيش ; verbe ; b1-42-kanberzet ; - ; ne me dérange pas
ma_ndirch ; ما نديرش ; verbe ; a1-01-dar ; - ; ne pas faire, avec « je »
ma_ghan5ellich ; ما غنخلّيش ; verbe ; a1-14-5elli ; - ; je ne laisserai pas
3awtani ; عاوتاني ; adverbe ; - ; - ; encore une fois
ma_nb9awch ; ما نبقاوش ; verbe ; b1-40-b9a ; - ; arrêter de, avec « nous »
n7ellou ; نحلّو ; verbe ; a1-07-7ell ; n.ن.p+7ell.حلّ.r+ou.و.s ; régler, avec « nous »
''')
ec=u.ec
for r,t in [
(255,"sme7_liya, wach katsme3 had SSda3? || Excuse-moi,| est-ce que| tu entends| ce| bruit ?"),
(510,"tSennet, katsme3 had SSda3? || Écoute,| tu entends| ce| bruit ?"),
(6101,"wach t9der tsme3 had SSda3? || Est-ce que| tu peux| entendre| ce| bruit ?"),
(8500,"ma_tdirch SSda3. || Ne fais pas| de bruit."),
(5877,"chi blaSa ma_fihach SSda3 bezzaf. || Un| endroit| où il n’y a pas|4 trop |3de bruit."),
(456,"kaySouni. || Ça sonne."),
(2965,"thedden, lghwat ma_ghadich y3awen. || Calme-toi,| les cris|2,3 ne vont pas aider."),
(9415,"kan kay3ayer w kayghewwet. ||0,1 Il insultait| et| criait."),
(453,"mttafe9 bila 5aSSni nwerrek 3lih? || Es-tu d’accord| que| je dois| appuyer| dessus ?"),
(848,"mttafe9 m3ak, kount wa7id. || Je suis d’accord| avec toi,| j’étais| seul."),
(966,"ttafe9na… bSSe7a! || Nous sommes d’accord…| bon appétit !"),
(2087,"ach ban_lik f wa7ed ttifa9? || Que| penses-tu|2 d’|3,4 un accord ?"),
(8616,"mttafe9. || D’accord."),
(6849,"blati, koun mrebbi! || Attends,| sois| poli !"),
(3052,"wach 3endek Sout mjehhed? || Est-ce que| tu as| une voix| forte ?"),
(2350,"wa5a thDer chwiya b jjehd, 3afak? || Tu veux bien| parler| un peu|3 plus|4 fort,| s’il te plaît ?"),
(1397,"wach kat3ref kifach tghewwet b jjehd, wella tghenni b jjehd? || Est-ce que| tu sais| comment| crier|4,5 très fort| ou| chanter|8,9 très fort ?"),
(853,"wach ssoukkan l5rin kayt9asmou m3akoum 2afkarkoum? || Est-ce que| les |2autres |1habitants |3partagent |4,5vos idées ?"),
(8352,"lkelb dyalou kaynbe7 bezzaf. ||1 Son |0chien| aboie| beaucoup."),
(384,"yemken kansme3 chi_7edd kay3eyyeT men lfou9. || Je crois| entendre| quelqu’un| appeler| d’|5 en haut."),
(9273,"malek fDouli? || Pourquoi es-tu| si curieux ?"),
(9287,"ma_tkounch fDouli. || Ne sois pas| curieux."),
(1400,"ila kan 5aSSna nb9aw hna kter, yemken_lik t5dem. ||0,1 Si| nous devons| rester| ici| plus,| tu peux| travailler."),
(5974,"wach hadchi masmou7 bih? || Est-ce que| c’est|2,3 permis ?"),
(1743,"ma_3endich l7e99 ngoul! || Je n’ai pas| le droit| de le dire !"),
(1199,"hadchi machi m39oul. || Ça| n’est pas| raisonnable."),
(322,"m39oula. || C’est raisonnable."),
(9970,"ma_bghitch nSedde3ek. || Je ne veux pas| te déranger."),
(4790,"wach mSedde3ek? || Est-ce que| je te dérange ?"),
(1124,"ma_bghitch nberzTek. || Je ne veux pas| te déranger."),
(8102,"ma_tberzeTnich. || Ne me dérange pas."),
(4076,"kan7awel ma_ndirch SSda3. || J’essaie| de ne pas faire| de bruit."),
(8374,"kayde99 f lbab. || Il frappe| à| la porte."),
(4624,"bghitini nde99 lbiban? || Tu veux que je| frappe| aux portes ?"),
(9768,"ma_t3awedhach. || Ne recommence pas."),
(1100,"ma_ghan5ellich hadchi yt3awed 3awtani. || Je ne laisserai pas| cela| se reproduire| encore."),
(9262,"5aSSna ma_nb9awch ntla9aw. || Nous devons| arrêter| de nous voir."),
(3096,"5ellina nl9aw 7ell. || Laisse-nous| trouver| une solution."),
(317,"kifach kayban lik yemken n7ellou hadchi? || Comment|1,2 penses-tu| qu’on pourrait| régler| cela ?"),
(4082,"w zid_3liha jirani jjdad fchkel. || Et| en plus,| mes |3nouveaux |2voisins| sont bizarres."),
(12320,"ana m9tan3a belli n9edrou ntfahmou{nous_comprendre}. || Je| suis convaincue| que| nous pouvons| nous comprendre."),
(348,"wa5a, 3afak tlou7 dik lmeska f zzbel. || D’accord,| s’il te plaît,| jette| ce| chewing-gum| à| la poubelle."),
(487,"llah_y5lef_3lik, a ssi boujem3a. || Merci,|1,2 monsieur| Boujemaa."),
(6726,"llah_ybarek_fik. || Que Dieu te bénisse."),
(10324,"moul_ddar. || Le maître de maison."),
(11926,"l2a3chab w l3eTriya kayzidou lmada9 bla mel7a. || Les herbes| et| les épices| ajoutent| du goût| sans| sel."),
(1445,"ma_3emmerni ghadi nje7, 7sen liya ndir bna9eS men daba. || Je ne|1,2 réussirai jamais,| mieux vaut| pour moi|5,6 laisser tomber| dès| maintenant."),
(12509,"SSbagha hiya lhiwaya dyali. || La peinture| est|3 mon |2passe-temps."),
(2620,"7it t7errek bla ma_tchouf m3a jer7a f rrekba ma_katbanch bli fikra mezyana. || Parce que| bouger| sans| voir,| avec| une blessure| au| genou,| ne semble pas| être|11 une bonne |10idée."),
(185,"ana ma_3arefch lblaSa dyal ga3 lma9adir 7ettal daba. || Moi,| je ne connais pas| la place| de| tous| les ingrédients,| jusqu’à| maintenant."),
(69,"asasan nta te7t DDeghT daba. || Au fond,| tu es| sous| pression| maintenant."),
(1039,"ghadi_t3Tih listi9ala dyalek. || Tu vas lui donner|2 ta |1démission."),
]: ec(r,t)

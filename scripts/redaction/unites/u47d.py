from u47c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:suivre-dossier','vocabulaire',"fin wSel : « où est-il arrivé ? », donc « où en est… ? ».",p="fin wSel ddousi dyali? || 0,1Où en est|3 mon |2dossier ?",c=["Où ai-je mis mon dossier ?","Qui a pris mon dossier ?","Où en est mon dossier ?"],b=2)
# 1
E(1,'qcm',C,'n:rapporter-info','vocabulaire',"9rit belli : « j’ai lu que ».",p="9rit belli ljtima3 ttelgha. || J’ai lu| que| la réunion| a été annulée.",c=["J’ai lu que la réunion a été annulée.","On m’a dit que la réunion commence.","J’ai écrit à la directrice."],b=0)
E(1,'trou',"Compléter : que",'n:rapporter-info','vocabulaire',"belli relie les deux phrases : « que ».",p="sme3t belli kayna chchta ghedda. || J’ai entendu| qu’|il y aura| de la pluie| demain.",s=1,d=['lli','bach'])
E(1,'transformation',"Poser la même question pour la photo (ttSwira)",'n:rapporter-info','accord',"ttSwira est féminin : jat.",p="mnin ja had lma9al? || D’où| vient| cet| article ?",r=["mnin jat had ttSwira? || D’où| vient| cette| photo ?","had ttSwira mnin jat? || 0Cette |1photo,| d’où| vient-elle ?"])
E(1,'ordre',O,'n:rapporter-info','ordre',"Le verbe, belli, puis la phrase telle quelle.",p="galou liya belli rra2is jay ghedda. || On|1 m’|0a dit| que| le président| vient| demain.",o=[[0,1,2,5,3,4]])
E(1,'association',"Relier chaque mot à son sens",'2a5bar jarida radyou 9anat ma9al','vocabulaire',"ma9al : un texte dans un journal. jarida : le journal entier.",a=[('2a5bar','les infos, les nouvelles'),('jarida','journal'),('radyou','radio'),('9anat','chaîne (de télévision, de vidéos)'),('ma9al','article (de presse)')])
E(1,'trou',"Compléter : ont dit",'n:rapporter-info','personne',"« Ils ont dit » : galou, avec -ou.",p="galou f rradyou belli TTri9 mesdouda. || Ils ont dit| à| la radio| que| la route| est fermée.",s=0,d=['gal','kaygoul'])
E(1,'trou',"Compléter : croire",'nsedde9','personne',"n- pour « je » : nSedde9.",p="ma_n9derch nSedde9 had l5bar! || Je ne peux pas| croire| cette| nouvelle !",s=1,d=['nmse7','ncharji'])
E(1,'saisie',W,'2a5bar','vocabulaire',"wach chefti, puis l2a5bar.",e="Demande à un ami s’il a vu les infos.",r=["wach chefti l2a5bar? || Est-ce que| tu as vu| les infos ?","chefti l2a5bar? || As-tu vu| les infos ?","wach chefti l2a5bar lyoum? || Est-ce que| tu as vu| les infos| aujourd’hui ?","wach chefti l5barat? || Est-ce que| tu as vu| les infos ?","chefti l5barat? || As-tu vu| les infos ?"])
E(1,'saisie',W,'n:rapporter-info','vocabulaire',"mnin ja, puis had l5bar. On entend aussi mnin jat : pour certains, 5bar est féminin.",e="Demande d’où vient cette nouvelle. (cette nouvelle : had l5bar)",r=["mnin ja had l5bar? || D’où| vient| cette| nouvelle ?","mnin jat had l5bar? || D’où| vient| cette| nouvelle ?","had l5bar mnin jat? || 0Cette |1nouvelle,| d’où| vient-elle ?","had l5bar mnin ja? || 0Cette |1nouvelle,| d’où| vient-elle ?"])
E(1,'replique',Q,'n:reagir-info n:rapporter-info','vocabulaire',"Demander la source, c’est la meilleure première réaction.",x="Un collègue te dit : « 9rit belli ghedda ma kaynach l5edma! »",c=[("5ellit lih koumountir. || 0Je |1lui |0ai laissé| un commentaire.",False,"Cela ne répond pas à ce qu’il dit."),("bSSe7? fin 9ritiha? || Ah bon ?| Où| l’as-tu lu ?",True,"Oui : tu t’étonnes et tu demandes la source."),("l7erb salat. || La guerre| est finie.",False,"On ne parle pas de guerre.")])
E(1,'saisie',R,'n:rapporter-info','vocabulaire',"f, puis la source : f l2a5bar, f jjarida, f fisbouk. « Je l’ai entendue » : sme3tou, car 5bar est masculin ici ; sme3tha s’entend aussi.",e="On te demande : « fin sme3ti had l5bar? » Réponds : « Aux infos. »",r=["f l2a5bar. || Aux| infos.","sme3tou f l2a5bar. || Je l’ai entendue| aux| infos.","sme3tha f l2a5bar. || Je l’ai entendue| aux| infos.","sme3t had l5bar f l2a5bar. || J’ai entendu| cette| nouvelle| aux| infos.","f l5barat. || Aux| infos."])
u.lecon(1,"Tu as vu les infos ?","rapporter une nouvelle et dire d’où elle vient.",(0,3),['2a5bar jarida ma9al nsedde9','radyou 9anat'],"Repère belli : ce qui suit est la nouvelle elle-même.",'rapporter-info-p-1 rapporter-info-p-2 rapporter-info-p-6',
 ("« J’ai entendu que… » se dit :",["sme3t lli…","sme3t bach…","sme3t belli…"],2,"Après « entendre », « lire » ou « dire », « que » se dit belli."),'rapporter-info',"Raconter une nouvelle du matin.")
# 2
E(2,'qcm',C,'mzewwer','vocabulaire',"mzewwra : « fausse, truquée ».",p="had ttSwira mzewwra. || Cette| photo| est truquée.",c=["Cette photo est célèbre.","Cette photo est ancienne.","Cette photo est truquée."],b=2)
E(2,'trou',"Compléter : truqué, faux",'mzewwer','accord',"Un mot masculin, lvidyou : mzewwer.",p="had lvidyou mzewwer. || Cette| vidéo| est fausse.",s=2,d=['mzewwra','7a9i9i'])
E(2,'transformation',"Dire le contraire",'n:reagir-info','negation',"On nie avec machi, devant bSSe7.",p="hadchi bSSe7. || C’est| vrai.",r=["hadchi machi bSSe7. || Ça| n’est pas| vrai.","machi bSSe7. || Ce n’est pas| vrai.","hadchi machi S7i7. || Ça| n’est pas| vrai.","la, hadchi machi bSSe7. || Non,| ça| n’est pas| vrai."])
E(2,'conjugaison',"Conjuguer « commenter » au passé, avec « elle »",'3elle9/passe','accord',"« Elle » au passé : -at.",v=('3elle9','passe','3sf','affirmatif'),p="nadia 3ell9at 3la ttSwira. || Nadia| a commenté|2,3 la photo.")
E(2,'ordre',O,'chabaka','ordre',"wach, le verbe, puis had et le nom.",p="wach 3refti had chchabaka jjdida? || Est-ce que| tu connais| ce|4 nouveau |3réseau ?",o=[])
E(2,'association',"Relier chaque mot à son sens",'fisbouk koumountir chabaka kamira 7a9i9i','vocabulaire',"7a9i9i est le contraire de mzewwer.",a=[('fisbouk','Facebook'),('koumountir','commentaire'),('chabaka','réseau'),('kamira','caméra, appareil photo'),('7a9i9i','vrai, réel')])
E(2,'trou',"Compléter : la photo",'n:reagir-info','vocabulaire',"3elle9 3la, puis ce que l’on commente.",p="bezzaf d nnas 3ell9ou 3la ttSwira. || Beaucoup| de| gens| ont commenté|4,5 la photo.",s=5,d=['kamira','fisbouk'])
E(2,'saisie',W,'mzewwer','accord',"ttSwira est féminin : mzewwra.",e="Dis que cette photo est truquée.",r=["had ttSwira mzewwra. || Cette| photo| est truquée.","hadi tSwira mzewwra. || C’est| une photo| truquée.","ttSwira mzewwra. || La photo| est truquée.","had ttSwira machi 7a9i9iya. || Cette| photo| n’est pas| vraie."])
E(2,'saisie',W,'n:reagir-info nsedde9','personne',"ma n9derch, puis nSedde9.",e="On t’annonce une nouvelle incroyable. Dis que tu ne peux pas le croire.",r=["ma_n9derch nSedde9! || Je ne peux pas| le croire !","ma_n9derch nSedde9 hadchi! || Je ne peux pas| croire| ça !","ma_n9derch nSedde9 had l5bar! || Je ne peux pas| croire| cette| nouvelle !","ma_n9derch nteyye9! || Je ne peux pas| le croire !","ma_9dertch nSedde9! || Je n’ai pas pu| le croire !","ma_9dertch nteyye9! || Je n’ai pas pu| le croire !"])
E(2,'replique',Q,'n:reagir-info','vocabulaire',"Dis ton doute, puis donne ta raison.",x="Une amie te montre une photo de neige sur la plage d’Agadir, en août.",c=[("blati, had ttSwira mzewwra! || Attends,| cette| photo| est truquée !",True,"Oui : tu dis clairement ton doute."),("bghit ncharji lbatri. || Je voudrais| charger| la batterie.",False,"Elle te parle d’une photo."),("hada mouchkil 7a9i9i. || C’est| un problème| réel.",False,"Rien ne prouve que la photo est vraie.")])
E(2,'saisie',R,'n:reagir-info 2icha3a','vocabulaire',"la, puis hadi ghir 2icha3a.",e="On te demande : « wach had l5bar bSSe7? » Réponds que non, c’est seulement une rumeur.",r=["la, hadi ghir 2icha3a. || Non,| c’est| seulement| une rumeur.","la, ghir 2icha3a. || Non,| seulement| une rumeur.","hadi ghir 2icha3a. || C’est| seulement| une rumeur.","la, machi bSSe7, hadi ghir 2icha3a. || Non,| ce n’est pas| vrai,| c’est| seulement| une rumeur.","la, hadchi machi bSSe7, ghir 2icha3a. || Non,| ça| n’est pas| vrai,| seulement| une rumeur."])
u.lecon(2,"Une drôle de photo","dire qu’une image ou une nouvelle est fausse.",(4,8),['mzewwer 7a9i9i 2icha3a 3elle9','fisbouk chabaka kamira koumountir'],"Repère comment on dit qu’une chose est vraie, ou fausse.",'reagir-info-p-3 reagir-info-p-6 reagir-info-p-9',
 ("« Ce n’est pas vrai » se dit :",["hadchi ma bSSe7ch","hadchi machi bSSe7","hadchi bla bSSe7"],1,"bSSe7 se nie avec machi."),'reagir-info',"Commenter une photo étonnante.")
# 3
E(3,'qcm',C,'kayde77ek','vocabulaire',"kayDe77ek, avec 7 doublé : « il fait rire ».",p="had lvidyou kayDe77ek bezzaf. || Cette| vidéo| est |3très |2drôle.",c=["Je ris beaucoup avec mes amis.","Cette vidéo est très drôle.","Cette vidéo fait très peur."],b=1)
E(3,'trou',"Compléter : explique-moi",'fehhemni','affixe',"Le h est doublé : fehhemni, « fais-moi comprendre ».",p="fehhemni had lma9al, 3afak. || Explique-moi| cet| article,| s’il te plaît.",s=0,d=['mse7','kayDe77ek'])
E(3,'transformation',"Dire la même chose avec « faire peur »",'n:verbes-derives','vocabulaire',"kay5ewwef : « il fait peur ».",p="had lfilm kayDe77ek. || Ce| film| fait rire.",r=["had lfilm kay5ewwef. || Ce| film| fait peur."])
E(3,'ordre',O,'n:verbes-derives','ordre',"Le sujet, le verbe, puis la langue et la personne.",p="nadia kat9erri l3arbiya l SSghar. || Nadia| enseigne| l’arabe| aux| petits.",o=[[1,0,2,3,4],[0,1,3,4,2]])
E(3,'trou',"Compléter : le scandale",'fdi7a','vocabulaire',"fDi7a : le scandale, la honte publique.",p="hadi fDi7a! nnas kamlin kayhDerou 3liha. || C’est| un scandale !|2,3 Tout le monde|5 en |4parle.",s=1,d=['jarida','kamira'])
E(3,'association',"Relier chaque mot à son sens",'kan9erri fehhemni kay5ewwef 2icha3a kanncher','vocabulaire',"kan9ra : j’étudie. kan9erri : j’enseigne.",a=[('kan9erri','j’enseigne'),('fehhemni','explique-moi, fais-moi comprendre'),('kay5ewwef','il fait peur'),('2icha3a','rumeur'),('kanncher','je publie')])
E(3,'conjugaison',"Conjuguer « partager » au passé, avec « je »",'charek/passe','personne',"« Je » au passé : charekt.",v=('charek','passe','1s','affirmatif'),p="charekt had lvidyou m3a S7abi. || J’ai partagé| cette| vidéo| avec| mes amis.")
E(3,'saisie',W,'fehhemni','affixe',"fehhemni, avec h doublé.",e="Demande poliment à un ami de t’expliquer.",r=["fehhemni, 3afak. || Explique-moi,| s’il te plaît.","3afak fehhemni. || S’il te plaît,| explique-moi.","fehhemni hadchi, 3afak. || Explique-moi| ça,| s’il te plaît.","3afak, fehhemni hadchi. || S’il te plaît,| explique-moi| ça.","chre7 liya, 3afak. || 0,1Explique-moi,| s’il te plaît.","3afak chre7 liya. || S’il te plaît,|1,2 explique-moi.","chre7 liya hadchi, 3afak. || 0,1Explique-moi| ça,| s’il te plaît."])
E(3,'saisie',W,'kan9erri','affixe',"kan9erri, avec r doublé.",e="Dis que tu enseignes l’arabe.",r=["kan9erri l3arbiya. || J’enseigne| l’arabe.","ana kan9erri l3arbiya. || Moi,| j’enseigne| l’arabe."])
E(3,'replique',Q,'n:reagir-info kayde77ek','vocabulaire',"Réagis à ce que l’on te montre : drôle, triste, effrayant…",x="Un ami te montre une vidéo de son chat qui a peur d’un concombre.",c=[("hadi fDi7a! || C’est| un scandale !",False,"Le mot est bien trop fort pour un chat."),("bghit nktachef lmeghrib. || Je voudrais| découvrir| le Maroc.",False,"Cela n’a pas de rapport."),("hhh, kayDe77ek bezzaf! SifTou liya. || Ha ha,|2 très |1drôle !|3,4 Envoie-le-moi.",True,"Oui : tu réagis et tu demandes la vidéo.")])
E(3,'saisie',R,'charek/passe','personne',"iyeh, puis charektha : -ha pour la photo.",e="On te demande : « wach charekti ttSwira? » Réponds que oui, tu l’as partagée.",r=["iyeh, charektha. || Oui,| je l’ai partagée.","iyeh, charekt ttSwira. || Oui,| j’ai partagé| la photo.","ah, charektha. || Oui,| je l’ai partagée.","iyeh, charektha f fisbouk. || Oui,| je l’ai partagée| sur| Facebook.","charektha. || Je l’ai partagée.","iyeh, charektha m3a S7abi. || Oui,| je l’ai partagée| avec| mes amis."])
u.lecon(3,"Faire rire, faire peur","reconnaître un verbe à partir d’un autre.",(9,12),['fehhemni kayde77ek kay5ewwef kan9erri','charek fdi7a kanncher'],"Repère la lettre doublée : qui fait quoi à qui ?",'verbes-derives-p-1 verbes-derives-p-2 verbes-derives-p-12',
 ("« Cette nouvelle fait peur » se dit :",["had l5bar kay5ewwef","had l5bar kay5af","had l5bar 5ayef"],0,"5af : avoir peur. 5ewwef : faire peur."),'verbes-derives',"Décrire une vidéo à un ami.")
# 4
E(4,'qcm',C,'nmse7','vocabulaire',"mse7 : effacer, essuyer.",p="5aSSni nmse7 had lmisaj. || Je dois| effacer| ce| message.",c=["Je dois envoyer ce message.","Je dois lire ce message.","Je dois effacer ce message."],b=2)
E(4,'trou',"Compléter : charger",'ncharji','personne',"n- pour « je » : ncharji.",p="bghit ncharji ttilifoun. || Je voudrais| charger| le téléphone.",s=1,d=['nktachef','nSedde9'])
E(4,'transformation',"Dire le même conseil à une femme",'nmse7','accord',"À une femme, l’ordre finit par -i.",p="mse7 lmisaj daba! || Efface| le message| maintenant !",r=["mse7i lmisaj daba! || Efface| le message| maintenant !","mse7i daba lmisaj! || Efface| maintenant| le message !"])
E(4,'ordre',O,'oudyou','ordre',"Le verbe et liya, puis la chose.",p="SifeT liya wa7ed loudyou, 3afak. || 0,1Envoie-moi|2,3 un message vocal,| s’il te plaît.",o=[[4,0,1,2,3]])
E(4,'conjugaison',"Conjuguer « commenter » au présent, avec « ils »",'3elle9/present','personne',"« Ils » au présent : kay-…-ou.",v=('3elle9','present','3p','affirmatif'),p="nnas kay3ell9ou 3la l2a5bar. || Les gens| commentent|2,3 les infos.")
E(4,'association',"Relier chaque mot à son sens",'oudyou kouneksyoun ncharji nmse7 2ichhar','vocabulaire',"ncharji : pour la batterie comme pour un fichier.",a=[('oudyou','message vocal, audio'),('kouneksyoun','connexion internet'),('ncharji','télécharger, charger (avec « je »)'),('nmse7','effacer (avec « je »)'),('2ichhar','publicité')])
E(4,'trou',"Compléter : la connexion",'kouneksyoun','vocabulaire',"t9ila : « lente », mot à mot « lourde ».",p="lkouneksyoun t9ila lyoum. || La connexion| est lente| aujourd’hui.",s=0,d=['jjarida','2ichhar'])
E(4,'saisie',W,'nmse7','personne',"5aSSni, puis nmse7 avec n- pour « je ».",e="Dis que tu dois effacer ce message.",r=["5aSSni nmse7 had lmisaj. || Je dois| effacer| ce| message.","ana 5aSSni nmse7 had lmisaj. || Moi,| je dois| effacer| ce| message."])
E(4,'saisie',W,'oudyou','vocabulaire',"SifeT liya, puis oudyou.",e="Demande à un ami de t’envoyer un message vocal.",r=["SifeT liya oudyou. || 0,1Envoie-moi| un message vocal.","SifeT liya oudyou, 3afak. || 0,1Envoie-moi| un message vocal,| s’il te plaît.","SifeT liya wa7ed loudyou, 3afak. || 0,1Envoie-moi|2,3 un message vocal,| s’il te plaît.","3afak SifeT liya wa7ed loudyou. || S’il te plaît,|1,2 envoie-moi|3,4 un message vocal.","3afak SifeT liya oudyou. || S’il te plaît,|1,2 envoie-moi| un message vocal.","SifeT liya wa7ed loudyou. || 0,1Envoie-moi|2,3 un message vocal."])
E(4,'replique',Q,'charek/imperatif','vocabulaire',"Conseille calmement, sans accuser.",x="Un ami veut partager une nouvelle dont personne ne connaît la source.",c=[("ma_tcharekch had l5bar, yemken ghir 2icha3a. || Ne partage pas| cette| nouvelle,| c’est peut-être| seulement| une rumeur.",True,"Oui : tu conseilles et tu expliques pourquoi."),("SifeT liya oudyou. || 0,1Envoie-moi| un message vocal.",False,"Cela ne l’aide pas à décider."),("nta keddab! || Toi,| tu es un menteur !",False,"Il n’a pas menti : il ne sait pas.")])
E(4,'saisie',R,'kouneksyoun','vocabulaire',"7it, puis la raison : lkouneksyoun t9ila.",e="On te demande : « 3lach ma jawebtinich? » Réponds que la connexion est lente. (lente : t9ila)",r=["7it lkouneksyoun t9ila. || Parce que| la connexion| est lente.","lkouneksyoun t9ila. || La connexion| est lente.","sme7_liya, lkouneksyoun t9ila. || Désolé,| la connexion| est lente.","smou7at, lkouneksyoun t9ila. || Désolé,| la connexion| est lente.","7it lkouneksyoun kanet t9ila. || Parce que| la connexion|2,3 était lente.","smou7at, 7it lkouneksyoun t9ila. || Désolé,| parce que| la connexion| est lente.","lkouneksyoun t9ila lyoum. || La connexion| est lente| aujourd’hui.","lantirnit t9ila. || Internet| est lent."])
u.lecon(4,"Efface-la !","partager, effacer, envoyer.",(13,15),['nmse7 oudyou','ncharji kouneksyoun 2ichhar'],"Repère qui fait l’action : quelle terminaison pour « je » ?",'verbes-derives-p-11 verbes-derives-p-9 rapporter-info-p-11',
 ("À une femme, « ne la partage pas » se dit :",["ma tcharkihach","ma tcharekhach","ma charkihach"],0,"tcharki, avec -i pour une femme, puis -ha pour « la »."),'verbes-derives',"Régler un petit problème de téléphone.")
# 5
E(5,'qcm',C,'n:rapporter-info','vocabulaire',"3la 7sab : « selon ».",p="3la_7sab jjarida, l7erb salat. || Selon| le journal,| la guerre| est finie.",c=["Le journal ne parle pas de la guerre.","Selon le journal, la guerre est finie.","Selon le journal, le pays est en crise."],b=1)
E(5,'trou',"Compléter : crise",'2azma','vocabulaire',"f 2azma : « en crise ».",p="kaygoulou belli lblad f 2azma. || On dit| que| le pays| est en| crise.",s=4,d=['7erb','9anat'])
E(5,'transformation',"Dire que c’est une rumeur, sans source : on dit que…",'n:rapporter-info','personne',"« On dit » : kaygoulou, au pluriel.",p="rra2is jay ghedda. || Le président| vient| demain.",r=["kaygoulou belli rra2is jay ghedda. || On dit| que| le président| vient| demain.","kaygoulou rra2is jay ghedda. || On dit que| le président| vient| demain.","galou belli rra2is jay ghedda. || On a dit| que| le président| vient| demain."])
E(5,'ordre',O,'n:reagir-info','ordre',"f naDari d’abord, puis ton avis.",p="f_naDari hada mouchkil 7a9i9i. || À mon avis,| c’est| un problème| réel.",o=[[1,2,3,0]])
E(5,'trou',"Compléter : découvrir",'nktachef','personne',"bghit, puis n- pour « je ».",p="bghit nktachef l3alam. || Je voudrais| découvrir| le monde.",s=1,d=['kanncher','nmse7'])
E(5,'association',"Relier chaque mot à son sens",'siyasa ra2is 7erb 2azma l3alam','vocabulaire',"ra2is : le président d’un pays, d’un club ou d’une entreprise.",a=[('siyasa','politique'),('ra2is','président'),('7erb','guerre'),('2azma','crise'),('l3alam','le monde')])
E(5,'conjugaison',"Conjuguer « partager » au futur, avec « nous »",'charek/futur','personne',"« Nous » au futur : ghadi n-…-ou.",v=('charek','futur','1p','affirmatif'),p="ghadi_ncharkou had lma9al ghedda. || Nous allons partager| cet| article| demain.")
E(5,'saisie',W,'n:rapporter-info','vocabulaire',"9rit belli, puis la phrase telle quelle.",e="Dis que tu as lu que le président vient demain. (le président vient : rra2is jay)",r=["9rit belli rra2is jay ghedda. || J’ai lu| que| le président| vient| demain.","9rit belli ghedda rra2is jay. || J’ai lu| que| demain| le président| vient.","ana 9rit belli rra2is jay ghedda. || Moi,| j’ai lu| que| le président| vient| demain."])
E(5,'saisie',W,'siyasa','vocabulaire',"ma bghitch nhDer 3la, puis ssiyasa.",e="Dis que tu ne veux pas parler de politique. (parler, avec « je » : nhDer)",r=["ma_bghitch nhDer 3la ssiyasa. || Je ne veux pas| parler| de| la politique.","ana ma_bghitch nhDer 3la ssiyasa. || Moi,| je ne veux pas| parler| de| la politique.","ma_bghitch nhDer f ssiyasa. || Je ne veux pas| parler| de| la politique."])
E(5,'replique',Q,'n:reagir-info','vocabulaire',"Donne un avis prudent, et garde la porte ouverte.",x="Au café, on te demande : « chnou ban lik f had l5bar? » Tu n’es pas sûr qu’elle soit vraie.",c=[("5aSSni nmse7 lmisaj. || Je dois| effacer| le message.",False,"On te demande ton avis."),("ana kan9erri l3arbiya. || Moi,| j’enseigne| l’arabe.",False,"Cela ne répond pas."),("f_naDari, yemken ghir 2icha3a. mnin ja? || À mon avis,| c’est peut-être| seulement| une rumeur.| D’où| ça vient ?",True,"Oui : un avis prudent, puis une question sur la source.")])
E(5,'saisie',R,'n:rapporter-info','ordre',"9bel ma, puis le verbe : 9bel ma ncharek.",e="On te demande : « fou9ach katsewwel mnin ja l5bar? » Réponds : « Avant de partager. »",r=["9bel_ma ncharek. || Avant de| partager.","9bel_ma ncharkou. || Avant de| le partager.","9bel_ma ncharekha. || Avant de| la partager.","9bel_ma ncharek hadchi. || Avant de| partager| ça.","kansewwel 9bel_ma ncharek. || Je demande| avant de| partager.","9bel_ma ncharek l5bar. || Avant de| partager| la nouvelle.","dima 9bel_ma ncharek. || Toujours| avant de| partager."])
u.lecon(5,"Regarde le ciel !","donner un avis prudent sur une information.",(16,19),['2azma ra2is 7erb','siyasa l3alam nktachef'],"Repère les mots de prudence : on n’est pas encore sûr.",'reagir-info-p-8 reagir-info-p-11 rapporter-info-p-2',
 ("« On dit que le pays est en crise » se dit :",["kaygoul belli lblad f 2azma","kaygoulou belli lblad f 2azma","kaygoulou lli lblad f 2azma"],1,"« On dit » : kaygoulou, au pluriel ; « que » : belli."),'rapporter-info',"Commenter l’actualité au café.",True)
ec=u.ec
for r,t in [
(7210,"wach chefti l2a5bar? || Est-ce que| tu as vu| les infos ?"),
(3797,"kayna chi_7aja mouhimma f l2a5bar? || Il y a| quelque chose| d’important| aux| infos ?"),
(234,"ghanhDerou 3la lksida dyalna f jjara2id. || Nous allons parler| de|3 notre |2accident| dans| les journaux."),
(8266,"kteb 3liya ma9al. || 0Il a écrit |2un article |1sur moi."),
(9778,"wach 3endek fisbouk? || Est-ce que| tu as| Facebook ?"),
(5931,"ana f instagram w f chabakat jtima3iya 5ra! || Moi,| je suis sur| Instagram| et| sur|7 d’autres |5réseaux |6sociaux !"),
(7792,"5ellit lih koumountir. || 0Je |1lui |0ai laissé| un commentaire."),
(1975,"fih jipies, ma_kay7tajch kouneksyoun. || Il a| le GPS,| il n’a pas besoin| de connexion."),
(852,"kanhDerou 3la ssiyasa bezzaf hna. || Nous parlons |3beaucoup |1de |2politique |4ici."),
(3809,"rra2is dyal mirikan? || Le président| des| États-Unis ?"),
(9195,"2ourouppa kanet f 7erb. || L’Europe| était| en| guerre."),
(767,"wach kantsennaw chi 7erb? || Est-ce que| nous attendons| une| guerre ?"),
(9187,"2ourouppa f 2azma. || L’Europe| est en| crise."),
(2963,"hadi faDi7a! || C’est| un scandale !"),
(9593,"machi nihayat l3alam. || Ce n’est pas| la fin| du monde."),
(9959,"bghit nsafer l3alam. || Je voudrais| parcourir| le monde."),
(8205,"kansejjel oudyou. || J’enregistre| un message vocal."),
(8098,"Sak mzewwer. || Un sac| contrefait."),
(1515,"hada mouchkil 7a9i9i. || C’est| un problème| réel."),
(8235,"l7oubb l7a9i9i ma_b9ach kayn. || L’amour| vrai|2,3 n’existe plus."),
(7307,"ma_9aderch nSedde9. || Je ne peux pas| le croire."),
(8585,"ma_9dertch nteyye9. || Je n’ai pas pu| le croire."),
(7591,"hadchi ma_kayDe77ekch. || Ça| n’est pas drôle."),
(1379,"nta katDe77ek bezzaf. || Toi,| tu es |2très |1drôle."),
(7180,"ana kan9erri l3arbiya. || Moi,| j’enseigne| l’arabe."),
(9848,"9errini. || Fais-moi étudier."),
(9847,"3ellemni. || Apprends-moi."),
(9961,"bghit nktachef tta9afa lhindiya. || Je voudrais| découvrir| la culture| indienne."),
(1504,"katncher b chi ism mousta3ar wella b smiytek l7a9i9iya? || Tu publies| sous| un| nom| d’emprunt| ou| sous|8 ton vrai |7nom ?"),
(7830,"mse7 hadchi. || Efface| ça."),
(9004,"mse7t lwse5 men serwali. || J’ai essuyé| la saleté| de| mon pantalon."),
(4193,"5aSSni nl9a chi_7edd ycharji liya lktouba. || Je dois| trouver| quelqu’un| pour|4 me |3télécharger| les livres.".replace("pour|4 me |3télécharger","4pour me |3télécharger")),
(11352,"chrit kamira jdida. || J’ai acheté| une caméra| neuve."),
(11321,"herrest lkamira lli kanSewwer biha lvidyouwat dyali. || J’ai cassé| la caméra|4 avec |2laquelle |3je filme |6mes |5vidéos."),
(7832,"ghancharek m3ak. || Je vais partager| avec toi."),
(6177,"wach 9derti tcharek b3da f ijtima3? || Est-ce que| tu as pu |3quand même |2participer| à| une réunion ?".replace("| à| une réunion","|4 à| une réunion")),
(3527,"kantferrej f had lbarnamaj 7tta ana! || Je regarde|1,2 ce| programme|4,5 moi aussi !"),
(8425,"tferrej f barnamaj wata2i9i. || Il a regardé|1,2 un programme| documentaire."),
(11311,"ttelfaza 5serat. || La télévision| est tombée en panne."),
(8383,"ma_kay9oulch l7a9i9a. || Il ne dit pas| la vérité."),
(8482,"machi bSSe7. || Ce n’est pas| vrai."),
(9820,"ya rebbi! wach bSSe7? || Ah,| mon Dieu !| Est-ce que| c’est vrai ?"),
(2985,"7tta_7aja ma_w93at. || Rien| n’est arrivé."),
(8586,"chnou wa9e3 hna? || Que| se passe-t-il| ici ?"),
(4521,"mnin t3ellemti ga3 hadchi? || D’où| as-tu appris| tout| ça ?"),
(6278,"t3ellemt mennek bezzaf had l3chiya. || J’ai appris |2beaucoup |1de toi,| cet| après-midi."),
(7891,"tbe3ni. || Suis-moi."),
(2224,"chkoun SifeT had rrisala? || Qui| a envoyé| cette| lettre ?"),
(9793,"t9der tchre7 liya? || Peux-tu|2 m’|1expliquer ?"),
(9818,"l5bar jat b7al SSa3i9a. || La nouvelle| est tombée| comme| la foudre."),
(7432,"3endi lik 5bar 5ayba. || J’ai| pour toi|3 une mauvaise |2nouvelle."),
(12473,"mebrouk, 5bar zwina hadi. || Félicitations,|3 c’est|2 une bonne |1nouvelle."),
]: ec(r,t)

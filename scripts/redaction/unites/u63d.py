from u63c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
b_ssour3a ; بالسرعة ; expression ; sour3a ; - ; vite, à toute vitesse
''')
# 1
E(1,'qcm',C,'n:mise-en-relief','vocabulaire',"houwa lli : c’est lui qui, ou c’est… qui.",p="SSda3 houwa lli kayberzeTni. || C’est le bruit|1,2 qui| me dérange.",c=["Je fais trop de bruit.","C’est le bruit qui me dérange.","Le bruit ne me dérange pas."],b=1)
E(1,'trou',"Compléter : d’accord",'mwafe9','vocabulaire',"mwafe9 : d’accord, qui accepte.",p="lmoudir mwafe9. || Le directeur| est d’accord.",s=1,d=['waDe7','naDi'])
E(1,'transformation',"Même idée, en insistant sur « moi »",'n:mise-en-relief','ordre',"ana, puis lli, puis le verbe.",p="ghadi_n5elleS. || Je vais payer.",r=["ana lli ghadi_n5elleS. || C’est moi| qui| vais payer.","ana houwa lli ghadi_n5elleS. ||0,1 C’est moi| qui| vais payer.","ana lli ghan5elleS. || C’est moi| qui| vais payer."])
E(1,'ordre',O,'n:mise-en-relief','ordre',"Ce qui compte d’abord, puis houwa lli.",p="lb7er houwa lli kayjib nnas. || C’est la mer|1,2 qui| amène| les gens.")
E(1,'association',A,'mwafe9 kournich souyya7 siya7a b1-39-dedd','vocabulaire',"siya7a, le tourisme ; souyya7, les touristes.",a=[('mwafe9','d’accord, qui accepte'),('kournich','corniche, front de mer'),('souyya7','touristes'),('siya7a','tourisme'),('b1-39-dedd','contre')])
E(1,'trou',"Compléter : la corniche",'kournich','vocabulaire',"kournich : le front de mer.",p="kantsara f lkournich. || Je me promène| sur| la corniche.",s=2,d=['ddalil','l5ouTTa'])
E(1,'trou',"Compléter : le tourisme",'siya7a','vocabulaire',"ssiya7a, l’activité ; ssouyya7, les personnes.",p="agadir 3aycha b ssiya7a. || Agadir| vit| du| tourisme.",s=3,d=['dda3m','ssour3a'])
E(1,'saisie',W,'n:mise-en-relief','ordre',"houwa, lli, puis bda.",e="Ton petit frère pleure et tu n’as rien fait. Dis : « C’est lui qui a commencé ! » (il a commencé : bda)",r=["houwa lli bda! || C’est lui| qui| a commencé !","machi ana, houwa lli bda! || Pas| moi,| c’est lui| qui| a commencé !"])
E(1,'saisie',W,'mwafe9','negation',"ma, mwafe9, -ch.",e="Dis que tu n’es pas d’accord avec cette proposition. (d’accord : mwafe9)",r=["ma_mwafe9ch. || Je ne suis pas d’accord.","ana ma_mwafe9ch. || Moi,| je ne suis pas d’accord.","ma_mwaf9ach. || Je ne suis pas d’accord.","ana ma_mwaf9ach. || Moi,| je ne suis pas d’accord.","ana machi mwafe9. || Moi,| je ne suis pas| d’accord.","machi mwafe9. || Je ne suis pas| d’accord.","machi mwaf9a. || Je ne suis pas| d’accord.","ana machi mwaf9a. || Moi,| je ne suis pas| d’accord."])
E(1,'replique',Q,'n:mise-en-relief','vocabulaire',"Insister sur la personne avec lli.",x="Au restaurant, ton ami sort déjà son portefeuille. Tu veux absolument l’inviter.",c=[("nta lli ghadi_t5elleS! || C’est toi| qui| vas payer !",False,"C’est l’inverse de ce que tu voulais !"),("la, ana lli ghadi_n5elleS! || Non,| c’est moi| qui| vais payer !",True,"Oui : ana lli met tout le poids sur toi."),("chkoun lli kla l7out? || Qui est-ce| qui| a mangé| le poisson ?",False,"Ce n’est pas le moment d’enquêter.")])
E(1,'saisie',R,'n:mise-en-relief','personne',"La réponse garde lli.",e="On te demande : « chkoun lli saken hna? » Réponds : « C’est nous qui habitons ici. » (qui habitons : lli saknin)",r=["7na lli saknin hna. || C’est nous| qui| habitons| ici.","7na houma lli saknin hna. ||0,1 C’est nous| qui| habitons| ici.","7na lli saknin. || C’est nous| qui| habitons."])
u.lecon(1,"C’est le bruit qui me dérange","dire si je suis pour ou contre, et insister.",(0,3),['mwafe9 kournich','siya7a souyya7 tna9ech'],"Repère le mot placé devant lli : c’est lui qui compte.",'mise-en-relief-p-1 mise-en-relief-p-2 mise-en-relief-p-5',
 ("« C’est moi qui vais payer » se dit :",["kayn ana ghadi n5elleS","lli ana ghadi n5elleS","ana lli ghadi n5elleS"],2,"Le mot mis en relief, puis lli. « C’est » ne se traduit pas."),'mise-en-relief',"Dire qui a fait quoi, sans laisser de doute.")
# 2
E(2,'qcm',C,'n:detacher','vocabulaire',"La route est annoncée, puis reprise par -ha.",p="had TTri9, kan3refha mezyan. || Cette| route,| je la connais| bien.",c=["Je ne connais pas cette route.","Quelqu’un connaît bien la route.","Cette route, je la connais bien."],b=2)
E(2,'trou',"Compléter : clair",'wade7','vocabulaire',"waDe7 : clair, évident.",p="lmouchkil waDe7. || Le problème| est clair.",s=1,d=['mwafe9','naDi'])
E(2,'transformation',"Même idée, en annonçant la maison d’abord",'n:detacher','accord',"ddar passe devant ; -ha la rappelle.",p="be3na ddar. || Nous avons vendu| la maison.",r=["ddar, be3naha. || La maison,| nous l’avons vendue.","ddar be3naha. || La maison,| nous l’avons vendue."])
E(2,'ordre',O,'n:detacher','ordre',"Le sujet annoncé, puis le verbe et son pronom.",p="lkournich, kanmchi lih koul_nhar. || La corniche,|1,2 j’y vais| chaque jour.",o=[[0,3,1,2]])
E(2,'association',A,'dalil wade7 l2aghlabiya kansewwet b1-39-ra2y','vocabulaire',"kanSewwet, je vote ; l2aghlabiya, la majorité.",a=[('dalil','preuve'),('wade7','clair'),('l2aghlabiya','la majorité'),('kansewwet','je vote'),('b1-39-ra2y','avis, opinion')])
E(2,'trou',"Compléter : la preuve",'dalil','vocabulaire',"ddalil : la preuve.",p="fin houwa ddalil? ||0,1 Où est| la preuve ?",s=2,d=['dda3m','lkournich'])
E(2,'conjugaison',"Conjuguer « débattre » au passé, avec « nous »",'tna9ech/passe','personne',"« Nous » au passé : -na.",v=('tna9ech','passe','1p','affirmatif'),p="tna9echna f had lmawDou3 lbare7. || Nous avons débattu| de| ce| sujet| hier.")
E(2,'saisie',W,'dalil','vocabulaire',"fin houwa, puis ddalil.",e="Quelqu’un affirme une chose incroyable. Demande : « Où est la preuve ? »",r=["fin houwa ddalil? ||0,1 Où est| la preuve ?","w fin houwa ddalil? || Et|1,2 où est| la preuve ?","fin ddalil? || Où est| la preuve ?","fin kayn ddalil? ||0,1 Où est| la preuve ?"])
E(2,'saisie',W,'tna9ech','vocabulaire',"bghit, ntna9ech, m3ak.",e="Propose à un collègue : « Je veux débattre avec toi. » (débattre : tna9ech)",r=["bghit ntna9ech m3ak. || Je veux| débattre| avec toi.","bghit ntna9ech m3ak chwiya. || Je veux| débattre| avec toi| un peu.","ana bghit ntna9ech m3ak. || Moi,| je veux| débattre| avec toi."])
E(2,'replique',Q,'l2aghlabiya','vocabulaire',"Constater le résultat d’un vote.",x="Dix personnes votent : huit mains se lèvent pour l’idée. Que dis-tu ?",c=[("l2aghlabiya m3a lfikra. || La majorité| est pour| l’idée.",True,"Oui : huit sur dix, c’est clair."),("fin houwa ddalil? ||0,1 Où est| la preuve ?",False,"Elle est sous tes yeux : huit mains levées."),("l2aghlabiya Dedd lfikra. || La majorité| est contre| l’idée.",False,"Seules deux personnes n’ont pas levé la main.")])
E(2,'saisie',R,'n:detacher','accord',"driss est masculin : -ou.",e="On te demande : « wach chefti driss? » Réponds : « Driss, je l’ai vu hier. » (je l’ai vu : cheftou)",r=["driss, cheftou lbare7. || Driss,| je l’ai vu| hier.","iyeh, cheftou lbare7. || Oui,| je l’ai vu| hier.","cheftou lbare7. || Je l’ai vu| hier.","iyeh, driss, cheftou lbare7. || Oui,| Driss,| je l’ai vu| hier."])
u.lecon(2,"Où est la preuve ?","annoncer mon sujet et demander des preuves.",(4,7),['dalil wade7','l2aghlabiya kansewwet'],"Repère le sujet annoncé devant, et le pronom qui le rappelle.",'detacher-p-1 detacher-p-2 detacher-p-3',
 ("« Cette route, je la connais bien » se dit :",["had TTri9, kan3refha mezyan","had TTri9, kan3ref mezyan","had TTri9, kan3refou mezyan"],0,"TTri9 est féminin : le rappel est -ha."),'detacher',"Présenter mon quartier, un endroit après l’autre.")
# 3
E(3,'qcm',C,'n:non-seulement','vocabulaire',"machi ghir…, 7tta… : pas seulement…, aussi…",p="machi ghir ana, 7tta jjiran! ||0,1 Pas seulement| moi,|4 les voisins |3aussi !",c=["Pas seulement moi, les voisins aussi !","Moi, mais pas les voisins !","Ni moi, ni les voisins !"],b=0)
E(3,'trou',"Compléter : en plus de ça",'men-fou9-hadchi','vocabulaire',"men fou9 hadchi ajoute un argument plus fort.",p="ghali, w men_fou9_hadchi 5aser! || C’est cher,| et| en plus de ça,| c’est en panne !",s=2,d=['b_Tabi3t_l7al','ma_fiha_chekk'])
E(3,'transformation',"Même idée, avec machi ghir et 7tta",'n:non-seulement','ordre',"machi ghir devant le premier nom, 7tta devant le second.",p="ana w jjiran. || Moi| et| les voisins.",r=["machi ghir ana, 7tta jjiran. ||0,1 Pas seulement| moi,|4 les voisins |3aussi.","machi ghir ana, w 7tta jjiran. ||0,1 Pas seulement| moi,| mais|5 les voisins |4aussi.","machi ghir jjiran, 7tta ana. ||0,1 Pas seulement| les voisins,|4 moi |3aussi."])
E(3,'ordre',O,'n:non-seulement','ordre',"La première qualité, puis w men fou9 hadchi et la seconde.",p="machi ghir ghali, w men_fou9_hadchi b3id. ||0,1 Non seulement| c’est cher,| mais| en plus| c’est loin.")
E(3,'association',A,'men-fou9-hadchi ma-3endou-me3na hadi-kayna 3endek-sse77 b1-39-bel3eks','vocabulaire',"hadi kayna : j’accorde ce point.",a=[('men-fou9-hadchi','en plus de ça, par-dessus le marché'),('ma-3endou-me3na','ça n’a pas de sens'),('hadi-kayna','ça, c’est vrai'),('3endek-sse77','tu as raison'),('b1-39-bel3eks','au contraire')])
E(3,'trou',"Compléter : ça, c’est vrai",'hadi-kayna','vocabulaire',"hadi kayna accorde un point à l’autre.",p="nnas m3eSSbin. hadi_kayna. || Les gens| sont énervés.| Ça, c’est vrai.",s=2,d=['hada_houwa','f_lwa9i3'])
E(3,'conjugaison',"Conjuguer « défendre » au présent, avec « je »",'dafe3/present','personne',"« Je » au présent : kan-.",v=('dafe3','present','1s','affirmatif'),p="kandafe3 3la ra2yi. || Je défends|1 |2mon avis.")
E(3,'saisie',W,'ma-3endou-me3na','vocabulaire',"ma 3endou me3na : sans signification.",e="Critique une règle absurde : « Cette loi n’a pas de sens. » (loi : 9anoun)",r=["had l9anoun ma_3endou_me3na. || Cette| loi| n’a pas de sens.","had l9anoun, ma_3endou_me3na. || Cette| loi,| elle n’a pas de sens.","had l9anoun ma_3endou_me3na ga3. || Cette| loi| n’a pas de sens| du tout.","had l9anoun ma_3endouch me3na. || Cette| loi| n’a pas| de sens.","had l9anoun ma_3endou 7tta me3na. || Cette| loi| n’a| aucun| sens."])
E(3,'saisie',W,'dafe3','vocabulaire',"dafe3, puis 3la.",e="Encourage un ami trop discret, ou une amie : « Défends ton avis ! » (ton avis : ra2yek)",r=["dafe3{défends#verbe@b2-63-dafe3} 3la ra2yek! || Défends| |ton avis !","daf3i 3la ra2yek! || Défends| |ton avis !","5aSSek tdafe3 3la ra2yek! || Il faut que| tu défendes| |ton avis !"])
E(3,'replique',Q,'hadi-kayna','vocabulaire',"Accorder un point, puis répondre.",x="Dans un débat, ton voisin dit que le parking est trop petit. C’est vrai, mais tu restes pour le projet.",c=[("hadi_kayna. w 3endi 7ell. || Ça, c’est vrai.| Et| j’ai| une solution.",True,"Oui : tu l’écoutes d’abord, puis tu avances."),("hadchi ma_3endou_me3na! || Ça| n’a pas de sens !",False,"Il a pourtant raison sur ce point."),("houwa lli bda! || C’est lui| qui| a commencé !",False,"Ce n’est pas une dispute d’enfants.")])
E(3,'saisie',R,'3endek-sse77','vocabulaire',"3endek SSe77 : tu as raison.",e="On te dit : « nsiti ssarout! » Réponds : « Tu as raison, j’ai oublié. » (j’ai oublié : nsit)",r=["3endek_SSe77, nsit. || Tu as raison,| j’ai oublié.","3endek_l7e99, nsit. || Tu as raison,| j’ai oublié.","3endek_SSe77, nsitou. || Tu as raison,| je l’ai oubliée.","iyeh, 3endek_SSe77, nsit. || Oui,| tu as raison,| j’ai oublié."])
u.lecon(3,"Pas seulement moi !","ajouter un argument et accorder un point.",(8,11),['men-fou9-hadchi ma-3endou-me3na','hadi-kayna 3endek-sse77 dafe3'],"Repère machi ghir devant le premier argument, et ce qui relance.",'non-seulement-p-1 non-seulement-p-2 non-seulement-p-3',
 ("« Pas seulement moi, les voisins aussi » se dit :",["machi ghir ana, jjiran 7tta","machi ghir ana, 7tta jjiran","ma ghirch ana, 7tta jjiran"],1,"7tta vient devant le nom."),'non-seulement',"Donner deux arguments au lieu d’un.")
# 4
E(4,'qcm',C,'f-lwa9i3','vocabulaire',"f lwa9i3 : en réalité.",p="f_lwa9i3, ma_3endich lwe9t. || En réalité,| je n’ai pas| le temps.",c=["Bien entendu, j’ai le temps.","J’ai tout le temps, en général.","En réalité, je n’ai pas le temps."],b=2)
E(4,'trou',"Compléter : le plus important",'2ahamm-7aja','vocabulaire',"2ahamm 7aja : la chose la plus importante.",p="2ahamm_7aja hiya SSe77a. || Le plus important,|1 c’est| la santé.",s=0,d=['hada_houwa','men_fou9_hadchi'])
E(4,'transformation',"Même phrase, au négatif",'dafe3','negation',"ma, kandafe3, -ch.",p="kandafe3 3la l5ouTTa. || Je défends| |le plan.",r=["ma_kandafe3ch 3la l5ouTTa. || Je ne défends pas| |le plan."])
E(4,'ordre',O,'5outta','ordre',"L’obligation, le verbe, puis le plan.",p="5aSSna ndirou 5ouTTa. || Nous devons| faire| un plan.")
E(4,'association',A,'f-lwa9i3 2ahamm-7aja 5outta ma-fiha-chekk b-tabi3t-l7al','vocabulaire',"f lwa9i3 corrige ; b Tabi3t l7al confirme.",a=[('f-lwa9i3','en réalité, en fait'),('2ahamm-7aja','le plus important'),('5outta','plan, stratégie'),('ma-fiha-chekk','sans aucun doute'),('b-tabi3t-l7al','bien entendu, naturellement')])
E(4,'trou',"Compléter : bien entendu",'b-tabi3t-l7al','vocabulaire',"b Tabi3t l7al : évidemment.",p="wach jay? b_Tabi3t_l7al! || Est-ce que| tu viens ?| Bien entendu !",s=2,d=['f_lwa9i3','men_fou9_hadchi'])
E(4,'conjugaison',"Conjuguer « débattre » au futur, avec « je »",'tna9ech/futur','temps',"Au futur : ghadi, puis n-.",v=('tna9ech','futur','1s','affirmatif'),p="ghadi_ntna9ech m3ahoum ghedda. || Je vais débattre| avec eux| demain.")
E(4,'saisie',W,'f-lwa9i3','vocabulaire',"f lwa9i3, puis ma 3endich lwe9t.",e="Avoue : « En réalité, je n’ai pas le temps. » (le temps : lwe9t)",r=["f_lwa9i3, ma_3endich lwe9t. || En réalité,| je n’ai pas| le temps.","f_lwa9i3 ma_3endich lwe9t. || En réalité,| je n’ai pas| le temps.","ma_3endich lwe9t f_lwa9i3. || Je n’ai pas| le temps,| en réalité."])
E(4,'saisie',W,'2ahamm-7aja','vocabulaire',"2ahamm 7aja, hiya, puis la chose.",e="Dis : « Le plus important, c’est la santé. » (la santé : SSe77a)",r=["2ahamm_7aja hiya SSe77a. || Le plus important,|1 c’est| la santé.","2ahamm_7aja, hiya SSe77a. || Le plus important,|1 c’est| la santé.","2ahamm_7aja SSe77a. || Le plus important,| c’est la santé.","SSe77a hiya 2ahamm_7aja. || La santé,| c’est| le plus important.","lmouhim houwa SSe77a. || L’important,| c’est| la santé."])
E(4,'replique',Q,'ma-fiha-chekk','vocabulaire',"Confirmer sans hésiter.",x="Ton amie te demande si le poisson d’Agadir est bon. Tu en as mangé toute la semaine, et tu en reprends.",c=[("fin houwa ddalil? ||0,1 Où est| la preuve ?",False,"La preuve est dans ton assiette."),("hadi{ça#pronom} ma_fiha_chekk! || Ça,| ça ne fait aucun doute !",True,"Oui : tu n’as pas la moindre hésitation."),("hadchi ma_3endou_me3na. || Ça| n’a pas de sens.",False,"Alors pourquoi en reprends-tu ?")])
E(4,'saisie',R,'b-tabi3t-l7al','vocabulaire',"b Tabi3t l7al, ou Tab3an.",e="On te demande : « wach m3a lfikra? » Réponds : « Bien entendu, je suis pour l’idée ! » (pour : m3a)",r=["b_Tabi3t_l7al, ana m3a lfikra! || Bien entendu,| moi,| je suis pour| l’idée !","b_Tabi3t_l7al, m3a lfikra! || Bien entendu,| je suis pour| l’idée !","Tab3an, ana m3a lfikra! || Bien sûr,| moi,| je suis pour| l’idée !","b_Tabi3t_l7al m3a lfikra! || Bien entendu,| je suis pour| l’idée !","b_Tabi3t_l7al! || Bien entendu !"])
u.lecon(4,"Le plus important, c’est…","dire ce qui compte et préciser ma pensée.",(12,15),['f-lwa9i3 2ahamm-7aja','5outta ma-fiha-chekk b-tabi3t-l7al'],"Repère ce que chaque phrase place en premier : c’est l’essentiel.",'mise-en-relief-p-6 mise-en-relief-p-8 detacher-p-12',
 ("Pour corriger ou préciser, on dit :",["f lwa9i3…","b Tabi3t l7al…","hada houwa…"],0,"f lwa9i3 : en réalité. b Tabi3t l7al confirme."),'mise-en-relief',"Expliquer ce qui compte vraiment pour moi.")
# 5
E(5,'qcm',C,'hada-houwa','vocabulaire',"hada houwa : l’autre a trouvé.",p="hada_houwa! fhemtini. || Voilà, c’est ça !| Tu m’as compris.",c=["Ce n’est pas ça ! Tu n’as rien compris.","Voilà, c’est ça ! Tu m’as compris.","C’est qui ? Je ne le connais pas."],b=1)
E(5,'trou',"Compléter : le soutien",'da3m','vocabulaire',"dda3m : le soutien.",p="choukran 3la dda3m! || Merci| pour| le soutien !",s=2,d=['ddalil','ssour3a'])
E(5,'transformation',"Même phrase, au passé",'tna9ech','temps',"« Elle » au passé : tna9chat.",p="salma kattna9ech m3a lmoudir. || Salma| débat| avec| le directeur.",r=["salma tna9chat m3a lmoudir. || Salma| a débattu| avec| le directeur."])
E(5,'ordre',O,'mou7it','ordre',"La ville, 7da, puis l’océan.",p="agadir{Agadir#nom} 7da lmou7iT. || Agadir| est au bord de| l’océan.")
E(5,'association',A,'hada-houwa da3m nadi sour3a mou7it','vocabulaire',"naDi : au top.",a=[('hada-houwa','voilà, c’est ça'),('da3m','soutien'),('nadi','excellent, au top'),('sour3a','vitesse'),('mou7it','océan')])
E(5,'trou',"Compléter : une idée excellente",'nadi','vocabulaire',"fikra est féminin : naDya.",p="fikra naDya! || Une idée| excellente !",s=1,d=['mwaf9a','waD7in'])
E(5,'conjugaison',"Conjuguer « défendre » au passé, avec « elle »",'dafe3/passe','personne',"« Elle » au passé : -at.",v=('dafe3','passe','3sf','affirmatif'),p="nadia daf3at 3la jjiran. || Nadia| a défendu| |les voisins.")
E(5,'saisie',W,'sour3a','vocabulaire',"kaysoug, puis b ssour3a ; b sour3a se dit aussi.",e="Plains-toi d’un chauffeur : « Il conduit à toute vitesse. » (il conduit : kaysoug)",r=["kaysoug b ssour3a. || Il conduit|1,2 à toute vitesse.","houwa kaysoug b ssour3a. || Lui,| il conduit|2,3 à toute vitesse.","kaysoug b sour3a. || Il conduit|1,2 vite.","houwa kaysoug b sour3a. || Lui,| il conduit|2,3 vite.","kaysoug bzzerba. || Il conduit| vite."])
E(5,'saisie',W,'da3m','vocabulaire',"choukran 3la, puis dda3m.",e="À la fin de la réunion, remercie : « Merci pour le soutien ! »",r=["choukran 3la dda3m! || Merci| pour| le soutien !","choukran bezzaf 3la dda3m! || Merci| beaucoup| pour| le soutien !","choukran likoum 3la dda3m! || Merci| à vous| pour| le soutien !","choukran 3la dda3m dyalkoum! || Merci| pour|3 votre |2soutien !"])
E(5,'replique',Q,'hada-houwa','vocabulaire',"Reconnaître la bonne solution.",x="Après une heure de débat, quelqu’un propose exactement ce que tu avais en tête.",c=[("hada_houwa! fikra naDya! || Voilà, c’est ça !| Une idée| excellente !",True,"Oui : tu reconnais l’idée et tu la soutiens."),("ma_mwafe9ch! || Je ne suis pas d’accord !",False,"C’était pourtant ton idée."),("hadchi ma_3endou_me3na. || Ça| n’a pas de sens.",False,"Tout le monde repart pour une heure.")])
E(5,'saisie',R,'n:mise-en-relief','ordre',"hadchi, lli, puis le verbe.",e="On te demande : « wach hadchi lli bghiti tgoul? » Réponds : « Oui, c’est ça que je voulais dire. » (je voulais dire : bghit ngoul)",r=["iyeh, hadchi lli bghit ngoul. || Oui,| c’est ça| que| je voulais| dire.","ah, hadchi lli bghit ngoul. || Oui,| c’est ça| que| je voulais| dire.","hadchi lli bghit ngoul. || C’est ça| que| je voulais| dire.","iyeh, hada_houwa! || Oui,| voilà, c’est ça !"])
u.lecon(5,"Voilà la solution !","conclure un débat et remercier.",(16,17),['hada-houwa da3m','nadi sour3a mou7it'],"Repère les trois outils du débat : lli, le sujet annoncé, machi ghir.",'mise-en-relief-p-12 detacher-p-12 non-seulement-p-11',
 ("Pour dire « voilà, c’est exactement ça » :",["hadi kayna","f lwa9i3","hada houwa"],2,"hada houwa salue la bonne réponse. hadi kayna accorde un point."),'non-seulement',"Défendre une idée devant un groupe.",True)
ec=u.ec
for r,t in [
(9328,"ana lli ghadi_n5elleS. || C’est moi| qui| vais payer."),
(7580,"houwa lli bda. || C’est lui| qui| a commencé."),
(7824,"l7aja lwe7ida lli dert. ||1 La seule |0chose| que| j’ai faite."),
(2905,"bach nkounou waD7in. || Pour| que nous soyons| clairs."),
(5544,"lmecha dyali ma_mwaf9ach bach tchreb 7lib SSouja. ||1 Ma |0chatte| n’est pas d’accord| pour| boire| du lait| de soja."),
(10282,"b_Tabi3t_l7al. || Bien entendu."),
(1593,"la, b_Tabi3t_l7al. || Non,| bien sûr que non."),
(6853,"f_lwa9i3, 3refti chnou? || En fait,| tu sais| quoi ?"),
(1491,"hadi{ça#pronom} ma_fiha_chekk! || Ça,| ça ne fait aucun doute !"),
(9600,"ma_3endou_me3na. || Ça n’a pas de sens."),
(1560,"w men_fou9_hadchi, ljaw y9der y5ser. || Et| en plus de ça,| le temps| pourrait| se gâter."),
(4127,"hada_houwa. || Voilà, c’est ça."),
(9788,"choukran 3la dda3m dyalek. || Merci| pour|3 ton |2soutien."),
(5042,"choukran 3la dda3m dyalkoum, 3la_koul_7al. || Merci| pour|3 votre |2soutien,| en tout cas."),
(3321,"3endna 5ouTTa. || Nous avons| un plan."),
(6918,"hadi 5ouTTa mezyana! || C’est|2 un bon |1plan !"),
(9709,"5aSSna ndirou 5ouTTa. || Nous devons| faire| un plan."),
(9232,"lmou7iT l2aTlaSi kbir bezzaf. || L’océan| Atlantique| est|3 très |2grand."),
(7840,"2ahamm_7aja. || Le plus important."),
(8608,"ghadi{il_va#verbe} b sour3a. || Il va|1,2 vite."),
(9912,"ma_n9derch njri b sour3a. || Je ne peux pas| courir|2,3 vite."),
(5219,"fikra naDya. || Une idée| excellente."),
(12741,"blan naDi. || Un plan| excellent."),
(764,"douk jjouj souyya7 nglaza? || Ces| deux| touristes| anglais ?"),
(2002,"ayeh, 3endek_SSe77. || Oui,| tu as raison."),
(8510,"3endek_SSe77. || Tu as raison."),
(1788,"jari kamal kayakoul ghir SSoubba, hadi_kayna. || Mon voisin| Kamal| ne mange| que| de la soupe,| ça, c’est vrai."),
(5792,"ghadi_tkoun 9ader tdafe3 3liya! || Tu seras| capable|2,3 de prendre ma défense !"),
(9599,"y9der_ykoun 3endek_SSe77. || Peut-être que| tu as raison."),
]: ec(r,t)

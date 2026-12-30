from u56c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
katsedd ; كتسدّ ; verbe ; a2-21-sedd ; kat.كت.p+sedd.سدّ.r ; elle ferme
kanblouka ; كنبلوكا ; verbe ; tblouka ; kan.كن.p+blouka.بلوكا.r ; je bloque
5wa ; خوا ; verbe ; 5wa ; - ; il s’est vidé
3a2ilti ; عائلتي ; nom ; a1-02-3a2ila ; 3a2il.عائل.r+t.ت.s+i.ي.o ; ma famille
lcharj ; الشارج ; nom ; - ; - ; la charge
Sle7tou ; صلحتو ; verbe ; a2-21-sle7 ; Sle7.صلح.r+t.ت.s+ou.و.o ; je l’ai réparé
nterjmou ; نترجمو ; verbe ; a2-36-terjem ; n.ن.p+terjm.ترجم.r+ou.و.s ; traduire, avec « nous »
ntilicharjiha ; نتيليشارجيها ; verbe ; ntilicharji ; n.ن.p+tilicharji.تيليشارجي.r+ha.ها.o ; la télécharger, avec « je »
ghantilicharjih ; غنتيليشارجيه ; verbe ; ntilicharji ; ghan.غن.p+tilicharji.تيليشارجي.r+h.ه.o ; je vais le télécharger
l2iliktrouni ; الإلكتروني ; adjectif ; 2iliktrouni ; l.ال.a+2iliktrouni.إلكتروني.r ; électronique, au masculin
lkahraba2i ; الكهربائي ; adjectif ; b1-54-kahraba2i ; l.ال.a+kahraba2i.كهربائي.r ; électrique
yanis ; يانيس ; nom ; - ; - ; Yanis
3id ; عيد ; nom ; - ; - ; fête
miladi ; ميلادي ; nom ; - ; milad.ميلاد.r+i.ي.o ; ma naissance
DDwaw ; الضواو ; nom ; a1-07-dou ; D.ال.a+Dwaw.ضواو.r ; les lumières
TTawari2 ; الطوارئ ; nom ; - ; T.ال.a+Tawari2.طوارئ.r ; les urgences
Tewwrat ; طوّرات ; verbe ; - ; Tewwr.طوّر.r+at.ات.s ; elle a évolué
anstagram ; أنستڭرام ; nom ; - ; - ; Instagram
awddi ; أودّي ; expression ; - ; - ; eh bien
bouToun ; بوطون ; nom ; boutouna ; - ; bouton
lbouToun ; البوطون ; nom ; boutouna ; l.ال.a+bouToun.بوطون.r ; le bouton
charjitih ; شارجيتيه ; verbe ; b1-47-ncharji ; charji.شارجي.r+ti.تي.s+h.ه.o ; tu l’as chargé
chcharikat ; الشركات ; nom ; - ; ch.ال.a+charik.شرك.r+at.ات.s ; les entreprises
fekkerti ; فكّرتي ; verbe ; - ; fekker.فكّر.r+ti.تي.s ; tu as pensé
ghan3awed ; غنعاود ; verbe ; a1-14-3awed ; ghan.غن.p+3awed.عاود.r ; je vais recommencer
nch3el ; نشعل ; verbe ; a2-21-ch3el ; n.ن.p+ch3el.شعل.r ; allumer, avec « je »
hezziti ; هزّيتي ; verbe ; - ; hezzi.هزّي.r+ti.تي.s ; tu as levé
kanSayeb ; كنصايب ; verbe ; a2-35-nsaweb ; kan.كن.p+Sayeb.صايب.r ; je fabrique
kantwaSlou ; كنتواصلو ; verbe ; kantwasel ; kan.كن.p+twaSl.تواصل.r+ou.و.s ; nous communiquons
kimya2iya ; كيميائية ; adjectif ; - ; - ; chimiques
samma ; سامّة ; adjectif ; - ; - ; toxiques
lmawadd ; الموادّ ; nom ; - ; l.ال.a+mawadd.موادّ.r ; les produits
lasansour ; لاسانسور ; nom ; - ; - ; l’ascenseur
lbwaTa ; البواطة ; nom ; - ; l.ال.a+bwaTa.بواطة.r ; la boîte
lmouhimma ; المهمّة ; nom ; - ; l.ال.a+mouhimm.مهمّ.r+a.ة.s ; la mission
lmoukalamat ; المكالمات ; nom ; moukalama ; l.ال.a+moukalam.مكالم.r+at.ات.s ; les appels
loujisyelat ; لوجيسيالات ; nom ; loujisyel ; loujisyel.لوجيسيال.r+at.ات.s ; des logiciels
mou2e55aran ; مؤخّرا ; adverbe ; - ; - ; récemment
n5eddemha ; نخدّمها ; verbe ; b1-44-5eddem ; n.ن.p+5eddem.خدّم.r+ha.ها.o ; la faire marcher
ne9der ; نقدر ; verbe ; b1-40-9der ; n.ن.p+e9der.قدر.r ; pouvoir, avec « je »
njerrbou ; نجرّبو ; verbe ; - ; n.ن.p+jerrb.جرّب.r+ou.و.s ; essayer, avec « nous »
nste3mlou ; نستعملو ; verbe ; a2-23-sta3mel ; n.ن.p+ste3ml.ستعمل.r+ou.و.o ; l’utiliser, avec « je »
tste3mel ; تستعمل ; verbe ; a2-23-sta3mel ; t.ت.p+ste3mel.ستعمل.r ; utiliser, avec « tu »
s5en ; سخن ; verbe ; - ; - ; il a chauffé
ssouvgard ; السوڤڭارد ; nom ; - ; s.ال.a+souvgard.سوڤڭارد.r ; la sauvegarde
t5elli ; تخلّي ; verbe ; a1-14-5elli ; t.ت.p+5elli.خلّي.r ; laisser, avec « tu »
y3awnek ; يعاونك ; verbe ; a2-25-3awen ; y.ي.p+3awn.عاون.r+ek.ك.o ; t’aider, avec « il »
''')
# 1
E(1,'qcm',C,'n:tout-seul','vocabulaire',"bou7dou : tout seul, sans que personne n’y touche.",p="tilifouni kayTfa bou7dou. || Mon téléphone| s’éteint| tout seul.",c=["J’éteins mon téléphone moi-même.","Mon téléphone s’éteint tout seul.","Mon téléphone est tout neuf."],b=1)
E(1,'trou',"Compléter : la prise",'briz','vocabulaire',"lbriz : là où l’on branche le chargeur.",p="dir lcharjour f lbriz. || Mets| le chargeur| dans| la prise.",s=3,d=['lma','ttellaja'])
E(1,'transformation',"Même phrase, mais pour la tablette",'n:tout-seul','accord',"TTabliT est féminin : katTfa, bou7dha.",p="ttilifoun kayTfa bou7dou. || Le téléphone| s’éteint| tout seul.",r=["TTabliT katTfa bou7dha. || La tablette| s’éteint| toute seule."])
E(1,'ordre',O,'5it','ordre',"Le mot interrogatif, la chose, puis dyal.",p="fin l5iT dyal lcharjour? || Où est| le fil| du|3 chargeur ?")
E(1,'association',A,'tablit dicharja briz 5it 5wa','vocabulaire',"dicharja : l’appareil est à plat ; 5wa : il s’est vidé.",a=[('tablit','tablette (écran)'),('dicharja','il s’est déchargé, il est à plat'),('briz','prise (de courant)'),('5it','fil'),('5wa','il s’est vidé')])
E(1,'trou',"Compléter : tout seul, avec « je »",'n:tout-seul','personne',"« Je » : bou7di.",p="Sle7t tilifouni bou7di. || J’ai réparé| mon téléphone| tout seul.",s=2,d=['bou7dou','bou7dha'])
E(1,'conjugaison',"Conjuguer « éteindre » au passé, avec « je »",'tfa/passe','personne',"« Je » au passé : Tfit.",v=('tfa','passe','1s','affirmatif'),p="Tfit DDou w n3est. || J’ai éteint| la lumière| et| j’ai dormi.")
E(1,'saisie',W,'dicharja','vocabulaire',"tilifouni, puis dicharja : « il s’est déchargé ».",e="Dis que ton téléphone est à plat. (à plat : dicharja)",r=["tilifouni dicharja. || Mon téléphone| est à plat.","ttilifoun dyali dicharja. ||1 Mon |0téléphone|2 est à plat.","tilifouni dicharja liya. ||0,2 Mon téléphone|1 s’est déchargé.","dicharja liya ttilifoun. ||1 Mon |2téléphone|0 s’est déchargé."])
E(1,'saisie',W,'tfa/imperatif tfa','vocabulaire',"Tfi : éteins.",e="Demande à un ami d’éteindre la lumière, poliment. (s’il te plaît : 3afak)",r=["Tfi DDou, 3afak. || Éteins| la lumière,| s’il te plaît.","3afak, Tfi DDou. || S’il te plaît,| éteins| la lumière.","wa5a tTfi DDou? || Peux-tu| éteindre| la lumière ?","wach t9der tTfi DDou? || Est-ce que| tu peux| éteindre| la lumière ?","wach t9der tTfi DDou, 3afak? || Est-ce que| tu peux| éteindre| la lumière,| s’il te plaît ?","wa5a tTfi DDou, 3afak? || Peux-tu| éteindre| la lumière,| s’il te plaît ?"])
E(1,'replique',Q,'dicharja briz','vocabulaire',"Un appareil à plat n’est pas en panne : il faut le brancher.",x="Une amie te montre sa tablette noire : « TTabliT dyali 5asra! » Tu vois que la batterie est vide.",c=[("Tfi DDou, 3afak. || Éteins| la lumière,| s’il te plaît.",False,"La lumière n’a rien à voir avec sa tablette."),("ma_t5afich, lbatri 5awya. diri l5iT f lbriz. || N’aie pas peur,| la batterie| est vide.| Mets| le fil| dans| la prise.",True,"Oui : tu la rassures, puis tu lui dis quoi faire."),("chri we7da jdida. || Achètes-en| une| neuve.",False,"Elle n’est pas cassée : il suffit de la charger.")])
E(1,'saisie',R,'n:tout-seul','personne',"bou7d- suit celui qui agit : ici « je », donc bou7di.",e="On te demande : « chkoun Sle7 lpisi? » Réponds : « Je l’ai réparé tout seul. » (je l’ai réparé : Sle7tou)",r=["Sle7tou bou7di. || Je l’ai réparé| tout seul.","ana Sle7tou bou7di. || Moi,| je l’ai réparé| tout seul.","ana lli Sle7tou bou7di. || C’est moi| qui| l’ai réparé| tout seul.","Sle7tou ana bou7di. ||1 Moi,|0 je l’ai réparé|2 tout seul.","bou7di Sle7tou. ||1 Je l’ai réparé |0tout seul.","Sle7t lpisi bou7di. || J’ai réparé| l’ordinateur| tout seul."])
u.lecon(1,"Elle s’éteint toute seule !","dire ce qui ne va pas avec un appareil, et ce qui se fait tout seul.",(0,3),['tablit dicharja briz 5it','tfa 5wa'],"Repère la fin de bou7d- : elle change avec la personne ou la chose qui agit seule.",'tout-seul-p-1 tout-seul-p-2 tout-seul-p-4',
 ("« La tablette s’éteint toute seule » se dit :",["TTabliT katTfa bou7dou","TTabliT katTfa bou7di","TTabliT katTfa bou7dha"],2,"TTabliT est féminin : bou7dha."),'tout-seul',"Expliquer une panne à quelqu’un.")
# 2
E(2,'qcm',C,'n:servir-a','vocabulaire',"lach katnfe3 : à quoi elle sert.",p="lach katnfe3 had lbouTouna? || À quoi| sert| ce| bouton ?",c=["Où est ce bouton ?","À quoi sert ce bouton ?","Pourquoi ce bouton est-il rouge ?"],b=1)
E(2,'trou',"Compléter : l’écran",'chacha','vocabulaire',"chchacha : la partie que l’on regarde.",p="chchacha ch3lat! || L’écran| s’est allumé !",s=0,d=['lklavi','lbriz'])
E(2,'transformation',"Même question, mais pour le fil",'n:servir-a','accord',"l5iT est masculin : kaynfe3.",p="lach katnfe3 had lbouTouna? || À quoi| sert| ce| bouton ?",r=["lach kaynfe3 had l5iT? || À quoi| sert| ce| fil ?","had l5iT, lach kaynfe3? || Ce| fil,| à quoi| sert-il ?"])
E(2,'ordre',O,'werrek','ordre',"Le verbe, 3la, puis la chose.",p="werrek 3la had lbouTouna, 3afak. || Appuie| sur| ce| bouton,| s’il te plaît.",o=[[4,0,1,2,3]])
E(2,'association',A,'boutouna chacha lamba klavi lizikoutour','vocabulaire',"lklavi sert à écrire, lizikoutour à écouter.",a=[('boutouna','bouton (d’appareil, de vêtement)'),('chacha','écran'),('lamba','lampe, ampoule'),('klavi','clavier'),('lizikoutour','écouteurs')])
E(2,'trou',"Compléter : charger, avec « on »",'n:servir-a','temps',"Après bach, la forme courte, sans kan-.",p="had l5iT kanste3mlouh bach ncharjiw TTabliT. || Ce| fil,| on l’utilise| pour| charger| la tablette.",s=4,d=['kancharjiw','kancharji'])
E(2,'conjugaison',"Conjuguer « appuyer » à l’impératif, avec « tu » au féminin",'werrek/imperatif','personne',"À une femme, on ajoute -i : werrki.",v=('werrek','imperatif','2sf','affirmatif'),p="werrki 3la l5Der bach tjawbi. || Appuie| sur| le vert| pour| répondre.")
E(2,'saisie',W,'werrek boutouna','vocabulaire',"Devant une chose, werrek prend 3la.",e="Dis à un ami : « Appuie sur ce bouton. »",r=["werrek 3la had lbouTouna. || Appuie| sur| ce| bouton.","werrek 3la had lbouTouna, 3afak. || Appuie| sur| ce| bouton,| s’il te plaît.","werrek 3la had lbouToun. || Appuie| sur| ce| bouton.","3afak, werrek 3la had lbouTouna. || S’il te plaît,| appuie| sur| ce| bouton."])
E(2,'saisie',W,'n:servir-a','accord',"laplikasyoun est féminin : katnfe3.",e="Demande à quoi sert cette application. (cette application : had laplikasyoun)",r=["lach katnfe3 had laplikasyoun? || À quoi| sert| cette| application ?","had laplikasyoun, lach katnfe3? || Cette| application,| à quoi| sert-elle ?","3layach{à_quoi} katnfe3 had laplikasyoun? || À quoi| sert| cette| application ?","lach kanste3mlou had laplikasyoun? || À quoi| utilise-t-on| cette| application ?","ach katdir had laplikasyoun? || Que| fait| cette| application ?","chnou katdir had laplikasyoun? || Que| fait| cette| application ?"])
E(2,'replique',Q,'n:servir-a','vocabulaire',"On explique l’usage avec kanste3mlouh bach.",x="Ta grand-mère te montre un clavier : « w hada, lach kaynfe3? »",c=[("kanste3mlouh bach nketbou. || On l’utilise| pour| écrire.",True,"Oui : tu dis à quoi il sert, avec bach et la forme courte."),("hada ghali bezzaf. || C’|2 est trop |1cher.",False,"Elle demande l’usage, pas le prix."),("chchacha ch3lat. || L’écran| s’est allumé.",False,"C’est vrai peut-être, mais elle parle du clavier.")])
E(2,'saisie',R,'lamba n:servir-a','temps',"bach, puis n9ra.",e="On te demande : « 3lach katste3mel llamba? » Réponds : « Pour lire la nuit. » (lire, avec « je » : n9ra)",r=["bach n9ra f llil. || Pour| lire| la| nuit.","kanste3melha bach n9ra f llil. || Je l’utilise| pour| lire| la| nuit.","kanste3mel llamba bach n9ra f llil. || J’utilise| la lampe| pour| lire| la| nuit."])
u.lecon(2,"À quoi sert ce fil ?","demander à quoi sert un appareil, et montrer comment s’en servir.",(4,7),['werrek boutouna chacha','lamba klavi lizikoutour'],"Repère l’explication : bach, « pour », puis le verbe sans kan-.",'servir-a-p-1 servir-a-p-2 servir-a-p-5',
 ("« On l’utilise pour charger » se dit :",["kanste3mlouh bach ncharjiw","kanste3mlouh bach kancharjiw","kanste3mlouh lach ncharjiw"],0,"bach, puis la forme courte : ncharjiw."),'servir-a',"Expliquer un appareil à quelqu’un.")
# 3
E(3,'qcm',C,'n:chaque-fois','vocabulaire',"we9tma : chaque fois que.",p="we9tma n7ell had laplikasyoun, lpisi kaytblouka. || Chaque fois que| j’ouvre| cette| application,| l’ordinateur| se bloque.",c=["J’ai ouvert l’application et l’ordinateur marche.","J’ouvre l’application avant l’ordinateur.","Chaque fois que j’ouvre cette application, l’ordinateur se bloque."],b=2)
E(3,'trou',"Compléter : me connecter",'ntkounikta','vocabulaire',"ntkounikta : aller sur internet.",p="ma_9dertch ntkounikta, rrizou 5ayeb. || Je n’ai pas pu| me connecter,| le réseau| est mauvais.",s=1,d=['nwerrek','nnouD'])
E(3,'transformation',"Même phrase, avec « chaque fois que tu veux »",'n:chaque-fois','temps',"we9tma, puis le passé : bghiti.",p="3eyyeT liya ghedda. ||0,1 Appelle-moi|2 demain.",r=["3eyyeT liya we9tma bghiti. ||0,1 Appelle-moi|2 quand| tu veux.","we9tma bghiti, 3eyyeT liya. || Quand| tu veux,|2,3 appelle-moi."])
E(3,'ordre',O,'n:chaque-fois','ordre',"we9tma, le verbe, puis la conséquence.",p="we9tma nwerrek hna, kayTfa. || Chaque fois que| j’appuie| ici,| il s’éteint.",o=[[3,0,1,2]])
E(3,'association',A,'aplikasyoun ntilicharji ntkounikta tblouka 2ichara','vocabulaire',"ntilicharji : prendre une application ou une vidéo sur internet.",a=[('aplikasyoun','application'),('ntilicharji','télécharger, mettre en ligne (avec « je »)'),('ntkounikta','me connecter (avec « je »)'),('tblouka','il s’est bloqué'),('2ichara','signal, signe')])
E(3,'trou',"Compléter : à chaque fois",'n:chaque-fois','vocabulaire',"koul merra ouvre une phrase complète : koul merra, puis kannsa.",p="koul_merra kannsa lkoud! || À chaque fois,| j’oublie| le code !",s=0,d=['we9tma','finma'])
E(3,'conjugaison',"Conjuguer « appuyer » au présent, avec « il »",'werrek/present','personne',"« Il » au présent : kay-.",v=('werrek','present','3sm','affirmatif'),p="we9tma d5el, kaywerrek 3la lbouTouna. || Chaque fois qu’| il entre,| il appuie| sur| le bouton.")
E(3,'saisie',W,'ntilicharji aplikasyoun','vocabulaire',"bghit, puis ntilicharji.",e="Dis que tu veux télécharger cette application. (cette application : had laplikasyoun)",r=["bghit ntilicharji had laplikasyoun. || Je veux| télécharger| cette| application.","had laplikasyoun, bghit ntilicharjiha. || Cette| application,| je veux| la télécharger."])
E(3,'saisie',W,'n:chaque-fois','temps',"we9tma bghiti, dans un sens ou dans l’autre.",e="Dis à un ami : « Viens quand tu veux. » (viens : aji)",r=["aji we9tma bghiti. || Viens| quand| tu veux.","we9tma bghiti, aji. || Quand| tu veux,| viens.","aji 3endi we9tma bghiti. || Viens| chez moi| quand| tu veux.","aji 3endna we9tma bghiti. || Viens| chez nous| quand| tu veux."])
E(3,'replique',Q,'2ichara tblouka','vocabulaire',"Donner la cause du problème : pas de réseau.",x="Au bord de la mer, un ami te demande : « 3lach ma jawebtinich lbare7? »",c=[("we9tma bghiti. || Quand| tu veux.",False,"Il demande pourquoi, pas quand."),("ma_kanch rrizou temma, ma_9dertch ntkounikta. ||0 Il n’y avait pas de |1réseau| là-bas,| je n’ai pas pu| me connecter.",True,"Oui : tu donnes la cause clairement."),("beddel llamba. || Change| l’ampoule.",False,"La lampe n’a rien à voir avec son message.")])
E(3,'saisie',R,'tblouka','vocabulaire',"tblouka, ou lpisi tblouka.",e="On te demande : « mal lpisi dyalek? » Réponds : « Il s’est bloqué. »",r=["tblouka. || Il s’est bloqué.","lpisi tblouka. || L’ordinateur| s’est bloqué.","lpisi dyali tblouka. ||1 Mon |0ordinateur|2 s’est bloqué.","tblouka liya. ||0,1 Il s’est bloqué.","rah tblouka. ||0,1 Il s’est bloqué."])
u.lecon(3,"Il se bloque à chaque fois","décrire un problème qui revient chaque fois que je fais quelque chose.",(8,11),['aplikasyoun ntilicharji ntkounikta','tblouka 2ichara we9tma'],"Repère ce qui se répète : we9tma devant un verbe, koul merra pour dire « à chaque fois ».",'chaque-fois-p-1 chaque-fois-p-2 chaque-fois-p-3',
 ("« Appelle-moi quand tu veux » se dit :",["3eyyeT liya bghiti we9tma","3eyyeT liya we9tma lli bghiti","3eyyeT liya we9tma bghiti"],2,"we9tma, puis le verbe, sans lli."),'chaque-fois',"Décrire un problème à un réparateur.")
# 4
E(4,'qcm',C,'roubou n:tout-seul','vocabulaire',"kay5dem bou7dou : il travaille tout seul.",p="rroubou kaychTTeb ddar bou7dou. || Le robot| balaie| la maison| tout seul.",c=["Le robot balaie la maison tout seul.","Le robot est tombé dans la maison.","J’ai balayé la maison sans le robot."],b=0)
E(4,'trou',"Compléter : l’alarme",'lalarm','vocabulaire',"lalarm : elle sonne quand il y a un problème.",p="lalarm Sounat f nneSS dyal llil! || L’alarme| a sonné| au| milieu| de| la nuit !",s=0,d=['lizikoutour','lbriz'])
E(4,'transformation',"Même phrase, au pluriel : les appareils",'jihaz','accord',"Un appareil : jihaz ; des appareils : 2ajhiza.",p="Tfi jjihaz. || Éteins| l’appareil.",r=["Tfi l2ajhiza. || Éteins| les appareils."])
E(4,'ordre',O,'loujisyel','ordre',"had, le nom, puis la description.",p="had lloujisyel fabour w moufid. || Ce| logiciel| est gratuit| et| utile.",o=[[0,1,4,3,2]])
E(4,'association',A,'jihaz 2iliktrouni tiknouloujya lalarm loujisyel','vocabulaire',"loujisyel : dans l’ordinateur ; jihaz : l’objet lui-même.",a=[('jihaz','appareil'),('2iliktrouni','électronique'),('tiknouloujya','technologie'),('lalarm','alarme'),('loujisyel','logiciel')])
E(4,'conjugaison',"Conjuguer « éteindre » au présent, avec « elle »",'tfa/present','personne',"« Elle éteint » : katTfi. « Elle s’éteint » : katTfa.",v=('tfa','present','3sf','affirmatif'),p="nadia katTfi ttilifoun f llil. || Nadia| éteint| le téléphone| la| nuit.")
E(4,'trou',"Compléter : électronique, au féminin",'2iliktrouni','accord',"nnous5a est féminin : 2iliktrouniya.",p="SifeT liya nnous5a l2iliktrouniya. ||0,1 Envoie-moi|2 la copie| électronique.",s=3,d=['l2iliktrouni','lkahraba2i'])
E(4,'saisie',W,'jihaz n:servir-a','negation',"ma 3reftch, lach, puis kaynfe3.",e="Dis que tu ne sais pas à quoi sert cet appareil. (cet appareil : had jjihaz)",r=["ma_3reftch lach kaynfe3 had jjihaz. || Je ne sais pas| à quoi| sert| cet| appareil.","ma_3reftch had jjihaz lach kaynfe3. || Je ne sais pas|3 à quoi |4sert |1cet |2appareil.","ma_3reftch 3layach{à_quoi} kaynfe3 had jjihaz. || Je ne sais pas| à quoi| sert| cet| appareil.","ma_kan3refch lach kaynfe3 had jjihaz. || Je ne sais pas| à quoi| sert| cet| appareil."])
E(4,'saisie',W,'roubou','vocabulaire',"chra, puis roubou.",e="Dis que Karim a acheté un robot qui balaie la maison. (qui balaie : kaychTTeb)",r=["karim chra roubou kaychTTeb ddar. || Karim| a acheté| un robot| qui balaie| la maison.","karim chra wa7ed rroubou kaychTTeb ddar. || Karim| a acheté|2 un |3robot| qui balaie| la maison.","karim chra roubou lli kaychTTeb ddar. || Karim| a acheté| un robot| qui| balaie| la maison.","karim chra wa7ed rroubou lli kaychTTeb ddar. || Karim| a acheté|2 un |3robot| qui| balaie| la maison."])
E(4,'replique',Q,'tiknouloujya','vocabulaire',"Un avis nuancé : c’est utile, mais pas toujours.",x="Karim te dit : « ttiknouloujya zwina! ma b9itch m7taj nnouD! » Tu n’es pas tout à fait d’accord.",c=[("Tfi l2ajhiza kamlin. ||0 Éteins|2 tous |1les appareils.",False,"C’est un ordre, pas un avis."),("fin l5iT dyal lcharjour? || Où est| le fil| du|3 chargeur ?",False,"Ce n’est pas une réponse à ce qu’il dit."),("moufida, walakin ila tilifounek dicharja, ghadi_tb9a f DDlam! || C’est utile,| mais| si| ton téléphone| est à plat,| tu vas rester| dans| le noir !",True,"Oui : tu reconnais l’avantage, puis tu montres la limite.")])
E(4,'saisie',R,'lalarm n:tout-seul','accord',"lalarm est féminin : Sounat bou7dha.",e="Un voisin crie : « chkoun Souna lalarm? » Réponds : « Personne, elle a sonné toute seule ! » (personne : 7tta wa7ed ; elle a sonné : Sounat)",r=["7tta wa7ed, Sounat bou7dha! ||0,1 Personne,|2 elle a sonné| toute seule !","7tta wa7ed! lalarm Sounat bou7dha. ||0,1 Personne !|2 L’alarme| a sonné| toute seule.","Sounat bou7dha! || Elle a sonné| toute seule !","lalarm Sounat bou7dha. || L’alarme| a sonné| toute seule."])
u.lecon(4,"La grand-mère connectée","parler des appareils de la maison et dire ce que j’en pense.",(12,15),['jihaz 2iliktrouni roubou','tiknouloujya lalarm loujisyel'],"Repère qui agit : une personne qui utilise l’appareil, ou l’appareil lui-même.",'servir-a-p-6 servir-a-p-12 servir-a-p-10',
 ("« Je ne sais pas à quoi ça sert » se dit :",["ma 3reftch 3lach kaynfe3","ma 3reftch lach kaynfe3","ma 3reftch bach kaynfe3"],1,"L’utilité se demande avec lach."),'servir-a',"Présenter ce qu’il y a chez toi.")
# 5
E(5,'qcm',C,'risala','vocabulaire',"t5elli : laisser ; risala : message.",p="wach bghiti t5elli lih chi risala? || Est-ce que| tu veux|3 lui |2laisser| un| message ?",c=["Est-ce que tu as lu son message ?","Est-ce que tu veux lui laisser un message ?","Est-ce qu’il t’a appelé ?"],b=1)
E(5,'trou',"Compléter : la traduction",'terjama','vocabulaire',"tterjama : d’une langue à l’autre.",p="had laplikasyoun katnfe3 f tterjama. || Cette| application| sert| à| la traduction.",s=4,d=['lmoukalama','lalarm'])
E(5,'transformation',"Même phrase, mais avec « nous »",'n:tout-seul','personne',"« Nous » : derna, bou7dna.",p="dert had laplikasyoun bou7di. || J’ai fait| cette| application| tout seul.",r=["derna had laplikasyoun bou7dna. || Nous avons fait| cette| application| tout seuls.","7na{nous#pronom-=حنا} derna had laplikasyoun bou7dna. ||0,1 Nous avons fait|2 cette| application| tout seuls."])
E(5,'ordre',O,'kantwasel','ordre',"Le verbe, m3a et la personne, puis le moment.",p="kantwaSel m3a l3a2ila koul_nhar. || Je suis en contact| avec| la famille| chaque jour.",o=[[3,0,1,2],[0,3,1,2]])
E(5,'association',A,'risala moukalama kantwasel terjama loujisyel','vocabulaire',"moukalama : on parle ; risala : on écrit.",a=[('risala','message, lettre'),('moukalama','appel (téléphonique)'),('kantwasel','je communique, je reste en contact'),('terjama','traduction'),('loujisyel','logiciel')])
E(5,'conjugaison',"Conjuguer « appuyer » au futur, avec « nous »",'werrek/futur','personne',"« Nous » au futur : ghadi n-…-ou.",v=('werrek','futur','1p','affirmatif'),p="ghadi_nwerrkou bjouj, yallah! || Nous allons appuyer| tous les deux,| allez !")
E(5,'trou',"Compléter : apprendre tout seuls, avec « ils »",'n:tout-seul','personne',"« Ils » : bou7dhoum.",p="ddrari y9edrou yt3ellmou bou7dhoum. || Les enfants| peuvent| apprendre| tout seuls.",s=3,d=['bou7dou','bou7dna'])
E(5,'saisie',W,'moukalama','vocabulaire',"3endi wa7ed lmoukalama ; daba, au début ou à la fin.",e="Dis que tu as un appel maintenant. (un appel : wa7ed lmoukalama)",r=["3endi wa7ed lmoukalama daba. || J’ai|1 un |2appel| maintenant.","daba 3endi wa7ed lmoukalama. || Maintenant,| j’ai|2 un |3appel.","3endi moukalama daba. || J’ai| un appel| maintenant.","daba 3endi moukalama. || Maintenant,| j’ai| un appel."])
E(5,'saisie',W,'kantwasel','vocabulaire',"kantwaSel, puis m3a devant la personne.",e="Dis que tu restes en contact avec ta famille par téléphone. (la famille : l3a2ila)",r=["kantwaSel m3a l3a2ila b ttilifoun. || Je reste en contact| avec| la famille| par| téléphone.","kantwaSel m3a 3a2ilti b ttilifoun. || Je reste en contact| avec| ma famille| par| téléphone.","kantwaSel b ttilifoun m3a l3a2ila. || Je reste en contact|3 avec|4 la famille|1 par|2 téléphone.","kantwaSel m3a l3a2ila dyali b ttilifoun. || Je reste en contact| avec|3 ma |2famille|4 par|5 téléphone."])
E(5,'replique',Q,'n:chaque-fois','vocabulaire',"Proposer son aide pour la suite : we9tma 7tajitini.",x="Tu as réparé le téléphone d’une voisine. Elle te dit : « llah y5ellik! » Tu veux lui dire de ne pas hésiter.",c=[("ma_9dertch ntkounikta. || Je n’ai pas pu| me connecter.",False,"Cela ne répond pas à son merci."),("machi mouchkil. we9tma 7tajitini, 3eyyTi liya. ||0,1 Pas de problème.| Chaque fois que| tu as besoin de moi,|4,5 appelle-moi.",True,"Oui : c’est chaleureux, et elle saura qui appeler."),("tilifounek 9dim bezzaf. || Ton téléphone| est|2 trop |1vieux.",False,"C’est peut-être vrai, mais ce n’est pas gentil.")])
E(5,'saisie',R,'n:servir-a','temps',"bach, puis la forme courte.",e="On te demande : « lach kaynfe3 had lprougram? » Réponds : « On l’utilise pour traduire. » (traduire, avec « nous » : nterjmou)",r=["kanste3mlouh bach nterjmou. || On l’utilise| pour| traduire.","bach nterjmou. || Pour| traduire.","kaynfe3 f tterjama. || Il sert| à| la traduction.","kaynfe3 bach nterjmou. || Il sert| à| traduire."])
u.lecon(5,"Dix mille personnes !","rester en contact avec les autres et proposer mon aide.",(16,19),['risala moukalama kantwasel','terjama'],"Repère les trois idées de l’unité : bou7d- pour « tout seul », we9tma pour « chaque fois que », bach pour « pour ».",'tout-seul-p-9 tout-seul-p-12 chaque-fois-p-9',
 ("« Les enfants apprennent tout seuls » se dit :",["ddrari kayt3ellmou bou7dna","ddrari kayt3ellmou bou7dhoum","ddrari kayt3ellmou bou7dou"],1,"« Ils » : bou7dhoum."),'tout-seul',"Aider un voisin avec son téléphone.",True)
ec=u.ec
for r,t in [
(419,"aji njerrbou lbouToun d lalarm. || Viens,| essayons| le bouton| de| l’alarme."),
(421,"wa5a, rah werrekt 3lih w ma_kaynch SSout. njerrbou lghwat? || D’accord,|1,2 j’ai appuyé| dessus| et|5 il n’y a pas| de son.| On essaie| de crier ?"),
(1003,"wella ghir nwerrkou 3la lbouToun dyal lalarm. || Ou| simplement| appuyer| sur| le bouton| de| l’alarme."),
(3600,"ah, kanDenn belli ghay5eSSna nwerrkou 3la bouToun lmoukalamat TTawari2. || Oui,| je pense| que| nous devrons| appuyer| sur| le bouton| des appels| d’urgence."),
(1390,"ghadi_nwerrek 3la lbouToun dyal ssouvgard. || Je vais appuyer| sur| le bouton| de| sauvegarde."),
(11894,"lkliyan 9aren l2atmina b wa7ed laplikasyoun. || Le client| a comparé| les prix| avec| une| application."),
(4181,"yanis 3Tani TTabliT f 3id miladi. || Yanis| m’a donné| la tablette| pour|4,5 mon anniversaire."),
(11862,"rroubou kemmel lmouhimma dyalou. || Le robot| a terminé|3 sa |2mission."),
(12295,"3emmrek fekkerti ch7al Tewwrat ttiknouloujya? ||0,1 As-tu déjà pensé| combien|4 la technologie |3a évolué ?"),
(12307,"3emmrek fekkerti kifach ttiknouloujya beddlat kifach kantwaSlou? ||0,1 As-tu déjà pensé| à la façon dont| la technologie| a changé| notre manière| de communiquer ?"),
(3881,"l2ajhiza l2iliktrouniya fiha bezzaf dyal lmawadd kimya2iya samma. || Les appareils| électroniques| contiennent| beaucoup| de| produits| chimiques| toxiques."),
(5195,"tilifouni dicharja. || Mon téléphone| est à plat."),
(5173,"rah yallah 5wa men lcharj. ||0,1,2 Il vient de se vider| de| sa charge."),
(2606,"7it hna ma_3endich 2ichara. || Parce qu’| ici| je n’ai pas| de signal."),
(11120,"fin ne9der ntkounikta? || Où| puis-je| me connecter ?"),
(1510,"kanSayeb loujisyelat l chcharikat. || Je fabrique| des logiciels| pour| les entreprises."),
(9631,"we9tma l9it lfourSa. || Chaque fois que| j’en ai| l’occasion."),
(8760,"ch3el m3ak llamba. || Allume| donc| la lampe."),
(11838,"lalarm Sounat bjehd. || L’alarme| a sonné| fort."),
(3628,"had lasansour kay5ser bezzaf, w lalarm ma_kat5demch. || Cet| ascenseur| tombe |3souvent |2en panne,| et| l’alarme| ne marche pas."),
(9726,"wach bghiti t5elli lih chi risala? || Est-ce que| tu veux|3 lui |2laisser| un| message ?"),
(11300,"kayna wa7ed rrisala lfou9, ila hezziti rasek. || Il y a|1 un |2message| en haut,| si| tu lèves| la tête."),
(1118,"ma_3reftch kifach n5eddemha. || Je ne sais pas| comment| la faire marcher."),
(9969,"ma_3reftch kifach nste3mlou. || Je ne sais pas| comment| l’utiliser."),
(4183,"rah werrani kifach kat5dem. ||0,1 Il m’a montré| comment| elle marche."),
(9110,"had lpisi ma_b9ach mazal 5eddam. || Cet| ordinateur|2,3 ne |4marche |2,3plus."),
(7351,"Tfi DDou. || Éteins| la lumière."),
(7352,"ch3el DDou. || Allume| la lumière."),
(9983,"Tfi DDwaw. || Éteins| les lumières."),
(7045,"Tfa liya ttilifoun. ||1 Mon |2téléphone|0 s’est éteint."),
(1971,"njerreb ttilifoun, walakin ma_kaynch rrizou. || J’essaie| le téléphone,| mais| il n’y a pas| de réseau."),
(1394,"jerrebt b tilifouni sa3a 7tta houwa ma_fihch rrizou. || J’ai essayé| avec| mon téléphone,| mais|4,5 lui non plus| n’a pas| de réseau."),
(11811,"lpisi s5en. || L’ordinateur| a chauffé."),
(7178,"kancharji tilifouni. || Je charge| mon téléphone."),
(5172,"wach charjitih mou2e55aran? || Est-ce que| tu l’as chargé| récemment ?"),
(7971,"ghantilicharjih. || Je vais le télécharger."),
(244,"ghan3awed nch3el tilifouni 3awtani. || Je vais|1 rallumer| mon téléphone| encore une fois."),
(8751,"ttelfaza ma_5eddamach. || La télé| ne marche pas."),
(7981,"SifeT liya misaj. ||0 Il |1m’|0a envoyé|2 un message."),
(9779,"wach 3endek anstagram? || Est-ce que| tu as| Instagram ?"),
(12518,"kant3ellem lougha jdida f lantirnit. || J’apprends| une |1langue |2nouvelle| sur| internet."),
(1483,"jerrebti tste3mel chi prougram dyal tterjama f lpisi bach y3awnek? || As-tu essayé| d’utiliser| un| programme| de| traduction| sur| l’ordinateur| pour| t’aider ?"),
(2238,"wa5a n5eddem tilifounek? || Est-ce que je peux| utiliser| ton téléphone ?"),
(8729,"kay3ich f had ddar bou7dou. || Il vit| dans| cette| maison| tout seul."),
(3666,"hadchi machi dourijin. || Ça,| ce n’est pas| original."),
]: ec(r,t)

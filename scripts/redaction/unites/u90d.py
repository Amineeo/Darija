from u90c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'koul-wa7ed-f-noubtou','vocabulaire',"nouba : un tour.",p="3afakoum, koul_wa7ed_f_noubtou! || S’il vous plaît,| chacun son tour !",c=["S’il vous plaît, tous ensemble !","S’il vous plaît, chacun chez soi !","S’il vous plaît, chacun son tour !"],b=2)
E(1,'trou',"Compléter : écoute-moi",'sme3ni','vocabulaire',"Il hoche la tête. Il hoche aussi la tête quand personne ne parle.",p="sme3ni mezyan. || Écoute-moi| bien.",s=0,d=['ntouma','noubti'])
E(1,'transformation',"Même phrase, à plusieurs personnes",'n:prendre-la-parole','accord',"À plusieurs, le verbe prend -ou, avant -ni.",p="sme3ni 3afak! || Écoute-moi,| s’il te plaît !",r=["sme3ouni 3afakoum! || Écoutez-moi,| s’il vous plaît !"])
E(1,'ordre',O,'ntouma','ordre',"Pourquoi, parlez-vous, vous deux.",p="3lach kathDerou ntouma_bjouj? || Pourquoi| parlez-vous,| vous deux ?",o=[[2,0,1]])
E(1,'association',A,'ntouma sme3ni koul-wa7ed-f-noubtou','vocabulaire',"Tout pour lancer une soirée qui finira tard.",a=[('ntouma','vous, à plusieurs'),('sme3ni','écoute-moi'),('koul-wa7ed-f-noubtou','chacun son tour'),('b1-51-noukta','blague'),('a2-29-sou2al','question')])
E(1,'trou',"Compléter : vous",'ntouma','vocabulaire',"Six personnes sur un banc. Le banc n’en pense pas moins.",p="ntouma men hna? || Vous êtes| d’| ici ?",s=0,d=['nta','ana'])
E(1,'trou',"Compléter : mon tour",'koul-wa7ed-f-noubtou','accord',"« Mon » : -i à la fin.",p="sme7_liya, daba noubti. || Pardon,| maintenant,| c’est mon tour.",s=2,d=['noubtek','noubtkoum'])
E(1,'saisie',W,'koul-wa7ed-f-noubtou','vocabulaire',"koul wa7ed, puis f noubtou.",e="Quatre enfants, une balançoire, et chacun la tient par un bout. Annonce la loi : « Chacun son tour ! »",r=["koul_wa7ed_f_noubtou! || Chacun son tour !","3afakoum, koul_wa7ed_f_noubtou! || S’il vous plaît,| chacun son tour !"])
E(1,'saisie',W,'sme3ni','accord',"sme3ouni, puis 3afakoum.",e="La réunion a commencé il y a dix minutes, le silence toujours pas. Tape dans tes mains : « Écoutez-moi, s’il vous plaît ! »",r=["sme3ouni 3afakoum! || Écoutez-moi,| s’il vous plaît !","3afakoum, sme3ouni! || S’il vous plaît,| écoutez-moi !"])
E(1,'replique',Q,'n:prendre-la-parole','vocabulaire',"Signaler que c’est à toi de parler.",x="Le jeu fait le tour de la table. Ton voisin joue une fois, deux fois, et tend la main vers les dés.",c=[("sme7_liya, daba noubti. || Pardon,| maintenant,| c’est mon tour.",True,"Oui. Il te rend les dés, et garde une pistache."),("3lach katDe7kou? || Pourquoi| riez-vous ?",False,"Personne ne riait. Maintenant, si."),("ntouma men hna? || Vous êtes| d’| ici ?",False,"C’est ta famille. Oui, ils sont d’ici.")])
E(1,'saisie',R,'ntouma','accord',"iyeh, 7na, men, puis hna.",e="Une touriste vous arrête, ton ami et toi, avec une carte à l’envers : « ntouma men hna? » Réponds : « Oui, nous sommes d’ici. »",r=["iyeh, 7na men hna. || Oui,| nous sommes| d’| ici.","ayeh, 7na men hna. || Oui,| nous sommes| d’| ici."])
u.lecon(1,"Écoutez-moi !","appeler l’attention d’un groupe.",(0,3),['koul-wa7ed-f-noubtou ntouma','sme3ni'],"Laquelle parle à une personne, laquelle à plusieurs ?",'prendre-la-parole-p-6 prendre-la-parole-p-3 prendre-la-parole-p-8',
 ("À plusieurs personnes, « écoutez-moi » se dit :",["sme3ini","sme3ouni","sme3ni"],1,"-ou pour « vous », puis -ni pour « moi »."),'prendre-la-parole',"Obtenir trois secondes de silence.")
# 2
E(2,'qcm',C,'n9der-nzid','vocabulaire',"nzid : ajouter, avec « je ».",p="wach n9der_nzid_chi_7aja? || Est-ce que| je peux ajouter quelque chose ?",c=["Est-ce que je peux ajouter quelque chose ?","Est-ce que tu veux autre chose ?","Est-ce que je peux partir ?"],b=0)
E(2,'trou',"Compléter : moi aussi",'7tta-ana','vocabulaire',"Il bâille. Tu bâilles. C’est un début d’amitié.",p="7tta_ana 3yit. || Moi aussi,| je suis fatigué.",s=0,d=['7tta_nta','ntouma'])
E(2,'conjugaison',"Conjuguer « entrer » au passé, avec « je »",'d5el/passe','personne',"« Je » au passé : -t.",v=('d5el','passe','1s','affirmatif'),p="d5elt f lheDra b sou2al. || Je suis entré| dans| la conversation| par| une question.")
E(2,'ordre',O,'n:prendre-la-parole','ordre',"Moi aussi, je veux, dire, quelque chose.",p="7tta_ana bghit ngoul chi_7aja. || Moi aussi,| je veux| dire| quelque chose.",o=[[1,2,3,0]])
E(2,'association',A,'n9der-nzid 7tta-ana hani-kansme3 bla-ma-n9ate3koum sme3ni','vocabulaire',"Entrer dans une conversation, sans enfoncer la porte.",a=[('n9der-nzid','je peux ajouter quelque chose'),('7tta-ana','moi aussi'),('hani-kansme3','je t’écoute'),('bla-ma-n9ate3koum','sans vouloir vous couper'),('sme3ni','écoute-moi')])
E(2,'trou',"Compléter : je t’écoute",'hani-kansme3','vocabulaire',"Tu poses ton téléphone. C’est dire si tu es prêt.",p="hDer, hani_kansme3. || Parle,| je t’écoute.",s=1,d=['7tta_ana','sme3ni'])
E(2,'transformation',"Même phrase, à une seule personne",'bla-ma-n9ate3koum','accord',"« Te » : -ek, à la place de -koum.",p="bla_ma_n9aTe3koum, 3endi sou2al. || Sans vouloir vous couper,| j’ai| une question.",r=["bla_ma_n9aTe3ek, 3endi sou2al. || Sans vouloir te couper,| j’ai| une question."])
E(2,'saisie',W,'n9der-nzid','vocabulaire',"wach, puis n9der nzid chi 7aja.",e="Ils préparent ta surprise d’anniversaire, à voix haute, devant toi. Ils ont oublié le gâteau. Demande : « Est-ce que je peux ajouter quelque chose ? »",r=["wach n9der_nzid_chi_7aja? || Est-ce que| je peux ajouter quelque chose ?","n9der_nzid_chi_7aja? || Je peux ajouter quelque chose ?","wach n9der ghir nzid chi_7aja? || Est-ce que| je peux|2 juste|3 ajouter|4 quelque chose ?"])
E(2,'saisie',W,'bla-ma-n9ate3koum','vocabulaire',"bla ma n9aTe3koum, 3endi, puis sou2al.",e="Le débat sur le meilleur tajine dure depuis midi. Personne n’a demandé qui cuisine. Lance-toi : « Sans vouloir vous couper, j’ai une question. »",r=["bla_ma_n9aTe3koum, 3endi sou2al. || Sans vouloir vous couper,| j’ai| une question.","bla_ma_n9aTe3koum, 3endi wa7ed ssou2al. || Sans vouloir vous couper,| j’ai|2,3 une question."])
E(2,'replique',Q,'hani-kansme3','vocabulaire',"Inviter quelqu’un à parler.",x="Ta nièce tourne autour de ta chaise depuis un quart d’heure. Elle a un secret, et il est trop grand pour elle.",c=[("bla_ma_n9aTe3koum, 3endi sou2al. || Sans vouloir vous couper,| j’ai| une question.",False,"Elle voulait parler. Te voilà avec le secret en moins."),("hDeri, hani_kansme3. || Parle,| je t’écoute.",True,"Oui. Le secret : elle a mangé ton dessert. Il y a deux jours."),("7tta_ana 3yit. || Moi aussi,| je suis fatigué.",False,"Elle n’est pas fatiguée du tout. Elle refait un tour.")])
E(2,'saisie',R,'7tta-ana','vocabulaire',"7tta ana, puis 3yit.",e="Dernier virage de la dune. Ton ami s’assied dans le sable : « ana 3yit! w nta? » Réponds : « Moi aussi, je suis fatigué. »",r=["7tta_ana 3yit. || Moi aussi,| je suis fatigué.","7tta_ana 3eyyan. || Moi aussi,| je suis fatigué.","7tta_ana 3eyyana. || Moi aussi,| je suis fatiguée."])
u.lecon(2,"Je peux ajouter quelque chose ?","entrer poliment dans une conversation.",(4,7),['n9der-nzid bla-ma-n9ate3koum','hani-kansme3 7tta-ana','d5el'],"Quelle phrase demande la permission, laquelle s’excuse d’avance ?",'prendre-la-parole-p-1 prendre-la-parole-p-2 prendre-la-parole-p-7',
 ("« Moi aussi » se dit :",["ana 7tta","7tta ana","ana kamlin"],1,"7tta se place toujours devant la personne."),'prendre-la-parole',"Placer une phrase entre deux gorgées de thé.")
# 3
E(3,'qcm',C,'sme3t-belli','vocabulaire',"Tu rapportes, tu ne garantis pas.",p="sme3t_belli jarna mcha l fransa. || On m’a dit que| notre voisin| est parti| en| France.",c=["J’ai dit au voisin d’aller en France.","On m’a dit que notre voisin est parti en France.","Notre voisin m’a parlé de la France."],b=1)
E(3,'trou',"Compléter : la même chose",'nefs-l7aja','vocabulaire',"La carte fait douze pages. Ton ami a déjà choisi, et lui sait choisir.",p="ghadi na5oud nefs_l7aja. || Je vais| prendre| la même chose.",s=2,d=['De7ka','la5rin'])
E(3,'conjugaison',"Conjuguer « entrer » au passé, avec « ils »",'d5el/passe','personne',"« Ils » au passé : -ou, et le « e » change de place.",v=('d5el','passe','3p','affirmatif'),p="de5lou kamlin f de99a we7da. || Ils sont entrés| tous|2 d’un|4 seul|3 coup.")
E(3,'ordre',O,'n:rebondir','ordre',"Moi aussi, j’ai entendu, la même chose.",p="7tta_ana sme3t nefs_l7aja. || Moi aussi,| j’ai entendu| la même chose.",o=[[1,2,0]])
E(3,'association',A,'sme3t-belli nefs-l7aja la5rin d7ka 7tta-ana','vocabulaire',"Comment naît une rumeur, en cinq mots.",a=[('sme3t-belli','on m’a dit que'),('nefs-l7aja','la même chose'),('la5rin','les autres'),('d7ka','rire'),('7tta-ana','moi aussi')])
E(3,'trou',"Compléter : les autres",'la5rin','vocabulaire',"Vous étiez douze au départ. Tu recomptes : deux, et un chien.",p="w la5rin, fin mchaw? || Et| les autres,| où| sont-ils allés ?",s=1,d=['noubthoum','De7ka'])
E(3,'transformation',"Même phrase, avec « nous »",'sme3t-belli','personne',"« Nous » au passé : -na.",p="sme3t_belli jarna mcha l fransa. || On m’a dit que| notre voisin| est parti| en| France.",r=["sme3na_belli jarna mcha l fransa. || Nous avons entendu dire que| notre voisin| est parti| en| France."])
E(3,'saisie',W,'nefs-l7aja','vocabulaire',"ghadi na5oud, puis nefs l7aja.",e="Le serveur attend, le stylo en l’air. Ton amie a commandé quelque chose qui sent très bon. Montre-la du menton : « Je vais prendre la même chose. »",r=["ghadi na5oud nefs_l7aja. || Je vais| prendre| la même chose.","ghana5oud nefs_l7aja. || Je vais prendre| la même chose.","7tta_ana ghadi na5oud nefs_l7aja. || Moi aussi,| je vais| prendre| la même chose."])
E(3,'saisie',W,'d7ka','vocabulaire',"3endha, De7ka, puis zwina.",e="À la table du fond, quelqu’un rit, et toute la salle sourit sans savoir pourquoi. Glisse à ton voisin : « Elle a un joli rire. »",r=["3endha De7ka zwina. || Elle a|2 un joli|1 rire.","DDe7ka dyalha zwina. ||0,1 Son rire|2 est joli.","3endha wa7ed DDe7ka zwina. || Elle a|1,2 un rire|3 joli."])
E(3,'replique',Q,'la5rin','vocabulaire',"Demander où sont passés les amis.",x="Le minibus va partir. À bord : toi, le chauffeur, et sept sacs sans propriétaire.",c=[("w la5rin, fin mchaw? || Et| les autres,| où| sont-ils allés ?",True,"Oui. Ils sont chez le marchand de tapis. Il faut un deuxième minibus."),("3endha De7ka zwina. || Elle a|2 un joli|1 rire.",False,"Le chauffeur regarde les sacs. Aucun ne rit."),("ghadi na5oud nefs_l7aja. || Je vais| prendre| la même chose.",False,"Le chauffeur n’a rien commandé. Il démarre.")])
E(3,'saisie',R,'n:rebondir','negation',"7tta ana, puis ma fhemtch.",e="Le film est fini, la lumière revient. Ton ami murmure : « ma fhemt walou. » Rassure-le : « Moi non plus, je n’ai pas compris. »",r=["7tta_ana ma_fhemtch. || Moi non plus,| je n’ai pas compris.","7tta_ana ma_fhemt walou. || Moi non plus,|1,2 je n’ai rien compris."])
u.lecon(3,"Moi aussi, j’ai entendu…","rapporter ce qu’on a entendu et rebondir.",(8,12),['sme3t-belli nefs-l7aja','la5rin d7ka'],"Quelles phrases rapportent, laquelle approuve ?",'rebondir-p-3 rebondir-p-1 rebondir-p-7',
 ("« sme3t belli » annonce :",["un ordre","une excuse","une nouvelle entendue ailleurs"],2,"Tu rapportes ce que l’on dit."),'rebondir',"Lancer une rumeur sans danger, sur un chameau.")
# 4
E(4,'qcm',C,'be3diyatna','vocabulaire',"m3a be3Diyatna : rien que nous.",p="n9edrou nkounou m3a be3Diyatna. || Nous pouvons| être|2,3 entre nous.",c=["Nous pouvons être entre nous.","Nous pouvons partir après.","Nous pouvons être avec les autres."],b=0)
E(4,'trou',"Compléter : bande",'jma3a','vocabulaire',"Cinq caractères impossibles, et pourtant, chaque vendredi, personne ne manque.",p="7na jma3a zwina. || Nous sommes|2 une belle|1 bande.",s=1,d=['De7ka','sou2al'])
E(4,'transformation',"Même phrase, avec « nous »",'l7e9','accord',"« Je rejoins » devient « nous rejoignons » : -ou à la fin, et le « e » change de place.",p="ghadi nl7e9 3likoum. ||0 Je vais|1,2 vous rejoindre.",r=["ghadi nle79ou 3likoum. ||0 Nous allons|1,2 vous rejoindre."])
E(4,'ordre',O,'l7e9','ordre',"Allez-y, je vais, rejoindre, vous.",p="sirou, ghadi nl7e9 3likoum. || Allez-y,|1 je vais|2,3 vous rejoindre.",o=[[1,2,3,0]])
E(4,'association',A,'jma3a be3diyatna f7ali-f7alek nefs-l7aja la5rin','vocabulaire',"Le vocabulaire de ceux qui restent les derniers.",a=[('jma3a','bande'),('be3diyatna','les uns les autres'),('f7ali-f7alek','pareil que toi'),('nefs-l7aja','la même chose'),('la5rin','les autres')])
E(4,'trou',"Compléter : c’est pareil que toi",'f7ali-f7alek','vocabulaire',"Lui n’a pas dormi. Toi non plus. Le même moustique, sans doute.",p="ma_3endekch lwe9t? f7ali_f7alek. || Tu n’as pas| le temps ?| Moi, c’est pareil que toi.",s=2,d=['sir_f7alek','ntouma_bjouj'])
E(4,'trou',"Compléter : vont rejoindre",'l7e9','accord',"« Ils » : y- devant, -ou à la fin.",p="S7abi ghadi yle79ou 3liya. || Mes amis|1 vont|2,3 me rejoindre.",s=2,d=['yl7e9','nl7e9'])
E(4,'saisie',W,'l7e9','vocabulaire',"sirou, ghadi nl7e9, puis 3likoum.",e="Tes amis trépignent dans l’entrée. Il te manque une chaussure, une seule. Libère-les : « Allez-y, je vais vous rejoindre. »",r=["sirou, ghadi nl7e9 3likoum. || Allez-y,|1 je vais|2,3 vous rejoindre.","sirou, ghanl7e9 3likoum. || Allez-y,|1,2 je vais vous rejoindre."])
E(4,'saisie',W,'jma3a','accord',"7na, jma3a, puis zwina.",e="Photo de groupe : un œil fermé, deux langues tirées, un chien flou. Regarde-la, et conclus : « Nous sommes une belle bande. »",r=["7na jma3a zwina. || Nous sommes|2 une belle|1 bande.","7na wa7ed jjma3a zwina. || Nous sommes|1,2 une bande|3 belle."])
E(4,'replique',Q,'f7ali-f7alek','vocabulaire',"Montrer que l’on est dans le même cas.",x="Devant la pharmacie, un homme soupire : il a oublié ses lunettes et ne lit pas l’ordonnance. Tu plisses les yeux sur la tienne.",c=[("sir_f7alek! || Va-t’en !",False,"Il s’en va, vexé, et entre chez le coiffeur."),("f7ali_f7alek! || Moi, c’est pareil que toi !",True,"Oui. À vous deux, vous déchiffrez un mot. C’était « matin »."),("7na jma3a zwina. || Nous sommes|2 une belle|1 bande.",False,"Une bande de deux, alors. Il te prête quand même son bras.")])
E(4,'saisie',R,'n:parler-a-plusieurs','accord',"iyeh, kansme3ouk, puis mezyan.",e="Visite guidée, sous le vent. La guide crie : « wach katsme3ouni kamlin? » Réponds pour le groupe : « Oui, nous t’entendons bien. »",r=["iyeh, kansme3ouk mezyan. || Oui,| nous t’entendons| bien.","ayeh, kansme3ouk mezyan. || Oui,| nous t’entendons| bien."])
u.lecon(4,"Entre nous","parler à un groupe, et de ce qui nous unit.",(13,16),['jma3a be3diyatna','f7ali-f7alek','l7e9'],"Quel verbe finit en -ou, et pourquoi ?",'parler-a-plusieurs-p-1 parler-a-plusieurs-p-4 parler-a-plusieurs-p-8',
 ("À un seul monsieur, très respecté, tu dis :",["nta","ntouma","7na"],0,"ntouma compte les têtes, pas les titres."),'parler-a-plusieurs',"Réunir une bande, et la garder jusqu’au thé.")
# 5
E(5,'qcm',C,'goul-liya','vocabulaire',"mnin : d’où.",p="goul_liya, mnin sme3ti hadchi? || Dis-moi,| d’où| as-tu entendu| ça ?",c=["Dis-moi, d’où viens-tu ?","Dis-moi ce que tu veux entendre.","Dis-moi, d’où tiens-tu ça ?"],b=2)
E(5,'trou',"Compléter : tous",'kamlin','vocabulaire',"Le grand-père, le bébé, la voisine et son fauteuil. Personne ne reste à la maison.",p="ghadi nkounou temma kamlin. ||0,1 Nous serons| là-bas| tous.",s=3,d=['la5rin','ntouma'])
E(5,'trou',"Compléter : dites-moi",'goul-liya','accord',"À plusieurs : -ou.",p="goulou_liya chnou bghitou. || Dites-moi| ce que| vous voulez.",s=0,d=['goul_liya','gouli_liya'])
E(5,'ordre',O,'n:rebondir','ordre',"Et, toi, qu’en, penses-tu.",p="w nta, chnou ban lik? || Et| toi,|2,3,4 qu’en penses-tu ?",o=[])
E(5,'association',A,'goul-liya kamlin be3diyatna koul-wa7ed-f-noubtou n9der-nzid','vocabulaire',"La dernière tournée de thé.",a=[('goul-liya','dis-moi'),('kamlin','tous'),('be3diyatna','les uns les autres'),('koul-wa7ed-f-noubtou','chacun son tour'),('n9der-nzid','je peux ajouter quelque chose')])
E(5,'trou',"Compléter : à toi (ton tour)",'n:rebondir','accord',"« Ton » : -ek à la fin.",p="noubtek, a sara. 7na kansme3ou. || À toi,|1,2 Sara.|3 Nous,|4 nous écoutons.",s=0,d=['noubti','noubthoum'])
E(5,'transformation',"Même phrase, à une femme",'goul-liya','accord',"À une femme : gouli. Et le verbe au passé ne change pas.",p="goul_liya, mnin sme3ti hadchi? || Dis-moi,| d’où| as-tu entendu| ça ?",r=["gouli_liya, mnin sme3ti hadchi? || Dis-moi,| d’où| as-tu entendu| ça ?"])
E(5,'saisie',W,'goul-liya','vocabulaire',"goul liya, chnou, ban, puis lik.",e="Ta nouvelle coupe de cheveux fait débat, surtout dans le miroir. Affronte un ami : « Dis-moi, qu’en penses-tu ? »",r=["goul_liya, chnou ban lik? || Dis-moi,|1,2,3 qu’en penses-tu ?","gouli_liya, chnou ban lik? || Dis-moi,|1,2,3 qu’en penses-tu ?","goul_liya, ach ban lik? || Dis-moi,|1,2,3 qu’en penses-tu ?","gouli_liya, ach ban lik? || Dis-moi,|1,2,3 qu’en penses-tu ?"])
E(5,'saisie',W,'n:prendre-la-parole','vocabulaire',"5ellini, nkemmel, puis 3afak.",e="Tu arrives au meilleur moment de ton histoire. Ton oncle aussi, mais de la sienne. Pose la main sur son bras : « Laisse-moi finir, s’il te plaît. »",r=["5ellini nkemmel, 3afak. || Laisse-moi| finir,| s’il te plaît.","3afak, 5ellini nkemmel. || S’il te plaît,| laisse-moi| finir."])
E(5,'replique',Q,'kamlin','vocabulaire',"Dire que tout le monde sera là.",x="Ta mère compte les assiettes pour dimanche. Elle en est à quatre, avec espoir.",c=[("goul_liya, mnin sme3ti hadchi? || Dis-moi,| d’où| as-tu entendu| ça ?",False,"C’est toi qui as lancé l’invitation. Elle te tend un torchon."),("5ellini nkemmel, 3afak. || Laisse-moi| finir,| s’il te plaît.",False,"Finir quoi ? Les assiettes ? Volontiers, dit-elle."),("ghadi nkounou temma kamlin! ||0,1 Nous serons| là-bas| tous !",True,"Oui. Elle recompte : dix-neuf. Elle sort aussi les bols.")])
E(5,'saisie',R,'n:rebondir','vocabulaire',"7tta ana, sme3t, puis nefs l7aja.",e="Ta voisine chuchote que le café du coin va fermer. Toi, tu le tiens du coiffeur. Réponds : « Moi aussi, j’ai entendu la même chose. »",r=["7tta_ana sme3t nefs_l7aja. || Moi aussi,| j’ai entendu| la même chose.","7tta_ana sme3t hadchi. || Moi aussi,| j’ai entendu| ça."])
u.lecon(5,"C’est mon tour !","donner la parole, la prendre, et finir ma phrase.",(17,20),['goul-liya kamlin'],"Qui donne la parole, qui la prend ?",'rebondir-p-4 rebondir-p-5 rebondir-p-9',
 ("Pour donner la parole à un ami, tu dis :",["noubti","noubtek","noubthoum"],1,"-ek : ton tour."),'rebondir',"Finir une phrase entière, un soir de fête.",True)
ec=u.ec
for r,t in [
(619,"kandirou hadchi, daba nttaSel b S7abi la5rin. || Nous faisons| ça,| maintenant|3,4 je contacte|6 mes autres|5 amis."),
(9479,"7tta_ana. || Moi aussi."),
(1282,"ghana5oud nefs_l7aja. || Je vais prendre| la même chose."),
(3804,"nefs_l7aja. || La même chose."),
(1038,"hani_kansme3. || Je t’écoute."),
(1037,"sme3ni. || Écoute-moi."),
(7968,"sme3ni mezyan. || Écoute-moi| bien."),
(5460,"wa5a, goul_liya chnou jabek hna. || D’accord,| dis-moi| ce qui| t’amène| ici."),
(9815,"wach n9der ghir nzid chi_7aja? || Est-ce que| je peux|2 juste|3 ajouter|4 quelque chose ?"),
(4559,"sme3t_belli l5oubz machi mezyan lihoum. || On m’a dit que| le pain|2,3 n’est pas bon| pour eux."),
(8872,"sme3t_belli 3endek m3a TTyab. || On m’a dit que|1 tu es doué|2 pour|3 la cuisine."),
(2599,"ma_t9elle9ch, ana mt2ekked belli ghadi nkounou temma kamlin, sa7bek temma. || Ne t’inquiète pas,| je suis| sûr| que|4,5 nous serons| là-bas| tous,| ton ami| est là-bas."),
(2387,"3lach kathDerou ntouma_bjouj? || Pourquoi| parlez-vous,| vous deux ?"),
(11848,"DDe7ka dyal dderri kanet histiriya. || Le rire| de| l’enfant| était| hystérique."),
(7805,"f7ali_f7alek. || Moi, c’est pareil que toi."),
(2745,"walakin n9edrou nkounou m3a be3Diyatna. || Mais| nous pouvons| être|3,4 entre nous."),
(10061,"noubti. || Mon tour."),
(10063,"noubtek. || Ton tour."),
(10070,"noubtkoum. || Votre tour."),
(10071,"noubthoum. || Leur tour."),
(5598,"sa7bi jay ghayl7e9 3liya. || Mon ami| arrive,|2,3 il va me rejoindre."),
(11501,"n9der nd5el? || Je peux| entrer ?"),
(2886,"walakin kanttafe9 m3ak. || Mais| je suis d’accord| avec toi."),
(4692,"wach kayn chi sou2al a5our? || Est-ce qu’| il y a|2,4 une autre|3 question ?"),
(8622,"sme7_liya 9aTe3tek. || Excuse-moi,| je t’ai interrompu."),
(6271,"ma_fhemtch had ssou2al mezyan. ||0 Je n’ai pas|3 bien|0 compris|1 cette|2 question."),
(2721,"wach ma_3endekch mouchkila ila dwina chwiya 9bel ma n9el3ou? || Est-ce que|1 tu n’as pas| de problème| si| nous parlons| un peu|6,7 avant que| nous décollions ?"),
]: ec(r,t)

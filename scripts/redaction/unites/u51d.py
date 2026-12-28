from u51c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:rire-de','vocabulaire',"D7ek 3la : se moquer de. D7ek m3a : rire avec.",p="wach katD7ek 3liya? || Est-ce que| tu te moques|2 de moi ?",c=["Est-ce que tu ris avec moi ?","Est-ce que tu te moques de moi ?","Est-ce que je te fais rire ?"],b=1)
E(1,'trou',"Compléter : une blague",'noukta','vocabulaire',"noukta : une blague. Au pluriel : noukat.",p="goul liya chi noukta. || Dis|1 -moi|2,3 une blague.",s=3,d=['TTenz','j7a'])
E(1,'transformation',"Rassurer : dire que l’on rit avec lui, pas de lui",'n:rire-de','vocabulaire',"Avec toi : m3ak. De toi : 3lik.",p="kanD7ek 3lik. || Je me moque|1 de toi.",r=["kanD7ek m3ak. || Je ris| avec toi.","ghir kanD7ek m3ak. ||1 Je plaisante |0juste|2 avec toi.","kanD7ek m3ak, machi 3lik. || Je ris| avec toi,| pas|3 de toi."])
E(1,'ordre',O,'j7a','ordre',"Le moment, le personnage, l’action, le lieu.",p="wa7ed nnhar, j7a mcha l ssou9. || Un| jour,| Joha| est allé| au| marché.",o=[[2,3,4,5,0,1],[0,1,3,2,4,5]])
E(1,'association',"Relier chaque mot à son sens",'noukta de7k j7a tenz s9ram','vocabulaire',"DDe7k est le rire ; TTenz, la moquerie.",a=[('noukta','blague'),('de7k','rire (nom)'),('j7a','Joha (héros de blagues)'),('tenz','moquerie'),('s9ram','radin, avare')])
E(1,'trou',"Compléter : radin",'s9ram','vocabulaire',"s9ram : il ne veut rien dépenser.",p="3emmi s9ram: ma_kay5elleS walou. || Mon oncle| est radin :|2 il ne paie |3rien.",s=1,d=['noukta','j7a'])
E(1,'conjugaison',"Conjuguer « rire » au passé, avec « tu »",'d7ek/passe','personne',"« Tu » au passé : -ti.",v=('d7ek','passe','2sm','affirmatif'),p="3lach D7ekti? || Pourquoi| as-tu ri ?")
E(1,'saisie',W,'n:rire-de','negation',"ma tD7ekch, puis 3liya.",e="Un ami rit de ton accent : demande-lui de ne pas se moquer de toi. (te moquer : tD7ek)",r=["ma_tD7ekch 3liya. || Ne te moque pas|1 de moi.","3afak, ma_tD7ekch 3liya. || S’il te plaît,| ne te moque pas|2 de moi.","ma_tD7ekch 3liya, 3afak. || Ne te moque pas|1 de moi,| s’il te plaît.","ma_tb9ach tD7ek 3liya. || Arrête|1 de te moquer|2 de moi.","ma_tD7ekch 3la llehja dyali. || Ne te moque pas| de|3 mon |2accent."])
E(1,'saisie',W,'noukta','vocabulaire',"goul liya, puis chi noukta.",e="Demande à ton ami de te raconter une blague. (raconte, dis : goul)",r=["goul liya chi noukta. || Dis|1 -moi|2,3 une blague.","goul liya chi noukta, 3afak. || Dis|1 -moi|2,3 une blague,| s’il te plaît.","3awed_liya chi noukta. || Raconte-moi|1,2 une blague.","goul lina chi noukta. || Dis|1 -nous|2,3 une blague.","3afak, goul liya chi noukta. || S’il te plaît,| dis|2 -moi|3,4 une blague.","goul liya wa7ed nnoukta. || Dis|1 -moi|2,3 une blague."])
E(1,'replique',Q,'tenz n:rire-de','vocabulaire',"Dire franchement que la moquerie te gêne.",x="Un collègue imite ta façon de parler, et cela te blesse.",c=[("9teltini b DDe7k! || Tu m’as fait mourir| de| rire !",False,"Cela l’encourage à continuer."),("3emmi s9ram. || Mon oncle| est radin.",False,"Cela n’a rien à voir."),("Safi, ma_kant7emmelch TTenz. || Ça suffit,| je ne supporte pas| la moquerie.",True,"Oui : c’est clair, sans insulte.")])
E(1,'saisie',R,'d7ek/present','vocabulaire',"la, puis ghir kanD7ek m3ak.",e="Ton amie te demande : « wach katD7ek 3liya? » Réponds : « Non, je plaisante juste avec toi. » (juste : ghir)",r=["la, ghir kanD7ek m3ak. || Non,|2 je plaisante |1juste|3 avec toi.","ghir kanD7ek m3ak. ||1 Je plaisante |0juste|2 avec toi.","la, kanD7ek m3ak. || Non,| je plaisante| avec toi.","la, ghir kanD7ek m3ak, machi 3lik. || Non,|2 je ris |1juste|3 avec toi,| pas|5 de toi.","la, ghir kanD7ek. || Non,|2 je plaisante |1juste."])
u.lecon(1,"À toi, Adam !","demander une blague et dire que l’on plaisante.",(0,3),['noukta de7k d7ek','j7a s9ram tenz'],"Repère le petit mot qui change tout : m3a, « rire avec », ou 3la, « se moquer de ».",'rire-de-p-1 rire-de-p-2 rire-de-p-7',
 ("« Ne te moque pas de moi » se dit :",["ma tD7ekch m3aya","ma tD7ekch 3liya","ma tDe77ekch 3liya"],1,"Se moquer de : D7ek 3la."),'rire-de',"Accepter de raconter une blague.")
# 2
E(2,'qcm',C,'n:raconter-blague','personne',"galt lih : c’est elle qui parle, à lui.",p="galt lih mratou: « ma_3reftch! » ||0,1 Sa |2femme |0,1lui a dit :| « Je ne sais pas ! »",c=["Il a dit à sa femme : « Je ne sais pas ! »","Sa femme lui a demandé : « Tu sais ? »","Sa femme lui a dit : « Je ne sais pas ! »"],b=2)
E(2,'trou',"Compléter : intelligent",'dki','vocabulaire',"dki : intelligent. mkelle5 : bête.",p="Sa7bou dki bezzaf. || Son ami| est|2 très |1intelligent.",s=1,d=['mkelle5','niya'])
E(2,'transformation',"Même phrase, mais il parle à une femme",'n:raconter-blague','personne',"À elle : liha.",p="gal lih: « 3Tini yeddek! » ||0,1 Il lui a dit :| « Donne-moi| ta main ! »",r=["gal liha: « 3Tini yeddek! » ||0,1 Il lui a dit :| « Donne-moi| ta main ! »"])
E(2,'ordre',O,'n:raconter-blague','ordre',"« wa7ed » se répète : une fois pour le jour, une fois pour l’homme.",p="wa7ed nnhar, wa7ed rrajel mcha 3end TTbib. || Un| jour,|2,3 un homme| est allé| chez| le médecin.",o=[[2,3,4,5,6,0,1],[0,1,4,2,3,5,6]])
E(2,'association',"Relier chaque mot à son sens",'dki mkelle5 tamma3 9walbi niya','vocabulaire',"Le Tamma3 veut tout ; le niya croit tout.",a=[('dki','intelligent'),('mkelle5','bête, idiot (vexant)'),('tamma3','avide, trop gourmand (d’argent)'),('9walbi','roublard, qui joue des tours'),('niya','naïf, de bonne foi')])
E(2,'trou',"Compléter : ton cerveau",'dmagh','vocabulaire',"dmaghek : ton cerveau.",p="5eddem{fais_travailler} dmaghek chwiya! || Fais travailler| ton cerveau| un peu !",s=1,d=['yeddek','noukta'])
E(2,'conjugaison',"Conjuguer « rire » au présent, avec « nous »",'d7ek/present','personne',"« Nous » au présent : kan-…-ou.",v=('d7ek','present','1p','affirmatif'),p="7na dima kanDe7kou f l9ism. || Nous|2 rions |1toujours|3 en| classe.")
E(2,'saisie',W,'n:raconter-blague','vocabulaire',"wa7ed nnhar, puis wa7ed rrajel, puis le verbe au passé.",e="Commence une blague : « Un jour, un homme est allé au marché. » (l’homme : rrajel)",r=["wa7ed nnhar, wa7ed rrajel mcha l ssou9. || Un| jour,|2,3 un homme| est allé| au| marché.","wa7ed rrajel mcha l ssou9 wa7ed nnhar. ||0,1 Un homme| est allé| au| marché| un| jour.","wa7ed nnhar, mcha wa7ed rrajel l ssou9. || Un| jour,|3,4 un homme |2est allé|5 au| marché."])
E(2,'saisie',W,'9walbi','vocabulaire',"ma tti9ch fih, puis la raison.",e="Préviens ton ami au sujet d’un vendeur : « Ne lui fais pas confiance, il est roublard. » (ne lui fais pas confiance : ma tti9ch fih)",r=["ma_tti9ch fih, houwa 9walbi. || Ne lui fais pas confiance|1 ,| il| est roublard.","ma_tti9ch fih, rah 9walbi. || Ne lui fais pas confiance|1 ,|2 il est| roublard.","ma_tti9ch fih, rah houwa 9walbi. || Ne lui fais pas confiance|1 ,|2,3 il est| roublard.","ma_tti9ch fih, 9walbi. || Ne lui fais pas confiance|1 ,| il est roublard.","ma_tti9ch fih, 7it 9walbi. || Ne lui fais pas confiance|1 ,| parce qu’|3 il est roublard."])
E(2,'replique',Q,'niya','vocabulaire',"Prévenir sans se moquer.",x="Ton ami veut payer deux mille dirhams pour une lampe à cent dirhams : « moul l7anout gal liya hada taman mezyan! »",c=[("ma_tkounch niya! ne99eS men ttaman. || Ne sois pas| naïf !| Fais baisser| le|3 prix.",True,"Oui : tu le préviens, et tu lui dis quoi faire."),("nta mkelle5! || Tu| es idiot !",False,"C’est une insulte, même entre amis."),("j7a mcha l ssou9. || Joha| est allé| au| marché.",False,"Ce n’est pas le moment.")])
E(2,'saisie',R,'s9ram','vocabulaire',"7it, « parce que », puis s9ram.",e="On te demande : « 3lach ma 3Tahch yeddou? » Réponds : « Parce qu’il est radin. »",r=["7it s9ram. || Parce qu’|1 il est radin.","7it houwa s9ram. || Parce qu’| il| est radin.","houwa s9ram. || Il| est radin.","ma_3Tahch yeddou 7it s9ram. || Il ne lui a pas donné| sa main| parce qu’|3 il est radin.","7itach s9ram. || Parce qu’|1 il est radin."])
u.lecon(2,"Le radin dans le puits","commencer une blague et faire parler les personnages.",(4,9),['dki mkelle5 tamma3 9walbi','niya dmagh'],"Repère qui parle et à qui : gal ou galt, lih ou liha.",'raconter-blague-p-3 raconter-blague-p-4 raconter-blague-p-5',
 ("« Elle lui a dit », à un homme, se dit :",["galt lih","gal liha","galt liha"],0,"galt : c’est elle qui parle. lih : à lui."),'raconter-blague',"Raconter une histoire entre amis.")
# 3
E(3,'qcm',C,'n:mourir-de-rire','vocabulaire',"mett b DDe7k : on exagère pour dire « j’ai beaucoup ri ».",p="mett b DDe7k! || Je suis mort| de| rire !",c=["Je suis mort de rire !","Je ne ris jamais !","Tu vas rire !"],b=0)
E(3,'trou',"Compléter : le conteur",'7lay9i','vocabulaire',"l7lay9i : l’artiste au centre de la halqa.",p="l7lay9i kay7ki 9iSSa 9dima. || Le conteur| raconte| une |3vieille |2histoire.",s=0,d=['lfraja','DDe7k'])
E(3,'transformation',"Même phrase, avec « nous »",'n:mourir-de-rire','personne',"« Nous » : metna.",p="mett b DDe7k. || Je suis mort| de| rire.",r=["metna b DDe7k. || Nous sommes morts| de| rire.","7na metna b DDe7k. || Nous|1 sommes morts| de| rire."])
E(3,'ordre',O,'demmou-5fif','ordre',"La personne, ce qu’elle est, puis ce qu’en pensent les autres.",p="karim demmou_5fif, koulchi kay7ebbou. || Karim| est drôle et sympathique,| tout le monde| l’aime.",o=[[2,3,0,1]])
E(3,'conjugaison',"Conjuguer « pleurer » au présent, avec « tu »",'bka/present','personne',"« Tu » au présent : kat-.",v=('bka','present','2sm','affirmatif'),p="3lach katbki? || Pourquoi| pleures-tu ?")
E(3,'association',"Relier chaque mot à son sens",'fennan demmou-5fif bel-m39oul 7lay9i mouharrij','vocabulaire',"demmou 5fif : « son sang est léger ».",a=[('fennan','artiste'),('demmou-5fif','il est drôle et sympathique'),('bel-m39oul','sérieusement'),('7lay9i','conteur de rue (dans une halqa)'),('mouharrij','clown')])
E(3,'trou',"Compléter : le clown",'mouharrij','vocabulaire',"lmouharrij : il fait rire les enfants.",p="lmouharrij kayDe77ek ddrari. || Le clown| fait rire| les enfants.",s=0,d=['lfraja','nnoukta'])
E(3,'saisie',W,'n:mourir-de-rire','temps',"D7ekt, puis 7tta et le passé : bkit.",e="Raconte ta soirée : « J’ai ri jusqu’à en pleurer. » (j’ai pleuré : bkit)",r=["D7ekt 7tta bkit. || J’ai ri| jusqu’à| en pleurer.","ana D7ekt 7tta bkit. || Moi,| j’ai ri| jusqu’à| en pleurer.","bkit b DDe7k. || J’ai pleuré| de| rire.","D7ekt bezzaf 7tta bkit. || J’ai|1 beaucoup |0ri| jusqu’à| en pleurer."])
E(3,'saisie',W,'fraja','vocabulaire',"fraja kbira : un grand spectacle.",e="Tu regardes une halqa à Jemaa el-Fna. Dis : « La halqa, c’est un grand spectacle ! » (la halqa : l7el9a)",r=["l7el9a fraja kbira! || La halqa,| c’est un |2grand |1spectacle !","had l7el9a fraja kbira! ||0,1 Cette halqa,| c’est un |3grand |2spectacle !","l7el9a, hadi fraja kbira! || La halqa,| c’est|2 un |3grand |2spectacle !","fraja kbira, had l7el9a! ||0 Un |1grand |0spectacle,| cette| halqa !"])
E(3,'replique',Q,'fennan','vocabulaire',"Féliciter un artiste.",x="Après le spectacle, le comique de la halqa passe près de toi avec son chapeau.",c=[("ma_tbkich! || Ne pleure pas !",False,"Il ne pleure pas."),("tbarkellah 3lik! nta fennan. || Bravo| à toi !| Tu| es un artiste.",True,"Oui : un compliment, et une pièce dans le chapeau."),("wach nta s9ram? || Est-ce que| tu| es radin ?",False,"C’est toi qui dois donner une pièce !")])
E(3,'saisie',R,'bel-m39oul','vocabulaire',"iyeh, puis bel m39oul.",e="On te demande : « bSSe7 3ejbatek nnoukta? » Réponds : « Oui, sérieusement, elle est géniale ! » (géniale : wa3ra)",r=["iyeh, bel_m39oul, wa3ra! || Oui,| sérieusement,| elle est géniale !","iyeh, bel_m39oul, hiya wa3ra! || Oui,| sérieusement,| elle| est géniale !","iyeh, wa3ra bel_m39oul! || Oui,| elle est géniale,| sérieusement !","bel_m39oul, wa3ra! || Sérieusement,| elle est géniale !","iyeh, bel_m39oul, 3ejbatni! || Oui,| sérieusement,| elle m’a plu !"])
u.lecon(3,"Mort de rire","réagir à une blague réussie.",(10,12),['bka fennan demmou-5fif bel-m39oul','7lay9i fraja mouharrij'],"Repère jusqu’où va le rire : qui meurt de rire, qui en pleure, qui en a mal au ventre.",'mourir-de-rire-p-1 mourir-de-rire-p-3 mourir-de-rire-p-5',
 ("« Nous étions morts de rire » se dit :",["mett b DDe7k","metna men DDe7k","metna b DDe7k"],2,"« Nous » : metna, puis b DDe7k."),'mourir-de-rire',"Réagir à une histoire drôle.")
# 4
E(4,'qcm',C,'l3iba','vocabulaire',"l3iba : un tour que l’on joue à quelqu’un.",p="3refti dik ll3iba? || Tu connais| ce| tour ?",c=["Tu connais ce joueur ?","Tu connais ce tour ?","Tu as perdu ce jeu ?"],b=1)
E(4,'trou',"Compléter : un perroquet",'babbagha2','vocabulaire',"babbagha2 : l’oiseau qui répète.",p="jari 3endou babbagha2 kayhDer. || Mon voisin| a| un perroquet| qui parle.",s=2,d=['9erd','fennan'])
E(4,'transformation',"Même phrase, mais c’est Salma qui raconte",'n:raconter-blague','personne',"« Elle a dit » : galt.",p="karim gal lina noukta 9dima. || Karim|1,2 nous a dit| une |4vieille |3blague.",r=["salma galt lina noukta 9dima. || Salma|1,2 nous a dit| une |4vieille |3blague.","galt lina noukta 9dima. ||0,1 Elle nous a dit| une |3vieille |2blague.","hiya galt lina noukta 9dima. || Elle|1,2 nous a dit| une |4vieille |3blague."])
E(4,'ordre',O,'mstaghreb','ordre',"La question, le pronom, puis l’adjectif.",p="3lach nta mstaghreb? || Pourquoi| es-tu|2 étonné ?",o=[[1,0,2],[0,2,1],[1,2,0]])
E(4,'conjugaison',"Conjuguer « pleurer » au passé, avec « elle »",'bka/passe','accord',"« Elle » au passé : bkat.",v=('bka','passe','3sf','affirmatif'),p="salma bkat b DDe7k. || Salma| a pleuré| de| rire.")
E(4,'association',"Relier chaque mot à son sens",'mstaghreb 7me9 kan9elled 9erd l3iba','vocabulaire',"kan9elled : je fais comme lui, avec la voix ou les gestes.",a=[('mstaghreb','étonné'),('7me9','fou'),('kan9elled','j’imite'),('9erd','singe'),('l3iba','tour, petit jeu (pour tromper ou amuser)')])
E(4,'trou',"Compléter : folle",'7me9','accord',"Au féminin : 7em9a.",p="wach nti 7em9a? || Est-ce que| tu| es folle ?",s=2,d=['7me9','mstaghreb'])
E(4,'saisie',W,'n:raconter-blague','vocabulaire',"3awed liya nnoukta, puis la raison.",e="Tu as perdu le fil : « Raconte-moi encore la blague, je n’ai pas compris. » (répète-moi : 3awed liya)",r=["3awed_liya nnoukta, ma_fhemtch. || Raconte-moi encore| la blague,| je n’ai pas compris.","3awed_liya nnoukta 3afak, ma_fhemtch. || Raconte-moi encore| la blague,| s’il te plaît,| je n’ai pas compris.","ma_fhemtch, 3awed_liya nnoukta. || Je n’ai pas compris,| raconte-moi encore| la blague.","3awed_liya had nnoukta, ma_fhemtch. || Raconte-moi encore| cette| blague,| je n’ai pas compris.","3awed_liya nnoukta, ma_fhemthach. || Raconte-moi encore| la blague,| je ne l’ai pas comprise."])
E(4,'saisie',W,'kan9elled','personne',"« Elle » au présent : kat9elled.",e="Dis que Nadia imite sa grand-mère. (sa grand-mère : jeddatha)",r=["nadia kat9elled jeddatha. || Nadia| imite| sa grand-mère.","kat9elled nadia jeddatha. ||1 Nadia |0imite| sa grand-mère.","nadia kat9elled jedda dyalha. || Nadia| imite|3 sa |2grand-mère."])
E(4,'replique',Q,'n:raconter-blague','vocabulaire',"Dire que l’on n’a pas compris n’a rien de honteux.",x="Tout le monde rit, sauf toi. Karim te regarde : « fhemtiha? »",c=[("la, ma_fhemthach. chre7 liya, 3afak. || Non,| je ne l’ai pas comprise.| Explique|3 -moi,| s’il te plaît.",True,"Oui : une blague expliquée apprend beaucoup de mots."),("chefna 9erd. || Nous avons vu| un singe.",False,"Cela ne répond pas."),("nta 7me9! || Tu| es fou !",False,"Il voulait seulement t’aider.")])
E(4,'saisie',R,'n:raconter-blague','personne',"gal lih, puis ses mots.",e="On te demande : « TTbib, chnou gal lih? » Réponds : « Il lui a dit : « Au suivant ! » » (au suivant : lli men be3d)",r=["gal lih: « lli_men_be3d! » ||0,1 Il lui a dit :| « Au suivant ! »","TTbib gal lih: « lli_men_be3d! » || Le médecin|1,2 lui a dit :| « Au suivant ! »","gal: « lli_men_be3d! » || Il a dit :| « Au suivant ! »"])
u.lecon(4,"Au suivant !","suivre une blague et demander une explication.",(13,16),['mstaghreb 7me9 kan9elled','9erd babbagha2 l3iba'],"Repère ce que l’on dit avant une blague, et ce que l’on demande après.",'raconter-blague-p-1 raconter-blague-p-10 raconter-blague-p-11',
 ("« Un jour, un homme… » se dit :",["wa7ed nhar, wa7ed rajel…","wa7ed nnhar, wa7ed rrajel…","nhar wa7ed, rajel wa7ed…"],1,"Après wa7ed, le nom garde son article."),'raconter-blague',"Demander l’explication d’une blague.")
# 5
E(5,'qcm',C,'9echchabtou-wes3a','vocabulaire',"Mot à mot : « sa tunique est large ».",p="goulha lih, 9echchabtou_was3a. || Dis-le|1 -lui,| il a le sens de l’humour.",c=["Dis-lui que sa chemise est trop large.","Ne lui dis rien, il est susceptible.","Dis-le-lui, il a le sens de l’humour."],b=2)
E(5,'trou',"Compléter : c’est évident",'bayn','accord',"bayna, au féminin : « c’est évident ».",p="daba fhemt! bayna! || Maintenant| j’ai compris !| C’est évident !",s=2,d=['sa5if','mstaghreb'])
E(5,'transformation',"Même phrase avec De77ek : « elle m’a fait rire »",'n:rire-de','vocabulaire',"De77ekatni : « elle m’a fait rire », sans préposition.",p="D7ekt 3la had nnoukta. || J’ai ri| de| cette| blague.",r=["had nnoukta De77ekatni. || Cette| blague| m’a fait rire.","De77ekatni had nnoukta. ||1,2 Cette blague |0m’a fait rire."])
E(5,'ordre',O,'sa5if','ordre',"D’abord le défaut, puis walakin et la surprise.",p="had lfilm sa5if, walakin De77ekni. || Ce| film| est idiot,| mais| il m’a fait rire.",o=[[4,0,1,3,2]])
E(5,'conjugaison',"Conjuguer « rire » au futur, avec « tu »",'d7ek/futur','personne',"« Tu » au futur : ghadi t-.",v=('d7ek','futur','2sm','affirmatif'),p="ghadi_tD7ek bezzaf m3a karim. || Tu vas| beaucoup |0rire |2avec| Karim.")
E(5,'association',"Relier chaque mot à son sens",'sa5if bayn btisama kaydir-b-rasou 7ajitek','vocabulaire',"7ajitek ma jitek ouvre une devinette.",a=[('sa5if','ridicule, idiot (une chose)'),('bayn','évident, visible'),('btisama','sourire (nom)'),('kaydir-b-rasou','il fait semblant d’être'),('7ajitek','devine ! (pour poser une devinette)')])
E(5,'trou',"Compléter : un sourire",'btisama','vocabulaire',"btisama : le sourire. DDe7k : le rire.",p="3endek btisama zwina. || Tu as| un |2beau |1sourire.",s=1,d=['noukta','fraja'])
E(5,'saisie',W,'kaydir-b-rasou','vocabulaire',"kaydir b rasou, puis na3es.",e="Ton fils ferme les yeux quand tu lui parles des devoirs. Dis : « Il fait semblant de dormir. » (endormi : na3es)",r=["kaydir_b_rasou na3es. || Il fait semblant| de dormir.","houwa kaydir_b_rasou na3es. || Il| fait semblant| de dormir.","weldi kaydir_b_rasou na3es. || Mon fils| fait semblant| de dormir.","dayer_b_rasou na3es. || Il fait semblant| de dormir."])
E(5,'saisie',W,'n:rire-de','vocabulaire',"De77ektini : « tu m’as fait rire ».",e="Remercie ton ami : « Tu m’as beaucoup fait rire ! »",r=["De77ektini bezzaf! || Tu m’as fait| beaucoup |0rire !","choukran, De77ektini bezzaf! || Merci,| tu m’as fait|2 beaucoup |1rire !","9teltini b DDe7k! || Tu m’as fait mourir| de| rire !","De77ektini bezzaf lyoum! || Tu m’as fait| beaucoup |0rire |2aujourd’hui !","bSSe7, De77ektini bezzaf! || Vraiment,| tu m’as fait|2 beaucoup |1rire !"])
E(5,'replique',Q,'7ajitek','vocabulaire',"Une devinette attend une réponse.",x="Un enfant te lance : « 7ajitek ma jitek! 3endha reb3a d rrejlin w ma katmchich. » (elle a quatre pieds et ne marche pas)",c=[("3endek btisama zwina. || Tu as| un |2beau |1sourire.",False,"Il attend une réponse à sa devinette."),("ma_bghitch nmchi. || Je ne veux pas| partir.",False,"Personne ne te demande de partir."),("bayna! hiya TTabla! || C’est évident !| C’est| la table !",True,"Oui : quatre pieds, et elle ne marche pas.")])
E(5,'saisie',R,'n:mourir-de-rire','vocabulaire',"mett b DDe7k, ou D7ekt 7tta bkit.",e="On te demande : « kifach dazet l7efla? » Réponds que tu étais mort de rire.",r=["mett b DDe7k! || J’étais mort| de| rire !","kanet wa3ra, mett b DDe7k! || Elle était| géniale,| j’étais mort| de| rire !","mezyan, mett b DDe7k! || Bien,| j’étais mort| de| rire !","mezyana, mett b DDe7k! || Bien,| j’étais mort| de| rire !","metna b DDe7k! || Nous étions morts| de| rire !","D7ekt 7tta bkit! || J’ai ri| jusqu’à| en pleurer !"])
u.lecon(5,"C’était évident !","parler de l’humour de quelqu’un et poser une devinette.",(16,19),['sa5if bayn 9echchabtou-wes3a','btisama kaydir-b-rasou 7ajitek'],"Repère ce qui fait rire quelqu’un : une personne, une blague, une imitation.",'rire-de-p-4 rire-de-p-5 rire-de-p-8',
 ("« Cette blague m’a fait rire » se dit :",["had nnoukta De77ekatni","had nnoukta D7ekt","had nnoukta De77ekat liya"],0,"De77ek prend directement la personne : -ni."),'rire-de',"Raconter une soirée entre amis.",True)
u.defs('''
menfou5a ; منفوخة ; adjectif ; - ; - ; gonflée
chchourTat ; الشورطات ; nom ; - ; ch.ال.a+chourT.شورط.r+at.ات.s ; les shorts
mzeyrin ; مزيّرين ; adjectif ; a1-11-mzeyyer ; mzeyr.مزيّر.r+in.ين.s ; serrés
kantsalek ; كنتسالك ; verbe ; - ; - ; tu me dois
derham ; درهم ; nom ; - ; - ; dirham
2aktar ; أكثر ; adverbe ; - ; - ; le plus
maw9if ; موقف ; nom ; - ; - ; situation
t7ettiti ; تحطّيتي ; verbe ; - ; t7ett.تحطّ.r+iti.يتي.s ; tu t’es trouvé
ban_liya ; بان ليا ; expression ; - ; - ; j’ai vu
Tirmous ; طيرموس ; nom ; - ; - ; thermos
sSella ; السلّة ; nom ; - ; s.ال.a+Sella.سلّة.r ; le panier
SSou3ouba ; الصعوبة ; nom ; - ; S.ال.a+Sou3ouba.صعوبة.r ; la difficulté
bila ; بلّي ; connecteur ; - ; - ; que
b_rasek ; براسك ; expression ; kaydir-b-rasou ; - ; semblant
l9aDiya ; القضية ; nom ; - ; l.ال.a+9aDiya.قضية.r ; l’affaire
l5el3a ; الخلعة ; nom ; - ; l.ال.a+5el3a.خلعة.r ; la peur
feTna ; فطنة ; nom ; - ; - ; Fetna
a7sen ; أحسن ; adjectif ; a1-15-a7sen ; - ; la meilleure
3endek ; عندك ; preposition ; a1-02-3endi ; 3end.عند.P+ek.ك.o ; tu as
nDe7kou ; نضحكو ; verbe ; d7ek ; n.ن.p+De7k.ضحك.r+ou.و.s ; rire, avec « nous »
walidiya ; والديا ; nom ; b1-49-walidin ; - ; mes parents
5ellana ; خلّانا ; verbe ; a1-14-5elli ; - ; il nous a laissés, fait
moD7ikin ; مضحكين ; adjectif ; a2-30-mod7ik ; - ; drôles
lwalid ; الواليد ; nom ; a1-02-lwalid ; - ; le père
ma_kaybtasemch ; ما كيبتاسمش ; verbe ; b1-43-kaybtasem ; - ; il ne sourit pas
ma_katD7ekch ; ما كتضحكش ; verbe ; d7ek ; - ; tu ne ris pas
kloun ; كلون ; nom ; mouharrij ; - ; clown
lkloun ; الكلون ; nom ; mouharrij ; l.ال.a+kloun.كلون.r ; le clown
9iSSa ; قصة ; nom ; a2-18-9issa ; - ; histoire
smiytou ; سميتو ; nom ; a1-01-smiya ; smiyt.سميت.r+ou.و.o ; son nom, il s’appelle
cheft ; شفت ; verbe ; a1-02-chaf ; chef.شف.r+t.ت.s ; j’ai vu
kenna ; كنّا ; verbe ; a1-02-kan ; - ; nous étions
ghadi_nmoutou ; غادي نموتو ; verbe ; b1-37-mat ; - ; nous allons mourir
katgoul ; كتڭول ; verbe ; b1-38-gal ; kat.كت.p+goul.ڭول.r ; tu dis
bekkitini ; بكّيتيني ; verbe ; b1-37-kanbki ; bekkiti.بكّيتي.r+ni.ني.o ; tu m’as fait pleurer
katD7ek ; كتضحك ; verbe ; d7ek ; kat.كت.p+D7ek.ضحك.r ; tu ris
kayDe7kou ; كيضحكو ; verbe ; d7ek ; kay.كي.p+De7k.ضحك.r+ou.و.s ; ils rient
t3awedha ; تعاودها ; verbe ; a1-14-3awed ; - ; la répéter, avec « tu »
ma_tb9ach ; ما تبقاش ; verbe ; b1-40-b9a ; - ; arrête de
3reftha ; عرفتها ; verbe ; a1-10-3ref ; 3reft.عرفت.r+ha.ها.o ; je la connais
kbira ; كبيرة ; adjectif ; a1-02-kbir ; kbir.كبير.r+a.ة.s ; grande
''')
ec=u.ec
for r,t in [
(779,"a7sen noukta. ||0 La meilleure |1blague."),
(3065,"la, rah{(insiste)#autre-} ghir noukta. || Non,|1 c’est|2 juste|3 une blague."),
(12380,"chnou a7sen noukta 3endek? || Quelle est| ta |1meilleure |2blague ?"),
(575,"hadchi kay9tel b DDe7k. || C’est| à mourir| de| rire."),
(4737,"kount ghir kanD7ek m3ak! ||0,2 Je plaisantais |1juste|3 avec toi !"),
(4963,"kount ghir kanD7ek. ||0,2 Je plaisantais |1juste."),
(9370,"ghir kanD7ek. ||1 Je plaisante |0juste."),
(8346,"kayD7ek. || Il rit."),
(8568,"wach kayD7ek? || Est-ce qu’|1 il plaisante ?"),
(8647,"twe77echt DDe7ka dyalek. ||2 Ton |1rire |0me manque."),
(9346,"bayna katD7ek m3aya? || C’est évident,| tu plaisantes| avec moi ?"),
(9592,"D7ek! || Souris ! Ris !"),
(9532,"had lkloun kayDe77ek. || Ce| clown| fait rire."),
(6182,"wach katDenn bila kanou kayDe7kou 3lik? || Est-ce que| tu penses| qu’|3,4 ils se moquaient|5 de toi ?"),
(6055,"kanDenn bila mouD7ik. || Je pense| que|2 c’est drôle."),
(5280,"hadchi sa5if, walakin 5ellana nDe7kou m3a walidiya. || C’est| ridicule,| mais|3,4 cela nous a fait rire| avec| mes parents."),
(1215,"nta dki bezzaf. || Tu| es|2 très |1intelligent."),
(7963,"houwa dki bezzaf. || Il| est|2 très |1intelligent."),
(7973,"koun dki. || Sois| intelligent."),
(9133,"nta dki. || Tu| es intelligent."),
(29,"wach nti 7em9a! || Est-ce que| tu| es folle !"),
(7484,"nta 7me9. || Tu| es fou."),
(7767,"ana 7me9. || Je| suis fou."),
(9134,"nta mkelle5. || Tu| es idiot."),
(8157,"dir b_rasek mkelle5. || Fais| semblant| d’être idiot."),
(7601,"cheft 9erd. || J’ai vu| un singe."),
(4304,"3endou babbagha2? || Il a| un perroquet ?"),
(3341,"wach kathDer bel_m39oul? || Est-ce que| tu parles| sérieusement ?"),
(6385,"hadchi sa5if. || C’est| ridicule."),
(8532,"l9aDiya bayna. || L’affaire| est évidente."),
(10800,"TTenz. || La moquerie."),
(7668,"ma_kaybtasemch l nnas. || Il ne sourit pas| aux| gens."),
(7761,"bekkitini. || Tu m’as fait pleurer."),
(8344,"kaybki. || Il pleure."),
(8916,"ma_tbkich. || Ne pleure pas."),
(8627,"ma_tb9ach tbki. || Arrête| de pleurer."),
(1546,"ghadi_nmoutou kamlin! || Nous allons| tous |0mourir !"),
(9317,"kanmout b l5el3a. || Je meurs| de| peur."),
(11335,"kanmout b lberd. || Je meurs| de| froid."),
(1590,"fhemt. || J’ai compris."),
(3761,"walakin 3awed_liya 3la nharek. || Mais| raconte-moi|2,3 ta journée."),
(8115,"houwa Tamma3. || Il| est avide."),
(4188,"m3a dmaghi SSghir, hadchi S3ib bezzaf. || Avec|1 ma tête| de rien du tout,| c’est|5 trop |4difficile."),
(4591,"kerchi menfou5a, nit a Sa7bi. || J’ai le ventre| gonflé,| vraiment,|3,4 mon ami."),
(8971,"had chchourTat mzeyrin 3liya bezzaf. || Ces| shorts|3 me |2serrent |4trop."),
(11425,"kantsalek alf derham. || Je te dois| mille| dirhams."),
(9158,"3ejbatni llehja dyalek. || J’aime bien|2 ton |1accent."),
(746,"wa iyeh, mezyan tdir chi 7aja men ghir lfraja f ttelfaza. ||1 Oui,| c’est bien| de faire|4,5 quelque chose|6,7 d’autre que| regarder|9,10 la télé."),
(157,"ach w9e3 f dak_lwe9t? || Que| s’est-il passé| à| cette époque ?"),
(12609,"bach 7essiti melli l7akam sfer? || Qu’|1 as-tu ressenti| quand| l’arbitre| a sifflé ?"),
(1875,"walakin yemken ban_liya chi Tirmous f llour dyal sSella. || Mais| peut-être| que j’ai vu| un| thermos| à| l’arrière| du| panier."),
(4081,"walakin kanDenn bila kaytzad 3liya SSou3ouba m3a_lwe9t. || Mais| je pense| que|5 la difficulté|3 augmente|4 pour moi| avec le temps."),
]: ec(r,t)

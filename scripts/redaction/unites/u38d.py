from u38c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:verbes-creux wa7ed-nnhar','temps',"cheft est « j’ai vu ». wa7ed nnhar ouvre une histoire.",p="wa7ed_nnhar, cheft j7a f ssou9. || Un jour,| j’ai vu| Jha| au| marché.",c=["Demain, je verrai Jha au marché.","Un jour, j’ai vu Jha au marché.","Jha va tous les jours au marché."],b=1)
E(1,'trou',"Compléter : j’ai dit",'n:verbes-creux gal','personne',"Pour « je », le a tombe : goult. galt est « elle a dit ».",p="ana goult lih la verite. || Moi,| -".replace("ana goult lih la verite. || Moi,| -","ana goult lih: chkoun nta? || Moi,|1,2 je lui ai dit :|3 qui|3,4 es-tu ?"),s=1,d=['gal','galt'])
E(1,'transformation',"Passer de « il » à « je »",'n:verbes-creux','personne',"Le a long tombe avec « je » : chaf, cheft.",p="chaf lmech w sket. || Il a vu| le chat| et| s’est tu.",r=["cheft lmech w skett. || J’ai vu| le chat| et| je me suis tu.","ana cheft lmech w skett. || Moi,| j’ai vu| le chat| et| je me suis tu."])
E(1,'ordre',O,'dik-ssa3a kayde99','ordre',"« À ce moment-là » ouvre la phrase ou la ferme.",p="dik_ssa3a, sme3t chi_7edd kayde99. || À ce moment-là,| j’ai entendu| quelqu’un| frapper.",o=[[1,2,3,0]])
E(1,'conjugaison',"Conjuguer « dire » au passé, avec « ils »",'gal/passe','personne',"« Ils » garde le a long : galou. goulou est un ordre.",v=('gal','passe','3p','affirmatif'),p="jjiran galou belli jarna mcha. || Les voisins| ont dit| que| notre voisin| était parti.")
E(1,'association',"Relier chaque expression à son sens",'wa7ed-nnhar dik-ssa3a kima me5lou3 kanghewwet','vocabulaire',"Les deux premières posent le temps du récit.",a=[('wa7ed-nnhar','un jour, un beau jour'),('dik-ssa3a','à ce moment-là'),('kima','comme (tel que)'),('me5lou3','effrayé'),('kanghewwet','je crie')])
E(1,'trou',"Compléter : Salma était effrayée",'me5lou3','accord',"Pour une femme : me5lou3a. me5lou3in est le pluriel.",p="salma kant me5lou3a, w bdat katghewwet. || Salma| était| effrayée,| et| elle s’est mise| à crier.",s=2,d=['me5lou3','me5lou3in'])
E(1,'saisie',W,'n:verbes-creux gal','personne',"gal garde le a long ; « m’ » : liya, après le verbe.",e="Écris : « Karim m’a dit que tu étais seul. »",r=["karim gal liya belli kounti bou7dek. || Karim|1,2 m’a dit| que| tu étais| seul.","karim gal liya kounti bou7dek. || Karim|1,2 m’a dit que| tu étais| seul.","gal liya karim belli kounti bou7dek. || 2Karim|0,1 m’a dit|3 que| tu étais| seul.","gal liya karim kounti bou7dek. || 2Karim|0,1 m’a dit que|3 tu étais| seul."])
E(1,'saisie',W,'wa7ed-nnhar n:verbes-creux','temps',"wa7ed nnhar, puis le passé : cheft.",e="Commence une histoire : un jour, tu as vu un chat dans la cuisine.",r=["wa7ed_nnhar, cheft wa7ed lmech f lkouzina. || Un jour,| j’ai vu| un| chat| dans| la cuisine.","wa7ed_nnhar cheft wa7ed lmech f lkouzina. || Un jour,| j’ai vu| un| chat| dans| la cuisine.","wa7ed_nnhar, cheft chi mech f lkouzina. || Un jour,| j’ai vu| un| chat| dans| la cuisine.","wa7ed_nnhar, cheft mech f lkouzina. || Un jour,| j’ai vu| un chat| dans| la cuisine."])
E(1,'replique',Q,'kayde99','vocabulaire',"Quand on frappe, on demande : chkoun?",x="Tu es seul chez toi, et chi 7edd kayde99 f lbab. Que dis-tu ?",c=[("bslama! || Au revoir !",False,"Personne n’est encore entré."),("chkoun? || Qui est-ce ?",True,"Oui : on demande qui c’est avant d’ouvrir."),("ana me5lou3! || Je| suis effrayé !",False,"Mieux vaut d’abord demander qui c’est.")])
E(1,'saisie',R,'gal','vocabulaire',"chnou gal lik? appelle gal liya, puis ce qu’il a dit.",e="Salma te demande : « chnou gal lik karim? » Réponds qu’il t’a dit qu’il y a un chat dans la maison.",r=["gal liya belli kayn wa7ed lmech f ddar. || 0,1Il m’a dit|2 qu’|il y a| un| chat| dans| la maison.","gal liya kayn wa7ed lmech f ddar. || 0,1Il m’a dit qu’|2il y a| un| chat| dans| la maison.","gal liya belli kayn mech f ddar. || 0,1Il m’a dit|2 qu’|il y a| un chat| dans| la maison.","gal liya belli kayn chi mech f ddar. || 0,1Il m’a dit|2 qu’|il y a| un| chat| dans| la maison.","karim gal liya belli kayn wa7ed lmech f ddar. || Karim|1,2 m’a dit|3 qu’|il y a| un| chat| dans| la maison.","karim gal liya kayn wa7ed lmech f ddar. || Karim|1,2 m’a dit qu’|3il y a| un| chat| dans| la maison.","gal liya karim belli kayn wa7ed lmech f ddar. || 2Karim|0,1 m’a dit|3 qu’|il y a| un| chat| dans| la maison."])
u.lecon(1,"Un jour, quelqu’un a frappé","commencer une histoire et rapporter des paroles.",(0,4),['gal wa7ed-nnhar dik-ssa3a kima','kayde99 me5lou3 kanghewwet'],"Compare la voyelle de gal selon la personne : galt, goulna, goulti.",'verbes-creux-p-2 verbes-creux-p-3 verbes-creux-p-13',
 ("Comment dit-on « j’ai vu », avec chaf ?",["chaft","chaf","cheft"],2,"Pour « je », le a long tombe : cheft."),'verbes-creux',"Rapporter ce qu’un ami t’a dit.")
# 2
E(2,'qcm',C,'n:evenement mcha-dou','temps',"kount kanTiyyeb est le décor ; mcha DDou, l’événement.",p="kount kanTiyyeb melli mcha_DDou. || 0,1Je cuisinais|2 quand| le courant a été coupé.",c=["Je cuisine quand il n’y a pas de courant.","Je cuisinais quand le courant a été coupé.","Je vais cuisiner quand le courant reviendra."],b=1)
E(2,'trou',"Compléter : l’événement",'n:evenement hreb','temps',"L’événement est unique : hreb, au passé. kayakoul serait une action qui dure.",p="lmech hreb fach 7ellit lbab. || Le chat| s’est enfui| quand| j’ai ouvert| la porte.",s=1,d=['kayakoul','ghadi_yakoul'])
E(2,'transformation',"Mettre le décor au passé",'n:evenement','temps',"kount place le décor dans le passé ; kankteb ne change pas.",p="kankteb. || J’écris.",r=["kount kankteb. || 0,1J’écrivais.","ana kount kankteb. || Moi,|1,2 j’écrivais."])
E(2,'ordre',O,'n:evenement jenn','ordre',"Le décor, melli, puis l’événement ; ou bien l’événement d’abord.",p="kount na3es melli sme3t SSda3. || J’étais| endormi| quand| j’ai entendu| le bruit.",o=[[2,3,4,0,1]])
E(2,'trou',"Compléter : en même temps",'nefs-lwe9t','vocabulaire',"f nefs lwe9t : au même moment. merra we7da compte les fois.",p="wSelna f nefs_lwe9t. || Nous sommes arrivés| en| même temps.",s=2,d=['merra_we7da','wa7ed_nnhar'])
E(2,'association',"Relier chaque mot à son sens",'jenn hreb sket mcha-dou l9it-rasi','vocabulaire',"mcha DDou, mot à mot : « la lumière est partie ».",a=[('jenn','djinn, esprit'),('hreb','il s’est enfui'),('sket','il s’est tu ; tais-toi'),('mcha-dou','le courant a été coupé'),('l9it-rasi','je me suis retrouvé')])
E(2,'trou',"Compléter : personne",'7tta-wa7ed','negation',"7tta wa7ed s’appuie sur ma : « il n’y a personne ». koul 7edd est « chacun ».",p="ma_kayn 7tta_wa7ed f lkouzina. || Il n’y a| personne| dans| la cuisine.",s=1,d=['wa7ed_nnhar','koul_7edd'])
E(2,'saisie',W,'n:evenement mcha-dou','temps',"L’adjectif na3es suffit : kount na3es, sans ka-.",e="Raconte : tu dormais quand le courant a été coupé.",r=["kount na3es melli mcha_DDou. || J’étais| endormi| quand| le courant a été coupé.","kount na3es fach mcha_DDou. || J’étais| endormi| quand| le courant a été coupé.","kount na3sa melli mcha_DDou. || J’étais| endormie| quand| le courant a été coupé.","kount na3sa fach mcha_DDou. || J’étais| endormie| quand| le courant a été coupé.","melli mcha_DDou, kount na3es. || Quand| le courant a été coupé,| j’étais| endormi.","fach mcha_DDou, kount na3es. || Quand| le courant a été coupé,| j’étais| endormi.","melli mcha_DDou, kount na3sa. || Quand| le courant a été coupé,| j’étais| endormie.","fach mcha_DDou, kount na3sa. || Quand| le courant a été coupé,| j’étais| endormie.","kount na3es mnin{quand} mcha_DDou. || J’étais| endormi| quand| le courant a été coupé.","kount na3sa mnin{quand} mcha_DDou. || J’étais| endormie| quand| le courant a été coupé.","ana kount na3es melli mcha_DDou. || Moi,| j’étais| endormi| quand| le courant a été coupé.","ana kount na3es fach mcha_DDou. || Moi,| j’étais| endormi| quand| le courant a été coupé.","ana kount na3sa melli mcha_DDou. || Moi,| j’étais| endormie| quand| le courant a été coupé.","ana kount na3sa fach mcha_DDou. || Moi,| j’étais| endormie| quand| le courant a été coupé."])
E(2,'saisie',W,'l9it-rasi','vocabulaire',"l9it rasi, puis l’adjectif : bou7di, « seul ».",e="Dis que tu t’es retrouvé seul dans la rue.",r=["l9it_rasi bou7di f zzen9a. || Je me suis retrouvé| seul| dans| la rue.","l9it_rasi f zzen9a bou7di. || Je me suis retrouvé| dans| la rue,| seul.","ana l9it_rasi bou7di f zzen9a. || Moi,| je me suis retrouvé| seul| dans| la rue."])
E(2,'replique',Q,'n:evenement','temps',"La question porte sur le décor : ce que tu faisais, donc kount et ka-.",x="Salma te demande : « chnou kounti katdir melli mcha DDou? »",c=[("ghadi nkteb. || 0,1Je vais écrire.",False,"C’est l’avenir."),("lmech hreb. || Le chat| s’est enfui.",False,"Elle te demande ce que toi, tu faisais."),("kount kan9ra. || 0,1Je lisais.",True,"Oui : le décor, avec kount.")])
E(2,'saisie',R,'n:evenement','temps',"Réponds avec le même décor : kount, puis ka-.",e="On te demande : « chnou kounti katdir melli 3eyyeT lik karim? » Réponds que tu cuisinais.",r=["kount kanTiyyeb. || 0,1Je cuisinais.","ana kount kanTiyyeb. || Moi,|1,2 je cuisinais.","kount kanTiyyeb melli 3eyyeT liya. || 0,1Je cuisinais|2 quand|3,4 il m’a appelé.","kount kanTiyyeb fach 3eyyeT liya. || 0,1Je cuisinais|2 quand|3,4 il m’a appelé.","kount kanTiyyeb mnin{quand} 3eyyeT liya. || 0,1Je cuisinais|2 quand|3,4 il m’a appelé.","kount kanTiyyeb melli 3eyyeT liya karim. || 0,1Je cuisinais|2 quand|5 Karim|3,4 m’a appelé."])
u.lecon(2,"Je dormais quand…","poser un décor et raconter ce qui arrive.",(5,10),['nefs-lwe9t mcha-dou l9it-rasi 7tta-wa7ed','sket hreb jenn'],"Sépare ce qui durait de ce qui arrive d’un coup.",'evenement-p-1 evenement-p-4 evenement-p-9',
 ("Dans « kount na3es melli de99 karim », quel est l’événement ?",["kount na3es","melli","de99 karim"],2,"de99, au passé seul, arrive d’un coup. kount na3es est le décor."),'evenement',"Expliquer ce que je faisais à ce moment-là.")
# 3
E(3,'qcm',C,'n:commencer','temps',"bda kay- : « il s’est mis à ».",p="lweld bda kaybki. || Le garçon| s’est mis| à pleurer.",c=["Le garçon a fini de pleurer.","Le garçon s’est mis à pleurer.","Le garçon ne pleure plus."],b=1)
E(3,'trou',"Compléter : je me suis mis à chercher",'n:commencer','personne',"bdit et kan9elleb : les deux à « je ».",p="bdit kan9elleb 3la ssarout. || Je me suis mis|1,2 à chercher|3 la clé.",s=0,d=['bda','bdat'])
E(3,'transformation',"Dire que cela commence, avec bda",'n:commencer kankdeb','personne',"On ajoute bda devant ; kaykdeb garde ka-.",p="karim kaykdeb. || Karim| ment.",r=["karim bda kaykdeb. || Karim| s’est mis| à mentir.","bda karim kaykdeb. || 1Karim |0s’est mis|2 à mentir."])
E(3,'ordre',O,'n:commencer kayde99','ordre',"b9a, le verbe, puis le lieu.",p="b9a{il_a_continué_à} kayde99 f lbab. || Il a continué| à frapper| à| la porte.")
E(3,'trou',"Compléter : je ne te crois pas",'kanti9','personne',"« Je ne crois pas » : ma kanti9ch. ma ti9tich est « tu n’as pas cru ».",p="ma_kanti9ch bik! || Je ne crois pas| en toi !".replace("|| Je ne crois pas| en toi","||0,1 Je ne te crois pas"),s=0,d=['ma_ti9tich','ma_kankdebch'])
E(3,'association',"Relier chaque mot à son sens",'ghber 5ebba kanti9 kankdeb s5ef','vocabulaire',"5ebba cache quelque chose ; ghber disparaît tout seul.",a=[('ghber','il a disparu, on ne le voit plus'),('5ebba','il a caché'),('kanti9','je fais confiance, je crois (avec f ou b)'),('kankdeb','je mens'),('s5ef','il s’est évanoui')])
E(3,'trou',"Compléter : des mensonges",'kdoub','vocabulaire',"lkdoub, « les mensonges ». l5bar est la nouvelle, lbab la porte.",p="ma_kanti9ch f had lkdoub! || Je ne crois pas| à| ces| mensonges !",s=3,d=['l5bar','lbab'])
E(3,'saisie',W,'n:commencer','temps',"bdit, puis kan5af : les deux à « je ».",e="Raconte : la nuit est tombée et tu as commencé à avoir peur. Commence par Ta7 DDlam.",r=["Ta7 DDlam w bdit kan5af. || 1La nuit |0est tombée| et| j’ai commencé| à avoir peur.","Ta7 DDlam, w bdit kan5af. || 1La nuit |0est tombée,| et| j’ai commencé| à avoir peur.","Ta7 DDlam w ana bdit kan5af. || 1La nuit |0est tombée| et| moi,| j’ai commencé| à avoir peur."])
E(3,'saisie',W,'5ebba','vocabulaire',"chkoun, puis le verbe à « il » : 5ebba.",e="La clé n’est plus là. Demande qui l’a cachée : « qui a caché la clé ? »",r=["chkoun 5ebba ssarout? || Qui| a caché| la clé ?","chkoun lli 5ebba ssarout? || Qui| est-ce qui| a caché| la clé ?","chkoun 5ebba sarout? || Qui| a caché| la clé ?","chkoun lli 5ebba sarout? || Qui| est-ce qui| a caché| la clé ?"])
E(3,'replique',Q,'ghber','vocabulaire',"fin ghberti? : un reproche amical. On s’excuse et on donne une raison.",x="Un ami que tu n’as pas vu depuis un mois te dit : « fin ghberti, a sa7bi? »",c=[("lmech hreb. || Le chat| s’est enfui.",False,"Il parle de toi !"),("sme7_liya, kan 3endi l5edma bezzaf. || Pardon,|1,2 j’avais|4 beaucoup |3de travail.",True,"Oui : une excuse et une raison."),("nta katkdeb. || Tu| mens.",False,"Il te taquine, rien de plus.")])
E(3,'saisie',R,'kankdeb','negation',"ma kankdebch : la négation entoure le verbe.",e="Salma te dit en riant : « nta katkdeb! » Réponds que non, tu ne mens pas.",r=["lla, ma_kankdebch! || Non,| je ne mens pas !","lla, ana ma_kankdebch! || Non,| moi,| je ne mens pas !","ma_kankdebch! || Je ne mens pas !","lla ma_kankdebch! || Non,| je ne mens pas !"])
u.lecon(3,"Il s’est mis à crier","dire qu’une action commence ou continue.",(11,13),['ghber 5ebba kanti9 mti99en','kankdeb kdoub s5ef'],"Regarde le verbe qui suit bda : il garde ka-.",'commencer-p-1 commencer-p-2 commencer-p-3',
 ("Comment dit-on « je me suis mis à pleurer » ?",["bdit kaybki","bdit bkit","bdit kanbki"],2,"bdit et kanbki : même personne, et ka- reste."),'commencer',"Raconter une petite frayeur.")
# 4
E(4,'qcm',C,'wled a2-24-tenjra','vocabulaire',"weldat : « elle a eu un petit ». Tout le sel de l’histoire de Jha est là.",p="TTenjra dyalek weldat! || 1Ta |0marmite |2a eu un petit !",c=["Ta marmite est sale !","Ta marmite a eu un petit !","Ta marmite est morte !"],b=1)
E(4,'trou',"Compléter : tu me prêtes…",'sellef','personne',"Après wa5a, la forme courte avec « tu » : tsellefni. sellefni est « il m’a prêté », sellefti « tu as prêté ».",p="wa5a{tu_veux_bien} tsellefni TTenjra dyalek? || Tu veux bien| me prêter|3 ta |2marmite ?",s=1,d=['sellefni','sellefti'])
E(4,'transformation',"Passer de « il » à « nous »",'3ach/passe n:verbes-creux','personne',"Le a long tombe : 3echna.",p="3ach f nefs ddar. || Il a vécu| dans| la même| maison.",r=["3echna f nefs ddar. || Nous avons vécu| dans| la même| maison.","7na 3echna f nefs ddar. || Nous,| nous avons vécu| dans| la même| maison."])
E(4,'ordre',O,'n:verbes-creux a2-24-tenjra','ordre',"Le verbe, le nom, le propriétaire, puis « à la maison ».",p="jab TTenjra dyal jarou l ddar. || Il a apporté| la marmite| de| son voisin| à| la maison.",o=[[0,4,5,1,2,3]])
E(4,'conjugaison',"Conjuguer « vivre » au passé, avec « ils »",'3ach/passe n:verbes-creux','personne',"« Ils » garde le a long : 3achou.",v=('3ach','passe','3p','affirmatif'),p="3achou f kaza bezzaf dyal l3wam. || Ils ont vécu| à| Casablanca| -".replace("f kaza bezzaf dyal l3wam. || Ils ont vécu| à| Casablanca| -","m3a jeddi f l3roubiya. || Ils ont vécu| avec| mon grand-père| à| la campagne"))
E(4,'trou',"Compléter : pour rire",'bdde7k','vocabulaire',"bDDe7k est « pour rire » ; bSSe7, le contraire : « pour de vrai ».",p="ma_t9elle9ch, goultha ghir bDDe7k. || Ne te fâche pas,| je l’ai dit| juste| pour rire.",s=3,d=['bSSe7','bla_jmil'])
E(4,'association',"Relier chaque mot à son sens",'kan9sed wled sellef sirr bdde7k','vocabulaire',"weldat et sellef sont au cœur de l’histoire de Jha.",a=[('kan9sed','je veux dire'),('wled','avoir un enfant, un petit'),('sellef','prêter'),('sirr','secret'),('bdde7k','pour rire, en plaisantant')])
E(4,'saisie',W,'sellef','vocabulaire',"wa5a adoucit la demande ; « me » se colle au verbe : tsellefni.",e="Demande à ton voisin s’il veut bien te prêter une marmite.",r=["wa5a{tu_veux_bien} tsellefni wa7ed TTenjra? || Tu veux bien| me prêter|2 une| marmite ?","wa5a{tu_veux_bien} tsellefni wa7ed TTenjra, 3afak? || Tu veux bien| me prêter|2 une| marmite,| s’il te plaît ?","3afak, wa5a{tu_veux_bien} tsellefni wa7ed TTenjra? || S’il te plaît,| tu veux bien| me prêter|3 une| marmite ?","sellefni{prête-moi} wa7ed TTenjra, 3afak. || Prête-moi|1 une| marmite,| s’il te plaît.","wa5a{tu_veux_bien} tsellefni chi Tenjra? || Tu veux bien| me prêter|2 une| marmite ?","wa5a{tu_veux_bien} tsellefni chi Tenjra, 3afak? || Tu veux bien| me prêter|2 une| marmite,| s’il te plaît ?","3afak, wa5a{tu_veux_bien} tsellefni chi Tenjra? || S’il te plaît,| tu veux bien| me prêter|3 une| marmite ?","sellefni{prête-moi} chi Tenjra, 3afak. || Prête-moi|1 une| marmite,| s’il te plaît.","wa5a{tu_veux_bien} tsellefni Tenjra? || Tu veux bien| me prêter|2 une marmite ?","wa5a{tu_veux_bien} tsellefni Tenjra, 3afak? || Tu veux bien| me prêter|2 une marmite,| s’il te plaît ?","3afak, wa5a{tu_veux_bien} tsellefni Tenjra? || S’il te plaît,| tu veux bien| me prêter|3 une marmite ?","sellefni{prête-moi} Tenjra, 3afak. || Prête-moi|1 une marmite,| s’il te plaît.","wa5a{tu_veux_bien} tsellef liya wa7ed TTenjra? || Tu veux bien|1,2 me prêter|3 une| marmite ?","wa5a{tu_veux_bien} tsellef liya chi Tenjra? || Tu veux bien|1,2 me prêter|3 une| marmite ?"])
E(4,'saisie',W,'3ach/passe','personne',"« Je » : 3echt. Le lieu suit, avec f.",e="Dis que tu as vécu deux ans à Casablanca.",r=["3echt 3amayn f kaza. || J’ai vécu| deux ans| à| Casablanca.","3echt f kaza 3amayn. || J’ai vécu| à| Casablanca| deux ans.","ana 3echt 3amayn f kaza. || Moi,| j’ai vécu| deux ans| à| Casablanca.","ana 3echt f kaza 3amayn. || Moi,| j’ai vécu| à| Casablanca| deux ans.","3echt 3amayn f ddar_lbiDa. || J’ai vécu| deux ans| à| Casablanca.","3echt f ddar_lbiDa 3amayn. || J’ai vécu| à| Casablanca| deux ans.","ana 3echt 3amayn f ddar_lbiDa. || Moi,| j’ai vécu| deux ans| à| Casablanca.","ana 3echt f ddar_lbiDa 3amayn. || Moi,| j’ai vécu| à| Casablanca| deux ans."])
E(4,'replique',Q,'sirr','vocabulaire',"hada sirr demande de ne rien répéter : promets-le.",x="Salma te confie quelque chose, puis te dit : « hada sirr! »",c=[("kanwa3dek, ma_ghadi ngoulha l 7tta_wa7ed. || Je te promets,|1,2 je ne le dirai|3 à| personne.",True,"Oui : tu promets de garder le secret."),("kdoub! || Mensonges !",False,"Elle te fait confiance : c’est blessant."),("fin TTenjra? || Où est| la marmite ?",False,"Aucun rapport.")])
E(4,'saisie',R,'kan9sed bdde7k','vocabulaire',"chnou kat9Sed? demande une explication : rassure, avec ghir bDDe7k.",e="Tu as taquiné un ami. Il te demande : « chnou kat9Sed? » Réponds que rien, c’était juste pour rire.",r=["walou, ghir bDDe7k. || Rien,| juste| pour rire.","walou, kan ghir bDDe7k. || Rien,| c’était| juste| pour rire.","walou, goultha ghir bDDe7k. || Rien,| je l’ai dit| juste| pour rire.","walou! kount ghir kanD7ek. || Rien !|1,3 Je plaisantais,|2 c’est tout.","walou, ghir kanD7ek. || Rien,|1,2 je plaisante.","walou, ghir kount kanD7ek. || Rien,|2,3 je plaisantais,|1 c’est tout.","walou, kount kanD7ek. || Rien,|1,2 je plaisantais."])
u.lecon(4,"Jha et la marmite","raconter une histoire connue.",(14,16),['3ach wled sellef','sirr kan9sed bdde7k'],"Repère les verbes : a long pour lui, voyelle courte pour moi et pour nous.",'verbes-creux-p-9 verbes-creux-p-10 verbes-creux-p-11',
 ("À quelles personnes gal garde-t-il son a long au passé ?",["je, tu, nous","il, elle, ils","vous seulement"],1,"gal, galt, galou ; mais goult, goulti, goulna."),'verbes-creux',"Raconter un conte à un enfant.")
# 5
E(5,'qcm',C,'7elma fchkel','vocabulaire',"7elma est « un rêve » ; fchkel, « bizarre ».",p="kant ghir 7elma fchkel. || C’était| seulement| un rêve| bizarre.",c=["C’était une belle histoire.","Ce n’était pas un rêve.","C’était seulement un rêve bizarre."],b=2)
E(5,'trou',"Compléter : tu es fou ?",'7ma9','personne',"On parle à Karim : 7ma9iti, « tu es devenu fou ». 7ma9 est « il est devenu fou ».",p="wach 7ma9iti? hadchi machi bDDe7k! || Est-ce que| tu es fou ?| Ça,| ce n’est pas| pour rire !",s=1,d=['7ma9','7ma9it'])
E(5,'transformation',"Mettre l’histoire à « elle »",'n:commencer hreb','personne',"bdat, katghewwet, herbat : chaque verbe passe à « elle ».",p="bda kayghewwet w hreb. || Il s’est mis| à crier| et| s’est enfui.",r=["bdat katghewwet w herbat. || Elle s’est mise| à crier| et| s’est enfuie.","hiya bdat katghewwet w herbat. || Elle,| elle s’est mise| à crier| et| s’est enfuie."])
E(5,'ordre',O,'a2-18-flle5er n:evenement','ordre',"flle5er annonce la fin de l’histoire.",p="flle5er, l9ina lmech te7t nnamousiya. || À la fin,| nous avons trouvé| le chat| sous| le lit.",o=[[1,2,3,4,0]])
E(5,'trou',"Compléter : une seule fois",'merra-we7da','vocabulaire',"merra we7da compte ; dik ssa3a situe.",p="cheft jjenn merra_we7da f 7yati. || J’ai vu| -".replace("cheft jjenn merra_we7da f 7yati. || J’ai vu| -","mchit l fransa merra_we7da. || Je suis allé| en| France| une seule fois"),s=3,d=['dik_ssa3a','wa7ed_nnhar'])
E(5,'conjugaison',"Conjuguer « dire » au présent, avec « ils »",'gal/present','personne',"Au présent, la voyelle est ou : kaygoulou.",v=('gal','present','3p','affirmatif'),p="nnas kaygoulou belli kayn jjenn f had ddar. || Les gens| disent| qu’|il y a| un djinn| dans| cette| maison.")
E(5,'association',"Relier chaque mot à son sens",'7elma nihaya 7ma9 fchkel chitan','vocabulaire',"7elma et fchkel vont bien ensemble : les rêves sont souvent bizarres.",a=[('7elma','rêve'),('nihaya','fin'),('7ma9','il est devenu fou'),('fchkel','bizarre, étrange'),('chitan','diable, petit malin')])
E(5,'saisie',W,'nihaya','accord',"nnihaya est féminin : zwina.",e="Tu as aimé un film. Dis que la fin est belle.",r=["nnihaya zwina. || La fin| est belle.","nnihaya zwina bezzaf. || La fin| est |2très |1belle.","nnihaya dyal lfilm zwina. || La fin| du| film| est belle.","nnihaya kant zwina. || La fin| était| belle.","nnihaya kanet zwina. || La fin| était| belle.","nnihaya dyalou zwina. || 1Sa |0fin |2est belle."])
E(5,'saisie',W,'n:evenement n:commencer','temps',"Le décor avec kount, puis bda pour l’événement qui commence.",e="Écris : « Je dormais quand quelqu’un s’est mis à crier. »",r=["kount na3es melli bda chi_7edd kayghewwet. || J’étais| endormi| quand|4 quelqu’un |3s’est mis|5 à crier.","kount na3es fach bda chi_7edd kayghewwet. || J’étais| endormi| quand|4 quelqu’un |3s’est mis|5 à crier.","kount na3es melli chi_7edd bda kayghewwet. || J’étais| endormi| quand| quelqu’un| s’est mis| à crier.","kount na3es fach chi_7edd bda kayghewwet. || J’étais| endormi| quand| quelqu’un| s’est mis| à crier.","kount na3sa melli bda chi_7edd kayghewwet. || J’étais| endormie| quand|4 quelqu’un |3s’est mis|5 à crier.","kount na3sa fach bda chi_7edd kayghewwet. || J’étais| endormie| quand|4 quelqu’un |3s’est mis|5 à crier.","kount na3sa melli chi_7edd bda kayghewwet. || J’étais| endormie| quand| quelqu’un| s’est mis| à crier.","kount na3sa fach chi_7edd bda kayghewwet. || J’étais| endormie| quand| quelqu’un| s’est mis| à crier.","kount na3es mnin{quand} bda chi_7edd kayghewwet. || J’étais| endormi| quand|4 quelqu’un |3s’est mis|5 à crier.","kount na3sa mnin{quand} bda chi_7edd kayghewwet. || J’étais| endormie| quand|4 quelqu’un |3s’est mis|5 à crier."])
E(5,'replique',Q,'chitan','vocabulaire',"chiTan, dit en riant, est affectueux.",x="Karim t’avoue qu’il avait caché ton téléphone pour rire. Tu le taquines.",c=[("mbarek! || Bénédiction !".replace("mbarek! || Bénédiction !","mebrouk! || Félicitations !"),False,"On le dit pour une bonne nouvelle."),("nta wa7ed chchiTan! || Tu| es un| petit diable !",True,"Oui : tu le grondes en riant."),("llah_y3awnek. || Que Dieu t’aide.",False,"On le dit à quelqu’un qui travaille.")])
E(5,'saisie',R,'n:evenement a2-18-flle5er','temps',"w men be3d? attend la suite ; w flle5er? attend la fin.",e="Tu racontes ta nuit. On te demande : « w flle5er? » Réponds que tu as trouvé le chat dans la cuisine.",r=["flle5er, l9it lmech f lkouzina. || À la fin,| j’ai trouvé| le chat| dans| la cuisine.","l9it lmech f lkouzina. || J’ai trouvé| le chat| dans| la cuisine.","flle5er l9it lmech f lkouzina. || À la fin,| j’ai trouvé| le chat| dans| la cuisine."])
u.lecon(5,"La fin de l’histoire","raconter une histoire du début à la fin.",(17,19),['7elma fchkel 7ma9','nihaya merra-we7da chitan'],"Retrouve le décor, l’événement, puis ce qui a commencé.",'evenement-p-8 commencer-p-10 commencer-p-12',
 ("Quel mot annonce la fin d’un récit ?",["wa7ed nnhar","flle5er","dik ssa3a"],1,"flle5er : « à la fin »."),'evenement',"Tenir ton public jusqu’au bout.",True)
u.defs('''
ki7ssen ; كيحسّن ; verbe ; - ; - ; il se rase
jre7 ; جرح ; verbe ; - ; - ; il a coupé
rasou ; راسو ; nom ; a1-09-ras ; - ; lui-même
kayyakoul ; كياكل ; verbe ; a1-08-makla ; - ; il mange
sa7bou ; صاحبو ; nom ; - ; - ; son ami
klbou ; كلبو ; nom ; a2-34-kelb ; - ; son chien
lmoudir ; المدير ; nom ; - ; - ; le directeur
dyalou ; ديالو ; pronom ; - ; - ; de lui
kayghsel ; كيغسل ; verbe ; - ; - ; il lave
wladou ; ولادو ; nom ; - ; - ; ses enfants
kantmechchaw ; كنتمشّاو ; verbe ; a1-12-kantmechcha ; - ; nous marchons
flghaba ; فالغابة ; nom ; a1-13-ghaba ; - ; dans la forêt
lmoudda ; لمدّة ; nom ; - ; - ; pendant une durée
Twila ; طويلة ; adjectif ; - ; - ; longue
ftri9 ; فالطريق ; nom ; - ; - ; en chemin
fTTri9 ; فالطريق ; nom ; - ; - ; en chemin
klitha ; كليتها ; verbe ; - ; - ; je l’ai mangée
jay ; جاي ; verbe ; - ; - ; en train de venir
ghatwellefha ; غتولّفها ; verbe ; a2-36-mwellef ; - ; tu vas t’y habituer
t9der ; تقدر ; verbe ; a1-14-n9der ; - ; elle peut
t3eTTel ; تعطّل ; verbe ; - ; - ; arriver en retard, avec « elle »
dakchi ; داكشي ; pronom ; - ; - ; cela
be3d ; بعد ; preposition ; - ; - ; après
S7abni ; صحابني ; expression ; b1-37-kay7sab-liya ; - ; je croyais
s7ab_liya ; سحاب ليا ; expression ; b1-37-kay7sab-liya ; - ; j’ai cru
fchher ; فشهر ; nom ; - ; - ; en lune
l3sel ; العسل ; nom ; - ; - ; de miel
wellbare7 ; ولبارح ; adverbe ; - ; - ; avant-hier
lwe9t ; الوقت ; nom ; a1-12-we9t ; - ; le temps
sab3in ; سبعين ; nombre ; - ; - ; soixante-dix
fsalam ; فسلام ; nom ; - ; - ; en paix
f2ourouppa ; فأوروبا ; nom ; - ; - ; en Europe
kaybred ; كيبرد ; verbe ; - ; - ; il refroidit
l7al ; الحال ; nom ; - ; - ; le temps qu’il fait
koulchi ; كلشي ; pronom ; - ; - ; tout
kayt7errek ; كيتحرّك ; verbe ; - ; - ; il bouge
Dlam ; ضلام ; nom ; a1-13-dlam ; - ; l’obscurité
kanbrzTek ; كنبرزطك ; verbe ; - ; - ; je te dérange
ssmou7at ; السموحات ; expression ; - ; - ; pardon
rah ; راه ; pronom ; - ; - ; voilà que
mra ; مرا ; nom ; a1-02-mra ; - ; femme
kansme3 ; كنسمع ; verbe ; a2-21-sme3t ; - ; j’entends
lkrafes ; الكرافس ; nom ; - ; - ; le céleri
ma_katsme3ch ; ما كتسمعش ; verbe ; a2-21-sme3t ; - ; tu n’entends pas
5elli ; خلّي ; verbe ; - ; - ; laisse, garde
5ayb ; خايب ; adjectif ; a1-13-5ayeb ; - ; mauvais
tsket ; تسكت ; verbe ; sket ; - ; te taire
koun ; كون ; verbe ; - ; - ; si seulement
ma_t5afch ; ما تخافش ; verbe ; a2-18-5eft ; - ; n’aie pas peur
ghebrat ; غبرات ; verbe ; ghber ; - ; elle a disparu
mnin ; منين ; connecteur ; - ; - ; quand, d’où
n5ebbiha ; نخبّيها ; verbe ; 5ebba ; - ; la cacher, avec « je »
nemratek ; نمرتك ; nom ; a1-14-nemra ; - ; ton numéro
nmartek ; نمرتك ; nom ; a1-14-nemra ; - ; ton numéro
fatna ; فاطنة ; autre ; - ; - ; Fatna
smiytou ; سميتو ; nom ; a1-01-smiya ; - ; son nom, à lui
jat ; جات ; verbe ; - ; - ; elle est venue
ma_t3refch ; ما تعرفش ; verbe ; a1-10-3ref ; - ; tu ne sais pas
mouhimma ; مهمّة ; adjectif ; - ; - ; importante
l9eTTa ; القطّة ; nom ; - ; - ; la chatte
twledt ; تولدات ; verbe ; - ; - ; elle est née
m9elle9 ; مقلّق ; adjectif ; a2-21-m9elle9 ; - ; fâché
kaykoun ; كيكون ; verbe ; - ; - ; il y a d’habitude
2a7lam ; أحلام ; nom ; 7elma ; - ; des rêves
ghariba ; غريبة ; adjectif ; a2-18-ghrib ; - ; étrange, au féminin
bennesba ; بالنسبة ; expression ; - ; - ; par rapport
katban ; كتبان ; verbe ; - ; - ; tu as l’air
kayban ; كيبان ; verbe ; - ; - ; il semble
kaytmechcha ; كيتمشّى ; verbe ; a1-12-kantmechcha ; - ; il se promène
nnouba ; النوبة ; nom ; - ; - ; le tour
nwebti ; نوبتي ; nom ; - ; - ; mon tour, ma garde
5ayef ; خايف ; adjectif ; a2-18-5eft ; - ; qui a peur
fnnihaya ; فالنهاية ; nom ; nihaya ; - ; à la fin
simana ; سيمانة ; nom ; a1-06-simana ; - ; semaine
2idan ; إذن ; adverbe ; - ; - ; donc
wayeh ; واييه ; expression ; - ; - ; eh oui
b7ala ; بحالا ; connecteur ; - ; - ; comme si
lmouter ; الموطر ; nom ; - ; - ; le moteur
5aser ; خاسر ; adjectif ; - ; - ; en panne
mou2a55aran ; مؤخّرا ; adverbe ; - ; - ; récemment
chwiya ; شوية ; adverbe ; a1-01-chwiya ; - ; un peu
b5ir ; بخير ; expression ; - ; - ; bien
2ourouppa ; أوروبا ; nom ; - ; - ; l’Europe
wa7ed_lmerra ; واحد المرّة ; expression ; merra-we7da ; - ; une fois
rbe7t ; ربحت ; verbe ; - ; - ; j’ai gagné
anna ; أنّ ; connecteur ; - ; - ; que
rrouz ; الروز ; nom ; a2-17-rouz ; r.ال.a+rouz.روز.r ; le riz
ghi ; غي ; adverbe ; - ; - ; seulement
ddisir ; الديسير ; nom ; - ; - ; le dessert
ma_t9derch ; ما تقدرش ; verbe ; a1-14-n9der ; - ; tu ne peux pas
ma_t9der ; ما تقدر ; verbe ; a1-14-n9der ; - ; tu ne peux
2illa ; إلا ; connecteur ; - ; - ; sauf, que
annak ; أنّك ; connecteur ; - ; - ; que tu
fl ; ف ; preposition ; - ; - ; dans
flbennaj ; فالبنّاج ; nom ; - ; - ; dans l’anesthésie
kaytra ; كيطرا ; verbe ; - ; - ; il se passe
l2a7lam ; الأحلام ; nom ; 7elma ; - ; les rêves
kafi ; كافي ; adjectif ; - ; - ; suffisant
ddem ; الدم ; nom ; a2-23-demm ; - ; le sang
nes5ef ; نسخف ; verbe ; s5ef ; - ; m’évanouir
ghadi_nes5ef ; غادي نسخف ; verbe ; s5ef ; - ; je vais m’évanouir
fnefs ; فنفس ; adjectif ; nefs-lwe9t ; - ; au même
fdmaghek ; فدماغك ; nom ; - ; - ; dans ton cerveau
ma_3endekch ; ما عندكش ; expression ; - ; - ; tu n’as pas
ma_kay3ejbou ; ما كيعجبو ; verbe ; - ; - ; il n’aime pas
y5elleS ; يخلّص ; verbe ; - ; - ; payer, avec « il »
DDara2ib ; الضرائب ; nom ; - ; - ; les impôts
ma_tgoulch ; ما تڭولش ; verbe ; gal ; - ; ne dis pas
l7tta_wa7ed ; لحتى واحد ; pronom ; 7tta-wa7ed ; - ; à personne
ma_kamel ; ما كامل ; adjectif ; - ; - ; n’est pas parfait
kantfekker ; كنتفكّر ; verbe ; a2-18-tfekkert ; - ; je me rappelle
ma_kantch ; ما كانتش ; verbe ; a1-02-kan ; - ; elle n’était pas
diksa3 ; ديك الساع ; adverbe ; dik-ssa3a ; - ; à ce moment-là
ma3emmerkoum ; ما عمّركم ; adverbe ; a2-30-ma3emmri ; - ; jamais, vous
machakil ; مشاكل ; nom ; a1-14-mouchkil ; - ; des problèmes
l9dam ; القدام ; adjectif ; a1-07-9dim ; - ; anciens
kayghewwet ; كيغوّت ; verbe ; kanghewwet ; - ; il crie
ma_kay3refch ; ما كيعرفش ; verbe ; a1-10-3ref ; - ; il ne sait pas
ykdeb ; يكدب ; verbe ; kankdeb ; - ; mentir, avec « il »
kamel ; كامل ; adjectif ; - ; - ; parfait
ma_kan5af ; ما كنخاف ; verbe ; a2-18-5eft ; - ; je n’ai pas peur
''')

ec=u.ec
for r,t in [
(8349,"kan kayakoul w kayhDer. || 0,1Il mangeait|2 et| parlait."),
(8427,"kan kayhDer m3a lmoudir dyalou. || 0,1Il parlait|2 avec|4 son |3directeur."),
(8519,"kan kayghsel l wladou. || 0,1Il lavait|2,3 ses enfants."),
(3696,"kan kayhDer m3a sa7bou w houwa kaytmechcha m3a klbou. || 0,1Il parlait|2 avec| son ami|6 en se promenant|7 avec| son chien."),
(5617,"kounna kantmechchaw flghaba lmoudda Twila. || 0,1Nous marchions|2 dans la forêt| pendant| longtemps."),
(11626,"jre7 rasou melli kan ki7ssen. || 0,1Il s’est coupé|2 en|3,4 se rasant."),
(725,"lla, klitha fTTri9 fach kount jay lhna. || Non,| je l’ai mangée| en chemin| quand|4,5 je venais|6 ici."),
(7803,"kan kayde99 f lbab. || 0,1Il frappait|2 à| la porte."),
(7802,"de99{frappe_!_(ou_:_il_a_frappé)} f lbab. || Frappe| à| la porte."),
(5162,"kima goult lik. || Comme|1,2 je t’ai dit."),
(33,"goult lik lkrafes, wach ma_katsme3ch? || 0,1Je t’ai dit :|2 du céleri !| Est-ce que| tu n’entends pas ?"),
(840,"goult lik rak ghatwellefha! || 0,1Je t’ai dit que|2,3 tu t’y habituerais !"),
(4993,"wa5a{même_si} galt belli t9der t3eTTel. || Même si| elle a dit| qu’|elle pourrait| être en retard."),
(6475,"chnou gal be3d dakchi? || Qu’|a-t-il dit| après| cela ?"),
(2257,"s7ab_liya gal chi 7aja ou5ra. || J’ai cru| qu’il avait dit| quelque| chose| d’autre."),
(2418,"3lach goulti dakchi? || Pourquoi| as-tu dit| cela ?"),
(3551,"walakin goulti liya belli mchiti fchher l3sel! || Mais|1,2 tu m’as dit|3 que| tu étais parti| en lune| de miel !"),
(2170,"ch7al dlwe9t 3echti hna? || Combien| de temps| as-tu vécu| ici ?"),
(3850,"w daba 3echna fsalam lmoudda dyal sab3in 3am f2ourouppa. || Et| maintenant,| nous avons vécu| en paix| pendant|5,6 soixante-dix|7 ans| en Europe."),
(1860,"w bda kaybred l7al chwiya. || Et| le temps commence| à se refroidir|3 -| un peu.".replace("| le temps commence| à se refroidir|3 -| un peu","|3 le temps |1a commencé|2 à refroidir|4 un peu")),
(1895,"koulchi bda kayt7errek! || Tout| a commencé| à bouger !"),
(5197,"bda DDlam kayTi7. || 1La nuit |0a commencé|2 à tomber."),
(6085,"bda kayTi7 DDlam. || 2La nuit |0a commencé|1 à tomber."),
(6474,"bdit kanghewwet 3lih. || J’ai commencé| à crier| après lui."),
(253,"kansme3 7tta chi mra katghewwet. || J’entends| aussi| une| femme| crier."),
(1426,"ana me5lou3. || Je| suis effrayé."),
(250,"ssmou7at kanbrzTek, walakin ana rah me5lou3 bSSe7. || Pardon,| je te dérange,| mais| je|4,5 suis effrayé|6 pour de vrai."),
(7150,"Safi, ghir sket{tais-toi}. || C’est bon,|1,2 tais-toi."),
(7530,"koun ghir tsket chwiya! || 0,1Si seulement|2 tu te taisais| un peu !"),
(1807,"hada sirr! || C’est| un secret !"),
(8514,"5elli hadchi sirr. || Garde| cela| secret."),
(7220,"3lach katkdeb? || Pourquoi| mens-tu ?"),
(8540,"ma_kay3refch ykdeb. || Il ne sait pas| mentir."),
(8105,"lkdoub 5ayb. || Mentir,| c’est mal."),
(11818,"hadchi kdoub. || Ça,| ce sont des mensonges."),
(3289,"ma_t5afch, 7tta ana l9it_rasi hna. || N’aie pas peur,|1,2 moi aussi,|3 je me suis retrouvé| ici."),
(7055,"fin ghberti? || Où| avais-tu disparu ?"),
(3962,"chnou lli dart mnin ghebrat? || Qu’|est-ce qu’|elle a fait| quand| elle a disparu ?"),
(4596,"hna, ghadi n5ebbiha lik. || Ici,|1,2,3 je vais te la cacher."),
(5167,"fnefs lwe9t. || 0En même |1temps."),
(71,"fnefs lwe9t, ma_3endekch mouchkil fdmaghek. || 0En même |1temps,|2 tu n’as pas| de problème| dans la tête."),
(3827,"ma_t3refch mnin jat l9iSSa. || On ne sait pas| d’où| est venue| l’histoire."),
(8077,"l9eTTa dyali weldat. || 1Ma |0chatte |2a eu des petits."),
(4335,"kan m9elle9 3lik? || Il était| fâché| contre toi ?"),
(2909,"w 2ila n3est, kaykoun 3endi 2a7lam ghariba. || Et| si| je dors,|3,4 je fais|6 d’étranges |5rêves.") if 0 else (10424,"3la_ghefla. || Soudain."),
(6276,"5ayef tkoun hadi hiya nnihaya dyal nwebti daba. || J’ai peur que| ce soit|2,3 -| la fin| de| mon tour| maintenant.".replace("| ce soit|2,3 -| la fin","|1,2,3 ce soit|4 la fin")),
(252,"wayeh, fchkel! kayban liya b7ala lmouter 5aser. || Eh oui,| c’est bizarre !|2,3 On dirait|4 que| le moteur| est en panne."),
(2005,"katban chwiya fchkel, wach nta b5ir? || Tu as l’air| un peu| bizarre,| est-ce que| tu| vas bien ?"),
(9188,"mchit l 2ourouppa merra_we7da. || Je suis allé| en| Europe| une seule fois."),
(9497,"nta wa7ed chchiTan! || Tu| es un| petit diable !"),
(227,"wach mti99en? || Est-ce que| tu es sûr ?"),
(387,"walakin ma_mti99ench anna hadchi kafi. || Mais| je ne suis pas sûr| que| cela| suffise."),
(3355,"ana 5ayef men ddem, ghadi_nes5ef. || J’|ai peur| du| sang,| je vais m’évanouir."),
(9962,"ma_kan5af men 7tta_wa7ed. || Je n’ai peur| de| personne."),
(7217,"ma_tgoulch{ne_dis_pas} hadchi l7tta_wa7ed. || Ne dis| cela| à personne."),
(9458,"7tta_wa7ed ma_kay3ejbou y5elleS DDara2ib. || Personne| n’aime| payer| les impôts."),
(4096,"walakin ma3emmerkoum kanou 3endkoum machakil m3a jjiran l9dam diksa3? || Mais|1,2,3 vous n’avez jamais eu|4 de problèmes| avec|7 les anciens |6voisins|8 à cette époque ?"),
(2027,"ma_t9der 2illa annak tti9 flbennaj. || Tu ne peux|1,2 que|3 faire confiance| à l’anesthésie."),
(2910,"chnou kaytra fhad l2a7lam dyalek? || Que| se passe-t-il| dans|4 tes |3rêves ?"),
(778,"goult rrouz ghi bDDe7k, kount kan9Sed ddisir! || J’ai dit| du riz| juste| pour rire,|4,5 je voulais dire|6 le dessert !"),
(682,"kanDenn kat9Sed lmakla. || Je pense que| tu veux dire| la nourriture."),
(1457,"ach kat9Sed? || Que| veux-tu dire ?"),
(7146,"wach 7ma9iti? || Est-ce que| tu es fou ?"),
]: ec(r,t)

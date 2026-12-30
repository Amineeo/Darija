from u89c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'n:k-devient-t','vocabulaire',"tanDenn, c’est kanDenn avec un t.",p="tanDenn 3endek_SSe77. || Je pense| que tu as raison.",c=["Je pense que tu as raison.","Tu penses que j’ai raison.","Je sais que tu as tort."],b=0)
E(1,'trou',"Compléter : accent",'lahja','vocabulaire',"Tu n’as dit que « bonjour », et on t’a déjà demandé d’où tu viens.",p="3endek lahja zwina. || Tu as|2 un bel|1 accent.",s=1,d=['misaj','Sout'])
E(1,'transformation',"Même phrase, avec ka-",'n:k-devient-t','affixe',"Remets le k- à la place du t-.",p="tanhDer b ddarija. || Je parle| en| darija.",r=["kanhDer b ddarija. || Je parle| en| darija."])
E(1,'ordre',O,'tsennet','ordre',"J’écoute, les gens, dans, le train.",p="kantSennet l nnas f ttran. || J’écoute|1,2 les gens| dans| le train.",o=[[0,3,4,1,2]])
E(1,'association',A,'lahja tanhder ayeh','vocabulaire',"Un message vocal, trois oreilles, cinq mots.",a=[('lahja','accent'),('tanhder','je parle'),('ayeh','oui'),('a1-14-misaj','message'),('b2-83-nout9','prononciation')])
E(1,'trou',"Compléter : oui",'ayeh','vocabulaire',"C’est iyeh, avec une autre voyelle au départ.",p="ayeh, ghadi nji. || Oui,| je vais| venir.",s=0,d=['lla','walou'])
E(1,'trou',"Compléter : tu m’écoutes",'tsennet','personne',"Elle regarde par la fenêtre depuis le début de ton histoire.",p="wach kattSennet liya? || Est-ce que|1,2 tu m’écoutes bien ?",s=1,d=['kantSennet','kaytSennet'])
E(1,'saisie',W,'lahja','vocabulaire',"3endek, lahja, puis zwina.",e="La vendeuse chante ses phrases comme personne. Dis-lui, sans rien acheter : « Tu as un bel accent. »",r=["3endek lahja zwina. || Tu as|2 un bel|1 accent.","llahja dyalek zwina. ||0,1 Ton accent|2 est beau.","3endek wa7ed llahja zwina. || Tu as|3 un joli|1,2 accent.","lahjtek zwina. || Ton accent| est beau."])
E(1,'saisie',W,'n:k-devient-t','affixe',"tanDenn ou kanDenn, puis 3endek SSe77.",e="Ton ami affirme que ce café est trop sucré. Tu en es au quatrième morceau. Reconnais-le : « Je pense que tu as raison. »",r=["tanDenn 3endek_SSe77. || Je pense| que tu as raison.","kanDenn 3endek_SSe77. || Je pense| que tu as raison.","tanDenn belli 3endek_SSe77. || Je pense| que| tu as raison.","kanDenn belli 3endek_SSe77. || Je pense| que| tu as raison."])
E(1,'replique',Q,'tsennet','vocabulaire',"Inviter quelqu’un à tendre l’oreille.",x="Quelqu’un chante, très loin, derrière les dunes. Ton ami mange des chips.",c=[("tSennet! || Écoute bien !",True,"Oui. Il pose le paquet. C’était un âne, mais un âne doué."),("3endek lahja zwina. || Tu as|2 un bel|1 accent.",False,"Il te répond la bouche pleine. L’accent n’y gagne rien."),("zreb! || Dépêche-toi !",False,"Il finit le paquet deux fois plus vite. Le bruit aussi double.")])
E(1,'saisie',R,'ayeh','vocabulaire',"ayeh, puis kanhDer chwiya.",e="Au guichet, l’employée lève un sourcil : « wach kathDer b ddarija? » Réponds : « Oui, je parle un peu. »",r=["ayeh, kanhDer chwiya. || Oui,| je parle| un peu.","iyeh, kanhDer chwiya. || Oui,| je parle| un peu.","ayeh, tanhDer chwiya. || Oui,| je parle| un peu.","iyeh, tanhDer chwiya. || Oui,| je parle| un peu."])
u.lecon(1,"Un t à la place du k","reconnaître un verbe au présent, avec ka- ou avec ta-.",(0,3),['lahja tanhder','tsennet ayeh'],"Quelle lettre change au début de ces verbes ?",'k-devient-t-p-1 k-devient-t-p-3 k-devient-t-p-4',
 ("« tathDer », c’est la même chose que :",["kathDer","heDrat","nhDer"],0,"Le t- remplace le k- du présent."),'k-devient-t',"Inviter à écouter, puis répondre au guichet.")
# 2
E(2,'qcm',C,'m3ach','vocabulaire',"m3ach demande une heure.",p="m3ach katn3es? || À quelle heure| dors-tu ?",c=["Avec qui dors-tu ?","Pourquoi dors-tu ?","À quelle heure dors-tu ?"],b=2)
E(2,'trou',"Compléter : ici",'hnaya','vocabulaire',"hna, avec une petite queue.",p="kidayra lmakla hnaya? || Comment est| la cuisine| ici ?",s=2,d=['anaya','ntaya'])
E(2,'conjugaison',"Conjuguer « bien écouter » au passé, avec « tu »",'tsennet/passe','personne',"« Tu » au passé : -ti. Après ila, la darija met le passé.",v=('tsennet','passe','2sm','affirmatif'),p="ila tSennetti, ghadi tefhem. || Si| tu écoutes bien,| tu vas| comprendre.")
E(2,'ordre',O,'chnahouwa','ordre',"Quel est, le problème, ici.",p="chnahouwa lmouchkil hnaya? || Quel est| le problème| ici ?",o=[])
E(2,'association',A,'m3ach hnaya chnahouwa lahja ayeh','vocabulaire',"Trois questions de plus dans l’oreille.",a=[('m3ach','à quelle heure'),('hnaya','ici'),('chnahouwa','quel est'),('lahja','accent'),('ayeh','oui')])
E(2,'trou',"Compléter : à quelle heure",'m3ach','vocabulaire',"Le bus existe. Il reste à savoir quand.",p="m3ach ghatjiw? || À quelle heure| allez-vous venir ?",s=0,d=['chnahouwa','hnaya'])
E(2,'transformation',"Même phrase, à une femme",'n:mots-rallonges','accord',"nti s’allonge comme les autres, et le verbe prend -i.",p="ntaya, 3lach katzreb? || Toi,| pourquoi| te dépêches-tu ?",r=["ntiya, 3lach katzerbi? || Toi,| pourquoi| te dépêches-tu ?"])
E(2,'saisie',W,'hnaya','ordre',"aji, puis hnaya.",e="Ton petit neveu explore le rayon des verres. Il y a beaucoup de verres. Appelle-le, vite : « Viens ici ! »",r=["aji hnaya! || Viens| ici !","aji hna! || Viens| ici !","aji l hna! || Viens|1,2 ici !","aji l hnaya! || Viens|1,2 ici !"])
E(2,'saisie',W,'m3ach','vocabulaire',"m3ach, puis le verbe « dormir » avec « tu ».",e="Trois heures du matin, et le voisin joue encore du tambour. Demande-lui, par curiosité : « À quelle heure dors-tu ? »",r=["m3ach katn3es? || À quelle heure| dors-tu ?","m3ach tatn3es? || À quelle heure| dors-tu ?","f_ach_men_sa3a katn3es? || À quelle heure| dors-tu ?","f_ach_men_sa3a tatn3es? || À quelle heure| dors-tu ?"])
E(2,'replique',Q,'chnahouwa','vocabulaire',"Demander ce qui ne va pas.",x="Le serveur, le cuisinier et le patron regardent ton assiette. Personne ne parle.",c=[("aji hnaya! || Viens| ici !",False,"Ils sont déjà là. Tous les trois."),("chnahouwa lmouchkil? || Quel est| le problème ?",True,"Oui. C’était l’assiette du chat."),("m3ach katn3es? || À quelle heure| dors-tu ?",False,"Le patron pense que tu cherches une chambre.")])
E(2,'saisie',R,'n:mots-rallonges','vocabulaire',"anaya ou ana, men, puis fransa.",e="Dans le car, la dame te tend une mandarine et une question : « w ntaya, mnin nta? » Réponds : « Moi, je suis de France. »",r=["anaya men fransa. || Moi,| je suis de| France.","ana men fransa. || Moi,| je suis de| France."])
u.lecon(2,"Des mots avec une queue","reconnaître ana, nta et hna quand ils s’allongent.",(4,7),['m3ach hnaya','chnahouwa'],"Quelles syllabes s’ajoutent à la fin ?",'mots-rallonges-p-1 mots-rallonges-p-3 mots-rallonges-p-8',
 ("« anaya » veut dire :",["nous","moi","ici"],1,"ana + ya : toujours « moi »."),'mots-rallonges',"Ne plus chercher anaya dans le dictionnaire.")
# 3
E(3,'qcm',C,'ta-wa7ed','vocabulaire',"ta wa7ed, c’est 7tta wa7ed.",p="ma_kayn ta_wa7ed hna. || Il n’y a| personne| ici.",c=["Il y a quelqu’un ici.","Il n’y a personne ici.","Il n’y a qu’une chose ici."],b=1)
E(3,'trou',"Compléter : seulement",'hir','vocabulaire',"ghir, après une course.",p="hir merra f l3am. || Seulement| une fois| par| an.",s=0,d=['aSlan','m3ach'])
E(3,'conjugaison',"Conjuguer « se dépêcher » au passé, avec « je »",'zreb/passe','personne',"« Je » au passé : -t.",v=('zreb','passe','1s','affirmatif'),p="zrebt, w nsit ssarout. || Je me suis dépêché,| et| j’ai oublié| la clé.")
E(3,'ordre',O,'aslan','ordre',"De toute façon, je ne veux pas, partir.",p="aSlan, ma_bghitch nmchi. || De toute façon,| je ne veux pas| partir.",o=[[1,2,0]])
E(3,'association',A,'hir ta-wa7ed aslan hnaya m3ach','vocabulaire',"La vitesse use les mots comme les semelles.",a=[('hir','seulement'),('ta-wa7ed','personne'),('aslan','de toute façon'),('hnaya','ici'),('m3ach','à quelle heure')])
E(3,'trou',"Compléter : personne",'ta-wa7ed','vocabulaire',"Midi, en août, une rue, un chat. Et encore, le chat rentrait.",p="ma_chaf ta_wa7ed f zzen9a. || Il n’a vu| personne| dans| la rue.",s=1,d=['hir','ta_7aja'])
E(3,'transformation',"Même phrase, à la forme négative",'zreb','negation',"ma devant, -ch à la fin.",p="kayzreb f lheDra. || Il va vite| en| parlant.",r=["ma_kayzrebch f lheDra. || Il ne va pas vite| en| parlant."])
E(3,'saisie',W,'n:mots-raccourcis','negation',"ma kayn, ta wa7ed, puis hna.",e="Tu entres dans la boutique. Un tabouret, un thé qui fume, et le silence. Dis au téléphone : « Il n’y a personne ici. »",r=["ma_kayn ta_wa7ed hna. || Il n’y a| personne| ici.","ma_kayn ta_wa7ed hnaya. || Il n’y a| personne| ici.","ma_kayn 7tta_wa7ed hna. || Il n’y a| personne| ici.","ma_kayn 7tta_wa7ed hnaya. || Il n’y a| personne| ici.","ta_wa7ed ma_kayn hna. ||1 Il n’y a|0 personne|2 ici."])
E(3,'saisie',W,'hir','vocabulaire',"hir ou ghir, chwiya, puis 3afak.",e="Le couscous arrive, haut comme une dune. Lève la main avant la cuillère : « Juste un peu, s’il te plaît. »",r=["hir chwiya, 3afak. || Juste| un peu,| s’il te plaît.","ghir chwiya, 3afak. || Juste| un peu,| s’il te plaît.","3afak, hir chwiya. || S’il te plaît,| juste| un peu.","3afak, ghir chwiya. || S’il te plaît,| juste| un peu.","ghi chwiya, 3afak. || Juste| un peu,| s’il te plaît."])
E(3,'replique',Q,'zreb','vocabulaire',"Presser un ami.",x="Le train siffle. Ton ami choisit encore entre deux paquets de graines.",c=[("aSlan, ma_bghitch nmchi. || De toute façon,| je ne veux pas| partir.",False,"Alors il ouvre les deux paquets, et s’assied."),("ma_kayn ta_wa7ed hna. || Il n’y a| personne| ici.",False,"Le vendeur se vexe. Le train s’en va."),("zreb, ttran ghadi ymchi! || Dépêche-toi,| le train| va| partir !",True,"Oui. Il prend les deux paquets et court avec.")])
E(3,'saisie',R,'ta-wa7ed','negation',"ma cheft, ta wa7ed, puis f zzen9a.",e="Le facteur a perdu son vélo, et il t’interroge : « chkoun chefti f zzen9a? » Réponds : « Je n’ai vu personne dans la rue. »",r=["ma_cheft ta_wa7ed f zzen9a. || Je n’ai vu| personne| dans| la rue.","ma_cheft 7tta_wa7ed f zzen9a. || Je n’ai vu| personne| dans| la rue."])
u.lecon(3,"Les mots avalés","retrouver un mot dont le début a disparu.",(8,12),['aslan hir','ta-wa7ed zreb'],"Que manque-t-il au début de ces petits mots ?",'mots-raccourcis-p-1 mots-raccourcis-p-2 mots-raccourcis-p-6',
 ("« ghanji » est la forme rapide de :",["ghir nji","ghadi nji","ghali nji"],1,"ghadi se réduit à gha-, collé au verbe."),'mots-raccourcis',"Presser un ami, puis répondre au facteur.")
# 4
E(4,'qcm',C,'tayballiya','vocabulaire',"tayballiya, c’est kayban liya.",p="tayballiya ghadi nmchi. || Il me semble que| je vais| partir.",c=["Il me semble que je vais partir.","Il me dit de partir.","Il va partir avec moi."],b=0)
E(4,'trou',"Compléter : de quoi",'3layach','vocabulaire',"Il parle depuis une heure. Il serait temps de connaître le sujet.",p="3layach kathDer? || De quoi| parles-tu ?",s=0,d=['m3ach','chnahouwa'])
E(4,'transformation',"Même phrase, avec la forme lente",'n:mots-raccourcis','affixe',"gha- redevient un mot entier, devant le verbe.",p="ghanji m3a l5emsa. || Je vais venir| vers| cinq heures.",r=["ghadi_nji m3a l5emsa. || Je vais venir| vers| cinq heures."])
E(4,'ordre',O,'7erf','ordre',"Il manque, une lettre, dans, ce, mot.",p="na9eS 7erf f had lkelma. || Il manque| une lettre| dans| ce| mot.",o=[[2,3,4,0,1]])
E(4,'association',A,'7erf kelma-b-kelma tayballiya 3layach ta-wa7ed','vocabulaire',"Trier ce qui reste après une phrase trop rapide.",a=[('7erf','lettre'),('kelma-b-kelma','mot à mot'),('tayballiya','il me semble'),('3layach','de quoi'),('ta-wa7ed','personne')])
E(4,'trou',"Compléter : mot à mot",'kelma-b-kelma','vocabulaire',"Il a dicté l’adresse d’un seul souffle. Redemande, en tranches.",p="goulha liya kelma_b_kelma. ||0,1 Dis-le-moi|2 mot à mot.",s=2,d=['tayballiya','3layach'])
E(4,'trou',"Compléter : les lettres",'7erf','accord',"Au pluriel. Il en manque la moitié, et c’est la bonne moitié.",p="hada kaybla3 l7rouf kamlin! || Celui-là| avale|3 toutes|2 les lettres !",s=2,d=['l7erf','lkelma'])
E(4,'saisie',W,'3layach','vocabulaire',"3layach, puis le verbe « parler » avec « tu ».",e="Ton oncle dit « lui », « là-bas » et « la chose », avec un air grave. Interromps-le doucement : « De quoi parles-tu ? »",r=["3layach kathDer? || De quoi| parles-tu ?","3layach tathDer? || De quoi| parles-tu ?","3la_ach kathDer? || De quoi| parles-tu ?","3la_ach tathDer? || De quoi| parles-tu ?","3layach katdwi? || De quoi| parles-tu ?"])
E(4,'saisie',W,'kelma-b-kelma','vocabulaire',"goulha liya, puis kelma b kelma.",e="Le voisin t’a donné le mot de passe du wifi : vingt lettres, une seconde. Prends un stylo : « Dis-le-moi mot à mot. »",r=["goulha liya kelma_b_kelma. ||0,1 Dis-le-moi|2 mot à mot.","3afak, goulha liya kelma_b_kelma. || S’il te plaît,|1,2 dis-le-moi|3 mot à mot.","goulha kelma_b_kelma. || Dis-le| mot à mot."])
E(4,'replique',Q,'tayballiya','vocabulaire',"Donner une impression, sans en être sûr.",x="Le ciel est noir, le vent se lève, et ton hôte sort les chaises dans le jardin.",c=[("3layach kathDer? || De quoi| parles-tu ?",False,"Il n’a rien dit. Il installe déjà la nappe."),("tayballiya ghadi tTi7 chchta. || Il me semble|1,2,3 qu’il va pleuvoir.",True,"Oui. Il regarde le ciel, puis le tajine, et rentre le tajine."),("na9eS 7erf f had lkelma. || Il manque| une lettre| dans| ce| mot.",False,"Quel mot ? La nappe s’envole pendant qu’il réfléchit.")])
E(4,'saisie',R,'tayballiya','vocabulaire',"tayballiya, nsit, puis ssarout.",e="Devant la porte, tu fouilles tes poches une troisième fois. « chnou lmouchkil? » Réponds : « Il me semble que j’ai oublié la clé. »",r=["tayballiya nsit ssarout. || Il me semble que| j’ai oublié| la clé.","kayban_liya nsit ssarout. || Il me semble que| j’ai oublié| la clé.","kayballiya nsit ssarout. || Il me semble que| j’ai oublié| la clé.","tanDenn nsit ssarout. || Je pense| que j’ai oublié| la clé.","kanDenn nsit ssarout. || Je pense| que j’ai oublié| la clé."])
u.lecon(4,"Mot à mot","faire ralentir quelqu’un et recoller les morceaux.",(13,16),['7erf kelma-b-kelma','tayballiya 3layach'],"Où est la coupure entre les deux mots collés ?",'mots-raccourcis-p-4 mots-raccourcis-p-9 mots-raccourcis-p-10',
 ("« 3layach » vient de :",["3lach","3la ach","3la ayeh"],1,"« Sur quoi », en un seul mot."),'mots-raccourcis',"Donner une impression : la pluie, la clé.")
# 5
E(5,'qcm',C,'mnin-quand','vocabulaire',"Pas de question ici : mnin veut dire « quand ».",p="mnin_kaysket, kayfekker. || Quand il se tait,| il réfléchit.",c=["D’où vient ce silence ?","Il se tait, puis il part.","Quand il se tait, il réfléchit."],b=2)
E(5,'trou',"Compléter : eh oui",'wayeh','vocabulaire',"ayeh, avec un petit élan devant.",p="wayeh, 3endek_SSe77. || Eh oui,| tu as raison.",s=0,d=['3layach','aSlan'])
E(5,'trou',"Compléter : chez lui",'f7alou','accord',"Le thé est fini, la nuit est tombée, l’âne connaît le chemin.",p="l3essas mcha f7alou. || Le gardien| est parti| chez lui.",s=2,d=['f7ali','f7alek'])
E(5,'ordre',O,'n:mots-rallonges','ordre',"De toute façon, moi, je ne veux pas.",p="aSlan, anaya ma_bghitch. || De toute façon,| moi,| je ne veux pas.",o=[[0,2,1],[1,0,2],[1,2,0]])
E(5,'association',A,'wayeh mnin-quand f7alou kelma-b-kelma tanhder','vocabulaire',"Dernière oreille avant de rentrer.",a=[('wayeh','eh oui'),('mnin-quand','quand'),('f7alou','chez lui'),('kelma-b-kelma','mot à mot'),('tanhder','je parle')])
E(5,'trou',"Compléter : chez nous",'f7alou','accord',"« Nous » : -na à la fin.",p="ghanmchiw f7alna. || Nous allons rentrer| chez nous.",s=1,d=['f7alou','f7alha'])
E(5,'transformation',"Même phrase, une femme (hiya)",'f7alou','accord',"Le verbe et la fin de f7alou changent tous les deux.",p="houwa mcha f7alou. || Il| est parti| chez lui.",r=["hiya mchat f7alha. || Elle| est partie| chez elle."])
E(5,'saisie',W,'wayeh','vocabulaire',"wayeh, puis 3endek SSe77.",e="Ton voisin l’avait dit : ce raccourci n’en est pas un. Deux heures plus tard, admets-le : « Eh oui, tu as raison. »",r=["wayeh, 3endek_SSe77. || Eh oui,| tu as raison.","ayeh, 3endek_SSe77. || Oui,| tu as raison.","iyeh, 3endek_SSe77. || Oui,| tu as raison."])
E(5,'saisie',W,'n:k-devient-t','vocabulaire',"kansme3 ou tansme3, lb7er, men, puis hna.",e="Une petite chambre, une fenêtre cassée, et pourtant tu souris. Dis pourquoi : « J’entends la mer d’ici. »",r=["kansme3 lb7er men hna. || J’entends| la mer| d’| ici.","tansme3 lb7er men hna. || J’entends| la mer| d’| ici.","kansme3 lb7er men hnaya. || J’entends| la mer| d’| ici.","tansme3 lb7er men hnaya. || J’entends| la mer| d’| ici."])
E(5,'replique',Q,'n:mots-raccourcis','vocabulaire',"Annoncer que l’on rentre.",x="Une heure du matin, chez des amis. Leur bébé dort, leur chat dort, et eux aussi, assis.",c=[("ghanmchiw f7alna. || Nous allons rentrer| chez nous.",True,"Oui. Un « déjà ? » poli, et la lumière s’éteint derrière vous."),("sir_f7alek! || Va-t’en !",False,"C’est chez eux. Ils hésitent, et cherchent leurs chaussures."),("m3ach ghatjiw? || À quelle heure| allez-vous venir ?",False,"Ils sont là depuis hier. C’est leur canapé.")])
E(5,'saisie',R,'f7alou','accord',"lla, ghanmchi, puis f7ali.",e="La fête repart, quelqu’un a trouvé un tambour. « wach ghadi tb9a m3ana? » Réponds : « Non, je vais rentrer chez moi. »",r=["lla, ghanmchi f7ali. || Non,| je vais rentrer| chez moi.","lla, ghadi_nmchi f7ali. || Non,| je vais rentrer| chez moi.","lla, ghadi f7ali. || Non,| je rentre| chez moi."])
u.lecon(5,"C’est qui, celui-là ?","suivre une conversation rapide jusqu’à la chute.",(17,20),['wayeh mnin-quand','f7alou'],"Quels mots de ce cours reconnais-tu, un peu déguisés ?",'k-devient-t-p-9 k-devient-t-p-11 mots-rallonges-p-6',
 ("Dans une phrase sans question, « mnin » peut vouloir dire :",["où","qui","quand"],2,"Comme melli : mnin jit, « quand je suis arrivé »."),'k-devient-t',"Tout comprendre, sauf pourquoi Brahim n’a pas d’accent.",True)
ec=u.ec
for r,t in [
(20,"tanhDer 3la merrakch. || Je parle| de| Marrakech."),
(169,"wach tanhDerou 3la ssiyasa lbriTaniya wella lfaransiya? || Est-ce que| nous parlons| de| la politique| britannique| ou| française ?"),
(30,"tan9tare7 annak tsme3 kter w thDer 9ell. || Je propose| que tu| écoutes| plus| et| que tu parles| moins."),
(216,"hadchi tay5le3! || Ça| fait peur !"),
(5,"tayballiya ghanmchi. || Il me semble que| je vais partir."),
(995,"tayballiya ana houwa lli 5aSSni nmchi! || Il me semble que|1,2,3 c’est moi qui|4 dois|5 partir !"),
(476,"hir_merra_merra. || Juste de temps en temps."),
(414,"hir n5erjou men ssansour, ghantwaSlou m3ahoum. || Dès que|1 nous sortirons| de| l’ascenseur,|4,5 nous les contacterons."),
(11628,"ma_kayn ta_wa7ed hna. || Il n’y a| personne| ici."),
(7018,"m3ach tghedditi? || À quelle heure| as-tu déjeuné ?"),
(7030,"m3ach katn3es? || À quelle heure| dors-tu ?"),
(1623,"w kidayra l2oumour hnaya? || Et| comment vont| les choses| ici ?"),
(3779,"w 3layach ktebti? || Et| sur quoi| as-tu écrit ?"),
(2829,"3layach tathDer? || De quoi| parles-tu ?"),
(12010,"chnahouwa a7sen new3 dyal ktab bnnisba lik? || Quel est| le meilleur| genre| de| livre|5,6 pour toi ?"),
(731,"ayeh, Teb3an. || Oui,| bien sûr."),
(1489,"ssalam, ayeh, lyoum ljew zwin. || Bonjour,| oui,| aujourd’hui| le temps| est beau."),
(686,"wayeh, 3endek_SSe77. || Eh oui,| tu as raison."),
(4235,"aSlan ma_3emmerhoum 3ejbouni l2aflam lfaransiya. || De toute façon,|1,2 ils ne m’ont jamais plu,| les films| français."),
(4440,"aSlan, lbeTT kayakoul koul nhar! || De toute façon,| les canards| mangent|3,4 tous les jours !"),
(3292,"mnin_Dert, ma_3reft 7tta_7aja. || Quand je me suis retourné,|1,2 je n’ai rien reconnu."),
(4873,"n9der nzid chi jghmat men_be3d, mnin yjiw S7abi. || Je peux| ajouter| quelques| gorgées| ensuite,| quand| viendront| mes amis."),
(1856,"walakin 5aSSna, f lghalib, nrej3ou f7alna. || Mais| il faut,|2,3 sans doute,| que nous rentrions| chez nous."),
(502,"5aSSna nrej3ou f7alna b lme39oul. || Il faut| que nous rentrions| chez nous|3,4 pour de bon."),
(7148,"sir_f7alek. || Va-t’en."),
(120,"tan5dem bezzaf, dakchi lli tay5ellini ndir 5demti mezyan. || Je travaille| beaucoup,| c’est ce| qui| me permet de| faire|7 bien|6 mon travail."),
]: ec(r,t)

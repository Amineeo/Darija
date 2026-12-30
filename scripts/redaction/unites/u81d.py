from u81c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'sa9ya','vocabulaire',"ssa9ya : la rigole ; katdouz : passe.",p="ssa9ya katdouz 7da ddar. || La rigole| passe| près de| la maison.",c=["La maison n’a plus d’eau.","La rigole passe près de la maison.","Le puits est derrière la maison."],b=1)
E(1,'trou',"Compléter : le verger",'jnan','vocabulaire',"On y entre pour dire bonjour, on en sort avec un panier.",p="jjnan dyal jeddi kbir. || Le verger| de| mon grand-père| est grand.",s=0,d=['ssa9ya','ttrab'])
E(1,'conjugaison',"Conjuguer « arroser » au présent, avec « je »",'s9a/present','personne',"kan- au début, -i à la fin.",v=('s9a','present','1s','affirmatif'),p="kans9i jjnan f l3chiya. || J’arrose| le verger| le| soir.")
E(1,'ordre',O,'n:attendre-que','ordre',"J’attends, puis la chose, puis le verbe court.",p="kantsenna lma yji. || J’attends que| l’eau| arrive.",o=[])
E(1,'association',A,'jnan sa9ya trab n5el a2-34-bir','vocabulaire',"Tout ce qu’il faut pour une oasis. Presque.",a=[('jnan','verger'),('sa9ya','rigole d’irrigation'),('trab','terre, poussière'),('n5el','palmiers'),('a2-34-bir','puits')])
E(1,'trou',"Compléter : la terre",'trab','vocabulaire',"Elle entre dans la maison sans frapper.",p="SebbaTi 3amer b ttrab. || Mes chaussures| sont pleines| de| terre.",s=3,d=['nn5el','jjnan'])
E(1,'trou',"Compléter : les palmiers",'n5el','vocabulaire',"Le parasol des oasis.",p="te7t nn5el, ljew{l’air} bared. || Sous| les palmiers,| l’air| est frais.",s=1,d=['ssa9ya','ttrab'])
E(1,'saisie',W,'sa9ya','vocabulaire',"ssa9ya, puis 5awya.",e="Tu soulèves la petite porte de terre, et rien ne vient. Écris : « La rigole est vide. » (vide : 5awya)",r=["ssa9ya 5awya. || La rigole| est vide."])
E(1,'saisie',W,'n:attendre-que','temps',"kantsennaw, chchta, puis le verbe court : tTi7.",e="Tout le village regarde le ciel. Explique à un visiteur : « Nous attendons que la pluie tombe. » (tomber : tTi7)",r=["kantsennaw chchta tTi7. || Nous attendons que| la pluie| tombe.","7na kantsennaw chchta tTi7. || Nous,| nous attendons que| la pluie| tombe."])
E(1,'replique',Q,'s9a','vocabulaire',"Savoir quand arroser.",x="Midi, quarante degrés. Ton cousin de la ville attrape le tuyau, plein de bonne volonté.",c=[("ma_ts9ich{n’arrose_pas} daba, SSehd bezzaf! || N’arrose pas| maintenant,|3 il fait trop|2 chaud !",True,"Oui. À midi, l’eau s’évapore avant d’avoir dit bonjour."),("ssa9ya katdouz 7da ddar. || La rigole| passe| près de| la maison.",False,"C’est vrai, mais il a déjà ouvert l’eau."),("jjnan dyal jeddi kbir. || Le verger| de| mon grand-père| est grand.",False,"Il va croire que tu l’encourages.")])
E(1,'saisie',R,'s9a','vocabulaire',"kans9i, puis jjnan.",e="La voisine se penche par-dessus le mur : « chnou kaddir? » Réponds : « J’arrose le verger. »",r=["kans9i jjnan. || J’arrose| le verger.","ana kans9i jjnan. || Moi,| j’arrose| le verger."])
u.lecon(1,"L’eau arrive à quatre heures","parler d’un verger, et dire ce que j’attends.",(0,3),['jnan s9a sa9ya','trab n5el'],"Dans ces phrases, y a-t-il un mot entre « j’attends » et la chose attendue ?",'attendre-que-p-1 attendre-que-p-3 attendre-que-p-6',
 ("« J’attends que l’eau arrive » se dit :",["kantsenna belli lma yji","kantsenna lma yji","kantsenna lma kayji"],1,"La chose suit directement, puis le verbe court : yji."),'attendre-que',"Dire à un voisin ce que tu attends aujourd’hui.")
# 2
E(2,'qcm',C,'ghella','vocabulaire',"lghella : la récolte ; had l3am : cette année.",p="lghella mezyana had l3am. || La récolte| est bonne| cette| année.",c=["La terre est chère cette année.","La saison a été courte.","La récolte est bonne cette année."],b=2)
E(2,'trou',"Compléter : les graines",'zerri3a','vocabulaire',"Un verger entier, dans la poche.",p="chrit zzerri3a men ssou9. || J’ai acheté| les graines| au| marché.",s=1,d=['lghella','lmousem'])
E(2,'transformation',"Même phrase, pour les petits pois",'n:c-est-la-saison','accord',"jjelbana est féminin : hadi, et we9tha.",p="l3neb, hada we9tou. || Le raisin,|1,2 c’est la saison.",r=["jjelbana, hadi we9tha. || Les petits pois,|1,2 c’est la saison."])
E(2,'ordre',O,'7sad','ordre',"Pendant quoi, puis qui, puis le verbe.",p="f l7Sad, l3a2ila kamla kat5dem. || Pendant| la moisson,| la famille| entière| travaille.",o=[[2,3,4,0,1]])
E(2,'association',A,'7sad ghella zerri3a mousem a2-34-gme7','vocabulaire',"De la poche au grenier, en cinq mots.",a=[('7sad','moisson'),('ghella','récolte'),('zerri3a','graines'),('mousem','saison'),('a2-34-gme7','blé')])
E(2,'trou',"Compléter : la saison",'mousem','vocabulaire',"Elle a sa date, et rarement la bonne.",p="lmousem kaybda m3a chchta. || La saison| commence| avec| la pluie.",s=0,d=['zzerri3a','lghella'])
E(2,'conjugaison',"Conjuguer « moissonner » au passé, avec « nous »",'7sed/passe','personne',"« Nous » au passé : -na.",v=('7sed','passe','1p','affirmatif'),p="7Sedna lgme7 f telt_iyam. || Nous avons moissonné| le blé| en| trois jours.")
E(2,'saisie',W,'n:c-est-la-saison','vocabulaire',"hada, we9t, puis l7Sad.",e="Cinq heures du matin, tout le monde est debout sauf ton neveu. Secoue-le : « C’est le moment de la moisson ! »",r=["hada we9t l7Sad! || C’est| le moment de| la moisson !"])
E(2,'saisie',W,'ghella','vocabulaire',"lghella, mezyana, puis had l3am.",e="Les sacs ne tiennent plus dans la remise. Écris à ta sœur : « La récolte est bonne cette année. »",r=["lghella mezyana had l3am. || La récolte| est bonne| cette| année.","had l3am, lghella mezyana. || Cette| année,| la récolte| est bonne."])
E(2,'replique',Q,'mousem','vocabulaire',"Refuser un achat qui n’a pas de goût.",x="En plein mois de janvier, le marchand te tend une pastèque pâle, au prix d’un repas pour deux.",c=[("hada we9t l7Sad. || C’est| le moment de| la moisson.",False,"En janvier ? Le blé sort à peine de terre."),("choukran, hada machi we9tou. || Merci,|1,2,3 ce n’est pas la saison.",True,"Oui. Poli, exact, et ton portefeuille respire."),("chrit zzerri3a men ssou9. || J’ai acheté| les graines| au| marché.",False,"Il va te proposer la terre avec.")])
E(2,'saisie',R,'7sed','temps',"ghadi n7eSdou, puis chchher jjay.",e="Un ami veut venir aider : « imta ghadi t7eSdou lgme7? » Réponds : « Nous allons le faire le mois prochain » avec le verbe moissonner : « Nous allons moissonner le mois prochain. »",r=["ghadi n7eSdou chchher jjay. ||0,1 Nous allons moissonner| le mois| prochain.","chchher jjay, ghadi n7eSdou. || Le mois| prochain,|2,3 nous allons moissonner.","ghadi n7eSdou lgme7 chchher jjay. ||0,1 Nous allons moissonner| le blé| le mois| prochain."])
u.lecon(2,"Le bon moment","dire si c’est la saison, ou pas encore.",(4,7),['7sad 7sed mousem','zerri3a ghella'],"Quand dit-on hada we9tou, et quand dit-on hadi we9tha ?",'c-est-la-saison-p-2 c-est-la-saison-p-4 c-est-la-saison-p-5',
 ("On te propose des petits pois en pleine saison. Tu dis :",["jjelbana, hada we9tou","jjelbana, hadi machi we9tha","jjelbana, hadi we9tha"],2,"jjelbana est féminin : hadi we9tha."),'c-est-la-saison',"Expliquer ce que l’on récolte en ce moment chez toi.")
# 3
E(3,'qcm',C,'bger','vocabulaire',"kaybred l7al : le temps se rafraîchit.",p="lbger kayakoul melli kaybred l7al. || Les vaches| mangent| quand|4 le temps|3 se rafraîchit.",c=["Les vaches mangent quand il fait plus frais.","Les vaches n’aiment pas la pluie.","Les vaches dorment quand il fait froid."],b=0)
E(3,'trou',"Compléter : les bêtes",'bhayem','vocabulaire',"Elles sortent avant toi, et sans café.",p="lbhayem kay5erjou f SSba7. || Les bêtes| sortent| le| matin.",s=0,d=['lwra9','ddra'])
E(3,'trou',"Compléter : le maïs",'dra','vocabulaire',"Il aime avoir les pieds dans l’eau.",p="zre3na ddra 7da ssa9ya. || Nous avons semé| le maïs| près de| la rigole.",s=1,d=['lbger','lwra9'])
E(3,'ordre',O,'yabes','ordre',"Le constat d’abord, le conseil ensuite.",p="l5oubz yabes, 3Tih l lbhayem. || Le pain| est sec,| donne-le| aux| bêtes.",o=[])
E(3,'association',A,'bhayem bger dra wra9 yabes','vocabulaire',"Le menu du soir, côté étable.",a=[('bhayem','bétail'),('bger','vaches'),('dra','maïs'),('wra9','feuilles'),('yabes','sec')])
E(3,'trou',"Compléter : les feuilles",'wra9','vocabulaire',"En automne, elles démissionnent toutes ensemble.",p="lwra9 dyal chchjer kayTi7ou f l5rif. || Les feuilles| des| arbres| tombent| en| automne.",s=0,d=['lbhayem','ddra'])
E(3,'transformation',"Même phrase, pour la terre",'yabes','accord',"larD est féminin : yabsa.",p="l5oubz yabes. || Le pain| est sec.",r=["larD yabsa. || La terre| est sèche."])
E(3,'saisie',W,'n:attendre-que','vocabulaire',"lbger, kaytsenna, lbab, puis yt7ell.",e="Dix vaches, immobiles, fixent la même planche. Explique : « Les vaches attendent que la porte s’ouvre. » (s’ouvrir : yt7ell ; en darija, lbger se dit au singulier)",r=["lbger kaytsenna lbab yt7ell. || Les vaches| attendent que| la porte| s’ouvre.","lbger kaytsennaw lbab yt7ell. || Les vaches| attendent que| la porte| s’ouvre."])
E(3,'saisie',W,'dra','vocabulaire',"zre3na, ddra, 7da, puis ssa9ya.",e="Ton frère cherche où marcher sans rien écraser. Préviens-le : « Nous avons semé le maïs près de la rigole. » (nous avons semé : zre3na)",r=["zre3na ddra 7da ssa9ya. || Nous avons semé| le maïs| près de| la rigole."])
E(3,'replique',Q,'yabes','vocabulaire',"Ne rien jeter, comme au village.",x="Après le repas, il reste un demi-pain dur comme une brique. Ton hôte cherche des yeux la poubelle, puis te regarde.",c=[("lwra9 kayTi7ou f l5rif. || Les feuilles| tombent| en| automne.",False,"Poétique. Mais le pain est toujours là."),("7na f l7Sad. || Nous| sommes en pleine| moisson.",False,"Raison de plus pour ne pas gaspiller de blé."),("3Tih l lbhayem! || Donne-le| aux| bêtes !",True,"Oui. Le pain ne se jette pas, et les bêtes sont d’accord.")])
E(3,'saisie',R,'bger','vocabulaire',"bghit, lbger, yakoul, puis ddra.",e="On te demande : « l chkoun had ddra? » Réponds : « Aux vaches. »",r=["l lbger. || Aux| vaches.","had ddra l lbger. || Ce| maïs| est pour| les vaches.","hadi l lbger. || C’est| pour| les vaches."])
u.lecon(3,"La vache a parlé","parler des bêtes et de ce qu’on leur donne.",(8,9),['bhayem bger','dra wra9 yabes'],"Le verbe s’accorde-t-il avec « j’attends », ou avec la chose attendue ?",'attendre-que-p-2 attendre-que-p-4 attendre-que-p-9',
 ("« Je veux que cet arbre grandisse » se dit :",["bghit had chchejra tekber","bghit had chchejra nekber","bghit belli had chchejra tekber"],0,"chchejra est féminin : tekber. Et rien entre bghit et la chose."),'attendre-que',"Dire ce que chaque animal de la ferme attend.")
# 4
E(4,'qcm',C,'bio','vocabulaire',"ghalya chwiya : un peu chers.",p="l5ouDra byou ghalya chwiya. || Les légumes| bio|3 sont un peu|2 chers.",c=["Les légumes sont tous bio.","Les légumes bio sont un peu chers.","Il y a peu de légumes bio."],b=1)
E(4,'trou',"Compléter : le poivron",'felfla','vocabulaire',"Vert au début, rouge de fierté ensuite.",p="3Tini kilou dyal lfelfla l5eDra. || Donne-moi| un kilo| de| poivrons| verts.",s=3,d=['l3neb','jjelbana'])
E(4,'transformation',"Même idée, avec « à force de »",'n:a-force-de','vocabulaire',"men ktert, puis la cause, puis la conséquence.",p="kayn SSehd bezzaf. l5ouDra yebsat. || Il y a|2 beaucoup de|1 chaleur.| Les légumes| ont séché.",r=["men_ktert SSehd, l5ouDra yebsat. || À force de| chaleur,| les légumes| ont séché.","l5ouDra yebsat men_ktert SSehd. || Les légumes| ont séché| à force de| chaleur."])
E(4,'ordre',O,'n:a-force-de','ordre',"La cause d’abord, la catastrophe ensuite.",p="men_ktert ma s9a, lma d5el{est_entré_(l’eau_est_au_masculin)} l ddar! || À force d’|1,2 arroser,| l’eau| est entrée| dans| la maison !",o=[])
E(4,'association',A,'felfla jelbana 3neb bio a1-04-5odra','vocabulaire',"Le panier d’Idir.",a=[('felfla','poivron'),('jelbana','petits pois'),('3neb','raisin'),('bio','biologique'),('a1-04-5odra','légumes')])
E(4,'trou',"Compléter : les petits pois",'jelbana','vocabulaire',"Une heure à les écosser, dix minutes à les manger.",p="Tajin b jjelbana w l9ou9. || Un tajine| aux| petits pois| et| aux artichauts.",s=2,d=['l3neb','lfelfla'])
E(4,'trou',"Compléter : le raisin",'3neb','vocabulaire',"On en goûte un grain. Puis un autre, pour vérifier.",p="l3neb 7lou had simana. || Le raisin| est sucré| cette| semaine.",s=0,d=['jjelbana','lghella'])
E(4,'saisie',W,'felfla','vocabulaire',"3Tini, kilou, dyal, puis lfelfla.",e="C’est ton tour, au marché, et tout le monde attend. Demande : « Donne-moi un kilo de poivrons. » (donne-moi : 3Tini)",r=["3Tini kilou dyal lfelfla. || Donne-moi| un kilo| de| poivrons.","3Tini wa7ed lkilou dyal lfelfla. || Donne-moi|1,2 un kilo| de| poivrons."])
E(4,'saisie',W,'n:a-force-de','vocabulaire',"men ktert, l3ya, n3est, f, jjnan.",e="On t’a cherché toute la soirée. Avoue : « À force de fatigue, j’ai dormi dans le verger. » (la fatigue : l3ya ; j’ai dormi : n3est)",r=["men_ktert l3ya, n3est f jjnan. || À force de| fatigue,| j’ai dormi| dans| le verger.","n3est f jjnan men_ktert l3ya. || J’ai dormi| dans| le verger| à force de| fatigue."])
E(4,'replique',Q,'bio','vocabulaire',"Poser la bonne question à un vendeur.",x="Les tomates brillent tellement que tu vois ton visage dedans. Le vendeur sourit : « Tout vient de chez moi. »",c=[("l3neb 7lou had simana. || Le raisin| est sucré| cette| semaine.",False,"Il n’en vend pas."),("wach had l5ouDra byou? || Est-ce que| ces| légumes| sont bio ?",True,"Oui. Une question simple. Regarde bien ses yeux pendant la réponse."),("men_ktert SSehd, l5ouDra yebsat. || À force de| chaleur,| les légumes| ont séché.",False,"Au contraire : ils brillent un peu trop.")])
E(4,'saisie',R,'3neb','vocabulaire',"l3neb, 7lou, puis bezzaf.",e="Le marchand te tend une grappe : « kif jak l3neb? » Réponds : « Le raisin est très sucré ! » (sucré : 7lou)",r=["l3neb 7lou bezzaf! || Le raisin| est sucré,| très !","7lou bezzaf! ||1 Très|0 sucré !"])
u.lecon(4,"Bio, ou presque","acheter des légumes, et dire ce qui arrive quand on exagère.",(10,14),['bio felfla','jelbana 3neb'],"Qu’ajoute-t-on après men ktert quand un verbe suit ?",'a-force-de-p-1 a-force-de-p-4 a-force-de-p-9',
 ("« À force d’arroser » se dit :",["men ktert s9a","ma men ktert s9a","men ktert ma s9a"],2,"Devant un verbe : men ktert ma."),'a-force-de',"Raconter une petite catastrophe causée par trop de zèle.")
# 5
E(5,'qcm',C,'mouzari3','vocabulaire',"kaytsennaw : attendent.",p="lmouzari3in kaytsennaw chchta. || Les agriculteurs| attendent| la pluie.",c=["Les agriculteurs attendent la pluie.","Les agriculteurs vendent leurs terres.","La pluie a abîmé la récolte."],b=0)
E(5,'trou',"Compléter : l’agriculture",'fila7a','vocabulaire',"Un métier où le patron, c’est le ciel.",p="lfila7a l7erfa dyal l3a2ila. || L’agriculture| est le métier| de| la famille.",s=0,d=['lmechmach','lfa2iD'])
E(5,'trou',"Compléter : le surplus",'fa2id','vocabulaire',"Ce qui reste quand toute la famille a mangé, voisins compris.",p="kanbi3ou lfa2iD f ssou9. || Nous vendons| le surplus| au| marché.",s=1,d=['lfila7a','ttrab'])
E(5,'ordre',O,'n:a-force-de','ordre',"La cause, puis la conséquence.",p="men_ktert lghella, ma_l9inach fin n7eTTouha. || Tellement il y a de| récolte,| nous n’avons pas trouvé| où| la mettre.",o=[[2,3,4,0,1]])
E(5,'association',A,'fila7a mouzari3 mechmach fa2id a2-34-fella7','vocabulaire',"Du journal au panier.",a=[('fila7a','agriculture'),('mouzari3','exploitant agricole'),('mechmach','abricot'),('fa2id','surplus'),('a2-34-fella7','paysan')])
E(5,'trou',"Compléter : les abricots",'mechmach','vocabulaire',"Trois semaines par an, et tout le monde fait de la confiture.",p="lmechmach Tab hadi youmayn. || Les abricots| sont mûrs| depuis| deux jours.",s=0,d=['lmouzari3in','lfa2iD'])
E(5,'conjugaison',"Conjuguer « moissonner » au présent, avec « ils »",'7sed/present','personne',"kay- au début, -ou à la fin.",v=('7sed','present','3p','affirmatif'),p="kay7eSdou men SSba7 7tta{jusque#preposition-} l l3chiya. || Ils moissonnent| du| matin|3,4 au| soir.")
E(5,'saisie',W,'mechmach','accord',"lmechmach, hada, puis we9tou.",e="Juin. Les branches touchent le sol. Annonce au téléphone : « Les abricots, c’est la saison ! »",r=["lmechmach, hada we9tou! || Les abricots,|1,2 c’est la saison !","hada we9t lmechmach! || C’est| la saison des| abricots !"])
E(5,'saisie',W,'fa2id','vocabulaire',"kanbi3ou, lfa2iD, f, puis ssou9.",e="Une journaliste demande ce que vous faites de tout ça. Réponds : « Nous vendons le surplus au marché. » (nous vendons : kanbi3ou)",r=["kanbi3ou lfa2iD f ssou9. || Nous vendons| le surplus| au| marché.","7na kanbi3ou lfa2iD f ssou9. || Nous,| nous vendons| le surplus| au| marché."])
E(5,'replique',Q,'fila7a','vocabulaire',"Parler d’un métier avec respect.",x="Au dîner, un invité lance : « L’agriculture, ce n’est pas compliqué, on attend. » L’oncle Moha pose sa fourchette.",c=[("bSSe7, sahla. || C’est vrai,| c’est facile.",False,"L’oncle Moha te regarde, maintenant. Longtemps."),("lfa2iD f ssou9. || Le surplus| est au| marché.",False,"Hors sujet, mais tu gagnes trois secondes."),("lfila7a 5edma S3iba. aji t7Sed m3ana! || L’agriculture| est un travail| difficile.| Viens| moissonner| avec nous !",True,"Oui. Rendez-vous à cinq heures. On verra s’il attend.")])
E(5,'saisie',R,'n:a-force-de','vocabulaire',"men ktert, chchta, puis TTri9 mesdouda.",e="Ton amie s’inquiète : « 3lach t3eTTelti? » Réponds : « Tellement il y a de pluie, la route est bloquée. » (bloquée : mesdouda)",r=["men_ktert chchta, TTri9 mesdouda. || Tellement il y a de| pluie,| la route| est bloquée.","TTri9 mesdouda men_ktert chchta. || La route| est bloquée| tellement il y a de| pluie."])
u.lecon(5,"La pluie a raison","parler de l’agriculture et de ses surprises.",(15,20),['fila7a mouzari3','mechmach fa2id'],"Dans ces phrases, la cause vient-elle avant ou après la conséquence ?",'a-force-de-p-2 a-force-de-p-5 a-force-de-p-10',
 ("Tellement il y a de poussière, tu ne vois rien. Tu dis :",["bezzaf ttrab men ktert","men ktert ttrab, ma kanchouf walou","ttrab ma kanchouf walou men"],1,"men ktert, la cause, puis la conséquence."),'a-force-de',"Raconter ta journée à la ferme.",True)
ec=u.ec
for r,t in [
(11032,"5aSSek ts9i{arroser,_avec_«_tu_»} jjerda. || Tu dois| arroser| le jardin."),
(5504,"kantsa2el ila_kanou tte7dou chi_nhar Dedd TTaba9a l3oulya dyal lmouzari3in lli wa5da koulchi. || Je me demande|1,2 s’ils se sont unis| un jour| contre| la classe| supérieure| des| agriculteurs| qui| prend| tout."),
(11689,"l7Sad dyal tteffa7, hada machi we9tou. || La cueillette| des| pommes,|3,4,5 ce n’est pas la saison."),
(10993,"jnanat zwinin. || De beaux|0 vergers.".replace("|| De beaux|0 vergers","||1 De beaux|0 vergers")),
(6251,"7eyyed zzerri3a. || Enlève| les graines."),
(11325,"lbger 5anez. || Les vaches| sentent mauvais."),
(9540,"jib m3ak ddra. || Apporte| avec toi| du maïs."),
(4207,"ah, w ila 9derti thezz m3ak chwiya dyal l3neb. || Ah,| et| si| tu peux| emporter| avec toi| un peu| de| raisin."),
(3253,"ban_liya kaybghiw jjelbana. || J’ai l’impression qu’| ils aiment| les petits pois."),
(3258,"jjelbana w l5ouDra mezyanin lihoum. || Les petits pois| et| les légumes| sont bons| pour eux."),
(3970,"kaybghiw nit yaklou jjelbana mjemmda. || Ils aiment| vraiment| manger| les petits pois| surgelés."),
(473,"fach kanchouf felfla 5eDra, katwelli felfla 7emra. || Quand| je regarde| un poivron| vert,| il devient| un poivron| rouge."),
(5909,"ghadi nwejjed lfelfla w na5oud lihoum tteSwira. ||0,1 Je vais préparer| les poivrons| et|4,6 prendre une photo|5 d’eux."),
(11524,"wach katbi3ou{vous_vendez} 5ouDra byou? || Est-ce que| vous vendez| des légumes| bio ?"),
(3166,"f lbidaya dyal lmousem, ga3 l2azwaj d lbeTT ba9i 3endhoum bezzaf d lfra5 dyal lbeTT. || Au| début| de| la saison,| tous| les couples| de| canards|8,9 ont encore| beaucoup| de| petits,|13,14 des canetons."),
(11832,"lberd dda lwra9 dyal chchjer. || Le vent froid| a emporté| les feuilles| des| arbres."),
(6258,"nsit lwra9 dyal nne3na3. || J’ai oublié| les feuilles| de| menthe."),
(2788,"zzbib w lmechmach lyabes houma 2a3ezz 7aja 3endi. || Les raisins secs| et| les abricots| secs,| ce sont|5,6,7 ce que je préfère."),
(3636,"zayed, melli ykoun 3endna fa2iD, ghadi nbi3ouh l chi_7edd moubachara, wella ghadi ntbadlou bach nel9aw ttewSila lmounasiba. || En plus,| quand|2,3 nous aurons| un surplus,|5,6 nous le vendrons| à| quelqu’un| directement,| ou| nous ferons|12 des échanges| pour| trouver| la livraison| qui convient."),
(3878,"nzer3ou 2achjar. || Plantons| des arbres."),
(4553,"had lwe9t mezyan bach twekkel l7ayawanat. || Ce| moment| est bon| pour| nourrir| les animaux."),
(4473,"ghadi ykounou kebrou dghya. ||0,1 Ils ont dû|2 grandir|3 vite."),
(5529,"w nne7l 7tta{aussi#adverbe-} houwa. || Et| les abeilles|2,3 aussi."),
(1317,"ma_mtwe99e3ch anna chchta tTi7 lyoum. || Je ne m’attends pas| à ce que| la pluie| tombe| aujourd’hui."),
(2562,"3endek l7e99. ||0,1 Tu as raison."),
(12117,"lwra9 dyal chchjer katbeddel lounha. || Les feuilles| des| arbres| changent| de couleur."),
(10956,"ma_fih_ma_yetchaf. || Il n’y a rien à voir là-dedans."),
(3860,"ah, hadou mawaDi3 mouhimma bezzaf, 3endek l7e99. || Oui,| ce sont| des sujets|4 très|3 importants,|5,6 tu as raison."),
(12242,"ssfer f TTounoubil wella{ou#connecteur-=ولا} lkar kayban naDi, 7tta{jusqu’à_ce_que#connecteur-} kat7ess ch7al machi mouri7a lglsa. || Voyager| en| voiture| ou| en car| semble| génial,| jusqu’à ce que| tu sentes| à quel point|11 l’assise|9,10,11 n’est pas confortable.".replace("|11 l’assise|9,10,11 n’est pas confortable","|12 l’assise|10,11 n’est pas confortable")),
(2377,"wach katSebb chchta? || Est-ce qu’|1,2 il pleut ?"),
(7867,"ma_3endich lwe9t. || Je n’ai pas| le temps."),
]: ec(r,t)

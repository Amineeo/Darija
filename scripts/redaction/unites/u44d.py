from u44c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:parcours t5errej','temps',"hadi + durée : « il y a ».",p="t5errejt hadi 3amayn. || J’ai terminé mes études| il y a| deux ans.",c=["Je termine mes études dans deux ans.","J’ai terminé mes études il y a deux ans.","J’ai étudié pendant deux ans."],b=1)
E(1,'trou',"Compléter : j’ai travaillé (c’est fini)",'n:parcours','temps',"Une période terminée se dit au passé : 5demt.",p="5demt 3amayn f wa7ed chcharika. || J’ai travaillé| deux ans| dans|3,4 une entreprise.",s=0,d=['kan5dem','5eddam'])
E(1,'transformation',"Dire la même chose de Salma",'n:parcours','accord',"Au féminin : hiya 5eddama.",p="hadi 3amayn w houwa 5eddam hna. || 0,1Cela fait deux ans|2,3 qu’il| travaille| ici.",r=["hadi 3amayn w hiya 5eddama hna. || 0,1Cela fait deux ans|2,3 qu’elle| travaille| ici.","hadi 3amayn w salma 5eddama hna. || 0,1Cela fait deux ans|2,3 que Salma| travaille| ici."])
E(1,'ordre',O,'n:parcours','ordre',"La durée d’abord : hadi 3amayn w ana…",p="hadi 3amayn w ana 5eddam hna. || 0,1Cela fait deux ans|2,3 que je| travaille| ici.",o=[])
E(1,'conjugaison',"Conjuguer « terminer ses études » au passé, avec « elle »",'t5errej/passe','personne',"« Elle » : t5errjat.",v=('t5errej','passe','3sf','affirmatif'),p="nadia t5errjat hadi 3echr_snin. || Nadia| a terminé ses études| il y a| dix ans.")
E(1,'association',"Relier chaque mot à son sens",'antretyan sivi lisans master ta5assous','vocabulaire',"antretyan, sivi, lisans et master viennent du français.",a=[('antretyan','entretien (d’embauche)'),('sivi','CV'),('lisans','licence (diplôme)'),('master','master'),('ta5assous','spécialité')])
E(1,'trou',"Compléter : me présenter",'n9eddem-rasi','vocabulaire',"n9eddem rasi, mot à mot « présenter ma tête ».",p="bghit n9eddem_rasi. || Je voudrais| me présenter.",s=1,d=['tt5errej','n7e99e9'])
E(1,'saisie',W,'antretyan','vocabulaire',"3endi, puis antretyan.",e="Dis que tu as un entretien demain.",r=["3endi antretyan ghedda. || J’ai| un entretien| demain.","ghedda 3endi antretyan. || Demain,| j’ai| un entretien.","3endi wa7ed lantretyan ghedda. || J’ai|1,2 un entretien| demain.","3endi lantretyan ghedda. || J’ai| l’entretien| demain.","ghedda 3endi lantretyan. || Demain,| j’ai| l’entretien."])
E(1,'saisie',W,'t5errej','temps',"t5errejt, puis had l3am.",e="Dis que tu as terminé tes études cette année. (cette année : had l3am)",r=["t5errejt had l3am. || J’ai terminé mes études| cette| année.","ana t5errejt had l3am. || Moi,| j’ai terminé mes études| cette| année.","had l3am t5errejt. || 0Cette |1année,| j’ai terminé mes études.","kemmelt 9rayti had l3am. || J’ai terminé| mes études| cette| année."])
E(1,'replique',Q,'n:parcours antretyan','vocabulaire',"3awed liya 3la rasek : on te demande ton parcours, en quelques mots.",x="La directrice te dit : « 3awed liya 3la rasek. »",c=[("t5errejt hadi 3am, w dert staj f lbanka. || J’ai terminé mes études| il y a| un an,| et| j’ai fait| un stage|6,7 à la banque.",True,"Oui : les études, puis l’expérience."),("rasi kayDerrni. || J’ai mal| à la tête.",False,"rasek veut dire ici « toi-même »."),("3awed liya nta! || 0,1Raconte-moi,| toi !",False,"Pendant un entretien, c’est à toi de te présenter.")])
E(1,'saisie',R,'n:parcours','temps',"hadi + durée + w ana 5eddam. On accepte aussi la durée seule.",e="On te demande : « ch7al hadi w nta 5eddam hna? » Réponds que cela fait deux ans. (deux ans : 3amayn)",r=["hadi 3amayn. || 0,1Cela fait deux ans.","hadi 3amayn w ana 5eddam hna. || 0,1Cela fait deux ans|2,3 que je| travaille| ici.","hadi 3amayn w ana 5eddama hna. || 0,1Cela fait deux ans|2,3 que je| travaille| ici.","3amayn. || Deux ans.","ana 5eddam hna hadi 3amayn. || Je| travaille| ici| depuis| deux ans.","ana 5eddama hna hadi 3amayn. || Je| travaille| ici| depuis| deux ans.","hadi 3amayn bach ana 5eddam hna. || 0,1Cela fait deux ans|2,3 que je| travaille| ici.","hadi 3amayn bach ana 5eddama hna. || 0,1Cela fait deux ans|2,3 que je| travaille| ici.","3endi 3amayn hna. || 0,1Cela fait deux ans| que je suis ici."])
u.lecon(1,"Parle-moi de toi","présenter mes études en quelques mots.",(0,3),['antretyan sivi n9eddem-rasi','t5errej lisans master ta5assous'],"Repère les durées : c’est fini, ou ça continue ?",'parcours-p-1 parcours-p-2 parcours-p-7',
 ("« Cela fait deux ans que je travaille ici » se dit :",["hadi 3amayn w ana 5eddam hna","5demt hna 3amayn","ghadi n5dem hna 3amayn"],0,"Cela continue : hadi…, puis w ana 5eddam."),'parcours',"Présenter tes études et ton travail.")
# 2
E(2,'qcm',C,'n:lli','vocabulaire',"lli 5demt fiha : « où j’ai travaillé ».",p="hadi hiya chcharika lli 5demt fiha. || 0,1Voilà|2 l’entreprise|3,5 où|4 j’ai travaillé.",c=["Voilà l’entreprise où j’ai travaillé.","Je travaille dans cette entreprise.","Je cherche une entreprise."],b=0)
E(2,'trou',"Compléter : avec qui j’ai parlé (la directrice)",'n:lli','accord',"lmoudira est une femme : m3aha.",p="lmoudira lli hDert m3aha Drifa. || La directrice|1,3 avec qui|2 j’ai parlé| est gentille.",s=3,d=['m3ah','m3ahoum'])
E(2,'transformation',"Relier les deux phrases avec lli",'n:lli','ordre',"lli remplace houwa : le nom, lli, le verbe.",p="hada houwa lpatroun. houwa 5eddemni. || 0,1C’est|2 le patron.| Il| m’a embauché.",r=["hada houwa lpatroun lli 5eddemni. || 0,1C’est|2 le patron| qui| m’a embauché.","hada lpatroun lli 5eddemni. || C’est| le patron| qui| m’a embauché."])
E(2,'ordre',O,'n:lli','ordre',"chkoun, lli, puis le verbe.",p="chkoun lli jaweb{il_a_répondu}? || Qui| est-ce qui| a répondu ?",o=[])
E(2,'trou',"Compléter : qui",'n:lli','vocabulaire',"lli relie. chkoun pose une question.",p="lbent lli jawbat hiya nadia. || La fille| qui| a répondu,| c’est| Nadia.",s=1,d=['chkoun','chnou'])
E(2,'association',"Relier chaque mot à son sens",'5ibra mkellef patroun lli-5eddamin-m3aya nnhar-kamel','vocabulaire',"lli 5eddamin m3aya : mot à mot, « ceux qui travaillent avec moi ».",a=[('5ibra','expérience, savoir-faire'),('mkellef','chargé (de)'),('patroun','patron'),('lli-5eddamin-m3aya','mes collègues'),('nnhar-kamel','toute la journée, à plein temps')])
E(2,'trou',"Compléter : avant de",'9bel-ma','vocabulaire',"Devant un verbe : 9bel ma.",p="9bel_ma nji l hna, kount f merrakch. || Avant de| venir|2,3 ici,| j’étais| à| Marrakech.",s=0,d=['men_be3d','melli'])
E(2,'saisie',W,'n:lli','ordre',"lli, puis 5demt m3ahoum.",e="Montre une photo de tes anciens collègues. Dis : « Ce sont les gens avec qui j’ai travaillé. » (ce sont : hadou houma)",r=["hadou houma nnas lli 5demt m3ahoum. || 0,1Ce sont|2 les gens|3,5 avec qui|4 j’ai travaillé.","hadou nnas lli 5demt m3ahoum. || Ce sont| les gens|2,4 avec qui|3 j’ai travaillé.","hadou nnas lli kount 5eddam m3ahoum. || Ce sont| les gens|2,5 avec qui|3,4 je travaillais.","hadou nnas lli kount 5eddama m3ahoum. || Ce sont| les gens|2,5 avec qui|3,4 je travaillais.","hadou houma nnas lli kount 5eddam m3ahoum. || 0,1Ce sont|2 les gens|3,6 avec qui|4,5 je travaillais.","hadou houma nnas lli kount 5eddama m3ahoum. || 0,1Ce sont|2 les gens|3,6 avec qui|4,5 je travaillais."])
E(2,'saisie',W,'mkellef','vocabulaire',"kount mkellef b. Une femme : mkellfa.",e="Dis que tu étais chargé des clients. (les clients : lkliyan)",r=["kount mkellef b lkliyan. || J’étais| chargé|2,3 des clients.","kount mkellfa b lkliyan. || J’étais| chargée|2,3 des clients.","ana kount mkellef b lkliyan. || Moi,| j’étais| chargé|3,4 des clients.","ana kount mkellfa b lkliyan. || Moi,| j’étais| chargée|3,4 des clients."])
E(2,'replique',Q,'5ibra patroun','vocabulaire',"Expliquer un départ avec un fait, sans critiquer.",x="On te demande : « 3lach mchiti men l5edma lli fatet? »",c=[("lpatroun Sedd chcharika. || Le patron| a fermé| l’entreprise.",True,"Oui : une raison claire, sans plainte."),("3endi 5ibra f had lmajal. || J’ai| de l’expérience| dans| ce| domaine.",False,"Cela ne dit pas pourquoi tu es parti."),("kankreh lpatroun! || Je déteste| le patron !",False,"C’est risqué pendant un entretien.")])
E(2,'saisie',R,'n:lli','vocabulaire',"Le nom du lieu suffit.",e="On te demande : « fin 5demti? » Réponds que tu as travaillé dans une banque. (une banque : wa7ed lbanka)",r=["5demt f wa7ed lbanka. || J’ai travaillé| dans|2,3 une banque.","5demt f lbanka. || J’ai travaillé|1,2 à la banque.","ana 5demt f wa7ed lbanka. || Moi,| j’ai travaillé| dans|3,4 une banque.","kount 5eddam f wa7ed lbanka. || 0,1Je travaillais| dans|3,4 une banque.","kount 5eddama f wa7ed lbanka. || 0,1Je travaillais| dans|3,4 une banque."])
u.lecon(2,"L’entreprise où j’ai travaillé","décrire mon expérience avec lli.",(4,7),['5ibra mkellef patroun','lli-5eddamin-m3aya nnhar-kamel 9bel-ma'],"Repère lli, puis le petit pronom qui le suit.",'lli-p-1 lli-p-4 lli-p-7',
 ("« La fille avec qui j’ai travaillé » se dit :",["lbent m3a lli 5demt","lbent lli 5demt m3ahou","lbent lli 5demt m3aha"],2,"lli, puis le verbe, puis la préposition avec son pronom : m3aha."),'lli',"Décrire un endroit où tu as travaillé.")
# 3
E(3,'qcm',C,'nou9tat-l9ouwwa','vocabulaire',"nou9Tat l9ouwwa : mot à mot « le point de la force ».",p="nou9Tat_l9ouwwa dyali hiya SSber. || 1Mon |0point fort,| c’est| la patience.",c=["J’ai besoin de patience.","Mon point fort, c’est la patience.","Le point le plus difficile, c’est la patience."],b=1)
E(3,'trou',"Compléter : organiser",'n:se-presenter-travail','personne',"Après kan3ref, « je » reste : nneDDem.",p="kan3ref nneDDem we9ti. || Je sais| organiser| mon temps.",s=1,d=['tneDDem','neDDem'])
E(3,'transformation',"Adam parle. Faire dire la même chose à Nadia",'mneddem','accord',"Au féminin : mneDDma.",p="ana mneDDem, w kanji dima f_lwe9t. || Je| suis organisé,| et| je viens| toujours| à l’heure.",r=["ana mneDDma, w kanji dima f_lwe9t. || Je| suis organisée,| et| je viens| toujours| à l’heure."])
E(3,'ordre',O,'n:se-presenter-travail','ordre',"bghit, puis le verbe avec rasi, puis le domaine.",p="bghit nTewwer_rasi f loungli. || Je voudrais| progresser| en| anglais.",o=[])
E(3,'trou',"Compléter : à l’heure",'f-lwe9t','vocabulaire',"f lwe9t est le contraire de m3eTTel.",p="kanji dima f_lwe9t. || Je viens| toujours| à l’heure.",s=2,d=['ghedda','m3eTTel'])
E(3,'association',"Relier chaque mot à son sens",'mneddem moutivi f-lwe9t ntewwer-rasi mahara','vocabulaire',"mneDDem vient de neDDem, « organise ».",a=[('mneddem','organisé'),('moutivi','motivé'),('f-lwe9t','à l’heure, à temps'),('ntewwer-rasi','progresser, m’améliorer'),('mahara','compétence')])
E(3,'conjugaison',"Conjuguer « répondre » au passé, avec « je »",'jaweb/passe','personne',"« Je » : jawebt.",v=('jaweb','passe','1s','affirmatif'),p="jawebt 3la koulchi. || J’ai répondu|1,2 à tout.")
E(3,'saisie',W,'n:se-presenter-travail','personne',"kan3ref, puis nhDer.",e="Dis que tu sais parler anglais. (l’anglais : loungli)",r=["kan3ref nhDer loungli. || Je sais| parler| anglais.","ana kan3ref nhDer loungli. || Moi,| je sais| parler| anglais.","kan3ref nhDer b loungli. || Je sais| parler|2,3 en anglais.","kanhDer loungli. || Je parle| anglais.","kan3ref loungli. || Je connais| l’anglais."])
E(3,'saisie',W,'mneddem moutivi','accord',"ana mneDDem w moutivi. Une femme : mneDDma.",e="Dis que tu es organisé et motivé.",r=["ana mneDDem w moutivi. || Je| suis organisé| et| motivé.","ana mneDDma w moutivi. || Je| suis organisée| et| motivée.","ana moutivi w mneDDem. || Je| suis motivé| et| organisé.","ana moutivi w mneDDma. || Je| suis motivée| et| organisée.","mneDDem w moutivi. || Organisé| et| motivé.","mneDDma w moutivi. || Organisée| et| motivée."])
E(3,'replique',Q,'nou9tat-l9ouwwa n:se-presenter-travail','vocabulaire',"Une qualité, puis ce que tu sais faire.",x="On te demande : « chnou hiya nou9Tat l9ouwwa dyalek? »",c=[("ma_3reftch. || Je ne sais pas.",False,"Prépare toujours une réponse."),("ana m3eTTel dima. || Je| suis |2toujours |1en retard.",False,"Ce n’est pas un point fort !"),("ana mneDDem, w kan3ref nhDer m3a nnas. || Je| suis organisé,| et| je sais| parler| avec| les gens.",True,"Oui : une qualité et un savoir-faire.")])
E(3,'saisie',R,'n:se-presenter-travail','vocabulaire',"bghit nTewwer rasi suffit.",e="On te demande : « 3lach bghiti had l5edma? » Réponds que tu veux progresser.",r=["bghit nTewwer_rasi. || Je voudrais| progresser.","7it bghit nTewwer_rasi. || Parce que| je voudrais| progresser.","ana bghit nTewwer_rasi. || Moi,| je voudrais| progresser.","7it ana bghit nTewwer_rasi. || Parce que| moi,| je voudrais| progresser."])
u.lecon(3,"Mon point fort","parler de mes qualités et de ce que je sais faire.",(8,11),['nou9tat-l9ouwwa mneddem f-lwe9t','moutivi ntewwer-rasi mahara jaweb'],"Repère ce que chacun dit de lui : un projet, une qualité, une expérience.",'se-presenter-travail-p-3 se-presenter-travail-p-7 se-presenter-travail-p-11',
 ("« Je sais organiser » se dit :",["kan3ref tneDDem","kan3ref nneDDem","kan3ref neDDem"],1,"Le second verbe porte aussi « je » : nneDDem."),'se-presenter-travail',"Dire trois choses que tu sais faire.")
# 4
E(4,'qcm',C,'3amal-jama3i','vocabulaire',"3amal jama3i : le travail à plusieurs.",p="kay3jebni l3amal_jjama3i. || 0J’aime |1le travail d’équipe.",c=["J’aime travailler seul.","J’aime le travail d’équipe.","J’aime mon équipe de football."],b=1)
E(4,'trou',"Compléter : avec eux",'n:lli','accord',"nnas est un pluriel : m3ahoum.",p="nnas lli 5demt m3ahoum mazal S7abi. || Les gens|1,3 avec qui|2 j’ai travaillé| sont encore| mes amis.",s=3,d=['m3ah','m3aha'])
E(4,'transformation',"Passer du passé au futur, avec « demain »",'jaweb','temps',"ghadi, puis la forme courte : ghadi njaweb.",p="jawebt 3la limayl lbare7. || J’ai répondu| à| l’e-mail| hier.",r=["ghadi_njaweb 3la limayl ghedda. || Je vais répondre| à| l’e-mail| demain.","ghedda ghadi_njaweb 3la limayl. || Demain,| je vais répondre| à| l’e-mail."])
E(4,'ordre',O,'mes2ouliya','ordre',"had l5edma, puis fiha, puis le nom et son adjectif.",p="had l5edma fiha mes2ouliya kbira. || Ce| travail| comporte|4 une grande |3responsabilité.",o=[])
E(4,'trou',"Compléter : responsabilité",'mes2ouliya','vocabulaire',"mes2ouliya vient de mas2oul, « responsable ».",p="n9der nt7emmel{assumer,_avec_je} lmes2ouliya. || Je peux| assumer| la responsabilité.",s=2,d=['zzyada','lwaDifa'])
E(4,'association',"Relier chaque mot à son sens",'mes2ouliya mesla7a majal wadifa 5eddem','vocabulaire',"5eddem, avec un d doublé : faire travailler, embaucher.",a=[('mes2ouliya','responsabilité'),('mesla7a','service (d’une entreprise)'),('majal','domaine'),('wadifa','poste, emploi'),('5eddem','il a embauché')])
E(4,'conjugaison',"Conjuguer « répondre » au présent négatif, avec « il »",'jaweb/present','negation',"« Il » : ma kayjawebch.",v=('jaweb','present','3sm','negatif'),p="karim ma_kayjawebch f ttilifoun. || Karim| ne répond pas| au| téléphone.")
E(4,'saisie',W,'5ibra majal','vocabulaire',"3endi 5ibra f had lmajal. ttejriba se dit aussi.",e="Dis que tu as de l’expérience dans ce domaine.",r=["3endi 5ibra f had lmajal. || J’ai| de l’expérience| dans| ce| domaine.","3endi ttejriba f had lmajal. || J’ai| de l’expérience| dans| ce| domaine.","3endi tejriba f had lmajal. || J’ai| de l’expérience| dans| ce| domaine.","ana 3endi 5ibra f had lmajal. || Moi,| j’ai| de l’expérience| dans| ce| domaine.","ana 3endi tejriba f had lmajal. || Moi,| j’ai| de l’expérience| dans| ce| domaine."])
E(4,'saisie',W,'n:lli 5eddem','ordre',"lli relie le patron et le verbe.",e="Ton amie te demande qui est cet homme. Dis : « C’est le patron qui m’a embauché. »",r=["hada houwa lpatroun lli 5eddemni. || 0,1C’est|2 le patron| qui| m’a embauché.","hada lpatroun lli 5eddemni. || C’est| le patron| qui| m’a embauché.","houwa lpatroun lli 5eddemni. || C’est| le patron| qui| m’a embauché."])
E(4,'replique',Q,'lli-5eddamin-m3aya 3amal-jama3i','vocabulaire',"Montrer comment tu travailles avec les autres.",x="On te demande : « chnou katdir ila 3endek mouchkil f l5edma? »",c=[("kansewwel lli_5eddamin_m3aya. || Je demande à| mes collègues.",True,"Oui : tu montres que tu sais travailler en équipe."),("ma_kanjawebch. || Je ne réponds pas.",False,"C’est le contraire de ce qu’on attend."),("kan5dem nnhar_kamel. || Je travaille| à plein temps.",False,"On te demande comment tu règles un problème.")])
E(4,'saisie',R,'3amal-jama3i','vocabulaire',"kay3jebni bezzaf : « cela me plaît beaucoup ».",e="On te demande : « wach kay3jbek l3amal jjama3i? » Réponds que oui, cela te plaît beaucoup.",r=["iyeh, kay3jebni bezzaf. || Oui,| cela me plaît| beaucoup.","iyeh kay3jebni bezzaf. || Oui,| cela me plaît| beaucoup.","iyeh, kay3jebni l3amal_jjama3i bezzaf. || Oui,|1 j’aime |3beaucoup |2le travail d’équipe.","iyeh, bezzaf. || Oui,| beaucoup.","kay3jebni bezzaf. || Cela me plaît| beaucoup."])
u.lecon(4,"Travailler avec les autres","dire comment je travaille en équipe.",(12,16),['mes2ouliya 3amal-jama3i mesla7a','majal wadifa 5eddem'],"Repère lli : qu’est-ce qu’il relie ?",'lli-p-2 lli-p-8 lli-p-9',
 ("« Le travail que je veux » se dit :",["l5edma lli bghit","l5edma chnou bghit","l5edma fin bghit"],0,"« Que » relie deux idées : lli."),'lli',"Parler de tes collègues.")
# 5
E(5,'qcm',C,'kan5ettet','vocabulaire',"kan5eTTeT : on prépare la suite.",p="chnou kat5eTTeT ddir men_be3d? || Que| prévois-tu| de faire| ensuite ?",c=["Qu’as-tu fait avant ?","Que sais-tu faire ?","Que prévois-tu de faire ensuite ?"],b=2)
E(5,'trou',"Compléter : une augmentation",'zyada','vocabulaire',"zyada f SSalir : « une augmentation de salaire ».",p="bghit zyada f SSalir. || Je voudrais| une augmentation| de|3 salaire.",s=1,d=['sti9ala','meSla7a'])
E(5,'transformation',"Relier avec « avant de »",'9bel-ma','ordre',"9bel ma, puis le verbe court avec « tu ».",p="fekker, men_be3d jaweb{réponds}. || Réfléchis,| ensuite| réponds.",r=["fekker 9bel_ma tjaweb. || Réfléchis| avant de| répondre.","9bel_ma tjaweb, fekker. || Avant de| répondre,| réfléchis."])
E(5,'ordre',O,'7e99e9t','ordre',"Le verbe, puis ce que tu as réalisé.",p="7e99e9t l7oulm dyali. || J’ai réalisé|2 mon |1rêve.",o=[])
E(5,'trou',"Compléter : ma démission",'sti9ala','vocabulaire',"sti9ala, puis i : sti9alti, « ma démission ».",p="3Tit lpatroun sti9alti. || J’ai donné|2 ma démission|1 au patron.",s=2,d=['5edmti','flousi'])
E(5,'association',"Relier chaque mot à son sens",'zyada 3erd sti9ala 7e99e9t ta5arrouj','vocabulaire',"ta5arrouj vient de t5errej, « terminer ses études ».",a=[('zyada','augmentation'),('3erd','offre, proposition'),('sti9ala','démission'),('7e99e9t','j’ai atteint, j’ai réalisé'),('ta5arrouj','fin d’études, remise du diplôme')])
E(5,'conjugaison',"Conjuguer « terminer ses études » au futur, avec « elle »",'t5errej/futur','personne',"« Elle » : ghadi tt5errej.",v=('t5errej','futur','3sf','affirmatif'),p="salma ghadi_tt5errej{elle_va_terminer_ses_études} had l3am. || Salma| va terminer ses études| cette| année.")
E(5,'saisie',W,'3erd','vocabulaire',"jani 3erD : mot à mot « une offre m’est venue ».",e="Dis que tu as reçu une belle offre. (j’ai reçu : jani)",r=["jani 3erD zwin. || J’ai reçu|2 une belle |1offre.","jani wa7ed l3erD zwin. || J’ai reçu|1,2 une |3belle |2offre.","jani 3erD mezyan. || J’ai reçu|2 une bonne |1offre.","jani wa7ed l3erD mezyan. || J’ai reçu|1,2 une |3bonne |2offre."])
E(5,'saisie',W,'n:parcours','vocabulaire',"imta n9der nbda, avec la forme courte.",e="À la fin de l’entretien, demande quand tu peux commencer. (commencer, avec « je » : nbda)",r=["imta n9der nbda? || Quand| est-ce que je peux| commencer ?","imta ghadi_nbda? || Quand| vais-je commencer ?","imta nbda? || Quand| est-ce que je commence ?","fou9ach n9der nbda? || Quand| est-ce que je peux| commencer ?","fou9ach ghadi_nbda? || Quand| vais-je commencer ?","fou9ach nbda? || Quand| est-ce que je commence ?","imta n9der nbda l5edma? || Quand| est-ce que je peux| commencer| le travail ?"])
E(5,'replique',Q,'3erd zyada','vocabulaire',"Demander un peu de temps est poli et courant.",x="On te propose un poste. Tu veux réfléchir un peu avant de répondre.",c=[("choukran. n9der njaweb{répondre,_avec_je} ghedda? || Merci.| Est-ce que je peux| répondre| demain ?",True,"Oui : tu remercies et tu demandes un délai."),("ghadi n9eddem{présenter} sti9alti. || Je vais| présenter| ma démission.",False,"Tu n’as pas encore commencé !"),("mebrouk 3lik tta5arrouj! || Félicitations|1,2 pour ton diplôme !",False,"On te propose un poste, pas un diplôme.")])
E(5,'saisie',R,'n:se-presenter-travail kan5ettet','vocabulaire',"bghit, ou kan5eTTeT, puis le verbe court.",e="On te demande : « chnou kat5eTTeT ddir men be3d? » Réponds que tu veux apprendre l’anglais. (apprendre, avec « je » : nt3ellem)",r=["bghit nt3ellem loungli. || Je veux| apprendre| l’anglais.","kan5eTTeT nt3ellem loungli. || Je prévois| d’apprendre| l’anglais.","ana bghit nt3ellem loungli. || Moi,| je veux| apprendre| l’anglais.","ghadi_nt3ellem loungli. || Je vais apprendre| l’anglais."])
u.lecon(5,"Tu commences demain !","poser mes questions et parler de la suite.",(17,19),['kan5ettet 7e99e9t 3erd','zyada sti9ala ta5arrouj'],"Repère les mots qui situent dans le temps.",'parcours-p-5 parcours-p-6 parcours-p-10',
 ("« Avant de venir ici » se dit :",["men be3d ma jit l hna","9bel ma nji l hna","9bel ma njich l hna"],1,"9bel ma, puis le verbe court. Ce ma n’est pas une négation."),'parcours',"Raconter ton parcours, étape par étape.",True)
u.defs('''
kant7emmel ; كنتحمّل ; verbe ; b1-43-kant7emmel ; kan.كن.p+t7emmel.تحمّل.r ; j’assume, je supporte
t7emmel ; تحمّل ; verbe ; b1-43-kant7emmel ; - ; assume, supporte
mes2ouliytek ; مسؤوليتك ; nom ; mes2ouliya ; mes2ouliyt.مسؤوليت.r+ek.ك.o ; ta responsabilité
katb9a ; كتبقا ; verbe ; - ; kat.كت.p+b9a.بقا.r ; tu restes
kay3ejbouk ; كيعجبوك ; verbe ; - ; kay.كي.p+3ejb.عجب.r+ou.و.s+k.ك.o ; ils te plaisent
tle3b ; تلعب ; verbe ; - ; t.ت.p+le3b.لعب.r ; jouer, avec « tu »
mou7a99i9 ; محقّق ; nom ; - ; - ; détective
5aSS ; خاصّ ; adjectif ; - ; - ; privé
t9ra ; تقرا ; verbe ; a1-12-kan9ra ; t.ت.p+9ra.قرا.r ; étudier, avec « tu »
tmmak ; تمّاك ; adverbe ; - ; - ; là-bas
katkoun ; كتكون ; verbe ; a1-02-kan ; kat.كت.p+koun.كون.r ; tu es
ma_mneDDemch ; ما منظّمش ; adjectif ; mneddem ; - ; pas organisé
l3ada ; العادة ; nom ; a2-32-3ada ; l.ال.a+3ada.عادة.r ; l’habitude
ma_rta7itch ; ما رتاحيتش ; verbe ; - ; - ; je ne me suis pas senti à l’aise
ljournal ; الجورنال ; nom ; - ; l.ال.a+journal.جورنال.r ; le journal
l2ahdaf ; الأهداف ; nom ; a2-26-hadaf ; l.ال.a+2ahdaf.أهداف.r ; les objectifs
che5S ; شخص ; nom ; - ; - ; personne, individu
TToufoula ; الطفولة ; nom ; - ; T.ال.a+Toufoula.طفولة.r ; l’enfance
lblayS ; البلايص ; nom ; a1-05-blasa ; l.ال.a+blayS.بلايص.r ; les endroits
chchouklaT ; الشكلاط ; nom ; - ; - ; le chocolat
tcherreft ; تشرّفت ; verbe ; - ; tcherref.تشرّف.r+t.ت.s ; je suis honoré
ma3riftek ; معرفتك ; nom ; - ; ma3rift.معرفت.r+ek.ك.o ; te connaître
ssimana_jjaya ; السيمانة الجاية ; expression ; a2-20-simana-jayya ; - ; la semaine prochaine
ma_kaybdelch ; ما كيبدلش ; verbe ; - ; - ; il ne fait pas (un effort)
mejhoud ; مجهود ; nom ; - ; - ; effort
jabek ; جابك ; verbe ; a2-35-jib ; jab.جاب.r+ek.ك.o ; il t’a amené
DDebT ; الضبط ; nom ; - ; D.ال.a+DebT.ضبط.r ; l’exactitude
lbourtoughaliya ; البرتغالية ; nom ; - ; l.ال.a+bourtoughaliya.برتغالية.r ; le portugais
9add ; قادّ ; adjectif ; - ; - ; capable
''')
ec=u.ec
for r,t in [
(8857,"ma_3endich 5ibra f TTyab bezzaf. || Je n’ai pas |4beaucoup |1d’expérience |2en |3cuisine."),
(5112,"lmes2ouliya? || La responsabilité ?"),
(8162,"kant7emmel lmes2ouliya. || J’assume| la responsabilité."),
(8161,"t7emmel mes2ouliytek! || Assume| tes responsabilités !"),
(11988,"kifach katb9a moutivi? || Comment| restes-tu| motivé ?"),
(926,"lli_5eddamin_m3aya. || Mes collègues."),
(2362,"wach kay3ejbouk nnas lli 5eddamin m3ak? || Est-ce que| tu aimes| les gens| qui| travaillent| avec toi ?"),
(9923,"bghit n9eddem_rasi. || Je voudrais| me présenter."),
(4712,"5ellini n9eddem_rasi. || Laisse-moi| me présenter."),
(9940,"bghit nTewwer_rasi. || Je voudrais| progresser."),
(12627,"achnahiya nou9Tat_l9ouwwa dyalek, w kifach kat5dem lfer9a? || Quel est|2 ton |1point fort,| et| comment| travaille| l’équipe ?"),
(12523,"mezyan, t3ellem tle3b lmousi9a, mahara zwina. || C’est bien,| apprends| à jouer| de la musique,|5 c’est une belle |4compétence."),
(8824,"5eddmat mou7a99i9 5aSS. || Elle a embauché| un détective| privé."),
(8050,"ghandir lmaster. || Je vais faire| un master."),
(5839,"kat9Sed zzyada? || Tu veux dire| une augmentation ?"),
(32,"w ch7al hada bach nta mkellef? || Et|1,2,3 depuis combien de temps| es-tu| chargé de cela ?"),
(6001,"achnahouwa tta5aSSouS dyalek f lfalsafa? || Quelle est|2 ta |1spécialité| en| philosophie ?"),
(3861,"wach kat5eTTeT t9ra f had lmajal? || Est-ce que| tu prévois| d’étudier| dans| ce| domaine ?"),
(3410,"chnou kat5eTTeT ddir? || Que| prévois-tu| de faire ?"),
(6238,"ah, rah waDifa zwina. || Oui,|1 c’est|3 un beau |2poste."),
(9756,"kanwa3dek, ghadi_nsali f_lwe9t. || Je te le promets,| je vais finir| à l’heure."),
(9760,"ghadi_nkoun tmmak f_lwe9t. || Je serai| là-bas| à l’heure."),
(12023,"kifach katb9a mneDDem f 5edmtek? || Comment| restes-tu| organisé|3,4 dans ton travail ?"),
(12041,"kifach katb9a mneDDem melli katkoun msafer? || Comment| restes-tu| organisé| quand| tu es| en voyage ?"),
(5639,"ana ma_mneDDemch f l3ada. || Moi,| je ne suis pas organisé|2,3 d’habitude."),
(1578,"ma_rta7itch l l3erD dyalek. || Je ne suis pas à l’aise| avec|3 ta |2proposition."),
(11593,"lpatroun kay9ra ljournal koul_nhar. || Le patron| lit| le journal| tous les jours."),
(123,"kanhDer 3la lmoudir d lmeSla7a dyali. || Je parle| du|2 directeur| de|5 mon |4service."),
(5662,"hada 3amal_jama3i. || C’est| un travail d’équipe."),
(7738,"kan5dem nnhar_kamel. || Je travaille| à plein temps."),
(2221,"fin kounti 5eddam 9bel_ma te5dem hna? || Où|1,2 travaillais-tu| avant de| travailler| ici ?"),
(4579,"9bel_ma ymchi. || Avant qu’|il parte."),
(119,"7e99e9t l2ahdaf dyali. || J’ai atteint|2 mes |1objectifs."),
(2432,"ch7al hada bach nta 5eddam hna? || 0,1,2Depuis combien de temps|3,4 travailles-tu| ici ?"),
(5724,"7it ana mas2oul 3la wa7ed chcharika. || Parce que| je| suis responsable|3,4,5 d’une entreprise."),
(7338,"ana t5errejt. || Moi,| j’ai obtenu mon diplôme."),
(4483,"ghadi_tt5errej{elle_va_terminer_ses_études} had l3am. || Elle va terminer ses études| cette| année."),
(8794,"ghadi_nt5errej l3am_jjay. || Je vais terminer mes études| l’année prochaine."),
(8828,"houwa t5errej mouhandis. || Il| a obtenu son diplôme| d’ingénieur."),
(9905,"mebrouk 3lik tta5arrouj! || Félicitations|1,2 pour ton diplôme !"),
(9850,"ana fer7an bezzaf ngoul lik belli nje7ti. || Je| suis |2très |1content|3,4 de te dire| que| tu as réussi."),
(11543,"ana machi a7sen che5S yjaweb 3la had ssou2al. || Je| ne suis pas| la meilleure| personne| pour répondre|5,6 à cette| question."),
(11666,"wach jawbatek wella ba9i? || Est-ce qu’|elle t’a répondu| ou| pas encore ?"),
(4631,"3awed_liya 3la lwalida dyalek. || Parle-moi| de|3 ta |2mère."),
(5770,"goul liya 3la TToufoula dyalek. || 0,1Parle-moi| de|4 ton |3enfance."),
(3724,"5demt f bezzaf d lblayS. || J’ai travaillé| dans| beaucoup| d’|endroits."),
(6239,"achmen charika d chchouklaT fach 5eddam? || 0Dans quelle| entreprise| de| chocolat|4,5 travailles-tu ?"),
(1454,"kayn wa7ed staj ssimana_jjaya. || Il y a|1,2 un stage| la semaine prochaine."),
(5244,"houwa ma_kaybdelch mejhoud bach yl9a 5edma jdida. || Il| ne fait pas| d’effort| pour| trouver|6 un nouveau |5travail."),
(6653,"hadi telt_snin w houwa f lmeghrib. || 0,1Cela fait trois ans|2,3 qu’il est|4,5 au Maroc."),
(1488,"achnou lli jabek hna? || Qu’est-ce| qui| t’amène| ici ?"),
(3315,"ayeh, dakchi b DDebT lli kayn. || Oui,|1,4,5 c’est|2,3 exactement ça."),
(9165,"bdit kant3ellem lbourtoughaliya. || J’ai commencé| à apprendre| le portugais."),
(121,"goul liya, wach nta 9add ddir 5edmtek b koull ti9a? || 0,1Dis-moi,| est-ce que| tu| es capable| de faire| ton travail|7,8,9 en toute confiance ?"),
(2449,"fou9ach kat5rej men l5edma? || À quelle heure| sors-tu| du|3 travail ?"),
]: ec(r,t)

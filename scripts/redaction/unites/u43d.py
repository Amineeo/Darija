from u43c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:participe-actif gales','temps',"gales décrit une position, en ce moment. « Il s’assoit » : kaygles.",p="karim gales bou7dou. || Karim| est assis| tout seul.",c=["Karim s’assoit souvent.","Karim est assis tout seul.","Karim habite tout seul."],b=1)
E(1,'trou',"Compléter : assise",'n:participe-actif gales','accord',"Hajar est une femme : galsa.",p="hajar galsa f l9ahwa. || Hajar| est assise| au| café.",s=1,d=['gales','galsin'])
E(1,'transformation',"Passer de Karim à Salma",'n:participe-actif wa9ef','accord',"Au féminin, on ajoute -a : wa9fa.",p="karim wa9ef 9eddam lbab. || Karim| est debout| devant| la porte.",r=["salma wa9fa 9eddam lbab. || Salma| est debout| devant| la porte."])
E(1,'ordre',O,'n:participe-actif gales','ordre',"La personne, le participe, puis le lieu.",p="7na galsin 7da chcherjem. || Nous| sommes assis| à côté de| la fenêtre.",o=[[1,2,3,0]])
E(1,'trou',"Compléter : elle est tendue",'mtwetter','accord',"Au féminin : mtwettra.",p="salma mtwettra 9bel lmti7an. || Salma| est tendue| avant| l’examen.",s=1,d=['mtwetter','nachTa'])
E(1,'association',"Relier chaque mot à son sens",'7zin mtwetter nachet gales wa9ef mzaj','vocabulaire',"gales et wa9ef sont des contraires.",a=[('7zin','triste'),('mtwetter','tendu, nerveux'),('nachet','joyeux, de bonne humeur'),('gales','assis'),('wa9ef','debout, arrêté')])
E(1,'trou',"Compléter : je ne dors pas",'n:participe-actif','negation',"Devant un participe : machi. On entend aussi ma na3esch.",p="ana machi na3es. || Moi,| je ne| dors pas.",s=1,d=['walou','lla'])
E(1,'saisie',W,'n:participe-actif gales','vocabulaire',"ana gales, puis 7da lbab. Une femme : ana galsa.",e="On te cherche au café. Au téléphone, dis : « Je suis assis à côté de la porte. »",r=["ana gales 7da lbab. || Je| suis assis| à côté de| la porte.","ana galsa 7da lbab. || Je| suis assise| à côté de| la porte.","gales 7da lbab. || Je suis assis| à côté de| la porte.","galsa 7da lbab. || Je suis assise| à côté de| la porte.","hani gales 7da lbab. || Me voici| assis| à côté de| la porte.","hani galsa 7da lbab. || Me voici| assise| à côté de| la porte."])
E(1,'saisie',W,'7zin','vocabulaire',"3lach, puis nta 7zin. On peut dire aussi : malek 7zin?",e="Demande à un ami pourquoi il est triste.",r=["3lach nta 7zin? || Pourquoi| es-tu| triste ?","malek 7zin? || Pourquoi es-tu| triste ?","3lach 7zin? || Pourquoi| es-tu triste ?","nta 7zin, 3lach? || Tu| es triste,| pourquoi ?","malek? 3lach nta 7zin? || Qu’est-ce que tu as ?| Pourquoi| es-tu| triste ?","3lach katban{tu_as_l’air} 7zin? || Pourquoi| as-tu l’air| triste ?"])
E(1,'replique',Q,'mzaj 7zin','vocabulaire',"malek ouvre la conversation sans juger.",x="Ton ami est assis seul et ne parle pas. Tu veux savoir ce qu’il a.",c=[("malek? katban mtwetter. || Qu’est-ce que tu as ?| Tu as l’air| tendu.",True,"Oui : une question simple, puis ce que tu remarques."),("ana nacheT lyouma! || Moi,| je suis de bonne humeur| aujourd’hui !",False,"Tu parles de toi, pas de lui."),("gles! || Assieds-toi !",False,"Il est déjà assis.")])
E(1,'saisie',R,'nachet mzaj','vocabulaire',"nacheT, ou f mzaj mezyan.",e="Ta collègue te demande : « kif dayr lyouma? » Réponds que tu es de bonne humeur.",r=["ana nacheT. || Je| suis de bonne humeur.","ana nachTa. || Je| suis de bonne humeur.","nacheT! || Je suis de bonne humeur !","nachTa! || Je suis de bonne humeur !","lyouma ana nacheT. || Aujourd’hui,| je| suis de bonne humeur.","lyouma ana nachTa. || Aujourd’hui,| je| suis de bonne humeur.","ana f mzaj mezyan{bon#adjectif}. || Je| suis de|3 bonne |2humeur.","f mzaj mezyan{bon#adjectif}. || De|2 bonne |1humeur.","lyouma ana f mzaj mezyan{bon#adjectif}. || Aujourd’hui,| je| suis de|4 bonne |3humeur."])
u.lecon(1,"Tu as l’air triste","décrire l’état d’une personne en ce moment.",(0,4),['gales wa9ef 7zin','mtwetter nachet mzaj'],"Qui est assis, qui est debout ? Repère la fin du mot.",'participe-actif-p-1 participe-actif-p-3 participe-actif-p-6',
 ("« Hajar est assise » se dit :",["hajar katgles","hajar gales","hajar galsa"],2,"Un état, au féminin : galsa."),'participe-actif',"Décrire les gens autour de toi : assis, debout, tristes ou joyeux.")
# 2
E(2,'qcm',C,'n:exprimer-emotion','vocabulaire',"kan7ess b rasi : « je me sens ».",p="kan7ess_b_rasi 7zin lyouma. || Je me sens| triste| aujourd’hui.",c=["J’ai mal à la tête aujourd’hui.","Je me sens triste aujourd’hui.","Tu as l’air triste aujourd’hui."],b=1)
E(2,'trou',"Compléter : je ressens de la peur",'n:exprimer-emotion 5ouf','vocabulaire',"kan7ess est suivi de b : kan7ess b l5ouf.",p="kan7ess b l5ouf. || Je ressens|1,2 de la peur.",s=1,d=['men','3la'])
E(2,'transformation',"Dire la même chose de Salma",'n:exprimer-emotion','personne',"Pour elle : kat7ess b rasha, et l’adjectif au féminin.",p="karim kay7ess_b_rasou 3eyyan. || Karim| se sent| fatigué.",r=["salma kat7ess_b_rasha 3eyyana. || Salma| se sent| fatiguée."])
E(2,'ordre',O,'fer7a n:exprimer-emotion','ordre',"L’adjectif suit le nom : fer7a kbira.",p="7essit b fer7a kbira. || J’ai ressenti|1,2 une |3grande |2joie.",o=[])
E(2,'trou',"Compléter : la peur",'5ouf','vocabulaire',"l5ouf : la peur. men l5ouf : de peur.",p="ma_ghadich nn3es men l5ouf. || Je ne vais pas| dormir| de| peur.",s=3,d=['lfer7a','l7oubb'])
E(2,'association',"Relier chaque mot à son sens",'5ouf fer7a 7oubb 2i7sas mou7rij','vocabulaire',"2i7sas vient de la même famille que kan7ess.",a=[('5ouf','peur'),('fer7a','joie'),('7oubb','amour'),('2i7sas','sentiment, sensation'),('mou7rij','gênant, embarrassant')])
E(2,'conjugaison',"Conjuguer « avoir peur » au présent négatif, avec « je »",'5af/present','negation',"« Je » : ma kan5afch.",v=('5af','present','1s','negatif'),p="ma_kan5afch men ssafar. || Je n’ai pas peur| des|2 voyages.")
E(2,'saisie',W,'n:exprimer-emotion','vocabulaire',"kan7ess b rasi, puis l’adjectif, accordé avec toi.",e="Dis que tu te sens fatigué. (fatigué : 3eyyan)",r=["kan7ess_b_rasi 3eyyan. || Je me sens| fatigué.","kan7ess_b_rasi 3eyyana. || Je me sens| fatiguée.","ana kan7ess_b_rasi 3eyyan. || Moi,| je me sens| fatigué.","ana kan7ess_b_rasi 3eyyana. || Moi,| je me sens| fatiguée.","kan7ess_b_rasi 3eyyan chwiya. || Je me sens |2un peu |1fatigué.","kan7ess_b_rasi 3eyyana chwiya. || Je me sens |2un peu |1fatiguée."])
E(2,'saisie',W,'5af','negation',"À un homme : ma t5afch. À une femme : ma t5afich.",e="Un ami, ou une amie, a peur du chien de ton voisin. Dis-lui : « N’aie pas peur ! »",r=["ma_t5afch{n’aie_pas_peur,_à_un_homme}! || N’aie pas peur !","ma_t5afich! || N’aie pas peur !","ma_t5afch{n’aie_pas_peur,_à_un_homme} mennou! || N’aie pas peur| de lui !","ma_t5afich mennou! || N’aie pas peur| de lui !"])
E(2,'replique',Q,'mou7rij 7chemt','vocabulaire',"mou7rij pour la situation, 7chemt pour ce que tu as ressenti.",x="Au bureau, tu as oublié le nom d’un collègue devant tout le monde. Le soir, tu racontes.",c=[("hadchi kan mou7rij! 7chemt bezzaf. || 0,1C’était| gênant !|3 J’ai été |4très |3gêné.",True,"Oui : la situation, puis ton émotion."),("7essit b fer7a kbira. || J’ai ressenti|1,2 une |3grande |2joie.",False,"Ce n’était pas un bon moment."),("nta 7chemti! || Toi,| tu as été gêné !",False,"C’est toi qui as été gêné : 7chemt.")])
E(2,'saisie',R,'n:exprimer-emotion','vocabulaire',"kan7ess b rasi 7sen, « je me sens mieux ».",e="Hier, tu étais malade. On te demande : « kat7ess b rasek 7sen? » Réponds que oui, tu te sens mieux.",r=["iyeh, kan7ess_b_rasi 7sen. || Oui,| je me sens| mieux.","iyeh kan7ess_b_rasi 7sen. || Oui,| je me sens| mieux.","iyeh, daba kan7ess_b_rasi 7sen. || Oui,| maintenant,| je me sens| mieux.","kan7ess_b_rasi 7sen. || Je me sens| mieux.","iyeh, kan7ess_b_rasi 7sen, choukran. || Oui,| je me sens| mieux,| merci."])
u.lecon(2,"Je me sens…","dire ce que je ressens.",(5,9),['5ouf 5af fer7a','7oubb 2i7sas mou7rij 7chemt'],"Écoute ce qui vient après kan7ess : un nom, ou rasi ?",'exprimer-emotion-p-1 exprimer-emotion-p-3 exprimer-emotion-p-5',
 ("Pour elle, « elle se sent fatiguée » se dit :",["kat7ess b rasi 3eyyana","kat7ess b rasha 3eyyana","kat7ess b rasha 3eyyan"],1,"rasha pour « elle-même », et l’adjectif au féminin."),'exprimer-emotion',"Dire comment tu te sens aujourd’hui.")
# 3
E(3,'qcm',C,'n:cause-emotion nadem','vocabulaire',"nadem 3la : « qui regrette ».",p="karim nadem 3la dakchi lli gal. || Karim| regrette|2,3 ce| qu’|il a dit.",c=["Karim regrette ce qu’il a dit.","Karim a oublié ce qu’il a dit.","Karim répète ce qu’il a dit."],b=0)
E(3,'trou',"Compléter : fâchée contre moi",'n:cause-emotion','vocabulaire',"ghDban est suivi de 3la.",p="3lach nti ghDbana 3liya? || Pourquoi| es-tu| fâchée| contre moi ?",s=3,d=['biya','fiya'])
E(3,'transformation',"Salma parle. Faire dire la même chose à Karim",'n:cause-emotion','accord',"Au masculin : 5ayef. La préposition ne change pas.",p="ana 5ayfa men lmti7an. || J’|ai peur| de| l’examen.",r=["ana 5ayef men lmti7an. || J’|ai peur| de| l’examen."])
E(3,'ordre',O,'n:cause-emotion','ordre',"L’émotion, sa préposition, puis la cause.",p="mama mchTouna 3la 5ouya. || Maman| est inquiète| pour| mon frère.",o=[])
E(3,'trou',"Compléter : content de",'n:cause-emotion','vocabulaire',"fer7an est suivi de b.",p="ana fer7ana b had l5bar. || Je| suis contente|2,3 de cette| nouvelle.",s=2,d=['men','3la'])
E(3,'association',"Relier chaque mot à son sens",'kanghir chouja3 mfe99es nadem kay5le3','vocabulaire',"nadem vient de ndemt, « j’ai regretté ».",a=[('kanghir','je suis jaloux'),('chouja3','courageux'),('mfe99es','contrarié, dépité'),('nadem','qui regrette'),('kay5le3','ça fait peur')])
E(3,'conjugaison',"Conjuguer « avoir peur » au passé, avec « elle »",'5af/passe','personne',"« Elle » : 5afet.",v=('5af','passe','3sf','affirmatif'),p="salma 5afet men lmouch. || Salma| a eu peur| du|3 chat.")
E(3,'saisie',W,'n:cause-emotion 5af','vocabulaire',"kan5af men : men introduit ce qui fait peur.",e="Dis que tu as peur des chiens. (les chiens : lklab)",r=["kan5af men lklab. || J’ai peur| des|2 chiens.","ana kan5af men lklab. || Moi,| j’ai peur| des|3 chiens.","ana 5ayef men lklab. || J’|ai peur| des|3 chiens.","ana 5ayfa men lklab. || J’|ai peur| des|3 chiens."])
E(3,'saisie',W,'3yit-men','vocabulaire',"3yit men, puis le nom.",e="Dis que tu en as assez des embouteillages. (les embouteillages : zz7am)",r=["3yit_men zz7am. || J’en ai assez des| embouteillages.","ana 3yit_men zz7am. || Moi,| j’en ai assez des| embouteillages.","3yit_men had zz7am. || J’en ai assez de| ces| embouteillages."])
E(3,'replique',Q,'b9a-fiya-l7al','vocabulaire',"b9a fiya l7al : ta peine, sans accuser personne.",x="Ton ami part vivre loin. Il te l’annonce. Tu es triste, mais tu veux rester gentil.",c=[("kanghir mennek{de_toi}! || Je suis jaloux| de toi !",False,"Ce n’est pas ce que tu ressens."),("3yit_mennek! || J’en ai assez de toi !",False,"C’est blessant."),("b9a_fiya_l7al! ghadi_ntwe77echek. || Ça me fait de la peine !| Tu vas me manquer.",True,"Oui : tu dis ta peine, avec affection.")])
E(3,'saisie',R,'n:cause-emotion','vocabulaire',"7it introduit la raison.",e="On te demande : « 3lach nta fer7an? » Réponds que c’est parce que tu as réussi. (j’ai réussi : nje7t)",r=["7it nje7t. || Parce que| j’ai réussi.","fer7an 7it nje7t. || Je suis content| parce que| j’ai réussi.","fer7ana 7it nje7t. || Je suis contente| parce que| j’ai réussi.","ana fer7an 7it nje7t. || Je| suis content| parce que| j’ai réussi.","ana fer7ana 7it nje7t. || Je| suis contente| parce que| j’ai réussi.","7it nje7t f lmti7an. || Parce que| j’ai réussi|2,3 l’examen."])
u.lecon(3,"De quoi as-tu peur ?","dire la cause d’une émotion.",(10,13),['kanghir chouja3 mfe99es nadem','kay5le3 3yit-men b9a-fiya-l7al'],"Après chaque émotion, note la préposition.",'cause-emotion-p-1 cause-emotion-p-2 cause-emotion-p-5',
 ("« Ma sœur me manque » se dit :",["twe77echt 5ti","twe77echt men 5ti","twe77echt 3la 5ti"],0,"twe77echt n’a pas de préposition."),'cause-emotion',"Dire ce qui te fait peur et ce qui te rend content.")
# 4
E(4,'qcm',C,'ma-krehtch','vocabulaire',"ma krehtch, mot à mot « je n’ai pas détesté », dit une envie.",p="ma_krehtch nmchi l lb7er. || J’aimerais bien| aller| à| la mer.",c=["Je déteste aller à la mer.","Je n’aime plus la mer.","J’aimerais bien aller à la mer."],b=2)
E(4,'trou',"Compléter : je déteste",'kankreh','vocabulaire',"kankreh est fort. ma krehtch veut dire presque le contraire.",p="kankreh zz7am. || Je déteste| les embouteillages.",s=0,d=['ma_krehtch','kant7emmel'])
E(4,'transformation',"Dire que c’est fini : au passé, avec kount",'n:participe-actif mrewwen','temps',"Au passé, kount passe devant ; le participe ne change pas.",p="ana mrewwen. || Je| suis perturbé.",r=["kount mrewwen. || J’étais| perturbé.","ana kount mrewwen. || Moi,| j’étais| perturbé."])
E(4,'ordre',O,'fre7','ordre',"Le verbe, melli, puis l’événement.",p="fre7t melli cheftek. || J’ai été content| quand| je t’ai vu.",o=[[1,2,0]])
E(4,'conjugaison',"Conjuguer « être content » au passé, avec « tu », à un homme",'fre7/passe','personne',"« Tu » au passé : fre7ti.",v=('fre7','passe','2sm','affirmatif'),p="wach fre7ti b lkadou? || Est-ce que| tu as été content| du|3 cadeau ?")
E(4,'association',"Relier chaque mot à son sens",'radi mrewwen kant7emmel m5nou9 kankreh','vocabulaire',"kant7emmel s’emploie surtout au négatif.",a=[('radi','satisfait'),('mrewwen','embrouillé, perturbé'),('kant7emmel','je supporte'),('m5nou9','oppressé, qui étouffe'),('kankreh','je déteste')])
E(4,'trou',"Compléter : satisfaite de nous",'radi','accord',"Grand-mère : raDya. « De nous » : 3lina.",p="jedda raDya 3lina. || Grand-mère| est satisfaite| de nous.",s=1,d=['raDi','galsa'])
E(4,'saisie',W,'kant7emmel','negation',"ma kant7emmelch. On peut aussi dire kankreh.",e="Dis que tu ne supportes pas le bruit. (le bruit : SSda3)",r=["ma_kant7emmelch SSda3. || Je ne supporte pas| le bruit.","ana ma_kant7emmelch SSda3. || Moi,| je ne supporte pas| le bruit.","kankreh SSda3. || Je déteste| le bruit.","ma_kan7melch SSda3. || Je ne supporte pas| le bruit.","ana ma_kan7melch SSda3. || Moi,| je ne supporte pas| le bruit."])
E(4,'saisie',W,'ma-krehtch','vocabulaire',"ma krehtch, puis le verbe court.",e="Dis que tu aimerais bien boire un café. (boire, avec « je » : nchreb)",r=["ma_krehtch nchreb 9ahwa. || J’aimerais bien| boire| un café.","ma_krehtch nchreb l9ahwa. || J’aimerais bien| boire| le café.","ma_krehtch nchreb chi 9ahwa. || J’aimerais bien| boire|2,3 un café.","ma_krehtch nchreb wa7ed l9ahwa. || J’aimerais bien| boire|2,3 un café.","ana ma_krehtch nchreb 9ahwa. || Moi,| j’aimerais bien| boire| un café."])
E(4,'replique',Q,'fre7','vocabulaire',"fre7t lik : « je suis content pour toi ».",x="Une amie te dit : « nje7t f lmti7an! »",c=[("mebrouk! fre7t lik bezzaf. || Félicitations !|1,2 Je suis |3très |1content |2pour toi.",True,"Oui : une félicitation, puis ta joie pour elle."),("3lach nti nadma? || Pourquoi| as-tu| des regrets ?",False,"Elle n’a rien à regretter."),("ma_kant7emmelch lmti7an. || Je ne supporte pas| l’examen.",False,"Tu parles de toi : ce n’est pas le moment.")])
E(4,'saisie',R,'n:participe-actif 5af','negation',"machi 5ayef, ou ma 5ayefch.",e="Avant un voyage en avion, on te demande : « wach nta 5ayef? » Réponds que non, tu n’as pas peur.",r=["lla, ma_5ayefch. || Non,| je n’ai pas peur.","lla, ana ma_5ayefch. || Non,| moi,| je n’ai pas peur.","lla, ana ma_5ayfach. || Non,| moi,| je n’ai pas peur.","lla, ma_5ayfach. || Non,| je n’ai pas peur.","lla, ana machi 5ayef. || Non,| moi,| je n’ai pas| peur.","lla, ana machi 5ayfa. || Non,| moi,| je n’ai pas| peur.","lla, machi 5ayef. || Non,| je n’ai pas| peur.","lla, machi 5ayfa. || Non,| je n’ai pas| peur.","lla, ma_kan5afch. || Non,| je n’ai pas peur.","lla, ana ma_kan5afch. || Non,| moi,| je n’ai pas peur."])
u.lecon(4,"J’aime, je déteste","dire ce que j’aime, ce que je déteste et ce que je ne supporte pas.",(14,16),['fre7 radi kankreh ma-krehtch','mrewwen kant7emmel m5nou9'],"Repère les mots qui décrivent un état en ce moment.",'participe-actif-p-4 participe-actif-p-7 participe-actif-p-8',
 ("Que veut dire « ma krehtch nmchi » ?",["Je déteste y aller","J’aimerais bien y aller","Je n’y suis pas allé"],1,"ma krehtch : une envie dite doucement."),'participe-actif',"Dire ce que tu aimes et ce que tu ne supportes pas.")
# 5
E(5,'qcm',C,'mt7emmes','vocabulaire',"mt7emmes : on attend quelque chose avec envie.",p="ana mt7emmes bezzaf! || Je| suis |2très |1enthousiaste !",c=["Je suis très enthousiaste !","Je suis très fatigué !","Je suis très en retard !"],b=0)
E(5,'trou',"Compléter : il sourit",'kaybtasem','vocabulaire',"kaybtasem : « il sourit ».",p="jeddi dima kaybtasem. || Mon grand-père|2 sourit |1toujours.",s=2,d=['kaybki','kay5le3'])
E(5,'transformation',"Karim parle. Faire dire la même chose à Salma",'msdoum mtfa2el','accord',"Au féminin : mSdouma, mtfa2la.",p="ana mSdoum, walakin mtfa2el. || Je| suis choqué,| mais| optimiste.",r=["ana mSdouma, walakin mtfa2la. || Je| suis choquée,| mais| optimiste."])
E(5,'ordre',O,'tfaje2t','ordre',"tfaje2t melli : « j’ai été surpris quand… ».",p="tfaje2t melli sme3t l5bar. || J’ai été surpris| quand| j’ai entendu| la nouvelle.",o=[[1,2,3,0]])
E(5,'trou',"Compléter : regrette",'n:cause-emotion nadem','accord',"Salma est une femme : nadma.",p="salma nadma 3la dakchi. || Salma| regrette|2,3 cela.",s=1,d=['nadem','raDi'])
E(5,'association',"Relier chaque mot à son sens",'kaybtasem mt7emmes msdoum tfaje2t mtfa2el','vocabulaire',"tfaje2t : une surprise ; mSdoum : un choc.",a=[('kaybtasem','il sourit'),('mt7emmes','enthousiaste, impatient'),('msdoum','choqué, sous le choc'),('tfaje2t','j’ai été surpris'),('mtfa2el','optimiste')])
E(5,'conjugaison',"Conjuguer « être content » au futur, avec « ils »",'fre7/futur','personne',"« Ils » : ghadi yfer7ou.",v=('fre7','futur','3p','affirmatif'),p="ghadi_yfer7ou bezzaf. || Ils vont être |1très |0contents.")
E(5,'saisie',W,'n:exprimer-emotion n:cause-emotion','vocabulaire',"twe77echt, puis directement la personne.",e="Tu vis loin de ta famille. Dis que ta mère te manque beaucoup.",r=["twe77echt mama bezzaf. || 1Ma mère |0me manque |2beaucoup.","twe77echt bezzaf mama. || 2Ma mère |0me manque |1beaucoup.","twe77echt mama. || 1Ma mère |0me manque.","twe77echt mmi bezzaf. || 1Ma mère |0me manque |2beaucoup.","twe77echt mmi. || 1Ma mère |0me manque.","twe77echt lwalida bezzaf. || 1Ma mère |0me manque |2beaucoup.","twe77echt lwalida. || 1Ma mère |0me manque."])
E(5,'saisie',W,'tfaje2t fre7','vocabulaire',"tfaje2t, puis melli.",e="Un ami arrive sans prévenir. Dis : « J’ai été surpris quand je t’ai vu. »",r=["tfaje2t melli cheftek. || J’ai été surpris| quand| je t’ai vu.","tfaje2t fach cheftek. || J’ai été surpris| quand| je t’ai vu.","fach cheftek, tfaje2t. || Quand| je t’ai vu,| j’ai été surpris.","melli cheftek, tfaje2t. || Quand| je t’ai vu,| j’ai été surpris.","ana tfaje2t melli cheftek. || Moi,| j’ai été surpris| quand| je t’ai vu."])
E(5,'replique',Q,'mtfa2el chouja3','vocabulaire',"Encourager : reconnaître la peur, puis donner confiance.",x="Demain, ton amie a un examen. Elle te dit : « ana mtwettra bezzaf. »",c=[("3lach nti mtfa2la? || Pourquoi| es-tu| optimiste ?",False,"Elle vient de te dire le contraire."),("ma_t5afich, ghadi_tnej7i. || N’aie pas peur,| tu vas réussir.",True,"Oui : tu la rassures, au féminin."),("kan5af mennek. || J’ai peur| de toi.",False,"Ce n’est pas une réponse.")])
E(5,'saisie',R,'n:exprimer-emotion','vocabulaire',"Un adjectif suffit, ou kan7ess b rasi.",e="À la fin de la journée, un ami te demande : « kif kat7ess b rasek? » Réponds que tu es fatigué, mais content.",r=["ana 3eyyan, walakin fer7an. || Je| suis fatigué,| mais| content.","ana 3eyyana, walakin fer7ana. || Je| suis fatiguée,| mais| contente.","3eyyan, walakin fer7an. || Fatigué,| mais| content.","3eyyana, walakin fer7ana. || Fatiguée,| mais| contente.","kan7ess_b_rasi 3eyyan, walakin fer7an. || Je me sens| fatigué,| mais| content.","kan7ess_b_rasi 3eyyana, walakin fer7ana. || Je me sens| fatiguée,| mais| contente.","3eyyan w fer7an. || Fatigué| et| content.","3eyyana w fer7ana. || Fatiguée| et| contente.","ana 3eyyan w fer7an. || Je| suis fatigué| et| content.","ana 3eyyana w fer7ana. || Je| suis fatiguée| et| contente."])
u.lecon(5,"Il sourit !","raconter une surprise et encourager quelqu’un.",(17,19),['kaybtasem mt7emmes msdoum','tfaje2t mtfa2el'],"Repère ce que chacun ressent, et pourquoi.",'cause-emotion-p-6 cause-emotion-p-8 cause-emotion-p-10',
 ("« J’ai peur pour mon frère » se dit :",["ana 5ayef men 5ouya","ana 5ayef b 5ouya","ana 5ayef 3la 5ouya"],2,"5ayef men : ce qui fait peur. 5ayef 3la : la personne pour qui on s’inquiète."),'cause-emotion',"Raconter une bonne surprise.",True)
u.defs('''
nit ; نيت ; adverbe ; - ; - ; vraiment, justement
kanTir ; كنطير ; verbe ; - ; kan.كن.p+Tir.طير.r ; je vole
kayjibou ; كيجيبو ; verbe ; a2-17-jab ; kay.كي.p+jib.جيب.r+ou.و.s ; ils apportent
ma_kan2amench ; ما كنآمنش ; verbe ; - ; - ; je ne crois pas
katghir ; كتغير ; verbe ; kanghir ; kat.كت.p+ghir.غير.r ; tu es jaloux
nchoufha ; نشوفها ; verbe ; a1-02-chaf ; n.ن.p+chouf.شوف.r+ha.ها.o ; la voir, avec « je »
kanban ; كنبان ; verbe ; b1-39-ban ; kan.كن.p+ban.بان.r ; j’ai l’air
bidoun ; بدون ; preposition ; - ; - ; sans (mot soigné)
ma_7chemtich ; ما حشمتيش ; verbe ; 7chemt ; - ; tu n’as pas honte
ghadi_n7chem ; غادي نحشم ; verbe ; 7chemt ; - ; j’aurai honte
jihtek ; جيهتك ; nom ; - ; jiht.جيهت.r+ek.ك.o ; ton côté
f7ali ; فحالي ; expression ; - ; - ; chez moi, de mon côté
liyyamat ; اليامات ; nom ; - ; l.ال.a+iyyamat.يامات.r ; les jours
ll5ra ; الّخرة ; adjectif ; - ; - ; derniers
TTir ; الطير ; nom ; - ; T.ال.a+Tir.طير.r ; l’oiseau
lghouSn ; الغصن ; nom ; - ; l.ال.a+ghouSn.غصن.r ; la branche
tani ; تاني ; adverbe ; - ; - ; encore, de nouveau
lme39oul ; المعقول ; nom ; - ; l.ال.a+me39oul.معقول.r ; le sérieux ; avec b : vraiment
trewwenti ; تروّنتي ; verbe ; mrewwen ; trewwen.تروّن.r+ti.تي.s ; tu as été perturbé
9adra ; قادرة ; adjectif ; b1-40-9der ; 9adr.قادر.r+a.ة.s ; capable, au féminin
dwit ; دويت ; verbe ; - ; dwi.دوي.r+t.ت.s ; j’ai parlé
moudda ; مدّة ; nom ; a2-33-mouda ; - ; durée, moment
ma_labesch ; ما لابسش ; adjectif ; a1-11-labes ; - ; je ne porte pas
''')
ec=u.ec
for r,t in [
(4211,"malek katban{tu_as_l’air} 7zin bezzaf? || Pourquoi| as-tu l’air|3 si |2triste ?"),
(11478,"bla bik kankoun 7zin. || Sans| toi,| je suis| triste."),
(7198,"kan7ess b l5ouf. || Je ressens|1,2 de la peur."),
(5026,"rah machi 5ouf nit. || 0,1Ce n’est pas |3vraiment |2de la peur."),
(9438,"ana kanTir b lfer7a. || Moi,| je vole|2,3 de joie."),
(12507,"l7ayawanat kayjibou m3ahoum fer7a kbira. || Les animaux| apportent| avec eux|4 une grande |3joie."),
(8232,"l7oubb S3ib. || L’amour| est difficile."),
(8233,"l7oubb zwin. || L’amour| est beau."),
(8236,"ma_kan2amench b l7oubb. || Je ne crois pas|1,2 à l’amour."),
(798,"kanghir! || Je suis jaloux !"),
(797,"nta ghir katghir 7it ana 7sen mennek. || Tu| es |1simplement |2jaloux| parce que| je| suis meilleur| que toi."),
(4979,"ana mt7emmsa bezzaf nchoufha. || Je| suis |2très |1impatiente| de la voir."),
(9816,"kount mSdoum. || J’étais| sous le choc."),
(5809,"ana nadem 3la hadchi. || Je| regrette|2,3 cela."),
(8545,"kayban mtwetter. || Il a l’air| tendu."),
(4974,"wach kanban chwiya mtwettra? || Est-ce que| j’ai l’air| un peu| tendue ?"),
(394,"ma_krehtch. || J’aimerais bien."),
(4270,"Sara7a, ma_krehtch. || Franchement,| j’aimerais bien."),
(3660,"ma_krehtch ntmechcha chwiya. || J’aimerais bien| marcher| un peu."),
(7990,"2i7sas zwin. || 1Un beau |0sentiment."),
(8212,"bidoun 2i7sas. || Sans| sentiment."),
(7158,"wach ma_7chemtich? || Est-ce que| tu n’as pas honte ?"),
(11361,"ma_t7chemch. || Ne sois pas gêné."),
(4813,"3lach ghadi_n7chem? || Pourquoi| aurais-je honte ?"),
(8610,"b9a_fiya_l7al men jihtek. || Je suis triste| pour| toi."),
(11354,"b9a_fiya_l7al, 5aSSni nmchi f7ali. || Ça me fait de la peine,| je dois| partir| chez moi."),
(592,"kount mfe99eS had liyyamat ll5ra. || J’étais| contrarié| ces|2,3 derniers jours."),
(8181,"gales m3a rasi. || Je suis assis|1,2 tout seul."),
(8513,"TTir gales fou9 lghouSn. || L’oiseau| est posé| sur| la branche."),
(2076,"2idan, bghiti tb9a gales hna tani? || Donc,| tu veux| rester| assis| ici| encore ?"),
(4380,"ana ba9i wa9ef! || Moi,| je suis encore| debout !"),
(6747,"hadi lwe7da wa9fa. || Il est| une heure| pile."),
(695,"ana nacheT b lme39oul had llila! || Je| suis |2,3vraiment |1de bonne humeur|4 ce| soir !"),
(851,"ah, ana nacheT. || Oui,| je| suis content."),
(849,"w nti, wach nachTa? || Et| toi,| est-ce que| tu es contente ?"),
(248,"nari, hadchi kay5le3! || Mon Dieu,| ça| fait peur !"),
(499,"hadchi kay5le3. || Ça| fait peur."),
(7667,"dima kaybtasem l nnas. || 1Il sourit |0toujours |2aux| gens."),
(8345,"kaybtasem. || Il sourit."),
(3002,"3yit_mennek. || J’en ai assez de toi."),
(3034,"ah, 3yit_men TTabi3a. || Oh,| j’en ai assez de| la nature."),
(691,"ghatkoun trewwenti nit. || Tu as dû| être perturbé,| vraiment."),
(3021,"houwa chouja3 bezzaf. || Il| est |2très |1courageux."),
(7683,"ma_b9itch 9adra nt7emmel mazal. || 0Je ne |1peux |0,3plus |2supporter."),
(6196,"nta machi dima f mzaj 5ayeb. || Tu| n’es pas| toujours| de|5 mauvaise |4humeur."),
(1052,"wach kat5af{tu_as_peur} men DDlam{l’obscurité}? || Est-ce que| tu as peur| du|3 noir ?"),
(743,"ma_t5afch{n’aie_pas_peur,_à_un_homme}! || N’aie pas peur !"),
(7167,"kan5af men lklab. || J’ai peur| des|2 chiens."),
(8222,"kan5af men DDlam{l’obscurité}. || J’ai peur| du|2 noir."),
(9822,"kan5af nb9a bou7di. || J’ai peur| de rester| tout seul."),
(4465,"fre7t melli dwit m3ak. || J’ai été content| quand| j’ai parlé| avec toi."),
(7564,"ana na3es. || Je| dors."),
(8347,"houwa na3es. || Il| dort."),
(6652,"hadi moudda w houwa na3es. || 0,1Cela fait longtemps|2,3 qu’il| dort."),
(8437,"houwa fer7an. || Il| est content."),
(4632,"3lach nta mchToun 3liha? || Pourquoi| es-tu| inquiet| pour elle ?"),
(2339,"wach nta 5ayef? || Est-ce que| tu| as peur ?"),
(2187,"ana ma_5ayefch. || Moi,| je n’ai pas peur."),
(9827,"ana 5ayfa 3la SSe77a dyalha. || Je| suis inquiète| pour|4 sa |3santé."),
(8061,"ma_kan7ess_b_walou. || Je ne ressens rien."),
(9019,"ana ma_labesch tt9acher. || Moi,| je ne porte pas| de chaussettes."),
]: ec(r,t)

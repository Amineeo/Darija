from u61c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
l7ella9 ; الحلّاق ; nom ; - ; l.ال.a+7ella9.حلّاق.r ; le coiffeur
kantsennaha ; كنتسنّاها ; verbe ; a1-14-tsenna ; kan.كن.p+tsenna.تسنّا.r+ha.ها.o ; je l’attends
nt3echcha ; نتعشّى ; verbe ; - ; n.ن.p+t3echcha.تعشّى.r ; dîner, avec « je »
''')
# 1
E(1,'qcm',C,'fin-ghberti','vocabulaire',"fin ghberti? : un reproche affectueux.",p="nadia! ghbour_hada! fin_ghberti? || Nadia !| Ça fait longtemps !| Où étais-tu passée ?",c=["Nadia ! Tu es en retard ! Où habites-tu ?","Nadia ! Ça fait longtemps ! Où étais-tu passée ?","Nadia ! Quoi de neuf ? Où vas-tu ?"],b=1)
E(1,'trou',"Compléter : exactement",'b-debt','vocabulaire',"bDDebT : exactement.",p="chnou w9e3 bDDebT? || Que| s’est-il passé| exactement ?",s=2,d=['bzzerba','bchwiya'])
E(1,'transformation',"Même phrase, à une femme",'n:faire-repeter','accord',"À une femme : 3awdi.",p="3awed 3afak, ma_sme3tch. || Répète,| s’il te plaît,| je n’ai pas entendu.",r=["3awdi 3afak, ma_sme3tch. || Répète,| s’il te plaît,| je n’ai pas entendu."])
E(1,'ordre',O,'f-5barek','ordre',"L’annonce, puis la nouvelle.",p="f_5barek? nadia l9at l5edma! || Tu es au courant ?| Nadia| a trouvé| du travail !")
E(1,'association',A,'ach-kat3awed fin-ghberti ghbour f-5barek b-debt','vocabulaire',"ach kat3awed? ouvre la conversation ; f 5barek? annonce une nouvelle.",a=[('ach-kat3awed','quoi de neuf ?'),('fin-ghberti','où étais-tu passé ?'),('ghbour','ça fait longtemps !'),('f-5barek','tu es au courant ?'),('b-debt','exactement')])
E(1,'trou',"Compléter : tu as dit",'n:faire-repeter b1-38-gal','personne',"« Tu » au passé : gelti.",p="sme7_liya, chnou gelti? || Pardon,|1,2 qu’est-ce que tu as dit ?",s=2,d=['gelt','katgoul'])
E(1,'trou',"Compléter : quoi de neuf ?",'ach-kat3awed','vocabulaire',"ach kat3awed? : que racontes-tu ?",p="salam a sa7bi, ach_kat3awed? || Salut,|1,2 mon ami,| quoi de neuf ?",s=3,d=['f_5barek','bDDebT'])
E(1,'saisie',W,'n:faire-repeter','personne',"chnou, puis gelti.",e="Tu n’as pas entendu un ami. Demande-lui : « Pardon, qu’est-ce que tu as dit ? » (pardon : sme7 liya)",r=["sme7_liya, chnou gelti? || Pardon,|1,2 qu’est-ce que tu as dit ?","chnou gelti? ||0,1 Qu’est-ce que tu as dit ?","sme7_liya, ach gelti? || Pardon,|1,2 qu’est-ce que tu as dit ?"])
E(1,'saisie',W,'ghbour fin-ghberti','vocabulaire',"ghbour hada, puis fin ghberti.",e="Tu croises un ami perdu de vue. Dis-lui : « Ça fait longtemps ! Où étais-tu passé ? »",r=["ghbour_hada! fin_ghberti? || Ça fait longtemps !| Où étais-tu passé ?","wa ghbour_hada! fin_ghberti? ||0,1 Ça fait longtemps !| Où étais-tu passé ?","fin_ghberti? ghbour_hada! || Où étais-tu passé ?| Ça fait longtemps !"])
E(1,'replique',Q,'n:faire-repeter','vocabulaire',"Faire répéter sans se bloquer.",x="Au marché, la vendeuse te donne le prix si vite que tu n’entends rien. Que dis-tu ?",c=[("fin_ghberti? || Où étais-tu passée ?",False,"Cela se dit à une amie qu’on n’a pas vue depuis longtemps."),("bDDebT! || Exactement !",False,"Tu approuves un prix que tu n’as pas compris."),("sme7i_liya, ch7al gelti? || Pardon,| combien| as-tu dit ?",True,"Oui : tu demandes juste ce qui te manque.")])
E(1,'saisie',R,'n:faire-repeter','vocabulaire',"Dis ce que tu n’as pas compris : le dernier mot.",e="On te demande : « fhemti koulchi? » Réponds : « Non, je n’ai pas compris le dernier mot. » (le dernier : lle5ra)",r=["la, ma_fhemtch lkelma lle5ra. || Non,| je n’ai pas compris|3 le dernier |2mot.","ma_fhemtch lkelma lle5ra. || Je n’ai pas compris|2 le dernier |1mot.","la, ma_fhemtch lkelma lle5ra. 3awed 3afak. || Non,| je n’ai pas compris|3 le dernier |2mot.| Répète,| s’il te plaît."])
u.lecon(1,"Qu’est-ce que tu as dit ?","retrouver un ami et faire répéter sans me bloquer.",(0,3),['fin-ghberti ghbour ach-kat3awed','f-5barek b-debt'],"Repère les trois façons de faire répéter.",'faire-repeter-p-1 faire-repeter-p-2 faire-repeter-p-3',
 ("« Qu’est-ce que tu as dit ? » se dit :",["chnou gelt?","chnou gelti?","3lach gelti?"],1,"gelti : tu as dit. gelt : j’ai dit."),'faire-repeter',"Relancer une conversation que je n’ai pas suivie.")
# 2
E(2,'qcm',C,'n:formes-rapides','vocabulaire',"ghaytzewwej : ghadi ytzewwej, dit vite.",p="driss ghaytzewwej! || Driss| va se marier !",c=["Driss s’est marié !","Driss ne se mariera pas !","Driss va se marier !"],b=2)
E(2,'trou',"Compléter : en tout cas",'3la-koul-7al','vocabulaire',"3la koul 7al conclut.",p="3la_koul_7al, choukran! || En tout cas,| merci !",s=0,d=['f_5barek','fin_ghberti'])
E(2,'transformation',"Dire la même chose plus vite, avec gha-",'n:formes-rapides','temps',"ghadi nmchi se colle : ghanmchi.",p="ghadi_nmchi daba. || Je vais partir| maintenant.",r=["ghanmchi daba. || Je vais partir| maintenant."])
E(2,'ordre',O,'n:formes-rapides','ordre',"wach, le verbe collé à gha-, puis avec qui.",p="wach ghatji m3ana? || Est-ce que| tu vas venir| avec nous ?")
E(2,'association',A,'wayli awddi 3la-koul-7al bl-mounasaba 3ad','vocabulaire',"bl mounasaba ouvre un sujet ; 3la koul 7al le ferme.",a=[('wayli','quoi ! vraiment ?'),('awddi','eh bien, disons'),('3la-koul-7al','en tout cas, de toute façon'),('bl-mounasaba','à propos, au fait'),('3ad','à l’instant, tout juste')])
E(2,'trou',"Compléter : au fait",'bl-mounasaba','vocabulaire',"bl mounasaba glisse une nouvelle idée.",p="bl_mounasaba, fin ssarout? || Au fait,| où est| la clé ?",s=0,d=['bDDebT','ghbour_hada'])
E(2,'conjugaison',"Conjuguer « parler » au présent, avec « elle »",'dwa/present','personne',"« Elle » au présent : kat-.",v=('dwa','present','3sf','affirmatif'),p="nadia katdwi bzzerba. || Nadia| parle| vite.")
E(2,'saisie',W,'dwa','vocabulaire',"3la men, puis katdwiw.",e="Demande à deux amis de qui ils parlent. (de qui : 3la men)",r=["3la men katdwiw? ||0,1 De qui| parlez-vous ?","3la men katheDrou? ||0,1 De qui| parlez-vous ?","chkoun lli katdwiw 3lih? || Qui est-ce| |2 dont vous parlez|3 ?"] if 0 else ["3la men katdwiw? ||0,1 De qui| parlez-vous ?","3la men kathDerou? ||0,1 De qui| parlez-vous ?","katdwiw 3la men? || Vous parlez|1,2 de qui ?","3la chkoun katdwiw? ||0,1 De qui| parlez-vous ?","3la chkoun kathDerou? ||0,1 De qui| parlez-vous ?"])
E(2,'saisie',W,'n:formes-rapides','temps',"ghan-, puis le verbe court.",e="Dis que tu vas partir maintenant, avec la forme rapide. (partir : mcha)",r=["ghanmchi daba. || Je vais partir| maintenant.","daba ghanmchi. || Maintenant,| je vais partir.","ana ghanmchi daba. || Moi,| je vais partir| maintenant."])
E(2,'replique',Q,'awddi','vocabulaire',"Gagner du temps avant de répondre.",x="On te demande quel est le meilleur restaurant de la ville. Tu ne sais pas trop, et tu veux répondre sans être sec.",c=[("awddi, ma_3reftch. kaynin bezzaf! || Eh bien,| je ne sais pas.| Il y en a| beaucoup !",True,"Oui : awddi adoucit la réponse."),("ma_tdwich! || Ne parle pas !",False,"C’est un ordre brusque."),("fin_ghberti? || Où étais-tu passé ?",False,"Cela ne répond pas à la question.")])
E(2,'saisie',R,'3ad','temps',"3ad, puis le verbe au passé.",e="On te demande : « imta jiti? » Réponds : « Je viens d’arriver. » (à l’instant : 3ad ; je suis venu : jit)",r=["3ad jit. ||0,1 Je viens d’arriver.","3ad jit daba. ||0,1 Je viens d’arriver,| là.","yallah jit daba. ||0,1 Je viens d’arriver,| là.","yallah jit. ||0,1 Je viens d’arriver.","3ad wSelt. ||0,1 Je viens d’arriver.","yallah wSelt. ||0,1 Je viens d’arriver."])
u.lecon(2,"À toute vitesse","reconnaître les mots raccourcis et parler de quelqu’un.",(4,7),['wayli awddi dwa','3la-koul-7al bl-mounasaba 3ad'],"Repère le début du verbe : gha- remplace ghadi.",'formes-rapides-p-1 formes-rapides-p-2 formes-rapides-p-3',
 ("ghatji, c’est :",["ghadi tji","kanji","ma tjich"],0,"gha- est la forme rapide de ghadi : tu vas venir."),'formes-rapides',"Suivre une nouvelle racontée vite.")
# 3
E(3,'qcm',C,'n:rani-rak','vocabulaire',"rak m3eTTel! prévient ou reproche gentiment.",p="rak m3eTTel! || Dis donc, tu es| en retard !",c=["Dis donc, tu es en retard !","Je suis en retard !","Il est toujours en retard."],b=0)
E(3,'trou',"Compléter : rayonnant",'mnouwer','vocabulaire',"mnouwer : il a bonne mine.",p="tbarkellah, rak mnouwer lyoum! || Quelle mine !| Tu es| rayonnant| aujourd’hui !",s=2,d=['m3eTTel','3eyyan'])
E(3,'transformation',"Même phrase, mais c’est toi qui es fatigué",'n:rani-rak','personne',"« Moi » : rani.",p="rak 3eyyan. || Tu es| fatigué, tu sais.",r=["rani 3eyyan. || Je suis| fatigué, tu sais.","rani 3eyyana. || Je suis| fatiguée, tu sais."])
E(3,'ordre',O,'n:rani-rak','ordre',"Le petit mot d’abord, puis le verbe.",p="rak katdwi bzzerba. || Tu sais,| tu parles| vite.")
E(3,'association',A,'nit mnouwer nmima gleb-setta wellah','vocabulaire',"nit se place après le mot qu’il renforce.",a=[('nit','justement, vraiment'),('mnouwer','rayonnant'),('nmima','commérages'),('gleb-setta','change de sujet'),('wellah','je te le jure')])
E(3,'trou',"Compléter : commérages",'nmima','vocabulaire',"nnmima : parler des absents.",p="baraka men nnmima! || Assez| de| commérages !",s=2,d=['lkelma','ljaw'])
E(3,'conjugaison',"Conjuguer « parler » à la forme courte négative, avec « tu »",'dwa/forme_courte','negation',"L’interdiction : ma t…ch.",v=('dwa','forme_courte','2sm','negatif'),p="ma_tdwich 3la nnas! || Ne parle pas| dans le dos| des gens !")
E(3,'saisie',W,'n:rani-rak','vocabulaire',"rani, puis l’adjectif.",e="On t’invite à sortir, mais tu es fatigué. Préviens avec rani : « Je suis fatigué, tu sais. » (fatigué : 3eyyan)",r=["rani 3eyyan. || Je suis| fatigué, tu sais.","rani 3eyyana. || Je suis| fatiguée, tu sais.","rani 3eyyan bezzaf. || Je suis|2 très |1fatigué, tu sais.","sme7_liya, rani 3eyyana. || Pardon,| je suis| fatiguée, tu sais.","sme7i_liya, rani 3eyyan. || Pardon,| je suis| fatigué, tu sais.","rani 3eyyana bezzaf. || Je suis|2 très |1fatiguée, tu sais.","sme7_liya, rani 3eyyan. || Pardon,| je suis| fatigué, tu sais."])
E(3,'saisie',W,'n:rani-rak','accord',"« Elle » : raha.",e="On cherche Salma. Explique qu’elle travaille maintenant, avec raha. (elle travaille : 5eddama)",r=["raha 5eddama daba. || C’est qu’elle| travaille| maintenant.","raha 5eddama. || C’est qu’elle| travaille.","salma raha 5eddama daba. || Salma,| c’est qu’elle| travaille| maintenant.","daba raha 5eddama. || Maintenant,| elle| travaille.","raha kat5dem daba. || C’est qu’elle| travaille| maintenant."])
E(3,'replique',Q,'gleb-setta','vocabulaire',"Changer vite de conversation.",x="Tu parles avec Nadia du cadeau surprise de Driss. Driss entre dans la pièce. Que souffles-tu à Nadia ?",c=[("driss, f_5barek? || Driss,| tu es au courant ?",False,"Adieu la surprise !"),("gelbi_setta_tes3oud! || Change de sujet !",True,"Oui : l’expression sert exactement à cela."),("ach_kat3awdi? || Quoi de neuf ?",False,"Nadia te parle déjà depuis une heure.")])
E(3,'saisie',R,'nit','vocabulaire',"nit vient après zwin.",e="On te demande : « 3ejbek l3ers? » Réponds : « Oui, il était vraiment beau ! » (vraiment : nit)",r=["iyeh, kan zwin nit! || Oui,| il était|3 vraiment |2beau !","ah, kan zwin nit! || Oui,| il était|3 vraiment |2beau !","kan zwin nit! || Il était|2 vraiment |1beau !","iyeh, zwin nit! || Oui,|2 vraiment |1beau !"])
u.lecon(3,"Je te préviens !","insister, prévenir et changer de sujet.",(8,11),['mnouwer nit wellah','nmima gleb-setta'],"Repère la fin du petit mot : -ni pour moi, -k pour toi.",'rani-rak-p-1 rani-rak-p-2 rani-rak-p-9',
 ("« Dis donc, tu es en retard ! » se dit :",["rani m3eTTel!","rah m3eTTel!","rak m3eTTel!"],2,"rak : toi, tu…"),'rani-rak',"Prévenir un ami avec un petit mot.")
# 4
E(4,'qcm',"Choisir le bon sens",'lli-f-9elbek','vocabulaire',"Ce qui est dans le cœur est aussi sur la langue.",p="lli_f_9elbek_3la_lsanek. || Tu dis ce que tu as sur le cœur.",c=["Tu parles trop vite.","Tu es franc, tu dis ce que tu penses.","Tu cherches un mot."],b=1)
E(4,'trou',"Compléter : écoute-moi bien",'3tini-wednik','vocabulaire',"3Tini wednik : donne-moi tes oreilles.",p="3Tini_wednik, had l7aja mouhimma. || Écoute-moi bien,| cette| chose| est importante.",s=0,d=['fin_ghberti','ghbour_hada'])
E(4,'transformation',"Même question, avec chnou",'n:formes-rapides','vocabulaire',"ach et chnou veulent dire la même chose.",p="ach bghiti tchreb? || Que| veux-tu| boire ?",r=["chnou bghiti tchreb? || Que| veux-tu| boire ?"])
E(4,'ordre',O,'n:formes-rapides','ordre',"ach ballik, puis f et le nom.",p="ach ballik f had l9ahwa? || Que|1 penses-tu| de| ce| café ?")
E(4,'association',A,'ach-5barek skout 3tini-wednik f-rasek lli-f-9elbek','vocabulaire',"skout est un ordre sec ; 3Tini wednik est amical.",a=[('ach-5barek','comment vas-tu ?'),('skout','silence !'),('3tini-wednik','écoute-moi bien'),('f-rasek','tu le sais, tu sais'),('lli-f-9elbek','tu dis ce que tu as sur le cœur')])
E(4,'trou',"Compléter : silence !",'skout','vocabulaire',"skout : silence.",p="skout! kaynin nnas na3sin. || Silence !| Il y a| des gens| qui dorment.",s=0,d=['wayli','nit'])
E(4,'conjugaison',"Conjuguer « parler » au passé, avec « je »",'dwa/passe','personne',"« Je » au passé : dwit.",v=('dwa','passe','1s','affirmatif'),p="dwit m3a lmoudir. || J’ai parlé| avec| le directeur.")
E(4,'saisie',W,'ach-5barek','vocabulaire',"ach 5barek, puis w l3a2ila.",e="Demande à un ami comment il va, et comment va la famille. (la famille : l3a2ila)",r=["ach_5barek? w l3a2ila? || Comment vas-tu ?| Et| la famille ?","ach_5barek? labas l3a2ila? || Comment vas-tu ?| Ça va,| la famille ?","ach_5barek? kidayra l3a2ila? || Comment vas-tu ?| Comment va| la famille ?","ach_5barek w l3a2ila? || Comment vas-tu,| et| la famille ?"])
E(4,'saisie',W,'n:formes-rapides','temps',"gha-, puis y- pour « il ».",e="Dis qu’il va venir avec son ami, avec la forme rapide. (son ami : sa7bou)",r=["ghayji m3a sa7bou. || Il va venir| avec| son ami.","houwa ghayji m3a sa7bou. || Il|1 va venir| avec| son ami."])
E(4,'replique',Q,'f-rasek','vocabulaire',"Rappeler doucement une évidence.",x="Un ami se plaint : la darija, c’est difficile ! Tu le comprends et tu veux l’encourager.",c=[("S3iba, f_rasek, walakin rak katfhem mezyan. || Elle est difficile,| tu sais,| mais| tu| comprends| bien.",True,"Oui : tu reconnais la difficulté, puis tu l’encourages."),("skout! || Silence !",False,"C’est sec, et cela n’encourage personne."),("baraka men nnmima! || Assez| de| commérages !",False,"Il ne parle de personne d’autre.")])
E(4,'saisie',R,'n:formes-rapides','temps',"ghan-, puis dir : ghandir.",e="On te demande : « ach ghadir daba? » Réponds : « Je vais faire du thé. » (faire : dir)",r=["ghandir atay. || Je vais faire| du thé.","daba ghandir atay. || Maintenant,| je vais faire| du thé.","ghandir atay daba. || Je vais faire| du thé| maintenant.","ghadi_ndir atay. || Je vais faire| du thé."])
u.lecon(4,"Tends l’oreille","suivre des questions rapides et y répondre.",(12,15),['ach-5barek skout 3tini-wednik','f-rasek lli-f-9elbek'],"Repère ach, très courant devant un verbe.",'formes-rapides-p-4 formes-rapides-p-5 formes-rapides-p-7',
 ("ach ballik? veut dire :",["Qu’en penses-tu ?","Où vas-tu ?","Pourquoi ris-tu ?"],0,"C’est ach ban lik?, dit vite."),'formes-rapides',"Répondre du tac au tac.")
# 5
E(5,'qcm',C,'9ate3','vocabulaire',"9aTe3tek : je t’ai interrompu.",p="sme7_liya 9aTe3tek. || Pardon,| je t’ai interrompu.",c=["Pardon, je t’ai oublié.","Pardon, je t’ai fait attendre.","Pardon, je t’ai interrompu."],b=2)
E(5,'trou',"Compléter : laisse-moi finir",'5ellini-nkemmel','vocabulaire',"5ellini nkemmel : pour garder la parole.",p="blati, 5ellini_nkemmel! || Une minute,| laisse-moi finir !",s=1,d=['fin_ghberti','ach_kat3awed'])
E(5,'transformation',"Même phrase, au passé",'9ate3','temps',"« Il » au passé : le verbe seul, 9aTe3.",p="driss kay9aTe3 lmoudir. || Driss| interrompt| le directeur.",r=["driss 9aTe3 lmoudir. || Driss| a interrompu| le directeur."])
E(5,'ordre',O,'n:faire-repeter','ordre',"ya3ni, puis le devoir et ce qu’il faut apporter.",p="ya3ni 5aSSni njib l5oubz? || Donc,| je dois| apporter| le pain ?")
E(5,'association',A,'5ellini-nkemmel 3la-terf-lsani fekkerni bl-mounasaba b-debt','vocabulaire',"fekkerni : pour la mémoire, pas pour le téléphone.",a=[('5ellini-nkemmel','laisse-moi finir'),('3la-terf-lsani','sur le bout de la langue'),('fekkerni','rappelle-moi'),('bl-mounasaba','à propos, au fait'),('b-debt','exactement')])
E(5,'trou',"Compléter : sur le bout de la langue",'3la-terf-lsani','vocabulaire',"3la Terf lsani : le mot est là, mais il ne sort pas.",p="tsenna, lkelma 3la_Terf_lsani! || Attends,| j’ai le mot| sur le bout de la langue !",s=2,d=['f_5barek','bl_mounasaba'])
E(5,'conjugaison',"Conjuguer « interrompre » au présent, avec « vous »",'9ate3/present','personne',"« Vous » au présent : kat-…-ou.",v=('9ate3','present','2p','affirmatif'),p="3lach kat9aT3ou lmou3ellima? || Pourquoi| interrompez-vous| la maîtresse ?")
E(5,'saisie',W,'9ate3','affixe',"« Moi », dans le verbe : -ni-, avant -ch.",e="Demande à un ami de ne pas t’interrompre, s’il te plaît. (ne m’interromps pas : ma t…nich)",r=["ma_t9aTe3nich, 3afak. || Ne m’interromps pas,| s’il te plaît.","3afak, ma_t9aTe3nich. || S’il te plaît,| ne m’interromps pas."])
E(5,'saisie',W,'fekkerni','vocabulaire',"fekkerni, puis ghedda.",e="Demande à un ami de te rappeler quelque chose demain. (rappelle-moi : fekkerni)",r=["fekkerni ghedda. || Rappelle-moi ça| demain.","fekkerni ghedda, 3afak. || Rappelle-moi ça| demain,| s’il te plaît.","3afak, fekkerni ghedda. || S’il te plaît,| rappelle-moi ça| demain."])
E(5,'replique',Q,'n:faire-repeter','vocabulaire',"Vérifier en redisant l’idée.",x="Ta voisine t’a donné trois consignes à toute vitesse. Tu crois avoir compris, mais tu veux être sûr.",c=[("wa5a, fhemt koulchi! || D’accord,| j’ai compris| tout !",False,"Si tu t’es trompé, personne ne le saura."),("ya3ni njib l5oubz w zzit, yak? || Donc,| j’apporte| le pain| et| l’huile,| c’est ça ?",True,"Oui : elle peut corriger tout de suite."),("rak m3eTTel! || Dis donc, tu es| en retard !",False,"Elle n’est pas en retard, elle est pressée.")])
E(5,'saisie',R,'b-debt n:rani-rak','vocabulaire',"bDDebT, puis rani et le verbe.",e="On te demande : « fhemtini daba? » Réponds : « Oui, exactement, je t’ai compris. » (je t’ai compris : fhemtek)",r=["iyeh, bDDebT, fhemtek. || Oui,| exactement,| je t’ai compris.","iyeh, bDDebT, rani fhemtek. || Oui,| exactement,|2,3 je t’ai compris.","ah, bDDebT, fhemtek. || Oui,| exactement,| je t’ai compris.","iyeh, fhemtek bDDebT. || Oui,| je t’ai compris| exactement."])
u.lecon(5,"Laisse-moi finir !","garder la parole, chercher un mot et vérifier.",(16,19),['5ellini-nkemmel 9ate3','3la-terf-lsani fekkerni'],"Repère les trois outils de l’unité : redire l’idée avec ya3ni, gha- pour le futur, rani pour insister.",'faire-repeter-p-4 formes-rapides-p-8 rani-rak-p-1',
 ("Pour vérifier que tu as bien compris, tu dis :",["ya3ni… ?","nit!","skout!"],0,"ya3ni, puis l’idée avec tes mots."),'faire-repeter',"Tenir ma place dans une conversation rapide.",True)
ec=u.ec
for r,t in [
(10577,"gleb_setta_tes3oud. || Change de sujet."),
(10841,"awddi… || Eh bien…"),
(9663,"kayna 3la_Terf_lsani. || Je l’ai| sur le bout de la langue."),
(9752,"3Tini_wednik. || Écoute-moi bien."),
(9419,"lli_f_9elbek_3la_lsanek. || Tu dis ce que tu as sur le cœur."),
(9393,"baraka men nnmima. || Assez| de| commérages."),
(9395,"3ziz 3lih nnmima. ||0,1 Il adore| les commérages."),
(8657,"skout. || Silence."),
(10404,"fekkerni. || Rappelle-moi ça."),
(9256,"ma_t9aTe3nich. || Ne m’interromps pas."),
(9812,"wach machi mouchkil n9aT3ek? || Est-ce que|1,2 ça te dérange|3 si je t’interromps ?"),
(9297,"wa ghbour_hada! ||0,1 Ça fait longtemps !"),
(874,"ach_kat3awed? || Quoi de neuf ?"),
(881,"ach_5barek? || Comment vas-tu ?"),
(707,"f_5barek? || Tu es au courant ?"),
(2737,"f_rasek. || Tu sais."),
(2084,"hadchi S3ib, f_rasek. || C’est| difficile,| tu sais."),
(786,"wayli! || Quoi !"),
(4875,"lila sa3ida, 3la_koul_7al. ||0,1 Bonne nuit| en tout cas."),
(3382,"3la_koul_7al, kidaz nharek? || En tout cas,| comment s’est passée| ta journée ?"),
(5644,"bl_mounasaba, wach 3endek tilifoun? || Au fait,| est-ce que| tu as| un téléphone ?"),
(11339,"3ad d5elt f TToumoubil. ||0,1 Je viens de monter| dans| la voiture."),
(11344,"3ad mchit 3end l7ella9. ||0,1 Je viens d’aller| chez| le coiffeur."),
(961,"hadchi zwin nit! || C’est|2 vraiment |1beau !"),
(3446,"ana kantsennaha nit daba! ||0,1,2,3 J’ai vraiment hâte, là !"),
(1757,"rak mnouwer! || Tu es| rayonnant !"),
(549,"wellah ma_3reft 3lach dertha. || Je te jure,| je ne sais pas| pourquoi| je l’ai fait."),
(4394,"chnou w9e3 bDDebT? || Que| s’est-il passé| exactement ?"),
(4767,"chnou lli ma_9dertich tfhem bDDebT? ||0,1 Qu’est-ce que| tu n’as pas pu| comprendre| exactement ?"),
(4217,"chefti kifach katdwi m3aya? || Tu as vu| comment| tu parles| avec moi ?"),
(8584,"wach fhemti? || Est-ce que| tu as compris ?"),
(9873,"wach fhemti chnou kan9Sed? || Est-ce que| tu as compris| ce que| je veux dire ?"),
(871,"ma_fhemtch. || Je n’ai pas compris."),
(6731,"3awdi, 3afak. || Répète,| s’il te plaît."),
(9477,"kansme3 lik. ||0,1 Je t’écoute."),
(7467,"fhemtek. || Je te comprends."),
(96,"ach ballik? ||0,1 Qu’en penses-tu ?"),
(102,"ach ghandir? || Que| vais-je faire ?"),
(2505,"ghanmchi nt3echcha. || Je vais aller| dîner."),
(6503,"rak 3aref. ||0,1 Tu sais bien."),
(9602,"rak ghadi mezyan. || Tu| avances| bien."),
(4448,"fin rak ghadi? || Où|1,2 vas-tu ?"),
(3684,"rak Drif. || Tu es| gentil."),
(9880,"wach t9der tchre7 hadchi? || Est-ce que| tu peux| expliquer| ça ?"),
(1761,"3refti ach kan9Sed? || Tu sais| ce que| je veux dire ?"),
]: ec(r,t)

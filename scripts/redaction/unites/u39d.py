from u39c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:opinion ban','vocabulaire',"katban liya donne une impression ; lfikra est féminin, donc katban.",p="had lfikra katban liya zwina. || Cette| idée|3 me |2semble| bonne.",c=["Cette idée est la mienne.","Cette idée me semble bonne.","Cette idée ne me plaît pas."],b=1)
E(1,'trou',"Compléter : je pense que",'n:opinion denn','personne',"Pour « je », au présent : kanDenn. kayDenn est « il pense ».",p="kanDenn belli hadchi moufid. || Je pense| que| ça,| c’est utile.",s=0,d=['kayDenn','Dennit'])
E(1,'transformation',"Dire le contraire",'n:opinion denn','negation',"La négation entoure kanDenn : ma kanDennch. belli reste.",p="kanDenn belli hadchi S7i7. || Je pense| que| ça,| c’est vrai.",r=["ma_kanDennch belli hadchi S7i7. || Je ne pense pas| que| ça,| ce soit vrai.","ma_kanDennch hadchi S7i7. || Je ne pense pas que| ça,| ce soit vrai.","ana ma_kanDennch belli hadchi S7i7. || Moi,| je ne pense pas| que| ça,| ce soit vrai.","kanDenn belli hadchi machi S7i7. || Je pense| que| ça,| ce n’est pas| vrai."])
E(1,'ordre',O,'n:opinion f-nadari','ordre',"« À mon avis » ouvre la phrase, ou la ferme.",p="f_naDari, had lfilm zwin bezzaf. || À mon avis,| ce| film| est |4très |3beau.",o=[[1,2,3,4,0]])
E(1,'conjugaison',"Conjuguer « penser » au présent, avec « vous »",'denn/present','personne',"« Vous » : kat- devant, -ou à la fin.",v=('denn','present','2p','affirmatif'),p="wach katDennou belli had lblaSa zwina? || Est-ce que| vous pensez| que| cet| endroit| est beau ?")
E(1,'association',"Relier chaque mot à son sens",'ra2y mouhimm moufid 3adi bennesba-liya','vocabulaire',"mouhimm et moufid se ressemblent : important, utile.",a=[('ra2y','avis, opinion'),('mouhimm','important'),('moufid','utile, bénéfique'),('3adi','normal, ordinaire'),('bennesba-liya','pour moi, quant à moi')])
E(1,'trou',"Compléter : l’idée me semble…",'n:opinion ban','accord',"lfikra est féminin : katban. kayban va avec un masculin, comme lfilm.",p="lfikra dyalek katban liya mouhimma. || 1Ton |0idée|3 me |2semble| importante.",s=2,d=['kayban','kaybanou'])
E(1,'saisie',W,'n:opinion denn','personne',"kanDenn, puis belli, que l’on peut laisser tomber.",e="Dis que tu penses que Karim est fatigué.",r=["kanDenn belli karim 3eyyan. || Je pense| que| Karim| est fatigué.","kanDenn karim 3eyyan. || Je pense que| Karim| est fatigué.","ana kanDenn belli karim 3eyyan. || Moi,| je pense| que| Karim| est fatigué.","ana kanDenn karim 3eyyan. || Moi,| je pense que| Karim| est fatigué.","kayban liya belli karim 3eyyan. || 0,1Il me semble|2 que| Karim| est fatigué.","kayban liya karim 3eyyan. || 0,1Il me semble que|2 Karim| est fatigué."])
E(1,'saisie',W,'ra2y','vocabulaire',"chnou, puis « ton avis » en un mot : ra2yek.",e="Demande à un ami : « Quel est ton avis sur ce film ? »",r=["ach ban lik f had lfilm? || Que|1,2 penses-tu|3 de| ce| film ?","chnou kayban lik f had lfilm? || Que|1,2 penses-tu|3 de| ce| film ?","chnou ra2yek f had lfilm? || Quel est| ton avis| sur| ce| film ?","chnou houwa ra2yek f had lfilm? || Quel| est| ton avis| sur| ce| film ?","chnou rra2y dyalek f had lfilm? || Quel est|2 ton |1avis|3 sur| ce| film ?","chnou ban lik f had lfilm? || Que|1,2 penses-tu|3 de| ce| film ?","kifach ban lik had lfilm? || Comment|1,2 trouves-tu|3 ce| film ?","chnou ra2yek 3la had lfilm? || Quel est| ton avis| sur| ce| film ?"])
E(1,'replique',Q,'3adi','vocabulaire',"3adi rassure : ce n’est pas un problème.",x="Un ami s’inquiète : c’est son premier jour de travail, et il a peur. Tu veux le rassurer.",c=[("te5erbi9! || N’importe quoi !",False,"C’est dur, pour quelqu’un qui a peur."),("hadchi 3adi, ma_t5afch. || Ça,| c’est normal,| n’aie pas peur.",True,"Oui : tu montres que c’est normal."),("beddel lmawDou3! || Change| de sujet !",False,"Il a besoin d’être écouté.")])
E(1,'saisie',R,'n:opinion mouhimm','accord',"l9raya est féminin : mouhimma. bennesba liya annonce que tu parles pour toi.",e="On te demande : « wach l9raya mouhimma bennesba lik? » Réponds que oui, pour toi, les études sont très importantes.",r=["iyeh, bennesba_liya l9raya mouhimma bezzaf. || Oui,| pour moi,| les études| sont |4très |3importantes.","iyeh, bennesba_liya mouhimma bezzaf. || Oui,| pour moi,|3 c’est très |2important.","iyeh, l9raya mouhimma bezzaf bennesba_liya. || Oui,| les études| sont |3très |2importantes| pour moi.","iyeh, mouhimma bezzaf bennesba_liya. || Oui,|2 c’est très |1important|3 pour moi.","iyeh, mouhimma bezzaf. || Oui,|2 c’est très |1important.","bennesba_liya, l9raya mouhimma bezzaf. || Pour moi,| les études| sont |3très |2importantes."])
u.lecon(1,"À mon avis…","dire ce que je pense et demander un avis.",(0,4),['denn ban ra2y f-nadari','bennesba-liya mouhimm moufid 3adi'],"Compare le verbe ban dans ces phrases : lmawDou3 kayban, lfikra katban.",'opinion-p-3 opinion-p-4 opinion-p-13',
 ("Comment dit-on « l’idée me semble bonne » ?",["lfikra kayban liya zwina","lfikra katban liya zwina","lfikra kanban zwina"],1,"lfikra est féminin : katban liya."),'opinion',"Demander son avis à un ami, puis donner le tien.")
# 2
E(2,'qcm',C,'n:connecteurs awwalan zid-3liha','vocabulaire',"awwalan donne la première raison, zid 3liha en ajoute une.",p="awwalan, louTil b3id. zid_3liha, ghali. || D’abord,| l’hôtel| est loin.| En plus,| il est cher.",c=["L’hôtel est loin, mais il n’est pas cher.","D’abord, l’hôtel est loin. En plus, il est cher.","L’hôtel est cher parce qu’il est loin."],b=1)
E(2,'trou',"Compléter : parce que",'n:connecteurs a1-06-7it','vocabulaire',"7it donne la cause. dakchi 3lach annoncerait la conséquence.",p="ma_jach lbare7, 7it kan mriD. || Il n’est pas venu| hier,| parce qu’|il était| malade.",s=2,d=['dakchi_3lach','matalan'])
E(2,'transformation',"Relier les deux phrases avec 7it",'n:connecteurs a1-06-7it','ordre',"7it se met devant la raison, et rien d’autre ne change.",p="ma_ghadich nchri had SSak. ghali. || 0,1Je ne vais pas acheter|2 ce| sac.| Il est cher.",r=["ma_ghadich nchri had SSak, 7it ghali. || 0,1Je ne vais pas acheter|2 ce| sac,| parce qu’|il est cher.","ma_ghadich nchri had SSak 7it ghali. || 0,1Je ne vais pas acheter|2 ce| sac| parce qu’|il est cher.","ma_ghadich nchrih, 7it ghali. || 0,1Je ne vais pas l’acheter,|2 parce qu’|il est cher.","7it ghali, ma_ghadich nchri had SSak. || Parce qu’|il est cher,|2,3 je ne vais pas acheter|4 ce| sac."])
E(2,'ordre',O,'n:connecteurs ya3ni','ordre',"ya3ni reformule : il vient entre les deux idées.",p="3endi jtima3, ya3ni ma_n9derch nji. || J’ai| une réunion,| autrement dit| je ne peux pas| venir.")
E(2,'trou',"Compléter : par exemple",'matalan','vocabulaire',"matalan donne un exemple. 2idan veut dire « donc ».",p="kanakoul l5ouDra, matalan maTicha. || Je mange| des légumes,| par exemple| des tomates.",s=2,d=['2idan','wa5a_hakkak'])
E(2,'association',"Relier chaque mot à son sens",'awwalan zid-3liha matalan ya3ni 2idan','vocabulaire',"Ces cinq mots suffisent pour construire un avis.",a=[('awwalan','d’abord, premièrement'),('zid-3liha','en plus de ça'),('matalan','par exemple'),('ya3ni','c’est-à-dire, autrement dit'),('2idan','donc')])
E(2,'trou',"Compléter : donc",'2idan','vocabulaire',"2idan tire la conclusion ; 7it donnerait la cause.",p="lma7al sadd, 2idan ghadi_nrej3ou l ddar. || Le magasin| est fermé,| donc| nous allons rentrer| à| la maison.",s=2,d=['7it','matalan'])
E(2,'saisie',W,'n:connecteurs a1-06-7it','vocabulaire',"kat3jebni, car l7ouma est féminin, puis 7it et la raison.",e="Dis que ce quartier te plaît parce qu’il est calme. (le quartier : l7ouma, au féminin)",r=["had l7ouma kat3jebni 7itach mheddna. || Ce| quartier| me plaît| parce qu’|il est calme.","had l7ouma kat3jebni 7it mheddna. || Ce| quartier| me plaît| parce qu’|il est calme.","had l7ouma kat3jebni, 7it mheddna. || Ce| quartier| me plaît,| parce qu’|il est calme.","kat3jebni had l7ouma 7it mheddna. || 0J’aime |1ce| quartier| parce qu’|il est calme.","kat3jebni had l7ouma, 7it mheddna. || 0J’aime |1ce| quartier,| parce qu’|il est calme."])
E(2,'saisie',W,'awwalan zid-3liha','vocabulaire',"awwalan, puis zid 3liha : une raison chacun.",e="Donne deux raisons de ne pas prendre le taxi : d’abord, il est cher ; en plus, il est en retard.",r=["awwalan, TTaksi ghali. zid_3liha, m3eTTel. || D’abord,| le taxi| est cher.| En plus,| il est en retard.","awwalan TTaksi ghali, zid_3liha m3eTTel. || D’abord,| le taxi| est cher ;| en plus,| il est en retard.","awwalan, TTaksi ghali, w zid_3liha m3eTTel. || D’abord,| le taxi| est cher,| et| en plus,| il est en retard.","awwalan, ghali. zid_3liha, m3eTTel. || D’abord,| il est cher.| En plus,| il est en retard.","awwalan, houwa ghali. zid_3liha, m3eTTel. || D’abord,| il| est cher.| En plus,| il est en retard."])
E(2,'replique',Q,'iwa','vocabulaire',"iwa? invite l’autre à continuer : on attend la suite de l’histoire.",x="Tu racontes : « lbare7, cheft salma f ssou9… » Ton ami répond : « iwa? » Que fais-tu ?",c=[("bslama! || Au revoir !",False,"Il veut entendre la suite."),("w galt liya: l9it 5edma! || Et|1,2 elle m’a dit :|3 j’ai trouvé| du travail !",True,"Oui : iwa? veut dire « et alors ? ». Tu continues."),("lla, choukran. || Non,| merci.",False,"Il ne te propose rien.")])
E(2,'saisie',R,'n:connecteurs a1-06-7it','vocabulaire',"3lach? appelle 7it, puis la raison.",e="On te demande : « 3lach ma jitich lbare7? » Réponds : parce que tu étais malade.",r=["7itach kount mriD. || Parce que| j’étais| malade.","7it kount mriD. || Parce que| j’étais| malade.","7it kount mriDa. || Parce que| j’étais| malade.","ma_jitch 7it kount mriD. || Je ne suis pas venu| parce que| j’étais| malade.","ma_jitch 7it kount mriDa. || Je ne suis pas venue| parce que| j’étais| malade.","ma_jitch, 7it kount mriD. || Je ne suis pas venu,| parce que| j’étais| malade.","ma_jitch, 7it kount mriDa. || Je ne suis pas venue,| parce que| j’étais| malade.","kount mriD. || J’étais| malade.","kount mriDa. || J’étais| malade."])
u.lecon(2,"D’abord… en plus…","justifier mon avis avec deux raisons.",(5,9),['awwalan zid-3liha matalan ya3ni','2idan iwa mawdou3'],"Repère le mot qui relie les deux idées : cause, ajout ou explication ?",'connecteurs-p-1 connecteurs-p-2 connecteurs-p-7',
 ("Quel mot donne la cause ?",["dakchi 3lach","7it","ya3ni"],1,"7it : « parce que ». dakchi 3lach annonce la conséquence."),'connecteurs',"Expliquer pourquoi tu aimes ton quartier.")
# 3
E(3,'qcm',C,'n:desaccord s7i7','vocabulaire',"S7i7, walakin… : on reconnaît d’abord, on répond ensuite.",p="S7i7, walakin ma_mttafe9ch m3ak. || C’est vrai,| mais| je ne suis pas d’accord| avec toi.",c=["C’est faux, et je suis contre toi.","C’est vrai, mais je ne suis pas d’accord avec toi.","C’est vrai, je suis d’accord avec toi."],b=1)
E(3,'trou',"Compléter : Salma n’est pas d’accord",'n:desaccord a2-27-mttafe9','accord',"Pour une femme : ma mttaf9ach.",p="salma ma_mttaf9ach m3a karim. || Salma| n’est pas d’accord| avec| Karim.",s=1,d=['ma_mttafe9ch','ma_mttaf9inch'])
E(3,'transformation',"Dire le contraire",'n:desaccord a2-27-mttafe9','negation',"mttafe9 est un adjectif : ma devant, -ch à la fin.",p="ana mttafe9 m3ak. || Je| suis d’accord| avec toi.",r=["ana ma_mttafe9ch m3ak. || Je| ne suis pas d’accord| avec toi.","ma_mttafe9ch m3ak. || Je ne suis pas d’accord| avec toi.","ana machi mttafe9 m3ak. || Je|1 ne suis pas |2d’accord| avec toi.","ana ma_mttaf9ach m3ak. || Je| ne suis pas d’accord| avec toi."])
E(3,'ordre',O,'n:desaccord dedd','ordre',"Dedd se met devant ce que l’on refuse.",p="ana Dedd had lfikra. || Je| suis contre| cette| idée.")
E(3,'trou',"Compléter : au contraire",'bel3eks','vocabulaire',"bel3eks renverse l’idée. fi3lan la confirmerait.",p="lla, bel3eks! hadchi mouhimm. || Non,| au contraire !| Ça,| c’est important.",s=1,d=['fi3lan','matalan'])
E(3,'association',"Relier chaque mot à son sens",'dedd bel3eks kif-kif tab3an te5erbi9','vocabulaire',"kif kif existe aussi en français familier.",a=[('dedd','contre'),('bel3eks','au contraire'),('kif-kif','pareil, la même chose'),('tab3an','bien sûr, évidemment'),('te5erbi9','n’importe quoi, bêtises')])
E(3,'trou',"Compléter : tu as raison",'n:desaccord a2-35-3endek-l7e99','vocabulaire',"On « a » la raison : 3endek l7e99. 3adi veut dire « normal ».",p="fi3lan, 3endek_l7e99. || En effet,| tu as raison.",s=1,d=['kif_kif','3adi'])
E(3,'saisie',W,'n:desaccord a2-27-mttafe9','negation',"ma mttafe9ch (ou ma mttaf9ach pour une femme), puis m3ak.",e="Dis poliment à un ami : « Je respecte ton avis, mais je ne suis pas d’accord. »",r=["kan7tarem ra2yek, walakin ma_mttafe9ch. || Je respecte| ton avis,| mais| je ne suis pas d’accord.","kan7tarem ra2yek, walakin ma_mttaf9ach. || Je respecte| ton avis,| mais| je ne suis pas d’accord.","kan7tarem ra2yek walakin ma_mttafe9ch. || Je respecte| ton avis,| mais| je ne suis pas d’accord.","kan7tarem ra2yek, walakin ma_mttafe9ch m3ak. || Je respecte| ton avis,| mais| je ne suis pas d’accord| avec toi.","kan7tarem ra2yek, walakin ma_mttaf9ach m3ak. || Je respecte| ton avis,| mais| je ne suis pas d’accord| avec toi.","kan7tarem ra2yek, walakin ana ma_mttafe9ch. || Je respecte| ton avis,| mais| moi,| je ne suis pas d’accord.","kan7tarem ra2yek, walakin ana ma_mttaf9ach. || Je respecte| ton avis,| mais| moi,| je ne suis pas d’accord."])
E(3,'saisie',W,'s7i7','negation',"« Ce n’est pas » : machi, devant l’adjectif.",e="On raconte une fausse nouvelle. Réponds : « Ça, ce n’est pas vrai. »",r=["machi bSSe7. || Ce n’est pas| vrai.","lla, machi S7i7. || Non,| ce n’est pas| vrai.","hadchi machi S7i7. || Ça,| ce n’est pas| vrai.","machi S7i7. || Ce n’est pas| vrai.","had l5bar machi S7i7. || Cette| nouvelle| n’est pas| vraie.","hadchi machi bSSe7. || Ça,| ce n’est pas| vrai.","lla, hadchi machi S7i7. || Non,| ça,| ce n’est pas| vrai."])
E(3,'replique',Q,'n:desaccord s7i7','vocabulaire',"Avec quelqu’un que l’on connaît peu, on adoucit : S7i7, walakin…",x="Ton nouveau directeur dit que l’équipe doit travailler le samedi. Tu n’es pas d’accord.",c=[("hadchi te5erbi9! || Ça,| c’est n’importe quoi !",False,"Bien trop direct pour un directeur."),("S7i7, l5edma bezzaf, walakin ssebt S3ib bennesba_liya. || C’est vrai,|2 il y a beaucoup |1de travail,|3 mais| le samedi,| c’est difficile| pour moi.",True,"Oui : tu reconnais le problème, puis tu dis ton désaccord."),("kif_kif. || C’est pareil.",False,"Tu ne dis pas ton avis.")])
E(3,'saisie',R,'n:desaccord a2-27-mttafe9','accord',"wach nta mttafe9? : réponds avec mttafe9 et une nuance.",e="On te demande : « wach nta mttafe9 m3a salma? » Réponds : oui, elle a raison.",r=["iyeh, mttaf9a m3aha, 3endha l7e99. || Oui,| je suis d’accord| avec elle,| elle a| raison.","iyeh, 3endha l7e99. || Oui,| elle a| raison.","iyeh, mttafe9 m3aha, 3endha l7e99. || Oui,| je suis d’accord| avec elle,| elle a| raison.","iyeh, ana mttafe9 m3aha, 3endha l7e99. || Oui,| je| suis d’accord| avec elle,| elle a| raison.","iyeh, salma 3endha l7e99. || Oui,| Salma| a| raison.","Tab3an, 3endha l7e99. || Bien sûr,| elle a| raison.","fi3lan, 3endha l7e99. || En effet,| elle a| raison."])
u.lecon(3,"D’accord ou pas ?","dire que je suis d’accord ou non, sans fâcher.",(10,13),['dedd s7i7 bel3eks te5erbi9','kif-kif tab3an fi3lan'],"Regarde comment chaque phrase commence avant de dire « non ».",'desaccord-p-3 desaccord-p-10 desaccord-p-8',
 ("Comment dit-on « tu as raison » ?",["nta S7i7","3endek l7e99","nta l7e99"],1,"Mot à mot « tu as la raison » : 3endek l7e99. D’une personne, S7i7 veut dire « costaud »."),'desaccord',"Répondre à un ami qui se trompe.")
# 4
E(4,'qcm',C,'n:connecteurs wa5a-hakkak','vocabulaire',"wa5a hakkak relie deux idées qui s’opposent.",p="l7al bared, wa5a_hakkak ghadi_n5erjou. || Il fait| froid ;| malgré ça,| nous allons sortir.",c=["Il fait froid, donc nous restons.","Il fait froid ; malgré ça, nous allons sortir.","Nous sortirons quand il fera chaud."],b=1)
E(4,'trou',"Compléter : malgré ça",'n:connecteurs wa5a-hakkak','vocabulaire',"Les deux idées s’opposent : wa5a hakkak. 2idan dirait « donc ».",p="karim 3eyyan, wa5a_hakkak ja. || Karim| est fatigué ;| malgré ça,| il est venu.",s=2,d=['2idan','ya3ni'])
E(4,'transformation',"Mettre au féminin, avec « l’idée »",'ban/present n:opinion','accord',"lfikra est féminin : katban et zwina.",p="lfilm kayban liya zwin. || Le film|2 me |1semble| bien.",r=["lfikra katban liya zwina. || L’idée|2 me |1semble| bonne.","had lfikra katban liya zwina. || Cette| idée|3 me |2semble| bonne."])
E(4,'ordre',O,'n:connecteurs men-jiha','ordre',"men jiha ou5ra ouvre le second argument.",p="men_jiha_ou5ra, lkra r5iS bezzaf. || D’un autre côté,| le loyer| est |3très |2bon marché.",o=[[1,2,3,0]])
E(4,'conjugaison',"Conjuguer « sembler » au présent, avec « ils »",'ban/present','personne',"« Ils » : kay- devant, -ou à la fin.",v=('ban','present','3p','affirmatif'),p="jjiran kaybanou fer7anin. || Les voisins| ont l’air| contents.")
E(4,'trou',"Compléter : en général",'3oumouman','vocabulaire',"3oumouman : en général. f naDari donnerait un avis.",p="3oumouman, kanfi9 bekri. || En général,| je me réveille| tôt.",s=0,d=['bel3eks','f_naDari'])
E(4,'association',"Relier chaque mot à son sens",'wa5a-hakkak men-jiha 3oumouman 7a9i9a 9ima','vocabulaire',"wa5a seul veut dire « d’accord » ; avec hakkak, « malgré ça ».",a=[('wa5a-hakkak','quand même, malgré ça'),('men-jiha','d’un autre côté'),('3oumouman','en général'),('7a9i9a','vérité'),('9ima','valeur')])
E(4,'saisie',W,'n:connecteurs wa5a-hakkak','vocabulaire',"La première idée, wa5a hakkak, puis l’idée contraire.",e="Écris : « Le restaurant est cher ; malgré ça, il est plein. »",r=["rrestoura ghalya, wa5a_hakkak 3amra. || Le restaurant| est cher ;| malgré ça,| il est plein.","rrestoura ghalya, walakin wa5a_hakkak 3amra. || Le restaurant| est cher,| mais| malgré ça,| il est plein.","rrestoura ghalya w wa5a_hakkak 3amra. || Le restaurant| est cher| et| malgré ça,| il est plein.","rrestoura ghalya, wa5a_hakkak dima 3amra. || Le restaurant| est cher ;| malgré ça,| il est toujours| plein."])
E(4,'saisie',W,'7a9i9a','vocabulaire',"goul liya, puis la vérité avec l’article : l7a9i9a.",e="Demande à Karim de te dire la vérité.",r=["goul liya l7a9i9a. || 0,1Dis-moi|2 la vérité.","goul liya l7a9i9a, 3afak. || 0,1Dis-moi|2 la vérité,| s’il te plaît.","karim, goul liya l7a9i9a. || Karim,|1,2 dis-moi|3 la vérité.","a karim, goul liya l7a9i9a. || 0,1Karim,|2,3 dis-moi|4 la vérité.","3afak goul liya l7a9i9a. || S’il te plaît,|1,2 dis-moi|3 la vérité.","karim, goul liya l7a9i9a, 3afak. || Karim,|1,2 dis-moi|3 la vérité,| s’il te plaît."])
E(4,'replique',Q,'men-jiha','vocabulaire',"men jiha… men jiha ou5ra : on pèse le pour et le contre.",x="Salma hésite à prendre un appartement : il est beau, mais loin. Aide-la à peser le pour et le contre.",c=[("men_jiha, zwina. men_jiha_ou5ra, b3ida 3la l5edma dyalek. || D’un côté,| il est beau.| De l’autre,| il est loin| de|6 ton |5travail.",True,"Oui : un argument de chaque côté."),("te5erbi9! || N’importe quoi !",False,"Elle te demande de l’aide."),("lbare7 cheft salma. || Hier,| j’ai vu| Salma.",False,"Aucun rapport.")])
E(4,'saisie',R,'ban/present n:opinion','accord',"kifach katban lik…? : réponds avec katban liya et un adjectif.",e="On te demande : « kifach katban lik had lfikra? » Réponds qu’elle te semble bonne.",r=["katban liya zwina. || 0,1Elle me semble|2 bonne.","katban liya mezyana. || 0,1Elle me semble|2 bonne.","had lfikra katban liya zwina. || Cette| idée|3 me |2semble| bonne.","had lfikra katban liya mezyana. || Cette| idée|3 me |2semble| bonne.","katban liya fikra zwina. || 0,1Ça me semble|3 une bonne |2idée.","katban liya fikra mezyana. || 0,1Ça me semble|3 une bonne |2idée."])
u.lecon(4,"D’un côté… de l’autre","peser le pour et le contre.",(14,16),['wa5a-hakkak men-jiha 3oumouman','7a9i9a 9ima'],"Les deux idées vont-elles dans le même sens, ou s’opposent-elles ?",'connecteurs-p-4 connecteurs-p-5 connecteurs-p-10',
 ("« Le film est long ; malgré ça, il m’a plu. » Quel mot pour « malgré ça » ?",["wa5a hakkak","dakchi 3lach","zid 3liha"],0,"wa5a hakkak oppose les deux idées."),'connecteurs',"Peser le pour et le contre avant une décision.")
# 5
E(5,'qcm',C,'9ne3','personne',"9ne3tini : « tu m’as convaincu ». Le -ni final est « me ».",p="Safi, 9ne3tini! || C’est bon,| tu m’as convaincu !",c=["C’est bon, je t’ai convaincu !","C’est bon, tu m’as convaincu !","C’est bon, tu ne m’as pas convaincu !"],b=1)
E(5,'trou',"Compléter : je propose",'kan9tare7','personne',"« Je » : kan-. kat9tare7 est « tu proposes ».",p="kan9tare7 nmchiw l lb7er. || Je propose| que nous allions| à| la mer.",s=0,d=['kat9tare7','kay9tare7'])
E(5,'transformation',"Passer de « il » à « elle »",'m9tane3 denn/present','accord',"m9tan3a et katDenn : tout passe au féminin.",p="karim m9tane3, w kayDenn belli 3endou l7e99. || Karim| est convaincu,| et| il pense| qu’|il a| raison.",r=["salma m9tan3a, w katDenn{elle_pense} belli 3endha l7e99. || Salma| est convaincue,| et| elle pense| qu’|elle a| raison.","hiya m9tan3a, w katDenn{elle_pense} belli 3endha l7e99. || Elle| est convaincue,| et| elle pense| qu’|elle a| raison.","m9tan3a, w katDenn{elle_pense} belli 3endha l7e99. || Elle est convaincue,| et| elle pense| qu’|elle a| raison."])
E(5,'ordre',O,'n:desaccord kan7tarem','ordre',"On reconnaît d’abord, walakin vient ensuite.",p="kan7tarem ra2yek, walakin ana m9tane3. || Je respecte| ton avis,| mais| moi,| je suis convaincu.")
E(5,'trou',"Compléter : le débat",'ni9ach','vocabulaire',"nni9ach : le débat. l7a9i9a : la vérité. lfikra : l’idée.",p="Safi, nni9ach sala! || C’est bon,| le débat| est fini !",s=1,d=['l7a9i9a','lfikra'])
E(5,'conjugaison',"Conjuguer « penser » au présent, avec « nous »",'denn/present','personne',"« Nous » : kan- devant, -ou à la fin.",v=('denn','present','1p','affirmatif'),p="7na kanDennou belli hadchi mouhimm. || Nous,| nous pensons| que| ça,| c’est important.")
E(5,'association',"Relier chaque mot à son sens",'ni9ach kan9tare7 9ne3 m9tane3 kan7tarem','vocabulaire',"9ne3 est l’action, m9tane3 le résultat.",a=[('ni9ach','débat, discussion'),('kan9tare7','je propose'),('9ne3','il a convaincu'),('m9tane3','convaincu'),('kan7tarem','je respecte')])
E(5,'saisie',W,'kan9tare7','vocabulaire',"kan9tare7, puis le verbe court avec « nous » : nmchiw.",e="Propose d’aller au cinéma : « Je propose que nous allions au cinéma. »",r=["kan9tare7 nmchiw l ssinima. || Je propose| que nous allions| au| cinéma.","ana kan9tare7 nmchiw l ssinima. || Moi,| je propose| que nous allions| au| cinéma.","kan9tare7 3likoum nmchiw l ssinima. || 0,1Je vous propose|2 que nous allions| au| cinéma.","kan9tare7 3lik nmchiw l ssinima. || 0,1Je te propose|2 que nous allions| au| cinéma."])
E(5,'saisie',W,'n:connecteurs n:opinion','vocabulaire',"Un avis, 7it, une raison : le plan le plus simple.",e="Donne un avis et sa raison : à ton avis, le train est mieux, parce qu’il est rapide. (rapide : sri3)",r=["f_naDari, ttran 7sen, 7it sri3. || À mon avis,| le train| est mieux,| parce qu’|il est rapide.","f_naDari ttran 7sen 7it sri3. || À mon avis,| le train| est mieux| parce qu’|il est rapide.","f_naDari, ttran 7sen 7it sri3. || À mon avis,| le train| est mieux| parce qu’|il est rapide.","kanDenn belli ttran 7sen, 7it sri3. || Je pense| que| le train| est mieux,| parce qu’|il est rapide.","kanDenn belli ttran 7sen 7it sri3. || Je pense| que| le train| est mieux| parce qu’|il est rapide.","bennesba_liya, ttran 7sen, 7it sri3. || Pour moi,| le train| est mieux,| parce qu’|il est rapide.","bennesba_liya, ttran 7sen 7it sri3. || Pour moi,| le train| est mieux| parce qu’|il est rapide."])
E(5,'replique',Q,'9ne3','vocabulaire',"9ne3tini met fin au débat : l’autre a gagné.",x="Après une longue discussion, ton ami a trouvé le bon argument. Tu changes d’avis.",c=[("ma_9ne3tinich. || Tu ne m’as pas convaincu.",False,"C’est le contraire : tu changes d’avis."),("Safi, 9ne3tini. 3endek_l7e99. || C’est bon,| tu m’as convaincu.| Tu as raison.",True,"Oui : tu le reconnais simplement."),("ana Dedd lfikra. || Je| suis contre| l’idée.",False,"Tu n’es plus contre.")])
E(5,'saisie',R,'n:desaccord m9tane3','accord',"wach m9tane3? : m9tane3 pour un homme, m9tan3a pour une femme.",e="On te demande : « wach m9tane3 daba? » Réponds : oui, tu m’as convaincu.",r=["iyeh, 9ne3tini. || Oui,| tu m’as convaincu.","iyeh, daba 9ne3tini. || Oui,| maintenant,| tu m’as convaincu.","iyeh, m9tane3, 9ne3tini. || Oui,| je suis convaincu,| tu m’as convaincu.","iyeh, Safi, 9ne3tini. || Oui,| c’est bon,| tu m’as convaincu.","iyeh, 9ne3tini daba. || Oui,|2 maintenant,|1 tu m’as convaincu.","iyeh, m9tan3a, 9ne3tini. || Oui,| je suis convaincue,| tu m’as convaincue."])
u.lecon(5,"Tu m’as convaincu !","proposer, convaincre et finir un débat.",(17,19),['ni9ach kan9tare7 9ne3','m9tane3 kan7tarem'],"Cherche le mot qui montre du respect avant le désaccord.",'desaccord-p-10 opinion-p-8 desaccord-p-13',
 ("Comment dit-on « tu m’as convaincu » ?",["9ne3tek","9ne3tini","9ne3ni"],1,"-ti est « tu », -ni est « me » : 9ne3tini."),'desaccord',"Mener une petite discussion jusqu’à un accord.",True)
u.defs('''
rra2y ; الرأي ; nom ; ra2y ; r.ال.a+ra2y.رأي.r ; l’avis
lmoutawaDi3 ; المتواضع ; adjectif ; - ; - ; modeste
lbaTaTa ; البطاطا ; nom ; - ; - ; les pommes de terre
moumti3a ; ممتعة ; adjectif ; - ; - ; intéressante
ghariba ; غريبة ; adjectif ; - ; - ; étrange
jadd ; جادّ ; adjectif ; - ; - ; sérieux
fari9 ; فريق ; nom ; - ; - ; l’équipe
l3amal ; العمل ; nom ; - ; - ; le travail
asidi ; ا سيدي ; expression ; - ; - ; monsieur
kantla9aw ; كنتلاقاو ; verbe ; - ; - ; nous nous rencontrons
ttranspour ; الطرونسبور ; nom ; - ; - ; les transports
fourSa ; فرصة ; nom ; a2-26-forsa ; - ; occasion
tahouwa ; تا هو ; expression ; - ; - ; lui aussi, en plus
Sadma ; صدمة ; nom ; - ; - ; un choc
ddin ; الدين ; nom ; - ; - ; la religion
ijtima3 ; اجتماع ; nom ; a2-28-jtima3 ; - ; une réunion
kat9elle9 ; كتقلّق ; verbe ; - ; - ; inquiète
lli_kber ; اللي كبر ; expression ; - ; - ; les plus âgés
kay5le3 ; كيخلع ; verbe ; - ; - ; il fait peur
rabi7 ; رابح ; adjectif ; - ; - ; gagnant
''')
u.defs('''
awwel_merra ; أوّل مرّة ; expression ; - ; - ; la première fois
Drayef ; ضرايف ; adjectif ; b1-37-drif ; - ; gentils, sympathiques
ghanmchiw ; غنمشيو ; verbe ; a1-05-mcha ; - ; nous allons aller
l7ala ; الحالة ; nom ; - ; - ; la situation
bghitini ; بغيتيني ; verbe ; a1-03-bgha ; - ; tu veux que je
SSe7 ; الصحّ ; nom ; - ; - ; la raison, le vrai
n7ebsou ; نحبسو ; verbe ; - ; - ; arrêter, avec « nous »
basiTa ; بسيطة ; adjectif ; - ; - ; simple
''')
ec=u.ec
for r,t in [
(9567,"chnou rra2y dyalek? || Quel est|2 ton |1avis ?"),
(9628,"f ra2yi lmoutawaDi3. || À|1 mon |2modeste |1avis."),
(5309,"chnou ra2yek f lbaTaTa? || Quel est| ton avis| sur| les pommes de terre ?"),
(7494,"f_naDari. || À mon avis."),
(144,"kanDenn hadi awwel_merra kantla9aw. || Je pense que| c’est| la première fois que| nous nous rencontrons."),
(1077,"kanDenn. || Je pense."),
(1159,"kanDenn rah mezyana bezzaf. || Je pense qu’|1 elle est |3très |2bien."),
(1804,"kanDenn raha Sghira 3lik chwiya. || Je pense qu’|1 elle est|4 un peu |2jeune|3 pour toi."),
(2286,"ma_kanDennch. || Je ne pense pas."),
(2130,"kayna wa7ed rrestoura lhih, walakin ma_kanDennch zwina. || Il y a| un| restaurant| là-bas,| mais| je ne pense pas| qu’il soit bien."),
(1514,"l5edma dyalek katban liya moumti3a. || 1Ton |0travail|3 me |2semble| intéressant."),
(3933,"katban liya 9iSSa ghariba bennesba_liya. || 0,1Ça me semble|2,3 une histoire étrange,| pour moi."),
(4062,"kayban liya n9i w jdid. || 0,1Il me semble|2 propre| et| neuf."),
(5120,"wa5a, lmawDou3 kayban jadd bennesba_liya. || D’accord,| le sujet| semble| sérieux,| pour moi."),
(4561,"ach ban lik? || Qu’|1,2 en penses-tu ?"),
(3210,"ach ban lik f lb7er? || Que|1,2 penses-tu|3 de| la mer ?"),
(3593,"hadi fourSa zwina bennesba_liya. || C’est|2 une belle |1occasion| pour moi."),
(1208,"hadchi mouhimm bezzaf. || Ça,| c’est |2très |1important."),
(2469,"mouhimm bezzaf. || C’est |1très |0important."),
(7386,"l5ouDra moufida l SSe77a. || Les légumes| sont bons| pour| la santé."),
(3472,"hadchi machi 3adi. || Ça,| ce n’est pas| normal."),
(1662,"b5ir, koulchi 3adi. || Ça va,| tout| est normal."),
(4401,"awwalan. || Premièrement."),
(5488,"matalan. || Par exemple."),
(305,"zid_3liha annak kounti m3eTTel lbare7 tahouwa. || En plus,| -| tu étais| en retard| hier| aussi."),
(606,"2idan hadchi rabi7 rabi7! || Donc,| ça,| c’est gagnant-|gagnant !"),
(1411,"2idan 7na f nefs l7ala. || Donc,| nous| sommes dans| la même| situation."),
(1065,"walakin fin ghanmchiw 2idan? || Mais| où| irons-nous,| alors ?"),
(9734,"iwa, Safi. || Eh bien,| c’est bon."),
(5575,"iwa, chnou bghitini njib lik? || Alors,| que| veux-tu|3,4 que je t’apporte ?"),
(9733,"ma_3endi 7tta chi ra2y 3la lmawDou3. || Je n’ai|1,2 aucun| avis| sur| le sujet."),
(9473,"beddel lmawDou3. || Change| de sujet."),
(790,"hadchi machi S7i7. || Ça,| ce n’est pas| vrai."),
(6900,"hadchi S7i7! || Ça,| c’est vrai !"),
(9242,"hadchi Dedd ddin dyali. || Ça,| c’est contre|3 ma |2religion."),
(9601,"te5erbi9. || N’importe quoi."),
(7384,"hadchi te5erbi9. || Ça,| c’est n’importe quoi."),
(2338,"wach houma kif_kif? || Est-ce qu’|ils| sont pareils ?"),
(657,"Tab3an! || Bien sûr !"),
(133,"Tab3an lla. || Bien sûr que| non."),
(567,"iyeh, Tab3an. || Oui,| bien sûr."),
(607,"fi3lan! || En effet !"),
(552,"mttafe9. || Je suis d’accord."),
(8619,"ma_mttafe9ch. || Je ne suis pas d’accord."),
(396,"w 3endek SSe7. || Et| tu as| raison."),
(1529,"walakin wa5a_hakkak mazal hadchi kay5le3. || Mais| malgré ça,|3 ça |2fait toujours |4peur."),
(515,"men_jiha_5ra. || D’un autre côté."),
(9620,"3oumouman. || En général."),
(7318,"goul liya l7a9i9a. || 0,1Dis-moi|2 la vérité."),
(11684,"l7a9i9a, 3endi 3echrin 3am. || À vrai dire,| j’ai| vingt| ans."),
(10449,"ma_3endou 9ima. || Ça n’a pas| de valeur."),
(1579,"kayban liya 7sen n7ebsou had nni9ach. || 0,1Il me semble|2 qu’il vaut mieux| arrêter| ce| débat."),
(2088,"chnou kat9tare7? || Que| proposes-tu ?"),
(3896,"kan9tare7 chi 7aja basiTa. || Je propose| quelque| chose| de simple."),
(211,"Safi, 9ne3tini. || C’est bon,| tu m’as convaincu."),
(7444,"ana kan7tarmek. || Moi,| je te respecte."),
(7555,"kan7tarem rasi. || Je me respecte| moi-même."),
(9307,"7tarem rasek. || 0,1Tiens-toi bien."),
]: ec(r,t)

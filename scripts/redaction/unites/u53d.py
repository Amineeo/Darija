from u53c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'n:dire-age','vocabulaire',"ch7al f 3mrou : « quel âge a-t-il ». Pour elle : f 3mrha.",p="ch7al f_3mrou? || Quel âge| a-t-il ?",c=["Depuis quand est-il là ?","Quel âge a-t-il ?","Combien a-t-il payé ?"],b=1)
E(1,'trou',"Compléter : la maternelle",'rawd','vocabulaire',"rrawD : l’école des tout-petits.",p="3endha 5ems_snin, ba9a f rrawD. || Elle a| cinq ans,| elle est encore| à| la maternelle.",s=4,d=['llisi','lbak'])
E(1,'transformation',"Même question, mais à propos d’une fille",'n:dire-age','personne',"f 3mrou, pour lui ; f 3mrha, pour elle.",p="ch7al f_3mrou? || Quel âge| a-t-il ?",r=["ch7al f_3mrha? || Quel âge| a-t-elle ?"])
E(1,'ordre',O,'ibtida2i','ordre',"Le sujet, le verbe, puis le lieu.",p="ilyas kay9ra f libtida2i. || Ilyas| étudie| au| primaire.",o=[[1,0,2,3]])
E(1,'association',A,'rawd ibtida2i koulij lisi msid','vocabulaire',"Dans l’ordre : rrawD, libtida2i, lkoulij, llisi.",a=[('rawd','école maternelle'),('ibtida2i','école primaire'),('koulij','collège'),('lisi','lycée'),('msid','école coranique')])
E(1,'trou',"Compléter : ans",'n:dire-age','accord',"De trois à dix : snin. Après dix : 3am.",p="3endi 3echrin 3am. || J’ai| vingt| ans.",s=2,d=['snin','3amayn'])
E(1,'conjugaison',"Conjuguer « élever » au passé, avec « elle »",'rebba/passe','personne',"« Elle » au passé : -at.",v=('rebba','passe','3sf','affirmatif'),p="bouchra rebbat wladha mezyan. || Bouchra| a |3bien |1élevé|2 ses enfants.")
E(1,'saisie',W,'n:dire-age','vocabulaire',"3endou, puis seb3 snin.",e="Dis que ton fils a sept ans. (mon fils : weldi)",r=["weldi 3endou seb3_snin. || Mon fils| a| sept ans.","weldi f_3mrou seb3_snin. || Mon fils| a| sept ans.","3endou seb3_snin. || Il a| sept ans.","weldi SSghir 3endou seb3_snin. || Mon |1petit |0fils| a| sept ans."])
E(1,'saisie',W,'bak','vocabulaire',"had l3am, 3endou, puis lbak.",e="Dis que Youssef passe le bac cette année. (cette année : had l3am)",r=["youssef 3endou lbak had l3am. || Youssef| passe| le bac| cette| année.","had l3am, youssef 3endou lbak. || Cette| année,| Youssef| passe| le bac.","had l3am 3end youssef lbak. || Cette| année,|3 Youssef |2passe|4 le bac.","youssef had l3am 3endou lbak. || Youssef,| cette| année,| passe| le bac."])
E(1,'replique',Q,'n:dire-age lisi','vocabulaire',"On répond avec 3endha et un nombre.",x="Une voisine parle de sa fille. Tu demandes : « ch7al f 3mrha? » Que répond-elle ?",c=[("lkar kaywSel m3a ttmenya. || Le car| arrive| vers| huit heures.",False,"C’est une heure, pas un âge."),("b7ali, kat7feD dghya. || Comme moi,| elle apprend| vite.",False,"Elle ne dit pas l’âge."),("3endha 3echr_snin, ghadi_tmchi l lkoulij. || Elle a| dix ans,| elle va aller| au| collège.",True,"Oui : dix ans, donc snin.")])
E(1,'saisie',R,'n:dire-age','accord',"3endi tlatin 3am : après dix, 3am.",e="On te demande : « ch7al f 3mrek? » Réponds : « J’ai trente ans. » (trente : tlatin)",r=["3endi tlatin 3am. || J’ai| trente| ans.","f_3mri tlatin 3am. || J’ai| trente| ans.","ana 3endi tlatin 3am. || Moi,| j’ai| trente| ans."])
u.lecon(1,"Devant l’école","demander et dire un âge, et parler des étapes de l’école.",(0,3),['rebba rawd ibtida2i koulij','lisi bak msid'],"Repère le mot qui veut dire « ans » : snin après un petit nombre, 3am après un grand.",'dire-age-p-2 dire-age-p-3 dire-age-p-5',
 ("« J’ai vingt ans » se dit :",["3endi 3echrin 3am","ana 3echrin 3am","3endi 3echrin snin"],0,"L’âge se dit avec 3endi, et après dix on met 3am."),'dire-age',"Faire connaissance avec un enfant et ses parents.")
# 2
E(2,'qcm',C,'n:laisser-faire','vocabulaire',"5ellih, puis la forme courte : laisse-le faire.",p="5ellih yl3eb chwiya. || Laisse-le| jouer| un peu.",c=["Il joue encore un peu.","Joue un peu avec lui.","Laisse-le jouer un peu."],b=2)
E(2,'trou',"Compléter : studieuse",'moujtahid','accord',"bentek est féminin : moujtahida.",p="bentek moujtahida, tbarkellah. || Ta fille| est studieuse,| bravo.",s=1,d=['moujtahid','DaSra'])
E(2,'transformation',"Dire le contraire : interdire",'n:laisser-faire','negation',"Pour interdire : ma t5ellihch, puis la même forme.",p="5ellih yl3eb b ttilifoun. || Laisse-le| jouer| avec| le téléphone.",r=["ma_t5ellihch yl3eb b ttilifoun. || Ne le laisse pas| jouer| avec| le téléphone."])
E(2,'ordre',O,'n:laisser-faire','ordre',"5ellih, l’action, puis la raison.",p="5ellih yn3es, 3endou lmedrasa ghedda. || Laisse-le| dormir,| il a| école| demain.",o=[[0,1,4,2,3]])
E(2,'association',A,'moujtahid daser moustawa 3ou9ouba ta3lim','vocabulaire',"DaSer est un reproche ; moujtahid, un compliment.",a=[('moujtahid','studieux, travailleur'),('daser','turbulent, insolent'),('moustawa','niveau'),('3ou9ouba','punition'),('ta3lim','enseignement')])
E(2,'trou',"Compléter : je ne punis pas",'kan3a9eb','negation',"Autour du verbe : ma…ch.",p="ana ma_kan3a9ebch ddrari. || Moi,| je ne punis pas| les enfants.",s=1,d=['kan3a9eb','ma_t3a9ebch'])
E(2,'conjugaison',"Conjuguer « élever » au présent, avec « nous », à la forme négative",'rebba/present','negation',"ma kan-…-ouch, ou -wch après une voyelle.",v=('rebba','present','1p','negatif'),p="ma_kanrebbiwch wladna b lghwat. || Nous n’élevons pas| nos enfants| avec| des cris.")
E(2,'saisie',W,'n:laisser-faire','personne',"5ellini, puis n9ra.",e="Ton frère fait du bruit. Dis-lui : « Laisse-moi étudier, s’il te plaît. » (étudier, avec « je » : n9ra)",r=["5ellini n9ra, 3afak. || Laisse-moi| étudier,| s’il te plaît.","3afak, 5ellini n9ra. || S’il te plaît,| laisse-moi| étudier.","5ellini n9ra, llah_y5ellik. || Laisse-moi| étudier,| s’il te plaît."])
E(2,'saisie',W,'moustawa','vocabulaire',"lmoustawa dyalou, mezyan, puis f l7sab.",e="Dis que son niveau est bon en calcul. (en calcul : f l7sab)",r=["lmoustawa dyalou mezyan f l7sab{le_calcul}. ||1 Son |0niveau| est bon| en| calcul.","lmoustawa dyalou f l7sab{le_calcul} mezyan. ||1 Son |0niveau| en| calcul| est bon.","f l7sab{le_calcul}, lmoustawa dyalou mezyan. || En| calcul,|3 son |2niveau| est bon.","moustawah mezyan f l7sab{le_calcul}. || Son niveau| est bon| en| calcul.","3endou moustawa mezyan{bon#adjectif} f l7sab{le_calcul}. || Il a|1 un |2bon |1niveau| en| calcul."])
E(2,'replique',Q,'3ou9ouba n:laisser-faire','vocabulaire',"Laisser l’enfant s’expliquer, avant de décider.",x="Ton fils a dessiné sur le mur. Ton ami te dit : « 3a9bou! » (punis-le !)",c=[("5ellih ychre7 liya 3lach. || Laisse-le|2 m’|1expliquer| pourquoi.",True,"Oui : tu veux d’abord comprendre."),("tta3lim mouhimm bezzaf. || L’enseignement| est|2 très |1important.",False,"C’est vrai, mais cela ne répond pas."),("jeddi machi 9ari. || Mon grand-père|1 n’est pas |2instruit.",False,"On ne parle pas de lui.")])
E(2,'saisie',R,'daser','vocabulaire',"iyeh, puis chwiya DaSer.",e="La maîtresse demande : « wach weldek mrebbi? » Réponds : « Oui, mais il est un peu turbulent. »",r=["iyeh, walakin chwiya DaSer. || Oui,| mais| il est un peu| turbulent.","iyeh, walakin DaSer chwiya. || Oui,| mais| il est turbulent,| un peu.","iyeh, mrebbi, walakin chwiya DaSer. || Oui,| il est bien élevé,| mais| il est un peu| turbulent.","iyeh, walakin houwa chwiya DaSer. || Oui,| mais| il| est un peu| turbulent."])
u.lecon(2,"Un âne au tableau","parler du travail et du caractère d’un enfant, et laisser quelqu’un faire.",(4,7),['moujtahid daser moustawa','kan3a9eb 3ou9ouba ta3lim'],"Repère le verbe juste après 5elli : il change avec la personne (yl3eb, n9ra).",'laisser-faire-p-1 laisser-faire-p-2 laisser-faire-p-4',
 ("« Laisse-le dormir » se dit :",["5ellih kayn3es","5ellini yn3es","5ellih yn3es"],2,"5ellih, « laisse-le », puis la forme courte avec y- : yn3es."),'laisser-faire',"Discuter avec la maîtresse.")
# 3
E(3,'qcm',C,'n:pour-que','vocabulaire',"bach ynje7 : pour qu’il réussisse.",p="3awen weldek bach ynje7. || Aide| ton fils| pour qu’|3 il réussisse.",c=["Aide ton fils pour qu’il réussisse.","Ton fils a réussi grâce à toi.","Ton fils t’aide quand il réussit."],b=0)
E(3,'trou',"Compléter : un contrôle",'ferd','vocabulaire',"ferD : un petit examen, en classe.",p="3endna ferD ghedda. || Nous avons| un contrôle| demain.",s=1,d=['defter','kar'])
E(3,'transformation',"Même phrase, mais pour ne pas échouer",'n:pour-que','negation',"bach ma…ch : pour ne pas.",p="dar swaye3 bach ynje7. || Il a pris| des cours particuliers| pour| réussir.",r=["dar swaye3 bach ma_ys9eTch. || Il a pris| des cours particuliers| pour| ne pas échouer."])
E(3,'ordre',O,'n7fed n:pour-que','ordre',"L’action, son objet, le moment, puis le but.",p="kan7feD dders koul_nhar bach nnje7. || J’apprends par cœur| la leçon| chaque jour| pour| réussir.",o=[[2,0,1,3,4],[3,4,0,1,2],[0,2,1,3,4]])
E(3,'association',A,'ferd swaye3 kar tabliya ghiyab','vocabulaire',"swaye3 : des heures de cours en plus.",a=[('ferd','contrôle, devoir en classe'),('swaye3','cours particuliers, soutien'),('kar','car (scolaire ou de voyage)'),('tabliya','blouse (d’écolier), tablier'),('ghiyab','absence')])
E(3,'trou',"Compléter : absent",'ghayeb','accord',"Ilyas est un garçon : ghayeb.",p="ilyas ghayeb lyoum, 7it mriD. || Ilyas| est absent| aujourd’hui,| parce qu’|4 il est malade.",s=1,d=['ghayba','ghaybin'])
E(3,'conjugaison',"Conjuguer « apprendre à quelqu’un » au présent, avec « il »",'3ellem/present','personne',"« Il » au présent : kay-.",v=('3ellem','present','3sm','affirmatif'),p="hadchi kay3ellem ddrari SSber. || Cela| apprend| aux enfants| la patience.")
E(3,'saisie',W,'n7fed','vocabulaire',"5aSSou, puis y7feD had SSaf7a.",e="Dis qu’Ilyas doit apprendre par cœur cette page. (cette page : had SSaf7a)",r=["ilyas 5aSSou y7feD had SSaf7a. || Ilyas| doit| apprendre par cœur| cette| page.","5aSS{doit} ilyas y7feD had SSaf7a. ||1 Ilyas |0doit| apprendre par cœur| cette| page.","5aSSou y7feD had SSaf7a. || Il doit| apprendre par cœur| cette| page.","ilyas Darouri y7feD had SSaf7a. || Ilyas| doit absolument| apprendre par cœur| cette| page."])
E(3,'saisie',W,'n:pour-que','negation',"kteb, puis bach ma tnsach.",e="Conseille à un ami : « Écris pour ne pas oublier. » (écris : kteb ; ne pas oublier : ma tnsach)",r=["kteb bach ma_tnsach. || Écris| pour| ne pas oublier.","ktebha bach ma_tnsahach. || Écris-la| pour| ne pas l’oublier.","5aSSek tkteb bach ma_tnsach. || Tu dois| écrire| pour| ne pas oublier.","kteb hadchi bach ma_tnsach. || Écris| ça| pour| ne pas oublier."])
E(3,'replique',Q,'swaye3 n:pour-que','vocabulaire',"Proposer une aide utile.",x="Ta voisine est inquiète : « weldi s9eT f l7sab! »",c=[("lbes Tabliytek! || Mets| ta blouse !",False,"Cela ne l’aidera pas."),("ma_t9elle9ch, 5aSSou swaye3 bach yfhem mezyan. || Ne t’inquiète pas,| il lui faut| des cours particuliers| pour qu’|4 il comprenne| bien.",True,"Oui : tu rassures, puis tu proposes une solution et son but."),("lkar kaywSel m3a ttmenya. || Le car| arrive| vers| huit heures.",False,"Cela n’a rien à voir.")])
E(3,'saisie',R,'ghayeb','vocabulaire',"kan ghayeb, puis 7it mriD.",e="La maîtresse demande : « 3lach ilyas ma jach lbare7? » Réponds : « Il était absent parce qu’il était malade. » (malade : mriD)",r=["kan ghayeb 7it kan mriD. ||0 Il était| absent| parce qu’|3 il était| malade.","kan ghayeb, 7it mriD. || Il était| absent,| parce qu’|3 il est malade.","7it kan mriD. || Parce qu’|1 il était| malade.","kan mriD. || Il était| malade.","ma_jach 7it kan mriD. || Il n’est pas venu| parce qu’|2 il était| malade.","ilyas kan ghayeb 7it kan mriD. || Ilyas| était| absent| parce qu’|4 il était| malade."])
u.lecon(3,"Le contrôle de demain","préparer un contrôle et dire dans quel but on fait quelque chose.",(8,11),['3ellem n7fed ferd swaye3','ghayeb ghiyab kar tabliya'],"Repère bach, puis le verbe qui le suit : il dit qui doit réussir ou ne pas oublier.",'pour-que-p-1 pour-que-p-2 pour-que-p-3',
 ("« J’étudie pour réussir » se dit :",["kan9ra bach kannje7","kan9ra bach nnje7","kan9ra bach ynje7"],1,"bach, puis la forme courte avec « je » : nnje7."),'pour-que',"Aider un enfant à préparer un contrôle.")
# 4
E(4,'qcm',C,'3ellem/passe','vocabulaire',"3ellmatna : elle nous a appris.",p="lmou3ellima 3ellmatna nketbou. || La maîtresse| nous a appris| à écrire.",c=["La maîtresse écrit pour nous.","La maîtresse nous a appris à écrire.","Nous écrivons à la maîtresse."],b=1)
E(4,'trou',"Compléter : la règle",'mistara','vocabulaire',"lmisTara sert à tracer une ligne droite.",p="3Tini lmisTara, 3afak. || Donne-moi| la règle,| s’il te plaît.",s=1,d=['lgouma','lmin7a'])
E(4,'transformation',"Même demande, mais à propos de lui",'n:laisser-faire','personne',"5ellih, « laisse-le », et le verbe avec y-.",p="5ellini n9ra. || Laisse-moi| étudier.",r=["5ellih y9ra. || Laisse-le| étudier."])
E(4,'ordre',O,'9alam','ordre',"L’ordre, l’outil, puis ce qu’il ne faut pas prendre.",p="kteb b l9alam, machi b sstilou. || Écris| avec| le crayon,| pas| avec| le stylo.")
E(4,'association',A,'defter 9alam gouma mistara 9ari','vocabulaire',"La gomme efface le crayon.",a=[('defter','cahier'),('9alam','crayon'),('gouma','gomme'),('mistara','règle (pour tracer)'),('9ari','instruit, qui a fait des études')])
E(4,'conjugaison',"Conjuguer « apprendre à quelqu’un » au passé, avec « je »",'3ellem/passe','personne',"« Je » au passé : -t.",v=('3ellem','passe','1s','affirmatif'),p="3ellemt benti tsoug lpikala. || J’ai appris| à ma fille| à faire| du vélo.")
E(4,'trou',"Compléter : la gomme",'gouma','vocabulaire',"gouma : pour effacer.",p="wach 3endek gouma? || Est-ce que| tu as| une gomme ?",s=2,d=['ferD','Tabliya'])
E(4,'saisie',W,'n:laisser-faire','personne',"5ellini, puis n3awnek.",e="Un enfant n’arrive pas à écrire un mot. Dis-lui : « Laisse-moi t’aider. » (t’aider : n3awnek)",r=["5ellini n3awnek. || Laisse-moi| t’aider.","yallah, 5ellini n3awnek. || Allez,| laisse-moi| t’aider.","aji, 5ellini n3awnek. || Viens,| laisse-moi| t’aider."])
E(4,'saisie',W,'defter','vocabulaire',"nsit, ddefter, puis f ddar.",e="Dis que tu as oublié le cahier à la maison. (j’ai oublié : nsit)",r=["nsit ddefter f ddar. || J’ai oublié| le cahier| à| la maison.","nsit ddefter dyali f ddar. || J’ai oublié|2 mon |1cahier| à| la maison.","sme7i_liya, nsit ddefter f ddar. || Pardon,| j’ai oublié| le cahier| à| la maison.","ddefter nsitou f ddar. || Le cahier,| je l’ai oublié| à| la maison."])
E(4,'replique',Q,'3ellem/imperatif gouma','vocabulaire',"Demander à apprendre, c’est déjà apprendre.",x="Ilyas écrit un mot en arabe et te demande : « wach kat3ref tkteb b7ali? »",c=[("3endi ferD ghedda. || J’ai| un contrôle| demain.",False,"Il ne parle pas de contrôle."),("lgouma f lkar. || La gomme| est dans| le car.",False,"Il ne cherche pas la gomme."),("la, 3ellemni, 3afak! || Non,| apprends-moi,| s’il te plaît !",True,"Oui : 3ellemni, « apprends-moi ».")])
E(4,'saisie',R,'3ellem/passe','vocabulaire',"mrati, puis 3ellmatni.",e="On te demande : « chkoun 3ellmek ddarija? » Réponds : « Ma femme m’a appris. » (elle m’a appris : 3ellmatni)",r=["mrati 3ellmatni. || Ma femme| m’a appris.","mrati lli 3ellmatni. || C’est ma femme| qui| m’a appris.","mrati hiya lli 3ellmatni. || Ma femme,| c’est elle| qui| m’a appris.","mrati 3ellmatni ddarija. || Ma femme| m’a appris| la darija.","3ellmatni mrati. ||1 Ma femme |0m’a appris."])
u.lecon(4,"Apprends-moi !","apprendre quelque chose à quelqu’un et demander les affaires de classe.",(12,15),['defter 9alam 9ari','gouma mistara'],"Repère qui agit après 5elli : « moi » (n-), « eux » (y-…-ou) ou « elle » (t-).",'laisser-faire-p-5 laisser-faire-p-9 laisser-faire-p-10',
 ("« Laisse-moi t’apprendre » se dit :",["5ellini n3ellmek","5ellini 3ellmek","5ellik n3ellmek"],0,"5ellini, « laisse-moi », puis n3ellmek, « je t’apprends » à la forme courte."),'laisser-faire',"Faire les devoirs avec un enfant.")
# 5
E(5,'qcm',C,'llah-y5elli-lik','vocabulaire',"llah y5elli lik + les enfants : un vœu pour les parents.",p="llah_y5elli_lik wladek. || Que Dieu te garde| tes enfants.",c=["Laisse tes enfants, s’il te plaît.","Que Dieu te garde tes enfants.","Tes enfants sont restés avec toi."],b=1)
E(5,'trou',"Compléter : un prix",'ja2iza','vocabulaire',"ja2iza : ce que l’on gagne quand on travaille bien.",p="benti reb7at ja2iza f lmedrasa. || Ma fille| a gagné| un prix| à| l’école.",s=2,d=['3ou9ouba','gouma'])
E(5,'transformation',"Même phrase, avec « elle »",'n:pour-que','personne',"« Elle » : bach tnje7.",p="kay7feD bach ynje7. || Il apprend par cœur| pour| réussir.",r=["kat7feD bach tnje7. || Elle apprend par cœur| pour| réussir."])
E(5,'ordre',O,'terbiya','ordre',"Le sujet, le verbe, puis le lieu.",p="tterbiya katbda f ddar. || L’éducation| commence| à| la maison.",o=[[1,0,2,3],[2,3,1,0]])
E(5,'association',A,'terbiya nstafed ja2iza min7a llah-y5elli-lik','vocabulaire',"La bourse aide à payer les études.",a=[('terbiya','éducation (des enfants)'),('nstafed','tirer profit, apprendre quelque chose (avec « je »)'),('ja2iza','récompense, prix'),('min7a','bourse (d’études)'),('llah-y5elli-lik','que Dieu te garde (ceux que tu aimes)')])
E(5,'conjugaison',"Conjuguer « élever » au futur, avec « je »",'rebba/futur','personne',"« Je » au futur : ghadi n-.",v=('rebba','futur','1s','affirmatif'),p="ghadi_nrebbi weldi f l3roubiya. || J’élèverai| mon fils| à| la campagne.")
E(5,'trou',"Compléter : en tirer profit",'nstafed n:pour-que','personne',"On parle à « tu » : tstafed.",p="9ra mezyan bach tstafed. || Étudie| bien| pour| en tirer profit.",s=3,d=['nstafed','stafedt'])
E(5,'saisie',W,'min7a','vocabulaire',"bla min7a, puis ma n9derch.",e="Dis que, sans bourse, tu ne peux pas continuer tes études. (continuer : nkemmel ; mes études : 9rayti)",r=["bla min7a, ma_n9derch nkemmel 9rayti. || Sans| bourse,| je ne peux pas| continuer| mes études.","ma_n9derch nkemmel 9rayti bla min7a. || Je ne peux pas| continuer| mes études| sans| bourse.","bla min7a, ma_n9derch nkemmel l9raya. || Sans| bourse,| je ne peux pas| continuer| les études.","bla min7a, ma_n9derch nkemmel l9raya dyali. || Sans| bourse,| je ne peux pas| continuer|5 mes |4études.","bla min7a, ma_yemken_lich nkemmel 9rayti. || Sans| bourse,| je ne peux pas| continuer| mes études.","bla min7a, ma_ghadich n9der nkemmel 9rayti. || Sans| bourse,|2,3 je ne pourrai pas| continuer| mes études."])
E(5,'saisie',W,'rebba/passe','personne',"jedda, puis rebbatni.",e="Dis que ta grand-mère t’a élevé. (ma grand-mère : jedda)",r=["jedda rebbatni. || Ma grand-mère| m’a élevé.","jedda lli rebbatni. || C’est ma grand-mère| qui| m’a élevé.","jedda hiya lli rebbatni. || Ma grand-mère,| c’est elle| qui| m’a élevé.","ana rebbatni jedda. ||0 Moi,|2 ma grand-mère |1m’a élevé.","rebbatni jedda. ||1 Ma grand-mère |0m’a élevé."])
E(5,'replique',Q,'llah-y5elli-lik terbiya','vocabulaire',"Un compliment, puis le vœu.",x="Chez des amis, leur petite fille t’apporte un verre de thé et dit « tfeDDel ».",c=[("tbarkellah, mrebbiya! llah_y5elli_likoum bentkoum. || Bravo,| elle est bien élevée !| Que Dieu vous garde| votre fille.",True,"Oui : les parents seront très contents."),("fin ddefter dyalek? || Où| est|2 ton |1cahier ?",False,"Ce n’est pas le moment."),("ma_n9derch, 3endi lbak. || Je ne peux pas,| je passe| le bac.",False,"Elle t’offre seulement un thé.")])
E(5,'saisie',R,'nstafed','vocabulaire',"iyeh, puis stafedt bezzaf.",e="Le professeur demande : « wach stafedti men had dders? » Réponds : « Oui, j’ai beaucoup appris. » (j’ai tiré profit : stafedt)",r=["iyeh, stafedt bezzaf. || Oui,|1,2 j’ai beaucoup appris.","iyeh, stafedt mennou bezzaf. || Oui,|1,3 j’ai beaucoup appris|2 grâce à elle.","iyeh, bezzaf. || Oui,| beaucoup.","iyeh, stafedt bezzaf, choukran. || Oui,|1,2 j’ai beaucoup appris,| merci.","stafedt bezzaf men had dders. ||0,1 J’ai beaucoup appris| de| cette| leçon."])
u.lecon(5,"Que Dieu te les garde","parler d’éducation et féliciter des parents.",(16,19),['terbiya nstafed','ja2iza min7a llah-y5elli-lik'],"Repère ce qui suit bach : un but à atteindre, ou un problème à éviter avec ma…ch.",'pour-que-p-4 pour-que-p-6 pour-que-p-9',
 ("« Pour ne pas échouer », en parlant de lui, se dit :",["bach machi ys9eT","ma bach ys9eT","bach ma ys9eTch"],2,"La négation entoure le verbe, après bach : ma ys9eTch."),'pour-que',"Féliciter des parents.",True)
u.defs('''
ma_t3a9ebnich ; ما تعاقبنيش ; verbe ; kan3a9eb ; - ; ne me punis pas
ghan3a9bek ; غنعاقبك ; verbe ; kan3a9eb ; ghan.غن.p+3a9b.عاقب.r+ek.ك.o ; je vais te punir
kat3a9ebni ; كتعاقبني ; verbe ; kan3a9eb ; kat.كت.p+3a9eb.عاقب.r+ni.ني.o ; tu me punis
ghayew9e3 ; غيوقع ; verbe ; - ; ghay.غي.p+ew9e3.وقع.r ; il va se passer
9Sedti ; قصدتي ; verbe ; b1-38-kan9sed ; 9Sed.قصد.r+ti.تي.s ; tu as voulu dire
3eTTelt ; عطّلت ; verbe ; - ; 3eTTel.عطّل.r+t.ت.s ; j’ai pris du retard
gaddit ; ڭادّيت ; verbe ; - ; gaddi.ڭادّي.r+t.ت.s ; j’ai fait, j’ai préparé
n9errik ; نقرّيك ; verbe ; b1-47-kan9erri ; n.ن.p+9erri.قرّي.r+k.ك.o ; t’enseigner, avec « je »
rriyaDiyat ; الرياضيات ; nom ; - ; r.ال.a+riyaDiyat.رياضيات.r ; les mathématiques
jami3i ; جامعي ; adjectif ; a2-22-jami3a ; - ; universitaire
y9erri ; يقرّي ; verbe ; b1-47-kan9erri ; y.ي.p+9erri.قرّي.r ; enseigner, avec « il »
chchinwiya ; الشينوية ; nom ; - ; ch.ال.a+chinwiya.شينوية.r ; le chinois
l2almaniya ; الألمانية ; nom ; - ; l.ال.a+2almaniya.ألمانية.r ; l’allemand
ttourkiya ; التركية ; nom ; - ; t.ال.a+tourkiya.تركية.r ; le turc
lmou3ellim ; المعلّم ; nom ; b1-37-mou3ellima ; l.ال.a+mou3ellim.معلّم.r ; le maître
oustadna ; أستادنا ; nom ; a2-28-oustad ; oustad.أستاد.r+na.نا.o ; notre professeur
oustadthoum ; أستادتهم ; nom ; a2-28-oustad ; oustadt.أستادت.r+houm.هم.o ; leur professeure
3Taw ; عطاو ; verbe ; a2-32-3ta ; 3Ta.عطا.r+w.و.s ; ils ont donné
ystafdou ; يستافدو ; verbe ; nstafed ; y.ي.p+stafd.ستافد.r+ou.و.s ; tirer profit, avec « ils »
l5ibra ; الخبرة ; nom ; b1-44-5ibra ; l.ال.a+5ibra.خبرة.r ; l’expérience
bnat ; بنات ; nom ; a1-02-bent ; - ; filles
na9eS ; ناقص ; adjectif ; - ; - ; bas, insuffisant
rSem ; رسم ; verbe ; a2-30-rsem ; - ; dessine
5eTT ; خطّ ; nom ; - ; - ; trait, ligne
tgheyyeb ; تغيّب ; verbe ; ghiyab ; - ; il a été absent
walidik ; والديك ; nom ; - ; walidi.والدي.r+k.ك.o ; tes parents
kaychejj3ouk ; كيشجّعوك ; verbe ; a2-31-kanchejje3 ; kay.كي.p+chejj3.شجّع.r+ou.و.s+k.ك.o ; ils t’encouragent
mounikat ; مونيكات ; nom ; b1-37-mounika ; mounik.مونيك.r+at.ات.s ; poupées
3endkoum ; عندكم ; expression ; a1-02-3endi ; 3end.عند.P+koum.كم.o ; vous avez
l3mer ; العمر ; nom ; - ; l.ال.a+3mer.عمر.r ; l’âge
nstafdou ; نستافدو ; verbe ; nstafed ; n.ن.p+stafd.ستافد.r+ou.و.s ; tirer profit, avec « nous »
lmdina ; المدينة ; nom ; - ; l.ال.a+mdina.مدينة.r ; la ville
ngaddou ; نڭادّو ; verbe ; - ; n.ن.p+gadd.ڭادّ.r+ou.و.s ; préparer, avec « nous »
berrad ; برّاد ; nom ; a2-19-berrad ; - ; théière
t3Ti ; تعطي ; verbe ; a2-32-3ta ; t.ت.p+3Ti.عطي.r ; donner, avec « elle »
ara ; أرا ; expression ; - ; - ; donne
3ezz ; عزّ ; verbe ; - ; - ; il est cher (au cœur)
5ellitina ; خلّيتينا ; verbe ; a1-14-5elli ; 5elli.خلّي.r+ti.تي.s+na.نا.o ; tu nous as laissés
nche3lou ; نشعلو ; verbe ; a2-21-ch3el ; n.ن.p+che3l.شعل.r+ou.و.s ; allumer, avec « nous »
''')
ec=u.ec
for r,t in [
(7651,"ma_t3a9ebnich. || Ne me punis pas."),
(7650,"ghan3a9bek. || Je vais te punir."),
(7653,"3lach kat3a9ebni? || Pourquoi| me punis-tu ?"),
(7652,"hadi 3ou9ouba. || C’est| une punition."),
(337,"ach ghayew9e3 f lmti7an? || Que| se passera-t-il| à| l’examen ?"),
(10,"ghaykoun 3endna mti7an, ila hadchi lli 9Sedti. ||0,1 Nous aurons| un examen,| si| c’est cela| que| tu voulais dire."),
(176,"salam, sme7_liya 3eTTelt ttmarin dyali. || Bonjour,| excuse-moi,| j’ai pris du retard|4 dans mes |3exercices."),
(298,"gaddit ttmarin bla 7tta{aucun#autre-} mouchkil lbare7. || J’ai fait| les exercices| sans| aucun| problème| hier."),
(2215,"achmen medrasa lach katmchi? || Quelle| école|2,3 fréquentes-tu ?"),
(2411,"achmen medrasa lach kaymchi? || Quelle| école|2,3 fréquente-t-il ?"),
(2236,"chkoun kan l2oustad dyalek? || Qui| était|3 ton |2professeur ?"),
(2352,"wach 3ziza 3lih lmedrasa? || Est-ce qu’|2 il |1aime|3 l’école ?"),
(5129,"5aSSni ngoul l lmedrasa bila ghadi_nt3eTTel. || Je dois| dire| à| l’école| que| je serai en retard."),
(5163,"kount ghadi_njib wladi men lmedrasa. ||0,1 J’allais chercher| mes enfants| à| l’école."),
(5128,"5aSSni nmchi njib wladi f 5ems d9aye9. || Je dois| aller| chercher| mes enfants| dans| cinq| minutes."),
(1353,"daba n9errik. || Maintenant,| je t’enseigne."),
(2417,"chkoun 3ellmek dakchi? || Qui| t’a appris| cela ?"),
(6796,"3endna oustad mezyan{bon#adjectif}. || Nous avons|1 un |2bon |1professeur."),
(7181,"ana oustad dyal rriyaDiyat. || Je| suis professeur| de| mathématiques."),
(7182,"ana oustad jami3i. || Je| suis professeur| à l’université."),
(8472,"kayt3ellem 7wayej jdad. || Il apprend|2 de nouvelles |1choses."),
(8520,"l2oustad dyalna kay3ref y9erri mezyan. ||1 Notre |0professeur| sait|4 bien |3enseigner."),
(9152,"ana kant3ellem chchinwiya. || Moi,| j’apprends| le chinois."),
(9156,"bghit nt3ellem l2almaniya. || Je veux| apprendre| l’allemand."),
(9160,"t3ellemt ttourkiya men l2aflam. || J’ai appris| le turc| avec| les films."),
(9990,"chkoun lmou3ellim dyalek? || Qui| est|2 ton |1maître ?"),
(11085,"5ti lkbira oustada. || Ma |1grande |0sœur| est professeure."),
(11588,"kay3jebna oustadna. ||0 Nous aimons bien| notre professeur."),
(11793,"l2oustada kant m3eSSba chwiya. || La professeure| était|3 un peu |2en colère."),
(11606,"ttlamed 3Taw kadou l oustadthoum. || Les élèves| ont donné| un cadeau| à| leur professeure."),
(1564,"bghit ga3 ttlamed ystafdou men l5ibra dyalek. || Je veux que| tous| les élèves| tirent profit| de|6 ton |5expérience."),
(1349,"3endi tlata d ddrari, jouj bnat w weld. || J’ai| trois|2,3 enfants :| deux| filles| et| un garçon."),
(2196,"benti raha hna. || Ma fille|1 est| ici."),
(2204,"wladna f lmirikan{l’Amérique}. || Nos enfants| sont en| Amérique."),
(2379,"wach weldek hna? || Est-ce que| ton fils| est ici ?"),
(36,"wa rah 3echr_snin hadi. ||3 Il y a |0,1bien|2 dix ans."),
(641,"walakin rah ghatkoun kbira 3lik b chi 3echrin 3am. || Mais|1,2 elle doit être| plus âgée| que toi| de| quelque| vingt| ans."),
(2523,"5demt temma 5ems_snin. || J’ai travaillé| là-bas| cinq ans."),
(200,"llah_y5elli_lik ma 3ezz 3lik. || Que Dieu te garde| ceux|3 qui te |2sont chers."),
(61,"5ellini ngoul lik wa7ed l7aja. || Laisse-moi|2 te |1dire|3 une| chose."),
(782,"baraka 3liya, 5ellini nkemmel 5edmti. ||0,1 Ça me suffit,| laisse-moi| finir| mon travail."),
(9255,"5ellini nkemmel. || Laisse-moi| finir."),
(9701,"5ellini nchouf. || Laisse-moi| voir."),
(9791,"5ellini n3awnek. || Laisse-moi| t’aider."),
(9883,"5ellini nchre7. || Laisse-moi| expliquer."),
(4360,"5ellini njerreb Tajin had lmerra. || Laisse-moi| goûter| un tajine|3,4 cette fois."),
(6826,"3lach 5ellitina m3ah? || Pourquoi| nous as-tu laissés| avec lui ?"),
(9,"bghit n3ref ch7al b9a liya d lwe9t bach n9ra. || Je veux| savoir| combien|5,6 de temps|4 il me |3reste| pour| étudier."),
(8218,"moustawa na9eS. ||0,1 Un niveau bas."),
(9101,"rSem 5eTT b lmisTara. || Trace| un trait| avec| la règle."),
(9999,"chkoun tgheyyeb lyoum? || Qui| est absent| aujourd’hui ?"),
(2277,"3endek chi 9alam? || Tu as| un| crayon ?"),
(2365,"ara liya l9alam. || Donne|1 -moi| le crayon."),
(7378,"tta3lim Darouri. || L’enseignement| est indispensable."),
(315,"wach walidik kaychejj3ouk? || Est-ce que| tes parents| t’encouragent ?"),
(7719,"3endi jouj mounikat. || J’ai| deux| poupées."),
(2175,"ch7al f_3mrek? || Quel âge| as-tu ?"),
(642,"Sara7a, 3endkoum nefs l3mer. || Franchement,| vous avez| le même| âge."),
(1214,"nti dkiya bezzaf. || Tu| es|2 très |1intelligente."),
(5000,"nstafdou men lmdina w dakchi lli t9der t3Ti. || Profitons| de| la ville| et| de tout ce| qu’|6 elle peut| donner."),
(358,"kayban_liya 5aSSna ngaddou chi berrad d atay, w nsa 3liya l5edma. || Je crois que| nous devons| préparer| une| théière| de| thé,| et|8,9 oublie|10 le travail."),
(1068,"wach jebti chi_7aja bach nche3lou l3afya? || Est-ce que| tu as apporté| quelque chose| pour| allumer| le feu ?"),
]: ec(r,t)

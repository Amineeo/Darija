from u55c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'n:posologie','vocabulaire',"jouj merrat : deux fois ; f nnhar : par jour.",p="5oud ddwa jouj_merrat f nnhar. || Prends| le médicament| deux fois|3,4 par jour.",c=["Prends deux médicaments aujourd’hui.","Prends le médicament deux fois par jour.","Prends le médicament dans deux jours."],b=1)
E(1,'trou',"Compléter : enflée",'menfou5','accord',"rejli, « ma jambe », est féminin : menfou5a.",p="rejli menfou5a, ma_n9derch nmchi. || Ma jambe| est enflée,| je ne peux pas| marcher.",s=1,d=['menfou5','menfou5in'])
E(1,'transformation',"Même conseil, mais avant le repas",'n:posologie','vocabulaire',"9bel : avant ; men be3d : après.",p="5oud lkina men_be3d{après#preposition} lmakla. || Prends| le cachet| après| le repas.",r=["5oud lkina 9bel lmakla. || Prends| le cachet| avant| le repas."])
E(1,'ordre',O,'tbib-snan','ordre',"« Je dois », le verbe, puis chez qui.",p="5aSSni nmchi 3end Tbib_ssnan. || Je dois| aller| chez| le dentiste.")
E(1,'association',A,'dersa tbib-snan menfou5 2a3rad ma-ykoun-bas','vocabulaire',"ma ykoun bas se dit à quelqu’un qui est malade.",a=[('dersa','dent du fond, molaire'),('tbib-snan','dentiste'),('menfou5','enflé, gonflé'),('2a3rad','symptômes'),('ma-ykoun-bas','j’espère que ce n’est rien, remets-toi bien')])
E(1,'trou',"Compléter : j’ai mal à",'dersa','accord',"Dersa est féminin : katDerrni.",p="katDerrni Dersa men lbare7. || J’ai mal à| une dent| depuis| hier.",s=0,d=['kayDerrni','kay7ekkni'])
E(1,'conjugaison',"Conjuguer « guérir » au passé, avec « il »",'bra/passe','personne',"« Il » au passé : bra, sans rien ajouter.",v=('bra','passe','3sm','affirmatif'),p="baba bra, l7emdoullah. || Mon père| est guéri,| Dieu merci.")
E(1,'saisie',W,'dersa','accord',"katDerrni, au féminin, puis Dersa.",e="Dis que tu as mal à une dent depuis hier. (depuis hier : men lbare7)",r=["katDerrni Dersa men lbare7. || J’ai mal à| une dent| depuis| hier.","katDerrni Dersti men lbare7. || J’ai mal à| ma dent| depuis| hier.","Dersti katDerrni men lbare7. ||1 J’ai mal à |0ma dent|2 depuis| hier.","men lbare7 w Dersti katDerrni. || Depuis| hier,|4 j’ai mal à |3ma dent.","men lbare7 katDerrni Dersa. || Depuis| hier,| j’ai mal à| une dent.","katDerrni DDersa men lbare7. || J’ai mal à| la dent| depuis| hier.","DDersa katDerrni men lbare7. ||1 J’ai mal à |0la dent|2 depuis| hier.","men lbare7 w DDersa katDerrni. || Depuis| hier,|4 j’ai mal à |3la dent."])
E(1,'saisie',W,'kantwejje3','vocabulaire',"kantwejje3 : plus fort que kayDerrni.",e="Dis que tu n’as pas dormi et que tu souffres beaucoup. (je n’ai pas dormi : ma n3estch)",r=["ma_n3estch, kantwejje3 bezzaf. || Je n’ai pas dormi,| je souffre| beaucoup.","ma_n3estch w kantwejje3 bezzaf. || Je n’ai pas dormi| et| je souffre| beaucoup.","kantwejje3 bezzaf, ma_n3estch. || Je souffre| beaucoup,| je n’ai pas dormi.","kantwejje3 bezzaf w ma_n3estch. || Je souffre| beaucoup| et| je n’ai pas dormi."])
E(1,'replique',Q,'ma-ykoun-bas','vocabulaire',"ma ykoun bas : on souhaite que ce ne soit rien.",x="Un ami t’appelle : « ana mriD, w ma n9derch n5rej. » Que réponds-tu ?",c=[("mebrouk 3lik! || Félicitations| à toi !",False,"On ne félicite pas un malade."),("ma_ykoun_bas! chnou kayDerrek? || J’espère que ce n’est rien !| Où| as-tu mal ?",True,"Oui : tu montres que tu t’inquiètes, puis tu poses une question."),("5oud lfaSma. || Prends| le pansement.",False,"Rien ne dit qu’il est blessé.")])
E(1,'saisie',R,'n:posologie','vocabulaire',"telt merrat, puis f nnhar.",e="Le pharmacien demande : « ch7al men merra f nnhar? » Réponds : « Trois fois par jour, après le repas. » (trois fois : telt merrat)",r=["telt_merrat f nnhar, men_be3d{après#preposition} lmakla. || Trois fois|1,2 par jour,| après| le repas.","tlata_d_lmerrat f nnhar, men_be3d{après#preposition} lmakla. || Trois fois|1,2 par jour,| après| le repas.","telt_merrat, men_be3d{après#preposition} lmakla. || Trois fois,| après| le repas.","tlata_d_lmerrat, men_be3d{après#preposition} lmakla. || Trois fois,| après| le repas.","men_be3d{après#preposition} lmakla, telt_merrat f nnhar. || Après| le repas,| trois fois|3,4 par jour.","kana5dou telt_merrat f nnhar, men_be3d{après#preposition} lmakla. || Je le prends| trois fois|2,3 par jour,| après| le repas."])
u.lecon(1,"Une nuit sans dormir","dire où j’ai mal, et combien de fois par jour prendre un médicament.",(0,3),['dersa tbib-snan menfou5','kantwejje3 2a3rad ma-ykoun-bas bra'],"Repère ce qui dit le rythme : le nombre de fois avec f nnhar, ou koul et une durée.",'posologie-p-1 posologie-p-2 posologie-p-3',
 ("« Deux fois par jour » se dit :",["jouj merrat f nnhar","koul jouj merrat","jouj merrat l nhar"],0,"Le nombre de fois, puis f nnhar, « dans le jour »."),'posologie',"Parler avec un pharmacien.")
# 2
E(2,'qcm',C,'n:aller-mieux','vocabulaire',"mazal : encore. La douleur est toujours là.",p="mazal kayDerrni rasi. ||0 J’ai encore |1mal| à la tête.",c=["Je n’ai plus mal à la tête.","J’ai encore mal à la tête.","J’ai eu mal à la tête."],b=1)
E(2,'trou',"Compléter : des gouttes",'9etra','accord',"Après jouj, le pluriel : 9eTrat.",p="dir jouj 9eTrat f l3in. || Mets| deux| gouttes| dans| l’œil.",s=2,d=['9eTra','7ebba'])
E(2,'transformation',"Dire que c’est fini : ne… plus",'n:aller-mieux','negation',"mazal, « encore », devient ma b9ach, « ne… plus ».",p="mazal kayDerrni Dehri. ||0 J’ai encore |1mal| au dos.",r=["ma_b9ach kayDerrni Dehri. ||0 Je n’ai plus |1mal| au dos.","Dehri ma_b9ach kayDerrni. ||1 Je n’ai plus |2mal |0au dos."])
E(2,'ordre',O,'n:aller-mieux','ordre',"Qui, « mieux », puis men et la comparaison.",p="ana 7sen men lbare7, l7emdoullah. || Je| vais mieux| qu’|3 hier,| Dieu merci.",o=[[4,0,1,2,3]])
E(2,'association',A,'3ilaj mtabe3 7ebba 9etra 3la-rri9','vocabulaire',"3la rri9 : sans rien manger avant.",a=[('3ilaj','traitement, soins'),('mtabe3','qui suit (un traitement)'),('7ebba','comprimé, pilule'),('9etra','goutte'),('3la-rri9','à jeun')])
E(2,'trou',"Compléter : à jeun",'3la-rri9','vocabulaire',"3la rri9 : le matin, avant de manger.",p="dir tta7alil 3la_rri9. || Fais| les analyses| à jeun.",s=2,d=['3la_berra','f_lwe9t'])
E(2,'conjugaison',"Conjuguer « soigner » au présent, avec « il »",'dawa/present','personne',"« Il » au présent : kay-.",v=('dawa','present','3sm','affirmatif'),p="had TTbib kaydawi weldi. || Ce| médecin| soigne| mon fils.")
E(2,'saisie',W,'n:aller-mieux','vocabulaire',"ana 7sen, puis men lbare7.",e="Dis que tu vas mieux qu’hier. (mieux que : 7sen men)",r=["ana 7sen men lbare7. || Je| vais mieux| qu’|3 hier.","lyoum ana 7sen men lbare7. || Aujourd’hui,| je| vais mieux| qu’|4 hier.","wellit 7sen men lbare7. || Je vais| mieux| qu’|3 hier.","7sen men lbare7. || Mieux| qu’|2 hier.","ana lyoum 7sen men lbare7. ||0,2 Je vais mieux |1aujourd’hui|3 qu’|4 hier."])
E(2,'saisie',W,'7ebba','ordre',"5oud 7ebba, puis koul tmen swaye3.",e="Conseille à un ami : « Prends un comprimé toutes les huit heures. » (huit heures : tmen swaye3)",r=["5oud 7ebba koul tmen_swaye3. || Prends| un comprimé| toutes les| huit heures.","7ebba koul tmen_swaye3. || Un comprimé| toutes les| huit heures.","5oud wa7ed l7ebba koul tmen_swaye3. || Prends|1 un |2comprimé| toutes les| huit heures.","koul tmen_swaye3 5oud 7ebba. || Toutes les| huit heures,| prends| un comprimé.","chreb 7ebba koul tmen_swaye3. || Prends| un comprimé| toutes les| huit heures.","5aSSek ta5oud 7ebba koul tmen_swaye3. || Tu dois| prendre| un comprimé| toutes les| huit heures."])
E(2,'replique',Q,'mtabe3 3ilaj','vocabulaire',"On répond avec le nom du médicament et le rythme.",x="Le médecin te demande : « achmen dwa mtabe3 daba? »",c=[("kanchreb ssirou telt_merrat f nnhar. || Je bois| le sirop| trois fois|3,4 par jour.",True,"Oui : le médicament, puis combien de fois."),("ana 7sen men lbare7. || Je| vais mieux| qu’|3 hier.",False,"C’est une bonne nouvelle, mais il demande ton traitement."),("jeddi mriD_b_ssekkar. || Mon grand-père| est diabétique.",False,"Il parle de toi, pas de ton grand-père.")])
E(2,'saisie',R,'n:aller-mieux','negation',"mazal, puis kayDerrni.",e="On te demande : « wach briti? » Réponds : « Non, j’ai encore mal au dos. » (mon dos : Dehri)",r=["la, mazal kayDerrni Dehri. || Non,|1 j’ai encore |2mal| au dos.","la, mazal Dehri kayDerrni. || Non,|1 j’ai encore |3mal |2au dos.","la, ba9i Dehri kayDerrni. || Non,|1 j’ai encore |3mal |2au dos.","la, ba9i kayDerrni Dehri. || Non,|1 j’ai encore |2mal| au dos.","la, Dehri mazal kayDerrni. || Non,|2 j’ai encore |3mal |1au dos.","la, Dehri ba9i kayDerrni. || Non,|2 j’ai encore |3mal |1au dos.","mazal, Dehri ba9i kayDerrni. || Pas encore,|2 j’ai encore |3mal |1au dos.","mazal kayDerrni Dehri. ||0 J’ai encore |1mal| au dos."])
u.lecon(2,"Chez le dentiste","dire si je vais mieux, pareil ou moins bien, et parler de mon traitement.",(4,7),['3ilaj mtabe3 dawa','7ebba 9etra 3la-rri9'],"Repère le mot qui dit l’évolution : 7sen, « mieux » ; mazal, « encore » ; ma b9ach, « ne… plus ».",'aller-mieux-p-1 aller-mieux-p-3 aller-mieux-p-4',
 ("« Je n’ai plus mal au dos » se dit :",["ma mazalch kayDerrni Dehri","mazal ma kayDerrni Dehri","ma b9ach kayDerrni Dehri"],2,"« Ne… plus » : ma b9ach, puis le présent."),'aller-mieux',"Donner de tes nouvelles à un médecin.")
# 3
E(3,'qcm',C,'n:rapporter-consigne','vocabulaire',"gal liya, puis la forme courte : il m’a dit de…",p="TTbib gal_liya nchreb lma bezzaf. || Le médecin| m’a dit| de boire|4 beaucoup |3d’eau.",c=["Le médecin boit beaucoup d’eau.","Le médecin m’a dit de boire beaucoup d’eau.","J’ai dit au médecin de boire de l’eau."],b=1)
E(3,'trou',"Compléter : le vaccin",'jelba','vocabulaire',"jjelba : la piqûre qui protège d’une maladie.",p="wach derti jjelba l weldek? || Est-ce que| tu as fait faire| le vaccin| à| ton fils ?",s=2,d=['DDersa','lfaSma'])
E(3,'transformation',"Même ordre, mais pour lui",'n:rapporter-consigne','personne',"Pour lui : gal lih, et le verbe avec y-.",p="gal_liya nchreb lma. || Il m’a dit| de boire| de l’eau.",r=["gal_lih ychreb lma. || Il lui a dit| de boire| de l’eau."])
E(3,'ordre',O,'n:rapporter-consigne','ordre',"Qui l’a dit, à qui, l’action, puis où.",p="lfermliya galt_liya ntsenna hna. || L’infirmière| m’a dit| d’attendre| ici.",o=[[1,0,2,3]])
E(3,'association',A,'merd mikroub jelba skanir lasourans','vocabulaire',"lasourans rembourse une partie des soins.",a=[('merd','maladie'),('mikroub','microbe'),('jelba','vaccin'),('skanir','scanner (examen)'),('lasourans','assurance')])
E(3,'trou',"Compléter : n’est pas contagieux",'kay3di','negation',"Autour du verbe : ma…ch.",p="ma_t5afch, hadchi ma_kay3dich. || N’aie pas peur,| ça| n’est pas contagieux.",s=2,d=['kay3di','ma_kayDerrnich'])
E(3,'conjugaison',"Conjuguer « soigner » au passé, avec « elle »",'dawa/passe','personne',"« Elle » au passé : dawat.",v=('dawa','passe','3sf','affirmatif'),p="jedda dawat rasha b l9renfel. || Ma grand-mère| s’est soignée|2 toute seule| avec| du clou de girofle.")
E(3,'saisie',W,'n:rapporter-consigne','negation',"gal liya, puis ma nakoulch lmel7a.",e="Dis que le médecin t’a dit de ne pas manger de sel. (ne pas manger, avec « je » : ma nakoulch)",r=["TTbib gal_liya ma_nakoulch lmel7a. || Le médecin| m’a dit| de ne pas manger| de sel.","gal_liya TTbib ma_nakoulch lmel7a. ||1 Le médecin |0m’a dit| de ne pas manger| de sel.","gal_liya ma_nakoulch lmel7a. || Il m’a dit| de ne pas manger| de sel."])
E(3,'saisie',W,'skanir','vocabulaire',"5aSSni ndir, puis skanir.",e="Dis que tu dois faire un scanner demain. (faire, avec « je » : ndir)",r=["5aSSni ndir skanir ghedda. || Je dois| faire| un scanner| demain.","5aSSni ndir sskanir ghedda. || Je dois| faire| le scanner| demain.","ghedda ghadi_ndir skanir. || Demain,| je vais faire| un scanner.","ghedda 5aSSni ndir skanir. || Demain,| je dois| faire| un scanner.","5aSSni ndir wa7ed sskanir ghedda. || Je dois| faire|2 un |3scanner| demain.","5aSSni ghedda ndir skanir. || Je dois,| demain,| faire| un scanner.","ghadi_ndir skanir ghedda. || Je vais faire| un scanner| demain."])
E(3,'replique',Q,'n:rapporter-consigne','personne',"On répète la consigne avec n-, « je ».",x="En sortant de chez le médecin, ta femme te demande : « chnou gal lik? »",c=[("gal_liya nerta7, w ma_nekmich. || Il m’a dit| de me reposer,| et| de ne pas fumer.",True,"Oui : deux consignes, toutes les deux avec « je »."),("TTbib 3endou lasourans. || Le médecin| a| une assurance.",False,"Cela ne dit pas ce qu’il t’a conseillé."),("galt_lih yn3es bekri. || Elle lui a dit| de dormir| tôt.",False,"Ce n’est ni la bonne personne, ni le médecin.")])
E(3,'saisie',R,'lasourans','vocabulaire',"iyeh, puis 3endi lasourans.",e="À la clinique, on te demande : « wach 3endek lasourans? » Réponds : « Oui, j’ai une assurance. »",r=["iyeh, 3endi lasourans. || Oui,| j’ai| une assurance.","iyeh, 3endi. || Oui,| j’en ai une.","3endi lasourans. || J’ai| une assurance.","iyeh, ana 3endi lasourans. || Oui,| moi,| j’ai| une assurance."])
u.lecon(3,"Le médecin m’a dit de…","rapporter ce que le médecin m’a dit de faire ou de ne pas faire.",(8,11),['merd mikroub kay3di','jelba skanir lasourans 3dem'],"Repère le verbe qui suit gal liya ou gal lih : n- pour moi, y- pour lui.",'rapporter-consigne-p-1 rapporter-consigne-p-2 rapporter-consigne-p-3',
 ("« Il m’a dit de boire de l’eau » se dit :",["gal liya ychreb lma","gal liya nchreb lma","gal liya kanchreb lma"],1,"Après gal liya, la forme courte avec « je » : nchreb."),'rapporter-consigne',"Raconter une visite chez le médecin.")
# 4
E(4,'qcm',C,'n:posologie fasma','vocabulaire',"koul nhar : chaque jour.",p="beddel lfaSma koul_nhar. || Change| le pansement| chaque jour.",c=["Change le pansement chaque jour.","Enlève le pansement demain.","Achète des pansements pour la journée."],b=0)
E(4,'trou',"Compléter : la canne",'3oukkaz','vocabulaire',"l3oukkaz aide à marcher.",p="kaytmechcha b l3oukkaz. || Il marche| avec| une canne.",s=2,d=['lfaSma','jjelba'])
E(4,'transformation',"Même phrase, mais trois fois par jour",'n:posologie','accord',"Devant merrat, tlata devient telt.",p="kanchreb ssirou jouj_merrat f nnhar. || Je bois| le sirop| deux fois|3,4 par jour.",r=["kanchreb ssirou telt_merrat f nnhar. || Je bois| le sirop| trois fois|3,4 par jour.","kanchreb ssirou tlata_d_lmerrat f nnhar. || Je bois| le sirop| trois fois|3,4 par jour."])
E(4,'ordre',O,'mrid-b-sekkar','ordre',"D’abord la maladie, puis la conséquence.",p="jeddi mriD_b_ssekkar, ma_kayakoulch l7elwa. || Mon grand-père| est diabétique,| il ne mange pas| de gâteaux.",o=[[0,2,3,1]])
E(4,'association',A,'fasma 3oukkaz 3dem jism kay7ekkni','vocabulaire',"kay7ekkni : on a envie de se gratter.",a=[('fasma','pansement'),('3oukkaz','canne, béquille'),('3dem','os'),('jism','corps'),('kay7ekkni','ça me démange, ça me gratte')])
E(4,'conjugaison',"Conjuguer « guérir » au passé, avec « je », à la forme négative",'bra/passe','negation',"ma…ch autour de brit.",v=('bra','passe','1s','negatif'),p="ma_britch, 5aSSni nrje3 3end TTbib. || Je ne suis pas guéri,| je dois| retourner| chez| le médecin.")
E(4,'trou',"Compléter : élevée",'tansyou','accord',"TanSyou est féminin : Tal3a.",p="TTanSyou dyalek Tal3a chwiya. ||1 Ta |0tension| est|3 un peu |2élevée.",s=2,d=['Tale3','Tal3in'])
E(4,'saisie',W,'n:posologie','vocabulaire',"dir lpoumada, puis merra f nnhar.",e="Conseille à un ami : « Mets la pommade une fois par jour. » (la pommade : lpoumada)",r=["dir lpoumada merra f nnhar. || Mets| la pommade| une fois|3,4 par jour.","dir lpoumada merra we7da f nnhar. || Mets| la pommade|3 une seule |2fois|4,5 par jour.","merra f nnhar, dir lpoumada. || Une fois|1,2 par jour,| mets| la pommade.","dir lpoumada merra koul_nhar. || Mets| la pommade| une fois| chaque jour.","5aSSek tdir lpoumada merra f nnhar. || Tu dois| mettre| la pommade| une fois|4,5 par jour."])
E(4,'saisie',W,'kay7ekkni','ordre',"Dehri, puis kay7ekkni ; l’autre ordre est bon aussi.",e="Dis que ton dos te démange. (mon dos : Dehri)",r=["Dehri kay7ekkni. || Mon dos| me démange.","kay7ekkni Dehri. ||1 Mon dos |0me démange.","Dehri kay7ekkni bezzaf. || Mon dos| me démange| beaucoup.","kay7ekkni Dehri bezzaf. ||1 Mon dos |0me démange|2 beaucoup."])
E(4,'replique',Q,'mrid-b-sekkar','vocabulaire',"Proposer autre chose, sans insister.",x="Tu offres un gâteau à L7ajj Driss. Il te dit : « sme7 liya, ana mriD b ssekkar. »",c=[("koul, koul! chwiya d l7elwa ma_fiha walou. || Mange,| mange !| Un peu| de| gâteau,|5,6 ce n’est rien.",False,"Pour lui, c’est dangereux : il ne faut pas insister."),("dir faSma. || Mets| un pansement.",False,"Un pansement ne soigne pas le diabète."),("ma_kaynch mouchkil. ndir lik atay bla sekkar? || Il n’y a pas| de problème.|3 Je te |2fais| un thé| sans| sucre ?",True,"Oui : tu respectes sa santé, et tu restes accueillant.")])
E(4,'saisie',R,'3dem','vocabulaire',"3Dem, puis mherres.",e="On te demande : « 3lach kaytmechcha b l3oukkaz? » Réponds : « Parce que sa jambe est cassée. » (sa jambe : rejlou ; cassée : mherrsa)",r=["7it rejlou mherrsa. || Parce que| sa jambe| est cassée.","7itach rejlou mherrsa. || Parce que| sa jambe| est cassée.","rejlou mherrsa. || Sa jambe| est cassée.","7it rejlou therrsat. || Parce que| sa jambe| s’est cassée.","7it 3endou rejlou mherrsa. || Parce qu’|1 il a| la jambe| cassée.","7it l3Dem dyal rejlou mherres. || Parce que| l’os| de| sa jambe| est cassé."])
u.lecon(4,"Le remède de grand-mère","expliquer un soin de tous les jours et parler d’une maladie longue.",(12,15),['fasma 3oukkaz kay7ekkni','mrid-b-sekkar tansyou jism'],"Repère le moment ou la durée : avant de dormir, une semaine entière, une fois par mois.",'posologie-p-6 posologie-p-9 posologie-p-10',
 ("« Trois fois par jour » se dit :",["telt merrat f nnhar","tlata merrat f nnhar","telt merra f nnhar"],0,"Devant merrat, tlata devient telt : telt merrat."),'posologie',"Aider un proche à suivre son traitement.")
# 5
E(5,'qcm',C,'n9te3-lgarrou','vocabulaire',"n9Te3 lgarrou : mot à mot, « couper la cigarette ».",p="bghit n9Te3_lgarrou had l3am. || Je veux| arrêter de fumer| cette| année.",c=["Je veux acheter des cigarettes.","J’ai arrêté de fumer il y a un an.","Je veux arrêter de fumer cette année."],b=2)
E(5,'trou',"Compléter : saine",'si77i','accord',"makla est féminin : Si77iya.",p="l5ouDra makla Si77iya. || Les légumes| sont une nourriture| saine.",s=2,d=['Si77i','r9i9a'])
E(5,'transformation',"Même consigne, mais interdire",'n:rapporter-consigne','negation',"Pour interdire : ma n…ch.",p="TTbib gal_liya nakoul l5oubz. || Le médecin| m’a dit| de manger| du pain.",r=["TTbib gal_liya ma_nakoulch l5oubz. || Le médecin| m’a dit| de ne pas manger| de pain."])
E(5,'ordre',O,'d3afit','ordre',"Le verbe, le nombre, puis le moment.",p="D3afit jouj kilou{kilos} f had chchher. || J’ai maigri| de deux| kilos|3,4 ce| mois-ci.",o=[[3,4,5,0,1,2]])
E(5,'association',A,'n9te3-lgarrou d3afit r9i9 si77i t7essen','vocabulaire',"r9i9 décrit la personne ; D3afit, ce qui lui est arrivé.",a=[('n9te3-lgarrou','arrêter de fumer (avec « je »)'),('d3afit','j’ai maigri'),('r9i9','maigre, mince'),('si77i','sain, bon pour la santé'),('t7essen','il s’est amélioré, il va mieux')])
E(5,'conjugaison',"Conjuguer « guérir » au futur, avec « tu » au masculin",'bra/futur','personne',"« Tu » au futur : ghadi t-.",v=('bra','futur','2sm','affirmatif'),p="kemmel ddwa, w ghadi_tbra dghya. || Continue| le médicament,| et| tu vas guérir| vite.")
E(5,'trou',"Compléter : de marcher, avec « il »",'n:rapporter-consigne','personne',"gal lih : c’est lui qui marche, donc y-.",p="gal_lih ytmechcha koul_nhar. || Il lui a dit| de marcher| chaque jour.",s=1,d=['ntmechcha','kaytmechcha'])
E(5,'saisie',W,'n:rapporter-consigne n9te3-lgarrou','personne',"gal liya, puis n9Te3 lgarrou.",e="Dis que le médecin t’a dit d’arrêter de fumer. (arrêter de fumer : n9Te3 lgarrou)",r=["TTbib gal_liya n9Te3_lgarrou. || Le médecin| m’a dit| d’arrêter de fumer.","TTbib gal_liya n7bes lgarrou. || Le médecin| m’a dit| d’arrêter| la cigarette.","gal_liya TTbib n9Te3_lgarrou. ||1 Le médecin |0m’a dit| d’arrêter de fumer.","gal_liya n9Te3_lgarrou. || Il m’a dit| d’arrêter de fumer.","TTbib gal_liya 5aSSni n9Te3_lgarrou. || Le médecin| m’a dit| que je dois| arrêter de fumer.","TTbib gal_liya ma_nekmich. || Le médecin| m’a dit| de ne pas fumer.","TTbib gal_liya ma_nb9ach nekmi. || Le médecin| m’a dit| de ne plus| fumer."])
E(5,'saisie',W,'t7essen','vocabulaire',"nn3as dyali, puis t7essen.",e="Dis que ton sommeil s’est beaucoup amélioré. (le sommeil : nn3as)",r=["nn3as dyali t7essen bezzaf. ||1 Mon |0sommeil|2 s’est |3beaucoup |2amélioré.","nn3as dyali bezzaf t7essen. ||1 Mon |0sommeil|3 s’est |2beaucoup |3amélioré.","t7essen nn3as dyali bezzaf. ||2 Mon |1sommeil|0 s’est |3beaucoup |0amélioré.","daba nn3as dyali t7essen bezzaf. || Maintenant,|2 mon |1sommeil|3 s’est |4beaucoup |3amélioré."])
E(5,'replique',Q,'r9i9 d3afit','vocabulaire',"Donner la raison, sans se vexer.",x="Une voisine âgée te regarde : « meskin! 3lach welliti r9i9? »",c=[("kant fiya ss5ana simana kamla, walakin daba ana 7sen. ||0,1 J’ai eu|2 de la fièvre| une semaine| entière,| mais| maintenant| je| vais mieux.",True,"Oui : la raison, puis une nouvelle rassurante."),("Dersa menfou5a. || La dent| est enflée.",False,"Cela n’explique pas pourquoi tu as maigri."),("nti lli r9i9a! || C’est toi| qui| es maigre !",False,"Elle s’inquiète pour toi : ce serait impoli.")])
E(5,'saisie',R,'bra/passe n:aller-mieux','personne',"brit, l7emdoullah.",e="Un voisin te demande : « wach briti? » Réponds : « Oui, je suis guéri, Dieu merci. »",r=["iyeh, brit, l7emdoullah. || Oui,| je suis guéri,| Dieu merci.","brit, l7emdoullah. || Je suis guéri,| Dieu merci.","iyeh, l7emdoullah, brit. || Oui,| Dieu merci,| je suis guéri.","l7emdoullah, brit. || Dieu merci,| je suis guéri.","iyeh, Safi brit, l7emdoullah. || Oui,| ça y est,| je suis guéri,| Dieu merci."])
u.lecon(5,"Ne le dis pas à ma mère !","parler des habitudes saines et suivre une consigne jusqu’à la guérison.",(16,19),['n9te3-lgarrou d3afit r9i9','si77i t7essen'],"Repère qui parle et à qui : gal ou galt, puis liya, liha ou lina.",'rapporter-consigne-p-4 rapporter-consigne-p-6 rapporter-consigne-p-8',
 ("« Il lui a dit de marcher », en parlant d’un homme, se dit :",["gal lih kaytmechcha","gal liya ytmechcha","gal lih ytmechcha"],2,"gal lih, « il lui a dit », puis la forme courte avec y- : ytmechcha."),'rapporter-consigne',"Faire une visite de contrôle.",True)
u.defs('''
kat5eddem ; كتخدّم ; verbe ; b1-44-5eddem ; kat.كت.p+5eddem.خدّم.r ; elle utilise, elle fait marcher
wa3rin ; واعرين ; adjectif ; - ; wa3r.واعر.r+in.ين.s ; très forts
9eT3na ; قطعنا ; verbe ; - ; 9eT3.قطع.r+na.نا.s ; nous avons supprimé
nneSS ; النصّ ; nom ; - ; n.ال.a+neSS.نصّ.r ; la moitié
l7boub ; الحبوب ; nom ; 7ebba ; l.ال.a+7boub.حبوب.r ; les comprimés
3iniya ; عينيّا ; nom ; a1-09-3in ; 3ini.عينيّ.r+ya.ا.o ; mes yeux
charfa ; شارفة ; adjectif ; - ; charf.شارف.r+a.ة.s ; âgée
3Dami ; عظامي ; nom ; 3dem ; 3Dam.عظام.r+i.ي.o ; mes os
waSla ; واصلة ; adjectif ; - ; waSl.واصل.r+a.ة.s ; qui arrive
3la_l2a9all ; على الأقلّ ; adverbe ; - ; - ; au moins
kat3eyyechek ; كتعيّشك ; verbe ; - ; kat.كت.p+3eyyech.عيّش.r+ek.ك.o ; elle te fait vivre
D3afiti ; ضعافيتي ; verbe ; d3afit ; D3af.ضعاف.r+iti.يتي.s ; tu as maigri
39li ; عقلي ; nom ; - ; 39l.عقل.r+i.ي.o ; mon esprit
ghan9Te3_lgarrou ; غنقطع الڭارّو ; expression ; n9te3-lgarrou ; - ; je vais arrêter de fumer
ghat7essen ; غتحسّن ; verbe ; t7essen ; gha.غ.p+t7essen.تحسّن.r ; ça va s’améliorer
9ariban ; قريبا ; adverbe ; - ; - ; bientôt
nefsi ; نفسي ; adjectif ; - ; - ; psychologique
jama3i ; جماعي ; adjectif ; - ; - ; de groupe
kay7ekk ; كيحكّ ; verbe ; kay7ekkni ; kay.كي.p+7ekk.حكّ.r ; il frotte
kaddir ; كدّير ; verbe ; a1-01-dar ; kad.كدّ.p+dir.ير.r ; tu fais
t7afeD ; تحافظ ; verbe ; - ; t.ت.p+7afeD.حافظ.r ; préserver, avec « tu »
se77tek ; صحّتك ; nom ; a1-09-se77a ; se77t.صحّت.r+ek.ك.o ; ta santé
lmriD ; المريض ; nom ; a1-09-mrid ; l.ال.a+mriD.مريض.r ; le malade
dwayat ; دوايات ; nom ; a1-09-dwa ; dway.دواي.r+at.ات.s ; médicaments
merr ; مرّ ; adjectif ; - ; - ; amer
ndewwez ; ندوّز ; verbe ; a2-18-dewwezt ; n.ن.p+dewwez.دوّز.r ; passer, avec « je »
tneffes ; تنفّس ; verbe ; - ; - ; respire
ghadi_twelli ; غادي تولّي ; verbe ; a2-36-wella ; - ; tu vas devenir
tmchi ; تمشي ; verbe ; a1-05-mcha ; t.ت.p+mchi.مشي.r ; aller, avec « tu »
ma_mriDch ; ما مريضش ; adjectif ; a1-09-mrid ; - ; pas malade
lfermli ; الفرملي ; nom ; a2-23-fermliya ; l.ال.a+fermli.فرملي.r ; l’infirmier
Darni ; ضرّني ; verbe ; a1-09-kayderrni ; Dar.ضرّ.r+ni.ني.o ; ça m’a fait mal
l3choub ; العشوب ; nom ; - ; l.ال.a+3choub.عشوب.r ; les herbes
ghadi_y3awnouk ; غادي يعاونوك ; verbe ; a2-25-3awen ; - ; ils vont t’aider
twe99ef ; توقّف ; verbe ; - ; t.ت.p+we99ef.وقّف.r ; se tenir debout, avec « tu »
neghsel ; نغسل ; verbe ; a1-12-kanghsel ; n.ن.p+eghsel.غسل.r ; laver, avec « je »
ndewwech ; ندوّش ; verbe ; a1-12-kandewwech ; n.ن.p+dewwech.دوّش.r ; me doucher, avec « je »
lfaracha ; الفراشة ; nom ; - ; l.ال.a+farach.فراش.r+a.ة.s ; le papillon
dewwezt ; دوّزت ; verbe ; a2-18-dewwezt ; dewwez.دوّز.r+t.ت.s ; j’ai passé
ma_fih ; ما فيه ; expression ; - ; - ; il n’y a pas dedans
ma_ytchaf ; ما يتشاف ; expression ; a1-02-chaf ; - ; rien à voir
kays7ab_lina ; كيسحاب لينا ; verbe ; - ; - ; nous croyons, à tort
aS3ab ; أصعب ; adjectif ; a2-26-s3ib ; - ; le plus difficile
mekkensa ; مكنسة ; nom ; - ; - ; balai, aspirateur
tti9niya ; التقنية ; nom ; - ; t.ال.a+ti9niya.تقنية.r ; la technique
tn99i ; تنقّي ; verbe ; a2-27-kanne99i ; t.ت.p+n99i.نقّي.r ; nettoyer, avec « tu »
fermaj ; فرماج ; nom ; a1-08-fermaj ; - ; du fromage
vouj ; ڤوج ; nom ; - ; - ; les Vosges
lil2asaf ; للأسف ; adverbe ; - ; - ; malheureusement
''')
ec=u.ec
for r,t in [
(9889,"chnou l2a3raD lli fik? || Quels sont| les symptômes| que| tu as ?"),
(8110,"mriD_b_ssekkar. || Il est diabétique."),
(7144,"katDerrni DDersa. || J’ai mal à| la dent."),
(550,"3endi 2i7sas anna had l7ebbat lli 3Titini wa3rin nit. || J’ai| l’impression| que| ces| comprimés| que| tu m’as donnés|8 sont vraiment |7très forts."),
(6982,"f nefs_lwe9t, 9eT3na nneSS dyal l7boub. ||0,1 En même temps,| nous avons supprimé| la moitié| des| comprimés."),
(11279,"achmen dwa mtabe3 daba? || Quel| traitement| suis-tu| en ce moment ?"),
(6467,"kanDenn katban menfou5a chwiya. || Je pense| qu’elle a l’air|3 un peu |2enflée."),
(11343,"3iniya menfou5in. || Mes yeux| sont gonflés."),
(2853,"ana charfa, w ga3 3Dami kayDerrouni. || Je| suis âgée,| et| tous| mes os| me font mal."),
(9435,"ana waSla fiya l l3Dem. ||0,1,2 Je suis fatiguée| jusqu’à| l’os."),
(11337,"Dehri kay7ekkni. || Mon dos| me démange."),
(9898,"ana kantwejje3 bezzaf. || Je| souffre| beaucoup."),
(3159,"3la_l2a9all, l5oubz Si77i! || Au moins,| le pain| est bon pour la santé !"),
(11923,"rriyaDa kat3eyyechek 7ayat Si77iya. || Le sport| te fait vivre| une vie| saine."),
(11750,"bezzaf dyal nn3as Si77i. || Beaucoup| de| sommeil,| c’est bon pour la santé."),
(12505,"kan7awel nakoul dakchi Si77i. || J’essaie| de manger| des choses| saines."),
(9911,"ana r9i9 bezzaf. || Je| suis|2 trop |1maigre."),
(7687,"D3afiti. || Tu as maigri."),
(11459,"jjism dyali kaygoul ah, walakin 39li la. ||1 Mon |0corps| dit| oui,| mais| ma tête,| non."),
(10362,"ma_ykoun_bas. || Remets-toi bien."),
(11421,"Safi, ghan9Te3_lgarrou. || Ça y est,| je vais arrêter de fumer."),
(67,"ana met2ekked, ghat7essen 9ariban. || Je| suis sûr| que ça va s’améliorer| bientôt."),
(4417,"ghay5eSSna ndirou 3ilaj nefsi jama3i. || Nous devrons| faire|2,3 une thérapie|4 de groupe."),
(11277,"kayn chi farmasyan 9rib men hna? || Y a-t-il| une| pharmacie| près| d’|5 ici ?"),
(8323,"houwa kay7ekk snanou. || Il| se brosse| les dents."),
(11620,"chkoun lli 7sen, SSe77a wella lflous? || Qu’est-ce| qui| est mieux,| la santé| ou| l’argent ?"),
(11948,"kifach kaddir bach t7afeD 3la se77tek? || Comment| fais-tu| pour|3,4 garder|5 la santé ?"),
(11598,"TTbib 3Ta l lmriD chi dwayat. || Le médecin| a donné| au| malade| des| médicaments."),
(8848,"ddwa kan lmada9 dyalou merr. || Le médicament| avait|3 un |2goût| amer."),
(8021,"had ddwa 7lou. || Ce| médicament| est sucré."),
(8003,"ana ba9i mriD. || Je| suis encore| malade."),
(7108,"ghanmchi ghedda ndewwez 3end TTbib. || Je vais aller|1 demain|2 passer une visite| chez| le médecin."),
(8419,"mcha 3end TTbib. || Il est allé| chez| le médecin."),
(3641,"tneffes mezyan, w ghadi_twelli bi5ir. || Respire| bien,| et| tu vas aller| mieux."),
(11332,"5aSS nchreb ddwa. || Il faut| que je boive| le médicament."),
(9745,"kan9tare7 tmchi 3end TTbib. || Je propose| que tu ailles| chez| le médecin."),
(9747,"ana ma_mriDch. || Je| ne suis pas malade."),
(11060,"briti chwiya? || Tu es|1 un peu |0guéri ?"),
(11021,"fin ja SSbiTar? 3afak. || Où| se trouve| l’hôpital,| s’il te plaît ?"),
(11022,"5aSSni nchouf lfermli, 3afak. || Je dois| voir| l’infirmier,| s’il te plaît."),
(11018,"Darni rasi. ||0 J’ai eu mal| à la tête."),
(11015,"ana mriD. || Je| suis malade."),
(1432,"l3choub ghadi_y3awnouk bach tebra w t3awed twe99ef 3la rejlik. || Les herbes| vont t’aider| à| guérir| et|6 à te remettre |5à nouveau| sur| pied."),
(2305,"wach fik l7essasiya dyal chi 7aja? || Est-ce que| tu as| une allergie| à|4,5 quelque chose ?"),
(3038,"kayban_liya 3endi 7essasiya dyal koulchi had liyam. || On dirait que| j’ai| une allergie| à| tout,|5,6 ces jours-ci."),
(2517,"ba9i 5aSSni neghsel snani w ndewwech. ||1 Je dois |0encore| me brosser| les dents| et| me doucher."),
(1790,"mazal 3endi snani kamlin ta9riban, l7emdoullah! ||1 J’ai |0encore|3,4 presque toutes |2mes dents,|5 Dieu merci !" ),
(9114,"ah, 3endi 7tta lgouma dyalek. || Oui,| j’ai| aussi|4 ta |3gomme."),
(8700,"lfaracha 7achara Sghira. || Le papillon| est|2 un petit |1insecte."),
(371,"dewwezt wa7ed_nnhar ma_fih ma_ytchaf. || J’ai passé|1 une journée|2,3 vraiment mauvaise."),
(1926,"lil2asaf, kan 3endi lkoursi lli f lkoulwar. || Malheureusement,|1,2 j’avais| le siège| qui| est du côté| du couloir."),
(12304,"39elti fach kan kays7ab_lina llisi houwa aS3ab 7aja? || Tu te souviens| quand|2,3 nous pensions que| le lycée|5 était| le plus difficile| de tout ?"),
(3673,"t9der tjib liya m3ak chi 7aja men lma7al lli f l9ent? || Peux-tu|2 me |1rapporter|3 avec toi|4,5 quelque chose| de| la boutique| qui| est au| coin ?"),
(3064,"3endi mekkensa kahraba2iya kat5eddem had tti9niya bach tn99i ddar! || J’ai| un aspirateur|1,2 électrique| qui utilise| cette| technique| pour| nettoyer| la maison !"),
(3311,"fermaj mechwi mSnou3 f vouj. || Un fromage| grillé| fait| dans| les Vosges."),
]: ec(r,t)

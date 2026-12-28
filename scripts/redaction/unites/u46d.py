from u46c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:suivre-dossier','vocabulaire',"fin wSel : « où est-il arrivé ? », donc « où en est… ? ».",p="fin wSel ddousi dyali? || 0,1Où en est|3 mon |2dossier ?",c=["Où ai-je mis mon dossier ?","Qui a pris mon dossier ?","Où en est mon dossier ?"],b=2)
E(1,'trou',"Compléter : je vérifie",'nt2ekked','personne',"blati, « attends », puis le verbe avec n- pour « je ».",p="blati nt2ekked. || Attends,| je vérifie.",s=1,d=['t2ekked','kantebbe3'])
E(1,'transformation',"Poser la même question pour la plainte (chchikaya)",'n:suivre-dossier','accord',"chchikaya est féminin : weSlat.",p="fin wSel ddousi dyali? || 0,1Où en est|3 mon |2dossier ?",r=["fin weSlat chchikaya dyali? || 0,1Où en est|3 ma |2plainte ?"])
E(1,'ordre',O,'n:suivre-dossier mer7ala','ordre',"hadi hiya, puis la chose.",p="hadi hiya lmer7ala llewla. || 0,1C’est|3 la première |2étape.",o=[[2,3,1,0]])
E(1,'conjugaison',"Conjuguer « suivre » au présent, avec « je »",'tebbe3/present','personne',"« Je » au présent : kan-, puis tebbe3.",v=('tebbe3','present','1s','affirmatif'),p="kantebbe3 ddousi dyali. || Je suis|2 mon |1dossier.")
E(1,'association',"Relier chaque mot à son sens",'ra9m mektab ladrisa mer7ala nt2ekked','vocabulaire',"mektab : le service d’une administration. Au travail, on dit surtout lbirou.",a=[('ra9m','numéro'),('mektab','bureau, service'),('ladrisa','l’adresse'),('mer7ala','étape'),('nt2ekked','vérifier (avec « je »)')])
E(1,'trou',"Compléter : pas encore",'n:suivre-dossier','negation',"mazal, puis la négation : « pas encore ».",p="ddousi mazal ma_wajedch. || Le dossier|1,2 n’est pas encore prêt.",s=1,d=['Safi','dima'])
E(1,'saisie',W,'n:suivre-dossier','vocabulaire',"fin wSel, puis ddousi dyali.",e="Demande où en est ton dossier.",r=["fin wSel ddousi dyali? || 0,1Où en est|3 mon |2dossier ?","fin wSel ddousi dyali, 3afak? || 0,1Où en est|3 mon |2dossier,| s’il vous plaît ?","3afak, fin wSel ddousi dyali? || S’il vous plaît,|1,2 où en est|4 mon |3dossier ?"])
E(1,'saisie',W,'ra9m','vocabulaire',"chnou houwa, puis ra9m ddousi.",e="Demande quel est le numéro du dossier.",r=["chnou houwa ra9m ddousi? || 0,1Quel est| le numéro| du dossier ?","chnou houwa rra9m d ddousi? || 0,1Quel est| le numéro| du| dossier ?","chnou houwa rra9m dyal ddousi? || 0,1Quel est| le numéro| du| dossier ?","chnou hiya nnemra d ddousi? || 0,1Quel est| le numéro| du| dossier ?","ch7al ra9m ddousi? || Quel est| le numéro| du dossier ?","chnou ra9m ddousi? || Quel est| le numéro| du dossier ?"])
E(1,'replique',Q,'n:suivre-dossier','vocabulaire',"Dire que l’on vérifie, c’est faire patienter poliment.",x="Au guichet, une dame te demande où en est son dossier. Tu ne sais pas encore.",c=[("blati nt2ekked. chnou houwa rra9m? || Attendez,| je vérifie.|2,3 Quel est| le numéro ?",True,"Oui : tu fais patienter et tu demandes le numéro."),("ddousi dyali na9eS. || 1Mon |0dossier| est incomplet.",False,"On parle de son dossier, pas du tien."),("ladrisa tbeddlat. || L’adresse| a changé.",False,"Cela ne répond pas à sa question.")])
E(1,'saisie',R,'n:suivre-dossier','negation',"mazal suffit. Sinon : mazal ma wajedch.",e="On te demande : « wach ddousi wajed? » Réponds que non, pas encore.",r=["la, mazal. || Non,| pas encore.","mazal. || Pas encore.","la, mazal ma_wajedch. || Non,|1,2 il n’est pas encore prêt.","mazal ma_wajedch. || 0,1Il n’est pas encore prêt.","la, ba9i. || Non,| pas encore.","la, ba9i ma_wajedch. || Non,|1,2 il n’est pas encore prêt.","la, ddousi mazal ma_wajedch. || Non,| le dossier|2,3 n’est pas encore prêt."])
u.lecon(1,"Où en est mon dossier ?","demander où en est une démarche.",(0,3),['ra9m nt2ekked tebbe3 mer7ala','mektab ladrisa'],"Repère mazal et weSlat : l’affaire est-elle terminée ?",'suivre-dossier-p-1 suivre-dossier-p-5 suivre-dossier-p-12',
 ("« Où en est ma plainte ? » se dit :",["fin wSel chchikaya dyali?","fin weSlat chchikaya dyali?","fin kayna chchikaya dyali?"],1,"chchikaya est féminin : weSlat."),'suivre-dossier',"Demander des nouvelles de ton dossier.")
# 2
E(2,'qcm',C,'ttelgha','vocabulaire',"Le t- devant : la réunion n’annule rien, elle est annulée.",p="ljtima3 ttelgha. || La réunion| a été annulée.",c=["Le directeur annule tout.","La réunion a été annulée.","La réunion a commencé."],b=1)
E(2,'trou',"Compléter : ont été volés",'tsre9','accord',"lwra9 est un pluriel : tser9ou.",p="lwra9 dyali tser9ou. || 1Mes |0papiers| ont été volés.",s=2,d=['tsre9','tser9at'])
E(2,'transformation',"Dire la même chose du vol en avion (rri7la, un mot féminin)",'n:passif','accord',"rri7la est féminin : ttelghat.",p="ssfer ttelgha. || Le voyage| a été annulé.",r=["rri7la ttelghat. || Le vol| a été annulé.","ttelghat rri7la. || 0,1Le vol a été annulé."])
E(2,'ordre',O,'foutoukoupi','ordre',"La demande polie d’abord, puis le verbe et liya.",p="3afak, dir liya foutoukoupi. || S’il vous plaît,|1 faites|2-moi| une photocopie.",o=[])
E(2,'trou',"Compléter : en désordre",'m5erbe9','accord',"lwra9 est un pluriel : m5erb9in.",p="lwra9 hna m5erb9in chwiya. || Les papiers,| ici,| sont |3un peu |2en désordre.",s=2,d=['m5erbe9','wajda'])
E(2,'association',"Relier chaque mot à son sens",'ntbe3 foutoukoupi sejjel tsre9 ttelgha','vocabulaire',"sejjel : noter, enregistrer. nTbe3 : sortir une feuille de l’imprimante.",a=[('ntbe3','imprimer (avec « je »)'),('foutoukoupi','photocopie'),('sejjel','note, enregistre'),('tsre9','il a été volé'),('ttelgha','il a été annulé')])
E(2,'trou',"Compléter : note",'sejjel','vocabulaire',"À un homme : sejjel. À une femme : sejjli.",p="sejjel ra9m ddousi. || Note| le numéro| du dossier.",s=0,d=['tebbe3','Tbe3'])
E(2,'saisie',W,'ntbe3','vocabulaire',"bghit, puis nTbe3 avec n- pour « je ».",e="Dis que tu voudrais imprimer cette feuille. (cette feuille : had lwer9a)",r=["bghit nTbe3 had lwer9a. || Je voudrais| imprimer| cette| feuille.","bghit nTbe3 had lwer9a, 3afak. || Je voudrais| imprimer| cette| feuille,| s’il vous plaît.","3afak, bghit nTbe3 had lwer9a. || S’il vous plaît,| je voudrais| imprimer| cette| feuille.","bghit nimprimi had lwer9a. || Je voudrais| imprimer| cette| feuille."])
E(2,'saisie',W,'n:passif tsre9','accord',"lwra9 dyali, puis tser9ou. Ou bien : ser9ou liya lwra9.",e="Au commissariat, dis qu’on t’a volé tes papiers.",r=["tser9ou liya lwra9. || 1On m’|0a volé |2les papiers.","lwra9 dyali tser9ou. || 1Mes |0papiers| ont été volés.","ser9ou liya lwra9 dyali. || 0Ils |1m’|0ont volé |3mes |2papiers.","chefrou liya lwra9 dyali. || 0Ils |1m’|0ont volé |3mes |2papiers.","tchefrou liya lwra9. || 1On m’|0a volé |2les papiers.","lwra9 dyali tchefrou. || 1Mes |0papiers| ont été volés.","ser9ou liya lwra9. || 0Ils |1m’|0ont volé |2les papiers.","chefrou liya lwra9. || 0Ils |1m’|0ont volé |2les papiers.","tser9ou liya lwra9 dyali. || 1On m’|0a volé |3mes |2papiers."])
E(2,'replique',Q,'n:suivre-dossier foutoukoupi','vocabulaire',"L’employé attend une copie : propose d’en faire une.",x="L’employé te dit : « ba9i 5aSSek nous5a d lakart. »",c=[("lakart dyali tba3at. || 1Ma |0carte| a été vendue.",False,"Personne ne vend sa carte d’identité !"),("ljtima3 ttelgha. || La réunion| a été annulée.",False,"On ne parle pas d’une réunion."),("wa5a. fin n9der ndir foutoukoupi? || D’accord.| Où| puis-je| faire| une photocopie ?",True,"Oui : tu acceptes et tu cherches une solution.")])
E(2,'saisie',R,'ttelgha','vocabulaire',"la, puis ttelgha.",e="On te demande : « wach kayn ljtima3 lyoum? » Réponds que non, elle a été annulée.",r=["la, ttelgha. || Non,| elle a été annulée.","la, ljtima3 ttelgha. || Non,| la réunion| a été annulée.","ttelgha. || Elle a été annulée.","la, ttelgha ljtima3. || Non,|1,2 la réunion a été annulée."])
u.lecon(2,"Il manque une copie","dire ce qui a été perdu, volé ou annulé.",(4,8),['ttelgha tsre9 sejjel','foutoukoupi ntbe3 m5erbe9'],"Repère le t- : être volé, être annulé.",'passif-p-1 passif-p-6 passif-p-7',
 ("« La réunion a été annulée » se dit :",["ljtima3 ttelgha","ljtima3 lgha","ljtima3 kan lgha"],0,"Un simple t- devant le verbe : ttelgha."),'passif',"Raconter ce qui est arrivé à tes papiers.")
# 3
E(3,'qcm',C,'m3ayach','vocabulaire',"m3ayach demande une heure précise.",p="m3ayach kat7ell lidara? || À quelle heure| ouvre| l’administration ?",c=["À quelle heure ouvre l’administration ?","Avec qui vas-tu à l’administration ?","Où est l’administration ?"],b=0)
E(3,'trou',"Compléter : quand",'fou9ach','vocabulaire',"fou9ach, ou imta : « quand ».",p="fou9ach ghadi_ykoun wajed ddousi? || 0Quand |3le dossier |1sera-t-il |2prêt ?",s=0,d=['fin','ch7al'])
E(3,'transformation',"Poser la même question pour la fermeture",'n:horaires-delais m3ayach','vocabulaire',"7ell : ouvrir. sedd : fermer. katsedd, « elle ferme ».",p="m3ayach kat7ell lidara? || À quelle heure| ouvre| l’administration ?",r=["m3ayach katsedd lidara? || À quelle heure| ferme| l’administration ?","m3a_ch7al katsedd lidara? || À quelle heure| ferme| l’administration ?","imta katsedd lidara? || Quand| ferme| l’administration ?","fou9ach katsedd lidara? || Quand| ferme| l’administration ?","m3ayach lidara katsedd? || À quelle heure|1,2 l’administration ferme-t-elle ?"])
E(3,'ordre',O,'n:horaires-delais','ordre',"ch7al d lwe9t, puis w nta, puis le verbe.",p="ch7al d lwe9t w nta kattsenna? || 0Depuis combien |1de |2temps|3,4,5 attends-tu ?",o=[])
E(3,'trou',"Compléter : m’inscrire",'ntsejjel','personne',"n- pour « je », puis tsejjel.",p="bghit ntsejjel f lmedrasa. || Je voudrais| m’inscrire| à| l’école.",s=1,d=['sejjel','ntebbe3'])
E(3,'association',"Relier chaque mot à son sens",'te25ir me7kama hijra ntsejjel fou9ach','vocabulaire',"te25ir : le retard d’un dossier ou d’un avion. Une personne en retard est m3eTTel, au féminin m3eTTla.",a=[('te25ir','retard'),('me7kama','tribunal'),('hijra','immigration'),('ntsejjel','m’inscrire'),('fou9ach','quand')])
E(3,'conjugaison',"Conjuguer « suivre » au passé, avec « elle »",'tebbe3/passe','accord',"« Elle » au passé : -at.",v=('tebbe3','passe','3sf','affirmatif'),p="nadia tebb3at ddousi dyalha. || Nadia| a suivi|3 son |2dossier.")
E(3,'saisie',W,'m3ayach','vocabulaire',"m3ayach, puis le verbe avec kat-…-ou.",e="Demande à l’employé à quelle heure ils ferment. (vous fermez : katseddou)",r=["m3ayach katseddou? || À quelle heure| fermez-vous ?","m3ayach katseddou, 3afak? || À quelle heure| fermez-vous,| s’il vous plaît ?","3afak, m3ayach katseddou? || S’il vous plaît,| à quelle heure| fermez-vous ?","m3a_ch7al katseddou? || À quelle heure| fermez-vous ?","fou9ach katseddou? || Quand| fermez-vous ?","imta katseddou? || Quand| fermez-vous ?","m3ayach katsedd? || À quelle heure| fermes-tu ?"])
E(3,'saisie',W,'ntsejjel','personne',"bghit ntsejjel, puis f.",e="Dis que tu voudrais t’inscrire à l’école.",r=["bghit ntsejjel f lmedrasa. || Je voudrais| m’inscrire| à| l’école.","bghit ntsejjel f had lmedrasa. || Je voudrais| m’inscrire| à| cette| école.","ana bghit ntsejjel f lmedrasa. || Moi,| je voudrais| m’inscrire| à| l’école."])
E(3,'replique',Q,'n:horaires-delais te25ir','vocabulaire',"Demander un délai, c’est rester calme et obtenir une date.",x="L’employé te dit : « smou7at, kayn te25ir f ddousi dyalek. »",c=[("kanseddou m3a rreb3a. || Nous fermons| à| quatre heures.",False,"C’est à lui de dire quand le bureau ferme."),("wa5a. fou9ach ghadi_ykoun wajed? || D’accord.| Quand| sera-t-il| prêt ?",True,"Oui : tu demandes une date."),("bghit ntsejjel f lmedrasa. || Je voudrais| m’inscrire| à| l’école.",False,"Ce n’est pas la question.")])
E(3,'saisie',R,'n:horaires-delais','vocabulaire',"L’heure se donne avec m3a : m3a ttes3oud.",e="On te demande : « m3ayach kat7ell lidara? » Réponds : « À neuf heures. »",r=["m3a ttes3oud. || À| neuf heures.","kat7ell m3a ttes3oud. || Elle ouvre| à| neuf heures.","lidara kat7ell m3a ttes3oud. || L’administration| ouvre| à| neuf heures."])
u.lecon(3,"Avant midi !","demander une heure et un délai.",(9,12),['m3ayach fou9ach te25ir','me7kama hijra ntsejjel'],"Repère le mot de la question : une heure, un jour ou une durée ?",'horaires-delais-p-1 horaires-delais-p-2 horaires-delais-p-3',
 ("« Combien de temps faut-il ? » se dit :",["m3ayach 5aSS d lwe9t?","fou9ach lwe9t?","ch7al 5aSS d lwe9t?"],2,"Une durée se demande avec ch7al."),'horaires-delais',"Appeler un service pour connaître ses horaires.")
# 4
E(4,'qcm',C,'n:passif kayttsta3mel','vocabulaire',"kayttsta3mel : « il est utilisé », donc « il s’utilise ».",p="kifach kayttsta3mel had ssit? || Comment| s’utilise| ce| site ?",c=["Comment s’appelle ce site ?","Comment s’utilise ce site ?","Pourquoi utilises-tu ce site ?"],b=1)
E(4,'trou',"Compléter : s’appelle (une chose)",'kaytsemma','vocabulaire',"kaytsemma : « il s’appelle », pour une chose ou un lieu.",p="kifach kaytsemma had lmektab? || Comment| s’appelle| ce| bureau ?",s=1,d=['kaytebbe3','kayttsta3mel'])
E(4,'transformation',"Dire la même chose de Nadia",'t9bel/passe','accord',"« Elle » au passé : t9eblat.",p="adam t9bel f l5edma. || Adam| a été accepté|2 au |3travail.",r=["nadia t9eblat f l5edma. || Nadia| a été acceptée|2 au |3travail.","t9eblat nadia f l5edma. || 0,1Nadia a été acceptée|2 au |3travail.","t9eblat f l5edma. || Elle a été acceptée|1 au |2travail."])
E(4,'ordre',O,'n:passif yt7ell','ordre',"Le sujet, puis 5aSSou, puis le verbe.",p="had lmouchkil 5aSSou yt7ell. || Ce| problème| doit| être réglé.",o=[[2,3,0,1]])
E(4,'conjugaison',"Conjuguer « être accepté » au passé, avec « je »",'t9bel/passe','personne',"« Je » au passé : t9belt.",v=('t9bel','passe','1s','affirmatif'),p="t9belt f had chcharika. || J’ai été accepté| dans| cette| entreprise.")
E(4,'association',"Relier chaque mot à son sens",'sit rabit ma3louma yt7ell kaytsemma','vocabulaire',"rabiT : ce sur quoi on clique. sit : le site entier.",a=[('sit','site internet'),('rabit','lien (internet)'),('ma3louma','information, renseignement'),('yt7ell','être réglé, être ouvert'),('kaytsemma','il s’appelle (une chose, un lieu)')])
E(4,'trou',"Compléter : le lien",'rabit','vocabulaire',"rrabiT : le lien à ouvrir sur le téléphone.",p="SifeT liya rrabiT. || 0,1Envoie-moi| le lien.",s=2,d=['lmer7ala','lmektab'])
E(4,'saisie',W,'n:passif kayttsta3mel','vocabulaire',"kifach, puis kayttsta3mel.",e="Demande comment s’utilise ce site. (ce site : had ssit)",r=["kifach kayttsta3mel had ssit? || Comment| s’utilise| ce| site ?","kifach had ssit kayttsta3mel? || Comment| ce| site| s’utilise-t-il ?","kifach kansta3mel had ssit? || Comment| j’utilise| ce| site ?","kifach nsta3mel had ssit? || Comment| utiliser| ce| site ?"])
E(4,'saisie',W,'ma3louma','vocabulaire',"wa7ed, puis le mot avec l’article : wa7ed lma3louma.",e="À l’accueil, dis poliment que tu voudrais un renseignement.",r=["bghit wa7ed lma3louma, 3afak. || Je voudrais|1,2 un renseignement,| s’il vous plaît.","3afak, bghit wa7ed lma3louma. || S’il vous plaît,| je voudrais|2,3 un renseignement.","bghit chi ma3louma, 3afak. || Je voudrais|1,2 un renseignement,| s’il vous plaît.","3afak, bghit chi ma3louma. || S’il vous plaît,| je voudrais|2,3 un renseignement.","bghit ma3louma, 3afak. || Je voudrais| un renseignement,| s’il vous plaît.","smou7at, bghit wa7ed lma3louma. || Excusez-moi,| je voudrais|2,3 un renseignement."])
E(4,'replique',Q,'sit rabit','vocabulaire',"Pour aider quelqu’un, propose quelque chose de concret.",x="Une amie te dit : « ma 3reftch kifach ntsejjel f ssit. »",c=[("ma_t9elle9ch, ghadi nSifeT lik rrabiT. || Ne t’inquiète pas,|1 je vais|3 t’|2envoyer| le lien.",True,"Oui : tu la rassures et tu l’aides."),("ssit tba3. || Le site| a été vendu.",False,"Cela ne l’aide pas."),("ladrisa tbeddlat. || L’adresse| a changé.",False,"Elle parle du site, pas d’une adresse.")])
E(4,'saisie',R,'t9bel/passe','personne',"iyeh, puis t9belt.",e="On te demande : « wach t9belti f jjami3a? » Réponds que oui, tu as été accepté.",r=["iyeh, t9belt. || Oui,| j’ai été accepté.","iyeh, t9belt f jjami3a. || Oui,| j’ai été accepté| à| l’université.","iyeh, t9belt l7emdoullah. || Oui,| j’ai été accepté,| Dieu merci.","iyeh, l7emdoullah, t9belt. || Oui,| Dieu merci,| j’ai été accepté.","ah, t9belt. || Oui,| j’ai été accepté.","l7emdoullah, t9belt. || Dieu merci,| j’ai été accepté.","t9belt. || J’ai été accepté."])
u.lecon(4,"Comment ça s’utilise ?","demander comment une chose marche ou s’appelle.",(13,15),['sit rabit ma3louma','kayttsta3mel kaytsemma yt7ell t9bel'],"Repère le t- dans chaque verbe : être accepté, être réglé, s’utiliser.",'passif-p-2 passif-p-3 passif-p-5',
 ("« Ma demande a été acceptée » se dit :",["Talabi 9bel","Talabi kan 9bel","Talabi t9bel"],2,"9bel : « il a accepté ». t9bel : « il a été accepté »."),'passif',"Demander de l’aide pour un site internet.")
# 5
E(5,'qcm',C,'sir-w-aji','vocabulaire',"sir w aji : « va et viens ».",p="men_lbare7 w ana ghir sir_w_aji. || Depuis hier,|1,2,3 je ne fais que| des allers-retours.",c=["Hier, je suis parti sans revenir.","Reviens me voir demain.","Depuis hier, je ne fais que des allers-retours."],b=2)
E(5,'trou',"Compléter : refusée",'merfoud','accord',"lwer9a est féminin : merfouDa.",p="had lwer9a merfouDa. || Cette| feuille| est refusée.",s=2,d=['merfouD','me9boul'])
E(5,'transformation',"Dire le contraire",'me9boul merfoud','vocabulaire',"me9boul, accepté ; merfouD, refusé.",p="Talabi merfouD. || Ma demande| est refusée.",r=["Talabi me9boul. || Ma demande| est acceptée.","Talabi t9bel. || Ma demande| a été acceptée.","Talabi machi merfouD. || Ma demande| n’est pas| refusée."])
E(5,'ordre',O,'n:suivre-dossier','ordre',"ba9i 5aSSek, la chose, puis d et le nom.",p="ba9i_5aSSek nous5a d had lwer9a. || Il te faut encore| une copie| de| cette| feuille.",o=[])
E(5,'trou',"Compléter : compliqué",'m3e99ed','vocabulaire',"m3e99ed est le contraire de sahel.",p="had ddousi m3e99ed bezzaf. || Ce| dossier| est |3très |2compliqué.",s=2,d=['me9boul','sahel'])
E(5,'association',"Relier chaque mot à son sens",'m3e99ed kantchekka merfoud dawla rechwa','vocabulaire',"dawla : l’État. L’administration, c’est lidara.",a=[('m3e99ed','compliqué'),('kantchekka','je me plains'),('merfoud','refusé'),('dawla','État, pays'),('rechwa','pot-de-vin')])
E(5,'conjugaison',"Conjuguer « être accepté » au futur, avec « il »",'t9bel/futur','personne',"« Il » au futur : ghadi yt9bel.",v=('t9bel','futur','3sm','affirmatif'),p="nchallah ddousi ghadi_yt9bel. || Si Dieu veut,| le dossier| sera accepté.")
E(5,'saisie',W,'kantchekka','personne',"bghit ntchekka, puis 3end.",e="Dis que tu voudrais te plaindre auprès du directeur.",r=["bghit ntchekka 3end lmoudir. || Je voudrais| me plaindre| auprès du| directeur.","bghit ntchekka l lmoudir. || Je voudrais| me plaindre| au| directeur.","ana bghit ntchekka 3end lmoudir. || Moi,| je voudrais| me plaindre| auprès du| directeur."])
E(5,'saisie',W,'n:suivre-dossier','accord',"fin weSlat : la demande de papier est féminine, lwer9a.",e="Demande où en est ton papier. (le papier : lwer9a)",r=["fin weSlat lwer9a dyali? || 0,1Où en est|3 mon |2papier ?","3afak, fin weSlat lwer9a dyali? || S’il vous plaît,|1,2 où en est|4 mon |3papier ?","fin weSlat lwer9a dyali, 3afak? || 0,1Où en est|3 mon |2papier,| s’il vous plaît ?"])
E(5,'replique',Q,'m3e99ed n:horaires-delais','vocabulaire',"Se plaindre calmement, puis demander ce qui reste à faire.",x="C’est ta troisième visite. L’employé te dit : « rje3 ghedda. »",c=[("rrechwa mamnou3a. || Les pots-de-vin| sont interdits.",False,"Il ne t’a rien demandé : ce serait une accusation."),("hadchi m3e99ed! chnou ba9i na9eS f ddousi? || C’est| compliqué !| Qu’est-ce qui|4 manque |3encore|5 dans| le dossier ?" ,True,"Oui : tu dis ta fatigue et tu demandes une réponse claire."),("t9belt f l5edma! || J’ai été accepté|1 au |2travail !",False,"Cela n’a pas de rapport.")])
E(5,'saisie',R,'n:suivre-dossier','vocabulaire',"Safi, koulchi wajed. Ou simplement : la, walou.",e="On te demande : « wach ba9i 5aSS chi 7aja f ddousi? » Réponds que non, tout est prêt.",r=["la, walou. || Non,| rien.","la, walou, koulchi wajed. || Non,| rien,| tout| est prêt.","la, koulchi wajed. || Non,| tout| est prêt.","la, Safi, koulchi wajed. || Non,| c’est bon,| tout| est prêt.","koulchi wajed. || Tout| est prêt.","Safi, koulchi wajed. || C’est bon,| tout| est prêt."])
u.lecon(5,"La copie de la copie","dire qu’une démarche est compliquée et obtenir une réponse.",(16,19),['me9boul merfoud m3e99ed','kantchekka sir-w-aji dawla rechwa'],"Repère ce qui est prêt et ce qui manque.",'suivre-dossier-p-2 suivre-dossier-p-3 suivre-dossier-p-4',
 ("« Il te faut encore une copie » se dit :",["mazal ma 5aSSek nous5a","ba9i 5aSSek nous5a","ba9i 3endek nous5a"],1,"ba9i 5aSSek, puis la chose qui manque."),'suivre-dossier',"Faire avancer un dossier bloqué.",True)
u.defs('''
chnahiya ; شناهي ; interrogatif ; a1-01-chnou ; - ; quelle est, au féminin
nSouni ; نصوني ; verbe ; - ; n.ن.p+Souni.صوني.r ; appeler (au téléphone), avec « je »
3lihoum ; عليهم ; preposition ; - ; 3li.علي.P+houm.هم.o ; sur eux, eux
drouk ; دروك ; adverbe ; - ; - ; tout de suite
ma_9belch ; ما قبلش ; verbe ; t9bel ; - ; il n’a pas accepté
l5rouj ; الخروج ; nom ; - ; l.ال.a+5rouj.خروج.r ; la sortie, le départ
l2isti9bal ; الاستقبال ; nom ; - ; l.ال.a+2isti9bal.استقبال.r ; l’accueil
kansejjel ; كنسجّل ; verbe ; sejjel ; kan.كن.p+sejjel.سجّل.r ; je note, j’enregistre
l2afkar ; الأفكار ; nom ; - ; l.ال.a+2afkar.أفكار.r ; les idées
moudekkira ; مذكّرة ; nom ; - ; - ; carnet
l5er ; الاخر ; nom ; - ; - ; la fin
ytsejjel ; يتسجّل ; verbe ; ntsejjel ; y.ي.p+tsejjel.تسجّل.r ; s’inscrire, avec « il »
lasal ; لاصال ; nom ; - ; - ; la salle de sport
2ourouppa ; أوروپا ; nom ; - ; - ; l’Europe
2ina ; إينا ; interrogatif ; a1-15-ina ; - ; quel, quelle
katSaweb ; كتصاوب ; verbe ; - ; kat.كت.p+Saweb.صاوب.r ; elle fabrique, elle fait
tta7addi ; التحدّي ; nom ; - ; t.ال.a+ta7addi.تحدّي.r ; le défi
zzerba ; الزربة ; nom ; b1-40-zreb ; z.ال.a+zerba.زربة.r ; la hâte
mtebbe3 ; متبّع ; adjectif ; tebbe3 ; m.م.p+tebbe3.تبّع.r ; qui suit
l2adab ; الأدب ; nom ; - ; - ; la littérature, les études de lettres
l2amer ; الأمر ; nom ; - ; - ; l’affaire
''')
ec=u.ec
for r,t in [
(11280,"tweDDrou liya lwra9. || 1J’|0ai perdu |2les papiers."),
(360,"ljtima3 ttelgha. || La réunion| a été annulée."),
(9917,"rri7la ttelghat. || Le vol| a été annulé."),
(11281,"tser9ou liya lwra9. || 1On m’|0a volé |2les papiers."),
(7885,"lmer7ala llewla. || 1La première |0étape."),
(7829,"tebbe3 had lmara7il. || Suis| ces| étapes."),
(9842,"mnin tkemmel ga3 lmara7il. || Quand| tu auras fini| toutes| les étapes."),
(1179,"3afak ddini l had ladrisa. || S’il vous plaît,| emmenez-moi| à| cette| adresse."),
(1333,"chnahiya ladrisa? || Quelle est| l’adresse ?"),
(5152,"ghadi nSouni 3lihoum drouk, achnahouwa rra9m? || 0Je vais |2les |1appeler |3tout de suite,| quel est| le numéro ?"),
(11206,"wach 3endek ra9m tilifoun? || Est-ce que| tu as| un numéro| de téléphone ?"),
(8089,"mchit l lme7kama. || Je suis allé| au| tribunal."),
(9460,"ma_9belch b rrechwa. || Il n’a pas accepté|1,2 le pot-de-vin."),
(4103,"3afak sejjel l5rouj dyalek f l2isti9bal mnin t5rej. || S’il vous plaît,| enregistrez|3 votre |2départ| à| l’accueil| quand| vous partez."),
(9078,"kansejjel ga3 l2afkar dyali f moudekkira. || Je note| toutes|3 mes |2idées| dans| un carnet."),
(3018,"wach 5da lwe9t f l5er bach ytsejjel f lasal? || Est-ce qu’|il a pris| le temps,| à| la fin,| de| s’inscrire| à| la salle de sport ?"),
(8124,"mektab lhijra. || Le bureau| de l’immigration."),
(9976,"blati nt2ekked. || Attends,| je vérifie."),
(4967,"SifeT liya rrabiT. || 0,1Envoie-moi| le lien."),
(9192,"2ourouppa machi dawla. || L’Europe| n’est pas| un pays."),
(7094,"2ina dawla kat3ejbek? || Quel| pays| te plaît ?"),
(1021,"te25ir, achnou hadchi tani? || Un retard,| qu’est-ce que| c’est que ça| encore ?"),
(11546,"ma_3endi 7tta ma3louma 3la hadchi. || Je n’ai| aucune| information| sur| ça."),
(12390,"chnou a7sen sit 3endek? || Quel est| le meilleur| site| pour toi ?"),
(12112,"katSaweb wa7ed ssit jdid. || Elle fait|1 un |3nouveau |2site."),
(4733,"w ma_5aSSekch ttchekka! || Et| tu ne dois pas| te plaindre !"),
(2836,"wach hadchi me9boul? || Est-ce que| ça| est acceptable ?"),
(9565,"tta7addi me9boul. || Le défi| est accepté."),
(4146,"hadchi 5aSSou yt7ell b zzerba. || Ça| doit| être réglé| en| vitesse."),
(3983,"wach kat3ref bach kaytsemma? || Est-ce que| tu sais| comment| ça s’appelle ?"),
(7932,"kifach kayttsta3mel? || Comment| ça s’utilise ?"),
(11681,"lwra9 kanou m5erb9in f wa7ed lkerTouna kbira. || Les papiers| étaient| mélangés| dans|4,5 un |6grand |5carton."),
(8802,"fou9ach saliti l5edma? || Quand| as-tu fini| le travail ?"),
(7411,"m3ayach kat7ell? || À quelle heure| ouvres-tu ?"),
(7412,"m3ayach katsedd? || À quelle heure| fermes-tu ?"),
(9872,"wach mtebbe3 m3aya? || Est-ce que| tu suis| avec moi ?"),
(6651,"hadi sa3tayn w ana kantsennak. || 0Cela fait |1deux heures|2,3 que| je t’attends."),
(9925,"ch7al dyal lwe9t w nta kattsenna? || 0Depuis combien |1de |2temps|3,4,5 attends-tu ?"),
(295,"ma_3endich wer9a 9dima d lmti7an. || Je n’ai pas| d’|2ancienne |1feuille| de| l’examen."),
(4109,"l2amer m3e99ed 3endi, rah dert ghir l2adab 7tta l daba, Safi. || L’affaire| est compliquée| pour moi,|3,4 je n’ai fait| que| des lettres| jusqu’|à| maintenant,| c’est tout."),
(8634,"mazal ma_wajedch. || 0,1Il n’est pas encore prêt."),
(7082,"imta ghatsali l5edma? || Quand| finiras-tu| le travail ?"),
(7473,"tsenna nchouf. || Attends,| je regarde."),
]: ec(r,t)

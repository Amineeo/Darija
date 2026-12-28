from u41c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:conseiller 7sen-lik','vocabulaire',"7sen lik + verbe court donne un conseil, sans obliger.",p="7sen_lik thDer m3ah. || Tu ferais mieux de| parler| avec lui.",c=["Tu parles mieux que lui.","Tu ferais mieux de parler avec lui.","Il vaut mieux que toi."],b=1)
E(1,'trou',"Compléter : dormir",'n:conseiller','temps',"Après 7sen lik : la forme courte, tn3es.",p="7sen_lik tn3es bekri. || Tu ferais mieux de| dormir| tôt.",s=1,d=['katn3es','n3esti'])
E(1,'transformation',"Mettre le conseil au négatif",'n:conseiller','negation',"La négation entoure le second verbe : ma tmchich.",p="7sen_lik tmchi daba. || Tu ferais mieux d’|y aller| maintenant.",r=["7sen_lik ma_tmchich daba. || Tu ferais mieux de| ne pas y aller| maintenant.","daba 7sen_lik ma_tmchich. || Maintenant,| tu ferais mieux de| ne pas y aller."])
E(1,'ordre',O,'n:conseiller','ordre',"D’abord ma 5aSSekch, puis le verbe court.",p="ma_5aSSekch tfekker bezzaf f l5edma. || Tu ne dois pas|2 trop |1penser|3 au| travail.",o=[[0,1,3,4,2]])
E(1,'trou',"Salma parle. Compléter : je suis inquiète",'mchtoun','accord',"C’est une femme qui parle : mchTouna.",p="ana mchTouna 3la 5ti. || Moi,| je suis inquiète| pour| ma sœur.",s=1,d=['mchToun','7ayer'])
E(1,'association',"Relier chaque mot à son sens",'7sen-lik mchtoun 7ayer mes2ala sari7','vocabulaire',"mchToun : l’esprit est occupé ; 7ayer : on ne sait pas quoi choisir.",a=[('7sen-lik','tu ferais mieux de'),('mchtoun','préoccupé'),('7ayer','perplexe'),('mes2ala','affaire, question'),('sari7','franc')])
E(1,'trou',"Compléter : je te conseille d’aller",'kannse7','personne',"« Je te conseille » : kannSe7ek, avec -ek pour « te ».",p="kannSe7ek tmchi 3end TTbib. || Je te conseille d’|aller| chez| le médecin.",s=0,d=['kannSe7','kaynSe7ni'])
E(1,'saisie',W,'n:conseiller 7sen-lik','temps',"7sen lik, puis terta7. 5aSSek marche aussi, en plus direct.",e="Un ami est fatigué. Dis-lui qu’il ferait mieux de se reposer.",r=["7sen_lik terta7. || Tu ferais mieux de| te reposer.","7sen_lik terta7 chwiya. || Tu ferais mieux de| te reposer| un peu.","a7sen_lik terta7. || Tu ferais mieux de| te reposer.","a7sen_lik terta7 chwiya. || Tu ferais mieux de| te reposer| un peu.","kannSe7ek terta7. || Je te conseille de| te reposer.","5aSSek terta7. || Tu dois| te reposer.","5aSSek terta7 chwiya. || Tu dois| te reposer| un peu."])
E(1,'saisie',W,'n:conseiller sari7','accord',"koun, puis Sari7, puis m3ah.",e="Dis à un ami : « Sois franc avec lui. »",r=["koun Sari7 m3ah. || Sois| franc| avec lui.","5aSSek tkoun Sari7 m3ah. || Tu dois| être| franc| avec lui.","7sen_lik tkoun Sari7 m3ah. || Tu ferais mieux d’|être| franc| avec lui."])
E(1,'replique',Q,'n:conseiller','vocabulaire',"On conseille sur ce qui pose problème.",x="Ton ami te dit : « ma n9derch nn3es. » Il boit cinq cafés par jour.",c=[("7sen_lik tchreb l9ahwa f llil. || Tu ferais mieux de| boire| du café|3,4 le soir.",False,"Le café l’empêche de dormir."),("7awel ma_tchrebch l9ahwa f llil. || Essaie de| ne pas boire| de café|3,4 le soir.",True,"Oui : 7awel, « essaie », adoucit le conseil."),("3endek zzher! || Tu as| de la chance !",False,"Il ne dort plus : ce n’est pas une chance.")])
E(1,'saisie',R,'n:conseiller','temps',"7sen lik, 5aSSek ou kannSe7ek, puis tmchi.",e="On te demande : « rasi kayDerrni, chnou ndir? » Conseille d’aller chez le médecin. (chez le médecin : 3end TTbib)",r=["7sen_lik tmchi 3end TTbib. || Tu ferais mieux d’|aller| chez| le médecin.","a7sen_lik tmchi 3end TTbib. || Tu ferais mieux d’|aller| chez| le médecin.","5aSSek tmchi 3end TTbib. || Tu dois| aller| chez| le médecin.","kannSe7ek tmchi 3end TTbib. || Je te conseille d’|aller| chez| le médecin.","sir 3end TTbib. || Va| chez| le médecin.","kannSe7ek bach tmchi 3end TTbib. || Je te conseille| d’|aller| chez| le médecin."])
u.lecon(1,"Tu ferais mieux de…","donner un conseil à un ami.",(0,4),['7sen-lik kannse7 mchtoun','7ayer mes2ala sari7'],"Regarde la forme du verbe après 7sen lik, 5aSSek et kannSe7ek.",'conseiller-p-1 conseiller-p-2 conseiller-p-4',
 ("Comment dit-on « tu ferais mieux de dormir » ?",["7sen lik katn3es","7sen lik tn3es","7sen lik n3esti"],1,"Après 7sen lik, le verbe prend la forme courte : tn3es."),'conseiller',"Donner un conseil à un ami qui travaille trop.")
# 2
E(2,'qcm',C,'n:rassurer ma-kayn-lach','vocabulaire',"ma kayn lach + verbe court : « il n’y a pas de raison de ».",p="ma_kayn_lach t5af. || Il n’y a pas de raison d’|avoir peur.",c=["Il n’y a pas de raison d’avoir peur.","Il n’y a personne, j’ai peur.","Pourquoi n’as-tu pas peur ?"],b=0)
E(2,'trou',"Compléter, à une femme : ne t’inquiète pas",'n:rassurer ma-t9elle9ch','accord',"À une femme, on ajoute -i : ma t9ell9ich.",p="ma_t9ell9ich a salma, koulchi mezyan. || Ne t’inquiète pas,|-|2 Salma,| tout| va bien.",s=0,d=['ma_t9elle9ch','ma_t5afouch'])
E(2,'transformation',"Adam parle à Karim. Dire la même chose à Salma",'n:rassurer thedden','accord',"À une femme : theddni, ma t5afich.",p="thedden, ma_t5afch. || Calme-toi,| n’aie pas peur.",r=["theddni, ma_t5afich. || Calme-toi,| n’aie pas peur.","ma_t5afich, theddni. || N’aie pas peur,| calme-toi."])
E(2,'ordre',O,'n:rassurer houwa-hadak','ordre',"koulchi, puis le futur, puis houwa hadak.",p="koulchi ghadi_ykoun houwa_hadak. || Tout| sera| parfait.",o=[])
E(2,'trou',"Compléter : raconte-moi",'7ka','radical',"À l’ordre : 7ki. 7ka veut dire « il a raconté ».",p="7ki{raconte} liya chnou w9e3. || 0,1Raconte-moi|2 ce qui| s’est passé.",s=0,d=['7ka','kan7ki'])
E(2,'association',"Relier chaque mot à son sens",'koun-hani ma-thezzch-lhemm thedden houwa-hadak ma-kayn-lach','vocabulaire',"ma thezzch lhemm : mot à mot, « ne porte pas le souci ».",a=[('koun-hani','sois tranquille'),('ma-thezzch-lhemm','ne te fais pas de souci'),('thedden','calme-toi'),('houwa-hadak','parfait, comme il faut'),('ma-kayn-lach','il n’y a pas de raison de')])
E(2,'conjugaison',"Conjuguer « raconter » au passé, avec « je »",'7ka/passe','personne',"« Je » : 7kit, avec -i- à la place du -a.",v=('7ka','passe','1s','affirmatif'),p="7kit l salma koulchi. || J’ai |3tout |0raconté|1 à|2 Salma.")
E(2,'saisie',W,'n:rassurer','negation',"ma t5afch, puis « je suis avec toi » : ana m3ak.",e="Rassure un ami : « N’aie pas peur, je suis avec toi. »",r=["ma_t5afch, ana m3ak. || N’aie pas peur,| je suis| avec toi.","ma_t5afch ana m3ak. || N’aie pas peur,| je suis| avec toi.","ana m3ak, ma_t5afch. || Je suis| avec toi,| n’aie pas peur."])
E(2,'saisie',W,'n:rassurer','vocabulaire',"Plusieurs formules se valent : ma t9elle9ch, ma thezzch lhemm, koun hani.",e="Un ami s’inquiète. Dis-lui : « Ne t’inquiète pas, il y a une solution. » (une solution : 7ell)",r=["ma_t9elle9ch, kayn 7ell. || Ne t’inquiète pas,| il y a| une solution.","ma_thezzch_lhemm, kayn 7ell. || Ne te fais pas de souci,| il y a| une solution.","koun_hani, kayn 7ell. || Sois tranquille,| il y a| une solution.","ma_t9elle9ch kayn 7ell. || Ne t’inquiète pas,| il y a| une solution.","ma_t9elle9ch, kayn chi 7ell. || Ne t’inquiète pas,| il y a| une| solution.","ma_t5afch, kayn 7ell. || N’aie pas peur,| il y a| une solution."])
E(2,'replique',Q,'n:rassurer 7ka','vocabulaire',"Avant de conseiller, on écoute : 7ki liya.",x="Ton ami arrive très énervé et parle trop vite. Tu ne comprends rien.",c=[("thedden chwiya, w 7ki{raconte} liya. || Calme-toi| un peu,| et|3,4 raconte-moi.",True,"Oui : on calme, puis on écoute."),("koulchi houwa_hadak! || Tout| est parfait !",False,"Tu ne sais pas encore ce qui se passe."),("ma_7kitch lih. || 0,1Je ne lui ai pas raconté.",False,"C’est à lui de raconter.")])
E(2,'saisie',R,'n:rassurer','vocabulaire',"ma t5afich, à une femme, ou une autre formule qui rassure.",e="Salma te dit : « ana 5ayfa, ghedda 3endi mti7an. » Dis-lui de ne pas avoir peur.",r=["ma_t5afich. || N’aie pas peur.","ma_t5afich, a salma. || N’aie pas peur,|-|2 Salma.","ma_t5afich, ghadi_tnej7i. || N’aie pas peur,| tu vas réussir.","ma_kayn_lach t5afi. || Il n’y a pas de raison d’|avoir peur.","ma_t9ell9ich. || Ne t’inquiète pas.","ma_thezzich_lhemm. || Ne te fais pas de souci."])
u.lecon(2,"Ne t’inquiète pas !","rassurer quelqu’un et l’inviter à raconter.",(5,8),['7ka koun-hani ma-thezzch-lhemm','ma-t9elle9ch thedden houwa-hadak ma-kayn-lach'],"Repère les deux morceaux de la négation : ma… et …ch.",'rassurer-p-1 rassurer-p-3 rassurer-p-2',
 ("À une femme, « n’aie pas peur » se dit :",["ma t5afch","ma t5afich","ma t5afouch"],1,"À une femme, on ajoute -i avant le -ch : ma t5afich."),'rassurer',"Rassurer une amie avant un entretien.")
# 3
E(3,'qcm',C,'n:verbes-defectueux','temps',"bdit : le -i- montre « je », au passé.",p="bdit l5edma bekri. || J’ai commencé| le travail| tôt.",c=["Il commence le travail tôt.","J’ai commencé le travail tôt.","Elle a commencé le travail tôt."],b=1)
E(3,'trou',"Compléter : elle a commencé",'n:verbes-defectueux bda','personne',"« Elle » : bdat. bdit est « j’ai commencé ».",p="salma bdat l5edma lbare7. || Salma| a commencé| le travail| hier.",s=1,d=['bdit','bda'])
E(3,'transformation',"Passer de « il » à « je »",'n:verbes-defectueux 7ka/passe','personne',"7ka devient 7kit : le -a devient -i.",p="7ka lihoum 9iSSa. || 0,1Il leur a raconté|2 une histoire.",r=["7kit lihoum 9iSSa. || 0,1Je leur ai raconté|2 une histoire.","ana 7kit lihoum 9iSSa. || Moi,|1,2 je leur ai raconté|3 une histoire."])
E(3,'ordre',O,'neddem lista','ordre',"D’abord la liste, puis le temps.",p="dir lista, w neDDem we9tek. || Fais| une liste| et| organise| ton temps.",o=[[3,4,2,0,1]])
E(3,'trou',"Compléter : réduis",'9ellel','vocabulaire',"9ellel men : « réduis ». 7bes : « arrête ».",p="9ellel men l9ahwa. || 0,1Réduis|2 le café.",s=0,d=['neDDem','bda'])
E(3,'association',"Relier chaque mot à son sens",'7bes 9ellel tfekk neddem kantfada','vocabulaire',"9ellel : un peu moins ; 7bes : plus du tout.",a=[('7bes','arrête'),('9ellel','réduis'),('tfekk','débarrasse-toi'),('neddem','organise'),('kantfada','j’évite')])
E(3,'conjugaison',"Conjuguer « commencer » au présent, avec « vous »",'bda/present','personne',"« Vous » : katbdaw. Après une voyelle, le pluriel est -w.",v=('bda','present','2p','affirmatif'),p="imta katbdaw{vous_commencez} l5edma? || Quand| commencez-vous| le travail ?")
E(3,'saisie',W,'n:verbes-defectueux bda/passe','personne',"« Je » au passé : bdit.",e="Dis que tu as commencé le travail lundi. (lundi : nhar ttnin)",r=["bdit l5edma nhar_ttnin. || J’ai commencé| le travail| lundi.","nhar_ttnin bdit l5edma. || Lundi,| j’ai commencé| le travail.","ana bdit l5edma nhar_ttnin. || Moi,| j’ai commencé| le travail| lundi."])
E(3,'saisie',W,'7bes','vocabulaire',"5aSSek, puis t7bes, puis la cigarette avec l’article.",e="Dis à un ami qu’il doit arrêter la cigarette. (la cigarette : lgarrou)",r=["5aSSek t7bes lgarrou. || Tu dois| arrêter| la cigarette.","5aSSek t7bes men lgarrou. || Tu dois| arrêter|2,3 la cigarette.","7bes lgarrou. || Arrête| la cigarette.","5aSSek t9Te3 lgarrou. || Tu dois| arrêter| la cigarette.","5aSSek t7bes lgarrou daba. || Tu dois| arrêter| la cigarette| maintenant."])
E(3,'replique',Q,'neddem lista','vocabulaire',"Trop de choses à faire : une liste et un ordre.",x="Une amie te dit : « 3endi bezzaf d l5edma w ma 3reftch mnin nbda. »",c=[("nsay{oublie} koulchi! || Oublie| tout !",False,"Cela ne l’aide pas à s’organiser."),("diri lista, w bday b lmouhimm. || Fais| une liste| et| commence| par| l’essentiel.",True,"Oui : un conseil simple et précis."),("7ebsi l9ahwa. || Arrête| le café.",False,"Le café n’est pas le sujet.")])
E(3,'saisie',R,'n:verbes-defectueux 7ka/passe','personne',"« Je lui ai tout raconté » : 7kit lih koulchi. À une femme : liha.",e="On te demande : « wach 7kiti l karim? » Réponds que oui, tu lui as tout raconté.",r=["iyeh, 7kit lih koulchi. || Oui,|1,2 je lui ai |3tout |1raconté.","7kit lih koulchi. || 0,1Je lui ai |2tout |0raconté.","ah, 7kit lih koulchi. || Oui,|1,2 je lui ai |3tout |1raconté.","iyeh 7kit lih koulchi. || Oui,|1,2 je lui ai |3tout |1raconté."])
u.lecon(3,"Commence par le premier pas","conjuguer bda, 7ka et les verbes qui finissent par une voyelle.",(9,12),['bda 7bes 9ellel','tfekk neddem kantfada lista'],"Compare la dernière voyelle du verbe : bda, bdit, kanbda ; 7ka, 7kit, kan7ki.",'verbes-defectueux-p-1 verbes-defectueux-p-2 verbes-defectueux-p-4',
 ("Comment dit-on « j’ai raconté » ?",["7ka","7kat","7kit"],2,"Au passé, avec « je », le -a devient -i : 7kit."),'verbes-defectueux',"Raconter comment tu as commencé le darija.")
# 4
E(4,'qcm',C,'n:conseiller 9ellel','vocabulaire',"Deux ordres : 9ellel men, « réduis » ; 7bes, « arrête ».",p="9ellel men l9ahwa, w 7bes lgarrou. || 0,1Réduis|2 le café| et| arrête| la cigarette.",c=["Arrête le café et réduis la cigarette.","Réduis le café et arrête la cigarette.","Bois un café et fume moins."],b=1)
E(4,'trou',"Compléter : de la pression",'deght','vocabulaire',"DDeghT : la pression. tti9a : la confiance.",p="kayn bezzaf d DDeghT f l5edma. || Il y a| beaucoup| de| pression| au| travail.",s=3,d=['tti9a','l7ala'])
E(4,'transformation',"Dire que tu n’as pas confiance en lui",'ti9a','negation',"« Avoir » au négatif : ma 3endich.",p="3endi ti9a fih. || J’ai| confiance| en lui.",r=["ma_3endich ti9a fih. || Je n’ai pas| confiance| en lui.","ma_3endich tti9a fih. || Je n’ai pas| confiance| en lui.","ana ma_3endich ti9a fih. || Moi,| je n’ai pas| confiance| en lui."])
E(4,'ordre',O,'kanna9ech mes2ala','ordre',"5aSSna, le verbe court avec « nous », puis le sujet.",p="5aSSna nna9chou had lmes2ala ghedda. || Il faut que nous| discutions de| cette| affaire| demain.",o=[[4,0,1,2,3]])
E(4,'trou',"Compléter : en bonne forme",'7ala','vocabulaire',"f 7ala mezyana : « en bon état », « en forme ».",p="lyouma katban{tu_as_l'air#verbe@b1-39-ban=كتبان} f 7ala mezyana. || Aujourd’hui,| tu as l’air| en|4 bonne |3forme.",s=3,d=['mes2ala','lista'])
E(4,'association',"Relier chaque mot à son sens",'deght 7ala tbib-nefsi ti9a mekta2eb','vocabulaire',"7ala est l’état dans lequel on se trouve.",a=[('deght','pression, stress'),('7ala','état, situation'),('tbib-nefsi','psychiatre'),('ti9a','confiance'),('mekta2eb','déprimé')])
E(4,'trou',"Compléter : tu devrais en parler",'n:conseiller','temps',"Après 7sen lik : la forme courte, thDer.",p="nta mekta2eb, 7sen_lik thDer m3a TTbib. || Tu| es déprimé,| tu ferais mieux de| parler| avec| le médecin.",s=3,d=['kathDer','hDerti'])
E(4,'saisie',W,'ti9a','vocabulaire',"3endi ti9a, puis fik.",e="Dis à un ami que tu as confiance en lui.",r=["3endi ti9a fik. || J’ai| confiance| en toi.","ana 3endi ti9a fik. || Moi,| j’ai| confiance| en toi.","kanti9 fik. || J’ai confiance| en toi.","3endi tti9a fik. || J’ai| confiance| en toi.","ana kanti9 fik. || Moi,| j’ai confiance| en toi."])
E(4,'saisie',W,'kanna9ech','personne',"5aSSna, puis nna9chou. nhDrou 3la… marche aussi.",e="Dis : « Il faut que nous discutions de cette affaire. »",r=["5aSSna nna9chou had lmes2ala. || Il faut que nous| discutions de| cette| affaire.","5aSSna nhDrou 3la had lmes2ala. || Il faut que nous| parlions| de| cette| affaire.","5aSSna nna9chou had lmawDou3. || Il faut que nous| discutions de| ce| sujet.","7sen_lina nna9chou had lmes2ala. || Nous ferions mieux de| discuter de| cette| affaire."])
E(4,'replique',Q,'mekta2eb tbib-nefsi','vocabulaire',"Quand cela dure, on oriente avec tact.",x="Un ami te confie qu’il est très triste depuis des mois et qu’il ne sort plus.",c=[("7chouma, koun fer7an! || C’est honteux,| sois| content !",False,"Cela le juge au lieu de l’aider."),("7sen_lik thDer m3a chi Tbib. ana m3ak. || Tu ferais mieux de| parler| à| un| médecin.| Je suis| avec toi.",True,"Oui : un conseil utile, et du soutien."),("hadchi 3adi. || C’est| normal.",False,"Cela ferme la discussion.")])
E(4,'saisie',R,'n:conseiller deght','vocabulaire',"7sen lik, 5aSSek ou kannSe7ek, puis thDer m3a lmoudir.",e="On te demande : « 3endi DDeghT f l5edma, chnou katnSe7ni ndir? » Conseille d’en parler avec le directeur. (le directeur : lmoudir)",r=["7sen_lik thDer m3a lmoudir. || Tu ferais mieux de| parler| avec| le directeur.","a7sen_lik thDer m3a lmoudir. || Tu ferais mieux de| parler| avec| le directeur.","5aSSek thDer m3a lmoudir. || Tu dois| parler| avec| le directeur.","kannSe7ek thDer m3a lmoudir. || Je te conseille de| parler| avec| le directeur.","hDer m3a lmoudir. || Parle| avec| le directeur."])
u.lecon(4,"Sous pression","parler d’une période difficile et conseiller avec tact.",(13,15),['deght 7ala tbib-nefsi','ti9a mekta2eb kanna9ech'],"Quels conseils sont doux, lesquels sont directs ?",'conseiller-p-3 conseiller-p-8 conseiller-p-11',
 ("Quel conseil est le plus doux ?",["5aSSek thDer m3ah","7sen lik thDer m3ah","hDer m3ah!"],1,"5aSSek dit « tu dois » ; hDer est un ordre. 7sen lik propose."),'conseiller',"Dire à un collègue comment mieux gérer son stress.")
# 5
E(5,'qcm',C,'r5ef-3la-rasek','vocabulaire',"r5ef 3la rasek : « lève le pied ».",p="nta 3eyyan, r5ef_3la_rasek. || Tu| es fatigué,| lève le pied.",c=["Tu es fatigué, lève le pied.","Tu es fatigué, prends ta tête.","Tu es léger, lève-toi."],b=0)
E(5,'trou',"Compléter : ça ne sert à rien",'fayda','vocabulaire',"ma fiha fayda : « cela ne sert à rien ».",p="had lheDra ma_fiha fayda. || Cette| discussion| ne sert| à rien.",s=3,d=['2amal','ti9a'])
E(5,'transformation',"Adam parle à Karim. Donner le même conseil à Karim et à Salma",'n:conseiller','accord',"À plusieurs : 7sen likoum, et le verbe finit par -ou.",p="7sen_lik twSel bekri. || Tu ferais mieux d’|arriver| tôt.",r=["7sen_likoum tweSlou bekri. || Vous feriez mieux d’|arriver| tôt."])
E(5,'ordre',O,'2amal ma-t9elle9ch','ordre',"D’abord rassurer, puis dire pourquoi.",p="ma_t9elle9ch, mazal kayn 2amal. || Ne t’inquiète pas,|2 il y a |1encore|3 de l’espoir.",o=[[1,2,3,0],[0,2,1,3]])
E(5,'trou',"Compléter : sois patiente",'sebbar','accord',"On parle à une femme : Sebbara.",p="kouni Sebbara m3a ddrari. || Sois| patiente| avec| les enfants.",s=1,d=['Sebbar','Sari7'])
E(5,'conjugaison',"Conjuguer « raconter » au présent, avec « elle », au négatif",'7ka/present','negation',"« Elle » : kat7ki, entouré par ma…ch.",v=('7ka','present','3sf','negatif'),p="salma ma_kat7kich bezzaf. || Salma| ne raconte pas| grand-chose.")
E(5,'association',"Relier chaque mot à son sens",'r5ef-3la-rasek 2amal 5etwa fayda sebbar','vocabulaire',"5eTwa b 5eTwa : pas à pas.",a=[('r5ef-3la-rasek','vas-y doucement'),('2amal','espoir'),('5etwa','pas, étape'),('fayda','utilité'),('sebbar','patient')])
E(5,'saisie',W,'ghir-bchwiya-3lik','vocabulaire',"ghir bchwiya 3lik, puis « nous avons le temps ».",e="Ton ami court partout. Dis-lui : « Doucement, nous avons le temps ! »",r=["ghir_bchwiya_3lik, 3endna lwe9t! || Doucement,| nous avons| le temps !","ghir_bchwiya_3lik 3endna lwe9t! || Doucement,| nous avons| le temps !","bchwiya, 3endna lwe9t! || Doucement,| nous avons| le temps !","bchwiya 3lik, 3endna lwe9t! || 0,1Doucement,|2 nous avons| le temps !","r5ef_3la_rasek, 3endna lwe9t! || Vas-y doucement,| nous avons| le temps !"])
E(5,'saisie',W,'2amal','vocabulaire',"3endi, puis 2amal, sans article.",e="Dis que tu as encore de l’espoir.",r=["mazal 3endi 2amal. || 1J’ai |0encore|2 de l’espoir.","3endi mazal 2amal. || J’ai| encore| de l’espoir.","ana mazal 3endi 2amal. || Moi,|2 j’ai |1encore|3 de l’espoir.","mazal 3endi l2amal. || 1J’ai |0encore|2 de l’espoir."])
E(5,'replique',Q,'5etwa 2amal','vocabulaire',"On encourage en découpant l’effort : 5eTwa b 5eTwa.",x="Ton amie apprend le darija. Elle trouve que c’est trop long et veut arrêter.",c=[("7ebsi daba. || Arrête| maintenant.",False,"Tu voulais l’encourager."),("ma_fiha fayda. || Ça ne sert| à rien.",False,"C’est décourageant."),("ma_t9ell9ich, 5eTwa b 5eTwa. || Ne t’inquiète pas,| un pas| après| l’autre.",True,"Oui : on avance petit à petit.")])
E(5,'saisie',R,'n:rassurer n:conseiller','vocabulaire',"Une formule qui rassure, puis « nous allons trouver ».",e="On te demande : « ma l9itch l5edma, chnou ndir? » Réponds de ne pas s’inquiéter et que vous allez trouver une solution.",r=["ma_t9elle9ch, ghadi_nl9aw 7ell. || Ne t’inquiète pas,| nous allons trouver| une solution.","ma_thezzch_lhemm, ghadi_nl9aw 7ell. || Ne te fais pas de souci,| nous allons trouver| une solution.","koun_hani, ghadi_nl9aw 7ell. || Sois tranquille,| nous allons trouver| une solution.","ma_t9elle9ch, ghadi_nl9aw chi 7ell. || Ne t’inquiète pas,| nous allons trouver| une| solution.","ma_t5afch, ghadi_nl9aw 7ell. || N’aie pas peur,| nous allons trouver| une solution.","ma_t9elle9ch ghadi_nl9aw 7ell. || Ne t’inquiète pas,| nous allons trouver| une solution."])
u.lecon(5,"Un pas après l’autre","encourager quelqu’un qui se décourage.",(16,19),['r5ef-3la-rasek ghir-bchwiya-3lik','2amal 5etwa fayda sebbar'],"Dans chaque phrase, qui est rassuré : un homme, une femme, plusieurs personnes ?",'rassurer-p-2 rassurer-p-7 rassurer-p-11',
 ("Que veut dire « ma fiha fayda » ?",["Cela ne sert à rien","Il n’y a pas d’espoir","Ce n’est pas cher"],0,"fayda est l’utilité : ma fiha fayda, « cela ne sert à rien »."),'rassurer',"Encourager un ami qui veut abandonner.",True)
u.defs('''
39liytek ; عقليتك ; nom ; - ; - ; ta façon de penser
kaykoun_be5ir ; كيكون بخير ; verbe ; - ; - ; aller bien
3aDima ; عظيمة ; adjectif ; - ; - ; formidable, au féminin
nnefs ; النفس ; nom ; - ; - ; soi-même
l2as2ila ; الأسئلة ; nom ; a2-29-sou2al ; - ; les questions
lbaSiTa ; البسيطة ; adjectif ; - ; - ; simples
kemmel ; كمّل ; verbe ; a1-10-kemmel ; - ; continue
''')
ec=u.ec
for r,t in [
(506,"7sen_liya ma_nfekkerch fiha. || Je ferais mieux de|1,2 ne pas y penser."),
(2040,"zwin bezzaf, 5aSSek tjerreb. || C’est |1très |0beau,|2 tu dois| essayer."),
(3876,"5aSSek t9elleb mezyan. || Tu dois| chercher| bien."),
(4799,"5aSSek tdir nefs l7aja. || Tu dois| faire| la même| chose."),
(6067,"5aSSek tbeddel 39liytek. || Tu dois| changer| ta façon de penser."),
(8036,"5aSSek tfekk mennou. || Tu dois|1,2 t’en débarrasser."),
(8489,"5aSSek tthedden. || Il faut que| tu te calmes."),
(9584,"5aSSek ghir tSber. || Tu dois| juste| patienter."),
(11026,"5aSSek tchreb bezzaf d lma. || Tu dois| boire| beaucoup| d’|eau."),
(5006,"ma_t5afouch bezzaf. || N’ayez pas |1trop |0peur."),
(2565,"koun_hani. || Sois tranquille."),
(5038,"ah, koun_hani. || Ah,| sois tranquille."),
(1105,"ma_thezzch_lhemm. || Ne te fais pas de souci."),
(2631,"ma_t9elle9ch, koulchi ghadi_ykoun b5ir! || Ne t’inquiète pas,| tout| ira| bien !"),
(4684,"ma_t9elle9ch! || Ne t’inquiète pas !"),
(3466,"ma_t5afich, koulchi ghadi_ykoun houwa_hadak. || N’aie pas peur,| tout| ira| très bien."),
(8541,"ma_t5afch. || N’aie pas peur."),
(4073,"walakin ma_kayn_lach t5af. || Mais| il n’y a pas de raison d’|avoir peur."),
(9657,"ma_kayn_lach thezz_lhemm. || Il n’y a pas de raison de| te faire du souci."),
(2946,"ma_kayn_lach. || Ce n’est pas la peine."),
(7474,"ghir_bchwiya_3lik. || Doucement, du calme."),
(9466,"r5ef_3la_rasek. || Vas-y doucement."),
(1913,"ghir rta7. || 1Repose-toi, |0simplement."),
(2933,"ah, houwa_hadak. || Oui,| c’est exactement ça."),
(5893,"hadchi kayban houwa_hadak. || Ça| semble| parfait."),
(4630,"ana mchToun 3la lwalida. || Moi,| je suis inquiet| pour| ma mère."),
(73,"ah, choukran bezzaf 3la nnaSi7a dyalek. || Oui,| merci| beaucoup| pour|5 ton |4conseil."),
(3425,"choukran lik, hadi naSi7a 3aDima! || Merci| à toi,| c’est|4 un formidable |3conseil !"),
(4400,"bach katnSe7ni? || Que| me conseilles-tu ?"),
(7663,"dima kaynSe7ni. || 1Il me conseille |0toujours."),
(8579,"choukran 3la nnaSi7a. || Merci| pour| le conseil."),
(5141,"5aSSna 7ell. || Il nous faut| une solution."),
(6372,"ghadi_nl9aw l7ell. || Nous allons trouver| la solution."),
(8179,"ma_3endouch tti9a f nnefs. || Il n’a pas| confiance| en| lui."),
(9640,"ana mekta2eb chwiya. || Moi,| je suis |2un peu |1déprimé."),
(7909,"ana mekta2eb. || Moi,| je suis déprimé."),
(1951,"ana rah Tbib_nefsi dyalek. || 0,1Je suis|3 ton |2psychiatre."),
(8911,"7bes DDe7k. || Arrête| de rire."),
(10224,"7bes. || Arrête."),
(13,"iwa, bda{commence} l9raya bekri! || Alors,| commence| à étudier| tôt !"),
(1461,"bda{commence} b l2as2ila lbaSiTa. || Commence| par| les questions| simples."),
(2807,"ghadi_nbda f dakchi. || Je vais commencer|1,2 cela."),
(5414,"bach nkoun Sari7. || Pour| être| franc."),
(4648,"bach tkoun Sari7… || Pour| être| franc…"),
(1768,"daba nfekker f hadchi. || Maintenant,| je vais réfléchir|2,3 à ça."),
(3969,"5ellini nfekker fiha. || Laisse-moi|1,2 y réfléchir."),
(434,"mezyan terta7 chwiya. || C’est bien de| te reposer| un peu."),
(3676,"katban{tu_as_l'air#verbe@b1-39-ban=كتبان} f 7ala mezyana! || Tu as l’air| en|3 pleine |2forme !"),
(5106,"rah 5eTwa kbira! || C’est| une étape| importante !"),
(11670,"ana moujoud l l5eTwa jjaya. || Je| suis prêt| pour| l’étape| suivante."),
(11960,"kifach katdir bach_tneDDem we9tek? || Comment| fais-tu| pour organiser| ton temps ?"),
(304,"jit f TToumoubil lyouma bach ntfada TToubisat. || Je suis venu| en| voiture| aujourd’hui| pour| éviter| les bus."),
(3119,"ma_kanDennch belli rah mes2ala dyal lwe9t. || Je ne pense pas| que| ce soit| une question| de| temps."),
(11695,"3endi wa7d_lista. || J’ai| une liste."),
(4210,"kemmel, goul liya chnou w9e3. || Continue,|1,2 dis-moi| ce qui| s’est passé."),
(7254,"houwa Sebbar. || Il| est patient."),
(9330,"3Ti l9ima l rasek. || 0,2Accorde-toi|1 de la valeur."),
]: ec(r,t)

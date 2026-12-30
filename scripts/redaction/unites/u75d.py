from u75c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
# 1
E(1,'qcm',C,'dewr-llewwel','vocabulaire',"ddewr : le rôle ; llewwel : le premier.",p="tilila 3endha ddewr_llewwel. || Tilila| a| le premier rôle.",c=["Tilila a le premier rôle.","Tilila est arrivée la première.","Tilila a changé de rôle."],b=0)
E(1,'trou',"Compléter : le réalisateur",'mou5rij','vocabulaire',"Il dit « silence », et tout le monde se tait.",p="lmou5rij Sewwer had lfilm f warzazat. || Le réalisateur| a tourné| ce| film| à| Ouarzazate.",s=0,d=['lkoumbars','sstoudyou'])
E(1,'transformation',"Même phrase, avec « elle » (Tilila)",'mettel','personne',"« Elle » au présent : kat-.",p="jjmel kaymettel mezyan! || Le chameau| joue| bien !",r=["tilila katmettel mezyan! || Tilila| joue| bien !"])
E(1,'ordre',O,'n:parler-dun-film','ordre',"Le film, kayhDer, 3la, puis le personnage et le lieu.",p="lfilm kayhDer 3la wa7ed jjmel f SSe7ra. || Le film| parle| d’|3,4 un chameau| dans| le désert.",o=[[1,0,2,3,4,5,6]])
E(1,'association',A,'moumettil mou5rij kombars stoudyou dewr-llewwel','vocabulaire',"Qui fait quoi, et où.",a=[('moumettil','acteur'),('mou5rij','réalisateur'),('kombars','figurant'),('stoudyou','studio'),('dewr-llewwel','premier rôle')])
E(1,'trou',"Compléter : comme figurant",'kombars','vocabulaire',"On le voit au fond de l’image. Parfois.",p="adam 5eddam koumbars. || Adam| travaille| comme figurant.",s=2,d=['lmou5rij','sstoudyou'])
E(1,'trou',"Compléter : au studio",'stoudyou','vocabulaire',"Le lieu du tournage.",p="ddina jjmel l sstoudyou. || Nous avons emmené| le chameau| au| studio.",s=3,d=['lmoumettil','ddewr_llewwel'])
E(1,'saisie',W,'n:parler-dun-film','vocabulaire',"kayhDer, puis 3la.",e="Ton ami sort du cinéma. Demande-lui : « De quoi parle le film ? » (de quoi : 3la ach)",r=["3la ach kayhDer lfilm? ||0 De|1 quoi|2 parle|3 le film ?","lfilm 3la ach kayhDer? || Le film,|1 de|2 quoi|3 parle-t-il ?","3la chnou kayhDer lfilm? ||0 De|1 quoi|2 parle|3 le film ?","3la ach kayhDer had lfilm? ||0 De|1 quoi|2 parle|3 ce|4 film ?"])
E(1,'saisie',W,'kombars','vocabulaire',"ana, puis koumbars. Pas de verbe « être ».",e="Un touriste te demande un autographe devant le studio. Avoue : « Je suis figurant. »",r=["ana koumbars. || Je suis| figurant.","ana ghir koumbars. || Je suis| seulement| figurant."])
E(1,'replique',Q,'dewr-llewwel','vocabulaire',"Féliciter quelqu’un.",x="Ta cousine t’appelle en criant : elle a été choisie pour un film. Elle parle si vite que tu comprends un mot sur deux.",c=[("wach 3endek ddewr_llewwel? mebrouk! || Est-ce que| tu as| le premier rôle ?| Félicitations !",True,"Oui. Et si c’est un petit rôle, elle le dira plus lentement."),("fin sstoudyou? || Où est| le studio ?",False,"Bonne question, mais félicite-la d’abord."),("ddani_nn3as. || Je me suis endormi.",False,"Pendant sa grande nouvelle ?")])
E(1,'saisie',R,'stoudyou','vocabulaire',"ghadi (au féminin : ghadya), l, puis sstoudyou.",e="Salma te demande : « fin ghadi? » Réponds : « Je vais au studio. »",r=["ghadi l sstoudyou. || Je vais| au| studio.","ana ghadi l sstoudyou. || Moi,| je vais| au| studio.","l sstoudyou. || Au| studio.","ghadya l sstoudyou. || Je vais| au| studio.","ana ghadya l sstoudyou. || Moi,| je vais| au| studio."])
u.lecon(1,"Un petit travail au studio","dire qui fait quoi dans un film, et de quoi il parle.",(0,4),['moumettil mou5rij kombars','stoudyou dewr-llewwel mettel'],"Cherche le petit mot qui accompagne toujours kayhDer et kathDer.",'parler-dun-film-p-1 parler-dun-film-p-2 parler-dun-film-p-4',
 ("« Le film parle d’un chameau » se dit :",["lfilm kayhDer men wa7ed jjmel","lfilm kayhDer 3la wa7ed jjmel","lfilm kayhDer dyal jjmel"],1,"Le sujet d’un film vient avec 3la."),'parler-dun-film',"Présenter le film de Hicham.")
# 2
E(2,'qcm',C,'le9ta','vocabulaire',"3awed : recommence.",p="3awed had lle9Ta! || Recommence| cette| scène !",c=["Coupe cette scène !","Regarde cette scène !","Recommence cette scène !"],b=2)
E(2,'trou',"Compléter : le tournage",'tswir','vocabulaire',"De la même famille que tSwira, la photo.",p="ttSwir ghadi_ybda ghedda. || Le tournage| va commencer| demain.",s=0,d=['ddikour','ssinaryou'])
E(2,'transformation',"Même phrase, avec « nous »",'sewwer','personne',"« Nous » au présent : kan- et -ou.",p="kanSewwer f SSe7ra. || Je tourne| dans| le désert.",r=["kanSewwrou f SSe7ra. || Nous tournons| dans| le désert.","7na kanSewwrou f SSe7ra. || Nous,| nous tournons| dans| le désert."])
E(2,'ordre',O,'sinaryou','ordre',"Un compliment, walakin, puis le défaut.",p="ssinaryou zwin, walakin lfilm Twil. || Le scénario| est beau,| mais| le film| est long.",o=[[1,0,2,3,4]])
E(2,'association',A,'le9ta tswir dikour sinaryou b2-73-dib','vocabulaire',"Les mots du plateau, et un acteur à quatre pattes.",a=[('le9ta','scène'),('tswir','tournage'),('dikour','décor'),('sinaryou','scénario'),('b2-73-dib','loup')])
E(2,'trou',"Compléter : un décor",'dikour','vocabulaire',"De près, la casbah est en plâtre.",p="had l9esba ghir dikour! || Cette| casbah|2 n’est qu’|3 un décor !",s=3,d=['le9Ta','ttSwir'])
E(2,'conjugaison',"Conjuguer « filmer » au passé, avec « il »",'sewwer/passe','personne',"« Il » au passé : la forme nue.",v=('sewwer','passe','3sm','affirmatif'),p="hicham Sewwer lfilm f warzazat. || Hicham| a tourné| le film| à| Ouarzazate.")
E(2,'saisie',W,'dikour','vocabulaire',"ddikour, puis zwin.",e="Tu visites un temple égyptien… à Ouarzazate. Dis à ton guide : « Le décor est beau ! »",r=["ddikour zwin! || Le décor| est beau !","had ddikour zwin! || Ce| décor| est beau !","ddikour zwin bezzaf! || Le décor|2 est très |1beau !"])
E(2,'saisie',W,'le9ta','vocabulaire',"le9Ta est féminin, mais had ne change pas.",e="Tu tournes une vidéo avec tes amis, et tout le monde a ri. Ordonne : « Recommence cette scène ! » (recommence : 3awed)",r=["3awed had lle9Ta! || Recommence| cette| scène !","3awdi had lle9Ta! || Recommence| cette| scène !","had lle9Ta, 3awedha! ||0 Cette|1 scène,|2 recommence-la !"])
E(2,'replique',Q,'le9ta','vocabulaire',"Donner un conseil d’acteur.",x="Adam doit jouer un mort. Il éternue, s’excuse, puis salue la caméra.",c=[("ssinaryou zwin. || Le scénario| est beau.",False,"Peut-être, mais il n’était pas prévu que le mort salue."),("a adam, f had lle9Ta nta mout! ||0,1 Adam,| dans| cette| scène,| tu es| mort !".replace("nta mout","nta miyyet"),True,"Oui. Un mort poli reste un mort raté."),("ghadi_n7ell stoudyou. || Je vais ouvrir| un studio.",False,"Avec cet acteur-là ? Réfléchis encore.")])
E(2,'saisie',R,'tswir','vocabulaire',"ttSwir, ghadi ybda, puis ghedda.",e="On te demande : « imta ghadi ybda ttSwir? » Réponds : « Le tournage va commencer demain. »",r=["ttSwir ghadi_ybda ghedda. || Le tournage| va commencer| demain.","ghadi_ybda ghedda. || Il va commencer| demain.","ghedda. || Demain.","ghedda ghadi_ybda ttSwir. || Demain,|2 le tournage |1va commencer."])
u.lecon(2,"Silence, on tourne","parler d’un tournage.",(4,8),['sewwer tswir le9ta','dikour sinaryou'],"Quel temps emploie-t-on pour raconter l’histoire d’un film ?",'parler-dun-film-p-3 parler-dun-film-p-9 parler-dun-film-p-10',
 ("Le film « commence à la gare » :",["lfilm bda f lma7eTTa","lfilm kaybda f lma7eTTa","lfilm ghadi ybda f lma7eTTa"],1,"On raconte un film au présent : kaybda."),'parler-dun-film',"Diriger une petite scène.")
# 3
E(3,'qcm',C,'temtil','vocabulaire',"lli 3jebni : ce qui m’a plu.",p="lli 3jebni f lfilm houwa ttemtil. ||0 Ce qui|1 m’a plu| dans| le film,|4 c’est|5 le jeu des acteurs.",c=["Le film qui m’a plu est ancien.","Ce qui m’a plu dans le film, c’est le jeu des acteurs.","Les acteurs du film m’ont écrit."],b=1)
E(3,'trou',"Compléter : je me suis endormi",'ddani-nn3as','vocabulaire',"Mot à mot, c’est le sommeil qui part avec toi.",p="lfilm Twil, ddani_nn3as. || Le film| est long,| je me suis endormi.",s=2,d=['ddewr_llewwel','ddah_nn3as'])
E(3,'transformation',"Dire le contraire : « ce qui ne m’a pas plu »",'n:lli-3jebni','negation',"ma, 3jebni, puis -ch.",p="lli 3jebni houwa ssinaryou. || Ce qui| m’a plu,| c’est| le scénario.",r=["lli ma_3jebnich houwa ssinaryou. || Ce qui| ne m’a pas plu,| c’est| le scénario."])
E(3,'ordre',O,'n:lli-3jebni','ordre',"lli 3jebni kter, hiya, puis la fin.",p="lli 3jebni kter hiya nnihaya. || Ce qui| m’a plu| le plus,| c’est| la fin.")
E(3,'association',A,'najm temtil mou2ettir rromansi b1-38-nihaya','vocabulaire',"Les mots d’une critique polie.",a=[('najm','star'),('temtil','jeu des acteurs'),('mou2ettir','émouvant'),('rromansi','romantique'),('b1-38-nihaya','fin')])
E(3,'trou',"Compléter : romantique",'rromansi','vocabulaire',"Le genre où il pleut au moment du baiser.",p="tferrejna f film roumansi. || Nous avons regardé|1,2 un film| romantique.",s=3,d=['mou2ettira','najm'])
E(3,'trou',"Compléter : émouvant",'mou2ettir','vocabulaire',"Le film à mouchoirs.",p="lfilm mou2ettir, bkit bezzaf. || Le film| est émouvant,|2,3 j’ai beaucoup pleuré.",s=1,d=['nnajm','ttemtil'])
E(3,'saisie',W,'n:lli-3jebni','accord',"nnihaya est féminin : hiya.",e="À la sortie, on te tend un micro. Dis : « Ce qui m’a plu, c’est la fin. »",r=["lli 3jebni hiya nnihaya. || Ce qui| m’a plu,| c’est| la fin.","lli 3jebni nnihaya. || Ce qui| m’a plu, c’est| la fin.","lli 3jebni f lfilm hiya nnihaya. || Ce qui| m’a plu| dans| le film,| c’est| la fin.","nnihaya hiya lli 3jebni.".replace("hiya lli 3jebni","hiya lli 3ejbatni")+" || La fin,| c’est| ce qui| m’a plu."])
E(3,'saisie',W,'mou2ettir','vocabulaire',"lfilm, mou2ettir, puis bezzaf.",e="Tu sors du cinéma les yeux rouges. Explique : « Le film est très émouvant. »",r=["lfilm mou2ettir bezzaf. || Le film|2 est très |1émouvant.","had lfilm mou2ettir bezzaf. || Ce| film|3 est très |2émouvant."])
E(3,'replique',Q,'ddani-nn3as','vocabulaire',"Avouer avec tact.",x="Ton oncle te projette sa vidéo de vacances. Trois heures. À la fin, il allume la lumière et te regarde.",c=[("sme7_liya a 5ali, ddani_nn3as chwiya! || Pardon,|1,2 mon oncle,| je me suis endormi| un peu !",True,"Oui : « un peu » fait beaucoup de travail dans cette phrase."),("7re9ti_liya_lfilm! || Tu m’as gâché la fin !",False,"La fin, c’était l’aéroport. Tout le monde s’en doutait."),("fin nnajm? || Où est| la star ?",False,"Il croit que c’est lui.")])
E(3,'saisie',R,'n:lli-3jebni','accord',"lli 3jebni, houwa, puis ddikour.",e="Zineb te demande : « chnou 3ejbek f lfilm? » Réponds : « Ce qui m’a plu, c’est le décor. »",r=["lli 3jebni houwa ddikour. || Ce qui| m’a plu,| c’est| le décor.","lli 3jebni ddikour. || Ce qui| m’a plu, c’est| le décor.","ddikour. || Le décor.","3jebni ddikour. || J’ai aimé| le décor.","lli 3jebni f lfilm houwa ddikour. || Ce qui| m’a plu| dans| le film,| c’est| le décor.","ddikour houwa lli 3jebni. || Le décor,| c’est| ce qui| m’a plu."])
u.lecon(3,"Ce qui m’a plu","dire ce qui m’a plu dans un film, et ce qui ne m’a pas plu.",(9,12),['najm temtil mou2ettir','rromansi ddani-nn3as'],"Regarde houwa et hiya : avec quel mot s’accordent-ils ?",'lli-3jebni-p-1 lli-3jebni-p-2 lli-3jebni-p-3',
 ("« Ce qui m’a plu, c’est l’histoire » se dit :",["lli 3jebni houwa l9iSSa","chnou 3jebni l9iSSa","lli 3jebni hiya l9iSSa"],2,"l9iSSa est féminin : hiya."),'lli-3jebni',"Donner ton avis à Hicham.")
# 4
E(4,'qcm',C,'7re9-lfilm','vocabulaire',"Mot à mot : tu m’as brûlé le film.",p="3lach gelti liya nnihaya? 7re9ti_liya_lfilm! || Pourquoi|1,2 m’as-tu dit| la fin ?| Tu m’as gâché le film !",c=["Pourquoi le film a-t-il brûlé ? Il est fini !","Pourquoi m’as-tu dit la fin ? Tu m’as gâché le film !","Pourquoi pleures-tu ? C’est seulement un film !"],b=1)
E(4,'trou',"Compléter : un documentaire",'wata2i9i','vocabulaire',"On y apprend des choses, avec une voix grave.",p="tferrejt f film_wata2i9i 3la lb7er. || J’ai regardé|1,2 un documentaire| sur| la mer.",s=2,d=['l5ayal_l3ilmi','ttemtil'])
E(4,'transformation',"Même phrase, avec « l’histoire » (l9iSSa)",'n:parler-dun-film','accord',"l9iSSa est féminin : kathDer.",p="lfilm kayhDer 3la wa7ed lbaTal. || Le film| parle| d’|3,4 un héros.",r=["l9iSSa kathDer 3la wa7ed lbaTal. || L’histoire| parle| d’|3,4 un héros."])
E(4,'ordre',O,'na9id','ordre',"Qui, a écrit, quoi, sur quoi.",p="nna9id kteb ma9al 3la lfilm. || Le critique| a écrit| un article| sur| le film.",o=[[1,0,2,3,4]])
E(4,'association',A,'7re9-lfilm na9id wata2i9i mdeblej l5ayal-l3ilmi','vocabulaire',"De quoi lire une page de programme, et se fâcher.",a=[('7re9-lfilm','tu m’as gâché la fin'),('na9id','critique'),('wata2i9i','documentaire'),('mdeblej','doublé'),('l5ayal-l3ilmi','science-fiction')])
E(4,'trou',"Compléter : doublée",'mdeblej','vocabulaire',"Les lèvres disent une chose, la voix une autre.",p="lmousalsal mdeblej b ddarija. || La série| est doublée| en| darija.",s=1,d=['mou2ettir','roumansi'])
E(4,'conjugaison',"Conjuguer « jouer la comédie » au passé, avec « tu »",'mettel/passe','personne',"« Tu » au passé : -ti.",v=('mettel','passe','2sm','affirmatif'),p="wach mettelti m3a tilila? || Est-ce que| tu as joué| avec| Tilila ?")
E(4,'saisie',W,'l5ayal-l3ilmi','vocabulaire',"kay3jebni, puis l5ayal l3ilmi.",e="Au vidéoclub du quartier, dis au vendeur : « J’aime la science-fiction. » (l’imaginaire : l5ayal)",r=["kay3jebni l5ayal_l3ilmi. || J’aime| la science-fiction.","ana kay3jebni l5ayal_l3ilmi. || Moi,| j’aime| la science-fiction.","kanbghi l5ayal_l3ilmi. || J’aime| la science-fiction.","l5ayal_l3ilmi kay3jebni. ||1 J’aime |0la science-fiction."])
E(4,'saisie',W,'7re9-lfilm','vocabulaire',"ma t7re9ch, liya, lfilm.",e="Ton collègue ouvre la bouche : « À la fin, le chameau… » Arrête-le : « Ne me gâche pas le film ! » (brûler, avec « tu » : t7re9)",r=["ma_t7re9ch_liya_lfilm! || Ne me gâche pas le film !","3afak, ma_t7re9ch_liya_lfilm! || S’il te plaît,| ne me gâche pas le film !","ma_t7re9ch_liya_lfilm, 3afak! || Ne me gâche pas le film,| s’il te plaît !"])
E(4,'replique',Q,'7re9-lfilm','vocabulaire',"Protéger une surprise.",x="Dans la file du cinéma, un homme annonce très fort que le héros est en fait le voleur. Vingt personnes se retournent.",c=[("hada na9id kbir. || C’est|2 un grand |1critique.",False,"Un critique garderait au moins la fin pour lui."),("ddikour zwin. || Le décor| est beau.",False,"Ta sérénité est admirable. Les dix-neuf autres sont fâchés."),("a sidi, 7re9ti lina lfilm! ||0,1 Monsieur,|2,3 vous nous avez gâché|4 le film !",True,"Oui. Et reste poli : il est peut-être du genre à raconter aussi le suivant.")])
E(4,'saisie',R,'wata2i9i','vocabulaire',"tferrejt f, puis film wata2i9i.",e="On te demande : « f ach tferrejti lbare7? » Réponds : « J’ai regardé un documentaire. »",r=["tferrejt f film_wata2i9i. || J’ai regardé|1,2 un documentaire.","lbare7 tferrejt f film_wata2i9i. || Hier,| j’ai regardé|2,3 un documentaire.","tferrejt lbare7 f film_wata2i9i. ||1 Hier, |0j’ai regardé|2,3 un documentaire.","f film_wata2i9i. ||0,1 Un documentaire.","film_wata2i9i. || Un documentaire."])
u.lecon(4,"Ne me raconte pas la fin !","choisir un film, sans gâcher la surprise.",(13,15),['7re9-lfilm na9id wata2i9i','mdeblej l5ayal-l3ilmi'],"Cherche la phrase qui refuse de raconter la fin.",'parler-dun-film-p-7 parler-dun-film-p-11 parler-dun-film-p-12',
 ("Ton ami veut connaître la fin. Tu refuses :",["ma ghadich n7re9 lik lfilm","ddani nn3as","ma fih ma yetchaf"],0,"n7re9, « je brûle » : garder la surprise, c’est ne pas brûler le film."),'parler-dun-film',"Présenter un film sans tout dire.")
# 5
E(5,'qcm',C,'ma-fih-ma-yetchaf','vocabulaire',"Mot à mot : dedans, pas de quoi voir.",p="had lfilm ma_fih_ma_yetchaf. || Ce| film| ne vaut rien.",c=["Ce film ne passe plus.","Ce film est trop sombre.","Ce film ne vaut rien."],b=2)
E(5,'trou',"Compléter : tu m’as donné envie",'chewwe9tini','vocabulaire',"La phrase que tout ami cinéphile rêve d’entendre.",p="chewwe9tini, ghadi_nmchi nchoufou! || Tu m’as donné envie,|1,2 je vais aller le voir !",s=0,d=['ma_fih_ma_yetchaf','ddaha_nn3as'])
E(5,'transformation',"Même phrase, avec « l’histoire » (l9iSSa)",'n:vaut-la-peine','accord',"l9iSSa est féminin : katsta7e99, puis fiha.",p="had lfilm kaysta7e99 ttferrej fih. || Ce| film|2 vaut la peine|3,4 d’être regardé.",r=["had l9iSSa katsta7e99 ttferrej fiha. || Cette| histoire|2 vaut la peine|3,4 d’être regardée.","had l9iSSa katstahel ttferrej fiha. || Cette| histoire|2 vaut la peine|3,4 d’être regardée."])
E(5,'ordre',O,'n:vaut-la-peine','ordre',"Le défaut, walakin, puis la recommandation.",p="Twil chwiya, walakin kaysta7e99. ||1 Un peu |0long,| mais| il en vaut la peine.",o=[[1,0,2,3]])
E(5,'association',A,'chewwe9tini ma-fih-ma-yetchaf dewr-llewwel najm b2-73-chayi9','vocabulaire',"Deux avis, un rôle, une star, et un mot déjà appris.",a=[('chewwe9tini','tu m’as donné envie'),('ma-fih-ma-yetchaf','il ne vaut rien'),('dewr-llewwel','premier rôle'),('najm','star'),('b2-73-chayi9','captivant')])
E(5,'trou',"Compléter : (le film) ne vaut pas (le ticket)",'n:vaut-la-peine','negation',"Le film n’est pas bon : ma … -ch.",p="lfilm ma_kaysta7e99ch ttiki. || Le film| ne vaut pas| le ticket.",s=1,d=['kaysta7e99','katsta7e99'])
E(5,'conjugaison',"Conjuguer « filmer » au passé négatif, avec « je »",'sewwer/passe','negation',"ma, Sewwert, puis -ch.",v=('sewwer','passe','1s','negatif'),p="ma_Sewwertch had lle9Ta. || Je n’ai pas filmé| cette| scène.")
E(5,'saisie',W,'n:vaut-la-peine','accord',"kaysta7e99, puis ttferrej fih.",e="Recommande un film à ton voisin de palier : « Ce film vaut la peine d’être regardé. » (regarder, avec « tu » : ttferrej)",r=["had lfilm kaysta7e99 ttferrej fih. || Ce| film|2 vaut la peine|3,4 d’être regardé.","had lfilm kaystahel ttferrej fih. || Ce| film|2 vaut la peine|3,4 d’être regardé.","had lfilm kaysta7e99 ytchaf. || Ce| film| vaut la peine| d’être vu.","had lfilm kaysta7e99 tchoufou. || Ce| film| vaut la peine| d’être vu."])
E(5,'saisie',W,'chewwe9tini','vocabulaire',"chewwe9 : donner envie ; -ti, tu ; -ni, me.",e="Ton amie te raconte un film avec les mains, les yeux et trois chaises. Dis-lui : « Tu m’as donné envie ! » (donner envie : chewwe9)",r=["chewwe9tini! || Tu m’as donné envie !","chewwe9tini bezzaf! || Tu m’as donné|1 très |0envie !".replace("|| Tu m’as donné|1 très |0envie","||0 Tu m’as donné envie,|1 beaucoup"),"wa chewwe9tini! || Eh bien,| tu m’as donné envie !".replace("wa chewwe9tini! || Eh bien,| tu m’as donné envie","nti chewwe9tini! || Toi,| tu m’as donné envie")])
E(5,'replique',Q,'ma-fih-ma-yetchaf','vocabulaire',"Déconseiller sans détour.",x="Ta sœur a déjà la main sur son porte-monnaie : elle veut voir le film où tu as dormi, soupiré, puis dormi.",c=[("la, ma_fih_ma_yetchaf! 5elli flousek! || Non,| il ne vaut rien !| Garde| ton argent !",True,"Oui. Avec cette somme, elle t’invitera au restaurant."),("mou2ettir bezzaf! ||1 Très |0émouvant !",False,"Tu ne peux pas le savoir : tu dormais."),("ana koumbars. || Je suis| figurant.",False,"Dans ce film-là, même les figurants bâillaient.")])
E(5,'saisie',R,'n:vaut-la-peine','accord',"iyeh, puis kaysta7e99.",e="Zineb te demande : « wach had lfilm kaysta7e99? » Réponds : « Oui, il en vaut la peine. »",r=["iyeh, kaysta7e99. || Oui,| il en vaut la peine.","iyeh, kaystahel. || Oui,| il en vaut la peine.","iyeh, kaysta7e99 bezzaf. || Oui,| il en vaut la peine,| vraiment.","iyeh, kaysta7e99 ttferrej fih. || Oui,| il vaut la peine|2,3 d’être regardé.","kaysta7e99. || Il en vaut la peine.","iyeh, had lfilm kaysta7e99. || Oui,| ce| film| en vaut la peine."])
u.lecon(5,"La star a quatre pattes","critiquer un film, le recommander ou le déconseiller.",(16,19),['chewwe9tini ma-fih-ma-yetchaf'],"Quel avis donne envie d’acheter un ticket, et lequel fait fuir ?",'vaut-la-peine-p-1 vaut-la-peine-p-3 vaut-la-peine-p-5',
 ("Tu recommandes un film un peu long :",["ma fih ma yetchaf","Twil chwiya, walakin kaysta7e99","lfilm ma kaysta7e99ch ttiki"],1,"Le défaut d’abord, walakin, puis kaysta7e99."),'vaut-la-peine',"Convaincre Zineb d’entrer dans la salle.",True)
ec=u.ec
for r,t in [
(2216,"achnahouwa a7sen film 3endek? || Quel est|1,2,3 ton film préféré ?"),
(2229,"fayt chayef had lfilm? ||0,1 Tu as déjà vu| ce| film ?"),
(3500,"ina najm sinima2i lli jay? || Quelle| star| de cinéma|3,4 vient ?"),
(3497,"fhemt kan temma najm sinima2i. || J’ai compris|1 qu’il y avait|2 là-bas|3 une star|4 de cinéma."),
(4226,"39elti 3la dik lle9Ta rra2i3a. ||0,1 Tu te souviens de| cette| scène| magnifique."),
(4232,"idan, ah, fi3lan, 39elt 3la lfilm lghabi dyalek. || Alors,| ah,| en effet,|3,4 je me souviens de|7 ton |5film|6 stupide."),
(8331,"mouad kaytferrej f lfilm. || Mouad| regarde|2,3 le film."),
(9535,"kay3jebni ntferrej f l2aflam rroumansiya. || J’aime| regarder|2,3 les films| romantiques."),
(8456,"dda wladou l ssinima. || Il a emmené| ses enfants| au| cinéma."),
(8791,"mcha l ssinima larb3 lli_fat. || Il est allé| au| cinéma| mercredi| dernier."),
(6827,"chafetni f ssinima. || Elle m’a vu| au| cinéma."),
(7774,"7yati moumilla. || Ma vie| est ennuyeuse."),
(7798,"houwa mechhour. || Il| est célèbre."),
(8227,"ystahel hadchi. || Il mérite| ça."),
(8226,"ma_ystahelch hadchi. || Il ne mérite pas| ça."),
(6042,"chouf lmenDer zwin. || Regarde,| la vue| est belle."),
(3132,"moudhich. || Incroyable."),
(3214,"ah, walakin wellat moumilla. || Oui,| mais| elle est devenue| ennuyeuse."),
(3832,"walakin l9iSSa mouhimma bezzaf. || Mais| l’histoire|3 est très |2importante."),
(7850,"ba9i fiya nn3as. ||0,1,2 J’ai encore sommeil."),
(7371,"fin ghatn3es? || Où| vas-tu dormir ?"),
(8189,"houwa ma_kaybghinich. || Lui,| il ne m’aime pas."),
(8384,"houwa lli 9etlou. || C’est lui| qui| l’a tué."),
(7760,"5le3tini. || Tu m’as fait peur."),
(3399,"nta w ana ghadyin l lmasra7. || Toi| et| moi,| nous allons| au| théâtre."),
(9538,"tchehhit ntferrej f film_wata2i9i. || J’ai envie| de regarder|2,3 un documentaire."),
(666,"w ne9der njib chi dikour, neffa5at w chi l3ibat. || Et| je peux| apporter| un| décor,| des ballons| et| des| petits jouets."),
(3934,"ghadi nmchi na5oud lktab dyal l5ayal_l3ilmi dyali. || Je vais| aller| prendre|6 mon |3livre|4 de|5 science-fiction."),
(2880,"bla_2ihana, ma_mt2ekkedch belli rak me3rouf bezzaf bin bnat{les_filles}. || Sans vouloir t’offenser,| je ne suis pas sûr| que|3 tu sois|5 très |4connu| parmi| les filles."),
(649,"ssoum3a dyalek ma_ghadich tt7essen. ||1 Ta |0réputation| ne va pas| s’améliorer."),
(1833,"hani kan3elmek, imma rachid imma ana. || Voilà,| je te préviens :| c’est soit| Rachid,| soit| moi."),
(3284,"3Tini limayl dyalek, ghadi nSifeT lik l2ichhar dyal l7efla jjaya dyalna. || Donne-moi|2 ton |1e-mail,| je vais|5 t’|4envoyer|6 la publicité| de|10 notre |9prochaine |8soirée."),
(5763,"hadchi moutir_lil2ihtimam bezzaf. || C’est|2 très |1intéressant."),
(1032,"ya_laTif, ki wella moul_lbikala? || Oh là là,| comment| est devenu| l’homme au vélo ?"),
(2973,"SSendou9 kay3temed 3lih. || La boîte| dépend| de ça."),
(3865,"walakin lbi2a majal moutir_lil2ihtimam w mouhimm l mousta9balna. || Mais| l’environnement| est un domaine| intéressant| et| important| pour| notre avenir."),
(2647,"wach nta dima raDi b ddar dyal tta9a3oud dyalek? || Est-ce que| tu es| toujours| satisfait| de|8 ta |5maison|6 de|7 retraite ?"),
(5189,"ah, kanDenn ghadi ykoun men l7ikma ntab3ou l5outouwat dyalna. || Ah,| je pense| que ce| serait|4 la| sagesse| de suivre|8 nos |7pas."),
(5526,"5elliwna n7arbou l7erb lmezyana, w ndaf3ou 3la 7ou9ou9 dyal nnas lli ma_gaddinch f ga3 lblayS. || Laissez-nous| mener|3 le bon |2combat| et| défendre|6 les|7 droits| des| gens| qui| ne peuvent pas,| dans| tous| les endroits."),
(11366,"had chchitat Sed9ou mezyanin. || Ces| brosses| se sont révélées| bonnes."),
]: ec(r,t)

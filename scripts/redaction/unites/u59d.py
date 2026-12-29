from u59c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
A="Relier chaque mot à son sens"
u.defs('''
ghayrje3 ; غيرجع ; verbe ; a2-18-rje3 ; ghay.غي.p+rje3.رجع.r ; il va rentrer
l5arij ; الخارج ; nom ; a2-26-l5arij ; - ; l’étranger
3eyyTi ; عيّطي ; verbe ; a1-14-3eyyet ; 3eyyT.عيّط.r+i.ي.s ; appelle, à une femme
sa7bi ; صاحبي ; nom ; a1-01-sa7eb ; sa7b.صاحب.r+i.ي.o ; mon ami
sa7bek ; صاحبك ; nom ; a1-01-sa7eb ; sa7b.صاحب.r+ek.ك.o ; ton ami
chedditi ; شدّيتي ; verbe ; b1-45-chedd ; cheddi.شدّي.r+ti.تي.s ; tu as touché
ghadi_ttwe77chi ; غادي تتوحّشي ; verbe ; a1-16-twe77echt ; - ; … va te manquer, à une femme
2aSli ; أصلي ; nom ; 2asl ; 2aSl.أصل.r+i.ي.o ; mon origine
ma_jach ; ما جاش ; verbe ; a1-05-ja ; - ; il n’est pas venu
awwel ; أوّل ; adjectif ; - ; - ; premier
safarti ; سافرتي ; verbe ; - ; safar.سافر.r+ti.تي.s ; tu as voyagé
ghanhajer ; غنهاجر ; verbe ; hajer ; ghan.غن.p+hajer.هاجر.r ; je vais émigrer
lmadam ; المدام ; nom ; - ; l.ال.a+madam.مدام.r ; la femme, l’épouse
lbal ; البال ; nom ; - ; l.ال.a+bal.بال.r ; l’attention
b_lm39oul ; بالمعقول ; adverbe ; - ; - ; sérieusement, vraiment
wajehtih ; واجهتيه ; verbe ; - ; wajeh.واجه.r+ti.تي.s+h.ه.o ; tu l’as affronté
fl5er ; فاللخر ; adverbe ; - ; - ; finalement
mchitou ; مشيتو ; verbe ; a1-05-mcha ; mchi.مشي.r+tou.تو.s ; vous êtes allés
ferre7 ; فرّح ; verbe ; b1-43-fre7 ; - ; il a rendu heureux
walidih ; والديه ; nom ; - ; walidi.والدي.r+h.ه.o ; ses parents
ghadi_y5eSSek ; غادي يخصّك ; verbe ; a1-16-5assni ; - ; il te faudra
rasa2il ; رسائل ; nom ; - ; - ; des lettres
7e99i ; حقّي ; nom ; - ; 7e99.حقّ.r+i.ي.o ; mon droit
tweSSef ; توصّف ; verbe ; - ; t.ت.p+weSSef.وصّف.r ; décrire, avec « tu »
Tyabek ; طيابك ; nom ; - ; Tyab.طياب.r+ek.ك.o ; ta cuisine
familti ; فاميلتي ; nom ; - ; familt.فاميلت.r+i.ي.o ; ma famille
t7ewwel ; تحوّل ; verbe ; - ; - ; il est parti vivre ailleurs
ma_ttreddedch ; ما تتردّدش ; verbe ; - ; - ; n’hésite pas
tweld ; تولد ; verbe ; - ; - ; il est né
kat3ich ; كتعيش ; verbe ; b1-38-3ach ; kat.كت.p+3ich.عيش.r ; tu vis
''')
# 1
E(1,'qcm',C,'n:depuis-que','vocabulaire',"men nhar hajer : depuis qu’il a émigré.",p="men nhar hajer, ma_rje3ch. ||0,1 Depuis qu’|2 il a émigré,| il n’est pas revenu.",c=["Le jour où il a émigré, il est revenu.","Il va émigrer et ne reviendra pas.","Depuis qu’il a émigré, il n’est pas revenu."],b=2)
E(1,'trou',"Compléter : à l’étranger",'berra','vocabulaire',"berra : à l’étranger.",p="nadia 3aycha berra. || Nadia| vit| à l’étranger.",s=2,d=['m3a_ssalama','ri7la'])
E(1,'transformation',"Même phrase, avec « depuis que je suis venu »",'n:depuis-que','temps',"men nhar, puis le verbe au passé : jit.",p="men nhar hajert, ana fer7an. ||0,1 Depuis que| j’ai émigré,| je suis| content.",r=["men nhar jit, ana fer7an. ||0,1 Depuis que| je suis venu,| je suis| content.","men nhar lli jit, ana fer7an. ||0,1,2 Depuis que| je suis venu,| je suis| content.","melli jit, ana fer7an. || Depuis que| je suis venu,| je suis| content."])
E(1,'ordre',O,'n:depuis-que','ordre',"men nhar et le verbe, puis la suite.",p="men nhar mcha, ma_3eyyeTch. ||0,1 Depuis qu’|2 il est parti,| il n’a pas appelé.",o=[[3,0,1,2]])
E(1,'association',A,'berra mouhajir ri7la 7oudoud 9elle3','vocabulaire',"mouhajir : la personne ; berra : le lieu.",a=[('berra','à l’étranger, dehors'),('mouhajir','immigré, émigré'),('ri7la','voyage, trajet'),('7oudoud','frontières'),('9elle3','il a décollé (avion), il a démarré')])
E(1,'trou',"Compléter : la frontière",'7oudoud','vocabulaire',"l7oudoud : là où l’on passe d’un pays à l’autre.",p="wSelna l l7oudoud b llil. || Nous sommes arrivés| à| la frontière|3,4 la nuit.",s=2,d=['lmaTar','rri7la'])
E(1,'conjugaison',"Conjuguer « émigrer » au passé, avec « ils »",'hajer/passe','personne',"« Ils » au passé : -ou.",v=('hajer','passe','3p','affirmatif'),p="walidiya hajrou melli kount Sghir. || Mes parents| ont émigré| quand| j’étais| petit.")
E(1,'saisie',W,'hajer','vocabulaire',"bghit, puis le verbe court : nhajer.",e="Dis que tu veux émigrer. (émigrer, avec « je » : nhajer)",r=["bghit nhajer. || Je veux| émigrer.","ana bghit nhajer. || Moi,| je veux| émigrer.","bghit nhajer l l5arij. || Je veux| émigrer| à| l’étranger.","baghi nhajer. || Je veux| émigrer.","baghya nhajer. || Je veux| émigrer."])
E(1,'saisie',W,'ri7la','accord',"rri7la est féminin : kanet Twila.",e="Dis que le voyage était long. (était : kanet ; longue : Twila)",r=["rri7la kanet Twila. || Le voyage| était| long.","rri7la kanet Twila bezzaf. || Le voyage| était|3 très |2long.","kanet rri7la Twila. ||1 Le voyage |0était| long.","ssfer kan Twil. || Le voyage| était| long."])
E(1,'replique',Q,'hajer n:depuis-que','vocabulaire',"Demander des nouvelles : depuis quand, comment ça va.",x="Ta voisine te dit : « weldi hajer l Sbanya. men nhar mcha, ddar 5awya. » Tu veux la réconforter.",c=[("Sbanya 7da lmeghrib. || L’Espagne| est à côté du| Maroc.",False,"C’est vrai, mais elle te parle de son fils absent."),("fhemtek. 3eyyTi lih koul_nhar! || Je te comprends.|1,2 Appelle-le| chaque jour !",True,"Oui : tu reconnais sa peine et tu proposes quelque chose."),("7tta ana bghit nhajer! ||0,1 Moi aussi,|2 je veux| émigrer !",False,"Elle a besoin d’écoute, pas d’un autre départ.")])
E(1,'saisie',R,'berra hajer/passe','vocabulaire',"3ayech pour un homme, puis berra.",e="On te demande : « fin 5ouk? » Réponds : « Il vit à l’étranger. » (il vit : 3ayech)",r=["3ayech berra. || Il vit| à l’étranger.","houwa 3ayech berra. || Il|1 vit| à l’étranger.","5ouya 3ayech berra. || Mon frère| vit| à l’étranger.","3ayech f l5arij. || Il vit| à| l’étranger.","rah 3ayech berra. ||0,1 Il vit| à l’étranger.","kay3ich berra. || Il vit| à l’étranger.","houwa kay3ich berra. || Il|1 vit| à l’étranger."])
u.lecon(1,"Depuis qu’il est parti","dire qui est parti vivre ailleurs, et ce qui a changé depuis.",(0,3),['hajer berra mouhajir','ri7la 7oudoud 9elle3'],"Repère men nhar, « depuis que » : le verbe qui suit est au passé.",'depuis-que-p-1 depuis-que-p-2 depuis-que-p-3',
 ("« Depuis que je suis venu » se dit :",["hadi jit","men nhar jit","men nhar kanji"],1,"men nhar, puis le verbe au passé."),'depuis-que',"Donner des nouvelles d’un proche parti loin.")
# 2
E(2,'qcm',C,'n:manquer','affixe',"twe77echtek : c’est toi qui me manques.",p="twe77echtek bezzaf! || Tu me manques| beaucoup !",c=["Tu me manques beaucoup !","Je te manque beaucoup !","Il nous manque beaucoup !"],b=0)
E(2,'trou',"Compléter : vivre loin de chez soi",'ghorba','vocabulaire',"lghourba : la distance et le manque.",p="lghourba S3iba. || Vivre loin de chez soi,| c’est dur.",s=0,d=['rri7la','l5edma'])
E(2,'transformation',"Même phrase, mais c’est Nadia qui te manque",'n:manquer','affixe',"« Elle » se colle à la fin : -ha.",p="twe77echtek bezzaf! || Tu me manques| beaucoup !",r=["twe77echtha bezzaf! || Elle me manque| beaucoup !","twe77echt nadia bezzaf! ||1 Nadia |0me manque| beaucoup !"])
E(2,'ordre',O,'3a2i9','ordre',"Le sujet, le verbe, akbar, puis le nom.",p="llougha kanet akbar 3a2i9. || La langue| était| le plus grand| obstacle.",o=[[1,0,2,3],[2,3,1,0]])
E(2,'association',A,'ghorba 3a2i9 sbanya talyan z3emt','vocabulaire',"3a2i9 : ce qui bloque ; z3emt : je n’ai pas eu peur.",a=[('ghorba','vie loin de chez soi, exil'),('3a2i9','obstacle'),('sbanya','Espagne'),('talyan','Italie, Italiens'),('z3emt','j’ai osé')])
E(2,'trou',"Compléter : je n’ai pas osé",'z3emt','vocabulaire',"ma z3emtch, puis le verbe court.",p="ma_z3emtch nsewwlou. || Je n’ai pas osé| lui demander.",s=0,d=['ma_hajertch','ma_tkerfeStch'])
E(2,'conjugaison',"Conjuguer « galérer » au passé, avec « je »",'tkerfes/passe','personne',"« Je » au passé : -t.",v=('tkerfes','passe','1s','affirmatif'),p="tkerfeSt bezzaf f_lewwel. || J’ai|1 beaucoup |0galéré|2 au début.")
E(2,'saisie',W,'n:manquer','affixe',"twe77echt, puis -ek pour « toi ».",e="Dis à un ami qu’il te manque.",r=["twe77echtek. || Tu me manques.","twe77echtek bezzaf. || Tu me manques| beaucoup.","twe77echtek a 5ouya. || Tu me manques,|1,2 mon frère.","twe77echtek a sa7bi. || Tu me manques,|1,2 mon ami."])
E(2,'saisie',W,'talyan','vocabulaire',"3ach au passé, puis f et le pays.",e="Dis que Brahim a vécu en Italie. (il a vécu : 3ach)",r=["brahim 3ach f TTalyan. || Brahim| a vécu| en| Italie.","brahim kan 3ayech f TTalyan. || Brahim|1,2 vivait| en| Italie.","brahim sken f TTalyan. || Brahim| a habité| en| Italie."])
E(2,'replique',Q,'ghorba tkerfes','vocabulaire',"Reconnaître la difficulté avant de poser une question.",x="Un homme rentré d’Italie te dit : « tkerfeSt bezzaf f lewwel. » Tu veux montrer que tu le comprends.",c=[("TTalyan b3id. || L’Italie,| c’est loin.",False,"Cela ne répond pas à ce qu’il a vécu."),("ch7al rbe7ti? || Combien| as-tu gagné ?",False,"Parler tout de suite d’argent est maladroit."),("bSSe7, lghourba S3iba. || C’est vrai,| vivre loin de chez soi,| c’est dur.",True,"Oui : la phrase reconnaît ce qu’il a traversé.")])
E(2,'saisie',R,'n:manquer','affixe',"twe77echt, puis ce qui te manque.",e="On te demande : « chnou twe77echti f bladek? » Réponds : « Ma mère me manque. » (ma mère : mmi)",r=["twe77echt mmi. ||1 Ma mère |0me manque.","twe77echt mmi bezzaf. ||1 Ma mère |0me manque| beaucoup.","twe77echt lwalida. ||1 Ma mère |0me manque.","twe77echt mama. ||1 Maman |0me manque.","twe77echt lwalida bezzaf. ||1 Ma mère |0me manque| beaucoup.","mmi, twe77echtha. || Ma mère,| elle me manque."])
u.lecon(2,"Tu me manques","dire que quelqu’un me manque, et que les débuts ont été durs.",(4,7),['tkerfes ghorba 3a2i9','sbanya talyan z3emt'],"Repère la fin du mot : c’est la personne qui manque.",'manquer-p-1 manquer-p-5 manquer-p-9',
 ("« Tu me manques » se dit :",["twe77echtini","twe77echtek","twe77echtou"],1,"Le verbe au passé, avec « je », puis -ek pour « toi »."),'manquer',"Écrire à un ami qui est loin.")
# 3
E(3,'qcm',C,'n:ne-pas-savoir-si','vocabulaire',"wach…, wella… : si… ou…",p="ma_3reftch wach nb9a wella nrje3. || Je ne sais pas| si| je reste| ou si| je rentre.",c=["Je sais que je vais rentrer.","Si je reste, je ne rentre pas.","Je ne sais pas si je reste ou si je rentre."],b=2)
E(3,'trou',"Compléter : le retour",'rjou3','vocabulaire',"rrjou3 : le chemin inverse.",p="TTri9 dyal rrjou3 Twila. || La route| du| retour| est longue.",s=2,d=['l7oudoud','lghourba'])
E(3,'transformation',"Même phrase, à propos de Nadia",'n:ne-pas-savoir-si','personne',"« Elle » : ma 3erfatch, thajer, tb9a.",p="ma_3reftch wach nhajer wella nb9a. || Je ne sais pas| si| j’émigre| ou si| je reste.",r=["nadia ma_3erfatch wach thajer wella tb9a. || Nadia| ne sait pas| si| elle émigre| ou si| elle reste.","ma_3erfatch wach thajer wella tb9a. || Elle ne sait pas| si| elle émigre| ou si| elle reste."])
E(3,'ordre',O,'2asl','ordre',"Le nom, dyali, puis men et la ville.",p="l2aSl dyali men SSwira. ||0,1 Je suis originaire|2,3 d’Essaouira.")
E(3,'association',A,'rjou3 tfare9 2asl jdour mouwatin','vocabulaire',"2aSl : d’où l’on vient ; jdour : ce qui nous y attache.",a=[('rjou3','retour'),('tfare9','il s’est séparé (de)'),('2asl','origine'),('jdour','racines'),('mouwatin','citoyen')])
E(3,'trou',"Compléter : si",'n:ne-pas-savoir-si','vocabulaire',"Pour une question, « si » se dit wach.",p="bghit n3ref wach lwra9 wajdin. || Je veux| savoir| si| les papiers| sont prêts.",s=2,d=['ila','walakin'])
E(3,'conjugaison',"Conjuguer « émigrer » au passé négatif, avec « je »",'hajer/passe','negation',"La négation entoure le verbe : ma…ch.",v=('hajer','passe','1s','negatif'),p="ma_hajertch, b9it f bladi. || Je n’ai pas émigré,| je suis resté| dans| mon pays.")
E(3,'saisie',W,'n:ne-pas-savoir-si','vocabulaire',"ma 3reftch, wach, puis le futur.",e="Dis que tu ne sais pas s’il va rentrer. (il va rentrer : ghadi yrje3)",r=["ma_3reftch wach ghadi_yrje3. || Je ne sais pas| s’| il va rentrer.","ana ma_3reftch wach ghadi_yrje3. || Moi,| je ne sais pas| s’| il va rentrer.","ma_3reftch wach ghadi_yrje3 wella la. || Je ne sais pas| s’| il va rentrer| ou| non.","ma_3reftch wach ghayrje3. || Je ne sais pas| s’| il va rentrer.","ma_kan3refch wach ghadi_yrje3. || Je ne sais pas| s’| il va rentrer."])
E(3,'saisie',W,'jdour','affixe',"jdour, puis -i pour « mes ».",e="Dis que tes racines sont ici. (racines : jdour)",r=["jdouri hna. || Mes racines| sont ici.","3endi jdouri hna. || J’ai| mes racines| ici.","jjdour dyali hna. ||1 Mes |0racines| sont ici.","3endi jjdour dyali hna. || J’ai|2 mes |1racines|3 ici."])
E(3,'replique',Q,'n:ne-pas-savoir-si','vocabulaire',"Aider quelqu’un à réfléchir : une question, pas un ordre.",x="Une amie te dit : « ma 3reftch wach nb9a f fransa wella nrje3. » Tu veux l’aider à réfléchir.",c=[("chnou ghadi_ttwe77chi kter? || Qu’est-ce qui| te manquera| le plus ?",True,"Oui : la question l’aide à peser son choix."),("ila rje3t, n3eyyeT lik. || Si| je rentre,|2,3 je t’appelle.",False,"C’est son retour à elle qui est en question."),("rrjou3 f lmaTar. || Le retour| est à| l’aéroport.",False,"Cela n’aide pas à décider.")])
E(3,'saisie',R,'2asl','vocabulaire',"l2aSl dyali men, puis la ville.",e="On te demande : « mnin l2aSl dyalek? » Réponds : « Je suis originaire de Fès. » (Fès : fas)",r=["l2aSl dyali men fas. ||0,1 Je suis originaire| de| Fès.","men fas. || De| Fès.","2aSli men fas. || Je suis originaire| de| Fès.","ana l2aSl dyali men fas. || Moi,|1,2 je suis originaire| de| Fès.","ana men fas. || Je suis| de| Fès.","ana 2aSli men fas. || Moi,| je suis originaire| de| Fès."])
u.lecon(3,"Rester ou rentrer ?","dire que j’hésite entre deux choix, et d’où je viens.",(8,11),['rjou3 tfare9 2asl','jdour mouwatin'],"Repère wach, « si », et wella, « ou si ».",'ne-pas-savoir-si-p-1 ne-pas-savoir-si-p-2 ne-pas-savoir-si-p-4',
 ("« Je ne sais pas si je reste » se dit :",["ma 3reftch wach nb9a","ma 3reftch ila nb9a","ma 3reftch belli nb9a"],0,"« Si », pour une question, se dit wach."),'ne-pas-savoir-si',"Parler d’une décision difficile.")
# 4
E(4,'qcm',C,'bitala hajer','vocabulaire',"7it kanet lbiTala : parce qu’il y avait du chômage.",p="hajer 7it kanet lbiTala. || Il a émigré| parce qu’| il y avait| du chômage.",c=["Il a émigré pour étudier.","Il a émigré parce qu’il y avait du chômage.","Il est au chômage depuis qu’il a émigré."],b=1)
E(4,'trou',"Compléter : les États-Unis",'mirikan','vocabulaire',"lmirikan : les États-Unis.",p="weldha kay9ra f lmirikan. || Son fils| étudie| aux| États-Unis.",s=3,d=['Sbanya','TTalyan'])
E(4,'transformation',"Même phrase, au passé",'tkerfes/passe','temps',"Au passé, « ils » : tkerfSou.",p="kaytkerfSou m3a lwra9. || Ils galèrent| avec| les papiers.",r=["tkerfSou m3a lwra9. || Ils ont galéré| avec| les papiers."])
E(4,'ordre',O,'naja7','ordre',"Les parents, fer7anin, b, puis la raison.",p="walidiya fer7anin b nnaja7 dyali. || Mes parents| sont contents| de|4 ma |3réussite.",o=[[1,2,3,4,0]])
E(4,'association',A,'bitala naja7 mirikan kan7lem wata2i9','vocabulaire',"lbiTala : sans travail ; nnaja7 : on a réussi.",a=[('bitala','chômage'),('naja7','réussite, succès'),('mirikan','États-Unis'),('kan7lem','je rêve (de)'),('wata2i9','documents, papiers officiels')])
E(4,'trou',"Compléter : je rêve",'kan7lem','vocabulaire',"kan7lem, puis le verbe court.",p="kan7lem n3ich 7da lb7er. || Je rêve| de vivre| près de| la mer.",s=0,d=['ma_z3emtch','tkerfeSt'])
E(4,'conjugaison',"Conjuguer « galérer » au futur, avec « tu »",'tkerfes/futur','temps',"Le futur : ghadi, puis t-.",v=('tkerfes','futur','2sm','affirmatif'),p="bla l5edma, ghadi_ttkerfeS. || Sans| travail,| tu vas galérer.")
E(4,'saisie',W,'wata2i9','vocabulaire',"5aSSni bezzaf d, puis le nom.",e="Dis qu’il te faut beaucoup de documents. (il me faut : 5aSSni)",r=["5aSSni bezzaf d lwata2i9. || Il me faut| beaucoup| de| documents.","5aSSni bezzaf dyal lwata2i9. || Il me faut| beaucoup| de| documents.","5aSSni bezzaf d lwra9. || Il me faut| beaucoup| de| papiers.","5aSSni bezzaf dyal lwra9. || Il me faut| beaucoup| de| papiers."])
E(4,'saisie',W,'kan7lem','vocabulaire',"kan7lem, puis nrje3 et l bladi.",e="Dis que tu rêves de rentrer dans ton pays. (rentrer, avec « je » : nrje3 ; mon pays : bladi)",r=["kan7lem nrje3 l bladi. || Je rêve| de rentrer| dans| mon pays.","ana kan7lem nrje3 l bladi. || Moi,| je rêve| de rentrer| dans| mon pays.","kan7lem b rrjou3 l bladi. || Je rêve| du| retour| dans| mon pays.","kan7lem nrje3 l lblad. || Je rêve| de rentrer| au| pays."])
E(4,'replique',Q,'naja7','vocabulaire',"Féliciter simplement.",x="Brahim te raconte qu’après vingt ans difficiles, il a ouvert sa pizzeria. Tu veux le féliciter.",c=[("lbiTala S3iba. || Le chômage,| c’est dur.",False,"Il travaille, justement !"),("mebrouk! kat7lem mezyan. || Félicitations !| Tu rêves| bien.",False,"Il ne rêve plus : il a réussi."),("mebrouk! nnaja7 ma_jach b_souhoula. || Félicitations !| La réussite| n’est pas venue| facilement.",True,"Oui : tu salues sa réussite et ses efforts.")])
E(4,'saisie',R,'bitala hajer/passe','vocabulaire',"3la wedd, puis la raison.",e="On te demande : « 3lach hajer 5ouk? » Réponds : « Pour le travail. » (pour : 3la wedd ; le travail : l5edma)",r=["3la_wedd l5edma. || Pour| le travail.","hajer 3la_wedd l5edma. || Il a émigré| pour| le travail.","bach y5dem. || Pour| travailler.","hajer bach y5dem. || Il a émigré| pour| travailler.","hajer 7it kanet lbiTala. || Il a émigré| parce qu’| il y avait| du chômage.","3la_9bel l5edma. || Pour| le travail.","7it kanet lbiTala. || Parce qu’| il y avait| du chômage."])
u.lecon(4,"Pourquoi partir ?","dire pourquoi on part, de quoi on rêve et ce qu’on a réussi.",(12,15),['bitala naja7 mirikan','kan7lem wata2i9'],"Repère men nhar et melli : depuis ce jour-là, quelque chose a changé.",'depuis-que-p-1 depuis-que-p-7 depuis-que-p-11',
 ("« Depuis qu’il a émigré » se dit :",["hadi hajer","ila hajer","men nhar hajer"],2,"men nhar, puis le verbe au passé."),'depuis-que',"Raconter le parcours de quelqu’un qui est parti.")
# 5
E(5,'qcm',C,'n:manquer','affixe',"ghadi ntwe77chek : tu vas me manquer.",p="ghadi_ntwe77chek a brahim. || Tu vas me manquer,|1,2 Brahim.",c=["Tu vas me manquer, Brahim.","Tu m’as manqué, Brahim.","Je ne vais pas te manquer, Brahim."],b=0)
E(5,'trou',"Compléter : mon meilleur ami",'3chir','vocabulaire',"3chir : l’ami le plus proche.",p="3chiri hajer l3am lli_fat. || Mon meilleur ami| a émigré|2,3 l’année dernière.",s=0,d=['chanTti','rrjou3'])
E(5,'transformation',"Même phrase, mais au pluriel : « nous »",'n:manquer','personne',"twe77echna, « … nous manque ».",p="twe77echt lmeghrib. ||1 Le Maroc |0me manque.",r=["twe77echna lmeghrib. ||1 Le Maroc |0nous manque."])
E(5,'ordre',O,'3ounsouriya','ordre',"Le nom, kayna, puis le lieu.",p="l3ounSouriya kayna f koul blaSa. || Le racisme| existe|2,3,4 partout.",o=[[1,0,2,3,4],[2,3,4,1,0]])
E(5,'association',A,'chanta 3chir 3ounsouriya m3a-ssalama mouwatin','vocabulaire',"m3a ssalama : à celui qui part.",a=[('chanta','valise, sac'),('3chir','ami proche, meilleur ami'),('3ounsouriya','racisme'),('m3a-ssalama','au revoir'),('mouwatin','citoyen')])
E(5,'trou',"Compléter : ma valise",'chanta','affixe',"chanTa, puis -ti : chanTti.",p="chanTti t9ila. || Ma valise| est lourde.",s=0,d=['jdouri','bladi'])
E(5,'conjugaison',"Conjuguer « émigrer » au futur, avec « je »",'hajer/futur','temps',"Le futur : ghadi, puis nhajer.",v=('hajer','futur','1s','affirmatif'),p="ghadi_nhajer m3a mrati. || Je vais émigrer| avec| ma femme.")
E(5,'saisie',W,'chanta','accord',"chchanTa est féminin : t9ila.",e="Dis que la valise est trop lourde. (lourde : t9ila)",r=["chchanTa t9ila bezzaf. || La valise| est|2 trop |1lourde.","had chchanTa t9ila bezzaf. || Cette| valise| est|3 trop |2lourde.","lbaliza t9ila bezzaf. || La valise| est|2 trop |1lourde."])
E(5,'saisie',W,'n:manquer m3a-ssalama','affixe',"ghadi, puis ntwe77ech et -ek : ntwe77chek.",e="À l’aéroport, dis à un ami : « Au revoir, tu vas me manquer. » (tu vas me manquer : ghadi ntwe77chek)",r=["m3a_ssalama, ghadi_ntwe77chek. || Au revoir,| tu vas me manquer.","bslama, ghadi_ntwe77chek. || Au revoir,| tu vas me manquer.","m3a_ssalama a sa7bi, ghadi_ntwe77chek. || Au revoir,|1,2 mon ami,| tu vas me manquer.","m3a_ssalama, ghadi_ntwe77chek bezzaf. || Au revoir,| tu vas|2 beaucoup |1me manquer."])
E(5,'replique',Q,'m3a-ssalama n:manquer','vocabulaire',"Au départ : souhaiter un bon voyage, garder le lien.",x="Ta voisine part demain vivre au Canada, sa valise est prête. Tu viens lui dire au revoir.",c=[("chanTti t9ila. || Ma valise| est lourde.",False,"C’est elle qui part, pas toi."),("m3a_ssalama! 3eyyTi lina melli tweSli. || Au revoir !|1,2 Appelle-nous| quand| tu arriveras.",True,"Oui : un au revoir, et le lien continue."),("3lach rje3ti? || Pourquoi| es-tu revenue ?",False,"Elle n’est pas encore partie !")])
E(5,'saisie',R,'n:ne-pas-savoir-si','vocabulaire',"ma 3reftch wach, puis le verbe court.",e="On te demande : « wach ghadi tb9a hna? » Réponds : « Je ne sais pas si je reste ou si je rentre. » (je reste : nb9a ; je rentre : nrje3)",r=["ma_3reftch wach nb9a wella nrje3. || Je ne sais pas| si| je reste| ou si| je rentre.","mazal ma_3reftch wach nb9a wella nrje3. ||1 Je ne sais pas|0 encore| si| je reste| ou si| je rentre.","ma_kan3refch wach nb9a wella nrje3. || Je ne sais pas| si| je reste| ou si| je rentre.","ma_3reftch, nb9a wella nrje3. || Je ne sais pas :| je reste| ou| je rentre."])
u.lecon(5,"La valise est prête","dire au revoir à quelqu’un qui part, et parler de son retour.",(16,19),['chanta 3chir','3ounsouriya m3a-ssalama'],"Repère les trois idées de l’unité : men nhar, twe77echt et wach… wella….",'depuis-que-p-2 manquer-p-6 ne-pas-savoir-si-p-1',
 ("Pour dire « Tu vas me manquer » :",["ghadi ntwe77chek","ghadi ttwe77echni","twe77echtini"],0,"ghadi, le verbe avec « je », puis -ek pour « toi »."),'manquer',"Dire au revoir à quelqu’un qui part.",True)
ec=u.ec
for r,t in [
(2724,"awwel ri7la liya l berra! ||0,2 Mon premier|1 voyage|3,4 à l’étranger !"),
(2819,"7na berra! || Nous sommes| à l’étranger !"),
(12051,"ma_3emmrek ma safarti berra? ||0,1 Tu n’as jamais|2 voyagé| à l’étranger ?"),
(3811,"5aSSek t9ra ktab: lmouhajirin. || Tu dois| lire| un livre :| « Les Immigrés »."),
(8123,"ghanhajer. || Je vais émigrer."),
(8125,"bghit nhajer. || Je veux| émigrer."),
(1129,"kantmenna lik, w l lmadam, ri7la sa3ida. || Je souhaite,|1 à toi| et| à| ta femme,|5 un |6bon |5voyage."),
(2652,"kantmenna lik ri7la zwina l ddar. ||0,1 Je te souhaite|3 un bon|2 voyage| jusqu’à| la maison."),
(1251,"TTiyyara ghat9elle3 m3a l5emsa. || L’avion| va décoller| à| cinq heures."),
(5455,"rah 9ell3na, w nta ga3 ma redditi lbal. ||0,1 Nous avons décollé,| et| toi,|5,6 tu n’as|4 même pas|5,6,7 fait attention."),
(175,"wa tkerfeSt b_lm39oul bach nfhem ach 5aSSni ndir. || Eh,| j’ai|2 vraiment |1galéré| pour| comprendre| ce que| je dois| faire."),
(12364,"chnou akbar 3a2i9 wajehtih f 7yatek? || Quel est| le plus grand| obstacle| que tu as affronté| dans| ta vie ?"),
(9174,"kan3ich f Sbanya{en_Espagne#nom@b1-59-sbanya=إسبانيا}. || Je vis| en| Espagne."),
(9175,"kan3ich f TTalyan. || Je vis| en| Italie."),
(7097,"kat3jebni TTalyan. ||1 L’Italie |0me plaît."),
(673,"ma_z3emtch nsewwlou. || Je n’ai pas osé| lui demander."),
(1076,"w ghedda ghadi_nl9aw TTri9 dyal rrjou3. || Et| demain,| nous trouverons| le chemin| du| retour."),
(2732,"wach fl5er tfara9ti m3a sa7bek? || Est-ce que| finalement| tu t’es séparée| de| ton ami ?"),
(507,"reddou lbal, rah kaynin jjdour finma mchitou. ||0,1 Faites attention,|2,3 il y a| des racines| partout où| vous allez."),
(11614,"nnaja7 dyalou ferre7 walidih. ||1 Sa |0réussite| a réjoui| ses parents."),
(3854,"ghadi_y5eSSek dima tkteb rasa2il{lettres,_mot_soigné#nom-=رسائل}, w tsni wata2i9… || Il te faudra| toujours| écrire| des lettres,| et| signer| des documents…"),
(2526,"bghit nSifeT hadchi l lmirikan. || Je veux| envoyer| cela| aux| États-Unis."),
(9176,"ana msafer l lmirikan. || Je| pars| aux| États-Unis."),
(7469,"kan7lem bik. || Je rêve| de toi."),
(1805,"men 7e99i n7lem, wella la? ||0,1 J’ai le droit| de rêver,| ou| non ?"),
(12223,"kifach t9der tweSSef ssfer lli kat7lem bih? || Comment| peux-tu| décrire| le voyage|4,6 dont|5 tu rêves ?"),
(9083,"chchanTa dyalou katban t9ila. ||1 Son |0sac| a l’air| lourd."),
(4984,"3endi chanTa 3amra b dakchi lli katbghi takoul. || J’ai| une valise| pleine| de| ce| qu’|6 elle aime| manger."),
(4435,"m3a_ssalama! || Au revoir !"),
(1415,"msafer 3la_wedd l5edma wella 3ouTla? || Tu voyages| pour| le travail| ou| les vacances ?"),
(7078,"twe77echt jeddi. ||1 Mon grand-père |0me manque."),
(8862,"ghadi_ntwe77ech Tyabek. ||1 Ta cuisine |0va me manquer."),
(10990,"twe77echt familti. ||1 Ma famille |0me manque."),
(11373,"twe77echt mdinti. ||1 Ma ville |0me manque."),
(11433,"twe77echt 3chiri. ||1 Mon meilleur ami |0me manque."),
(8861,"wach ma_twe77echtich lmakla dyal ddar? || Est-ce que|2 la cuisine| de| la maison|1 ne te manque pas ?"),
(9186,"t7ewwel l 2ourouppa. || Il est parti vivre| en| Europe."),
(8454,"safer l 2ourouppa. || Il a voyagé| en| Europe."),
(58,"ma_ttreddedch trje3 3endi. || N’hésite pas à| revenir| me voir."),
(3532,"yallah rje3t men l3ouTla dyali. || Je viens de| rentrer| de|4 mes |3vacances."),
(9204,"9rib ghadi_yrje3. || Bientôt| il va rentrer."),
(9216,"houwa tweld f 2ifri9ya. || Il| est né| en| Afrique."),
(6816,"3emmrek mchiti l fransa? || Tu es déjà| allé| en| France ?"),
(5296,"wach kat3ich b3id 3la hna? || Est-ce que| tu vis| loin| d’|ici ?"),
(6794,"wach 3endek ddar f lmeghrib? || Est-ce que| tu as| une maison| au| Maroc ?"),
(888,"ana meghribi. || Je suis| marocain."),
(6628,"ana meghribiya. || Je suis| marocaine."),
(12134,"kayt3ellem wa7ed llougha jdida. || Il apprend| une| langue| nouvelle."),
]: ec(r,t)

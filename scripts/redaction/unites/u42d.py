from u42c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:s-excuser bel3ani','vocabulaire',"bel3ani : « exprès ». Avec ma…ch, on dit qu’on ne l’a pas voulu.",p="smou7at, ma_dertouch bel3ani. || Désolé,| je ne l’ai pas fait| exprès.",c=["Désolé, je ne l’ai pas fait exprès.","Désolé, je ne l’ai pas encore fait.","Pardon, je ne le ferai pas."],b=0)
E(1,'trou',"Compléter : pardonne-moi, à une femme",'n:s-excuser','accord',"À une femme : sem7i. À un homme : sme7.",p="sem7i liya, a salma. || 0,1Pardonne-moi,|-|3 Salma.",s=0,d=['sme7','sem7ou'])
E(1,'transformation',"Adam parle. Faire dire la même chose à Salma",'m3esseb ghdban','accord',"Au féminin : m3eSSba.",p="ana machi m3eSSeb, ana ghir 3eyyan. || Moi,| je ne suis pas| énervé,| je suis| juste| fatigué.",r=["ana machi m3eSSba, ana ghir 3eyyana. || Moi,| je ne suis pas| énervée,| je suis| juste| fatiguée.","machi m3eSSba, ghir 3eyyana. || Je ne suis pas| énervée,| juste| fatiguée.","ana machi m3eSSba, ghir 3eyyana. || Moi,| je ne suis pas| énervée,| juste| fatiguée."])
E(1,'ordre',O,'n:s-excuser','ordre',"L’excuse d’abord, l’explication ensuite.",p="sme7{pardonne} liya, ghleTt f nnemra. || 0,1Pardonne-moi,| je me suis trompé| de| numéro.",o=[[2,3,4,0,1]])
E(1,'trou',"Compléter : je me suis trompé",'ghlett','personne',"« Je » au passé : ghleTt. ghleTti est « tu t’es trompé ».",p="3endek l7e99, ghleTt. || Tu as| raison,| je me suis trompé.",s=2,d=['ghleTti','ghleT'])
E(1,'association',"Relier chaque mot à son sens",'smou7at ghlett bel3ani m3esseb kanberzet','vocabulaire',"ghleTt parle d’une erreur ; bel3ani, d’une intention.",a=[('smou7at','désolé'),('ghlett','je me suis trompé'),('bel3ani','exprès'),('m3esseb','énervé'),('kanberzet','je dérange')])
E(1,'trou',"Compléter : fâché contre moi",'ghdban','vocabulaire',"ghDban est suivi de 3la : ghDban 3liya.",p="wach nta ghDban 3liya? || Est-ce que| tu es| fâché| contre moi ?",s=3,d=['liya','fiya'])
E(1,'saisie',W,'n:s-excuser smou7at','vocabulaire',"smou7at ou sme7 liya, puis nsit.",e="Dis à un ami que tu es désolé et que tu as oublié.",r=["smou7at, nsit. || Désolé,| j’ai oublié.","smou7at nsit. || Désolé,| j’ai oublié.","sme7{pardonne} liya, nsit. || 0,1Pardonne-moi,| j’ai oublié.","sme7{pardonne} liya nsit. || 0,1Pardonne-moi,| j’ai oublié.","kan3tader, nsit. || Je m’excuse,| j’ai oublié."])
E(1,'saisie',W,'n:s-excuser bel3ani','negation',"ma dertouch, puis bel3ani. ma kountch 9aSed dit la même idée.",e="Dis que tu ne l’as pas fait exprès.",r=["ma_dertouch bel3ani. || Je ne l’ai pas fait| exprès.","ma_derthach bel3ani. || Je ne l’ai pas fait| exprès.","ma_kountch_9aSed. || Je ne l’ai pas fait exprès."])
E(1,'replique',Q,'n:s-excuser kanberzet','vocabulaire',"On s’excuse en disant ce qu’on a fait : berzeTtek.",x="Il est tard. Tu téléphones à un ami, et tu comprends qu’il dormait.",c=[("sme7{pardonne} liya, berzeTtek. || 0,1Pardon,| je t’ai dérangé.",True,"Oui : une excuse courte et claire."),("3lach katn3es? || Pourquoi| dors-tu ?",False,"C’est toi qui l’as réveillé."),("ma_dert walou. || Je n’ai|1 rien |0fait.",False,"Tu l’as réveillé : une excuse serait mieux.")])
E(1,'saisie',R,'n:s-excuser','vocabulaire',"Une excuse, puis la raison : kan zz7am.",e="Un ami te dit : « 3lach t3eTTelti? » Excuse-toi : il y avait des embouteillages. (il y avait des embouteillages : kan zz7am)",r=["sme7{pardonne} liya, kan zz7am. || 0,1Pardonne-moi,| il y avait| des embouteillages.","smou7at, kan zz7am. || Désolé,| il y avait| des embouteillages.","smou7at, kan bezzaf d zz7am. || Désolé,| il y avait| beaucoup| d’|embouteillages.","sme7{pardonne} liya, kan bezzaf d zz7am. || 0,1Pardonne-moi,| il y avait| beaucoup| d’|embouteillages.","smou7at, 7it kan zz7am. || Désolé,| c’est parce qu’|il y avait| des embouteillages."])
u.lecon(1,"Désolé, j’ai oublié","m’excuser et dire que je ne l’ai pas fait exprès.",(0,4),['smou7at ghlett bel3ani','m3esseb ghdban kanberzet'],"Repère l’excuse, puis l’explication qui la suit.",'s-excuser-p-1 s-excuser-p-2 s-excuser-p-4',
 ("À une femme, « pardonne-moi » se dit :",["sme7 liya","sem7i liya","sem7ou liya"],1,"À une femme, l’ordre prend -i : sem7i liya."),'s-excuser',"T’excuser d’un retard.")
# 2
E(2,'qcm',C,'n:double-complement','ordre',"verbe + chose + personne : redd + ou + liya.",p="reddou liya, 3afak. || 0,1Rends-le-moi,| s’il te plaît.",c=["Réponds-moi, s’il te plaît.","Rends-le-moi, s’il te plaît.","Rends-la-lui, s’il te plaît."],b=1)
E(2,'trou',"Compléter : dis-la-lui, à elle",'n:double-complement','personne',"À elle : liha. À lui : lih.",p="hadi hiya l7a9i9a. goulha liha. || 0,1C’est|2 la vérité.|3,4 Dis-la-lui, à elle.",s=4,d=['lih','lihoum'])
E(2,'transformation',"Remplacer « le livre » par un pronom",'n:double-complement','ordre',"La chose se colle au verbe, la personne reste après : jibou liya.",p="jib liya lktab. || 0,1Apporte-moi|2 le livre.",r=["jibou liya. || 0,1Apporte-le-moi."])
E(2,'ordre',O,'n:double-complement chre7','ordre',"D’abord la personne qui explique, puis verbe + chose + personne.",p="karim chre7ha{a_expliqué} liya mezyan. || Karim|2 me l’a |3bien |1expliquée.",o=[[1,2,0,3]])
E(2,'trou',"Compléter : je l’ai donné (le livre)",'n:double-complement','ordre',"3Titou : « je l’ai donné ». 3Titha : « je l’ai donnée ».",p="lktab? 3Titou l hajar. || Le livre ?| Je l’ai donné| à| Hajar.",s=1,d=['3Titha','3Tithoum'])
E(2,'association',"Relier chaque mot à son sens",'chre7 t3essebt tle3-liya-ddemm sebb keddab 7tiram','vocabulaire',"Tle3 liya ddemm : mot à mot, « le sang m’est monté ».",a=[('chre7','explique'),('t3essebt','je me suis énervé'),('tle3-liya-ddemm','j’ai vu rouge'),('sebb','il a insulté'),('keddab','menteur')])
E(2,'conjugaison',"Conjuguer « pardonner » au passé, avec « elle »",'sme7/passe','personne',"« Elle » : sem7at.",v=('sme7','passe','3sf','affirmatif'),p="salma sem7at lih. || Salma|1,2 lui a pardonné.")
E(2,'saisie',W,'n:double-complement','ordre',"« Donner » à l’ordre : 3Ti. Après une voyelle, « le » est -h : 3Tih.",e="Ton ami a ton livre. Dis-lui : « Donne-le-moi, s’il te plaît. »",r=["3Tih liya, 3afak. || 0,1Donne-le-moi,| s’il te plaît.","3Tih liya 3afak. || 0,1Donne-le-moi,| s’il te plaît.","3afak, 3Tih liya. || S’il te plaît,|1,2 donne-le-moi.","3Tih liya, llah_y5ellik. || 0,1Donne-le-moi,| s’il te plaît.","reddou liya, 3afak. || 0,1Rends-le-moi,| s’il te plaît.","3afak, reddou liya. || S’il te plaît,|1,2 rends-le-moi."])
E(2,'saisie',W,'n:double-complement','ordre',"ghadi njib + -ou + lik.",e="Tu as le livre d’un ami. Dis : « Je te l’apporterai demain. »",r=["ghadi_njibou lik ghedda. || 0,1Je te l’apporterai| demain.","ghedda ghadi_njibou lik. || Demain,|1,2 je te l’apporterai.","njibou lik ghedda. || 0,1Je te l’apporte| demain.","ana ghadi_njibou lik ghedda. || Moi,|1,2 je te l’apporterai| demain."])
E(2,'replique',Q,'t3essebt sebb','vocabulaire',"Raconter une dispute sans l’aggraver : dire ce qu’on a ressenti.",x="Un ami te demande pourquoi tu t’es disputé avec ton collègue.",c=[("gal kelma 5ayba, w Tle3_liya_ddemm. || Il a dit|2 une mauvaise |1parole,|3 et| j’ai vu rouge.",True,"Oui : tu expliques ce qui s’est passé et ta réaction."),("msam7ek! || Je te pardonne !",False,"Ton ami n’a rien fait."),("ma_ghadich_n3awedha. || Je ne recommencerai pas.",False,"Il te demande ce qui s’est passé.")])
E(2,'saisie',R,'n:double-complement','ordre',"3Tit + -ou + lih. À une femme : liha.",e="On te demande : « fin lktab dyal karim? » Réponds que tu le lui as donné hier.",r=["3Titou lih lbare7. || 0,1Je le lui ai donné| hier.","lbare7 3Titou lih. || Hier,|1,2 je le lui ai donné.","ana 3Titou lih lbare7. || Moi,|1,2 je le lui ai donné| hier.","3Titou l karim lbare7. || Je l’ai donné| à| Karim| hier.","redditou lih lbare7. || 0,1Je le lui ai rendu| hier."])
u.lecon(2,"Rends-le-moi !","dire « donne-le-moi » et « je te l’apporterai ».",(5,8),['sme7 chre7 t3essebt','tle3-liya-ddemm sebb keddab 7tiram'],"Dans chaque phrase, trouve la chose, puis la personne.",'double-complement-p-1 double-complement-p-3 double-complement-p-7',
 ("« Donne-le-moi » se dit :",["3Tih liya","3Tini ou","liya 3Tih"],0,"Verbe, chose, personne : 3Ti + h + liya."),'double-complement',"Réclamer un objet que tu as prêté.")
# 3
E(3,'qcm',C,'n:reprocher','temps',"kan 5aSSek : « tu aurais dû ». 5aSSek seul : « tu dois ».",p="kan_5aSSek tgoulha liya. || Tu aurais dû|1,2 me le dire.",c=["Tu dois me le dire.","Tu aurais dû me le dire.","Tu me l’avais dit."],b=1)
E(3,'trou',"Compléter : tu aurais dû",'n:reprocher','temps',"Au passé, on ajoute kan : kan 5aSSek.",p="kan_5aSSek t3eyyeT liya lbare7. || Tu aurais dû|1,2 m’appeler| hier.",s=0,d=['5aSSek','kan_5aSSni'])
E(3,'transformation',"Dire que c’était une erreur : « tu n’aurais pas dû… »",'n:reprocher','negation',"La négation entoure kan : ma kanch 5aSSek.",p="kan_5aSSek tgoul hadchi. || Tu aurais dû| dire| ça.",r=["ma_kanch_5aSSek tgoul hadchi. || Tu n’aurais pas dû| dire| ça."])
E(3,'ordre',O,'n:reprocher','ordre',"Le reproche, puis le moment.",p="kan_5aSSek tsewwelni 9bel. || Tu aurais dû| me demander| avant.",o=[[2,0,1]])
E(3,'trou',"Compléter : ne m’en veux pas",'ma-tloumnich','vocabulaire',"ma tloumnich : mot à mot, « ne me blâme pas ».",p="ma_tloumnich, ma_kountch 3aref. || Ne m’en veux pas,| je ne| savais pas.",s=0,d=['ma_t3eSSebch','ma_sebbitouch'])
E(3,'association',"Relier chaque mot à son sens",'m5asem moul-lfalta rasou-9ase7 7essas ghalet','vocabulaire',"rasou 9aSe7 : mot à mot, « sa tête est dure ».",a=[('m5asem','fâché avec, brouillé'),('moul-lfalta','le fautif'),('rasou-9ase7','il est têtu'),('7essas','sensible, susceptible'),('ghalet','qui a tort')])
E(3,'trou',"Compléter : fâchés",'m5asem','accord',"Ils sont deux : m5aSmin.",p="karim w salma m5aSmin. || Karim| et| Salma| sont fâchés.",s=3,d=['m5aSem','m5aSma'])
E(3,'saisie',W,'n:reprocher','temps',"kan 5aSSek, puis t3eyyeT liya.",e="Dis à un ami : « Tu aurais dû m’appeler. »",r=["kan_5aSSek t3eyyeT liya. || Tu aurais dû|1,2 m’appeler.","kan_5aSSek tkellemni. || Tu aurais dû| m’appeler."])
E(3,'saisie',W,'n:reprocher','negation',"ma kanch 5aSSni, puis nt3eSSeb.",e="Reconnais ton erreur : « Je n’aurais pas dû m’énerver. »",r=["ma_kanch_5aSSni nt3eSSeb. || Je n’aurais pas dû| m’énerver.","ana ma_kanch_5aSSni nt3eSSeb. || Moi,| je n’aurais pas dû| m’énerver.","ma_kanch_5aSSni nt3eSSeb 3lik. || Je n’aurais pas dû| m’énerver| contre toi.","ma_kanch_5aSSni nt9elle9. || Je n’aurais pas dû| m’énerver."])
E(3,'replique',Q,'moul-lfalta ghalet','vocabulaire',"Reconnaître sa part calme la dispute.",x="Deux amis se disputent à cause de toi : tu avais donné la mauvaise heure à l’un d’eux.",c=[("ntouma bjouj m5aSmin! || Vous| tous les deux,| vous êtes fâchés !",False,"Tu constates la dispute sans l’arrêter."),("ana moul_lfalTa, ghleTt f lwe9t. || C’est moi| le fautif,| je me suis trompé| d’|heure.",True,"Oui : tu assumes ton erreur."),("nta 7essas! || Toi,| tu es susceptible !",False,"Tu blâmes quelqu’un d’autre.")])
E(3,'saisie',R,'n:reprocher','vocabulaire',"3endek l7e99, puis ta part de l’erreur.",e="Un ami te dit : « 3lach ma goultihach liya? » Réponds qu’il a raison et que tu t’es trompé.",r=["3endek l7e99, ghleTt. || Tu as| raison,| je me suis trompé.","3endek l7e99, ana lli ghleTt. || Tu as| raison,| c’est moi| qui| me suis trompé.","3endek l7e99, ana ghleTt. || Tu as| raison,| moi,| je me suis trompé.","3endek l7e99 ghleTt. || Tu as| raison,| je me suis trompé.","3endek l7e99, ana ghaleT. || Tu as| raison,| j’|ai tort."])
u.lecon(3,"Tu aurais dû me le dire","faire un reproche sans casser la relation.",(9,12),['m5asem moul-lfalta ma-tloumnich','rasou-9ase7 7essas ghalet'],"Compare 5aSSek et kan 5aSSek : qu’est-ce qui change ?",'reprocher-p-1 reprocher-p-2 reprocher-p-5',
 ("« Tu n’aurais pas dû dire ça » se dit :",["ma 5aSSekch tgoul hadchi","ma kanch 5aSSek tgoul hadchi","kan 5aSSek tgoul hadchi"],1,"Au passé, la négation entoure kan : ma kanch 5aSSek."),'reprocher',"Dire à un ami ce qui ne t’a pas plu.")
# 4
E(4,'qcm',C,'tsale7','vocabulaire',"tSale7 m3a : « se réconcilier avec ».",p="tSale7t m3a Sa7bi. || Je me suis réconcilié| avec| mon ami.",c=["Je me suis disputé avec mon ami.","J’ai aidé mon ami.","Je me suis réconcilié avec mon ami."],b=2)
E(4,'trou',"Compléter : ils se sont réconciliés",'tsale7','personne',"« Ils » : tSal7ou.",p="karim w salma tSal7ou. || Karim| et| Salma| se sont réconciliés.",s=3,d=['tSale7t','tSal7at'])
E(4,'transformation',"Remplacer « la photo » par un pronom",'n:double-complement','ordre',"tSwira est féminin : le pronom est -ha.",p="werri liya ttSwira. || 0,1Montre-moi|2 la photo.",r=["werriha liya. || 0,1Montre-la-moi."])
E(4,'ordre',O,'kan3taref','ordre',"L’aveu, puis ana lli…",p="kan3taref, ana lli ghleTt. || Je l’avoue,| c’est moi| qui| me suis trompé.",o=[[1,2,3,0]])
E(4,'conjugaison',"Conjuguer « se réconcilier » au passé, avec « vous »",'tsale7/passe','personne',"« Vous » : tSale7tou.",v=('tsale7','passe','2p','affirmatif'),p="wach tSale7tou? || Est-ce que| vous vous êtes réconciliés ?")
E(4,'association',"Relier chaque mot à son sens",'3enne9 kan3taref kant9ebbel 3ala9a se7ba','vocabulaire',"Se7ba vient de Sa7eb, « ami ».",a=[('3enne9','serre dans tes bras'),('kan3taref','je reconnais, j’avoue'),('kant9ebbel','j’accepte'),('3ala9a','relation'),('se7ba','amitié')])
E(4,'trou',"Compléter : je plaisante",'ghir-kande7ek','vocabulaire',"ghir kanDe7ek désamorce une remarque mal comprise.",p="ma_t9elle9ch, ghir_kanDe7ek! || Ne te fâche pas,| je plaisante !",s=1,d=['Tle3_liya_ddemm','rasek_9aSe7'])
E(4,'saisie',W,'tsale7','personne',"tSale7na : « nous nous sommes réconciliés ».",e="Dis que toi et ton frère, vous vous êtes réconciliés. (« Mon frère et moi » : ana w 5ouya)",r=["ana w 5ouya tSale7na. || Moi| et| mon frère,| nous nous sommes réconciliés.","tSale7t m3a 5ouya. || Je me suis réconcilié| avec| mon frère.","tSale7na, ana w 5ouya. || Nous nous sommes réconciliés,| moi| et| mon frère.","ana tSale7t m3a 5ouya. || Moi,| je me suis réconcilié| avec| mon frère.","ana w 5ouya, tSale7na. || Moi| et| mon frère,| nous nous sommes réconciliés."])
E(4,'saisie',W,'n:double-complement chre7','ordre',"chre7 + -ha + liya. « Explique-moi » seul : chre7 liya.",e="Ton ami parle d’une règle (l9a3ida, féminin). Dis-lui : « Explique-la-moi, s’il te plaît. »",r=["chre7ha liya, 3afak. || 0,1Explique-la-moi,| s’il te plaît.","chre7ha liya 3afak. || 0,1Explique-la-moi,| s’il te plaît.","3afak, chre7ha liya. || S’il te plaît,|1,2 explique-la-moi.","chre7ha liya, llah_y5ellik. || 0,1Explique-la-moi,| s’il te plaît."])
E(4,'replique',Q,'ghir-kande7ek','vocabulaire',"Dire qu’on plaisantait, puis s’excuser.",x="Tu fais une blague sur la voiture d’un ami. Il a l’air vexé.",c=[("sme7{pardonne} liya, ghir_kanDe7ek. || 0,1Pardonne-moi,| je plaisante.",True,"Oui : une excuse et une explication."),("nta keddab. || Toi,| tu es un menteur.",False,"C’est une insulte de plus."),("5aSSek tt9ebbel. || Tu dois| accepter.",False,"Cela ne s’excuse pas : ton ami est vexé.")])
E(4,'saisie',R,'tsale7','personne',"lla, puis tSale7na.",e="On te demande : « wach mazal m5aSmin, nta w karim? » Réponds que non, vous vous êtes réconciliés.",r=["lla, tSale7na. || Non,| nous nous sommes réconciliés.","lla, Safi, tSale7na. || Non,| c’est bon,| nous nous sommes réconciliés.","lla, tSale7t m3ah. || Non,| je me suis réconcilié| avec lui.","lla tSale7na. || Non,| nous nous sommes réconciliés.","lla, tSale7na lbare7. || Non,| nous nous sommes réconciliés| hier."])
u.lecon(4,"On se réconcilie ?","reconnaître une erreur et me réconcilier.",(13,15),['tsale7 3enne9 kan3taref','kant9ebbel 3ala9a se7ba ghir-kande7ek'],"Repère la petite fin collée au verbe : -ou, -ha ou -h.",'double-complement-p-2 double-complement-p-6 double-complement-p-9',
 ("« Montre-la-moi » (la photo) se dit :",["werrih liya","werriha liya","werrini ha"],1,"tSwira est féminin : werriha, puis liya."),'double-complement',"Raconter une réconciliation.")
# 5
E(5,'qcm',C,'msame7 n:s-excuser','vocabulaire',"msam7ek : « je te pardonne ».",p="Safi, ana msam7ek. || C’est bon,|1,2 je te pardonne.",c=["C’est fini entre nous.","C’est bon, je te pardonne.","Arrête, pardonne-moi."],b=1)
E(5,'trou',"Compléter : tu te moques de moi",'katfella','vocabulaire',"katfella 3la : « se moquer de ».",p="wach katfella 3liya? || Est-ce que| tu te moques| de moi ?",s=2,d=['liya','3lih'])
E(5,'transformation',"Passer d’un homme à une femme",'7nin','accord',"Au féminin : 7nina, rasha 9aSe7.",p="houwa 7nin, walakin rasou_9aSe7. || Il| est tendre,| mais| il est têtu.",r=["hiya 7nina, walakin rasha_9aSe7. || Elle| est tendre,| mais| elle est têtue."])
E(5,'ordre',O,'tfahemna','ordre',"On parle d’abord, on se met d’accord ensuite.",p="hDerna bezzaf, w flle5er tfahemna. || Nous avons |1beaucoup |0parlé,|2 et| finalement,| nous nous sommes mis d’accord.",o=[])
E(5,'trou',"Compléter : tu as été injuste avec moi",'dlemtini','personne',"Dlemtini : « tu m’as fait du tort ».",p="ma_dert walou. Dlemtini! || Je n’ai|1 rien |0fait.|2 Tu as été injuste avec moi !",s=2,d=['Dlemtek','msam7ek'])
E(5,'association',"Relier chaque mot à son sens",'3ib 7nin msame7 dlemtini tfahemna','vocabulaire',"msame7 vient de la même famille que sme7.",a=[('3ib','honte, cela ne se fait pas'),('7nin','tendre, gentil'),('msame7','qui pardonne'),('dlemtini','tu as été injuste avec moi'),('tfahemna','nous nous sommes mis d’accord')])
E(5,'conjugaison',"Conjuguer « pardonner » au futur, avec « tu », à un homme",'sme7/futur','personne',"« Tu » : ghadi tsme7. À une femme : ghadi tsem7i.",v=('sme7','futur','2sm','affirmatif'),p="wach ghadi_tsme7{tu_vas_pardonner} liya? || Est-ce que|1,2 tu vas me pardonner ?")
E(5,'saisie',W,'n:s-excuser','vocabulaire',"kanwa3dek, « je te le promets », puis ma ghadich n3awedha.",e="Dis : « Je ne recommencerai pas, je te le promets. »",r=["ma_ghadich_n3awedha, kanwa3dek. || Je ne recommencerai pas,| je te le promets.","kanwa3dek, ma_ghadich_n3awedha. || Je te le promets,| je ne recommencerai pas.","ma_ghadich_n3awedha kanwa3dek. || Je ne recommencerai pas,| je te le promets."])
E(5,'saisie',W,'msame7 sme7','vocabulaire',"ana msam7ek, ou sme7t lik.",e="Un ami s’excuse. Dis-lui : « C’est bon, je te pardonne. »",r=["Safi, sme7t lik. || C’est bon,|1,2 je te pardonne.","Safi, ana msam7ek. || C’est bon,|1,2 je te pardonne.","Safi, msam7ek. || C’est bon,| je te pardonne.","Safi, ana msam7ak. || C’est bon,|1,2 je te pardonne.","Safi, ana sme7t lik. || C’est bon,| moi,|2,3 je te pardonne.","ma3lich, sme7t lik. || Ce n’est pas grave,|1,2 je te pardonne."])
E(5,'replique',Q,'n:s-excuser tfahemna','vocabulaire',"Pour clore une dispute : s’accorder et passer à autre chose.",x="Ton amie te dit : « sme7 liya, ana lli ghleTt. » Tu veux tourner la page.",c=[("Dlemtini, ma_ghadich nsme7 lik! || Tu as été injuste avec moi,|1,2,3 je ne te pardonnerai pas !",False,"Tu voulais tourner la page."),("Safi, msam7ek. yallah, nchrebou 9ahwa! || C’est bon,| je te pardonne.| Allez,| allons boire| un café !",True,"Oui : le pardon, puis un geste."),("chkoun moul_lfalTa? || Qui est| le fautif ?",False,"Elle vient de reconnaître son erreur.")])
E(5,'saisie',R,'n:s-excuser n:reprocher','vocabulaire',"Une excuse, puis ce que tu aurais dû faire, si tu veux.",e="Une amie te dit : « tsennitek sa3a lbare7! » Excuse-toi et dis que tu as oublié. (À une femme !)",r=["sem7i liya, nsit. || 0,1Pardonne-moi,| j’ai oublié.","smou7at, nsit. || Désolé,| j’ai oublié.","sem7i liya nsit. || 0,1Pardonne-moi,| j’ai oublié.","sem7i liya, nsit. kan_5aSSni n3eyyeT lik. || 0,1Pardonne-moi,| j’ai oublié.| J’aurais dû|4,5 t’appeler.","smou7at, nsit. ma_ghadich_n3awedha. || Désolé,| j’ai oublié.| Je ne recommencerai pas."])
u.lecon(5,"C’est oublié","pardonner et tourner la page.",(16,19),['3ib 7nin msame7','dlemtini katfella tfahemna'],"Qui s’excuse, qui pardonne, et avec quels mots ?",'s-excuser-p-5 s-excuser-p-7 s-excuser-p-8',
 ("Que veut dire « sme7t lik » ?",["Je t’ai entendu","Je te pardonne","Excuse-moi"],1,"sme7 + l : pardonner à. « Je t’ai entendu » se dit sme3tek."),'s-excuser',"Clore une dispute avec un ami.",True)
u.defs('''
''')
ec=u.ec
for r,t in [
(182,"ah, ssmou7at. || Ah,| désolé."),
(186,"ah, smou7at. || Oh,| désolé."),
(617,"ghleTt. || Je me suis trompé."),
(11536,"ana lli ghleTt. || C’est moi| qui| me suis trompé."),
(1675,"3reft, walakin chkoun moul_lfalTa f hadchi? || Je sais,| mais| qui est| le responsable| de| ça ?"),
(1544,"wach katfella 3liya? || Est-ce que| tu te moques| de moi ?"),
(2049,"wach katfella? || Est-ce que| tu plaisantes ?"),
(9369,"kount ghir_kantfella m3ak. || 0,1Je plaisantais| avec toi."),
(2254,"ghir_kanDe7ek. || Je plaisante."),
(8200,"3ala9a samma. || Une relation| toxique."),
(12225,"kifach kat5elli SSe7ba dayma? || 0Comment|1 fais-tu pour que|2 l’amitié |1dure |3toujours ?"),
(11777,"ma_t3eSSebch! || Ne t’énerve pas !"),
(12170,"kifach nnas kaybeynou l7tiram l nnas lli kber mennhoum? || Comment| les gens| montrent-ils| le respect| aux| personnes| qui| sont plus âgées| qu’eux ?"),
(2163,"sme7{pardonne} liya. || 0,1Pardonne-moi."),
(2719,"sme7{pardonne} liya, Sedde3tek. || 0,1Pardon,| je t’ai dérangé."),
(6492,"sme7{pardonne} liya, fhemt ghalaT. || 0,1Pardonne-moi,| j’ai compris| de travers."),
(2296,"sme7{pardonne} liya, ma_sme3tch mezyan. || 0,1Pardon,| je n’ai pas |3bien |2entendu."),
(11558,"ma_dirch f balek, Safi, sme7t lik. || 0Ne te fais pas|1,2 de souci,| c’est bon,|4,5 je te pardonne."),
(9718,"sme7t lik. || 0,1Je te pardonne."),
(26,"hadchi koullou lghalaT dyalek. || 1Tout |0ça,|2,3 c’est ta faute."),
(3348,"ah, machi mouchkil, machi lghalaT dyalek! || Oh,| ce n’est pas| un problème,| ce n’est pas|5 ta |4faute !"),
(2981,"3lach lghalaT dyali? || Pourquoi| est-ce|2 ma |1faute ?"),
(7468,"lghalaT dyali. || 0,1C’est ma faute."),
(9303,"ma_derthach bel3ani. || Je ne l’ai pas fait| exprès."),
(9302,"bel3ani. || Exprès."),
(690,"ma_kanloumekch. || Je ne t’en veux pas."),
(9349,"baraka ma_tloum rasek. || Arrête|1,2 de te faire des reproches."),
(4334,"kan ghDban 3lik? || Il était| fâché| contre toi ?"),
(6630,"wach nti Tale3_lik_ddemm? || Est-ce que| tu| es en colère ?"),
(7147,"3eSSebtini. || Tu m’as énervé."),
(7151,"ma_t3eSSebnich. || Ne m’énerve pas."),
(8546,"kayban m3eSSeb. || Il a l’air| énervé."),
(9414,"kan m3eSSeb w kaysebb. || Il était| énervé| et| il insultait."),
(9578,"3afak, ma_t9elle9ch menni. || S’il te plaît,| ne te fâche pas| contre moi."),
(9772,"3eSSebha bezzaf. || Il l’a |1beaucoup |0énervée."),
(11537,"3afak, ma_tb9ach m9elle9 3liya. || S’il te plaît,| ne reste pas| fâché| contre moi."),
(5166,"ha houwa, daba n3Tih lik. || 0,1Le voilà,|2 maintenant,|3,4 je te le donne."),
(6018,"3afak, ghadi_n3Tih lik. || S’il te plaît,|1,2 je vais te le donner."),
(148,"daba nSifeTha lik we9temma kemlat. || 0,1,2Je te l’enverrai|3 dès qu’|elle sera finie."),
(2298,"jerreb tgoulha. || Essaie| de le dire."),
(6870,"kan_5aSSek tgoulha liya 9bel. || Tu aurais dû|1,2 me le dire| avant."),
(7670,"ma_kanch_5aSSek tdir hadchi. || Tu n’aurais pas dû| faire| ça."),
(7505,"ma_5aSSekch tgoul hadchi. || Tu ne dois pas| dire| ça."),
(2304,"3lach derti hadchi? || Pourquoi| as-tu fait| ça ?"),
(2303,"3lach katDe7ek? || Pourquoi| ris-tu ?"),
(7345,"3lach katghewwet? || Pourquoi| cries-tu ?"),
(7219,"nta keddab. || Toi,| tu es un menteur."),
(9761,"b9a{reste} 3end lkelma dyalek. || 0,1Tiens|3 ta |2parole."),
(7218,"Safi, kanwa3dek. || D’accord,| je te le promets."),
(7657,"nta 7essas bezzaf. || Toi,| tu es |2très |1sensible."),
(9291,"rasou_9aSe7. || Il est têtu."),
(7816,"3ib 3lik. || 0,1Tu devrais avoir honte."),
(4735,"ghir kount kanDe7ek! || 0,1,2Je plaisantais !"),
(9347,"wach katDe7ek 3liya? || Est-ce que| tu te moques| de moi ?"),
(4791,"wach ana mberzTek? || Est-ce que| je| te dérange ?"),
(171,"moumkin tchre7 chnou lli ma_fhemtich? || Peux-tu| expliquer| ce| que| tu n’as pas compris ?"),
(5340,"ma_cher7ouch 3lach? || Ils n’ont pas expliqué| pourquoi ?"),
(7894,"wach yemken tchre7 liya? || Est-ce que| tu peux|2,3 m’expliquer ?"),
(9764,"5aSSni nt9ebbel. || Je dois| accepter."),
(8106,"ma_bghach y3taref. || Il n’a pas voulu| avouer."),
(8484,"7tarem nnas lli kber mennek. || Respecte| les gens| qui| sont plus âgés| que toi."),
(2280,"nsa. || Oublie."),
(5182,"3lach ma_fekkertich f hadchi men 9bel? || Pourquoi| n’as-tu pas pensé|2,3 à ça|4,5 avant ?"),
(7428,"5da liya flousi. || 0,1Il m’a pris|2 mon argent."),
(7317,"3awed liya koulchi. || 0,1Raconte-moi| tout."),
(7609,"kaygoul liya koulchi. || 0,1Il me dit| tout."),
]: ec(r,t)

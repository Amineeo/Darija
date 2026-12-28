from u40c import *
def E(*a,**k):
    if 's' in k: k['seg']=k.pop('s')
    u.E(*a,**k)
C="Choisir la bonne traduction"; W="Écrire la phrase en darija"; R="Répondre en darija"; O="Remettre les mots dans l’ordre"; Q="Choisir la bonne réponse"
# 1
E(1,'qcm',C,'n:ila','vocabulaire',"ila + un verbe au passé pose une condition. « Quand » se dirait melli.",p="ila jiti bekri, ghadi_nmchiw l lb7er. || Si| tu viens| tôt,| nous irons| à| la mer.",c=["Quand tu es venu tôt, nous sommes allés à la mer.","Si tu viens tôt, nous irons à la mer.","Tu viens tôt parce que nous allons à la mer."],b=1)
E(1,'trou',"Compléter : si",'n:ila','vocabulaire',"La condition se dit ila. wach pose une question.",p="ila bghiti, n9der n3awnek. || Si| tu veux,| je peux| t’aider.",s=0,d=['wach','walakin'])
E(1,'transformation',"Mettre la condition au négatif",'n:ila','negation',"La négation entoure le verbe au passé : ma jach.",p="ila ja karim, ghadi_nmchi. || Si|2 Karim |1vient,|3 j’irai.",r=["ila ma_jach karim, ghadi_nmchi. || Si|2 Karim |1ne vient pas,|3 j’irai.","ila karim ma_jach, ghadi_nmchi. || Si| Karim| ne vient pas,| j’irai.","ghadi_nmchi ila ma_jach karim. || J’irai| si|3 Karim |2ne vient pas."])
E(1,'ordre',O,'n:ila','ordre',"D’abord la condition, puis la suite au futur.",p="ila rbe7t, ghadi_nchri Toumoubil. || Si| je gagne,| j’achèterai| une voiture.",o=[[2,3,0,1]])
E(1,'conjugaison',"Conjuguer « rester » au futur, avec « nous »",'b9a/futur','personne',"« Nous » : ghadi nb9aw, avec -w à la fin.",v=('b9a','futur','1p','affirmatif'),p="ila Ta7t chchta, ghadi_nb9aw f ddar. || S’|1,2il pleut,|3 nous resterons| à| la maison.")
E(1,'association',"Relier chaque mot à son sens",'mcha-l7al zreb llah-yesser ay kant5eyyel','vocabulaire',"mcha l7al : mot à mot, « le temps est parti ».",a=[('mcha-l7al','c’est trop tard'),('zreb','dépêche-toi'),('llah-yesser','bonne chance'),('ay','n’importe quel'),('kant5eyyel','j’imagine')])
E(1,'trou',"Compléter : si tu pars demain",'n:ila','temps',"Après ila, pour une condition à venir, le verbe est au passé : mchiti. katmchi décrit une habitude.",p="ila mchiti ghedda, 3eyyeT liya. || Si| tu pars| demain,|3,4 appelle-moi.",s=1,d=['mchit','katmchi'])
E(1,'saisie',W,'n:ila b9a/futur','temps',"ila Ta7t chchta, puis ghadi nb9a.",e="Dis que tu resteras à la maison s’il pleut.",r=["ila Ta7t chchta, ghadi_ngles f ddar. || S’|1,2il pleut,|3 je resterai| à| la maison.","ila Ta7t chchta, nb9a f ddar. || S’|1,2il pleut,|3 je reste| à| la maison.","ila Ta7t chchta, ghadi_nb9a f ddar. || S’|1,2il pleut,|3 je resterai| à| la maison.","ila Ta7t chchta ghadi_nb9a f ddar. || S’|1,2il pleut,|3 je resterai| à| la maison.","ghadi_nb9a f ddar ila Ta7t chchta. || Je resterai| à| la maison| s’|4,5il pleut.","ila kant chchta, ghadi_nb9a f ddar. || S’|1il y a| de la pluie,| je resterai| à| la maison.","ila Ta7t chchta, ana ghadi_nb9a f ddar. || S’|1,2il pleut,|3 moi,| je resterai| à| la maison."])
E(1,'saisie',W,'n:ila','temps',"ila bghiti : le verbe est au passé, le sens est présent.",e="Propose à un ami : « Si tu veux, nous irons au café. »",r=["ila bghiti, ghadi_nmchiw l l9ahwa. || Si| tu veux,| nous irons| au| café.","ila bghiti ghadi_nmchiw l l9ahwa. || Si| tu veux,| nous irons| au| café.","ila bghiti, nmchiw l l9ahwa. || Si| tu veux,| allons| au| café.","ila bghiti nmchiw l l9ahwa. || Si| tu veux,| allons| au| café.","ghadi_nmchiw l l9ahwa ila bghiti. || Nous irons| au| café| si| tu veux.","nmchiw l l9ahwa ila bghiti. || Allons| au| café| si| tu veux."])
E(1,'replique',Q,'llah-yesser','vocabulaire',"llah yesser s’adresse à quelqu’un qui va faire quelque chose de difficile.",x="Ton amie te dit : « ghedda 3endi mti7an. »",c=[("mcha_l7al! || C’est trop tard !",False,"L’examen est demain : rien n’est perdu."),("llah_yesser! || Bonne chance !",True,"Oui : mot à mot, « que Dieu facilite »."),("3endek zzher! || Tu as| de la chance !",False,"Un examen n’est pas un coup de chance.")])
E(1,'saisie',R,'n:ila','temps',"La question donne le modèle : ila rbe7ti… → ila rbe7t, ghadi…",e="On te demande : « chnou ghadi tdir ila rbe7ti melyoun? » Réponds que tu achèteras une maison. (une maison : dar)",r=["ila rbe7t melyoun, ghadi_nchri dar. || Si| je gagne| un million,| j’achèterai| une maison.","ila rbe7t, ghadi_nchri dar. || Si| je gagne,| j’achèterai| une maison.","ghadi_nchri dar. || J’achèterai| une maison.","ila rbe7t melyoun ghadi_nchri dar. || Si| je gagne| un million,| j’achèterai| une maison.","ghadi_nchri dar ila rbe7t. || J’achèterai| une maison| si| je gagne.","ila rbe7t, ghadi_nchri ddar. || Si| je gagne,| j’achèterai| la maison.","ghadi_nchri chi dar. || J’achèterai| une| maison.","ila rbe7t, ghadi_nchri chi dar. || Si| je gagne,| j’achèterai| une| maison."])
u.lecon(1,"Si tu viens…","poser une condition avec ila.",(0,4),['b9a mcha-l7al zreb llah-yesser','ay melyoun kant5eyyel'],"Regarde le temps du verbe juste après ila, puis dans la suite de la phrase.",'ila-p-1 ila-p-3 ila-p-8',
 ("Comment dit-on « si tu viens demain » ?",["ila katji ghedda","ila jiti ghedda","wach jiti ghedda"],1,"Après ila, pour une condition à venir, le verbe est au passé : ila jiti."),'ila',"Dire ce que tu feras s’il pleut dimanche.")
# 2
E(2,'qcm',C,'n:ila','negation',"ila ma + passé + ch : la condition est négative.",p="ila ma_l9itich Taksi, chedd TTram. || Si| tu ne trouves pas| de taxi,| prends| le tramway.",c=["Si tu trouves un taxi, ne prends pas le tramway.","Si tu ne trouves pas de taxi, prends le tramway.","Tu n’as pas trouvé de tramway."],b=1)
E(2,'trou',"Compléter : nous pouvons",'9der','personne',"« Nous » : n9edrou. n9der est « je peux ».",p="ila bghitou, n9edrou njiw daba. || Si| vous voulez,| nous pouvons| venir| maintenant.",s=2,d=['n9der','y9der'])
E(2,'transformation',"Passer de « tu veux » à « vous voulez »",'n:ila','personne',"« Vous » ajoute -ou au passé : bghitou.",p="ila bghiti, n9der nb9a m3ak. || Si| tu veux,| je peux| rester| avec toi.",r=["ila bghitou, n9der nb9a m3akoum. || Si| vous voulez,| je peux| rester| avec vous.","n9der nb9a m3akoum ila bghitou. || Je peux| rester| avec vous| si| vous voulez."])
E(2,'ordre',O,'n:ila','ordre',"ila ouvre la condition ; l’ordre vient ensuite.",p="ila 3endek lwe9t, 3eyyeT liya. || Si| tu as| le temps,|3,4 appelle-moi.",o=[[3,4,0,1,2]])
E(2,'trou',"Compléter : de mon mieux",'jehd','vocabulaire',"dir jehdek, « fais de ton mieux » ; dert jehdi, « j’ai fait de mon mieux ».",p="dert jehdi, walakin ma_nje7tch. || J’ai fait| de mon mieux,| mais| je n’ai pas réussi.",s=1,d=['zzher','chekk'])
E(2,'association',"Relier chaque mot à son sens",'staghell ndemt mousiba jehd debber','vocabulaire',"ndemt se dit après coup, staghell avant.",a=[('staghell','profite de, saisis'),('ndemt','j’ai regretté'),('mousiba','catastrophe'),('jehd','effort'),('debber','trouve, débrouille-toi')])
E(2,'trou',"Compléter : j’ai regretté",'ndemt','personne',"« Je » au passé : ndemt. ndemti est « tu as regretté ».",p="chrit had ttilifoun w ndemt. || J’ai acheté| ce| téléphone| et| je l’ai regretté.",s=4,d=['ndemti','ndem'])
E(2,'saisie',W,'9der','personne',"ila bghiti, puis n9der et le verbe court.",e="Dis à une amie : « Si tu veux, je peux t’aider. »",r=["ghadi_n3awnek ila bghiti. || Je vais t’aider| si| tu veux.","ila bghiti, n3awnek. || Si| tu veux,| je t’aide.","ila bghiti, n9der n3awnek. || Si| tu veux,| je peux| t’aider.","ila bghiti n9der n3awnek. || Si| tu veux,| je peux| t’aider.","n9der n3awnek ila bghiti. || Je peux| t’aider| si| tu veux.","ila bghiti, ana n9der n3awnek. || Si| tu veux,| moi,| je peux| t’aider.","ila bghiti, ghadi_n3awnek. || Si| tu veux,| je vais t’aider."])
E(2,'saisie',W,'staghell','vocabulaire',"staghell, puis la chose dont on profite, avec l’article.",e="Un ami hésite devant une belle occasion. Dis-lui de saisir l’occasion. (l’occasion : lfourSa)",r=["staghell lfourSa! || Saisis| l’occasion !","staghell had lfourSa! || Saisis| cette| occasion !","staghell lfourSa daba! || Saisis| l’occasion| maintenant !","5aSSek tstaghell lfourSa. || Tu dois| saisir| l’occasion.","5aSSek tstaghell had lfourSa. || Tu dois| saisir| cette| occasion."])
E(2,'replique',Q,'debber n:ila','vocabulaire',"debber 3la : « trouve-toi », « procure-toi ».",x="Ton ami a cassé son téléphone et il attend un appel important cet après-midi.",c=[("debber 3la tilifoun daba! || 0,1Trouve-toi|2 un téléphone| tout de suite !",True,"Oui : debber 3la + ce qu’il faut trouver."),("rbe7ti melyoun! || Tu as gagné| un million !",False,"Il a surtout un problème."),("ndemt bezzaf. || J’ai |1beaucoup |0regretté.",False,"C’est lui qui a un souci, pas toi.")])
E(2,'saisie',R,'n:ila','negation',"ila ma jach, puis ce que tu feras.",e="On te demande : « w ila ma jach karim? » Réponds que tu iras seul. (seul : bou7di)",r=["ghadi_nmchi bou7di ila ma_jach. || J’irai| seul| s’|il ne vient pas.","ila ma_jach, ghadi_nmchi bou7di. || S’|il ne vient pas,| j’irai| seul.","ila ma_jach karim, ghadi_nmchi bou7di. || Si|2 Karim |1ne vient pas,|3 j’irai| seul.","ghadi_nmchi bou7di. || J’irai| seul.","ila ma_jach ghadi_nmchi bou7di. || S’|il ne vient pas,| j’irai| seul.","ila karim ma_jach, ghadi_nmchi bou7di. || Si| Karim| ne vient pas,| j’irai| seul."])
u.lecon(2,"Et sinon ?","dire ce que je ferai si ça ne marche pas.",(5,8),['9der staghell ndemt','mousiba jehd debber'],"Repère la négation après ila : ila ma…",'ila-p-2 ila-p-8 ila-p-9',
 ("« S’il ne vient pas » se dit :",["ila ma jach","ila lla ja","ma ila ja"],0,"La négation entoure le verbe : ila ma jach."),'ila',"Prévoir une solution si ton train est en retard.")
# 3
E(3,'qcm',C,'n:supposer mou7al','vocabulaire',"mou7al exprime un fort doute.",p="mou7al yji lyouma. || Ça m’étonnerait| qu’il vienne| aujourd’hui.",c=["Il viendra sûrement aujourd’hui.","Ça m’étonnerait qu’il vienne aujourd’hui.","Il est interdit de venir aujourd’hui."],b=1)
E(3,'trou',"Compléter : peut-être qu’il viendra",'n:supposer','temps',"Après yemken, pour une supposition : la forme courte, yji.",p="yemken yji m3ana ghedda. || Peut-être qu’|il viendra| avec nous| demain.",s=1,d=['kayji','jiti'])
E(3,'transformation',"Rendre la phrase moins sûre, avec y9der",'n:supposer 9der','temps',"y9der est suivi de ykoun : y9der ykoun mriD.",p="karim mriD. || Karim| est malade.",r=["karim y9der ykoun mriD. || Karim| pourrait| être| malade.","y9der ykoun mriD. || Il se peut| qu’il soit| malade.","y9der karim ykoun mriD. || Il se peut|1,2 que Karim soit| malade.","y9der ykoun karim mriD. || Il se peut|2 que Karim |1soit|3 malade."])
E(3,'ordre',O,'n:supposer ghaliban','ordre',"ghaliban ouvre la phrase, et le verbe reste normal.",p="ghaliban, ttran ghadi_yt3eTTel. || Probablement,| le train| va être en retard.",o=[[1,2,0],[0,2,1],[1,0,2]])
E(3,'trou',"Salma parle. Compléter : je ne m’attendais pas à",'mtwe99e3','accord',"C’est une femme qui parle : mtwe99e3a.",p="ma_kountch mtwe99e3a hadchi! || Je ne| m’attendais pas à| ça !",s=1,d=['mtwe99e3','kay3temed'])
E(3,'association',"Relier chaque mot à son sens",'ghaliban mou7al chekk soudfa zher','vocabulaire',"zher est la chance, Soudfa le hasard.",a=[('ghaliban','probablement'),('mou7al','ça m’étonnerait'),('chekk','doute'),('soudfa','hasard, coïncidence'),('zher','chance')])
E(3,'trou',"Compléter : par hasard",'soudfa','vocabulaire',"b SSoudfa : « par hasard ».",p="tla9ina b SSoudfa f ssou9. || Nous nous sommes rencontrés| par| hasard| au| marché.",s=2,d=['zzher','lmektab'])
E(3,'saisie',W,'n:supposer','temps',"yemken, puis le verbe court : nji.",e="Dis que tu viendras peut-être demain.",r=["yemken nji ghedda. || Peut-être que| je viendrai| demain.","ghedda yemken nji. || Demain,| peut-être que| je viendrai.","yemken ghedda nji. || Peut-être que|2 je viendrai |1demain.","yemken ana nji ghedda. || Peut-être que| moi,| je viendrai| demain.","n9der nji ghedda. || Il se peut que| je vienne| demain.","yemken ghadi_nji ghedda. || Peut-être que| je viendrai| demain."])
E(3,'saisie',W,'n:supposer mou7al','temps',"mou7al, puis le verbe court, sans ghadi.",e="Dis que ça t’étonnerait que Salma vienne aujourd’hui.",r=["mou7al wach ghadi_tji salma lyouma. || 0,1Ça m’étonnerait|3 que Salma |2vienne|4 aujourd’hui.","mou7al tji lyouma salma. || Ça m’étonnerait|3 que Salma |1vienne |2aujourd’hui.","mou7al tji salma lyouma. || Ça m’étonnerait|2 que Salma |1vienne|3 aujourd’hui.","mou7al salma tji lyouma. || Ça m’étonnerait| que Salma| vienne| aujourd’hui.","salma mou7al tji lyouma. || Salma,| ça m’étonnerait| qu’elle vienne| aujourd’hui.","lyouma mou7al tji salma. || Aujourd’hui,| ça m’étonnerait|3 que Salma |2vienne.","mou7al wach tji salma lyouma. || 0,1Ça m’étonnerait|3 que Salma |2vienne|4 aujourd’hui."])
E(3,'replique',Q,'n:supposer ghaliban','vocabulaire',"Pour une réponse presque sûre, sans promettre : ghaliban.",x="On te demande : « wach ghadi tji nhar ssebt? » Tu es presque sûr de venir, sans pouvoir le promettre.",c=[("mou7al. || Ça m’étonnerait.",False,"Cela veut dire que tu ne viendras sans doute pas."),("ghaliban ghadi_nji. || Probablement,| je vais venir.",True,"Oui : presque sûr, sans promesse."),("mcha_l7al. || C’est trop tard.",False,"Samedi n’est pas encore passé.")])
E(3,'saisie',R,'n:supposer','temps',"y9der ykoun, ou yemken ykoun, puis l’adjectif.",e="On te demande : « 3lach ma jach karim? » Réponds qu’il est peut-être malade.",r=["7it yemken mriD. || Parce qu’|2 il est |1peut-être |2malade.","karim yemken mriD. || Karim|2 est |1peut-être |2malade.","y9der karim ykoun mriD. || Il se peut|1,2 que Karim soit| malade.","yemken mriD. || Il est |0peut-être |1malade.","y9der ykoun mriD. || Il se peut| qu’il soit| malade.","yemken ykoun mriD. || Peut-être qu’|il est| malade.","yemken karim mriD. || Peut-être que| Karim| est malade.","karim y9der ykoun mriD. || Karim| pourrait| être| malade.","yemken kan mriD. || Peut-être qu’|il était| malade.","yemken houwa mriD. || Peut-être qu’|il| est malade.","moumkin ykoun mriD. || Il est possible| qu’il soit| malade."])
u.lecon(3,"Peut-être, peut-être pas","dire si une chose est probable ou non.",(9,12),['ghaliban mou7al chekk','mtwe99e3 soudfa zher'],"Classe les mots du plus sûr au moins sûr.",'supposer-p-1 supposer-p-3 supposer-p-4',
 ("Quelle phrase veut dire « il se peut qu’il soit malade » ?",["y9der ykoun mriD","y9der kaykoun mriD","ghadi ykoun mriD"],0,"y9der est suivi de la forme courte : ykoun."),'supposer',"Imaginer pourquoi un ami n’est pas venu.")
# 4
E(4,'qcm',C,'n:meme-si f-7alat','vocabulaire',"f 7alat prévoit ce qui pourrait arriver.",p="jib jjakiTa, f_7alat kan lberd. || Prends| la veste,| au cas où| il ferait| froid.",c=["Prends la veste, il fait froid.","Prends la veste, au cas où il ferait froid.","Il fait froid parce que tu n’as pas la veste."],b=1)
E(4,'trou',"Compléter : sinon",'n:meme-si','vocabulaire',"Après un ordre, wella veut dire « sinon ».",p="zreb, wella{sinon} ghadi_ymchi ttran! || Dépêche-toi,| sinon|3 le train |2va partir !",s=1,d=['7it','f_7alat'])
E(4,'transformation',"Dire que rien ne vous arrête : « même s’il pleut… »",'n:meme-si','vocabulaire',"wa5a remplace ila : la condition ne change plus rien.",p="ila Ta7t chchta, ma_ghadich_n5erjou. || S’|1,2il pleut,|3 nous ne sortirons pas.",r=["wa5a{même_si#connecteur} kant chchta, ghadi_n5erjou. || Même s’|1il y a| de la pluie,| nous sortirons.","wa5a{même_si#connecteur} Ta7t chchta, ghadi_n5erjou. || Même s’|1,2il pleut,|3 nous sortirons.","wa5a{même_si#connecteur} tTi7 chchta, ghadi_n5erjou. || Même s’|1,2il pleut,|3 nous sortirons.","ghadi_n5erjou wa5a{même_si#connecteur} Ta7t chchta. || Nous sortirons| même s’|2,3il pleut.","ghadi_n5erjou wa5a{même_si#connecteur} tTi7 chchta. || Nous sortirons| même s’|2,3il pleut."])
E(4,'ordre',O,'n:meme-si','ordre',"wa5a ouvre l’idée qui ne change rien.",p="wa5a{même_si#connecteur} kount 3eyyan, ghadi_nji. || Même si| je suis| fatigué,| je viendrai.",o=[[3,0,1,2]])
E(4,'conjugaison',"Conjuguer « pouvoir » au passé, avec « je », au négatif",'9der/passe','personne',"« Je » au passé : 9dert, entouré par ma…ch.",v=('9der','passe','1s','negatif'),p="ma_9dertch nn3es. || Je n’ai pas pu| dormir.")
E(4,'trou',"Compléter : ça dépend du temps",'3la-7sab','vocabulaire',"3la 7sab : « selon ». 3la 7sabi veut dire « c’est moi qui paie ».",p="wach ghadi_n5erjou? 3la_7sab jjaw. || Est-ce que| nous allons sortir ?| Ça dépend du| temps.",s=2,d=['3la_7sabi','f_blaSti'])
E(4,'association',"Relier chaque mot à son sens",'f-7alat drouf 3la-7sab kay3temed f-blasti','vocabulaire',"3la 7sab et kay3temed 3la disent la même idée.",a=[('f-7alat','au cas où'),('drouf','circonstances, situation'),('3la-7sab','selon'),('kay3temed','il dépend'),('f-blasti','à ma place')])
E(4,'saisie',W,'n:meme-si','vocabulaire',"zreb (ou zerbi, à une femme), wella, puis la conséquence.",e="Dis à un ami : « Dépêche-toi, sinon tu vas être en retard ! »",r=["zreb, wella{sinon} ghadi_tt3eTTel! || Dépêche-toi,| sinon| tu vas être en retard !","zreb wella{sinon} ghadi_tt3eTTel! || Dépêche-toi,| sinon| tu vas être en retard !","zerbi, wella{sinon} ghadi_tt3eTTli! || Dépêche-toi,| sinon| tu vas être en retard !","zreb, wella{sinon} ghadi_tkoun{tu_seras} m3eTTel! || Dépêche-toi,| sinon| tu seras| en retard !"])
E(4,'saisie',W,'n:meme-si','temps',"wa5a, puis ykoun ou kan : les deux se disent.",e="Dis que tu achèteras le livre même s’il est cher. (acheter, avec « je » : ghadi nchri)",r=["wa5a{même_si#connecteur} ghali, ghadi_nchri lktab. || Même s’|il est cher,| j’achèterai| le livre.","wa5a{même_si#connecteur} kan ghali, ghadi_nchri lktab. || Même s’|il est| cher,| j’achèterai| le livre.","ghadi_nchri lktab wa5a{même_si#connecteur} ykoun ghali. || J’achèterai| le livre| même s’|il est| cher.","wa5a{même_si#connecteur} ykoun lktab ghali, ghadi_nchrih. || Même si|2 le livre |1est|3 cher,| je l’achèterai.","wa5a{même_si#connecteur} ykoun ghali, ghadi_nchri lktab. || Même s’|il est| cher,| j’achèterai| le livre.","ghadi_nchri lktab wa5a{même_si#connecteur} ghali. || J’achèterai| le livre| même s’|il est cher.","ghadi_nchri lktab wa5a{même_si#connecteur} kan ghali. || J’achèterai| le livre| même s’|il est| cher.","wa5a{même_si#connecteur} kan lktab ghali, ghadi_nchrih. || Même si|2 le livre |1est|3 cher,| je l’achèterai.","wa5a{même_si#connecteur} lktab ghali, ghadi_nchrih. || Même si| le livre| est cher,| je l’achèterai.","ghadi_nchri lktab, wa5a{même_si#connecteur} ykoun ghali. || J’achèterai| le livre,| même s’|il est| cher."])
E(4,'replique',Q,'f-7alat n:meme-si','vocabulaire',"f 7alat + passé : on prévoit, sans être sûr.",x="Tu prêtes ta maison à une amie. Tu lui laisses le numéro du voisin, par précaution.",c=[("hadi nnemra dyalou, f_7alat kan chi mouchkil. || 0,1Voici|2 le numéro,| au cas où| il y aurait| un| problème.",True,"Oui : f 7alat kan… prévoit sans inquiéter."),("mouSiba! 3eyyeT l jjar. || Quelle catastrophe !|1,2 Appelle|3 le voisin.",False,"Il ne s’est rien passé."),("wa5a{même_si#connecteur} kayn mouchkil, ma_t3eyyeTch. || Même s’|il y a| un problème,| n’appelle pas.",False,"C’est l’inverse de ce que tu veux.")])
E(4,'saisie',R,'3la-7sab kay3temed','vocabulaire',"3la 7sab, ou kay3temed 3la, puis ce qui décide.",e="On te demande : « wach ghadi tsafer had ssimana? » Réponds que ça dépend du travail.",r=["3la_7sab l5edma dyali. || Ça dépend de|2 mon |1travail.","kay3temed 3la l5edma dyali. || Ça dépend| de|3 mon |2travail.","3la_7sab l5edma. || Ça dépend du| travail.","hadchi 3la_7sab l5edma. || Ça,| ça dépend du| travail.","kay3temed 3la l5edma. || Ça dépend| du| travail.","hadchi kay3temed 3la l5edma. || Ça| dépend| du| travail.","ma_3reftch, 3la_7sab l5edma. || Je ne sais pas,| ça dépend du| travail.","yemken, 3la_7sab l5edma. || Peut-être,| ça dépend du| travail."])
u.lecon(4,"Au cas où…","prévoir avec wa5a, f 7alat et wella.",(13,15),['f-7alat 3la-7sab kay3temed','drouf f-blasti l7ousn-l7edd'],"wa5a, f 7alat, wella : lequel prévoit, lequel menace, lequel ne change rien ?",'meme-si-p-1 meme-si-p-3 meme-si-p-4',
 ("« Même si c’est cher » se dit :",["ila ykoun ghali","wa5a ykoun ghali","wella ykoun ghali"],1,"Devant un verbe, wa5a veut dire « même si »."),'meme-si',"Préparer une sortie avec un plan B.")
# 5
E(5,'qcm',C,'n:ila mektab','vocabulaire',"mcha l7al ferme la porte ; lmektab aide à l’accepter.",p="mcha_l7al. hada houwa lmektab. || C’est trop tard.| C’est| ça,| le destin.",c=["Le temps est beau, c’est la chance.","C’est trop tard. C’est le destin.","Le bureau est fermé, c’est trop tard."],b=1)
E(5,'trou',"Compléter : la décision",'9arar','vocabulaire',"l9arar : la décision. lmektab : le destin. zzher : la chance.",p="hada houwa l9arar dyali. || 0,1C’est|3 ma |2décision.",s=2,d=['lmektab','zzher'])
E(5,'transformation',"Passer de « il » à « elle »",'n:ila','accord',"3endou devient 3endha, ghadi yb9a devient ghadi tb9a.",p="ila ma_kanch 3endou lwe9t, ghadi_yb9a hna. || S’|1,2il n’a pas| le temps,| il restera| ici.",r=["ila ma_kanch 3endha lwe9t, ghadi_tb9a hna. || Si|1,2 elle n’a pas| le temps,| elle restera| ici.","ghadi_tb9a hna ila ma_kanch 3endha lwe9t. || Elle restera| ici| si|3,4 elle n’a pas| le temps."])
E(5,'ordre',O,'n:ila n:supposer','ordre',"3la ay 7al ouvre la conclusion.",p="3la_ay_7al, ghadi_nb9aw f ddar. || En tout cas,| nous resterons| à| la maison.",o=[[1,2,3,0]])
E(5,'trou',"Compléter : que s’est-il passé ?",'tra','vocabulaire',"tra parle d’un événement : « il s’est passé ».",p="chnou tra lbare7 f l5edma? || Que| s’est-il passé| hier| au| travail ?",s=1,d=['b9a','ndem'])
E(5,'conjugaison',"Conjuguer « rester » au passé, avec « ils »",'b9a/passe','personne',"« Ils » au passé : b9aw.",v=('b9a','passe','3p','affirmatif'),p="b9aw f ddar 7it Ta7t chchta. || Ils sont restés| à| la maison| parce qu’|4,5il a plu.")
E(5,'association',"Relier chaque mot à son sens",'moughamara mektab 5tiyar 9arar tra','vocabulaire',"5tiyar : ce que tu peux prendre ; 9arar : ce que tu as décidé.",a=[('moughamara','aventure'),('mektab','destin'),('5tiyar','choix'),('9arar','décision'),('tra','il s’est passé')])
E(5,'saisie',W,'n:ila 3la-ay-7al','temps',"Deux conditions, deux suites : ila…, ghadi…",e="Dis : « S’il fait beau, nous sortirons. S’il pleut, nous resterons à la maison. »",r=["ila kan jjaw zwin, ghadi_n5erjou. ila Ta7t chchta, ghadi_ngelsou f ddar. || S’|1,2il fait|3 beau,| nous sortirons.| S’|6,7il pleut,|8 nous resterons| à| la maison.","ila kan jjaw zwin, ghadi_n5erjou. ila Ta7t chchta, ghadi_nb9aw f ddar. || S’|1,2il fait|3 beau,| nous sortirons.| S’|6,7il pleut,|8 nous resterons| à| la maison.","ila kan jjaw mezyan, ghadi_n5erjou. ila Ta7t chchta, ghadi_nb9aw f ddar. || S’|1,2il fait|3 beau,| nous sortirons.| S’|6,7il pleut,|8 nous resterons| à| la maison.","ila kan jjaw zwin ghadi_n5erjou, w ila Ta7t chchta ghadi_nb9aw f ddar. || S’|1,2il fait|3 beau,| nous sortirons,| et| s’|7,8il pleut,|9 nous resterons| à| la maison.","ila kan jjaw zwin, ghadi_n5erjou, walakin ila Ta7t chchta, ghadi_nb9aw f ddar. || S’|1,2il fait|3 beau,| nous sortirons,| mais| s’|7,8il pleut,|9 nous resterons| à| la maison.","ila kan jjaw zwin ghadi_n5erjou. ila Ta7t chchta ghadi_nb9aw f ddar. || S’|1,2il fait|3 beau,| nous sortirons.| S’|6,7il pleut,|8 nous resterons| à| la maison."])
E(5,'saisie',W,'n:ila 5tiyar','negation',"« Avoir » au négatif : ma 3endich, puis l5tiyar.",e="Dis que tu n’as pas le choix.",r=["ma_3endich 5tiyar. || Je n’ai pas| le choix.","ana ma_3endich 5tiyar. || Moi,| je n’ai pas| le choix.","ma_3endi 5tiyar. || Je n’ai pas| le choix.","ma_3endich l5tiyar. || Je n’ai pas| le choix.","ana ma_3endich l5tiyar. || Moi,| je n’ai pas| le choix.","ma_3endi 7tta 5tiyar. || Je n’ai| aucun| choix."])
E(5,'replique',Q,'mektab 3la-ay-7al','vocabulaire',"Après une occasion manquée, on console : lmektab.",x="Ton ami a raté son avion à cause du trafic. Il est triste. Tu veux le consoler.",c=[("machi mouchkil, hada houwa lmektab. || Ce n’est pas| grave,|2,3 c’est|4 le destin.",True,"Oui : une phrase douce, pour quelqu’un que cela réconforte."),("3endek zzher! || Tu as| de la chance !",False,"Pas vraiment : il a raté son avion."),("zreb, wella{sinon} ghadi_tt3eTTel! || Dépêche-toi,| sinon| tu vas être en retard !",False,"C’est trop tard, l’avion est parti.")])
E(5,'saisie',R,'n:ila b9a/futur','temps',"ila ma l9itich, « si je ne trouve pas », puis ghadi nb9a.",e="On te demande : « chnou ghadi tdir ila ma l9itich louTil? » Réponds que tu resteras chez ton oncle. (chez mon oncle : 3end 5ali)",r=["ghadi_ngles 3end 5ali. || Je resterai| chez| mon oncle.","ila ma_l9itch louTil, ghadi_nb9a 3end 5ali. || Si| je ne trouve pas| d’hôtel,| je resterai| chez| mon oncle.","ghadi_nb9a 3end 5ali. || Je resterai| chez| mon oncle.","ila ma_l9itch, ghadi_nb9a 3end 5ali. || Si| je ne trouve pas,| je resterai| chez| mon oncle.","ila ma_l9itch louTil ghadi_nb9a 3end 5ali. || Si| je ne trouve pas| d’hôtel,| je resterai| chez| mon oncle.","ghadi_nb9a 3end 5ali ila ma_l9itch louTil. || Je resterai| chez| mon oncle| si| je ne trouve pas| d’hôtel."])
u.lecon(5,"C’était écrit !","réagir quand le plan ne marche pas, et prévoir la suite.",(16,19),['moughamara mektab 5tiyar 9arar','3la-ay-7al labas-3lih tra'],"Dans chaque phrase, repère ce qui est sûr et ce qui ne l’est pas.",'ila-p-6 meme-si-p-9 supposer-p-13',
 ("Que veut dire « mcha l7al » ?",["Il est parti en voyage","C’est trop tard","Il fait mauvais"],1,"Mot à mot « le temps est parti » : c’est trop tard."),'ila',"Raconter ton plan A et ton plan B pour les vacances.",True)
u.defs('''
katDe77ekhoum ; كتضحّكهم ; verbe ; - ; - ; tu les fais rire
3alama ; علامة ; nom ; - ; - ; signe
bghitina ; بغيتينا ; verbe ; a1-03-bgha ; - ; tu veux que nous
2a7lam ; أحلام ; nom ; - ; - ; des rêves
masmou7 ; مسموح ; adjectif ; - ; - ; permis
ghadi_nl3eb ; غادي نلعب ; verbe ; a1-15-l3eb ; - ; je vais jouer
sewweltini ; سوّلتيني ; verbe ; - ; - ; tu m’as demandé
3ejbatek ; عجباتك ; verbe ; - ; - ; elle t’a plu
tew9e3 ; توقع ; verbe ; - ; - ; arriver, se produire
y5ser ; يخسر ; verbe ; - ; - ; se gâter
ntgheddaw ; نتغداو ; verbe ; - ; - ; déjeuner, avec « nous »
yfewwej ; يفوّج ; verbe ; - ; - ; distraire, avec « il »
bghitini ; بغيتيني ; verbe ; a1-03-bgha ; - ; tu veux que je
w9e3at ; وقعات ; verbe ; - ; - ; elle est arrivée
3a2iliya ; عائلية ; adjectif ; - ; - ; familiales
baris ; باريس ; nom ; - ; - ; Paris
5aSSa ; خاصّة ; adjectif ; - ; - ; particulières
ke7la ; كحلة ; adjectif ; - ; - ; noire
lmoughamarat ; المغامرات ; nom ; moughamara ; - ; les aventures
lijtima3 ; الاجتماع ; nom ; a2-28-jtima3 ; - ; la réunion
kayzerbou ; كيزربو ; verbe ; zreb ; - ; ils se dépêchent
l2oustada ; الأستاذة ; nom ; - ; - ; la professeure
chourou9 ; شروق ; nom ; - ; - ; Chourouq, un prénom
chchbab ; الشباب ; nom ; - ; - ; les jeunes
twe99e3t ; توقّعت ; verbe ; mtwe99e3 ; - ; je m’attendais à
t9errer ; تقرّر ; verbe ; a2-20-9errert ; - ; décider, avec « tu »
ntmechchaw ; نتمشّاو ; verbe ; - ; - ; marcher, avec « nous »
n9Sed ; نقصد ; verbe ; b1-38-kan9sed ; - ; vouloir dire, avec « je »
5ra ; خرى ; adjectif ; a2-17-ou5ra ; - ; autre, au féminin
saket ; ساكت ; adjectif ; - ; - ; silencieux
yah ; ياه ; expression ; - ; - ; oh
tgles ; تڭلس ; verbe ; - ; - ; s’asseoir, avec « tu »
hazz ; هازّ ; adjectif ; - ; - ; qui porte
''')
ec=u.ec
for r,t in [
(1603,"ila kounti katDe77ekhoum, hadi 3alama mezyana. || Si|1,2 tu les fais rire,|3 c’est|5 un bon |4signe."),
(2052,"ila bghitina ntmechchaw ghedda. || Si| tu veux| que nous marchions| demain."),
(4682,"ila kan hadchi masmou7? || Si|2 cela |1est| permis ?"),
(6361,"ila 3refti ach bghit n9Sed. || Si| tu sais| ce que| je veux| dire."),
(7492,"ila sewweltini. || Si| tu me demandes."),
(7942,"ila 3endi lwe9t. || Si| j’ai| le temps."),
(7967,"ila mchiti. || Si| tu pars."),
(7982,"ila ma_bghitich. || Si| tu ne veux pas."),
(8042,"ila kan 3endek. || Si|1,2 tu en as."),
(9572,"ila 3endna zzher. || Si| nous avons| de la chance."),
(3416,"ghadi_n3awnek ila bghiti. || Je t’aiderai| si| tu veux."),
(3475,"ah… ila bghiti. || Ah…| si| tu veux."),
(2251,"ila 3ejbatek, n9der nchri kter. || Si| ça te plaît,| je peux| en acheter| plus."),
(7921,"n9der n3awnek. || Je peux| t’aider."),
(949,"iyeh, n9edrou n5erjou ntgheddaw. || Oui,| nous pouvons| sortir| déjeuner."),
(1054,"ay 7aja t9der tew9e3! || N’importe quelle| chose| peut| arriver !"),
(84,"yemken chi wa7ed fihoum. || Peut-être|1,2 l’un|3 d’entre eux."),
(1455,"yemken yfewwej 3lik. || Peut-être que|1,2 ça te changera les idées."),
(9711,"moumkin ykoun 7sen. || Il se peut| que ce soit| mieux."),
(9740,"yemken merra_5ra. || Peut-être| une autre fois."),
(2053,"ghadi_nb9a saket ghir 3echrin d9i9a, Safi. || Je resterai| silencieux| seulement| vingt| minutes,| c’est tout."),
(4708,"wach bghitini nb9a m3ak? || Est-ce que| tu veux que| je reste| avec toi ?"),
(27,"w f_7alat w9e3at ksida, ach 5aSSna ndirou? || Et| au cas où|3 un accident |2arriverait,| que| devons-nous| faire ?"),
(2321,"3la_7sab jjaw. || Ça dépend du| temps."),
(4824,"hadchi kay3temed 3la lklyan. || Ça| dépend| du| client."),
(5727,"Drouf 3a2iliya. weldi kay3ich f baris. || Des circonstances| familiales.| Mon fils| vit| à| Paris."),
(5757,"wach kayna chi Drouf 5aSSa? || Est-ce qu’|il y a| des| circonstances| particulières ?"),
(9946,"ma_3endich chekk. || Je n’ai pas| de doute."),
(106,"ah, ghaliban. || Ah,| probablement."),
(10096,"mou7al. || Ça m’étonnerait."),
(7137,"ma_3endich zzher. || Je n’ai pas| de chance."),
(7382,"3endek zzher. || Tu as| de la chance."),
(7618,"hadi mouSiba. || C’est| une catastrophe."),
(9550,"mouSiba ke7la. || Une catastrophe| noire."),
(5808,"ndemt 3liha. || 0,1Je l’ai regrettée."),
(3347,"kan7awel ndir lli f jehdi. || J’essaie| de faire| ce qui| est en| mon pouvoir."),
(7966,"dayr melyoun. || Ça coûte| un million."),
(9639,"yah, 3la Soudfa! || Oh,| quel| hasard !"),
(7810,"hadi moughamara. || C’est| une aventure."),
(7811,"kay3ejbouni lmoughamarat. || J’aime| les aventures."),
(912,"wach mcha_l7al? || Est-ce que| c’est trop tard ?"),
(2468,"mcha_l7al. || C’est trop tard."),
(149,"llah_yesser. || Bonne chance."),
(3111,"llah_yesser f lijtima3. || Bonne chance| pour| la réunion."),
(1187,"staghell lfourSa. || Saisis| l’occasion."),
(4056,"walakin t9der tgles f ay blaSa 5ra. || Mais| tu peux| t’asseoir| à| n’importe quelle|6 autre |5place."),
(4849,"ay 7aja 5ra, nta t9errer! || N’importe quelle|2 autre |1chose,| c’est toi| qui décides !"),
(5209,"l7ousn_l7eDD, hazz m3aya tilifouni. || Heureusement,| je porte| sur moi| mon téléphone."),
(8113,"houwa labas_3lih. || Il| est riche."),
(9625,"l5tiyar dyalek. || 0Le choix| est à toi."),
(9626,"l9arar dyalek. || 0La décision| est à toi."),
(1979,"ghadi 5aSSna nzerbou, bda kayTi7 DDlam. || 0,1Il va falloir|2 nous dépêcher,|5 la nuit |3commence|4 à tomber."),
(4189,"chchbab kayzerbou! || Les jeunes| se dépêchent !"),
(1375,"nchoufou ila trat chi 7aja bzzerba. || Voyons| si|3,4 quelque chose |2arrive| rapidement."),
(8010,"wa5a{même_si#connecteur} nkoun mriD. || Même si| je suis| malade."),
(3083,"wa5a{même_si#connecteur} ykoun we9t 5ayeb. || Même si| c’est|3 un mauvais |2moment."),
(9653,"machi dakchi lli twe99e3t. || Ce n’est pas| ce| à quoi| je m’attendais."),
(5572,"3la_ay_7al, wach yemken{il_est_possible} lik t3Tini chwiya dyal lma? || En tout cas,| est-ce que|2,3 tu peux| me donner| un peu| d’|eau ?"),
(640,"ma_n9derch nt5eyyel l2oustada chourou9 katl3eb lkoura. || Je ne peux pas| imaginer| la professeure| Chourouq|4,5 jouer au ballon."),
]: ec(r,t)

from comp import *
u=Unite('b2-89-accents',('b2-89',)); u.theme='quotidien'
u.defs('''
lahja ; لهجة ; nom ; lahja ; - ; un accent, une façon de parler
llahja ; اللهجة ; nom ; lahja ; l.ال.a+lahja.لهجة.r ; l’accent
tanDenn ; تنضنّ ; verbe ; b1-39-denn ; - ; je pense (kanDenn, avec t)
kanDenn ; كنضنّ ; verbe ; b1-39-denn ; - ; je pense
tathDer ; تتهضر ; verbe ; a1-01-hder ; - ; tu parles (kathDer, avec t)
tathDerou ; تتهضرو ; verbe ; a1-01-hder ; - ; vous parlez (kathDerou, avec t)
tayhDer ; تيهضر ; verbe ; a1-01-hder ; - ; il parle (kayhDer, avec t)
tanhDer ; تنهضر ; verbe ; tanhder ; - ; je parle (kanhDer, avec t)
tayban ; تيبان ; verbe ; tayballiya ; - ; il semble (kayban, avec t)
tan5dem ; تنخدم ; verbe ; a1-12-5dem ; - ; je travaille (kan5dem, avec t)
tansme3 ; تنسمع ; verbe ; a1-14-kansme3 ; - ; j’entends (kansme3, avec t)
tayballiya ; تيبالّيا ; expression ; tayballiya ; - ; il me semble (kayban liya, dit vite)
hir ; هير ; adverbe ; hir ; - ; seulement (ghir, dit vite)
hir_merra_merra ; هير مرّة مرّة ; expression ; hir ; - ; juste de temps en temps
ta_wa7ed ; تا واحد ; expression ; ta-wa7ed ; - ; personne (7tta wa7ed, raccourci)
ta_wa7da ; تا وحدة ; expression ; ta-wa7ed ; - ; aucune (7tta wa7da, raccourci)
ta_7aja ; تا حاجة ; expression ; ta-wa7ed ; - ; rien (7tta 7aja, raccourci)
ta ; تا ; adverbe ; ta-wa7ed ; - ; aussi, même (7tta, raccourci)
m3ach ; معاش ; interrogatif ; m3ach ; - ; à quelle heure
f_ach_men_sa3a ; ف آش من ساعة ; expression ; m3ach ; - ; à quelle heure
hnaya ; هنايا ; adverbe ; hnaya ; - ; ici (hna, rallongé)
anaya ; أنايا ; pronom ; hnaya ; - ; moi (ana, rallongé)
ntaya ; نتايا ; pronom ; hnaya ; - ; toi (nta, rallongé)
ntiya ; نتيا ; pronom ; hnaya ; - ; toi (nti, rallongé), à une femme
3layach ; علاياش ; interrogatif ; 3layach ; - ; de quoi, sur quoi
3la_ach ; على آش ; expression ; 3layach ; - ; de quoi, sur quoi
chnahouwa ; شناهو ; interrogatif ; chnahouwa ; - ; quel est, qu’est-ce que
chnahiya ; شناهي ; interrogatif ; chnahouwa ; - ; quelle est
ayeh ; أيه ; expression ; ayeh ; - ; oui
wayeh ; وايه ; expression ; wayeh ; - ; eh oui, mais oui
aSlan ; أصلا ; adverbe ; aslan ; - ; de toute façon, à la base
mnin_Dert ; منين ضرت ; expression ; mnin-quand ; - ; quand je me suis retourné
f7alna ; فحالنا ; expression ; f7alou ; - ; chez nous
f7ali ; فحالي ; expression ; f7alou ; - ; chez moi
f7alek ; فحالك ; expression ; f7alou ; - ; chez toi
f7alou ; فحالو ; expression ; f7alou ; - ; chez lui
f7alha ; فحالها ; expression ; f7alou ; - ; chez elle
f7alkoum ; فحالكم ; expression ; f7alou ; - ; chez vous
sir_f7alek ; سير فحالك ; expression ; f7alou ; - ; va-t’en
kelma_b_kelma ; كلمة بكلمة ; expression ; kelma-b-kelma ; - ; mot à mot
7erf ; حرف ; nom ; 7erf ; - ; une lettre (de l’alphabet)
l7erf ; الحرف ; nom ; 7erf ; l.ال.a+7erf.حرف.r ; la lettre (de l’alphabet)
l7rouf ; الحروف ; nom ; 7erf ; l.ال.a+7rouf.حروف.r ; les lettres (de l’alphabet)
kaybla3 ; كيبلع ; verbe ; - ; - ; il avale
katbla3 ; كتبلع ; verbe ; - ; - ; tu avales
kaybel3ou ; كيبلعو ; verbe ; - ; - ; ils avalent
ghanji ; غنجي ; verbe ; a1-05-ja ; gha.غ.p+nji.نجي.r ; je vais venir, avec ghadi raccourci
ghatjiw ; غتجيو ; verbe ; a1-05-ja ; gha.غ.p+tjiw.تجيو.r ; vous allez venir, avec ghadi raccourci
ghannji ; غنّجي ; verbe ; a1-05-ja ; - ; je vais venir
ghanweSlou ; غنوصلو ; verbe ; a1-16-wsel ; gha.غ.p+nweSlou.نوصلو.r ; nous allons arriver, avec ghadi raccourci
ghanmchiw ; غنمشيو ; verbe ; a1-05-mcha ; gha.غ.p+nmchiw.نمشيو.r ; nous allons partir, avec ghadi raccourci
3reftou ; عرفتو ; verbe ; a1-10-3ref ; 3reft.عرفت.r+ou.و.o ; je l’ai reconnu
lfer9 ; الفرق ; nom ; - ; l.ال.a+fer9.فرق.r ; la différence
ghalTa ; غلطة ; nom ; - ; - ; une erreur
ina_bab ; إينا باب ; expression ; - ; - ; quelle porte
ma_l9itch ; ما لقيتش ; verbe ; a2-22-l9a ; - ; je n’ai pas trouvé
ghalaTat ; غلطات ; nom ; - ; - ; des erreurs
kantanDenn ; كنتنضنّ ; verbe ; - ; - ; forme fautive : deux débuts
nDe7ek ; نضحك ; verbe ; b1-51-d7ek ; - ; rire, avec « je »
tefhem ; تفهم ; verbe ; a2-29-fhem ; - ; comprendre, avec « tu »
yti9 ; يتيق ; verbe ; - ; - ; croire, avec « il »
allou ; ألو ; expression ; - ; - ; allô
lloul ; اللول ; adjectif ; - ; - ; le premier ; d’abord
ma_mcha ; ما مشا ; verbe ; a1-05-mcha ; - ; (personne) n’est allé
tt ; تّ ; nom ; - ; - ; un t
mnin_kaysket ; منين كيسكت ; expression ; mnin-quand ; - ; quand il se tait
mnin_jit ; منين جيت ; expression ; mnin-quand ; - ; quand je suis arrivé
bnnisba ; بالنسبة ; preposition ; - ; - ; pour, en ce qui concerne
ghantwaSlou ; غنتواصلو ; verbe ; - ; gha.غ.p+ntwaSlou.نتواصلو.r ; nous allons contacter
jghmat ; جغمات ; nom ; - ; - ; des gorgées
l2oumour ; الأمور ; nom ; - ; l.ال.a+2oumour.أمور.r ; les choses, la situation
lghalib ; الغالب ; nom ; - ; - ; f lghalib : sans doute, le plus souvent
ma_3emmerhoum ; ما عمّرهم ; expression ; - ; - ; ils n’ont jamais
new3 ; نوع ; nom ; - ; - ; un genre, une sorte
tanDe7kou ; تنضحكو ; verbe ; b1-51-d7ek ; - ; nous rions (kanDe7kou, avec t)
tanbkiw ; تنبكيو ; verbe ; b1-51-bka ; - ; nous pleurons (kanbkiw, avec t)
tansme3ou ; تنسمعو ; verbe ; a2-30-sme3 ; - ; nous entendons (kansme3ou, avec t)
tatn3es ; تتنعس ; verbe ; a1-09-n3es ; - ; tu dors (katn3es, avec t)
tghedditi ; تغدّيتي ; verbe ; - ; - ; tu as déjeuné
ma_3reft ; ما عرفت ; verbe ; a1-10-3ref ; - ; je n’ai (rien) reconnu
tay5ellini ; تيخلّيني ; verbe ; b2-74-5ella ; - ; il me laisse, il me permet (kay5ellini, avec t)
5demti ; خدمتي ; nom ; - ; 5demt.خدمت.r+i.ي.o ; mon travail
tanhDerou ; تنهضرو ; verbe ; tanhder ; - ; nous parlons (kanhDerou, avec t)
tan9tare7 ; تنقترح ; verbe ; - ; - ; je propose (kan9tare7, avec t)
tay5le3 ; تيخلع ; verbe ; b1-43-kay5le3 ; - ; ça fait peur (kay5le3, avec t)
annak ; أنّك ; connecteur ; - ; - ; que tu
ssiyasa ; السياسة ; nom ; - ; s.ال.a+siyasa.سياسة.r ; la politique
lbriTaniya ; البريطانية ; adjectif ; - ; - ; britannique
kayballiya ; كيبالّيا ; expression ; tayballiya ; - ; il me semble (kayban liya, dit vite)
lahjtek ; لهجتك ; nom ; lahja ; lahjt.لهجت.r+ek.ك.o ; ton accent
ghi ; غي ; adverbe ; hir ; - ; seulement (ghir, sans r)
b3ed ; بعد ; adjectif ; - ; - ; plus loin
9ell ; قلّ ; adverbe ; - ; - ; moins
wliydi ; وليدي ; nom ; - ; - ; mon petit, mon garçon
''')
W=[('kelma_b_kelma',)]
u.verbe('tsennet','tSennet','تصنّت',['écouter attentivement, tendre l’oreille'],('b2-78-sante-mentale',1,1),([('tfehhem','tSennet'),('tfehhm','tSennt'),('fehhem','Sennet'),('fehhm','Sennt')],[('تفهّم','تصنّت')]),conj(['écoute bien','écoutes bien','écoute bien','écoutons bien','écoutez bien','écoutent bien'],'bien écouté','bien écouter'),'regulier','sentences.csv:4087','La source donne « kantSannat » et « tSennet » ; les autres formes suivent le modèle de tfehhem.',[
 "tSennet mezyan l had SSout. || Écoute| bien|3 cette|4 voix.",
 "kantSennet l nnas f ttran. || J’écoute|1,2 les gens| dans| le train.",
 "wach kattSennet liya? || Est-ce que|1,2 tu m’écoutes bien ?",
 "tSennetna l lmisaj jouj_merrat. || Nous avons écouté|1,2 le message| deux fois.",
 "jarti kattSennet 3la nnas moura lbab. || Ma voisine|1,2 écoute en cachette|3 les gens,| derrière| la porte.",
 "ila tSennetti, ghadi tefhem. || Si| tu écoutes bien,| tu vas| comprendre.",
 "ma_tSennetch, dakchi 3lach ma_fhemch. ||0 Il n’a pas bien écouté,|1,2 c’est pour ça qu’|3 il n’a pas compris.",
 "ghadi ntSenntou l bba 7ammou. ||0,1 Nous allons bien écouter|3,4 papa Hammou."])
u.verbe('zreb','zreb','زرب',['se dépêcher, aller vite'],('a1-13-meteo',0,1),([('5rej','zreb'),('5erj','zerb')],[('خرج','زرب')]),conj(['me dépêche','te dépêches','se dépêche','nous dépêchons','vous dépêchez','se dépêchent'],'dépêché','se dépêcher'),'regulier','sentences.csv:12669','La source donne « nzerbou » ; les autres formes suivent le modèle de 5rej.',[
 "kayzreb f lheDra. || Il va vite| en| parlant.",
 "zreb, ttran ghadi ymchi! || Dépêche-toi,| le train| va| partir !",
 "ma_tzerbouch, 3endna lwe9t. || Ne vous dépêchez pas,| nous avons| le temps.",
 "zrebt, w nsit ssarout. || Je me suis dépêché,| et| j’ai oublié| la clé.",
 "3lach katzerbi? || Pourquoi| te dépêches-tu ?",
 "5aSSna nzerbou, lma7eTTa b3ida. || Il faut que| nous nous dépêchions,| la gare| est loin.",
 "chchifour zreb bezzaf. || Le chauffeur| est allé|2 très|1 vite.",
 "nnas dima kayzerbou f SSba7. || Les gens|2 se dépêchent|1 toujours| le| matin."])

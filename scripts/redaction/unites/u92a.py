from comp import *
import u91a
u=Unite('b2-92-bilan',('b2-92',)); u.theme='expressions'
u.defs('''
kimma_kan_l7al ; كيمّا كان الحال ; expression ; kimma-kan-l7al ; - ; quoi qu’il en soit
fekkertini ; فكّرتيني ; verbe ; fekkertini ; fekkerti.فكّرتي.r+ni.ني.o ; tu me fais penser, tu me rappelles
fekkertini_f ; فكّرتيني ف ; expression ; fekkertini ; - ; tu me fais penser à
sa3a_sa3ida ; ساعة سعيدة ; expression ; sa3a-sa3ida ; - ; quel plaisir
ba9i_3a9el ; باقي عاقل ; expression ; ba9i-3a9el ; - ; il se souvient encore ; à un homme : tu te souviens ?
ba9a_3a9la ; باقا عاقلة ; expression ; ba9i-3a9el ; - ; elle se souvient encore ; à une femme : tu te souviens ?
ba9yin_3a9lin ; باقيين عاقلين ; expression ; ba9i-3a9el ; - ; ils se souviennent encore ; vous vous souvenez ?
lwe9t_kayTir ; الوقت كيطير ; expression ; lwe9t-kaytir ; - ; le temps file
b7ala_f_darkoum ; بحالا ف داركم ; expression ; b7ala-f-darkoum ; - ; comme chez toi
men_9elbi ; من قلبي ; expression ; men-9elbi ; - ; de tout cœur
tmetta3 ; تمتّع ; verbe ; tmetta3 ; - ; profite (de, avec b)
tmett3i ; تمتّعي ; verbe ; tmetta3 ; - ; profite, à une femme
tmett3ou ; تمتّعو ; verbe ; tmetta3 ; - ; profitez
ntmett3ou ; نتمتّعو ; verbe ; tmetta3 ; - ; profiter, avec « nous »
f_l9arib_l3ajil ; ف القريب العاجل ; expression ; f-l9arib-l3ajil ; - ; très bientôt
7eDD_sa3id ; حظّ سعيد ; expression ; 7edd-sa3id ; - ; bonne chance
aji_zourni ; أجي زورني ; expression ; aji-zourni ; - ; viens me voir
ajiw_zourouni ; أجيو زوروني ; expression ; aji-zourni ; - ; venez me voir
aji_w_zourni ; أجي و زورني ; expression ; aji-zourni ; - ; viens me voir
aji_zourna ; أجي زورنا ; expression ; aji-zourni ; - ; viens nous voir
aji_zourina ; أجي زورينا ; expression ; aji-zourni ; - ; viens nous voir, à une femme
Sada9a ; صداقة ; nom ; sada9a ; - ; une amitié
SSada9a ; الصداقة ; nom ; sada9a ; S.ال.a+Sada9a.صداقة.r ; l’amitié
f_7yati ; ف حياتي ; expression ; f-7yati ; - ; de ma vie
f_7yatek ; ف حياتك ; expression ; f-7yati ; - ; de ta vie
f_7yatha ; ف حياتها ; expression ; f-7yati ; - ; de sa vie, à elle
ma_tterddedch ; ما تتردّدش ; verbe ; ma-tterddedch ; - ; n’hésite pas
ma_tterdddich ; ما تتردّديش ; verbe ; ma-tterddedch ; - ; n’hésite pas, à une femme
ma_tterdddouch ; ما تتردّدوش ; verbe ; ma-tterddedch ; - ; n’hésitez pas
kan9der_nhDer ; كنقدر نهضر ; expression ; kan9der-nhder ; - ; je peux parler, je sais parler
kat9der_thDer ; كتقدر تهضر ; expression ; kan9der-nhder ; - ; tu peux parler, tu sais parler
ma_kount_kan9der_nhDer ; ما كنت كنقدر نهضر ; expression ; kan9der-nhder ; - ; je ne pouvais pas parler
lmawaDi3 ; المواضيع ; nom ; lmawadi3 ; - ; les sujets
rasek ; راسك ; nom ; a1-09-ras ; ras.راس.r+ek.ك.o ; toi-même, ta tête
liyam ; الليام ; nom ; - ; - ; les jours
De7kou ; ضحكو ; verbe ; b1-51-d7ek ; - ; ils ont ri
trej3i ; ترجعي ; verbe ; a2-18-rje3 ; - ; revenir, avec « tu », à une femme
Tiyyeb ; طيّب ; verbe ; a1-08-tiyyeb ; - ; cuisine, ordre
ketbi ; كتبي ; verbe ; a1-14-kteb ; - ; écris, à une femme
De7kou_3liya ; ضحكو عليّ ; expression ; b1-51-d7ek ; - ; ils ont ri de moi
kont_kanghleT ; كنت كنغلط ; expression ; - ; - ; je me trompais
nerje3 ; نرجع ; verbe ; a2-18-rje3 ; - ; revenir, avec « je »
n3ellem ; نعلّم ; verbe ; b1-53-3ellem ; - ; enseigner, avec « je »
n3ellmou ; نعلّمو ; verbe ; b1-53-3ellem ; - ; enseigner, avec « nous »
telfan ; تالف ; adjectif ; a1-10-tleft ; - ; perdu
meghribiya ; مغربية ; adjectif ; - ; - ; marocaine
lketba ; الكتبة ; nom ; - ; - ; l’écriture
SSef7a ; الصفحة ; nom ; - ; - ; la page
Sef7a ; صفحة ; nom ; - ; - ; une page
ddefter ; الدفتر ; nom ; b1-53-defter ; - ; le cahier
ghelTat ; غلطات ; nom ; - ; - ; des erreurs
tewwelti ; طوّلتي ; verbe ; - ; - ; tu as tardé
sma3touni ; سمعتوني ; verbe ; a2-30-sme3 ; - ; vous m’avez entendu
ghadi_twe77echkoum ; غادي نتوحّشكم ; verbe ; - ; - ; vous allez me manquer
9rit ; قريت ; verbe ; - ; - ; j’ai lu, j’ai étudié
tnsani ; تنساني ; verbe ; a2-35-nsa ; - ; m’oublier, avec « tu »
ma_tensanach ; ما تنساناش ; verbe ; a2-35-nsa ; - ; ne nous oublie pas
ma_tensawnich ; ما تنساونيش ; verbe ; a2-35-nsa ; - ; ne m’oubliez pas
katketbi ; كتكتبي ; verbe ; a2-28-kteb ; - ; tu écris, à une femme
nbedlou ; نبدّلو ; verbe ; a2-21-beddel ; - ; changer, avec « nous »
De7kna ; ضحكنا ; verbe ; b1-51-d7ek ; - ; nous avons ri
tlefna ; تلفنا ; verbe ; a1-10-tleft ; - ; nous nous sommes perdus
mouhimma ; مهمّة ; adjectif ; b1-39-mouhimm ; - ; importante
7ellat ; حلّات ; verbe ; a1-07-7ell ; - ; elle a ouvert
ghelTati ; غلطاتي ; nom ; - ; ghelTat.غلطات.r+i.ي.o ; mes erreurs
tebday ; تبداي ; verbe ; b1-41-bda ; - ; commencer, avec « tu », à une femme
zour ; زور ; verbe ; a2-32-zar ; - ; rends visite
mchina ; مشينا ; verbe ; a1-05-mcha ; - ; nous sommes allés
''')
pron=u91a.pron
Tm=('a2-26-projets',0,0); Dm=('a1-14-telephone',0,0)
u.verbe('tfekker','tfekker','تفكّر',['se souvenir, se rappeler'],Tm,([('t3ellem','tfekker'),('t3ellm','tfekkr'),('3ellem','fekker'),('3ellm','fekkr')],[('تعلّم','تفكّر')]),pron(['souviens','souviens','souvient','souvenons','souvenez','souviennent'],'souvenu','souvenir'),'regulier','sentences.csv:6091','La source donne « tfekkerti » ; les autres formes suivent le modèle de t3ellem.',[
 "wach tfekkerti l5ariTa? || Est-ce que| tu t’es souvenu de| la carte ?",
 "tfekkert nhar jit l lmeghrib. || Je me souviens du| jour| où je suis venu| au| Maroc.",
 "ghadi ntfekker had llila dima. ||0,1 Je me souviendrai de|2 cette|3 nuit|4 toujours.",
 "ma_tfekkertch smiytou! || Je ne me suis pas souvenu| de son nom !",
 "tfekker: llewla b atay, ttanya b ssekkar! || Souviens-toi :| la première| avec| du thé,| la deuxième| avec| du sucre !".replace("tfekker: llewla b atay, ttanya b ssekkar! || Souviens-toi :| la première| avec| du thé,| la deuxième| avec| du sucre !","tfekker: lbab llewel, machi ttani! || Souviens-toi :| la porte|2 numéro un,| pas| la deuxième !"),
 "jeddi kaytfekker koulchi. || Mon grand-père| se souvient de| tout.",
 "tfekkerna l7efla, w De7kna. || Nous nous sommes souvenus de| la fête,| et| nous avons ri.",
 "wach kattfekkrou lyoum llewel? || Est-ce que| vous vous souvenez du| jour|2 premier ?".replace("| vous vous souvenez du| jour|2 premier ?","| vous vous souvenez du|3 premier|2 jour ?")])
u.verbe('ferre7','ferre7','فرّح',['faire plaisir à, rendre heureux'],Dm,([('3eyyeT','ferre7'),('3eyyT','ferr7')],[('عيّط','فرّح')]),conj(['fais plaisir','fais plaisir','fait plaisir','faisons plaisir','faites plaisir','font plaisir'],'fait plaisir','faire plaisir'),'regulier','sentences.csv:8334','La source donne « ferre7ni » et « kayferre7 » ; les autres formes suivent le modèle de 3eyyeT.',[
 "hadchi kayferre7! || Ça| fait plaisir !",
 "ferre7ti wladi bezzaf, choukran! || Tu as fait|2 très|0 plaisir|1 à mes enfants,|3 merci !",
 "chnou kayferre7 wladek? || Qu’est-ce qui| fait plaisir| à tes enfants ?",
 "ghadi nferre7 mama b had ttSwira. ||0,1 Je vais faire plaisir|2 à ma mère|3 avec|4 cette|5 photo.",
 "ferr7ou jeddi b mousi9a 9dima. || Ils ont fait plaisir| à mon grand-père| avec| de la musique| ancienne.",
 "l5bar ma_ferre7ch lmoudir. || La nouvelle| n’a pas fait plaisir| au directeur.",
 "ferre7 mratek: Tiyyeb nta! || Fais plaisir| à ta femme :| cuisine,| toi !",
 "ferre7na jjiran b l7elwa. || Nous avons fait plaisir| aux voisins| avec| des gâteaux."])

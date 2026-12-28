from comp import *
u=Unite('b1-50-ramadan',('b1-50',)); u.theme='ramadan'
N=u.nom
N('jou3','جوع','jou3','faim','la faim')
N('3Tech','عطش','3tech','soif','la soif')
N('Ta9a','طاقة','ta9a','énergie','l’énergie')
N('mouslim','مسلم','mouslim','musulman','le musulman')
N('lamboutiyaj','لامبوتياج','lamboutiyaj','embouteillage','l’embouteillage')
N('wejba','وجبة','wejba','repas','le repas')
N('taw9it','توقيت','taw9it','horaire','l’horaire')
N('neffar','نفّار','neffar','neffar','le neffar')
N('sellou','سلّو','sellou','sellou','le sellou')
N('ni3ma','نعمة','ni3ma','bienfait','le bienfait')
N('hilal','هلال','hilal','croissant de lune','le croissant de lune')
N('2imam','إمام','2imam','imam','l’imam')
N('9our2an','قرآن','9our2an','Coran','le Coran')
N('n3as','نعاس','n3as','sommeil','le sommeil')
N('9ayloula','قيلولة','9ayloula','sieste','la sieste')
N('rijim','ريجيم','rijim','régime','le régime')
N('s7our','سحور','s7our','repas d’avant l’aube','le repas d’avant l’aube')
N('fjer','فجر','fjer','aube','l’aube')
N('zakat','زكاة','zakat','aumône obligatoire','l’aumône obligatoire')
u.defs('''
fina ; فينا ; preposition ; a1-01-f ; f.ف.P+ina.ينا.o ; en nous
dayer ; داير ; adjectif ; a1-01-dar ; - ; qui fait, qui suit
9rib ; قريب ; adverbe ; a1-05-9rib ; - ; bientôt, presque
yallah ; يلاه ; adverbe ; a1-13-yallah ; - ; à l’instant, venir de
7sen ; حسن ; adjectif ; a1-09-7sen ; - ; meilleur
koulchi ; كولشي ; pronom ; a1-07-koulchi ; - ; tout le monde
wa7ed_llila ; واحد الليلة ; expression ; a2-21-lila ; - ; une nuit
sme3 ; سمع ; verbe ; a2-30-sme3 ; - ; écoute
kanmout ; كنموت ; verbe ; b1-37-mat ; kan.كن.p+mout.موت.r ; je meurs
9erreb ; قرّب ; verbe ; - ; - ; il s’approche, il est sur le point de
ttarawi7 ; التراويح ; nom ; tarawi7 ; t.ال.a+tarawi7.تراويح.r ; les tarawih
tarawi7 ; تراويح ; nom ; tarawi7 ; - ; tarawih
mse5se5 ; مسخسخ ; adjectif ; mse5se5 ; - ; épuisé
mse5s5a ; مسخسخة ; adjectif ; mse5se5 ; mse5s5.مسخسخ.r+a.ة.s ; épuisée
mse5s5in ; مسخسخين ; adjectif ; mse5se5 ; mse5s5.مسخسخ.r+in.ين.s ; épuisés
tchehhit ; تشهّيت ; verbe ; tchehhit ; tchehhi.تشهّي.r+t.ت.s ; j’ai envie de (manger)
tchehhiti ; تشهّيتي ; verbe ; tchehhit ; tchehhi.تشهّي.r+ti.تي.s ; tu as envie de (manger)
tchehhina ; تشهّينا ; verbe ; tchehhit ; tchehhi.تشهّي.r+na.نا.s ; nous avons envie de (manger)
mslou9 ; مسلوق ; adjectif ; mslou9 ; - ; bouilli
9lil ; قليل ; adjectif ; 9lil ; - ; rare, peu
9lila ; قليلة ; adjectif ; 9lil ; 9lil.قليل.r+a.ة.s ; rare
sehran ; سهران ; adjectif ; sehran ; - ; qui veille tard
sehranin ; سهرانين ; adjectif ; sehran ; sehran.سهران.r+in.ين.s ; qui veillent tard
3gezt ; عڭزت ; verbe ; 3gezt ; 3gez.عڭز.r+t.ت.s ; j’ai la flemme
fay9 ; فايق ; adjectif ; fay9 ; - ; réveillé
fay9a ; فايقة ; adjectif ; fay9 ; fay9.فايق.r+a.ة.s ; réveillée
fay9in ; فايقين ; adjectif ; fay9 ; fay9.فايق.r+in.ين.s ; réveillés
meskin ; مسكين ; adjectif ; meskin ; - ; le pauvre
meskina ; مسكينة ; adjectif ; meskin ; meskin.مسكين.r+a.ة.s ; la pauvre
msaken ; مساكن ; nom ; meskin ; - ; pauvres gens
lmsaken ; المساكن ; nom ; meskin ; l.ال.a+msaken.مساكن.r ; les pauvres
3amal_5ayri ; عمل خيري ; expression ; 3amal-5ayri ; - ; action de charité
lilt_l9der ; ليلة القدر ; expression ; lilt-l9der ; - ; la nuit du Destin
mouslima ; مسلمة ; nom ; mouslim ; mouslim.مسلم.r+a.ة.s ; musulmane
mouslimin ; مسلمين ; nom ; mouslim ; mouslim.مسلم.r+in.ين.s ; musulmans
wejbat ; وجبات ; nom ; wejba ; wejb.وجب.r+at.ات.s ; repas
Sayem ; صايم ; adjectif ; sam ; - ; qui jeûne
Sayma ; صايمة ; adjectif ; sam ; Saym.صايم.r+a.ة.s ; qui jeûne, au féminin
Saymin ; صايمين ; adjectif ; sam ; Saym.صايم.r+in.ين.s ; qui jeûnent
jani ; جاني ; verbe ; a1-05-ja ; ja.جا.r+ni.ني.o ; il m’est venu
jak ; جاك ; verbe ; a1-05-ja ; ja.جا.r+k.ك.o ; il t’est venu
jah ; جاه ; verbe ; a1-05-ja ; ja.جا.r+h.ه.o ; il lui est venu
kayjini ; كيجيني ; verbe ; a1-05-ja ; kay.كي.p+ji.جي.r+ni.ني.o ; il me vient
kayjib_liya ; كيجيب ليا ; expression ; a2-17-jab ; - ; ça me donne
katjib_liya ; كتجيب ليا ; expression ; a2-17-jab ; - ; elle me donne
katjib ; كتجيب ; verbe ; a2-17-jab ; kat.كت.p+jib.جيب.r ; elle donne, elle apporte
men_be3d_ma ; من بعد ما ; connecteur ; a1-05-men-be3d ; - ; après que, une fois que
yedden ; يدّن ; verbe ; - ; y.ي.p+edden.دّن.r ; qu’il appelle à la prière
2edden ; أدّن ; verbe ; - ; - ; il a appelé à la prière
nfeTrou ; نفطرو ; verbe ; a1-08-fter ; n.ن.p+feTr.فطر.r+ou.و.s ; rompre le jeûne, avec « nous »
tfeTrou ; تفطرو ; verbe ; a1-08-fter ; t.ت.p+feTr.فطر.r+ou.و.s ; rompre le jeûne, avec « vous »
nfTer ; نفطر ; verbe ; a1-08-fter ; n.ن.p+fTer.فطر.r ; rompre le jeûne, avec « je »
fTerna ; فطرنا ; verbe ; a1-08-fter ; fTer.فطر.r+na.نا.s ; nous avons rompu le jeûne
fTert ; فطرت ; verbe ; a1-08-fter ; fTer.فطر.r+t.ت.s ; j’ai rompu le jeûne
fTour ; فطور ; nom ; a1-08-ftour ; - ; rupture du jeûne
nmout ; نموت ; verbe ; b1-37-mat ; n.ن.p+mout.موت.r ; mourir, avec « je »
nn3es ; ننعس ; verbe ; a1-09-n3es ; n.ن.p+n3es.نعس.r ; dormir, avec « je »
katne3sou ; كتنعسو ; verbe ; a1-09-n3es ; kat.كت.p+ne3s.نعس.r+ou.و.s ; vous dormez
kanne3sou ; كننعسو ; verbe ; a1-09-n3es ; kan.كن.p+ne3s.نعس.r+ou.و.s ; nous dormons
ySelli ; يصلّي ; verbe ; a2-32-kanselli ; y.ي.p+Selli.صلّي.r ; prier, avec « il »
kaySelliw ; كيصلّيو ; verbe ; a2-32-kanselli ; kay.كي.p+Selli.صلّي.r+w.و.s ; ils prient
Sellina ; صلّينا ; verbe ; a2-32-kanselli ; Selli.صلّي.r+na.نا.s ; nous avons prié
kan5erjou ; كنخرجو ; verbe ; a1-13-5rej ; kan.كن.p+5erj.خرج.r+ou.و.s ; nous sortons
5erjou ; خرجو ; verbe ; a1-13-5rej ; 5erj.خرج.r+ou.و.s ; ils sont sortis
kaychriw ; كيشريو ; verbe ; a1-04-chra ; kay.كي.p+chri.شري.r+w.و.s ; ils achètent
nchriw ; نشريو ; verbe ; a1-04-chra ; n.ن.p+chri.شري.r+w.و.s ; acheter, avec « nous »
kattemchiw ; كتمشيو ; verbe ; a1-05-mcha ; kat.كت.p+mchi.مشي.r+w.و.s ; vous allez
fa9et ; فاقت ; verbe ; a1-12-fa9 ; fa9.فاق.r+et.ت.s ; elle s’est réveillée
fa9ou ; فاقو ; verbe ; a1-12-fa9 ; fa9.فاق.r+ou.و.s ; ils se sont réveillés
kayfiyye9 ; كيفيّق ; verbe ; a1-12-fa9 ; kay.كي.p+fiyye9.فيّق.r ; il réveille
fiyye9ni ; فيّقني ; verbe ; a1-12-fa9 ; fiyye9.فيّق.r+ni.ني.o ; réveille-moi
kantse77rou ; كنتسحّرو ; verbe ; s7our ; kan.كن.p+tse77r.تسحّر.r+ou.و.s ; nous mangeons avant l’aube
tse77er ; تسحّر ; verbe ; s7our ; - ; il a mangé avant l’aube
tse77ert ; تسحّرت ; verbe ; s7our ; tse77er.تسحّر.r+t.ت.s ; j’ai mangé avant l’aube
7oumtna ; حومتنا ; nom ; a1-07-7ouma ; 7oumt.حومت.r+na.نا.o ; notre quartier
smitou ; سميتو ; nom ; a1-01-smiya ; smit.سميت.r+ou.و.o ; son nom, il s’appelle
l9awh ; لقاوه ; verbe ; a2-22-l9a ; l9a.لقا.r+w.و.s+h.ه.o ; ils l’ont trouvé
TTnajer ; الطناجر ; nom ; a2-24-tenjra ; T.ال.a+Tnajer.طناجر.r ; les marmites
lm3al9 ; المعالق ; nom ; a2-17-m3el9a ; l.ال.a+m3al9.معالق.r ; les cuillères
kanferr9ou ; كنفرّقو ; verbe ; - ; kan.كن.p+ferr9.فرّق.r+ou.و.s ; nous distribuons
kayferr9ou ; كيفرّقو ; verbe ; - ; kay.كي.p+ferr9.فرّق.r+ou.و.s ; ils distribuent
Sberti ; صبرتي ; verbe ; sber ; Sber.صبر.r+ti.تي.s ; tu as patienté
msafer ; مسافر ; adjectif ; a1-16-msafer ; - ; en voyage
ba9i ; باقي ; adjectif ; b1-37-ba9i ; - ; encore, il reste
ma_kla ; ما كلا ; verbe ; a1-04-kla ; - ; il n’a pas mangé
charekna ; شاركنا ; verbe ; b1-47-charek ; charek.شارك.r+na.نا.s ; nous avons participé
kan3Tiw ; كنعطيو ; verbe ; a2-32-3ta ; kan.كن.p+3Ti.عطي.r+w.و.s ; nous donnons
kaytbeddel ; كيتبدّل ; verbe ; b1-37-tbeddel ; kay.كي.p+tbeddel.تبدّل.r ; il change
rreb3a ; الربعة ; nombre ; a1-04-reb3a ; r.ال.a+reb3a.ربعة.r ; quatre heures
7rira ; حريرة ; nom ; a1-08-7rira ; - ; harira, soupe
lmal7a ; المالحة ; adjectif ; a1-08-male7 ; l.ال.a+mal7a.مالحة.r ; salée
ma_katb9ach ; ما كتبقاش ; verbe ; b1-40-b9a ; - ; elle ne reste pas
kat3mer ; كتعمر ; verbe ; - ; kat.كت.p+3mer.عمر.r ; elle se remplit
nmchiw ; نمشيو ; verbe ; a1-05-mcha ; n.ن.p+mchi.مشي.r+w.و.s ; partir, avec « nous »
nsaliw ; نساليو ; verbe ; a1-06-sala ; n.ن.p+sali.سالي.r+w.و.s ; finir, avec « nous »
twjed ; توجد ; verbe ; a2-20-wejjed ; t.ت.p+wjed.وجد.r ; être prête
ghadi_yedden ; غادي يدّن ; verbe ; - ; - ; il va appeler à la prière
katb9aw ; كتبقاو ; verbe ; b1-40-b9a ; kat.كت.p+b9a.بقا.r+w.و.s ; vous restez
ytse77rou ; يتسحّرو ; verbe ; s7our ; y.ي.p+tse77r.تسحّر.r+ou.و.s ; manger avant l’aube, avec « ils »
ma_fa9 ; ما فاق ; verbe ; a1-12-fa9 ; - ; il ne s’est (pas) réveillé
ma_tse77er ; ما تسحّر ; verbe ; s7our ; - ; il n’a (pas) mangé avant l’aube
ssetta ; الستة ; nombre ; a1-04-setta ; s.ال.a+setta.ستة.r ; six heures
ma_tchri ; ما تشري ; verbe ; a1-04-chra ; - ; n’achète (rien)
wejjedt ; وجّدت ; verbe ; a2-20-wejjed ; wejjed.وجّد.r+t.ت.s ; j’ai préparé
ywSel ; يوصل ; verbe ; a1-16-wsel ; y.ي.p+wSel.وصل.r ; arriver, avec « il »
bSSe7a ; بالصحة ; expression ; a1-03-bse7tek ; - ; à ta santé, bon appétit
nchriwh ; نشريوه ; verbe ; a1-04-chra ; n.ن.p+chri.شري.r+w.و.s+h.ه.o ; l’acheter, avec « nous »
3gezti ; عڭزتي ; verbe ; 3gezt ; 3gez.عڭز.r+ti.تي.s ; tu as la flemme
tSelli ; تصلّي ; verbe ; a2-32-kanselli ; t.ت.p+Selli.صلّي.r ; prier, avec « tu »
ghadi_ysali ; غادي يسالي ; verbe ; a1-06-sala ; - ; il va finir
l3amal_5ayri ; العمل خيري ; expression ; 3amal-5ayri ; - ; une action de charité
y3awnou ; يعاونو ; verbe ; a2-25-3awen ; y.ي.p+3awn.عاون.r+ou.و.o ; qu’il l’aide
bismillah ; باسم الله ; expression ; - ; - ; au nom de Dieu, bon appétit
koul ; كل ; adjectif ; - ; - ; chaque
''')
u.verbe('sam','Sam','صام',['jeûner'],('a2-32-fetes',1,0),([('zour','Soum'),('zar','Sam'),('zer','Sem')],[('زور','صوم'),('زار','صام'),('زر','صم')]),conj(['jeûne','jeûnes','jeûne','jeûnons','jeûnez','jeûnent'],'jeûné','jeûner'),'creux','sentences.csv:7198','La source donne ghatSoum et kaySoum ; les autres formes suivent le modèle de zar. Celui qui jeûne : Sayem, au féminin Sayma. Le nom : SSyam.',[
 "Semt nhar wa7ed. || J’ai jeûné|2 un |1jour.",
 "wach Semti lbare7? || Est-ce que| tu as jeûné| hier ?",
 "salma Samt m3a l3a2ila. || Salma| a jeûné| avec| la famille.",
 "7na kanSoumou f remDan. || Nous,| nous jeûnons| pendant| le ramadan.",
 "weldi mazal Sghir, ma_kaySoumch. || Mon fils|1 est encore |2petit,| il ne jeûne pas.",
 "ghadi_tSoum ghedda? || Tu vas jeûner| demain ?",
 "Soum ghir ila 9derti. || Jeûne| seulement| si| tu peux.",
 "bghina nSoumou nhar l5mis. || Nous voulons| jeûner|2,3 jeudi."])
u.verbe('sber','Sber','صبر',['patienter','supporter'],('a2-33-administration',1,0),([('dfe3','Sber'),('def3','Sebr')],[('دفع','صبر')]),conj(['patiente','patientes','patiente','patientons','patientez','patientent'],'patienté','patienter'),'regulier','sentences.csv:1841','La source donne nSber et l’ordre Sber ; les autres formes suivent le modèle de dfe3. Avec m3a, « être patient avec » ; avec 3la et une chose, « se passer de ».',[
 "Sbert neSS nhar. || J’ai patienté|1,2 une demi-journée.",
 "wach Sberti bezzaf? || Est-ce que| tu as patienté| longtemps ?",
 "mama Sebrat m3aya. || Ma mère| a été patiente| avec moi.",
 "kanSber 3la lmakla, machi 3la l9ahwa! || Je me passe|1 de| nourriture,| pas| de| café !",
 "ma_9dertch nSber. || Je n’ai pas pu| patienter.",
 "ghadi_nSebrou chwiya. || Nous allons patienter| un peu.",
 "Sber m3aya! || Sois patient| avec moi !",
 "5aSSek tSber 7ettal lmeghreb. || Tu dois| patienter| jusqu’au| coucher du soleil."])

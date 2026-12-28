from comp import *
u=Unite('b1-48-traditions',('b1-48',)); u.theme='traditions'
N=u.nom
N('t9lid','تقليد','t9lid','tradition','la tradition')
N('ta9afa','ثقافة','ta9afa','culture','la culture')
N('jil','جيل','jil','génération','la génération')
N('ramz','رمز','ramz','symbole','le symbole')
N('diyana','ديانة','diyana','religion','la religion')
N('Syam','صيام','syam','jeûne','le jeûne')
N('ne7s','نحس','ne7s','malchance','la malchance')
N('fe55ar','فخّار','fe55ar','poterie','la poterie')
N('m3ellem','معلّم','m3ellem','maître artisan','le maître artisan')
N('Sen3a','صنعة','sen3a','savoir-faire','le savoir-faire')
N('7el9a','حلقة','7el9a','cercle de spectateurs','le cercle de spectateurs')
N('9a3ida','قاعدة','9a3ida','règle','la règle')
N('rfissa','رفيسة','rfissa','rfissa','la rfissa')
N('Siniya','صينية','siniya','plateau','le plateau')
N('gnaza','ڭنازة','gnaza','enterrement','l’enterrement')
N('m9raj','مقراج','m9raj','bouilloire','la bouilloire')
N('malik','ملك','lmalik','roi','le roi')
N('chTi7','شطيح','chti7','danse','la danse')
u.defs('''
t9alid ; تقاليد ; nom ; t9lid ; - ; traditions
tt9alid ; التقاليد ; nom ; t9lid ; t.ال.a+t9alid.تقاليد.r ; les traditions
jdoud ; جدود ; nom ; jdoud ; - ; ancêtres
jdoudna ; جدودنا ; nom ; jdoud ; jdoud.جدود.r+na.نا.o ; nos ancêtres
jdoudkoum ; جدودكم ; nom ; jdoud ; jdoud.جدود.r+koum.كم.o ; vos ancêtres
jdoudhoum ; جدودهم ; nom ; jdoud ; jdoud.جدود.r+houm.هم.o ; leurs ancêtres
wret ; ورت ; verbe ; wret ; - ; il a hérité
wretna ; ورتنا ; verbe ; wret ; wret.ورت.r+na.نا.s ; nous avons hérité
wretnaha ; ورتناها ; verbe ; wret ; wret.ورت.r+na.نا.s+ha.ها.o ; nous l’avons héritée
jakoum ; جاكم ; verbe ; a1-05-ja ; ja.جا.r+koum.كم.o ; il vous est venu
ba9ya ; باقية ; adjectif ; - ; ba9y.باقي.r+a.ة.s ; elle reste, encore
ja ; جا ; verbe ; a1-05-ja ; - ; il est venu, il vient
jat ; جات ; verbe ; a1-05-ja ; ja.جا.r+t.ت.s ; elle est venue, elle vient
jaya ; جاية ; adjectif ; a1-05-ja ; jay.جاي.r+a.ة.s ; elle vient, venant
llah_yr7em_lik_lwalidin ; الله يرحم ليك الوالدين ; expression ; llah-yr7em-lwalidin ; - ; que Dieu bénisse tes parents
koul ; كل ; adjectif ; - ; - ; chaque
wretouh ; ورتوه ; verbe ; wret ; wret.ورت.r+ou.و.s+h.ه.o ; ils l’ont hérité
wrethoum ; ورتهم ; verbe ; wret ; wret.ورت.r+houm.هم.o ; il les a hérités
wretha ; ورتها ; verbe ; wret ; wret.ورت.r+ha.ها.o ; il l’a héritée
l2adan ; الأدان ; nom ; l2adan ; l.ال.a+2adan.أدان.r ; l’appel à la prière
d3i ; دعي ; verbe ; d3i ; - ; prie, fais une prière
kayd3i ; كيدعي ; verbe ; d3i ; kay.كي.p+d3i.دعي.r ; il prie
lbaraka ; البركة ; nom ; lbaraka ; l.ال.a+baraka.بركة.r ; la bénédiction
kan5eyyeT ; كنخيّط ; verbe ; kan5eyyet ; kan.كن.p+5eyyeT.خيّط.r ; je couds
kat5eyyeT ; كتخيّط ; verbe ; kan5eyyet ; kat.كت.p+5eyyeT.خيّط.r ; elle coud
5eyyeTt ; خيّطت ; verbe ; kan5eyyet ; 5eyyeT.خيّط.r+t.ت.s ; j’ai cousu
gnawa ; ڭناوة ; nom ; gnawa ; - ; les Gnawa
l7ajj ; الحاج ; nom ; l7ajj ; l.ال.a+7ajj.حاج.r ; el-Hajj, titre
l7ajja ; الحاجة ; nom ; l7ajj ; l.ال.a+7ajj.حاج.r+a.ة.s ; el-Hajja, titre
Se77tek ; صحّتك ; nom ; a1-09-se77a ; Se77t.صحّت.r+ek.ك.o ; ta santé
lmeghribiya ; المغربية ; adjectif ; a1-01-meghribi ; l.ال.a+meghribiya.مغربية.r ; marocaine
tSwirt ; تصويرة ; nom ; a1-02-tswira ; - ; la photo de
kankebbou ; كنكبّو ; verbe ; a2-24-kebb ; kan.كن.p+kebb.كبّ.r+ou.و.s ; nous versons
kattakel ; كتتاكل ; verbe ; a1-04-kla ; kat.كت.p+takel.تاكل.r ; elle se mange
kaytzad ; كيتزاد ; verbe ; a2-33-tzadit ; kay.كي.p+tzad.تزاد.r ; il naît
chi_derri ; شي درّي ; expression ; a2-22-drari ; - ; un enfant
kayle3bou ; كيلعبو ; verbe ; a1-15-l3eb ; kay.كي.p+le3b.لعب.r+ou.و.s ; ils jouent
koul_3am ; كل عام ; expression ; - ; - ; chaque année
koul_jjem3a ; كل جمعة ; expression ; a1-06-jem3a ; - ; chaque vendredi
koul_lila ; كل ليلة ; expression ; a2-21-lila ; - ; chaque soir
wa7ed_llila ; واحد الليلة ; expression ; a2-21-lila ; - ; un soir
kattjme3 ; كتتجمع ; verbe ; a2-32-kantjem3ou ; kat.كت.p+tjme3.تجمع.r ; elle se réunit
ddar_lkbira ; الدار الكبيرة ; expression ; a1-01-dar ; - ; la grande maison, la maison des grands-parents
kaylebsou ; كيلبسو ; verbe ; a1-11-lbes ; kay.كي.p+lebs.لبس.r+ou.و.s ; ils portent
kataklou ; كتاكلو ; verbe ; a1-04-kla ; kat.كت.p+akl.اكل.r+ou.و.s ; vous mangez
kataklouha ; كتاكلوها ; verbe ; a1-04-kla ; kat.كت.p+akl.اكل.r+ou.و.s+ha.ها.o ; vous la mangez
kay7tarmou ; كيحتارمو ; verbe ; b1-39-kan7tarem ; kay.كي.p+7tarm.حتارم.r+ou.و.s ; ils respectent
nnas_lkbar ; الناس الكبار ; expression ; a1-02-kbir ; - ; les personnes âgées
kaysehrou ; كيسهرو ; verbe ; a2-18-sehra ; kay.كي.p+sehr.سهر.r+ou.و.s ; ils veillent tard
mdoun ; مدون ; nom ; a1-05-mdina ; - ; villes
kay7kiw ; كيحكيو ; verbe ; b1-41-7ka ; kay.كي.p+7ki.حكي.r+w.و.s ; ils racontent
kay7ki ; كيحكي ; verbe ; b1-41-7ka ; kay.كي.p+7ki.حكي.r ; il raconte
l9iSaS ; القصص ; nom ; a2-18-9issa ; l.ال.a+9iSaS.قصص.r ; les histoires
kaybeddel ; كيبدّل ; verbe ; a2-21-beddel ; kay.كي.p+beddel.بدّل.r ; il change
3ellmatni ; علّماتني ; verbe ; a2-26-t3ellem ; 3ellm.علّم.r+at.ات.s+ni.ني.o ; elle m’a appris
kaySelliw ; كيصلّيو ; verbe ; a2-32-kanselli ; kay.كي.p+Selli.صلّي.r+w.و.s ; ils prient
jjil_lli_be3dou ; الجيل اللي بعدو ; expression ; jil ; - ; la génération suivante
bihoum ; بيهم ; preposition ; - ; bi.بي.P+houm.هم.o ; avec eux
kliti ; كليتي ; verbe ; a1-04-kla ; kli.كلي.r+ti.تي.s ; tu as mangé
chbe3t ; شبعت ; verbe ; a1-08-chb3an ; chbe3.شبع.r+t.ت.s ; je suis rassasié
Sewwratou ; صوّراتو ; verbe ; a1-02-tswira ; Sewwr.صوّر.r+at.ات.s+ou.و.o ; elle l’a filmé
nchrat ; نشرات ; verbe ; b1-47-kanncher ; nchr.نشر.r+at.ات.s ; elle a publié
l9aha ; لقاها ; verbe ; a2-22-l9a ; l9a.لقا.r+ha.ها.o ; il l’a trouvée
lmalika ; الملكة ; nom ; lmalik ; l.ال.a+malika.ملكة.r ; la reine
me3rouf ; معروف ; adjectif ; me3rouf ; - ; connu
me3roufa ; معروفة ; adjectif ; me3rouf ; me3rouf.معروف.r+a.ة.s ; connue
me3roufin ; معروفين ; adjectif ; me3rouf ; me3rouf.معروف.r+in.ين.s ; connus
kan2amen ; كنآمن ; verbe ; kan2amen ; kan.كن.p+2amen.آمن.r ; je crois
kat2amen ; كتآمن ; verbe ; kan2amen ; kat.كت.p+2amen.آمن.r ; tu crois
b_liddin ; باليدّين ; expression ; b-liddin ; - ; à la main
llah_yr7em_lwalidin ; الله يرحم الوالدين ; expression ; llah-yr7em-lwalidin ; - ; que Dieu bénisse tes parents
kan7tafel ; كنحتافل ; verbe ; 7tafel ; kan.كن.p+7tafel.حتافل.r ; je fête
l9awa3id ; القواعد ; nom ; 9a3ida ; l.ال.a+9awa3id.قواعد.r ; les règles
l2ajyal ; الأجيال ; nom ; jil ; l.ال.a+2ajyal.أجيال.r ; les générations
men_zman ; من زمان ; expression ; b1-37-zman ; - ; depuis longtemps
kaytjem3ou ; كيتجمعو ; verbe ; a2-32-kantjem3ou ; kay.كي.p+tjem3.تجمع.r+ou.و.s ; ils se réunissent
kayji ; كيجي ; verbe ; a1-05-ja ; kay.كي.p+ji.جي.r ; il vient
kayt3awed ; كيتعاود ; verbe ; a1-14-3awed ; kay.كي.p+t3awed.تعاود.r ; il se répète
kay3awed ; كيعاود ; verbe ; a1-14-3awed ; kay.كي.p+3awed.عاود.r ; il raconte
kay3ellemha ; كيعلّمها ; verbe ; a2-26-t3ellem ; kay.كي.p+3ellem.علّم.r+ha.ها.o ; il l’enseigne
katkebb ; كتكبّ ; verbe ; a2-24-kebb ; kat.كت.p+kebb.كبّ.r ; tu verses
men_l_fou9 ; من لفوق ; expression ; a1-07-fou9 ; - ; d’en haut
rreghwa ; الرغوة ; nom ; - ; r.ال.a+reghwa.رغوة.r ; la mousse
reghwa ; رغوة ; nom ; - ; - ; mousse
kanre77bou ; كنرحّبو ; verbe ; - ; kan.كن.p+re77b.رحّب.r+ou.و.s ; nous souhaitons la bienvenue
bDDyaf ; بالضياف ; nom ; a2-18-dyaf ; b.ب.P+D.ال.a+Dyaf.ضياف.r ; aux invités
kanaklouha ; كناكلوها ; verbe ; a1-04-kla ; kan.كن.p+akl.اكل.r+ou.و.s+ha.ها.o ; nous la mangeons
chchebab ; الشباب ; nom ; - ; ch.ال.a+chebab.شباب.r ; les jeunes
pitza ; پيتزا ; nom ; - ; - ; pizza
Tleb ; طلب ; verbe ; a2-17-tleb ; - ; il a demandé, commandé
klit ; كليت ; verbe ; a1-04-kla ; kli.كلي.r+t.ت.s ; j’ai mangé
Sna3ha ; صنعها ; verbe ; a2-19-msnou3 ; Sna3.صنع.r+ha.ها.o ; il l’a fabriquée
kayDe77kou ; كيضحّكو ; verbe ; b1-47-kayde77ek ; kay.كي.p+De77k.ضحّك.r+ou.و.s ; ils font rire
wa3ra ; واعرة ; adjectif ; a1-15-wa3er ; wa3r.واعر.r+a.ة.s ; superbe
f_fransa ; ف فرنسا ; expression ; - ; - ; en France
''')
u.verbe('7tafel','7tafel','حتافل',['fêter, célébrer'],('a2-25-invitations',1,0),([('3awen','7tafel'),('3awn','7tafl')],[('عاون','حتافل')]),conj(['fête','fêtes','fête','fêtons','fêtez','fêtent'],'fêté','fêter'),'regulier','sentences.csv:5964','La source donne kay7taflou et n7taflou ; les autres formes suivent le modèle de 3awen. Pour l’Aïd, on entend aussi kan3eyydou, « nous fêtons l’Aïd ».',[
 "7tafelt b 3id_milad weldi. || J’ai fêté|1,2 l’anniversaire|3 de mon fils.",
 "wach 7tafelti b ras_l3am? || Est-ce que| tu as fêté|2,3 le nouvel an ?",
 "nadia 7taflat b SSalir jjdid. || Nadia| a fêté|2,3 son |4nouveau |3salaire.",
 "kan7taflou b l3id m3a l3a2ila. || Nous fêtons|1,2 l’Aïd| avec| la famille.",
 "ma_kan7tafelch b 3id_miladi. || Je ne fête pas|1,2 mon anniversaire.",
 "ghadi_n7taflou koulna ghedda. || Nous allons fêter ça| tous ensemble| demain.",
 "bezzaf d nnas kay7taflou b 3achoura. || Beaucoup| de| gens| fêtent|4,5 l’Achoura.",
 "7tafel m3ana! || Fais la fête| avec nous !"])
u.verbe('7afed','7afeD','حافظ',['préserver, garder'],('a2-25-invitations',1,0),([('3awen','7afeD'),('3awn','7afD')],[('عاون','حافظ')]),conj(['préserve','préserves','préserve','préservons','préservez','préservent'],'préservé','préserver'),'regulier','sentences.csv:3860','La source donne kan7afDou et n7afDou 3la ; les autres formes suivent le modèle de 3awen. Toujours avec 3la : sans 3la, 7afeD veut souvent dire « qui sait par cœur ».',[
 "7afeDt 3la tSawer jeddi. || J’ai gardé|1,2 les photos| de mon grand-père.",
 "wach 7afeDti 3la lwra9? || Est-ce que| tu as gardé|2,3 les papiers ?",
 "jeddati 7afDat 3la had SSen3a. || Ma grand-mère| a préservé|2,3 ce| savoir-faire.",
 "nnas kay7afDou 3la tt9alid. || Les gens| préservent|2,3 les traditions.",
 "ma_7afeDnach 3la koulchi. || Nous n’avons pas préservé|1,2 tout.",
 "ghadi_n7afeD 3la had l9iSSa. || Je vais garder|1,2 cette| histoire.",
 "7afeD 3la Se77tek! || Préserve|1,2 ta santé !",
 "5aSSna n7afDou 3la llougha dyalna. || Nous devons| préserver|2,4 notre |3langue."])

from comp import *
u=Unite('b2-81-agriculture',('b2-81',)); u.theme='nature'
u.defs('''
lfila7a ; الفلاحة ; nom ; fila7a ; - ; l’agriculture
fila7a ; فلاحة ; nom ; fila7a ; - ; agriculture
mouzari3 ; مزارع ; nom ; mouzari3 ; - ; un agriculteur
lmouzari3in ; المزارعين ; nom ; mouzari3 ; - ; les agriculteurs
lghella ; الغلّة ; nom ; ghella ; - ; la récolte
ghella ; غلّة ; nom ; ghella ; - ; une récolte
ssa9ya ; الساقية ; nom ; sa9ya ; - ; la rigole d’irrigation
sa9ya ; ساقية ; nom ; sa9ya ; - ; une rigole d’irrigation
ttrab ; التراب ; nom ; trab ; - ; la terre, le sol
trab ; تراب ; nom ; trab ; - ; de la terre
lbhayem ; البهايم ; nom ; bhayem ; - ; les bêtes, le bétail
bhayem ; بهايم ; nom ; bhayem ; - ; des bêtes
nn5el ; النخل ; nom ; n5el ; - ; les palmiers
n5el ; نخل ; nom ; n5el ; - ; des palmiers
zzerri3a ; الزرّيعة ; nom ; zerri3a ; - ; les graines
zerri3a ; زرّيعة ; nom ; zerri3a ; - ; des graines
l7Sad ; الحصاد ; nom ; 7sad ; - ; la moisson
7Sad ; حصاد ; nom ; 7sad ; - ; moisson
lmousem ; الموسم ; nom ; mousem ; - ; la saison
mousem ; موسم ; nom ; mousem ; - ; une saison
jjnan ; الجنان ; nom ; jnan ; - ; le verger
jnan ; جنان ; nom ; jnan ; - ; un verger
jnanat ; جنانات ; nom ; jnan ; - ; des vergers
jnanou ; جنانو ; nom ; jnan ; jnan.جنان.r+ou.و.o ; son verger
lbger ; البقر ; nom ; bger ; - ; les vaches
bger ; بقر ; nom ; bger ; - ; des vaches
ddra ; الذرة ; nom ; dra ; - ; le maïs
dra ; ذرة ; nom ; dra ; - ; du maïs
l3neb ; العنب ; nom ; 3neb ; - ; le raisin
3neb ; عنب ; nom ; 3neb ; - ; du raisin
jjelbana ; الجلبانة ; nom ; jelbana ; - ; les petits pois
jelbana ; جلبانة ; nom ; jelbana ; - ; des petits pois
lfelfla ; الفلفلة ; nom ; felfla ; - ; le poivron
felfla ; فلفلة ; nom ; felfla ; - ; un poivron
byou ; بيو ; adjectif ; bio ; - ; bio
lwra9 ; الوراق ; nom ; wra9 ; - ; les feuilles
wra9 ; وراق ; nom ; wra9 ; - ; des feuilles
lmechmach ; المشماش ; nom ; mechmach ; - ; l’abricot, les abricots
mechmach ; مشماش ; nom ; mechmach ; - ; des abricots
yabes ; يابس ; adjectif ; yabes ; - ; sec
yabsa ; يابسة ; adjectif ; yabes ; - ; sèche
yabsin ; يابسين ; adjectif ; yabes ; - ; secs
lyabes ; اليابس ; adjectif ; yabes ; - ; sec
lfa2iD ; الفائض ; nom ; fa2id ; - ; le surplus
fa2iD ; فائض ; nom ; fa2id ; - ; du surplus
mou7a ; موحا ; nom ; - ; - ; Moha
kenza ; كنزة ; nom ; - ; - ; Kenza
traktour ; تراكتور ; nom ; - ; - ; un tracteur
ttraktour ; التراكتور ; nom ; - ; - ; le tracteur
we9tou ; وقتو ; nom ; - ; we9t.وقت.r+ou.و.o ; son moment
we9tha ; وقتها ; nom ; - ; we9t.وقت.r+ha.ها.o ; son moment (d’une chose au féminin)
men_ktert ; من كترة ; expression ; - ; - ; à force de
yTib ; يطيب ; verbe ; - ; - ; mûrir, avec « il »
tTib ; تطيب ; verbe ; - ; - ; mûrir, avec « elle »
Tab ; طاب ; verbe ; - ; - ; il est mûr
Tabt ; طابت ; verbe ; - ; - ; elle est mûre
tTi7 ; تطيح ; verbe ; a1-13-ta7 ; - ; tomber, avec « elle »
yTi7 ; يطيح ; verbe ; a1-13-ta7 ; - ; tomber, avec « il »
ybred ; يبرد ; verbe ; - ; - ; se rafraîchir, avec « il »
yjiw ; يجيو ; verbe ; a1-05-ja ; - ; venir, avec « ils »
ykber ; يكبر ; verbe ; b1-37-kber ; - ; grandir, avec « il »
ysali ; يسالي ; verbe ; a1-06-sala ; - ; finir, avec « il »
galset ; ڭلست ; verbe ; a2-18-gles ; - ; elle s’est assise
galsa ; ڭالسة ; adjectif ; - ; - ; assise
katgles ; كتڭلس ; verbe ; a2-18-gles ; - ; elle s’assoit
nne7la ; النحلة ; nom ; a2-34-ne7la ; - ; l’abeille
hreb ; هرب ; verbe ; - ; - ; il s’est enfui
ssemm ; السمّ ; nom ; - ; - ; le poison
semm ; سمّ ; nom ; - ; - ; du poison
della7a ; دلّاحة ; nom ; a2-17-della7 ; - ; une pastèque
ddella7 ; الدلّاح ; nom ; a2-17-della7 ; - ; les pastèques
lwer9a ; الورقة ; nom ; - ; - ; la feuille de papier
wer9a ; ورقة ; nom ; - ; - ; une feuille de papier
l3ya ; العيا ; nom ; - ; - ; la fatigue
7tta_wa7da ; حتى واحدة ; expression ; - ; - ; aucune
SebbaTi ; صبّاطي ; nom ; a1-11-sebbat ; SebbaT.صبّاط.r+i.ي.o ; mes chaussures
choufiha ; شوفيها ; verbe ; a1-02-chaf ; choufi.شوفي.r+ha.ها.o ; regarde-la, à une femme
ghselha ; غسلها ; verbe ; - ; ghsel.غسل.r+ha.ها.o ; lave-le (mot à mot : lave-la)
jatou ; جاتو ; verbe ; - ; jat.جات.r+ou.و.o ; elle lui est venue
kans9iha ; كنسقيها ; verbe ; s9a ; kans9i.كنسقي.r+ha.ها.o ; je les arrose (mot à mot : je l’arrose)
katdouz ; كتدوز ; verbe ; a2-22-daz ; - ; elle passe
katsennaw ; كتسنّاو ; verbe ; a1-14-tsenna ; - ; vous attendez
katzre3ha ; كتزرعها ; verbe ; b1-54-zre3 ; katzre3.كتزرع.r+ha.ها.o ; tu les plantes (mot à mot : tu la plantes)
l9ou9 ; القوق ; nom ; - ; - ; les artichauts
ma_galhach ; ما ڭالهاش ; verbe ; - ; ma gal.ما ڭال.r+ha.ها.o+ch.ش.n ; il ne l’a pas dit
ma_kanchouf ; ما كنشوف ; verbe ; a1-02-chaf ; - ; je ne vois
ma_kayakoul ; ما كياكل ; verbe ; a1-04-kla ; - ; il ne mange
ma_mchat ; ما مشات ; verbe ; a1-05-mcha ; - ; elle n’est pas partie
n7eTTouha ; نحطّوها ; verbe ; a2-24-7ett ; n7eTTou.نحطّو.r+ha.ها.o ; la mettre, avec « nous »
nachfa ; ناشفة ; adjectif ; - ; - ; sèche
nd5lou ; ندخلو ; verbe ; - ; - ; entrer, avec « nous »
tekber ; تكبر ; verbe ; b1-37-kber ; - ; grandir, avec « elle »
yd5el ; يدخل ; verbe ; - ; - ; entrer, avec « il »
yebsat ; يبسات ; verbe ; - ; - ; elle a séché
zre3tiha ; زرعتيها ; verbe ; b1-54-zre3 ; zre3ti.زرعتي.r+ha.ها.o ; tu les as plantés (mot à mot : tu l’as plantée)
zzer3 ; الزرع ; nom ; - ; - ; les semailles, les cultures
kteb ; كتب ; verbe ; a2-28-kteb ; - ; il a écrit
7seb ; حسب ; verbe ; - ; - ; il a compté
2a3ezz ; أعزّ ; adjectif ; - ; - ; le plus cher à mon cœur
2achjar ; أشجار ; nom ; - ; - ; des arbres (soutenu)
5anez ; خانز ; adjectif ; - ; - ; qui sent mauvais
katSebb ; كتصبّ ; verbe ; - ; - ; elle tombe à verse
katwelli ; كتولّي ; verbe ; a2-36-wella ; - ; elle devient
kebrou ; كبرو ; verbe ; b1-37-kber ; - ; ils ont grandi
l2azwaj ; الأزواج ; nom ; - ; - ; les couples
lbidaya ; البداية ; nom ; - ; - ; le début
lfra5 ; الفراخ ; nom ; - ; - ; les petits (des oiseaux)
lglsa ; الجلسة ; nom ; - ; - ; la façon d’être assis
lounha ; لونها ; nom ; a1-11-loun ; loun.لون.r+ha.ها.o ; sa couleur
ma_mtwe99e3ch ; ما متوقّعش ; expression ; - ; - ; je ne m’attends pas
mawaDi3 ; مواضيع ; nom ; - ; - ; des sujets
mjemmda ; مجمّدة ; adjectif ; - ; - ; congelée
moubachara ; مباشرة ; adverbe ; - ; - ; directement
nbi3ouh ; نبيعوه ; verbe ; a2-19-ba3 ; nbi3ou.نبيعو.r+h.ه.o ; le vendre, avec « nous »
thezz ; تهزّ ; verbe ; - ; - ; prendre, emporter, avec « tu »
tteSwira ; التصويرة ; nom ; - ; - ; la photo
twekkel ; توكّل ; verbe ; - ; - ; nourrir, avec « tu »
yaklou ; ياكلو ; verbe ; a1-04-kla ; - ; manger, avec « ils »
zzbib ; الزبيب ; nom ; - ; - ; les raisins secs
ntbadlou ; نتبادلو ; verbe ; - ; - ; faire des échanges, avec « nous »
nel9aw ; نلقاو ; verbe ; a2-22-l9a ; - ; trouver, avec « nous »
ttewSila ; التوصيلة ; nom ; - ; - ; la livraison
lmounasiba ; المناسبة ; adjectif ; - ; - ; qui convient (soutenu)
b_ktert ; بكترة ; expression ; - ; - ; à force de
ila_kanou ; إلا كانوا ; expression ; - ; - ; s’ils étaient (ici : s’ils se sont)
tte7dou ; تّحدو ; verbe ; - ; - ; ils se sont unis
TTaba9a ; الطبقة ; nom ; - ; - ; la classe (sociale)
l3oulya ; العليا ; adjectif ; - ; - ; supérieure (soutenu)
wa5da ; واخدة ; adjectif ; - ; - ; qui a pris
t7Sed ; تحصد ; verbe ; 7sed ; - ; moissonner, avec « tu »
werri ; ورّي ; verbe ; - ; - ; montre
''')
_c=conj(['arrose','arroses','arrose','arrosons','arrosez','arrosent'],'arrosé','arroser')
def arr(t,p,pol):
    return _c(t,p,pol).replace('je arr','j’arr').replace('ne arr','n’arr')
u.verbe('s9a','s9a','سقى',['arroser, irriguer'],('b1-51-humour',0,0),([('bk','s9')],[('بك','سق')]),arr,'defectueux','sentences.csv:11032','La source donne tsqi ; les autres formes suivent le modèle de bka.',[
 "kans9i jjnan f l3chiya. || J’arrose| le verger| le| soir.",
 "wach s9iti nnebta? lyoum noubtek! || Est-ce que| tu as arrosé| la plante ?| Aujourd’hui,| c’est ton tour !",
 "ghadi ys9iw nn5el nhar_l7edd. ||0,1 Ils vont arroser| les palmiers| dimanche.",
 "s9ina zzitoun merra f simana. || Nous avons arrosé| les oliviers| une fois| par| semaine.",
 "ma_ts9ich{n’arrose_pas} daba, SSehd bezzaf! || N’arrose pas| maintenant,|3 il fait trop|2 chaud !",
 "jeddi kan kays9i b sTel. || Mon grand-père|1,2 arrosait| avec| un seau.",
 "bent 3emmi s9at jjerda kamla. ||0,1 Ma cousine| a arrosé| le jardin| entier.",
 "s9iw chchjer, 3afakoum! || Arrosez| les arbres,| s’il vous plaît !"])
u.verbe('7sed','7Sed','حصد',['moissonner, récolter'],('a1-12-journee',1,0),([('5dem','7Sed'),('5edm','7eSd'),('5dm','7Sd')],[('خدم','حصد')]),conj(['moissonne','moissonnes','moissonne','moissonnons','moissonnez','moissonnent'],'moissonné','moissonner'),'regulier',None,'Formes d’après le modèle de 5dem.',[
 "7Sedna lgme7 f telt_iyam. || Nous avons moissonné| le blé| en| trois jours.",
 "kay7eSdou men SSba7 7tta{jusque#preposition-} l l3chiya. || Ils moissonnent| du| matin|3,4 au| soir.",
 "ghadi n7eSdou lgme7 chchher jjay. ||0,1 Nous allons moissonner| le blé| le mois| prochain.",
 "jeddi 7Sed bou7dou. || Mon grand-père| a moissonné| tout seul.",
 "ma_7Sedtch had l3am, rejli kanet mherrsa. || Je n’ai pas moissonné| cette| année,| ma jambe| était| cassée.",
 "lli zre3 y7Sed. || Celui qui| a semé| récolte.",
 "7Sed lgme7 9bel chchta! || Moissonne| le blé| avant| la pluie !",
 "daba kan7eSdou b ttraktour. || Maintenant,| nous moissonnons| avec| le tracteur."])

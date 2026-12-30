from comp import *
u=Unite('b2-82-artisanat',('b2-82',)); u.theme='travail'
u.defs('''
lmet3ellem ; المتعلّم ; nom ; met3ellem ; - ; l’apprenti
met3ellem ; متعلّم ; nom ; met3ellem ; - ; un apprenti
met3ellma ; متعلّمة ; nom ; met3ellem ; - ; une apprentie
moubtadi2 ; مبتدئ ; adjectif ; moubtadi2 ; - ; débutant
moubtadi2a ; مبتدئة ; adjectif ; moubtadi2 ; - ; débutante
SSouf ; الصوف ; nom ; souf ; - ; la laine
Souf ; صوف ; nom ; souf ; - ; de la laine
TTin ; الطين ; nom ; tin ; - ; l’argile
Tin ; طين ; nom ; tin ; - ; de l’argile
nn7as ; النحاس ; nom ; n7as ; - ; le cuivre
n7as ; نحاس ; nom ; n7as ; - ; du cuivre
nne9ch ; النقش ; nom ; ne9ch ; - ; la gravure
ne9ch ; نقش ; nom ; ne9ch ; - ; une gravure
lm9eSS ; المقصّ ; nom ; m9ess ; - ; les ciseaux
m9eSS ; مقصّ ; nom ; m9ess ; - ; des ciseaux
maDi ; ماضي ; adjectif ; madi ; - ; tranchant, aiguisé
maDya ; ماضية ; adjectif ; madi ; - ; tranchante, aiguisée
ssella ; السلّة ; nom ; sella ; - ; le panier
sella ; سلّة ; nom ; sella ; - ; un panier
mlewwen ; ملوّن ; adjectif ; mlewwen ; - ; coloré
mlewwna ; ملوّنة ; adjectif ; mlewwen ; - ; colorée
mlewwnin ; ملوّنين ; adjectif ; mlewwen ; - ; colorés
2aSli ; أصلي ; adjectif ; asli ; - ; authentique
2aSliya ; أصلية ; adjectif ; asli ; - ; authentique, au féminin
nadir ; نادر ; adjectif ; nadir ; - ; rare
nadira ; نادرة ; adjectif ; nadir ; - ; rare, au féminin
ttaSmim ; التصميم ; nom ; tasmim ; - ; le modèle, le dessin
taSmim ; تصميم ; nom ; tasmim ; - ; un modèle, un dessin
ddi99a ; الدقّة ; nom ; di99a ; - ; la précision
di99a ; دقّة ; nom ; di99a ; - ; précision
b_ddi99a ; بالدقّة ; adverbe ; di99a ; - ; avec précision, exactement
rTeb ; رطب ; adjectif ; reteb ; - ; doux au toucher
reTba ; رطبة ; adjectif ; reteb ; - ; douce au toucher
reTbin ; رطبين ; adjectif ; reteb ; - ; doux au toucher, au pluriel
l7ala9at ; الحلقات ; nom ; 7ala9at ; - ; les boucles d’oreilles
7ala9at ; حلقات ; nom ; 7ala9at ; - ; des boucles d’oreilles
lbraSli ; البراصلي ; nom ; brasli ; - ; le bracelet
braSli ; براصلي ; nom ; brasli ; - ; un bracelet
lfenn ; الفنّ ; nom ; fenn ; - ; l’art
fenn ; فنّ ; nom ; fenn ; - ; un art
chchkel ; الشكل ; nom ; chkel ; - ; la forme
chkel ; شكل ; nom ; chkel ; - ; une forme
mdewwer ; مدوّر ; adjectif ; mdewwer ; - ; rond
lmdewwer ; المدوّر ; adjectif ; mdewwer ; - ; le rond
mdewwra ; مدوّرة ; adjectif ; mdewwer ; - ; ronde
mdewwrin ; مدوّرين ; adjectif ; mdewwer ; - ; ronds
mSaweb ; مصاوب ; adjectif ; msaweb ; - ; fait, fabriqué
mSawba ; مصاوبة ; adjectif ; msaweb ; - ; faite, fabriquée
mSawbin ; مصاوبين ; adjectif ; msaweb ; - ; faits, fabriqués
3emmrat ; عمّرات ; verbe ; a2-33-3emmer ; - ; elle a rempli
SSebbaT ; الصبّاط ; nom ; a1-11-sebbat ; - ; les chaussures
Sne3ou ; صنعو ; verbe ; sne3 ; Sne3.صنع.r+ou.و.o ; il l’a fabriqué
Sne3thoum ; صنعتهم ; verbe ; sne3 ; Sne3t.صنعت.r+houm.هم.o ; je les ai fabriqués
katSne3houm ; كتصنعهم ; verbe ; sne3 ; katSne3.كتصنع.r+houm.هم.o ; tu les fabriques
nsejtha ; نسجتها ; verbe ; nsej ; nsejt.نسجت.r+ha.ها.o ; je l’ai tissée
dafya ; دافية ; adjectif ; a1-13-dafi ; - ; chaude
ghelTa ; غلطة ; nom ; - ; - ; une erreur
kayn9ech ; كينقش ; verbe ; - ; - ; il grave
kaywerri ; كيورّي ; verbe ; - ; - ; il montre
klitha ; كليتها ; verbe ; a1-04-kla ; klit.كليت.r+ha.ها.o ; je l’ai mangée
l9eSb ; القصب ; nom ; - ; - ; le roseau
m3ellem ; معلّم ; nom ; b1-48-m3ellem ; - ; un artisan
m3ewwej ; معوّج ; adjectif ; b1-57-m3ewwej ; - ; tordu
ma_5aSSnach ; ما خاصّناش ; expression ; - ; - ; il ne faut pas que nous
ma_katghleTch ; ما كتغلطش ; verbe ; - ; - ; elle ne se trompe pas
ma_werritinich ; ما ورّيتينيش ; verbe ; - ; ma werriti.ما ورّيتي.r+ni.ني.o+ch.ش.n ; tu ne m’as pas montré
ma_ykounch ; ما يكونش ; verbe ; a1-02-kan ; - ; ne pas être, avec « il »
mebniya ; مبنية ; adjectif ; - ; - ; construite
mnach ; مناش ; interrogatif ; - ; - ; de quoi, en quoi
moumkin ; ممكن ; adverbe ; a1-14-momkin ; - ; possible
ne5la ; نخلة ; nom ; b2-81-n5el ; - ; un palmier
rrejlin ; الرجلين ; nom ; a1-09-rjel ; - ; les pattes, les pieds
SSiniya ; الصينية ; nom ; b1-48-siniya ; - ; le plateau
jjellaba ; الجلّابة ; nom ; a1-11-jellaba ; - ; la djellaba
ghalyin ; غاليين ; adjectif ; a1-04-ghali ; - ; chers
kaynin ; كاينين ; expression ; a1-07-kayn ; - ; il y a, pour un pluriel
Sne3tha ; صنعتها ; verbe ; sne3 ; Sne3t.صنعت.r+ha.ها.o ; je l’ai fabriquée
ma_kanSne3 ; ما كنصنع ; verbe ; sne3 ; - ; je ne fabrique
te9ba ; تقبة ; nom ; - ; - ; un trou
telt_simanat ; تلت سيمانات ; expression ; - ; - ; trois semaines
tkemmli ; تكمّلي ; verbe ; a1-10-kemmel ; - ; finir, avec « tu », à une femme
ychedd ; يشدّ ; verbe ; b1-45-chedd ; - ; tenir, avec « il »
katSaweb ; كتصاوب ; verbe ; a2-35-nsaweb ; - ; tu fabriques, tu travailles
2anwa3 ; أنواع ; nom ; b2-74-nou3 ; - ; des espèces, des sortes
3Tatha ; عطاتها ; verbe ; a2-32-3ta ; 3Tat.عطات.r+ha.ها.o ; elle lui a donné, à elle
5ellah ; خلاه ; verbe ; b2-74-5ella ; 5ella.خلا.r+h.ه.o ; il lui a permis de (mot à mot : l’a laissé)
9eTTe3ha ; قطّعها ; verbe ; a2-24-9ette3 ; 9eTTe3.قطّع.r+ha.ها.o ; coupe-la
Sberi ; صبري ; verbe ; b1-50-sber ; - ; sois patiente
TTalaba ; الطلبة ; nom ; a1-01-talib ; - ; les étudiants
bi3_w_chra ; بيع وشرا ; expression ; b2-66-bi3-w-chra ; - ; commerce, achat et vente
kay9eTTe3 ; كيقطّع ; verbe ; a2-24-9ette3 ; - ; il coupe
kayste3mlou ; كيستعملو ; verbe ; a2-23-sta3mel ; - ; ils utilisent
kayz3ej ; كيزعج ; verbe ; - ; - ; il dérange (soutenu)
kwari ; كواري ; nom ; a1-15-koura ; - ; des ballons, des tirs
ljemhour ; الجمهور ; nom ; a2-31-jemhour ; - ; le public
lmekteb ; المكتب ; nom ; - ; - ; le bureau (le meuble)
lmeS3ad ; المصعد ; nom ; - ; - ; l’ascenseur
bezzaf_dyal_lmerrat ; بزاف ديال المرات ; expression ; - ; - ; souvent, bien des fois
lbraSliyat ; البراصليات ; nom ; brasli ; - ; les bracelets
lpanda ; الپاندا ; nom ; - ; - ; le panda
ma_maDich ; ما ماضيش ; adjectif ; madi ; - ; pas tranchant
mouDaDat ; مضادات ; nom ; - ; - ; des « anti- » (médicaments)
nSen3ouha ; نصنعوها ; verbe ; sne3 ; nSen3ou.نصنعو.r+ha.ها.o ; la fabriquer, avec « nous »
nlewwtou ; نلوّتو ; verbe ; - ; - ; polluer, avec « nous »
rrifliks ; الرفليكس ; nom ; - ; - ; le réflexe
santim ; سنتيم ; nom ; - ; - ; centimètres
tSen3at ; تصنعات ; verbe ; - ; - ; elle a été fabriquée
ttechji3 ; التشجيع ; nom ; - ; - ; les encouragements
yjbed ; يجبد ; verbe ; b1-57-jbed ; - ; sortir, tirer, avec « il »
yamna ; يامنة ; nom ; - ; - ; Yamna
nabil ; نبيل ; nom ; - ; - ; Nabil
driss ; إدريس ; nom ; - ; - ; Driss
lplastik ; الپلاستيك ; nom ; b1-54-plastik ; - ; le plastique
''')
u.verbe('nsej','nsej','نسج',['tisser'],('a1-12-journee',1,0),([('5dem','nsej'),('5edm','nesj'),('5dm','nsj')],[('خدم','نسج')]),conj(['tisse','tisses','tisse','tissons','tissez','tissent'],'tissé','tisser'),'regulier',None,'Formes d’après le modèle de 5dem. Se dit aussi pour « tricoter ».',[
 "jedda katnsej koul nhar. || Ma grand-mère| tisse| chaque| jour.",
 "chkoun lli nsej had zzerbiya? || Qui|1,2 a tissé| ce| tapis ?",
 "nsejt zzerbiya f telt_chhour. || J’ai tissé| le tapis| en| trois mois.",
 "ghadi nnsej wa7ed zzerbiya Sghira. ||0,1 Je vais tisser|2 un|4 petit|3 tapis.",
 "lalla yamna, wach katnesji f llil? ||0,1 Lalla Yamna,| est-ce que| tu tisses| la| nuit ?",
 "ma_kannsejch f SSif, kayn SSehd! || Je ne tisse pas| en| été,| il y a| la chaleur !",
 "mama w 5alti nesjou hadi bjouj. || Ma mère| et| ma tante| ont tissé| celle-ci| à deux.",
 "nesji b chwiya, a benti. || Tisse|1,2 doucement,|3,4 ma fille."])
u.verbe('sne3','Sne3','صنع',['fabriquer'],('a1-12-journee',1,0),([('5dem','Sne3'),('5edm','Sen3'),('5dm','Sn3')],[('خدم','صنع')]),conj(['fabrique','fabriques','fabrique','fabriquons','fabriquez','fabriquent'],'fabriqué','fabriquer'),'regulier','sentences.csv:11911','Formes d’après le modèle de 5dem. Plus courant encore, au quotidien : Saweb.',[
 "chnou katSne3 hna? || Qu’est-ce que| tu fabriques| ici ?",
 "baba kaySne3 lkrasa. || Mon père| fabrique| des chaises.",
 "f warzazat, kaySen3ou zzrabi. || À| Ouarzazate,| on fabrique| des tapis.",
 "Sne3t hadi b yeddi. || J’ai fabriqué| celle-ci| de| ma main.",
 "lm3ellem Sne3 berrad men nn7as. || Le maître| a fabriqué| une théière| en| cuivre.",
 "ghadi nSne3 lik wa7ed SSendou9. ||0,1 Je vais|2 te|0,1 fabriquer|3,4 un coffre.",
 "ma_kanSne3 walou bla di99a. ||0,1 Je ne fabrique rien| sans| précision.",
 "Sen3ou{fabriquez} lina Tabla kbira! || Fabriquez|1 pour nous|3 une grande|2 table !"])

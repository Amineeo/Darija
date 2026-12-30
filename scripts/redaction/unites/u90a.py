from comp import *
u=Unite('b2-90-a-plusieurs',('b2-90',)); u.theme='relations'
u.defs('''
la5rin ; الآخرين ; nom ; la5rin ; - ; les autres
7tta_ana ; حتّى أنا ; expression ; 7tta-ana ; - ; moi aussi
7tta_nta ; حتّى نتا ; expression ; 7tta-ana ; - ; toi aussi
7tta_7na ; حتّى حنا ; expression ; 7tta-ana ; - ; nous aussi
7tta_hiya ; حتّى هي ; expression ; 7tta-ana ; - ; elle aussi
nefs_l7aja ; نفس الحاجة ; expression ; nefs-l7aja ; - ; la même chose
hani_kansme3 ; هاني كنسمع ; expression ; hani-kansme3 ; - ; je t’écoute
sme3ni ; سمعني ; verbe ; sme3ni ; sme3.سمع.r+ni.ني.o ; écoute-moi
sme3ouni ; سمعوني ; verbe ; sme3ni ; sme3ou.سمعو.r+ni.ني.o ; écoutez-moi
sme3ini ; سمعيني ; verbe ; sme3ni ; sme3i.سمعي.r+ni.ني.o ; écoute-moi, à une femme
goul_liya ; ڭول ليا ; expression ; goul-liya ; - ; dis-moi
gouli_liya ; ڭولي ليا ; expression ; goul-liya ; - ; dis-moi, à une femme
goulou_liya ; ڭولو ليا ; expression ; goul-liya ; - ; dites-moi
gouli_lina ; ڭولي لينا ; expression ; goul-liya ; - ; dis-nous, à une femme
goul_lina ; ڭول لينا ; expression ; goul-liya ; - ; dis-nous
n9der_nzid_chi_7aja ; نقدر نزيد شي حاجة ; expression ; n9der-nzid ; - ; je peux ajouter quelque chose
sme3t_belli ; سمعت بلّي ; expression ; sme3t-belli ; - ; on m’a dit que, j’ai entendu dire que
sme3na_belli ; سمعنا بلّي ; expression ; sme3t-belli ; - ; nous avons entendu dire que
kamlin ; كاملين ; adjectif ; kamlin ; - ; tous
ntouma ; نتوما ; pronom ; ntouma ; - ; vous, à plusieurs personnes
ntouma_bjouj ; نتوما بجوج ; expression ; ntouma ; - ; vous deux
De7ka ; ضحكة ; nom ; d7ka ; - ; un rire
DDe7ka ; الضحكة ; nom ; d7ka ; D.ال.a+De7ka.ضحكة.r ; le rire
f7ali_f7alek ; فحالي فحالك ; expression ; f7ali-f7alek ; - ; moi, c’est pareil que toi
be3Diyatna ; بعضياتنا ; pronom ; be3diyatna ; - ; nous, les uns les autres (m3a be3Diyatna : ensemble)
be3Diyatkoum ; بعضياتكم ; pronom ; be3diyatna ; - ; vous, les uns les autres
be3Diyathoum ; بعضياتهم ; pronom ; be3diyatna ; - ; eux, les uns les autres
jma3a ; جماعة ; nom ; jma3a ; - ; une bande, un groupe d’amis
jjma3a ; الجماعة ; nom ; jma3a ; j.ال.a+jma3a.جماعة.r ; la bande, le groupe d’amis
koul_wa7ed_b_noubtou ; كل واحد ب نوبتو ; expression ; koul-wa7ed-b-noubtou ; - ; chacun son tour
koul_wa7da_b_noubtha ; كل وحدة ب نوبتها ; expression ; koul-wa7ed-b-noubtou ; - ; chacune son tour
bla_ma_n9aTe3koum ; بلا ما نقاطعكم ; expression ; bla-ma-n9ate3koum ; - ; sans vouloir vous couper
bla_ma_n9aT3ek ; بلا ما نقاطعك ; expression ; bla-ma-n9ate3koum ; - ; sans vouloir te couper
noubti ; نوبتي ; nom ; a2-33-nouba ; noubt.نوبت.r+i.ي.o ; mon tour
noubtek ; نوبتك ; nom ; a2-33-nouba ; noubt.نوبت.r+ek.ك.o ; ton tour
noubtkoum ; نوبتكم ; nom ; a2-33-nouba ; noubt.نوبت.r+koum.كم.o ; votre tour
noubthoum ; نوبتهم ; nom ; a2-33-nouba ; noubt.نوبت.r+houm.هم.o ; leur tour
chnou_ban_likoum ; شنو بان ليكم ; expression ; a2-30-ban-lik ; - ; qu’en pensez-vous
kaytsennaw ; كيتسنّاو ; verbe ; - ; - ; ils attendent
kaythedded ; كيتهدّد ; verbe ; - ; - ; il est menacé
yti9ou ; يتيقو ; verbe ; - ; - ; croire, avec « ils »
ybda ; يبدا ; verbe ; b1-41-bda ; - ; commencer, avec « il »
nbdaw ; نبداو ; verbe ; b1-41-bda ; - ; commencer, avec « nous »
katchemmou ; كتشمّو ; verbe ; - ; - ; vous sentez (une odeur)
ma_katchemmou ; ما كتشمّو ; verbe ; - ; - ; vous ne sentez (rien)
kayt7re9 ; كيتحرق ; verbe ; b1-57-7re9 ; - ; il est en train de brûler
kansme3ou ; كنسمعو ; verbe ; a2-30-sme3 ; - ; nous écoutons
kansme3ek ; كنسمعك ; verbe ; a2-30-sme3 ; kansme3.كنسمع.r+ek.ك.o ; je t’entends, je t’écoute
kansme3koum ; كنسمعكم ; verbe ; a2-30-sme3 ; kansme3.كنسمع.r+koum.كم.o ; je vous entends, je vous écoute
katsme3ouni ; كتسمعوني ; verbe ; a2-30-sme3 ; katsme3ou.كتسمعو.r+ni.ني.o ; vous m’entendez, vous m’écoutez
skoutou ; سكتو ; verbe ; - ; - ; taisez-vous
katDe7kou ; كتضحكو ; verbe ; b1-51-d7ek ; - ; vous riez
kayDe7ko ; كيضحكو ; verbe ; b1-51-d7ek ; - ; ils rient
galsin ; ڭالسين ; adjectif ; - ; - ; assis, au pluriel
gelsou_ord ; ڭلسو ; verbe ; a2-18-gles ; - ; asseyez-vous
rri7t ; ريحة ; nom ; - ; - ; l’odeur de
benti ; بنتي ; nom ; a1-02-bent ; bent.بنت.r+i.ي.o ; ma fille
kanbghiwek ; كنبغيوك ; verbe ; a1-03-bgha ; kanbghiw.كنبغيو.r+ek.ك.o ; nous t’aimons
3endha_l7e99 ; عندها الحقّ ; expression ; - ; - ; elle a raison
3endkoum_l7e99 ; عندكم الحقّ ; expression ; - ; - ; vous avez raison
katti9ou ; كتتيقو ; verbe ; - ; - ; vous croyez
7tta_houwa ; حتّى هو ; expression ; 7tta-ana ; - ; lui aussi
ban_likoum ; بان ليكم ; expression ; a2-30-ban-lik ; - ; vous a semblé (chnou ban likoum : qu’en pensez-vous)
de99a ; دقّة ; nom ; - ; - ; un coup (f de99a we7da : d’un seul coup)
hDerou ; هضرو ; verbe ; a1-01-hder ; - ; ils ont parlé
kayDe77kou ; كيضحّكو ; verbe ; b1-47-kayde77ek ; - ; ils font rire
kayghli ; كيغلي ; verbe ; - ; - ; il bout
l5oubz ; الخبز ; nom ; a1-03-5oubz ; l.ال.a+5oubz.خبز.r ; le pain
llewel ; اللول ; adjectif ; - ; - ; le premier ; d’abord
ma_td5elch ; ما تدخلش ; verbe ; d5el ; - ; n’entre pas
mennek ; منّك ; preposition ; - ; - ; de toi
nakoulou ; ناكلو ; verbe ; a1-04-kla ; - ; manger, avec « nous »
yakoulou ; ياكلو ; verbe ; a1-04-kla ; - ; manger, avec « ils »
sme3naha ; سمعناها ; verbe ; a2-30-sme3 ; sme3na.سمعنا.r+ha.ها.o ; nous l’avons entendue
lle5er ; اللخر ; nom ; - ; - ; la fin (f lle5er : à la fin)
sme3tou ; سمعتو ; verbe ; a2-30-sme3 ; - ; vous avez entendu
sme3ti ; سمعتي ; verbe ; a2-30-sme3 ; - ; tu as entendu
galou ; ڭالو ; verbe ; b1-38-gal ; - ; ils ont dit
ma_3reft ; ما عرفت ; verbe ; a1-10-3ref ; - ; je ne sais pas
3likoum ; عليكم ; preposition ; - ; - ; sur vous (avec l7e9 : vous)
3lina ; علينا ; preposition ; - ; - ; sur nous (avec l7e9 : nous)
bghaw ; بغاو ; verbe ; a1-03-bgha ; - ; ils voulaient
sme3ou_liya ; سمعو ليا ; expression ; sme3ni ; - ; écoutez-moi
De7ketha ; ضحكتها ; nom ; d7ka ; De7ket.ضحكت.r+ha.ها.o ; son rire, à elle
wejed ; وجد ; verbe ; a2-20-wejjed ; - ; il est prêt
3eyyan ; عيّان ; adjectif ; a1-09-3eyyan ; - ; fatigué
3eyyana ; عيّانة ; adjectif ; a1-09-3eyyan ; - ; fatiguée
dwina ; دوينا ; verbe ; b1-61-dwa ; - ; nous parlons (passé après ila)
ghanl7e9 ; غنلحق ; verbe ; l7e9 ; gha.غ.p+nl7e9.نلحق.r ; je vais rejoindre
ghayl7e9 ; غيلحق ; verbe ; l7e9 ; gha.غ.p+yl7e9.يلحق.r ; il va rejoindre
histiriya ; هيستيرية ; adjectif ; - ; - ; hystérique
kansme3ouk ; كنسمعوك ; verbe ; a2-30-sme3 ; kansme3ou.كنسمعو.r+k.ك.o ; nous t’entendons
kanttafe9 ; كنتّافق ; verbe ; - ; - ; je suis d’accord
n9el3ou ; نقلعو ; verbe ; - ; - ; décoller, avec « nous »
sir_f7alek ; سير فحالك ; expression ; b2-89-f7alou ; - ; va-t’en
nbeddlou ; نبدّلو ; verbe ; a2-21-beddel ; - ; changer, avec « nous »
''')
W=[('koul_wa7ed_b_noubtou',)]
u.verbe('d5el','d5el','دخل',['entrer'],('a1-13-meteo',0,1),([('5rej','d5el'),('5erj','de5l')],[('خرج','دخل')]),conj(['entre','entres','entre','entrons','entrez','entrent'],'entré','entrer',aux='etre'),'regulier','sentences.csv:11508','La source donne « kandkhol » et « ndkhol » ; « kand5el » et « kand5oul » s’entendent tous les deux. Les formes suivent le modèle de 5rej.',[
 "d5elt f lheDra bla ma nfekker. || Je suis entré| dans| la conversation| sans|4,5 réfléchir.",
 "n9der nd5el? || Je peux| entrer ?",
 "de5lou kamlin f de99a we7da. || Ils sont|1 tous|0 entrés|2 d’un|4 seul|3 coup.",
 "ma_td5elch bin l5out! || N’entre pas| entre| des frères !",
 "7mati dima katd5el f lheDra. || Ma belle-mère|2 entre|1 toujours|3 dans|4 la conversation.",
 "de5li, a l7ajja, lbab me7loul. || Entre,|1,2 l’Hajja,| la porte| est ouverte.",
 "kande5lou l lmedrasa m3a{vers#preposition@a1-02-m3a} ttmenya. || Nous entrons| à| l’école| vers| huit heures.",
 "ghadi yd5el lberd, sedd lbab. ||2 Le froid|0 va|1 entrer,|3 ferme|4 la porte."])
u.verbe('l7e9','l7e9','لحق',['rejoindre (avec 3la) ; attraper à temps'],('a1-13-meteo',0,1),([('5rej','l7e9'),('5erj','le79')],[('خرج','لحق')]),conj(['rejoins','rejoins','rejoint','rejoignons','rejoignez','rejoignent'],'rejoint','rejoindre'),'regulier','sentences.csv:5599','La source donne « ghayl79 » et « maghayl79och » ; les autres formes suivent le modèle de 5rej.',[
 "l7e9{rejoins#verbe@b2-90-l7e9} 3lina l l9ahwa! ||0,1 Rejoins-nous|2 au|3 café !",
 "S7abi ghadi yle79ou 3liya. || Mes amis|1 vont|2,3 me rejoindre.",
 "l7e9t 3lihoum f lma7eTTa. ||0,1 Je les ai rejoints|2 à|3 la gare.",
 "sirou{allez-y,_à_plusieurs#verbe@a1-05-mcha}, ghadi nl7e9 3likoum. || Allez-y,|1 je vais|2,3 vous rejoindre.",
 "ma_le79atch ttran. || Elle n’a pas eu| le train.",
 "wach l7e9ti 3lihoum? || Est-ce que|1,2 tu les as rejoints ?",
 "dima kanl7e9 3la jjma3a m3eTTel. ||1,2 Je rejoins|0 toujours|3 la bande|4 en retard.",
 "le79ou{rejoignez#verbe@b2-90-l7e9} 3lina, TTajin wejed! ||0,1 Rejoignez-nous,|2 le tajine| est prêt !"])

import re
from comp import *
u=Unite('b2-72-ironie',('b2-72',)); u.theme='conversation'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
llah_y3Tina_wejhek ; الله يعطينا وجهك ; expression ; y3tina-wjhek ; - ; quel culot
3eyye9ti ; عيّقتي ; expression ; 3eyye9ti ; - ; tu exagères
kay7sab_lik_rasek_dki ; كيحساب ليك راسك دكي ; expression ; kay7sab-rasek ; - ; tu te crois malin
kay7sab_lih_rasou_dki ; كيحساب ليه راسو دكي ; expression ; kay7sab-rasek ; - ; il se croit malin
3endou_f_yeddih ; عندو ف يدّيه ; expression ; 3endou-yeddih ; - ; il a des doigts de fée
3endek_f_yeddik ; عندك ف يدّيك ; expression ; 3endou-yeddih ; - ; tu as des doigts de fée
3endha_f_yeddiha ; عندها ف يدّيها ; expression ; 3endou-yeddih ; - ; elle a des doigts de fée
fou9_chchb3a ; فوق الشبعة ; expression ; fou9-chchb3a ; - ; de trop, inutile
llah_y3emmerha_dar ; الله يعمّرها دار ; expression ; y3emmerha-dar ; - ; quel hôte généreux
dyour ; ديور ; nom ; - ; - ; maisons
dir_b_rasek ; دير ب راسك ; verbe ; dir-b-rasek ; - ; fais comme si
diri_b_rasek ; ديري ب راسك ; verbe ; dir-b-rasek ; - ; fais comme si, à une femme
ma_dirch_b_rasek ; ما ديرش ب راسك ; verbe ; dir-b-rasek ; - ; ne fais pas semblant de
kaydir_b_rasou ; كيدير ب راسو ; verbe ; dir-b-rasek ; - ; il fait semblant de
katdir_b_rasha ; كتدير ب راسها ; verbe ; dir-b-rasek ; - ; elle fait semblant de
dar_b_rasou ; دار ب راسو ; verbe ; dir-b-rasek ; - ; il a fait semblant de
dert_b_rasi ; درت ب راسي ; verbe ; dir-b-rasek ; - ; j’ai fait semblant de
kandir_b_rasi ; كندير ب راسي ; verbe ; dir-b-rasek ; - ; je fais semblant de
bla_ma_ttbouhel_3liya ; بلا ما تّبوهل عليا ; expression ; ttbouhel ; - ; ne fais pas l’idiot avec moi
dir_3in_mika ; دير عين ميكا ; expression ; 3in-mika ; - ; ferme les yeux là-dessus
dar_3in_mika ; دار عين ميكا ; expression ; 3in-mika ; - ; il a fermé les yeux là-dessus
dert_3in_mika ; درت عين ميكا ; expression ; 3in-mika ; - ; j’ai fermé les yeux là-dessus
Tal9ha ; طالقها ; expression ; tal9ha ; - ; il raconte des histoires
rbeT_sslougiyya ; ربط السلوڭية ; expression ; rbet-sslougiyya ; - ; arrête tes mensonges
jini_nichan ; جيني نيشان ; expression ; jini-nichan ; - ; va droit au but
baraka_3liya ; باراكا عليا ; expression ; baraka-3liya ; - ; j’ai ma dose
7sen_lik_ma_3reftich ; حسن ليك ما عرفتيش ; expression ; 7sen-lik-ma-3reftich ; - ; mieux vaut que tu ne le saches pas
mcha_fiha ; مشى فيها ; expression ; mcha-fiha ; - ; il est fichu
chouf_ljanib_lmouchri9 ; شوف الجانب المشرق ; expression ; ljanib-lmouchri9 ; - ; vois le bon côté des choses
daba_tezyan ; دابا تزيان ; expression ; daba-tezyan ; - ; ça va s’arranger
katD7ek_3liya ; كتضحك عليا ; expression ; - ; - ; tu te moques de moi
katD7ki_3liya ; كتضحكي عليا ; expression ; - ; - ; tu te moques de moi, à une femme
kanD7ek_3lik ; كنضحك عليك ; expression ; - ; - ; je me moque de toi
kanD7ek_m3ak ; كنضحك معاك ; expression ; - ; - ; je plaisante avec toi
w_ana_mali ; و أنا مالي ; expression ; - ; - ; est-ce que ça me regarde
b_l3ani ; بالعاني ; adverbe ; - ; - ; exprès
adam ; أدام ; nom ; - ; - ; Adam
l7sen ; الحسن ; nom ; - ; - ; Lahcen
5adija ; خديجة ; nom ; - ; - ; Khadija
yassin ; ياسين ; nom ; - ; - ; Yassine
moulay_7med ; مولاي حمد ; nom ; b2-69-moulay ; - ; Moulay Hmed
bla_moutour ; بلا موطور ; expression ; - ; - ; sans moteur
moumtaz ; ممتاز ; adjectif ; moumtaz ; - ; excellent
moumtaza ; ممتازة ; adjectif ; moumtaz ; moumtaz.ممتاز.r+a.ة.s ; excellente
mitali ; مثالي ; adjectif ; mitali ; - ; parfait
malak ; ملاك ; nom ; malak ; - ; un ange
kloun ; كلون ; nom ; kloun ; - ; un clown
lmaganat ; المڭانات ; nom ; a2-35-magana ; - ; les montres
ma_chefti ; ما شفتي ; verbe ; - ; - ; tu n’as vu (avec walou)
ma_sme3ti ; ما سمعتي ; verbe ; - ; - ; tu n’as entendu (avec walou)
kat3refni ; كتعرفني ; verbe ; - ; kat3ref.كتعرف.r+ni.ني.o ; tu me connais
goul_lina ; ڭول لينا ; verbe ; - ; - ; dis-nous
lhDra ; الهضرة ; nom ; - ; - ; les paroles
Sawebtha ; صاوبتها ; verbe ; - ; Sawebt.صاوبت.r+ha.ها.o ; je l’ai faite
9aS7a ; قاصحة ; adjectif ; - ; - ; dure
tTeyyeb ; تطيّب ; verbe ; - ; - ; cuisiner, avec « tu »
chritiha ; شريتيها ; verbe ; a1-04-chra ; chriti.شريتي.r+ha.ها.o ; tu l’as achetée
lwejh ; الوجه ; nom ; - ; - ; le visage
Teyyebt ; طيّبت ; verbe ; - ; - ; j’ai cuisiné
nzidou ; نزيدو ; verbe ; - ; nzid.نزيد.r+ou.و.s ; ajouter, avec « nous »
darek ; دارك ; nom ; a1-01-dar ; - ; chez toi
3erfat ; عرفات ; verbe ; - ; - ; elle a su
kaydir_rasou ; كيدير راسو ; verbe ; dir-b-rasek ; - ; il fait semblant de
ma_sme3 ; ما سمع ; verbe ; - ; - ; il n’a entendu (avec walou)
ma_t9elle9ich ; ما تقلّقيش ; verbe ; - ; - ; ne t’inquiète pas, à une femme
ma_kanD7ekch ; ما كنضحكش ; verbe ; b1-51-d7ek ; - ; je ne plaisante pas
katle3b ; كتلعب ; verbe ; - ; - ; tu joues
kankerhek ; كنكرهك ; verbe ; - ; kankerh.كنكره.r+ek.ك.o ; je te déteste
kaD7ek ; كيضحك ; verbe ; b1-51-d7ek ; - ; il rit
kayD7ek ; كيضحك ; verbe ; b1-51-d7ek ; - ; il rit
''')
u.verbe('lemme7','lemme7','لمّح',['insinuer, faire allusion (à, avec l)'],('a1-14-telephone',0,0),([('3eyyeT','lemme7'),('3eyyT','lemm7')],[('عيّط','لمّح')]),el(conj(['insinue','insinues','insinue','insinuons','insinuez','insinuent'],'insinué','insinuer')),'regulier','sentences.csv:9472','La source donne katlemme7 ; les autres formes suivent le modèle de 3eyyeT.',[
 "lach katlemme7? || Qu’est-ce que| tu insinues ?",
 "ana ma_kanlemme7ch, ana kangoul nichan. || Moi,| je n’insinue pas,| moi,| je dis| les choses en face.",
 "5adija lemm7at, walakin yassin ma_fhemch. || Khadija| a fait une allusion,| mais| Yassine| n’a pas compris.",
 "chnou bghiti tlemme7? || Qu’est-ce que| tu voulais| insinuer ?",
 "ma_tlemme7ch, goul nichan! || N’insinue pas,| dis-le| en face !",
 "lemme7t lih, walakin ma_fhem walou. ||0,1 Je lui ai fait une allusion,| mais|3,4 il n’a rien compris.",
 "houma dima kaylemm7ou l lflous. || Eux,|2 ils font |1toujours |2allusion| à| l’argent.",
 "ghadi_nlemme7 lih chwiya. ||0,1 Je vais lui faire une allusion,| légère."])
u.verbe('9echcheb','9echcheb','قشّب',['charrier, plaisanter (avec m3a)'],('a1-14-telephone',0,0),([('3eyyeT','9echcheb'),('3eyyT','9echchb')],[('عيّط','قشّب')]),conj(['plaisante','plaisantes','plaisante','plaisantons','plaisantez','plaisantent'],'plaisanté','plaisanter'),'regulier','sentences.csv:4736','La source donne kan9echcheb ; les autres formes suivent le modèle de 3eyyeT. Mot familier ; on dit aussi kanD7ek m3ak. Dans l’enregistrement, ghir s’entend presque hi.',[
 "kent ghir kan9echcheb m3ak! ||0,2 Je plaisantais|1 seulement|3 avec toi !",
 "5adija dima kat9echcheb m3a yassin. || Khadija|2 plaisante |1toujours| avec| Yassine.",
 "wach kat9echcheb, wella beSSe77? || Est-ce que| tu plaisantes,| ou| c’est vrai ?",
 "ma_t9echchebch m3a lmoudir! || Ne plaisante pas| avec| le directeur !",
 "9echchebna m3ah, w D7ek. || Nous avons plaisanté| avec lui,| et| il a ri.",
 "moulay_7med kay9echcheb, ma_t9elle9ch. || Moulay Hmed| plaisante,| ne t’inquiète pas.",
 "l7sen 9echcheb m3a lkliyan. || Lahcen| a plaisanté| avec| le client.",
 "7na kan9echchbou binatna. || Nous,| nous plaisantons| entre nous."])

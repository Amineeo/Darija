from comp import *
u=Unite('b1-59-etranger',('b1-59',)); u.theme='vie à l’étranger'
N=u.nom
N('mouhajir','مهاجر','mouhajir','immigré, émigré','l’immigré')
N('ri7la','رحلة','ri7la','voyage, trajet','le voyage')
N('7oudoud','حدود','7oudoud','frontières','les frontières')
N('ghourba','غربة','ghorba','vie loin de chez soi','la vie loin de chez soi')
N('3a2i9','عائق','3a2i9','obstacle','l’obstacle')
N('mirikan','ميريكان','mirikan','États-Unis','les États-Unis')
N('Talyan','طاليان','talyan','Italie, Italiens','l’Italie')
N('rjou3','رجوع','rjou3','retour','le retour')
N('jdour','جدور','jdour','racines','les racines')
N('2aSl','أصل','2asl','origine','l’origine')
N('mouwaTin','مواطن','mouwatin','citoyen','le citoyen')
N('biTala','بطالة','bitala','chômage','le chômage')
N('naja7','نجاح','naja7','réussite','la réussite')
N('wata2i9','وتائق','wata2i9','documents','les documents')
N('chanTa','شانطة','chanta','valise, sac','la valise')
N('3ounSouriya','عنصرية','3ounsouriya','racisme','le racisme')
u.defs('''
berra ; برّا ; adverbe ; berra ; - ; à l’étranger, dehors
9elle3 ; قلّع ; verbe ; 9elle3 ; - ; il a décollé
9ell3at ; قلّعات ; verbe ; 9elle3 ; 9ell3.قلّع.r+at.ات.s ; elle a décollé
9ell3na ; قلّعنا ; verbe ; 9elle3 ; 9ell3.قلّع.r+na.نا.s ; nous avons décollé
ghat9elle3 ; غتقلّع ; verbe ; 9elle3 ; ghat.غت.p+9elle3.قلّع.r ; elle va décoller
kan7lem ; كنحلم ; verbe ; kan7lem ; kan.كن.p+7lem.حلم.r ; je rêve
kat7lem ; كتحلم ; verbe ; kan7lem ; kat.كت.p+7lem.حلم.r ; tu rêves
n7lem ; نحلم ; verbe ; kan7lem ; n.ن.p+7lem.حلم.r ; rêver, avec « je »
Sbanya ; سبانيا ; nom ; sbanya ; - ; l’Espagne
z3emt ; زعمت ; verbe ; z3emt ; z3em.زعم.r+t.ت.s ; j’ai osé
ma_z3emtch ; ما زعمتش ; verbe ; z3emt ; - ; je n’ai pas osé
z3em ; زعم ; verbe ; z3emt ; - ; ose, aie du cran
tfare9 ; تفارق ; verbe ; tfare9 ; - ; il s’est séparé
tfare9na ; تفارقنا ; verbe ; tfare9 ; tfare9.تفارق.r+na.نا.s ; nous nous sommes séparés
tfara9ti ; تفارقتي ; verbe ; tfare9 ; tfara9.تفارق.r+ti.تي.s ; tu t’es séparé
tsni ; تسني ; verbe ; a2-27-nsini ; t.ت.p+sni.سني.r ; signer, avec « tu »
tsini ; تسيني ; verbe ; a2-27-nsini ; t.ت.p+sini.سيني.r ; signer, avec « tu »
3chir ; عشير ; nom ; 3chir ; - ; ami proche
3chiri ; عشيري ; nom ; 3chir ; 3chir.عشير.r+i.ي.o ; mon meilleur ami
m3a_ssalama ; مع السلامة ; expression ; m3a-ssalama ; - ; au revoir
mouhajirin ; مهاجرين ; nom ; mouhajir ; mouhajir.مهاجر.r+in.ين.s ; immigrés
lmouhajirin ; المهاجرين ; nom ; mouhajir ; l.ال.a+mouhajir.مهاجر.r+in.ين.s ; les immigrés
mouwaTinin ; مواطنين ; nom ; mouwatin ; mouwaTin.مواطن.r+in.ين.s ; citoyens
chanTti ; شانطتي ; nom ; chanta ; chanTt.شانطت.r+i.ي.o ; ma valise
2aSlou ; أصلو ; nom ; 2asl ; 2aSl.أصل.r+ou.و.o ; son origine
jdouri ; جدوري ; nom ; jdour ; jdour.جدور.r+i.ي.o ; mes racines
naja7ek ; نجاحك ; nom ; naja7 ; naja7.نجاح.r+ek.ك.o ; ta réussite
twe77echtek ; توحّشتك ; verbe ; a1-16-twe77echt ; twe77echt.توحّشت.r+ek.ك.o ; tu me manques
twe77echtha ; توحّشتها ; verbe ; a1-16-twe77echt ; twe77echt.توحّشت.r+ha.ها.o ; elle me manque
twe77echtou ; توحّشتو ; verbe ; a1-16-twe77echt ; twe77echt.توحّشت.r+ou.و.o ; il me manque
twe77echtkoum ; توحّشتكم ; verbe ; a1-16-twe77echt ; twe77echt.توحّشت.r+koum.كم.o ; vous me manquez
twe77echti ; توحّشتي ; verbe ; a1-16-twe77echt ; twe77ech.توحّش.r+ti.تي.s ; … te manque
twe77echnak ; توحّشناك ; verbe ; a1-16-twe77echt ; twe77ech.توحّش.r+na.نا.s+k.ك.o ; tu nous manques
twe77echna ; توحّشنا ; verbe ; a1-16-twe77echt ; twe77ech.توحّش.r+na.نا.s ; … nous manque
twe77echti_lina ; توحّشتي لينا ; expression ; - ; - ; tu nous manques
twe77echtini ; توحّشتيني ; verbe ; a1-16-twe77echt ; twe77echt.توحّشت.r+i.ي.s+ni.ني.o ; je te manque
ntwe77ech ; نتوحّش ; verbe ; a1-16-twe77echt ; n.ن.p+twe77ech.توحّش.r ; … me manquera
ghadi_ntwe77ech ; غادي نتوحّش ; verbe ; a1-16-twe77echt ; - ; … va me manquer
ghadi_ntwe77chek ; غادي نتوحّشك ; verbe ; a1-16-twe77echt ; - ; tu vas me manquer
ma_twe77echt ; ما توحّشت ; verbe ; a1-16-twe77echt ; - ; … ne me manque pas
ma_twe77echtich ; ما توحّشتيش ; verbe ; a1-16-twe77echt ; - ; … ne te manque pas
lmeghribi ; المغربي ; nom ; - ; l.ال.a+meghribi.مغربي.r ; le Marocain
Talyani ; طالياني ; adjectif ; - ; - ; italien
TTalyani ; الطالياني ; nom ; - ; T.ال.a+Talyani.طالياني.r ; l’Italien
TTalyaniya ; الطاليانية ; nom ; - ; T.ال.a+Talyaniya.طاليانية.r ; l’italien (la langue)
bounjournou ; بونجورنو ; expression ; - ; - ; bonjour, en italien
pitza ; پيتزا ; nom ; - ; - ; pizza
pitzirya ; پيتزيريا ; nom ; - ; - ; pizzeria
brahim ; براهيم ; nom ; - ; - ; Brahim
salma ; سلمى ; nom ; - ; - ; Salma
3la_wedd ; على ودّ ; preposition ; - ; - ; pour, à cause de
bladi ; بلادي ; nom ; a2-20-blad ; blad.بلاد.r+i.ي.o ; mon pays
sa3douni ; ساعدوني ; verbe ; - ; sa3d.ساعد.r+ou.و.s+ni.ني.o ; ils m’ont aidé
f_lewwel ; ف الأوّل ; adverbe ; a1-10-lewwel ; - ; au début
kattkerfeS ; كتتكرفص ; verbe ; tkerfes ; - ; elle galère
3aycha ; عايشة ; adjectif ; b1-38-3ach ; 3aych.عايش.r+a.ة.s ; elle vit
3ayech ; عايش ; adjectif ; b1-38-3ach ; - ; qui vit
b7alkoum ; بحالكم ; preposition ; a1-15-b7al ; b7al.بحال.r+koum.كم.o ; comme vous
3erfna ; عرفنا ; verbe ; a1-10-3ref ; 3erf.عرف.r+na.نا.s ; nous avons connu
ma_n3estch ; ما نعستش ; verbe ; a1-09-n3es ; - ; je n’ai pas dormi
ra2yha ; رأيها ; nom ; b1-39-ra2y ; ra2y.رأي.r+ha.ها.o ; son avis, à elle
3reftek ; عرفتك ; verbe ; a1-10-3ref ; 3ref.عرف.r+t.ت.s+ek.ك.o ; je t’ai connu
twe77echnah ; توحّشناه ; verbe ; a1-16-twe77echt ; twe77ech.توحّش.r+na.نا.s+h.ه.o ; il nous manque
twe77echtiha ; توحّشتيها ; verbe ; a1-16-twe77echt ; twe77ech.توحّش.r+ti.تي.s+ha.ها.o ; elle te manque
ma_3erfatch ; ما عرفاتش ; verbe ; a1-10-3ref ; - ; elle ne sait pas
ma_3refnach ; ما عرفناش ; verbe ; a1-10-3ref ; - ; nous ne savons pas
ma_3arefch ; ما عارفش ; adjectif ; a1-10-3ref ; - ; il ne sait pas
lbdaya ; البداية ; nom ; - ; l.ال.a+bdaya.بداية.r ; le début
lpitzirya ; الپيتزيريا ; nom ; - ; l.ال.a+pitzirya.پيتزيريا.r ; la pizzeria
lpitza ; الپيتزا ; nom ; - ; l.ال.a+pitza.پيتزا.r ; la pizza
3ejbat ; عجبات ; verbe ; - ; 3ejb.عجب.r+at.ات.s ; elle a plu
awwel_merra ; أوّل مرّة ; expression ; a1-09-merra ; - ; la première fois
3emmrat ; عمّرات ; verbe ; a2-33-3emmer ; 3emmr.عمّر.r+at.ات.s ; elle a rempli
srawel ; سراول ; nom ; a1-11-serwal ; - ; pantalons
dartha ; دارتها ; verbe ; a1-01-dar ; dar.دار.r+t.ت.s+ha.ها.o ; elle l’a faite
nne3na3 ; النعناع ; nom ; - ; n.ال.a+ne3na3.نعناع.r ; la menthe
kay5ewwfek ; كيخوّفك ; verbe ; b1-47-kay5ewwef ; kay.كي.p+5ewwf.خوّف.r+ek.ك.o ; il te fait peur
3a2iltek ; عائلتك ; nom ; a1-02-3a2ila ; 3a2ilt.عائلت.r+ek.ك.o ; ta famille
ghadi_ttwe77echha ; غادي تتوحّشها ; verbe ; a1-16-twe77echt ; - ; elle va te manquer
ma_3ejbnich ; ما عجبنيش ; verbe ; - ; - ; il ne m’a pas plu
9errer ; قرّر ; verbe ; a2-20-9errert ; - ; décide
n3awdou ; نعاودو ; verbe ; a1-14-3awed ; n.ن.p+3awd.عاود.r+ou.و.s ; refaire, avec « nous »
skenna ; سكنّا ; verbe ; a1-07-sken ; - ; nous avons habité
7alou ; حالو ; nom ; a1-13-7al ; 7al.حال.r+ou.و.o ; son état
ytzewwej ; يتزوّج ; verbe ; b1-49-tzewwej ; y.ي.p+tzewwej.تزوّج.r ; se marier, avec « il »
kan3erfou ; كنعرفو ; verbe ; a1-10-3ref ; kan.كن.p+3erf.عرف.r+ou.و.s ; nous connaissons
bant ; بانت ; verbe ; b1-39-ban ; ban.بان.r+t.ت.s ; elle est apparue
baghya ; باغية ; adjectif ; a1-03-bgha ; - ; elle veut
mmha ; مّها ; nom ; a1-02-lwalida ; mm.مّ.r+ha.ها.o ; sa mère, à elle
''')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.verbe('hajer','hajer','هاجر',['émigrer','partir vivre à l’étranger'],('a2-25-invitations',1,0),([('3awen','hajer'),('3awn','hajr')],[('عاون','هاجر')]),el(conj(['émigre','émigres','émigre','émigrons','émigrez','émigrent'],'émigré','émigrer')),'regulier','sentences.csv:8127','La source donne ghanhajer, nhajer et hajro ; les autres formes suivent le modèle de 3awen. Avec l pour le pays : hajer l kanada.',[
 "bghit nhajer. || Je veux| émigrer.",
 "3emmi hajer l Sbanya. || Mon oncle| a émigré| en| Espagne.",
 "nadia hajrat bou7dha. || Nadia| a émigré| toute seule.",
 "3lach bghiti thajer? || Pourquoi| veux-tu| émigrer ?",
 "kaynin nnas lli kayhajrou 3la_wedd l5edma. || Il y a| des gens| qui| émigrent| pour| le travail.",
 "ma_hajertch, b9it f bladi. || Je n’ai pas émigré,| je suis resté| dans| mon pays.",
 "ghadi_nhajer m3a mrati. || Je vais émigrer| avec| ma femme.",
 "walidiya hajrou melli kount Sghir. || Mes parents| ont émigré| quand| j’étais| petit."])
u.verbe('tkerfes','tkerfeS','تكرفص',['galérer, en baver'],('b1-44-entretien',1,0),([('5errej','kerfeS'),('5errj','kerfS')],[('خرّج','كرفص')]),conj(['galère','galères','galère','galérons','galérez','galèrent'],'galéré','galérer'),'regulier','sentences.csv:177','La source donne tkerfeSt et kaytkerfeS ; les autres formes suivent le modèle de t5errej. Familier. Avec 3la et une personne, le sens change : tkerfeS 3la chi wa7ed, « maltraiter quelqu’un ».',[
 "tkerfeSt bezzaf f_lewwel. || J’ai|1 beaucoup |0galéré|2 au début.",
 "bba tkerfeS f 7yatou. || Mon père| en a bavé| dans| sa vie.",
 "bla l5edma, ghadi_ttkerfeS. || Sans| travail,| tu vas galérer.",
 "tkerfeSna bach l9ina dar. || Nous avons galéré| pour| trouver| une maison.",
 "kaytkerfSou m3a lwra9. || Ils galèrent| avec| les papiers.",
 "wach tkerfeSti temma? || Est-ce que| tu as galéré| là-bas ?",
 "ma_tkerfeStch, sa3douni S7abi. || Je n’ai pas galéré,|2 mes amis |1m’ont aidé.",
 "jarti kattkerfeS m3a wladha. || Ma voisine| galère| avec| ses enfants."])

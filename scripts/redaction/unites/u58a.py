from comp import *
u=Unite('b1-58-modes-de-vie',('b1-58',)); u.theme='modes de vie'
N=u.nom
N('lavantaj','لاڤونطاج','lavantaj','avantage','l’avantage')
N('7ourriya','حرّية','7ourriya','liberté','la liberté')
N('2aman','أمان','2aman','sécurité','la sécurité')
N('moujtama3','مجتمع','moujtama3','société','la société')
N('bouldan','بلدان','bouldan','pays (pluriel)','les pays')
N('menDer','منظر','mender','vue, paysage','la vue')
N('binaya','بناية','binaya','immeuble','l’immeuble')
N('na9l','نقل','na9l','transport','les transports')
N('niDam','نظام','nidam','système','le système')
N('tenDim','تنظيم','tendim','organisation','l’organisation')
N('9arra','قارّة','9arra','continent','le continent')
N('ta3aTouf','تعاطف','ta3atouf','solidarité','la solidarité')
N('Ta9s','طقس','ta9s','climat, météo','le climat')
N('2atar','آثار','2atar','monuments','les monuments')
N('9edd','قدّ','9edd','taille','la taille')
N('mabadi2','مبادئ','mabadi2','principes','les principes')
u.defs('''
me5talef ; مختلف ; adjectif ; me5talef ; - ; différent
me5talfa ; مختلفة ; adjectif ; me5talef ; me5talf.مختلف.r+a.ة.s ; différente
me5talfin ; مختلفين ; adjectif ; me5talef ; me5talf.مختلف.r+in.ين.s ; différents
ghani ; غني ; adjectif ; ghani ; - ; riche
ghaniya ; غنية ; adjectif ; ghani ; ghani.غني.r+ya.ة.s ; riche, au féminin
amma ; أمّا ; connecteur ; amma ; - ; quant à, et… lui
b_souhoula ; بسهولة ; adverbe ; b-souhoula ; - ; facilement
bnadem ; بنادم ; nom ; bnadem ; - ; les gens, l’être humain
d_tta3aTouf ; د التعاطف ; nom ; ta3atouf ; - ; de solidarité
mtfette7 ; متفتّح ; adjectif ; mtfette7 ; - ; ouvert d’esprit
mtfett7a ; متفتّحة ; adjectif ; mtfette7 ; mtfett7.متفتّح.r+a.ة.s ; ouverte d’esprit
mtfett7in ; متفتّحين ; adjectif ; mtfette7 ; mtfett7.متفتّح.r+in.ين.s ; ouverts d’esprit
ra2i3 ; رائع ; adjectif ; ra2i3 ; - ; magnifique
ra2i3a ; رائعة ; adjectif ; ra2i3 ; ra2i3.رائع.r+a.ة.s ; magnifique, au féminin
5ouSouSan ; خصوصا ; adverbe ; 5ousousan ; - ; surtout
lavantaj ; لاڤونطاج ; nom ; lavantaj ; - ; l’avantage
lavantajat ; لاڤونطاجات ; nom ; lavantaj ; lavantaj.لاڤونطاج.r+at.ات.s ; les avantages
lbinayat ; البنايات ; nom ; binaya ; l.ال.a+binay.بناي.r+at.ات.s ; les immeubles
2ourouppa ; أوروبا ; nom ; 2ourouppa ; - ; l’Europe
2ifri9ya ; إفريقيا ; nom ; - ; - ; l’Afrique
2asya ; آسيا ; nom ; - ; - ; l’Asie
2almanya ; ألمانيا ; nom ; - ; - ; l’Allemagne
2amrika ; أمريكا ; nom ; - ; - ; l’Amérique
ljanoubiya ; الجنوبية ; adjectif ; - ; - ; du Sud, au féminin
yassine ; ياسين ; nom ; - ; - ; Yassine
Toumoubilti ; طوموبيلتي ; nom ; a1-16-tomobil ; Toumoubilt.طوموبيلت.r+i.ي.o ; ma voiture
reda ; رضا ; nom ; - ; - ; Reda
baris ; باريس ; nom ; - ; - ; Paris
chanzilizi ; شانزيليزي ; nom ; - ; - ; les Champs-Élysées
bounjour ; بونجور ; expression ; - ; - ; bonjour, en français
mdinti ; مدينتي ; nom ; - ; mdint.مدينت.r+i.ي.o ; ma ville
mmek ; مّك ; nom ; a1-02-lwalida ; mm.مّ.r+ek.ك.o ; ta mère
jeddna ; جدّنا ; nom ; a1-02-jeddi ; jedd.جدّ.r+na.نا.o ; notre grand-père
ddouwar ; الدوّار ; nom ; a2-34-douwar ; d.ال.a+douwar.دوّار.r ; le village
douwar ; دوّار ; nom ; a2-34-douwar ; - ; village
ljbel ; الجبل ; nom ; a1-13-jbel ; l.ال.a+jbel.جبل.r ; la montagne
S7abi ; صحابي ; nom ; a1-01-sa7eb ; S7ab.صحاب.r+i.ي.o ; mes amis
SS7ab ; الصحاب ; nom ; a1-01-sa7eb ; S.ال.a+S7ab.صحاب.r ; les amis
lmachakil ; المشاكل ; nom ; a1-14-mouchkil ; l.ال.a+machakil.مشاكل.r ; les problèmes
l9hawi ; القهاوي ; nom ; a1-03-9ahwa ; l.ال.a+9hawi.قهاوي.r ; les cafés
lmitrou ; الميترو ; nom ; a2-27-mitrou ; l.ال.a+mitrou.ميترو.r ; le métro
bladek ; بلادك ; nom ; a2-20-blad ; blad.بلاد.r+ek.ك.o ; ton pays
7yatou ; حياتو ; nom ; a2-26-7ayat ; 7yat.حيات.r+ou.و.o ; sa vie
Tari9a ; طريقة ; nom ; - ; - ; manière, façon
3arfin ; عارفين ; adjectif ; - ; 3arf.عارف.r+in.ين.s ; ils savent
3alyin ; عاليين ; adjectif ; - ; 3aly.عالي.r+in.ين.s ; hauts
b7alou ; بحالو ; preposition ; - ; b7al.بحال.r+ou.و.o ; comme lui
b7alna ; بحالنا ; preposition ; - ; b7al.بحال.r+na.نا.o ; comme nous
lli_fat ; اللي فات ; expression ; - ; - ; dernier, passé
tghddit ; تغدّيت ; verbe ; - ; tghddi.تغدّي.r+t.ت.s ; j’ai déjeuné
t3echchiti ; تعشّيتي ; verbe ; - ; t3echchi.تعشّي.r+ti.تي.s ; tu as dîné
3ejbek ; عجبك ; verbe ; - ; 3ejb.عجب.r+ek.ك.o ; il t’a plu
3ejbni ; عجبني ; verbe ; - ; 3ejb.عجب.r+ni.ني.o ; il m’a plu
kanSoug ; كنسوڭ ; verbe ; - ; kan.كن.p+Soug.سوڭ.r ; je conduis
kaysket ; كيسكت ; verbe ; b1-38-sket ; kay.كي.p+sket.سكت.r ; il se tait
kay3awed ; كيعاود ; verbe ; a1-14-3awed ; kay.كي.p+3awed.عاود.r ; il raconte
kaytsennak ; كيتسنّاك ; verbe ; a1-14-tsenna ; kay.كي.p+tsenna.تسنّا.r+k.ك.o ; il t’attend
katsennani ; كتسنّاني ; verbe ; a1-14-tsenna ; kat.كت.p+senna.سنّا.r+ni.ني.o ; elle m’attend
sewwlou ; سوّلو ; verbe ; a1-10-sewwel ; sewwl.سوّل.r+ou.و.o ; il lui a demandé
techreb ; تشرب ; verbe ; a1-03-chreb ; te.ت.p+chreb.شرب.r ; boire, avec « tu »
kan5esser ; كنخسّر ; verbe ; b1-54-kay5esser ; kan.كن.p+5esser.خسّر.r ; je dépense
kanTeyyeb ; كنطيّب ; verbe ; a1-08-tiyyeb ; kan.كن.p+Teyyeb.طيّب.r ; je cuisine
kanfi9 ; كنفيق ; verbe ; a1-12-fa9 ; kan.كن.p+fi9.فيق.r ; je me réveille
ma_kay5demch ; ما كيخدمش ; verbe ; a1-12-5dem ; - ; il ne travaille pas
ma_kay3ref ; ما كيعرف ; verbe ; a1-10-3ref ; - ; il ne connaît
ma_kayzerbouch ; ما كيزربوش ; verbe ; b1-40-zreb ; - ; ils ne se pressent pas
kayzerbou ; كيزربو ; verbe ; b1-40-zreb ; kay.كي.p+zerb.زرب.r+ou.و.s ; ils se pressent
ma_kanchoufhach ; ما كنشوفهاش ; verbe ; a1-02-chaf ; - ; je ne la vois pas
ma_bghinach ; ما بغيناش ; verbe ; a1-03-bgha ; - ; nous ne voulons pas
ma_kan3ref ; ما كنعرف ; verbe ; a1-10-3ref ; - ; je ne connais
nrej3ou ; نرجعو ; verbe ; - ; n.ن.p+rej3.رجع.r+ou.و.s ; retourner, avec « nous »
skent ; سكنت ; verbe ; a1-07-saken ; sken.سكن.r+t.ت.s ; j’ai habité
3abiT ; عبيط ; adjectif ; - ; - ; bête, naïf
5laS ; خلاص ; expression ; - ; - ; c’est tout, il n’y a pas mieux
goultha ; ڭلتها ; verbe ; b1-38-gal ; goul.ڭل.r+t.ت.s+ha.ها.o ; je l’ai dit
Diyy9a ; ضيّقة ; adjectif ; a2-27-mdeyye9 ; - ; étroite
DDbab ; الضباب ; nom ; - ; D.ال.a+Dbab.ضباب.r ; le brouillard
Tyabha ; طيابها ; nom ; - ; Tyab.طياب.r+ha.ها.o ; sa cuisine, à elle
ankoun ; أنكون ; verbe ; - ; - ; je serai
bennesba ; بالنسبة ; preposition ; - ; - ; par rapport à
blaStha ; بلاصتها ; nom ; - ; blaSt.بلاصت.r+ha.ها.o ; sa place
douwwezt ; دوّزت ; verbe ; - ; douwwez.دوّز.r+t.ت.s ; j’ai passé
ghanredd ; غنردّ ; verbe ; b1-45-redd ; ghan.غن.p+redd.ردّ.r ; je vais rendre
ghay5eSSni ; غيخصّني ; verbe ; a1-16-5assni ; - ; il me faudra
ghaybghi ; غيبغي ; verbe ; a1-03-bgha ; ghay.غي.p+bghi.بغي.r ; il voudra
hadya ; هادية ; adjectif ; - ; - ; calme, au féminin
idan ; إذن ; connecteur ; - ; - ; donc
jihti ; جهتي ; nom ; - ; jiht.جهت.r+i.ي.o ; mon côté
kat3erfi ; كتعرفي ; verbe ; a1-10-3ref ; kat.كت.p+3erf.عرف.r+i.ي.s ; tu connais, à une femme
kay3ebbrou ; كيعبّرو ; verbe ; - ; kay.كي.p+3ebbr.عبّر.r+ou.و.s ; ils expriment
kayS7ab_lihoum ; كيصحاب ليهم ; expression ; - ; - ; ils croient
kaybeyynou ; كيبيّنو ; verbe ; - ; kay.كي.p+beyyn.بيّن.r+ou.و.s ; ils montrent
kaytghiyyer ; كيتغيّر ; verbe ; - ; kay.كي.p+tghiyyer.تغيّر.r ; il change
koullna ; كلّنا ; pronom ; - ; koull.كلّ.r+na.نا.o ; nous tous
2a5la9houm ; أخلاقهم ; nom ; - ; 2a5la9.أخلاق.r+houm.هم.o ; leurs bonnes manières
l2i7tiram ; الاحترام ; nom ; b1-42-7tiram ; l.ال.a+2i7tiram.احترام.r ; le respect
l3ala9at ; العلاقات ; nom ; - ; l.ال.a+3ala9.علاق.r+at.ات.s ; les relations
l7sen ; الحسن ; adverbe ; - ; l.ال.a+7sen.حسن.r ; le mieux
ma_m3roufch ; ما معروفش ; adjectif ; - ; - ; il n’est pas connu
raghabat ; رغبات ; nom ; - ; - ; des envies
2amina ; آمنة ; adjectif ; 2aman ; - ; sûre
wasila ; وسيلة ; nom ; - ; - ; moyen
siya7i ; سياحي ; adjectif ; - ; - ; touristique
tasawwou9 ; تسوّق ; nom ; - ; - ; des achats
sousyal_midya ; سوسيال ميديا ; nom ; - ; - ; les réseaux sociaux
thDri ; تهضري ; verbe ; - ; t.ت.p+hDr.هضر.r+i.ي.s ; parler, avec « tu », à une femme
tnebbe2 ; تنبّأ ; verbe ; - ; - ; prévoir
ttiramisou ; التيراميسو ; nom ; - ; t.ال.a+tiramisou.تيراميسو.r ; le tiramisu
ykounou ; يكونو ; verbe ; - ; y.ي.p+koun.كون.r+ou.و.s ; être, avec « ils »
''')
u.verbe('nta9el','nta9el','نتقل',['déménager','aller vivre ailleurs'],('a2-25-invitations',1,0),([('3awen','nta9el'),('3awn','nta9l')],[('عاون','نتقل')]),conj(['déménage','déménages','déménage','déménageons','déménagez','déménagent'],'déménagé','déménager'),'regulier','sentences.csv:2665','La source donne nta9alti, tnta9l et ynta9l ; les autres formes suivent le modèle de 3awen. Pour déménager, on dit très souvent r7el. nta9el, un peu plus soigné, se dit aussi pour changer de ville ou de pays.',[
 "nta9elt l SSwira hadi 3amayn. || J’ai déménagé| à| Essaouira|3,4 il y a deux ans.",
 "wach bghiti tnta9el l blad ou5ra? || Est-ce que| tu veux| déménager| dans|5 un autre |4pays ?",
 "yassine nta9el men lyoun l SSwira. || Yassine| a déménagé| de| Lyon| à| Essaouira.",
 "3a2ilti nta9lat, w beddelna lmedrasa. || Ma famille| a déménagé,| et| nous avons changé| d’école.",
 "ma_bghinach nnta9lou, hna 7sen. || Nous ne voulons pas| déménager,|3 c’est mieux |2ici.",
 "ghadi_nnta9el l dar kbira. || Je vais déménager| dans|3 une grande |2maison.",
 "kaynta9lou koul 3am! || Ils déménagent| chaque| année !",
 "ila nta9elti l hna, ghadi_nkounou jiran. || Si| tu déménages|2,3 ici,| nous serons| voisins."])
u.verbe('chbeh','chbeh','شبه',['ressembler (à, avec l)'],('a2-33-administration',1,0),([('dfe3','chbeh'),('def3','chebh')],[('دفع','شبه')]),conj(['ressemble','ressembles','ressemble','ressemblons','ressemblez','ressemblent'],'ressemblé','ressembler'),'regulier','sentences.csv:2209','Surtout au présent, avec l devant la personne ou la chose : kaychbeh l bbah, « il ressemble à son père ».',[
 "had lmdina katchbeh l mdinti. || Cette| ville| ressemble| à| ma ville.",
 "ma_kanchbehch l 5ouya. || Je ne ressemble pas| à| mon frère.",
 "l7ayat hna ma_katchbehch l l7ayat temma. || La vie| ici| ne ressemble pas| à| la vie| là-bas.",
 "nti katchebhi l mmek bezzaf! || Tu| ressembles|4 beaucoup|2 à|3 ta mère !",
 "had lbinayat kaychebhou l be3Diyyathoum. || Ces| immeubles| se ressemblent|3,4 entre eux.",
 "l7ouma dyalna katchbeh l douwar Sghir. ||1 Notre |0quartier| ressemble| à| un |5petit |4village.",
 "wach kanchbeh lih? || Est-ce que| je ressemble|2 à lui ?",
 "kanchebhou l jeddna, ana w 5ouya. || Nous ressemblons| à| notre grand-père,|5 mon frère |4et |3moi."])
v=u.verbes[-1]; v['temps_absents']=[{'temps':'imperatif','raison':'On ne donne pas l’ordre de ressembler à quelqu’un.'}]; v['formes']=[f for f in v['formes'] if f['temps']!='imperatif']

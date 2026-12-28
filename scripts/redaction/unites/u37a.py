from comp import *
u=Unite('b1-37-souvenir',('b1-37','b1-38')); u.theme='souvenirs'
N=u.nom
N('Sghour','صغر','sghouri','enfance','l’enfance')
N('zman','زمان','zman','temps','le temps')
N('jedda','جدّة','jedda','grand-mère','la grand-mère')
N('mounika','مونيكا','mounika','poupée','la poupée')
N('7jaya','حجاية','7jaya','conte','le conte')
N('7jayat','حجايات','7jaya','contes','les contes')
N('mou3ellima','معلّمة','mou3ellima','maîtresse','la maîtresse')
N('mou3ellim','معلّم','mou3ellima','maître','le maître')
N('bou3ou','بوعو','bou3ou','monstre','le monstre, le croque-mitaine')
N('me9leb','مقلب','me9leb','farce','la farce')
N('dmou3','دموع','dmou3','larmes','les larmes')
N('jiran','جيران','jiran','voisins','les voisins','aux voisins')
N('3icha','عيشة','3icha','vie, façon de vivre','la vie, la façon de vivre')
N('tilikoumand','تيليكوماند','tilikoumand','télécommande','la télécommande')
u.defs('''
Sghouri ; صغري ; nom ; sghouri ; Sghour.صغر.r+i.ي.o ; mon enfance
Sghourek ; صغرك ; nom ; sghouri ; Sghour.صغر.r+ek.ك.o ; ton enfance
Sghourna ; صغرنا ; nom ; sghouri ; Sghour.صغر.r+na.نا.o ; notre enfance
Sghourha ; صغرها ; nom ; sghouri ; Sghour.صغر.r+ha.ها.o ; son enfance, à elle
Sghourou ; صغرو ; nom ; sghouri ; Sghour.صغر.r+ou.و.o ; son enfance, à lui
dak_lwe9t ; داك الوقت ; expression ; dak-lwe9t ; - ; cette époque-là
3a9el ; عاقل ; adjectif ; 3a9el ; - ; qui se souvient
3a9la ; عاقلة ; adjectif ; 3a9el ; 3a9l.عاقل.r+a.ة.s ; qui se souvient, au féminin
3a9lin ; عاقلين ; adjectif ; 3a9el ; 3a9l.عاقل.r+in.ين.s ; qui se souviennent
ba9i ; باقي ; adverbe ; ba9i ; - ; encore
ba9a ; باقا ; adverbe ; ba9i ; - ; encore, au féminin
ba9in ; باقين ; adverbe ; ba9i ; - ; encore, au pluriel
jeddati ; جدّاتي ; nom ; jedda ; - ; ma grand-mère
weld_3emmi ; ولد عمّي ; expression ; weld-3emmi ; - ; mon cousin
bent_3emmi ; بنت عمّي ; expression ; weld-3emmi ; - ; ma cousine
wlad_3emmi ; ولاد عمّي ; expression ; weld-3emmi ; - ; mes cousins
weld_3emmek ; ولد عمّك ; expression ; weld-3emmi ; - ; ton cousin
kach_kach ; كاش كاش ; nom ; kach-kach ; - ; cache-cache
9bi7 ; قبيح ; adjectif ; 9bi7 ; - ; méchant, vilain
9bi7a ; قبيحة ; adjectif ; 9bi7 ; 9bi7.قبيح.r+a.ة.s ; méchante, vilaine
Drif ; ضريف ; adjectif ; drif ; - ; gentil
Drifa ; ضريفة ; adjectif ; drif ; Drif.ضريف.r+a.ة.s ; gentille
Drifin ; ضريفين ; adjectif ; drif ; Drif.ضريف.r+in.ين.s ; gentils
mfechchech ; مفشّش ; adjectif ; mfechchech ; - ; gâté
mfechchcha ; مفشّشة ; adjectif ; mfechchech ; - ; gâtée
kandouwwez ; كندوّز ; verbe ; - ; kan.كن.p+douwwez.دوّز.r ; je passe (un moment)
nensa ; ننسا ; verbe ; a2-35-nsa ; - ; oublier, avec « je »
ma3emmerni ; ما عمّرني ; adverbe ; a2-30-ma3emmri ; - ; jamais, moi
kan_kays7ab_liya ; كان كيسحاب ليا ; expression ; kay7sab-liya ; - ; je croyais
mfechcha ; مفشّشة ; adjectif ; mfechchech ; - ; gâtée
7echman ; حشمان ; adjectif ; 7echman ; - ; timide
7echmana ; حشمانة ; adjectif ; 7echman ; 7echman.حشمان.r+a.ة.s ; timide, au féminin
7echmanin ; حشمانين ; adjectif ; 7echman ; 7echman.حشمان.r+in.ين.s ; timides
bsiT ; بسيط ; adjectif ; bsit ; - ; simple
bsiTa ; بسيطة ; adjectif ; bsit ; bsiT.بسيط.r+a.ة.s ; simple, au féminin
kanbki ; كنبكي ; verbe ; kanbki ; kan.كن.p+bki.بكي.r ; je pleure
katbki ; كتبكي ; verbe ; kanbki ; kat.كت.p+bki.بكي.r ; tu pleures
kaybki ; كيبكي ; verbe ; kanbki ; kay.كي.p+bki.بكي.r ; il pleure
kaybkiw ; كيبكيو ; verbe ; kanbki ; kay.كي.p+bki.بكي.r+w.و.s ; ils pleurent
bkit ; بكيت ; verbe ; kanbki ; bki.بكي.r+t.ت.s ; j’ai pleuré
nebki ; نبكي ; verbe ; kanbki ; ne.ن.p+bki.بكي.r ; pleurer, avec « je »
bka ; بكا ; verbe ; kanbki ; - ; il a pleuré
bkat ; بكات ; verbe ; kanbki ; - ; elle a pleuré
kanne99ez ; كننقّز ; verbe ; kanne99ez ; kan.كن.p+ne99ez.نقّز.r ; je saute
katne99ez ; كتنقّز ; verbe ; kanne99ez ; kat.كت.p+ne99ez.نقّز.r ; tu sautes
kanne99zou ; كننقّزو ; verbe ; kanne99ez ; kan.كن.p+ne99z.نقّز.r+ou.و.s ; nous sautons
kantselle9 ; كنتسلّق ; verbe ; kantselle9 ; kan.كن.p+tselle9.تسلّق.r ; je grimpe
kantsell9ou ; كنتسلّقو ; verbe ; kantselle9 ; kan.كن.p+tsell9.تسلّق.r+ou.و.s ; nous grimpons
kayteselle9 ; كيتسلّق ; verbe ; kantselle9 ; - ; il grimpe
kant5asem ; كنتخاصم ; verbe ; kant5asem ; kan.كن.p+t5asem.تخاصم.r ; je me dispute
kant5asmou ; كنتخاصمو ; verbe ; kant5asem ; kan.كن.p+t5asm.تخاصم.r+ou.و.s ; nous nous disputons
kayt5asmou ; كيتخاصمو ; verbe ; kant5asem ; kay.كي.p+t5asm.تخاصم.r+ou.و.s ; ils se disputent
t5asemt ; تخاصمت ; verbe ; kant5asem ; t5asem.تخاصم.r+t.ت.s ; je me suis disputé
t5asemna ; تخاصمنا ; verbe ; kant5asem ; t5asem.تخاصم.r+na.نا.s ; nous nous sommes disputés
ch7al_men_merra ; شحال من مرّة ; expression ; ch7al-men-merra ; - ; plein de fois
3emmri_ma_nensa ; عمّري ما ننسا ; expression ; 3emmri-ma-nensa ; - ; je n’oublierai jamais
3emmerni_ma_nensa ; عمّرني ما ننسا ; expression ; 3emmri-ma-nensa ; - ; je n’oublierai jamais
b7al_ila ; بحال إلا ; connecteur ; b7al-ila ; - ; comme si
kan_kay7sab_liya ; كان كيحساب ليا ; expression ; kay7sab-liya ; - ; je croyais (à tort)
kan_kay7sab_lik ; كان كيحساب ليك ; expression ; kay7sab-liya ; - ; tu croyais (à tort)
kan_kay7sab_lina ; كان كيحساب لينا ; expression ; kay7sab-liya ; - ; nous croyions (à tort)
kan_kay7sab_lih ; كان كيحساب ليه ; expression ; kay7sab-liya ; - ; il croyait (à tort)
kan_kay7sab_liha ; كان كيحساب ليها ; expression ; kay7sab-liya ; - ; elle croyait (à tort)
kayfekkerni ; كيفكّرني ; verbe ; kayfekkerni ; kay.كي.p+fekker.فكّر.r+ni.ني.o ; il me rappelle
katfekkerni ; كتفكّرني ; verbe ; kayfekkerni ; kat.كت.p+fekker.فكّر.r+ni.ني.o ; elle me rappelle
katfekkrek ; كتفكّرك ; verbe ; kayfekkerni ; kat.كت.p+fekkr.فكّر.r+ek.ك.o ; elle te rappelle
tbeddel ; تبدّل ; verbe ; tbeddel ; - ; il a changé
tbeddlat ; تبدّلات ; verbe ; tbeddel ; tbeddl.تبدّل.r+at.ات.s ; elle a changé
tbeddlou ; تبدّلو ; verbe ; tbeddel ; tbeddl.تبدّل.r+ou.و.s ; ils ont changé
nefs ; نفس ; adjectif ; - ; - ; le même, la même
kat7ki ; كتحكي ; verbe ; - ; kat.كت.p+7ki.حكي.r ; elle raconte
kay7ki ; كيحكي ; verbe ; - ; kay.كي.p+7ki.حكي.r ; il raconte
kat3ejbha ; كتعجبها ; verbe ; - ; - ; elle lui plaît, à elle
derna ; درنا ; verbe ; a1-01-dar ; der.در.r+na.نا.s ; nous avons fait
3iniha ; عينيها ; nom ; a1-09-3in ; - ; ses yeux, à elle
3awdat ; عاودات ; verbe ; a1-14-3awed ; 3awd.عاود.r+at.ات.s ; elle a raconté
3awedti ; عاودتي ; verbe ; a1-14-3awed ; 3awed.عاود.r+ti.تي.s ; tu as raconté
fella7 ; فلّاح ; nom ; a2-34-fella7 ; - ; agriculteur
kaykmiw ; كيكميو ; verbe ; a2-23-kankmi ; kay.كي.p+kmi.كمي.r+w.و.s ; ils fument
katghenni ; كتغنّي ; verbe ; a1-15-kanghenni ; kat.كت.p+ghenni.غنّي.r ; elle chante
kountou ; كنتو ; verbe ; a1-02-kan ; koun.كن.r+tou.تو.s ; vous étiez
ma_kounnach ; ما كنّاش ; verbe ; a1-02-kan ; - ; nous n’étions pas
ma_kountich ; ما كنتيش ; verbe ; a1-02-kan ; - ; tu n’étais pas
katle3bou ; كتلعبو ; verbe ; a1-15-l3eb ; kat.كت.p+le3b.لعب.r+ou.و.s ; vous jouez
kantferrjou ; كنتفرّجو ; verbe ; - ; kan.كن.p+tferrj.تفرّج.r+ou.و.s ; nous regardons
ma_ba9ich ; ما باقيش ; adverbe ; ba9i ; - ; ne… plus
bikoum ; بيكم ; preposition ; - ; - ; avec vous
lweld ; الولد ; nom ; a1-02-weld ; l.ال.a+weld.ولد.r ; le garçon
5ebbit ; خبّيت ; verbe ; - ; - ; j’ai caché
3emmerha ; عمّرها ; adverbe ; a2-30-ma3emmri ; - ; jamais, elle
ma_nsat ; ما نسات ; verbe ; a1-16-nsit ; - ; elle n’a pas oublié
kan3awed ; كنعاود ; verbe ; a1-14-3awed ; kan.كن.p+3awed.عاود.r ; je raconte
kat3awed ; كتعاود ; verbe ; a1-14-3awed ; kat.كت.p+3awed.عاود.r ; elle raconte
amin ; آمين ; expression ; - ; - ; amen
DDe7ka ; الضحكة ; nom ; - ; - ; le rire
ma_tbeddlatch ; ما تبدّلاتش ; verbe ; tbeddel ; - ; elle n’a pas changé
ma_tbeddelch ; ما تبدّلش ; verbe ; tbeddel ; - ; il n’a pas changé
Sba7 ; صباح ; nom ; a1-06-sba7 ; - ; matin
kayghewwet ; كيغوّت ; verbe ; - ; kay.كي.p+ghewwet.غوّت.r ; il crie
ri7at ; ريحة ; nom ; a2-24-ri7a ; - ; l’odeur de
sewweltek ; سوّلتك ; verbe ; a1-10-sewwel ; sewwelt.سوّلت.r+ek.ك.o ; je t’ai demandé
fekkerni ; فكّرني ; verbe ; kayfekkerni ; fekker.فكّر.r+ni.ني.o ; il m’a rappelé
ghadi_nkoun ; غادي نكون ; verbe ; a1-02-kan ; - ; je serai
kankoun ; كنكون ; verbe ; a1-02-kan ; - ; je suis d’habitude
blkoura ; بالكورة ; nom ; a1-15-koura ; - ; au ballon
bSghouri ; بصغري ; nom ; sghouri ; - ; à mon enfance
3emmri_ma_nensah ; عمّري ما ننساه ; expression ; 3emmri-ma-nensa ; - ; je ne l’oublierai jamais
kanb9aw ; كنبقاو ; verbe ; - ; - ; nous restons
sehranin ; سهرانين ; adjectif ; - ; - ; qui veillent
chi_merrat ; شي مرّات ; adverbe ; - ; - ; parfois
rak ; راك ; pronom ; - ; - ; te voilà : tu es bien
biha ; بيها ; preposition ; - ; - ; avec elle
mat ; مات ; verbe ; mat ; - ; il est mort
matet ; ماتت ; verbe ; mat ; mat.مات.r+et.ت.s ; elle est morte
llah_yre7mou ; الله يرحمو ; expression ; llah-yre7mou ; - ; paix à son âme
llah_yre7mha ; الله يرحمها ; expression ; llah-yre7mou ; - ; paix à son âme, à elle
''')
def g0(f):
    def g(t,p,pol):
        x=f(t,p,pol)
        for a in 'aeiouéh':
            x=x.replace('je '+a,'j’'+a).replace(' ne '+a,' n’'+a)
        return x
    return g
def refl(t,p,pol):
    P={'1s':0,'2sm':1,'2sf':1,'3sm':2,'3sf':2,'1p':3,'2p':4,'3p':5}; i=P[p]; n=pol=='negatif'
    S={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}[p]
    R=['me','te','se','nous','vous','se'][i]; PR=['souviens','souviens','souvient','souvenons','souvenez','souviennent'][i]
    E=['suis','es','est','sommes','êtes','sont'][i]; r2={'me':'m’','te':'t’','se':'s’'}.get(R,R+' ') if E[0] in 'eê' else R+' '
    if t=='present': return f"{S} ne {R} {PR} pas" if n else f"{S} {R} {PR}"
    pp='souvenus' if i>2 else 'souvenue' if p=='3sf' else 'souvenu'
    if t=='passe': return f"{S} ne {r2}{E} pas {pp}" if n else f"{S} {r2}{E} {pp}"
    al=['vais','vas','va','allons','allez','vont'][i]
    if t=='futur': return f"{S} ne {al} pas {R} souvenir" if n else f"{S} {al} {R} souvenir"
    return ('ne pas ' if n else '')+f"{R} souvenir"+(", avec" if t=='forme_courte' else ", ordre, avec")+f" « {S} »"
u.verbe('39el','39el','عقل',['se souvenir (de, avec 3la)'],('a2-17-restaurant',0,0),([('Tleb','39el'),('Telb','3e9l')],[('طلب','عقل')]),refl,'regulier','sentences.csv:9664','La source donne 39elt, 39elti, kan39el et y39el ; les autres formes suivent le modèle de Tleb.',[
 "wach 39elti 3liya{de_moi}? || Est-ce que| tu te souviens| de moi ?",
 "39elt 3la smiytek. || Je me souviens| de| ton nom.",
 "kan39el 3la ddar l9dima. || Je me souviens| de| la |3vieille |2maison.",
 "ma_39eltch 3lih{de_lui}. || Je ne me souviens pas| de lui.",
 "salma 3e9lat 3la koulchi. || Salma| se souvient| de| tout.",
 "wach 39eltou 3la karim? || Est-ce que| vous vous souvenez| de| Karim ?",
 "jeddi dima kay39el 3la had nnhar. || Mon grand-père|2 se souvient |1toujours|3 de| ce| jour.",
 "39el 3la had lkelma! || Souviens-toi| de| ce| mot !"])
u.verbe('kber','kber','كبر',['grandir','vieillir'],('a2-17-restaurant',0,0),([('Tleb','kber'),('Telb','kebr')],[('طلب','كبر')]),conj(['grandis','grandis','grandit','grandissons','grandissez','grandissent'],'grandi','grandir'),'regulier','sentences.csv:8907','La source donne kber et kbert ; les autres formes suivent le modèle de Tleb.',[
 "kbert f kaza. || J’ai grandi| à| Casablanca.",
 "fin kberti? || Où| as-tu grandi ?",
 "salma kebrat 7da lb7er. || Salma| a grandi| au bord de| la mer.",
 "kberna f nefs l7ouma. || Nous avons grandi| dans| le même| quartier.",
 "drari kaykebrou dghya! || Les enfants| grandissent| vite !".replace("drari","ddrari"),
 "karim ma_kberch f kaza. || Karim| n’a pas grandi| à| Casablanca.",
 "weldi ghadi_ykber f lmeghrib. || Mon fils| va grandir| au| Maroc.",
 "jedda kebrat, w ba9a kat7ki l7jayat. || Grand-mère| a vieilli,| et|4 elle raconte |3encore|5 les contes."])

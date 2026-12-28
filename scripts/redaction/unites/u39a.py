from comp import *
u=Unite('b1-39-avis',('b1-39','b1-40')); u.theme='avis'
N=u.nom
N('ra2y','رأي','ra2y','avis','l’avis')
N('mawDou3','موضوع','mawdou3','sujet','le sujet')
N('ni9ach','نقاش','ni9ach','débat','le débat')
N('7a9i9a','حقيقة','7a9i9a','vérité','la vérité')
N('9ima','قيمة','9ima','valeur','la valeur')
N('te5erbi9','تخربيق','te5erbi9','n’importe quoi','les bêtises')
u.defs('''
ra2yi ; رأيي ; nom ; ra2y ; ra2y.رأي.r+i.ي.o ; mon avis
ra2yek ; رأيك ; nom ; ra2y ; ra2y.رأي.r+ek.ك.o ; ton avis
ra2you ; رأيو ; nom ; ra2y ; ra2y.رأي.r+ou.و.o ; son avis
f_naDari ; ف نضري ; expression ; f-nadari ; - ; à mon avis
f_naDarek ; ف نضرك ; expression ; f-nadari ; - ; à ton avis
f_naDarha ; ف نضرها ; expression ; f-nadari ; - ; à son avis, à elle
bennesba_liya ; بالنسبة ليا ; expression ; bennesba-liya ; - ; pour moi, quant à moi
bennesba_lik ; بالنسبة ليك ; expression ; bennesba-liya ; - ; pour toi, quant à toi
bennesba_lih ; بالنسبة ليه ; expression ; bennesba-liya ; - ; pour lui, quant à lui
bennesba_liha ; بالنسبة ليها ; expression ; bennesba-liya ; - ; pour elle, quant à elle
mouhimm ; مهمّ ; adjectif ; mouhimm ; - ; important
mouhimma ; مهمّة ; adjectif ; mouhimm ; mouhimm.مهمّ.r+a.ة.s ; importante
moufid ; مفيد ; adjectif ; moufid ; - ; utile
moufida ; مفيدة ; adjectif ; moufid ; moufid.مفيد.r+a.ة.s ; utile, au féminin
3adi ; عادي ; adjectif ; 3adi ; - ; normal
3adiya ; عادية ; adjectif ; 3adi ; 3adi.عادي.r+ya.ة.s ; normale
awwalan ; أوّلا ; adverbe ; awwalan ; - ; d’abord, premièrement
zid_3liha ; زيد عليها ; connecteur ; zid-3liha ; - ; en plus de ça
matalan ; مثلا ; adverbe ; matalan ; - ; par exemple
ya3ni ; يعني ; connecteur ; ya3ni ; - ; c’est-à-dire, autrement dit
2idan ; إذن ; connecteur ; 2idan ; - ; donc
iwa ; إوا ; expression ; iwa ; - ; eh bien, alors
Dedd ; ضدّ ; preposition ; dedd ; - ; contre
S7i7 ; صحيح ; adjectif ; s7i7 ; - ; vrai, exact
S7i7a ; صحيحة ; adjectif ; s7i7 ; S7i7.صحيح.r+a.ة.s ; vraie, exacte
bel3eks ; بالعكس ; connecteur ; bel3eks ; - ; au contraire
kif_kif ; كيف كيف ; expression ; kif-kif ; - ; pareil, la même chose
Tab3an ; طبعا ; adverbe ; tab3an ; - ; bien sûr, évidemment
fi3lan ; فعلا ; adverbe ; fi3lan ; - ; en effet, effectivement
wa5a_hakkak ; واخا هكّاك ; connecteur ; wa5a-hakkak ; - ; quand même, malgré ça
men_jiha ; من جهة ; connecteur ; men-jiha ; - ; d’un côté
men_jiha_ou5ra ; من جهة أخرى ; connecteur ; men-jiha ; - ; d’un autre côté
3oumouman ; عموما ; adverbe ; 3oumouman ; - ; en général
l7a9i9a ; الحقيقة ; nom ; 7a9i9a ; l.ال.a+7a9i9a.حقيقة.r ; la vérité
kan9tare7 ; كنقترح ; verbe ; kan9tare7 ; kan.كن.p+9tare7.قترح.r ; je propose
kat9tare7 ; كتقترح ; verbe ; kan9tare7 ; kat.كت.p+9tare7.قترح.r ; tu proposes
kat9tar7i ; كتقترحي ; verbe ; kan9tare7 ; kat.كت.p+9tar7.قترح.r+i.ي.s ; tu proposes, à une femme
kay9tare7 ; كيقترح ; verbe ; kan9tare7 ; kay.كي.p+9tare7.قترح.r ; il propose
9ne3 ; قنع ; verbe ; 9ne3 ; - ; il a convaincu
9ne3ni ; قنعني ; verbe ; 9ne3 ; 9ne3.قنع.r+ni.ني.o ; il m’a convaincu
9ne3tini ; قنعتيني ; verbe ; 9ne3 ; 9ne3.قنع.r+ti.تي.s+ni.ني.o ; tu m’as convaincu
9ne3tek ; قنعتك ; verbe ; 9ne3 ; 9ne3t.قنعت.r+ek.ك.o ; je t’ai convaincu
ma_9ne3tinich ; ما قنعتينيش ; verbe ; 9ne3 ; - ; tu ne m’as pas convaincu
ma_9ne3nich ; ما قنعنيش ; verbe ; 9ne3 ; - ; il ne m’a pas convaincu
m9tane3 ; مقتنع ; adjectif ; m9tane3 ; - ; convaincu
m9tan3a ; مقتنعة ; adjectif ; m9tane3 ; m9tan3.مقتنع.r+a.ة.s ; convaincue
m9tan3in ; مقتنعين ; adjectif ; m9tane3 ; m9tan3.مقتنع.r+in.ين.s ; convaincus
ma_m9tane3ch ; ما مقتنعش ; adjectif ; m9tane3 ; - ; pas convaincu
kan7tarem ; كنحترم ; verbe ; kan7tarem ; kan.كن.p+7tarem.حترم.r ; je respecte
kat7tarem ; كتحترم ; verbe ; kan7tarem ; kat.كت.p+7tarem.حترم.r ; tu respectes
kan7tarmek ; كنحترمك ; verbe ; kan7tarem ; kan.كن.p+7tarm.حترم.r+ek.ك.o ; je te respecte
kay7tarem ; كيحترم ; verbe ; kan7tarem ; kay.كي.p+7tarem.حترم.r ; il respecte
ma_mttafe9ch ; ما متّافقش ; adjectif ; a2-27-mttafe9 ; - ; pas d’accord
ma_mttaf9ach ; ما متّافقاش ; adjectif ; a2-27-mttafe9 ; - ; pas d’accord, à une femme
ma_mttaf9inch ; ما متّافقينش ; adjectif ; a2-27-mttafe9 ; - ; pas d’accord, à plusieurs
ma_3endekch ; ما عندكش ; expression ; - ; - ; tu n’as pas
ma_3endhach ; ما عندهاش ; expression ; - ; - ; elle n’a pas
ma_3endouch ; ما عندوش ; expression ; - ; - ; il n’a pas
mou3ellima ; معلّمة ; nom ; b1-37-mou3ellima ; - ; maîtresse d’école
ddrari ; الدراري ; nom ; a2-22-drari ; d.ال.a+drari.دراري.r ; les enfants
jarha ; جارها ; nom ; a1-07-jar ; jar.جار.r+ha.ها.o ; son voisin, à elle
kayle3bou ; كيلعبو ; verbe ; a1-15-l3eb ; - ; ils jouent
ma_kaysem3ouch ; ما كيسمعوش ; verbe ; a2-30-sme3 ; - ; ils n’écoutent pas
ttafe9na ; تّافقنا ; verbe ; a2-27-mttafe9 ; - ; nous nous sommes mis d’accord
ttaf9ou ; تّافقو ; verbe ; a2-27-mttafe9 ; - ; ils se sont mis d’accord
ja ; جا ; verbe ; a1-05-ja ; - ; il est venu
ma_jach ; ما جاش ; verbe ; a1-05-ja ; - ; il n’est pas venu
beddel ; بدّل ; verbe ; a2-21-beddel ; - ; change
l5izzou ; الخيزو ; nom ; a1-08-5izzou ; - ; les carottes
rah ; راه ; autre ; a2-22-rah ; - ; il est, vraiment
raha ; راها ; autre ; a2-22-rah ; - ; elle est, vraiment
nefs ; نفس ; autre ; - ; - ; le même, la même
l7e99 ; الحقّ ; nom ; - ; - ; la raison, le droit
7itach ; حيتاش ; connecteur ; a1-06-7it ; - ; parce que
men_jiha_5ra ; من جهة خرى ; connecteur ; men-jiha ; - ; d’un autre côté
lfikra ; الفكرة ; nom ; a1-15-fikra ; l.ال.a+fikra.فكرة.r ; l’idée
n9en3ek ; نقنعك ; verbe ; 9ne3 ; n.ن.p+9en3.قنع.r+ek.ك.o ; te convaincre, avec « je »
sken ; سكن ; verbe ; a1-07-sken ; - ; habite
lvidyouwat ; الفيديوات ; nom ; a2-30-vidyou ; - ; les vidéos
sri3 ; سريع ; adjectif ; - ; - ; rapide
nchrih ; نشريه ; verbe ; a1-04-chra ; nchri.نشري.r+h.ه.o ; l’acheter, avec « je »
tjerrbi ; تجرّبي ; verbe ; a1-11-jerreb ; - ; essayer, avec « tu », à une femme
''')
u.verbe('denn','Denn','ضنّ',['penser, croire'],('a2-23-medecin',0,0),([('7ess','Denn')],[('حسّ','ضنّ')]),conj(['pense','penses','pense','pensons','pensez','pensent'],'pensé','penser'),'double','sentences.csv:146','La source donne surtout kanDenn, katDenn et tanDenn ; les autres formes suivent le modèle de 7ess.',[
 "kanDenn belli hadi fikra zwina. || Je pense| que| c’est|4 une bonne |3idée.",
 "wach katDenn ghadi_yji? || Est-ce que| tu penses| qu’il va venir ?",
 "ma_kanDennch. || Je ne pense pas.",
 "salma katDenn{elle_pense} belli lfilm zwin. || Salma| pense| que| le film| est beau.",
 "kounna kanDennou belli hadchi sahel. || 0,1Nous pensions|2 que| ça,| c’était facile.",
 "wach katDennou belli had lmawDou3 mouhimm? || Est-ce que| vous pensez| que| ce| sujet| est important ?",
 "karim kayDenn belli 3endou l7e99. || Karim| pense| qu’|il a| raison.",
 "Dennit belli mchiti. || J’ai pensé| que| tu étais parti."])
u.verbe('ban','ban','بان',['sembler, apparaître'],('a2-34-animaux',1,0),([('bat','ban'),('bet','ben')],[('بتّ','بنت'),('بتنا','بنّا'),('بات','بان')]),conj(['semble','sembles','semble','semblons','semblez','semblent'],'semblé','sembler'),'creux','sentences.csv:1516','La source donne ban, kayban et katban ; les autres formes suivent le modèle de bat.',[
 "had lfikra katban liya zwina. || Cette| idée|3 me |2semble| bonne.",
 "kayban liya belli lma7al sadd. || 0,1Il me semble|2 que| le magasin| est fermé.",
 "kifach ban lik lfilm? || Comment|1,2 as-tu trouvé|3 le film ?",
 "katban{tu_sembles} 3eyyan. || Tu as l’air| fatigué.",
 "ma_kaybanch liya sahel. || 0,1Ça ne me semble pas|2 facile.",
 "salma katban{elle_semble} fer7ana. || Salma| a l’air| contente.",
 "ghadi_yban lik S3ib f llewwel. || 0,1Ça va te sembler|2 difficile| au| début.",
 "lktouba kaybanou jdad. || Les livres| semblent| neufs."])
for v in u.verbes:
    v['temps_absents']=[{'temps':'imperatif','raison':'On ne l’emploie presque pas.'}]
    v['formes']=[f for f in v['formes'] if f['temps']!='imperatif']

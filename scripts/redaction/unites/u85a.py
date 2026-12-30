from comp import *
u=Unite('b2-85-jeunes',('b2-85',)); u.theme='conversation'
u.defs('''
sat ; سات ; nom ; sat ; - ; pote, mec
bougous ; بوڭوس ; adjectif ; bougous ; - ; beau gosse
mbougeS ; مبوڭص ; adjectif ; mbouges ; - ; stylé, classe
mbougSa ; مبوڭصة ; adjectif ; mbouges ; - ; stylée, classe
mbougSin ; مبوڭصين ; adjectif ; mbouges ; - ; stylés, classe
lebsa ; لبسة ; nom ; lebsa ; - ; une tenue
llebsa ; اللبسة ; nom ; lebsa ; l.ال.a+lebsa.لبسة.r ; la tenue
lamoud ; لامود ; nom ; lamoud ; - ; la mode
mebli ; مبلي ; adjectif ; mebli ; - ; accro
mebliya ; مبلية ; adjectif ; mebli ; - ; accro, au féminin
mseTTi ; مسطّي ; adjectif ; msetti ; - ; dingue, fou
mseTTiya ; مسطّية ; adjectif ; msetti ; - ; dingue, folle
lmseTTiya ; المسطّية ; adjectif ; msetti ; l.ال.a+mseTTiya.مسطّية.r ; la folle
msaTya ; مساطية ; adjectif ; msetti ; - ; folle, de folie
zga ; زڭا ; expression ; zga ; - ; calme-toi, arrête
mberre3 ; مبرّع ; adjectif ; mberre3 ; - ; impeccable, super
mberr3a ; مبرّعة ; adjectif ; mberre3 ; - ; impeccable, super, au féminin
ghzal ; غزال ; adjectif ; ghzal ; - ; magnifique
ghzala ; غزالة ; adjectif ; ghzal ; - ; magnifique, au féminin
tserkila ; تسركيلة ; nom ; tserkila ; - ; un tour, une virée
Tlila ; طليلة ; nom ; tlila ; - ; un coup d’œil
ch3er ; شعر ; nom ; ch3er ; - ; cheveux
chch3er ; الشعر ; nom ; ch3er ; ch.ال.a+ch3er.شعر.r ; les cheveux
che3rek ; شعرك ; nom ; ch3er ; che3r.شعر.r+ek.ك.o ; tes cheveux
che3ri ; شعري ; nom ; ch3er ; che3r.شعر.r+i.ي.o ; mes cheveux
che3rou ; شعرو ; nom ; ch3er ; che3r.شعر.r+ou.و.o ; ses cheveux, à lui
lwachm ; الوشم ; nom ; lwachm ; l.ال.a+wachm.وشم.r ; le tatouage
wachm ; وشم ; nom ; lwachm ; - ; un tatouage
mSa7eb ; مصاحب ; adjectif ; msa7eb ; - ; en couple, au masculin
mSa7ba ; مصاحبة ; adjectif ; msa7eb ; - ; en couple, au féminin
mSa7bin ; مصاحبين ; adjectif ; msa7eb ; - ; en couple
kay7emme9 ; كيحمّق ; verbe ; kay7emme9 ; - ; il rend fou : c’est dingue, c’est à tomber
kat7emme9 ; كتحمّق ; verbe ; kay7emme9 ; - ; elle rend fou : elle est à tomber
7emm9atou ; حمّقاتو ; verbe ; kay7emme9 ; 7emm9at.حمّقات.r+ou.و.o ; elle l’a rendu fou
bach_njik_dirikt ; باش نجيك ديريكت ; expression ; dirikt ; - ; pour te parler franchement
dirikt ; ديريكت ; adverbe ; dirikt ; - ; direct, franchement
ttanammour ; التنمّر ; nom ; ttanammour ; tt.ال.a+anammour.تنمّر.r ; le harcèlement
kijak ; كيجاك ; verbe ; a1-05-ja ; kija.كيجا.r+k.ك.o ; comment tu trouves (une chose au masculin)
kijatek ; كيجاتك ; verbe ; a1-05-ja ; kijat.كيجات.r+ek.ك.o ; comment tu trouves (une chose au féminin)
kijawek ; كيجاوك ; verbe ; a1-05-ja ; kijaw.كيجاو.r+ek.ك.o ; comment tu trouves (au pluriel)
kijatkoum ; كيجاتكم ; verbe ; a1-05-ja ; kijat.كيجات.r+koum.كم.o ; comment vous trouvez
jani ; جاني ; verbe ; a1-05-ja ; ja.جا.r+ni.ني.o ; il m’est venu : je le trouve
jatni ; جاتني ; verbe ; a1-05-ja ; jat.جات.r+ni.ني.o ; elle m’est venue : je la trouve
jawni ; جاوني ; verbe ; a1-05-ja ; jaw.جاو.r+ni.ني.o ; ils me sont venus : je les trouve
ma_janich ; ما جانيش ; verbe ; a1-05-ja ; - ; il ne m’est pas venu : je ne le trouve pas
jaha ; جاها ; verbe ; a1-05-ja ; ja.جا.r+ha.ها.o ; il lui est venu : elle a reçu
Dreb ; ضرب ; verbe ; b1-57-dreb ; - ; il a frappé ; avec tserkila : il a fait
Drebt ; ضربت ; verbe ; b1-57-dreb ; - ; j’ai frappé ; avec tserkila : j’ai fait
Drebti ; ضربتي ; verbe ; b1-57-dreb ; - ; tu as frappé ; avec Tlila : tu as jeté
Drebna ; ضربنا ; verbe ; b1-57-dreb ; - ; nous avons frappé ; avec tserkila : nous avons fait
Derbat ; ضربات ; verbe ; b1-57-dreb ; - ; elle a frappé ; avec Tlila : elle a jeté
ma_Drebnach ; ما ضربناش ; verbe ; b1-57-dreb ; - ; nous n’avons pas frappé ; avec tserkila : pas fait
kanDerbou ; كنضربو ; verbe ; b1-57-dreb ; - ; nous frappons ; avec tserkila : nous faisons
nDerbou ; نضربو ; verbe ; b1-57-dreb ; - ; faire (un tour), jeter (un œil), avec « nous »
nDreb ; نضرب ; verbe ; b1-57-dreb ; - ; faire (un tour), jeter (un œil), avec « je »
nDrebou ; نضربو ; verbe ; - ; - ; (forme fausse)
Dreb_Tlila ; ضرب طليلة ; expression ; b1-57-dreb ; - ; jette un coup d’œil
ma_ttberhechch ; ما تتبرهشش ; verbe ; tberhech ; - ; ne fais pas l’idiot
rayan ; ريان ; nom ; - ; - ; Rayan
inas ; إيناس ; nom ; - ; - ; Inas
hind ; هند ; nom ; - ; - ; Hind
ay5elli ; أيخلّي ; verbe ; b2-74-5ella ; - ; il fera que
lbougous ; البوڭوس ; adjectif ; bougous ; - ; le beau gosse
ma_mSa7binch ; ما مصاحبينش ; adjectif ; msa7eb ; - ; pas en couple
ttserkila ; التسركيلة ; nom ; tserkila ; - ; le tour, la virée
7ammou ; حمّو ; nom ; - ; - ; Hammou
sara ; سارة ; nom ; - ; - ; Sara
De7k ; ضحك ; nom ; b1-51-de7k ; - ; de la rigolade
chritih ; شريتيه ; verbe ; a1-04-chra ; chriti.شريتي.r+h.ه.o ; tu l’as acheté
malkoum ; مالكم ; expression ; a1-09-malek ; mal.مال.r+koum.كم.o ; qu’avez-vous
bach_njik_nichan ; باش نجيك نيشان ; expression ; - ; - ; pour te parler franchement
llil_kamel ; الليل كامل ; expression ; - ; - ; toute la nuit
m9eTTe3 ; مقطّع ; adjectif ; - ; - ; déchiré
jibih ; جيبيه ; verbe ; a2-17-jab ; jibi.جيبي.r+h.ه.o ; apporte-le, à une femme
n5eyyTou ; نخيّطو ; verbe ; b1-48-kan5eyyet ; n5eyyT.نخيّط.r+ou.و.o ; le recoudre, avec « je »
b7ali ; بحالي ; preposition ; a1-15-b7al ; b7al.بحال.r+i.ي.o ; comme moi
kaysme3na ; كيسمعنا ; verbe ; a2-30-sme3 ; kaysme3.كيسمع.r+na.نا.o ; il nous entend
kat3eyyeT ; كتعيّط ; verbe ; a1-14-3eyyet ; - ; tu appelles
3eyyTat ; عيّطات ; verbe ; a1-14-3eyyet ; - ; elle a appelé
jeddat ; جدّات ; nom ; b1-37-jedda ; - ; la grand-mère de
bentha ; بنتها ; nom ; a1-02-bent ; bent.بنت.r+ha.ها.o ; sa fille, à elle
chaf ; شاف ; verbe ; a1-02-chaf ; - ; il a vu
ch7al_zwin ; شحال زوين ; expression ; - ; - ; que c’est beau
babagha2 ; ببغاء ; nom ; b1-51-babbagha2 ; - ; un perroquet
kayt3erreD ; كيتعرّض ; verbe ; - ; - ; il subit
kaylbes ; كيلبس ; verbe ; a1-11-lbes ; - ; il porte
y5elli ; يخلّي ; verbe ; b2-74-5ella ; - ; il fait que
ybanou ; يبانو ; verbe ; b1-39-ban ; - ; avoir l’air, avec « ils »
ghadi_ykoun ; غادي يكون ; verbe ; a1-02-kan ; - ; il sera
kan3ichou ; كنعيشو ; verbe ; b1-38-3ach ; - ; nous vivons
f_aw9at ; ف أوقات ; expression ; - ; - ; à une époque
lwe9t_kamel ; الوقت كامل ; expression ; - ; - ; tout le temps
''')
T=('b1-59-etranger',1,0); 
def quad(a,b,ar): return ([('kerfeS',a),('kerfS',b)],[('كرفص',ar)])
u.verbe('tserkel','tserkel','تسركل',['se balader, traîner'],T,quad('serkel','serkl','سركل'),conj(['me balade','te balades','se balade','nous baladons','vous baladez','se baladent'],'baladé','se balader'),'regulier','sentences.csv:786','La source donne « ntserkel » ; les autres formes suivent le modèle de tkerfeS. Familier. En darija de tout le monde : kantsara.',[
 "ma_krehtch ntserkel chwiya. || J’aimerais bien| me balader| un peu.",
 "tserkelna f lmdina 7tta l llil. || Nous avons traîné| en| ville| jusqu’|4,5 au soir.",
 "kaytserkel bou7dou. || Il se balade| tout seul.",
 "fin tserkelti lbare7? || Où| as-tu traîné| hier ?",
 "ddrari kaytserklou 7da lb7er. || Les jeunes| se baladent| au bord de| la mer.",
 "ma_kantserkelch f chchta. || Je ne me balade pas| sous| la pluie.",
 "ghadi ntserklou ghedda. ||0,1 Nous allons nous balader| demain.",
 "yallah ntserklou! || Allez,| on va se balader !"])
u.verbe('tberhech','tberhech','تبرهش',['faire l’idiot, faire le gamin'],T,quad('berhech','berhch','برهش'),conj(['fais l’idiot','fais l’idiot','fait l’idiot','faisons les idiots','faites les idiots','font les idiots'],'fait l’idiot','faire l’idiot'),'regulier','sentences.csv:5508','De berhouch, « gamin ». La source donne « kantberhech » ; les autres formes suivent le modèle de tkerfeS.',[
 "ana ghir kantberhech. || Je fais| juste| l’idiot.".replace("|| Je fais| juste| l’idiot","||2 Je fais|1 juste|2 l’idiot"),
 "baraka! ma_ttberhechch! || Ça suffit !| Ne fais pas l’idiot !",
 "tberhechna w D7ekna. || Nous avons fait les idiots| et| nous avons ri.",
 "3lach kattberhech f l9ism? || Pourquoi| fais-tu l’idiot| en| classe ?",
 "ddrari kaytberhchou llil_kamel. || Les gamins| font les idiots| toute la nuit.",
 "3endou 5emsin 3am w mazal kaytberhech! || Il a| cinquante| ans| et| il fait| encore| l’idiot !".replace("| il fait| encore| l’idiot","|5 il fait|4 encore|5 l’idiot"),
 "tberhecht, sme7_liya. || J’ai fait l’idiot,| pardon.",
 "ma_ghadich ntberhech lyoum. ||0,1 Je ne vais pas faire l’idiot| aujourd’hui."])

from comp import *
u=Unite('b2-79-parentalite',('b2-79',)); u.theme='famille'
N=u.nom
u.defs('''
l2aTfal ; الأطفال ; nom ; 2atfal ; - ; les enfants
2aTfal ; أطفال ; nom ; 2atfal ; - ; des enfants
berhouch ; برهوش ; nom ; berhouch ; - ; un gamin
lberhouch ; البرهوش ; nom ; berhouch ; - ; le gamin
brahech ; براهش ; nom ; berhouch ; - ; des gamins
fih_SSda3 ; فيه الصداع ; expression ; fih-sda3 ; - ; il est turbulent
fiha_SSda3 ; فيها الصداع ; expression ; fih-sda3 ; - ; elle est turbulente
fihoum_SSda3 ; فيهم الصداع ; expression ; fih-sda3 ; - ; ils sont turbulents
likouch ; ليكوش ; nom ; likouch ; - ; la couche, les couches
bibroun ; بيبرون ; nom ; bibroun ; - ; un biberon
lbibroun ; البيبرون ; nom ; bibroun ; - ; le biberon
nini_ya_moumou ; نيني يا مومو ; expression ; nini-ya-moumou ; - ; dors, bébé
kayherr ; كيهرّ ; verbe ; kayherr ; - ; il chatouille
katherr ; كتهرّ ; verbe ; kayherr ; - ; elle chatouille
kanherr ; كنهرّ ; verbe ; kayherr ; - ; je chatouille
bal ; بال ; verbe ; bal ; - ; il a fait pipi
mrebbe3 ; مربّع ; adjectif ; mrebbe3 ; - ; carré
mrebb3a ; مربّعة ; adjectif ; mrebbe3 ; - ; carrée, carrés pour des choses
mrebb3in ; مربّعين ; adjectif ; mrebbe3 ; - ; carrés
lmrebb3a ; المربّعة ; adjectif ; mrebbe3 ; - ; carrée, avec l’article
rrousoum_lmouta7arrika ; الرسوم المتحرّكة ; expression ; rousoum-mouta7arrika ; - ; les dessins animés
mesmou7 ; مسموح ; adjectif ; mesmou7 ; - ; permis
ma_mesmou7ch ; ما مسموحش ; adjectif ; mesmou7 ; - ; ce n’est pas permis
fa5our ; فخور ; adjectif ; fa5our ; - ; fier
fa5oura ; فخورة ; adjectif ; fa5our ; - ; fière
fa5ourin ; فخورين ; adjectif ; fa5our ; - ; fiers
lmou3amala ; المعاملة ; nom ; mou3amala ; - ; la façon de traiter les gens
m3a_b3Diyatna ; مع بعضياتنا ; expression ; m3a-b3diyatna ; - ; ensemble, avec « nous »
m3a_b3Diyathoum ; مع بعضياتهم ; expression ; m3a-b3diyatna ; - ; ensemble, avec « ils »
3la_ra7tek ; على راحتك ; expression ; 3la-ra7tek ; - ; à ton aise, tranquille
3la_ra7tou ; على راحتو ; expression ; 3la-ra7tek ; - ; à son aise, tranquille
la7Da ; لحظة ; nom ; la7da ; - ; un moment, un instant
kafi ; كافي ; adjectif ; b1-45-kafi ; - ; suffisant
lmas2ala ; المسألة ; nom ; mas2ala ; - ; la question, l’affaire
mas2ala ; مسألة ; nom ; mas2ala ; - ; une question, une affaire
5ouSouSan ; خصوصا ; adverbe ; b1-58-5ousousan ; - ; surtout
ttajriba ; التجربة ; nom ; tajriba ; - ; l’expérience
tajriba ; تجربة ; nom ; tajriba ; - ; une expérience
dfel ; دفل ; verbe ; dfel ; - ; crache
wa3edni ; واعدني ; verbe ; wa3ed ; wa3ed.واعد.r+ni.ني.o ; il m’a promis
lmeska ; المسكة ; nom ; meska ; - ; le chewing-gum
meska ; مسكة ; nom ; meska ; - ; du chewing-gum
ma_kountich ; ما كنتيش ; verbe ; a1-02-kan ; - ; tu n’es pas (avec ila)
kay39lou ; كيعقلو ; verbe ; - ; - ; ils se souviennent
kattSerref ; كتتصرّف ; verbe ; tserref ; - ; elle se comporte
l3a9el ; العقل ; nom ; - ; - ; la sagesse, le calme
walidihoum ; واليديهم ; nom ; b1-49-walidin ; walidi.واليدي.r+houm.هم.o ; leurs parents
ye7tajou ; يحتاجو ; verbe ; a2-33-kan7taj ; - ; avoir besoin de, avec « ils »
kay7tajou ; كيحتاجو ; verbe ; a2-33-kan7taj ; - ; ils ont besoin de
herres ; هرّس ; verbe ; - ; - ; il a cassé
kayherrou ; كيهرّو ; verbe ; kayherr ; kayherr.كيهرّ.r+ou.و.o ; il le chatouille
lsse9 ; لصّق ; verbe ; - ; - ; il a collé
yn3esou ; ينعسو ; verbe ; - ; - ; dormir, avec « ils »
nsem3ou ; نسمعو ; verbe ; a2-21-sme3t ; - ; entendre, avec « nous »
l5ouDra ; الخضرة ; nom ; - ; - ; les légumes
tlebsou ; تلبسو ; verbe ; - ; - ; vous habiller
tghesslou ; تغسلو ; verbe ; - ; - ; laver, avec « vous »
tghessel ; تغسل ; verbe ; - ; - ; laver, avec « tu »
snankoum ; سنانكم ; nom ; - ; snan.سنان.r+koum.كم.o ; vos dents
tkber ; تكبر ; verbe ; - ; - ; grandir, avec « tu »
katkemmel ; كتكمّل ; verbe ; - ; - ; tu finis
rousoum_mouta7arrika ; رسوم متحرّكة ; expression ; rousoum-mouta7arrika ; - ; des dessins animés
katwa3edni ; كتواعدني ; verbe ; wa3ed ; katwa3ed.كتواعد.r+ni.ني.o ; tu me promets
t3a9bou ; تعاقبو ; verbe ; b1-53-kan3a9eb ; t3a9b.تعاقب.r+ou.و.o ; le punir
kanchoufou ; كنشوفو ; verbe ; a1-02-chaf ; - ; nous regardons
nnou9aT ; النقط ; nom ; - ; - ; les notes
7tta ; حتى ; connecteur ; - ; - ; jusqu’à ce que
kanfeTrou ; كنفطرو ; verbe ; - ; - ; nous prenons le petit déjeuner
dertou ; درتو ; verbe ; - ; der.در.r+t.ت.s+ou.و.o ; je l’ai mis
wa3dou ; واعدو ; verbe ; wa3ed ; wa3d.واعد.r+ou.و.o ; promets-lui
Sber ; صبر ; verbe ; - ; - ; patiente
le3b ; لعب ; nom ; a1-15-l3eb ; - ; un jeu
l3e9l ; العقل ; nom ; - ; - ; la sagesse, le calme
choufi ; شوفي ; verbe ; a1-02-chaf ; - ; regarde, à une femme
yl3bou ; يلعبو ; verbe ; a1-15-l3eb ; - ; jouer, avec « ils »
taklou ; تاكلو ; verbe ; - ; - ; manger, avec « vous »
y5el3ou ; يخلعو ; verbe ; - ; - ; effrayer, avec « ils »
lfra5 ; الفراخ ; nom ; - ; - ; les petits (d’un oiseau)
lmousta9bel ; المستقبل ; nom ; - ; - ; l’avenir
y7tajou ; يحتاجو ; verbe ; a2-33-kan7taj ; - ; avoir besoin de, avec « ils »
yketbou ; يكتبو ; verbe ; - ; - ; écrire, avec « ils »
stilouwat ; ستيلوات ; nom ; - ; - ; des stylos
blaSthoum ; بلاصتهم ; nom ; - ; blaSt.بلاصت.r+houm.هم.o ; leur place
smiyyat ; سميات ; nom ; - ; - ; des noms
l3youn ; العيون ; nom ; - ; - ; les yeux
rasek ; راسك ; nom ; - ; ras.راس.r+ek.ك.o ; toi-même
9edd ; قدّ ; adjectif ; - ; - ; grand comme
3alam ; عالم ; nom ; - ; - ; un monde
lmanga ; المانڭا ; nom ; - ; - ; les mangas
ma_kat7chemch ; ما كتحشمش ; verbe ; - ; - ; tu n’as pas honte
skranin ; سكرانين ; adjectif ; - ; - ; ivres
ghan5ellik ; غنخلّيك ; verbe ; - ; ghan5elli.غنخلّي.r+k.ك.o ; je te laisserai
menkoum ; منكم ; preposition ; - ; men.من.r+koum.كم.o ; d’entre vous
yna9ech ; يناقش ; verbe ; - ; - ; discuter, avec « il »
ka ; ك ; preposition ; - ; - ; comme, en tant que (soutenu)
derri ; درّي ; nom ; - ; - ; un enfant, un garçon
ma_zwinch ; ما زوينش ; adjectif ; - ; - ; ce n’est pas beau
lingliz ; لنڭليز ; nom ; - ; - ; l’Angleterre
walidin ; والدين ; nom ; b1-49-walidin ; - ; des parents
ma_5aSSch ; ما خصّش ; verbe ; - ; - ; il ne faut pas
moufeDDalin ; مفضّلين ; adjectif ; - ; - ; préférés
ma_kayn_bas ; ما كاين باس ; expression ; - ; - ; ce n’est pas grave
n9add ; نقادّ ; verbe ; - ; - ; préparer, avec « je »
ghanchoufou ; غنشوفو ; verbe ; a1-02-chaf ; - ; nous allons regarder
kandewwzou ; كندوّزو ; verbe ; - ; - ; nous passons (du temps)
kaywerriwni ; كيورّيوني ; verbe ; - ; kaywerriw.كيورّيو.s+ni.ني.o ; ils me montrent
ncha3lou ; نشعلو ; verbe ; - ; - ; l’allumer, avec « je »
nketb ; نكتب ; verbe ; - ; - ; écrire, avec « je »
kantsa2el ; كنتساءل ; verbe ; - ; - ; je me demande
kaya5dou ; كياخدو ; verbe ; - ; - ; ils prennent
ttedrib ; التدريب ; nom ; - ; - ; l’entraînement, la formation
n5ebTou ; نخبطو ; verbe ; - ; - ; frapper, avec « nous »
rejlina ; رجلينا ; nom ; - ; rejli.رجلي.s+na.نا.o ; nos pieds
ma_metwe99e3ach ; ما متوقّعاش ; adjectif ; - ; - ; inattendue
fhemni ; فهمني ; verbe ; a2-29-fhem ; fhem.فهم.r+ni.ني.o ; il m’a compris
lina ; لينا ; nom ; - ; - ; Lina
hind ; هند ; nom ; - ; - ; Hind
lpark ; لپارك ; nom ; - ; - ; le parc
lbebe ; البيبي ; nom ; - ; - ; le bébé
bebe ; بيبي ; nom ; - ; - ; un bébé
3merha ; عمرها ; nom ; - ; 3mer.عمر.r+ha.ها.o ; son âge, à elle
3mrou ; عمرو ; nom ; - ; - ; son âge, à lui
kat7ma9 ; كتحماق ; verbe ; b2-70-kan7ma9-3la ; - ; elle est folle de, avec 3la
kay7ma9 ; كيحماق ; verbe ; b2-70-kan7ma9-3la ; - ; il est fou de, avec 3la
nkemmlou ; نكمّلو ; verbe ; - ; - ; finir, avec « nous »
kayD7ek ; كيضحك ; verbe ; b1-51-d7ek ; - ; il rit
kaybki ; كيبكي ; verbe ; b1-37-kanbki ; - ; il pleure
3emmer ; عمّر ; verbe ; - ; - ; il a rempli
ghenna ; غنّى ; verbe ; - ; - ; il a chanté
ykber ; يكبر ; verbe ; - ; - ; grandir, avec « il »
kaytsennah ; كيتسنّاه ; verbe ; - ; kaytsenna.كيتسنّا.r+h.ه.o ; il l’attend
ghadi_twe77ech ; غادي توحّش ; verbe ; - ; - ; tu regretteras
lle3b ; اللعب ; nom ; a1-15-l3eb ; - ; le jeu
nl3bou ; نلعبو ; verbe ; a1-15-l3eb ; - ; jouer, avec « nous »
chedda ; شادّة ; adjectif ; - ; - ; qui tient, au féminin
''')
def reflechi(pres):
    ME={'1s':"me",'2sm':"te",'2sf':"te",'3sm':"se",'3sf':"se",'1p':"nous",'2p':"vous",'3p':"se"}; SU={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    ET={'1s':"me suis",'2sm':"t’es",'2sf':"t’es",'3sm':"s’est",'3sf':"s’est",'1p':"nous sommes",'2p':"vous êtes",'3p':"se sont"}; FIN={'2sf':'e','3sf':'e','1p':'s','2p':'s','3p':'s'}
    VA={'1s':'vais','2sm':'vas','2sf':'vas','3sm':'va','3sf':'va','1p':'allons','2p':'allez','3p':'vont'}; base=conj(pres,'','')
    def g(t,p,pol):
        n=pol=='negatif'; part='comporté'+FIN.get(p,''); s=SU[p]
        if t=='passe':
            e=ET[p]
            if not n: return f"{s} {e} {part}"
            return f"{s} ne {e} pas {part}"
        if t=='present': return (f"{s} ne {ME[p]} {pres[0].split()[1] if p in('1s','3sm','3sf') else base('present',p,'affirmatif').split()[-1]} pas") if n else base('present',p,'affirmatif')
        if t=='futur': return f"{s} ne {VA[p]} pas {ME[p]} comporter" if n else f"{s} {VA[p]} {ME[p]} comporter"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{ME[p]} comporter, avec « {s} »"
        return f"{'ne pas ' if n else ''}{ME[p]} comporter, ordre, avec « {s} »"
    return g
u.verbe('wa3ed','wa3ed','واعد',['promettre (à quelqu’un, sans préposition)'],('b1-47-medias',0,0),([('charek','wa3ed'),('chark','wa3d')],[('شارك','واعد')]),conj(['promets','promets','promet','promettons','promettez','promettent'],'promis','promettre'),'regulier',None,'La source donne kanwa3dek et katwa3ed ; les autres formes suivent le modèle de charek.',[
 "wa3edt wladi b lb7er. || J’ai promis| à mes enfants|2 -|3 la mer.".replace("|2 -|3 la mer","|2,3 la mer"),
 "ma_twa3edch{ne_promets_pas}, ila ma_kountich met2ekked. || Ne promets pas,| si| tu n’es pas| sûr.",
 "karim wa3ed bentou b lle3b. || Karim| a promis| à sa fille|3,4 de jouer.",
 "wach katwa3ed? || Est-ce que| tu promets ?",
 "3emmi wa3edni b kadou. || Mon oncle| m’a promis|2,3 un cadeau.",
 "ma_ghadich nwa3ed 7tta_wa7ed. ||0,1 Je ne vais rien promettre| à personne.",
 "wa3edna l2oustada: ma_kayn SSda3. || Nous avons promis| à la maîtresse :| pas de| bruit.",
 "lwalidin kaywa3dou, w ddrari kay39lou. || Les parents| promettent,| et| les enfants| se souviennent."])
u.verbe('tserref','tSerref','تصرّف',['se comporter, agir'],('a2-26-projets',0,0),([('t3ellem','tSerref'),('t3ellm','tSerrf')],[('تعلّم','تصرّف')]),reflechi(['me comporte','te comportes','se comporte','nous comportons','vous comportez','se comportent']),'regulier','sentences.csv:3790','La source donne tSerref ; les autres formes suivent le modèle de t3ellem.',[
 "weldi tSerref mezyan 3end jeddou. || Mon fils| s’est bien|2 comporté|3 chez|4 son grand-père.".replace("|| Mon fils| s’est bien|2 comporté","|| Mon fils|1 s’est|2 bien|1 comporté"),
 "kifach kattSerref lina f lmdrasa? || Comment|2 Lina|1 se comporte-t-elle|3 à|4 l’école ?",
 "tSerref{comporte-toi} b l3e9l a weldi! || Comporte-toi|1,2 sagement,|3,4 mon fils !",
 "ddrari kaytSerrfou b7al walidihoum. || Les enfants| se comportent| comme| leurs parents.",
 "ma_3reftch kifach ntSerref m3ah. || Je ne sais pas| comment| me comporter| avec lui.",
 "f ddar kaytSerref mezyan, berra la. || À| la maison,| il se comporte| bien,| dehors| non.",
 "tSerrefna mezyan m3a ljiran. ||0 Nous nous sommes|1 bien|0 comportés|2 avec|3 les voisins.",
 "5aSSna ntSerrfou b l3e9l. || Il nous faut| agir| avec| calme."])

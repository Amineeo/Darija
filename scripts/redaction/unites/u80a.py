from comp import *
u=Unite('b2-80-urbanisme',('b2-80',)); u.theme='ville'
N=u.nom
u.defs('''
lbni ; البني ; nom ; bni ; - ; la construction, le bâti
lmatiryal ; الماتريال ; nom ; matiryal ; - ; les matériaux
matiryal ; ماتريال ; nom ; matiryal ; - ; des matériaux
l7ay ; الحيّ ; nom ; 7ay ; - ; le quartier
7ay ; حيّ ; nom ; 7ay ; - ; un quartier
l2a7ya2 ; الأحياء ; nom ; 7ay ; - ; les quartiers
l7adi9a ; الحديقة ; nom ; 7adi9a ; - ; le jardin public
7adi9a ; حديقة ; nom ; 7adi9a ; - ; un jardin public
lpark ; الپارك ; nom ; park ; - ; le parc
park ; پارك ; nom ; park ; - ; un parc
lmountazah ; المنتزه ; nom ; montazah ; - ; le parc de promenade
lma3alim ; المعالم ; nom ; ma3alim ; - ; les monuments, les repères
ma3alim ; معالم ; nom ; ma3alim ; - ; des monuments, des repères
lhandasa_lmi3mariya ; الهندسة المعمارية ; expression ; handasa-mi3mariya ; - ; l’architecture
chchanTi ; الشانطي ; nom ; chanti ; - ; la chaussée ; le chantier
chanTi ; شانطي ; nom ; chanti ; - ; un chantier ; une chaussée
lfaDa2_lmeftou7 ; الفضاء المفتوح ; expression ; fada2-meftou7 ; - ; l’espace ouvert
faDa2_meftou7 ; فضاء مفتوح ; expression ; fada2-meftou7 ; - ; un espace ouvert
lfilaj ; الفيلاج ; nom ; filaj ; - ; le village
filaj ; فيلاج ; nom ; filaj ; - ; un village
mDewwi ; مضوّي ; adjectif ; mdewwi ; - ; éclairé
mDewwya ; مضوّية ; adjectif ; mdewwi ; - ; éclairée
mat7af ; متحف ; nom ; mat7af ; - ; un musée
lmat7af ; المتحف ; nom ; mat7af ; - ; le musée
nnawa7i ; النواحي ; nom ; nawa7i ; - ; les environs
lbaladi ; البلدي ; adjectif ; baladi ; - ; municipal
sTasyoun ; سطاسيون ; nom ; stasyoun ; - ; la gare, la station
zze7am ; الزحام ; nom ; ze7am ; - ; la foule, les embouteillages
5erba ; خربة ; nom ; 5erba ; - ; une ruine
l5erba ; الخربة ; nom ; 5erba ; - ; la ruine
5rab ; خرب ; nom ; 5erba ; - ; des ruines
traks ; تراكس ; nom ; trax ; - ; une pelleteuse
ttraks ; التراكس ; nom ; trax ; - ; la pelleteuse
ta25ir ; تأخير ; nom ; ta25ir ; - ; un retard
tta25ir ; التأخير ; nom ; ta25ir ; - ; le retard
ta25irat ; تأخيرات ; nom ; ta25ir ; - ; des retards
lhaDaba ; الهضبة ; nom ; hadaba ; - ; la colline, le plateau
haDaba ; هضبة ; nom ; hadaba ; - ; une colline, un plateau
ba_l7sen ; با لحسن ; nom ; - ; - ; ba Lahcen
hna_fin ; هنا فين ; adverbe ; - ; - ; c’est ici que
l_daraja_anna ; لدرجة أنّ ; connecteur ; - ; - ; au point que
bnaw ; بناو ; verbe ; bna ; - ; ils ont construit
hedmou ; هدمو ; verbe ; hdem ; - ; ils ont démoli
ne5la ; نخلة ; nom ; - ; - ; un palmier
nne5la ; النخلة ; nom ; - ; - ; le palmier
9eTT3ouha ; قطّعوها ; verbe ; - ; 9eTT3ou.قطّعو.s+ha.ها.o ; ils l’ont coupée
kantlef ; كنتلف ; verbe ; - ; - ; je me perds
7oumti ; حومتي ; nom ; a1-07-7ouma ; 7oumt.حومت.r+i.ي.o ; mon quartier
3ali ; عالي ; adjectif ; - ; - ; haut
3alya ; عالية ; adjectif ; - ; - ; haute
katbeddel ; كتبدّل ; verbe ; b1-37-tbeddel ; - ; tu changes
tbeddlat ; تبدّلات ; verbe ; b1-37-tbeddel ; - ; elle a changé
tteSwira ; التصويرة ; nom ; - ; - ; la photo
TTerbouch ; الطربوش ; nom ; b1-49-terbouch ; - ; le tarbouche
nSewwrouk ; نصوّروك ; verbe ; - ; nSewwrou.نصوّرو.r+k.ك.o ; te photographier, avec « nous »
ybniw ; يبنيو ; verbe ; bna ; - ; construire, avec « ils »
ma_bnaw ; ما بناو ; verbe ; bna ; - ; ils n’ont pas construit
kanl3bou ; كنلعبو ; verbe ; a1-15-l3eb ; - ; nous jouions (avec kounna)
3aychin ; عايشين ; adjectif ; - ; - ; vivant, au pluriel
hedmouha ; هدموها ; verbe ; hdem ; hedmou.هدمو.s+ha.ها.o ; ils l’ont démolie
thedmouha ; تهدموها ; verbe ; hdem ; thedmou.تهدمو.s+ha.ها.o ; la démolir, avec « vous »
yhedmouh ; يهدموه ; verbe ; hdem ; yhedmou.يهدمو.r+h.ه.o ; le démolir, avec « ils »
7jra ; حجرة ; nom ; - ; - ; une pierre
nweSSlek ; نوصّلك ; verbe ; - ; nweSSl.نوصّل.r+ek.ك.o ; t’accompagner, avec « je »
ma_3refnich ; ما عرفنيش ; verbe ; - ; ma 3ref.ما عرف.s+ni.ني.o+ch.ش.n ; il ne m’a pas reconnu
ma_d5elch ; ما دخلش ; verbe ; - ; - ; il n’est pas entré
ma_weSel ; ما وصل ; verbe ; - ; - ; il n’est pas arrivé
sanae ; سناء ; nom ; - ; - ; Sanae
lmouhandisa ; المهندسة ; nom ; a2-28-mouhandis ; - ; l’ingénieure
ma_kayblaSi ; ما كيبلاصي ; verbe ; - ; - ; il ne se gare pas
f_blaStou ; ف بلاصتو ; preposition ; - ; - ; à sa place
7ram ; حرام ; nom ; - ; - ; ce qui est mal, interdit
ma_katfhem ; ما كتفهم ; verbe ; a2-29-fhem ; - ; tu ne comprends pas
3imara ; عمارة ; nom ; - ; - ; un immeuble
yttSle7 ; يتّصلح ; verbe ; - ; - ; être réparé
yl3bou ; يلعبو ; verbe ; a1-15-l3eb ; - ; jouer, avec « ils »
saknin ; ساكنين ; adjectif ; - ; - ; qui habitent, installés
ha ; ها ; adverbe ; - ; - ; voilà
katste3mlou ; كتستعملو ; verbe ; - ; - ; vous utilisez
lme5talfa ; المختلفة ; adjectif ; - ; - ; différents, au pluriel des choses
d5elti ; دخلتي ; verbe ; - ; - ; tu es entré
2a9reb ; أقرب ; adjectif ; - ; - ; le plus proche (soutenu)
ma_ykoun ; ما يكون ; verbe ; a1-02-kan ; - ; qu’il n’y ait pas
lbirka ; البركة ; nom ; - ; - ; l’étang
poul ; پول ; nom ; - ; - ; Paul
lfari9 ; الفريق ; nom ; - ; - ; l’équipe
y3ezzez ; يعزّز ; verbe ; - ; - ; renforcer, avec « il »
ttabadoul ; التبادل ; nom ; - ; - ; l’échange
3anida ; عنيدة ; adjectif ; - ; - ; têtue
Tle3na ; طلعنا ; verbe ; - ; - ; nous montons, nous sommes montés
chchoufa ; الشوفة ; nom ; - ; - ; la vue
littijah ; الاتّجاه ; nom ; - ; - ; la direction
ma_9eddinach ; ما قدّيناش ; verbe ; - ; - ; nous n’arrivons pas à
Tri9na ; طريقنا ; nom ; - ; Tri9.طريق.r+na.نا.o ; notre chemin
TTounoubil ; الطونوبيل ; nom ; - ; - ; la voiture
ddaraja ; الدرجة ; nom ; - ; - ; le degré, le point
lblassaj ; الپلاصاج ; nom ; - ; - ; le fait de se garer
7Tina ; حطّينا ; verbe ; - ; - ; nous mettons, nous avons mis
rrwayeD ; الروايض ; nom ; - ; - ; les roulettes
ndef3ek ; ندفعك ; verbe ; - ; ndef3.ندفع.r+ek.ك.o ; te pousser, avec « je »
fout ; فوت ; verbe ; - ; - ; dépasse, passe
ghzala ; غزالة ; adjectif ; - ; - ; magnifique (mot à mot : une gazelle)
Tri9 ; طريق ; nom ; - ; - ; une route
SSougan ; الصوڭان ; nom ; - ; - ; la conduite
kanchoufha ; كنشوفها ; verbe ; a1-02-chaf ; kanchouf.كنشوف.r+ha.ها.o ; je la vois
ma_nbehertch ; ما نبهرتش ; verbe ; - ; - ; je n’ai pas été impressionné
wella ; ولّا ; verbe ; a2-36-wella ; - ; est devenu
7tta ; حتى ; connecteur ; - ; - ; au point que
ghla ; غلا ; verbe ; - ; - ; il a augmenté
hani ; هاني ; adjectif ; - ; - ; calme
ja ; جا ; verbe ; - ; - ; il est venu
kemmel ; كمّل ; verbe ; - ; - ; il a fini
hadi ; هادي ; adverbe ; - ; - ; il y a, cela fait
9rib ; قريب ; adjectif ; - ; - ; près, proche
9riba ; قريبة ; adjectif ; - ; - ; près, proche, au féminin
katban ; كتبان ; verbe ; - ; - ; on la voit
l7emmam ; الحمّام ; nom ; - ; - ; le hammam
ssa3a ; الساعة ; nom ; - ; - ; la montre, l’horloge
ma_sken ; ما سكن ; verbe ; - ; - ; il n’a pas habité
bghaw ; بغاو ; verbe ; - ; - ; ils ont voulu
kat9ra ; كتقرا ; verbe ; - ; - ; elle étudie
ma_3reftch ; ما عرفتش ; verbe ; - ; - ; je n’ai pas reconnu
rje3t ; رجعت ; verbe ; - ; - ; je suis redevenu
mchaw ; مشاو ; verbe ; - ; - ; ils sont partis
9derti ; قدرتي ; verbe ; - ; - ; tu peux (avec ila)
nnhar ; النهار ; nom ; - ; - ; le jour
l5ir ; الخير ; nom ; - ; - ; le bien
9belna ; قبلنا ; preposition ; - ; 9bel.قبل.r+na.نا.o ; avant nous
hedmti ; هدمتي ; verbe ; hdem ; - ; tu as démoli
l7jer ; الحجر ; nom ; - ; - ; la pierre
ssima ; السيما ; nom ; - ; - ; le ciment
9Te3 ; قطع ; verbe ; - ; - ; traverse
chchari3 ; الشارع ; nom ; - ; - ; l’avenue
lmejles ; المجلس ; nom ; - ; - ; le conseil
yzre3 ; يزرع ; verbe ; - ; - ; planter, avec « il »
kayfiyye9na ; كيفيّقنا ; verbe ; - ; kayfiyye9.كيفيّق.r+na.نا.o ; il nous réveille
''')
u.verbe('bna','bna','بنا',['construire, bâtir'],('b1-51-humour',0,0),([('bk','bn')],[('بك','بن')]),conj(['construis','construis','construit','construisons','construisez','construisent'],'construit','construire'),'defectueux','sentences.csv:3212','La source donne nbniw ; les autres formes suivent le modèle de bka.',[
 "jeddi bna had ddar b yeddih. || Mon grand-père| a construit| cette| maison| de| ses mains.",
 "chnou kaybniw 7da lmdrasa? || Qu’est-ce qu’| ils construisent| à côté de| l’école ?".replace("| l’on construit","| ils construisent"),
 "ghadi ybniw parking. ||0,1 Ils vont construire| un parking.",
 "bnina hna, 7it lblaSa zwina. || Nous avons construit| ici,| parce que| l’endroit| est beau.",
 "ma_bnaw walou f had l7ay. || Ils n’ont| rien| construit| dans| ce| quartier.".replace("|| Ils n’ont| rien| construit| dans| ce| quartier","||0 Ils n’ont|1 rien|0 construit|2 dans|3 ce|4 quartier"),
 "bghit nbni chi 7aja Sghira. || Je veux| construire|2,3 quelque chose|4 de petit.",
 "nti lli bniti had l7iT? ||0,1 C’est toi qui| as construit| ce| mur ?",
 "bni b l7jer, machi b ssima! || Construis| en| pierre,| pas| en| ciment !"])
u.verbe('hdem','hdem','هدم',['démolir'],('a1-12-journee',1,0),([('5dem','hdem'),('5edm','hedm'),('5dm','hdm')],[('خدم','هدم')]),conj(['démolis','démolis','démolit','démolissons','démolissez','démolissent'],'démoli','démolir'),'regulier',None,'Formes d’après le modèle de 5dem. On entend aussi riyyeb.',[
 "hedmou ssinima l9dima. || Ils ont démoli|2 l’ancien|1 cinéma.",
 "ttraks hdem l7iT f d9i9a. || La pelleteuse| a démoli| le mur| en| une minute.",
 "ma_thedmouch had l9eSba! || Ne démolissez pas| cette| casbah !",
 "ghadi yhedmou l5erba nhar ttnin. ||0,1 Ils vont démolir| la ruine|3,4 lundi.",
 "3lach katehdem ddar? mazal mezyana! || Pourquoi| démolis-tu| la maison ?| Elle est encore| bien !".replace("katehdem","kathdem"),
 "hdemna l7iT, w d5lat chchemch. || Nous avons démoli| le mur,| et|4 le soleil|3 est entré.",
 "baba ma_bghach yhdem dar jeddi. || Mon père| ne veut pas| démolir| la maison| de mon grand-père.",
 "sahel thdem, S3ib tbni. || Il est facile| de démolir,| difficile| de construire."])

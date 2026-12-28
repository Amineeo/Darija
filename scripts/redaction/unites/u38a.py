from comp import *
u=Unite('b1-38-recit',('b1-38',)); u.theme='recits'
N=u.nom
N('sirr','سرّ','sirr','secret','le secret')
N('kdoub','كدوب','kdoub','mensonges','les mensonges, le mensonge')
N('7elma','حلمة','7elma','rêve','le rêve')
N('nihaya','نهاية','nihaya','fin','la fin')
N('jenn','جنّ','jenn','djinn','le djinn')
N('chiTan','شيطان','chitan','diable, petit malin','le diable')
N('jar','جار','a1-07-jar','voisin','le voisin')
u.defs('''
wa7ed_nnhar ; واحد النهار ; expression ; wa7ed-nnhar ; - ; un jour
dik_ssa3a ; ديك الساعة ; expression ; dik-ssa3a ; - ; à ce moment-là
kayde99 ; كيدقّ ; verbe ; kayde99 ; kay.كي.p+de99.دقّ.r ; il frappe
de99 ; دقّ ; verbe ; kayde99 ; - ; il a frappé
de99at ; دقّات ; verbe ; kayde99 ; de99.دقّ.r+at.ات.s ; elle a frappé
katde99 ; كتدقّ ; verbe ; kayde99 ; kat.كت.p+de99.دقّ.r ; elle frappe
kayde99ou ; كيدقّو ; verbe ; kayde99 ; kay.كي.p+de99.دقّ.r+ou.و.s ; ils frappent
me5lou3 ; مخلوع ; adjectif ; me5lou3 ; - ; effrayé
me5lou3a ; مخلوعة ; adjectif ; me5lou3 ; me5lou3.مخلوع.r+a.ة.s ; effrayée
me5lou3in ; مخلوعين ; adjectif ; me5lou3 ; me5lou3.مخلوع.r+in.ين.s ; effrayés
kanghewwet ; كنغوّت ; verbe ; kanghewwet ; kan.كن.p+ghewwet.غوّت.r ; je crie
katghewwet ; كتغوّت ; verbe ; kanghewwet ; kat.كت.p+ghewwet.غوّت.r ; elle crie
kayghewwet ; كيغوّت ; verbe ; kanghewwet ; kay.كي.p+ghewwet.غوّت.r ; il crie
kanghewwtou ; كنغوّتو ; verbe ; kanghewwet ; kan.كن.p+ghewwt.غوّت.r+ou.و.s ; nous crions
ghewwet ; غوّت ; verbe ; kanghewwet ; - ; il a crié
ghewwett ; غوّتت ; verbe ; kanghewwet ; ghewwet.غوّت.r+t.ت.s ; j’ai crié
ghewwtat ; غوّتات ; verbe ; kanghewwet ; ghewwt.غوّت.r+at.ات.s ; elle a crié
mti99en ; متيقّن ; adjectif ; mti99en ; - ; sûr, certain
mti99na ; متيقّنة ; adjectif ; mti99en ; - ; sûre, certaine
ma_mti99ench ; ما متيقّنش ; adjectif ; mti99en ; - ; pas sûr
nefs_lwe9t ; نفس الوقت ; expression ; nefs-lwe9t ; - ; le même moment
nefs ; نفس ; adjectif ; - ; - ; le même, la même
l9it_rasi ; لقيت راسي ; expression ; l9it-rasi ; - ; je me suis retrouvé
l9iti_rasek ; لقيتي راسك ; expression ; l9it-rasi ; - ; tu t’es retrouvé
l9a_rasou ; لقا راسو ; expression ; l9it-rasi ; - ; il s’est retrouvé
l9ina_rasna ; لقينا راسنا ; expression ; l9it-rasi ; - ; nous nous sommes retrouvés
sket ; سكت ; verbe ; sket ; - ; il s’est tu
skett ; سكتت ; verbe ; sket ; sket.سكت.r+t.ت.s ; je me suis tu
sektou ; سكتو ; verbe ; sket ; sekt.سكت.r+ou.و.s ; ils se sont tus
hreb ; هرب ; verbe ; hreb ; - ; il s’est enfui
hrebt ; هربت ; verbe ; hreb ; hreb.هرب.r+t.ت.s ; je me suis enfui
herbat ; هربات ; verbe ; hreb ; herb.هرب.r+at.ات.s ; elle s’est enfuie
hrebna ; هربنا ; verbe ; hreb ; hreb.هرب.r+na.نا.s ; nous nous sommes enfuis
mcha_DDou ; مشا الضو ; expression ; mcha-dou ; - ; le courant a été coupé
ja_DDou ; جا الضو ; expression ; mcha-dou ; - ; le courant est revenu
rje3_DDou ; رجع الضو ; expression ; mcha-dou ; - ; le courant est revenu
ghber ; غبر ; verbe ; ghber ; - ; il a disparu
ghberti ; غبرتي ; verbe ; ghber ; ghber.غبر.r+ti.تي.s ; tu as disparu
ghebrat ; غبرات ; verbe ; ghber ; ghebr.غبر.r+at.ات.s ; elle a disparu
5ebba ; خبّا ; verbe ; 5ebba ; - ; il a caché
5ebbit ; خبّيت ; verbe ; 5ebba ; 5ebbi.خبّي.r+t.ت.s ; j’ai caché
5ebbiti ; خبّيتي ; verbe ; 5ebba ; 5ebbi.خبّي.r+ti.تي.s ; tu as caché
5ebbina ; خبّينا ; verbe ; 5ebba ; 5ebbi.خبّي.r+na.نا.s ; nous avons caché
kay5ebbi ; كيخبّي ; verbe ; 5ebba ; kay.كي.p+5ebbi.خبّي.r ; il cache
kanti9 ; كنتيق ; verbe ; kanti9 ; kan.كن.p+ti9.تيق.r ; je fais confiance, je crois
katti9 ; كتّيق ; verbe ; kanti9 ; kat.كت.p+ti9.تيق.r ; tu fais confiance, tu crois
ti9ti ; تيقتي ; verbe ; kanti9 ; ti9.تيق.r+ti.تي.s ; tu as cru
ma_ti9tch ; ما تيقتش ; verbe ; kanti9 ; - ; je n’ai pas cru
ma_ti9tich ; ما تيقتيش ; verbe ; kanti9 ; - ; tu n’as pas cru
ma_kanti9ch ; ما كنتيقش ; verbe ; kanti9 ; - ; je ne crois pas
ti9 ; تيق ; verbe ; kanti9 ; - ; crois, fais confiance
kankdeb ; كنكدب ; verbe ; kankdeb ; kan.كن.p+kdeb.كدب.r ; je mens
katkdeb ; كتكدب ; verbe ; kankdeb ; kat.كت.p+kdeb.كدب.r ; tu mens
kaykdeb ; كيكدب ; verbe ; kankdeb ; kay.كي.p+kdeb.كدب.r ; il ment
kdebti ; كدبتي ; verbe ; kankdeb ; kdeb.كدب.r+ti.تي.s ; tu as menti
ma_kankdebch ; ما كنكدبش ; verbe ; kankdeb ; - ; je ne mens pas
s5ef ; سخف ; verbe ; s5ef ; - ; il s’est évanoui
s5eft ; سخفت ; verbe ; s5ef ; s5ef.سخف.r+t.ت.s ; je me suis évanoui
se5fat ; سخفات ; verbe ; s5ef ; se5f.سخف.r+at.ات.s ; elle s’est évanouie
kanet ; كانت ; verbe ; a1-02-kan ; - ; elle était
kima ; كيما ; connecteur ; kima ; - ; comme
7tta_wa7ed ; حتى واحد ; pronom ; 7tta-wa7ed ; - ; personne
ma_cheft ; ما شفت ; verbe ; a1-02-chaf ; - ; je n’ai pas vu
ma_jaweb ; ما جاوب ; verbe ; a1-14-jaweb ; - ; il n’a pas répondu
ma_kan ; ما كان ; verbe ; a1-02-kan ; - ; il n’y avait pas
lpikala ; البيكالة ; nom ; a1-15-pikala ; l.ال.a+pikala.بيكالة.r ; le vélo
kanhDer ; كنهضر ; verbe ; - ; - ; je parle
kliti ; كليتي ; verbe ; a1-04-kla ; kli.كلي.r+ti.تي.s ; tu as mangé
da5el ; داخل ; preposition ; - ; - ; dans, à l’intérieur de
dda ; دّا ; verbe ; - ; - ; il a emporté
dditi ; دّيتي ; verbe ; - ; - ; tu as emporté
redd_lih ; ردّ ليه ; verbe ; - ; - ; il lui a rendu
redd ; ردّ ; verbe ; - ; - ; il a rendu
reddha ; ردّها ; verbe ; - ; - ; il l’a rendue
kitwled ; كتولد ; verbe ; wled ; - ; elle accouche
j7a ; جحا ; autre ; - ; - ; Jha
kaylbes ; كيلبس ; verbe ; - ; - ; il s’habille
jari ; جاري ; nom ; a1-07-jar ; jar.جار.r+i.ي.o ; mon voisin
jarou ; جارو ; nom ; a1-07-jar ; jar.جار.r+ou.و.o ; son voisin
jarti ; جارتي ; nom ; a1-07-jar ; - ; ma voisine
fre7 ; فرح ; verbe ; - ; - ; il s’est réjoui
ma_chafnich ; ما شافنيش ; verbe ; a1-02-chaf ; - ; il ne m’a pas vu
fa9 ; فاق ; verbe ; a1-12-fa9 ; - ; il s’est réveillé
ma_goulti ; ما ڭلتي ; verbe ; gal ; - ; tu n’as pas dit
kant3echchaw ; كنتعشّاو ; verbe ; - ; - ; nous dînons
kayDour ; كيدور ; verbe ; - ; kay.كي.p+Dour.دور.r ; il tourne
sme3na ; سمعنا ; verbe ; a2-21-sme3t ; sme3.سمع.r+na.نا.s ; nous avons entendu
kayghewwtou ; كيغوّتو ; verbe ; kanghewwet ; kay.كي.p+ghewwt.غوّت.r+ou.و.s ; ils crient
sme3tek ; سمعتك ; verbe ; a2-21-sme3t ; sme3t.سمعت.r+ek.ك.o ; je t’ai entendu
katD7ek ; كتضحك ; verbe ; a2-18-d7ekt ; kat.كت.p+D7ek.ضحك.r ; elle rit
kaykdbou ; كيكدبو ; verbe ; kankdeb ; kay.كي.p+kdb.كدب.r+ou.و.s ; ils mentent
kanhDrou ; كنهضرو ; verbe ; - ; - ; nous parlons
jjnoun ; الجنون ; nom ; jenn ; j.ال.a+jnoun.جنون.r ; les djinns
tti9ou ; تّيقو ; verbe ; kanti9 ; - ; croire, avec « vous »
tti9 ; تّيق ; verbe ; kanti9 ; - ; croire, avec « tu »
7elliti ; حلّيتي ; verbe ; a1-07-7ell ; 7elli.حلّي.r+ti.تي.s ; tu as ouvert
chchem3a ; الشمعة ; nom ; a2-32-chem3a ; ch.ال.a+chem3a.شمعة.r ; la bougie
ghewwetti ; غوّتتي ; verbe ; kanghewwet ; ghewwet.غوّت.r+ti.تي.s ; tu as crié
cheftih ; شفتيه ; verbe ; a1-02-chaf ; chefti.شفتي.r+h.ه.o ; tu l’as vu
me5ebbi ; مخبّي ; adjectif ; 5ebba ; - ; caché
wa9fa ; واقفة ; adjectif ; - ; - ; debout
TTabla ; الطبلة ; nom ; a1-07-tabla ; - ; la table
kanD7kou ; كنضحكو ; verbe ; a2-18-d7ekt ; kan.كن.p+D7k.ضحك.r+ou.و.s ; nous rions
kanD7ek ; كنضحك ; verbe ; a2-18-d7ekt ; kan.كن.p+D7ek.ضحك.r ; je ris
ddaha ; دّاها ; verbe ; - ; - ; il l’a emportée
ma_ta9ch ; ما تاقش ; verbe ; kanti9 ; - ; il n’a pas cru
D7ek ; ضحك ; verbe ; a2-18-d7ekt ; - ; il a ri
nchrebou ; نشربو ; verbe ; a1-03-chreb ; - ; boire, avec « nous »
bkit ; بكيت ; verbe ; b1-37-kanbki ; - ; j’ai pleuré
ghadi_yakoul ; غادي ياكل ; verbe ; a1-04-kla ; - ; il va manger
ngoulha ; نڭولها ; verbe ; gal ; - ; le dire, avec « je »
ma_m9elle9ch ; ما مقلّقش ; adjectif ; a2-21-m9elle9 ; - ; pas fâché
kan9Sed ; كنقصد ; verbe ; kan9sed ; kan.كن.p+9Sed.قصد.r ; je veux dire
kat9Sed ; كتقصد ; verbe ; kan9sed ; kat.كت.p+9Sed.قصد.r ; tu veux dire
ma_kan9Sedch ; ما كنقصدش ; verbe ; kan9sed ; - ; je ne veux pas dire
goultha ; ڭلتها ; verbe ; gal ; goult.ڭلت.r+ha.ها.o ; je l’ai dit
ma_t9elle9ch ; ما تقلّقش ; verbe ; - ; - ; ne te fâche pas
bDDe7k ; بالضحك ; expression ; bdde7k ; - ; pour rire
7ma9 ; حماق ; verbe ; 7ma9 ; - ; il est devenu fou
7ma9iti ; حماقيتي ; verbe ; 7ma9 ; 7ma9i.حماقي.r+ti.تي.s ; tu es devenu fou
7ma9it ; حماقيت ; verbe ; 7ma9 ; 7ma9i.حماقي.r+t.ت.s ; je suis devenu fou
Tenjra ; طنجرة ; nom ; a2-24-tenjra ; - ; marmite
TTenjra ; الطنجرة ; nom ; a2-24-tenjra ; T.ال.a+Tenjra.طنجرة.r ; la marmite
lbaTal ; البطل ; nom ; a2-31-batal ; l.ال.a+baTal.بطل.r ; le héros
jeddatha ; جداتها ; nom ; a1-02-jeddi ; jeddat.جدات.r+ha.ها.o ; sa grand-mère, à elle
tsellefni ; تسلّفني ; verbe ; sellef ; - ; me prêter, avec « tu »
sellefni ; سلّفني ; verbe ; sellef ; sellef.سلّف.r+ni.ني.o ; il m’a prêté ; ou : prête-moi
yeddha ; يدّها ; nom ; a1-09-yedd ; yedd.يدّ.r+ha.ها.o ; sa main, à elle
men_be3dou ; من بعدو ; expression ; a1-05-men-be3d ; - ; après lui
ddar_lbiDa ; الدار البيضا ; nom ; - ; - ; Casablanca
wled ; ولد ; verbe ; wled ; - ; avoir un enfant
weldat ; ولدات ; verbe ; wled ; weld.ولد.r+at.ات.s ; elle a accouché
katwled ; كتولد ; verbe ; wled ; kat.كت.p+wled.ولد.r ; elle accouche
sellef ; سلّف ; verbe ; sellef ; - ; il a prêté
sellefti ; سلّفتي ; verbe ; sellef ; sellef.سلّف.r+ti.تي.s ; tu as prêté
tsellef ; تسلّف ; verbe ; sellef ; - ; prêter, avec « tu »
7lemt ; حلمت ; verbe ; 7elma ; 7lem.حلم.r+t.ت.s ; j’ai rêvé
7lemti ; حلمتي ; verbe ; 7elma ; 7lem.حلم.r+ti.تي.s ; tu as rêvé
fchkel ; فشكل ; adjectif ; fchkel ; - ; bizarre, étrange
merra_we7da ; مرّة وحدة ; expression ; merra-we7da ; - ; une seule fois
bda ; بدا ; verbe ; a1-12-kanbda ; - ; il a commencé
bdit ; بديت ; verbe ; a1-12-kanbda ; bdi.بدي.r+t.ت.s ; j’ai commencé
bditi ; بديتي ; verbe ; a1-12-kanbda ; bdi.بدي.r+ti.تي.s ; tu as commencé
bdat ; بدات ; verbe ; a1-12-kanbda ; - ; elle a commencé
bdaw ; بداو ; verbe ; a1-12-kanbda ; - ; ils ont commencé
bdina ; بدينا ; verbe ; a1-12-kanbda ; bdi.بدي.r+na.نا.s ; nous avons commencé
ma_goult ; ما ڭلت ; verbe ; gal ; - ; je n’ai pas dit
mout ; موت ; verbe ; b1-37-mat ; - ; mourir
matet ; ماتت ; verbe ; b1-37-mat ; mat.مات.r+et.ت.s ; elle est morte
tmout ; تموت ; verbe ; b1-37-mat ; t.ت.p+mout.موت.r ; mourir, avec « elle »
''')
u.verbe('gal','gal','ڭال',['dire'],('a1-02-famille',1,0),([('koun','goul'),('kan','gal')],[('كون','ڭول'),('كان','ڭال'),('كنّا','ڭلنا'),('كنت','ڭلت')]),conj(['dis','dis','dit','disons','dites','disent'],'dit','dire'),'creux','sentences.csv:6477','La source donne gal, glt, glti et galt ; les autres formes suivent le modèle de kan. On entend aussi gelt et golt.',[
 "goult lik, had l9iSSa bSSe7! || Je te l’|ai dit,| cette| histoire| est vraie !".replace("|| Je te l’|ai dit,| cette","||0,1 Je te l’ai dit,|2 cette"),
 "karim gal liya wa7ed ssirr. || Karim|1,2 m’a dit|3 un| secret.",
 "chnou goulti? || Qu’|as-tu dit ?",
 "salma galt belli ghadi_tji{elle_va_venir}. || Salma| a dit| qu’|elle allait venir.",
 "goulna likoum bslama. || 0,1Nous vous avons dit|2 au revoir.",
 "ma_goult walou! || Je n’ai |0,1rien dit !".replace("|| Je n’ai |0,1rien dit !","||0,1 Je n’ai rien dit !"),
 "3lach ma_goultich liya? || Pourquoi|1,2 ne me l’as-tu pas dit ?",
 "nnas kaygoulou belli lmel7oun 9dim. || Les gens| disent| que| le melhoun| est ancien.".replace("lmel7oun 9dim. || Les gens| disent| que| le melhoun| est ancien","had ddar 5awya. || Les gens| disent| que| cette| maison| est vide")])
u.verbe('3ach','3ach','عاش',['vivre'],('a2-19-achats',0,0),([('ba3','3ach'),('be3','3ech'),('bi3','3ich')],[('بيع','عيش'),('باع','عاش'),('بع','عش')]),conj(['vis','vis','vit','vivons','vivez','vivent'],'vécu','vivre'),'creux','sentences.csv:2172','La source donne 3chti, 3achna, kan3ich, kat3ich et t3ich ; les autres formes suivent le modèle de ba3.',[
 "3echt f kaza 3amayn. || J’ai vécu| à| Casablanca| deux ans.",
 "ch7al 3echti hna? || Combien de temps| as-tu vécu| ici ?",
 "jeddi 3ach f l3roubiya. || Mon grand-père| a vécu| à| la campagne.",
 "salma 3acht m3a jeddatha. || Salma| a vécu| avec| sa grand-mère.",
 "kan3ich bou7di. || Je vis| seul.",
 "3echna bezzaf dyal l7wayej{les_choses} m3a ba3Diyatna. || Nous avons vécu| beaucoup| de| choses|4 ensemble.".replace("|4 ensemble","|4 ensemble").replace("m3a ba3Diyatna","m3a_ba3Diyatna"),
 "bghit n3ich f lmeghrib. || Je veux| vivre| au| Maroc.",
 "ma_3echtch f fransa. || Je n’ai pas vécu| en| France."])

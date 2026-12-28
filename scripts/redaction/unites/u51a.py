from comp import *
u=Unite('b1-51-humour',('b1-51',)); u.theme='humour'
N=u.nom
N('noukta','نكتة','noukta','blague','la blague')
N('De7k','ضحك','de7k','rire','le rire')
N('Tenz','طنز','tenz','moquerie','la moquerie')
N('fennan','فنّان','fennan','artiste','l’artiste')
N('mouharrij','مهرّج','mouharrij','clown','le clown')
N('9erd','قرد','9erd','singe','le singe')
N('babbagha2','ببّغاء','babbagha2','perroquet','le perroquet')
N('dmagh','دماغ','dmagh','cerveau','le cerveau')
N('btisama','بتسامة','btisama','sourire','le sourire')
N('l3iba','لعيبة','l3iba','petit jeu, tour','le petit jeu, le tour')
N('fraja','فراجة','fraja','spectacle','le spectacle')
N('7lay9i','حلايقي','7lay9i','conteur de rue','le conteur de rue')
u.defs('''
noukta ; نكتة ; nom ; noukta ; - ; blague
nnoukta ; النكتة ; nom ; noukta ; n.ال.a+noukta.نكتة.r ; la blague
noukat ; نكت ; nom ; noukta ; - ; blagues
nnoukat ; النكت ; nom ; noukta ; n.ال.a+noukat.نكت.r ; les blagues
De7ka ; ضحكة ; nom ; de7k ; De7k.ضحك.r+a.ة.s ; rire, éclat de rire
De7ktek ; ضحكتك ; nom ; de7k ; De7kt.ضحكت.r+ek.ك.o ; ton rire
dki ; دكي ; adjectif ; dki ; - ; intelligent
dkiya ; دكية ; adjectif ; dki ; dki.دكي.r+ya.ة.s ; intelligente
dkiyin ; دكيين ; adjectif ; dki ; dki.دكي.r+yin.ين.s ; intelligents
7me9 ; حمق ; adjectif ; 7me9 ; - ; fou
7em9a ; حمقة ; adjectif ; 7me9 ; 7em9.حمق.r+a.ة.s ; folle
mkelle5 ; مكلّخ ; adjectif ; mkelle5 ; - ; bête
ss9ram ; السقرام ; adjectif ; s9ram ; s.ال.a+s9ram.سقرام.r ; le radin
dayer_b_rasou ; داير براسو ; expression ; kaydir-b-rasou ; - ; il fait semblant
s9ram ; سقرام ; adjectif ; s9ram ; - ; radin
s9rama ; سقرامة ; adjectif ; s9ram ; s9ram.سقرام.r+a.ة.s ; radine
Tamma3 ; طمّاع ; adjectif ; tamma3 ; - ; avide
Tamma3a ; طمّاعة ; adjectif ; tamma3 ; Tamma3.طمّاع.r+a.ة.s ; avide, au féminin
9walbi ; قوالبي ; adjectif ; 9walbi ; - ; roublard
j7a ; جحا ; nom ; j7a ; - ; Joha
niya ; نية ; adjectif ; niya ; - ; naïf, de bonne foi
bel_m39oul ; بالمعقول ; adverbe ; bel-m39oul ; - ; sérieusement
dmaghek ; دماغك ; nom ; dmagh ; dmagh.دماغ.r+ek.ك.o ; ton cerveau
dmaghi ; دماغي ; nom ; dmagh ; dmagh.دماغ.r+i.ي.o ; mon cerveau
sa5if ; سخيف ; adjectif ; sa5if ; - ; ridicule
sa5ifa ; سخيفة ; adjectif ; sa5if ; sa5if.سخيف.r+a.ة.s ; ridicule, au féminin
bayn ; باين ; adjectif ; bayn ; - ; évident, visible
bayna ; باينة ; adjectif ; bayn ; bayn.باين.r+a.ة.s ; évidente : c’est évident
9echchabtou_was3a ; قشّابتو واسعة ; expression ; 9echchabtou-wes3a ; - ; il a le sens de l’humour
9echchabtek_was3a ; قشّابتك واسعة ; expression ; 9echchabtou-wes3a ; - ; tu as le sens de l’humour
9echchabtha_was3a ; قشّابتها واسعة ; expression ; 9echchabtou-wes3a ; - ; elle a le sens de l’humour
demmou_5fif ; دمّو خفيف ; expression ; demmou-5fif ; - ; il est drôle et sympathique
demmek_5fif ; دمّك خفيف ; expression ; demmou-5fif ; - ; tu es drôle et sympathique
demmha_5fif ; دمّها خفيف ; expression ; demmou-5fif ; - ; elle est drôle et sympathique
demmou_t9il ; دمّو تقيل ; expression ; demmou-5fif ; - ; il est lourd, pas drôle
btisamtek ; بتسامتك ; nom ; btisama ; btisamt.بتسامت.r+ek.ك.o ; ton sourire
mstaghreb ; مستغرب ; adjectif ; mstaghreb ; - ; étonné
mstaghrba ; مستغربة ; adjectif ; mstaghreb ; mstaghrb.مستغرب.r+a.ة.s ; étonnée
kan9elled ; كنقلّد ; verbe ; kan9elled ; kan.كن.p+9elled.قلّد.r ; j’imite
kay9elled ; كيقلّد ; verbe ; kan9elled ; kay.كي.p+9elled.قلّد.r ; il imite
kat9elled ; كتقلّد ; verbe ; kan9elled ; kat.كت.p+9elled.قلّد.r ; elle imite, tu imites
9elled ; قلّد ; verbe ; kan9elled ; - ; imite
kaydir_b_rasou ; كيدير براسو ; expression ; kaydir-b-rasou ; - ; il fait semblant d’être
kandir_b_rasi ; كندير براسي ; expression ; kaydir-b-rasou ; - ; je fais semblant d’être
katdir_b_rasha ; كتدير براسها ; expression ; kaydir-b-rasou ; - ; elle fait semblant d’être
derti_b_rasek ; درتي براسك ; expression ; kaydir-b-rasou ; - ; tu as fait semblant d’être
7ajitek ; حاجيتك ; expression ; 7ajitek ; - ; devine
7lay9iya ; حلايقية ; nom ; 7lay9i ; 7lay9i.حلايقي.r+ya.ة.s ; conteurs de rue
mett ; متّ ; verbe ; b1-37-mat ; - ; je suis mort
metti ; متّي ; verbe ; b1-37-mat ; - ; tu es mort
metna ; متنا ; verbe ; b1-37-mat ; met.مت.r+na.نا.s ; nous sommes morts
matou ; ماتو ; verbe ; b1-37-mat ; mat.مات.r+ou.و.s ; ils sont morts
ymout ; يموت ; verbe ; b1-37-mat ; y.ي.p+mout.موت.r ; mourir, avec « il »
ghadi_nmout ; غادي نموت ; verbe ; b1-37-mat ; - ; je vais mourir
ghadi_nmoutou ; غادي نموتو ; verbe ; b1-37-mat ; - ; nous allons mourir
kay9tel ; كيقتل ; verbe ; - ; kay.كي.p+9tel.قتل.r ; il tue
9teltini ; قتلتيني ; verbe ; - ; 9telti.قتلتي.r+ni.ني.o ; tu m’as tué
9telni ; قتلني ; verbe ; - ; 9tel.قتل.r+ni.ني.o ; il m’a tué
galet ; ڭالت ; verbe ; b1-38-gal ; - ; elle a dit
galt ; ڭالت ; verbe ; b1-38-gal ; gal.ڭال.r+t.ت.s ; elle a dit
jawbou ; جاوبو ; verbe ; b1-44-jaweb ; jawb.جاوب.r+ou.و.o ; il lui a répondu
lli_men_be3d ; اللي من بعد ; expression ; - ; - ; au suivant
De77ektini ; ضحّكتيني ; verbe ; b1-47-kayde77ek ; De77ekti.ضحّكتي.r+ni.ني.o ; tu m’as fait rire
De77ekni ; ضحّكني ; verbe ; b1-47-kayde77ek ; De77ek.ضحّك.r+ni.ني.o ; il m’a fait rire
De77ekatni ; ضحّكاتني ; verbe ; b1-47-kayde77ek ; De77ekat.ضحّكات.r+ni.ني.o ; elle m’a fait rire
yDe77ekni ; يضحّكني ; verbe ; b1-47-kayde77ek ; y.ي.p+De77ek.ضحّك.r+ni.ني.o ; me faire rire
Derratni ; ضرّاتني ; verbe ; a1-09-kayderrni ; Derrat.ضرّات.r+ni.ني.o ; elle m’a fait mal
kerchi ; كرشي ; nom ; a1-09-kerch ; kerch.كرش.r+i.ي.o ; mon ventre
7daw ; حداه ; preposition ; - ; - ; à côté de lui
yti9 ; يتيق ; verbe ; b1-38-kanti9 ; y.ي.p+ti9.تيق.r ; croire, avec « il »
kayti9 ; كيتيق ; verbe ; b1-38-kanti9 ; kay.كي.p+ti9.تيق.r ; il croit
katti9 ; كتيق ; verbe ; b1-38-kanti9 ; kat.كت.p+ti9.تيق.r ; tu crois
ma_kay5elleS ; ما كيخلّص ; verbe ; a2-28-5elles ; - ; il ne paie (rien)
ma_tti9ch ; ما تتيقش ; verbe ; b1-38-kanti9 ; - ; ne fais pas confiance
ma_kant7emmelch ; ما كنتحمّلش ; verbe ; b1-43-kant7emmel ; - ; je ne supporte pas
9eddem ; قدّم ; verbe ; - ; - ; il a présenté
jam3_lfna ; جامع الفنا ; expression ; - ; - ; Jemaa el-Fna
kay7ebbou ; كيحبّو ; verbe ; b1-43-7oubb ; kay7ebb.كيحبّ.r+ou.و.o ; il l’aime
Sout ; صوت ; nom ; a1-14-sout ; - ; voix, cri
ma_jitek ; ما جيتك ; expression ; - ; - ; (suite de la formule)
l2oustad ; الأستاذ ; nom ; a2-28-oustad ; l.ال.a+2oustad.أستاذ.r ; le professeur
ddri ; الدري ; nom ; a2-22-drari ; d.ال.a+dri.دري.r ; le garçon
fhemtiha ; فهمتيها ; verbe ; a2-29-fhem ; fhemti.فهمتي.r+ha.ها.o ; tu l’as comprise
3refnaha ; عرفناها ; verbe ; a1-10-3ref ; 3refna.عرفنا.r+ha.ها.o ; nous la connaissons
ma_9dernach ; ما قدرناش ; verbe ; b1-40-9der ; - ; nous n’avons pas pu
nsektou ; نسكتو ; verbe ; b1-38-sket ; n.ن.p+sekt.سكت.r+ou.و.s ; nous taire
Sa7bou ; صاحبو ; nom ; a1-01-sa7eb ; Sa7b.صاحب.r+ou.و.o ; son ami
ma_dar ; ما دار ; verbe ; a1-01-dar ; - ; il n’a (rien) fait
ma_3Tahch ; ما عطاهش ; verbe ; a2-32-3ta ; - ; il ne lui a pas donné
ne99eS ; نقّص ; verbe ; a1-04-n9es ; - ; baisse, diminue
ma_3Ta ; ما عطا ; verbe ; a2-32-3ta ; - ; il n’a (rien) donné
5errjou ; خرّجو ; verbe ; a1-13-5rej ; 5errj.خرّج.r+ou.و.o ; il l’a sorti
cheddha ; شدّها ; verbe ; b1-45-chedd ; chedd.شدّ.r+ha.ها.o ; il l’a prise
hhhh ; هههه ; expression ; - ; - ; ha ha ha
aaah ; أااه ; expression ; - ; - ; aaah
3ellemha ; علّمها ; verbe ; a2-26-t3ellem ; 3ellem.علّم.r+ha.ها.o ; il l’a apprise (à quelqu’un)
ttalta ; التالتة ; adjectif ; - ; t.ال.a+talta.تالتة.r ; la troisième
ma_kaysme3 ; ما كيسمع ; verbe ; a2-30-sme3 ; - ; il n’écoute (pas)
ma_sme3ch ; ما سمعش ; verbe ; a2-30-sme3 ; - ; il n’a pas écouté
chre7tiha ; شرحتيها ; verbe ; b1-42-chre7 ; chre7ti.شرحتي.r+ha.ها.o ; tu l’as expliquée
7marek ; حمارك ; nom ; a2-34-7mar ; 7mar.حمار.r+ek.ك.o ; ton âne
ljar ; الجار ; nom ; a1-07-jar ; l.ال.a+jar.جار.r ; le voisin
kansme3ou ; كنسمعو ; verbe ; a2-30-sme3 ; kan.كن.p+sme3.سمع.r+ou.و.o ; je l’entends
ma_katSedde9nich ; ما كتصدّقنيش ; verbe ; b1-47-nsedde9 ; - ; tu ne me crois pas
katSedde9 ; كتصدّق ; verbe ; b1-47-nsedde9 ; kat.كت.p+Sedde9.صدّق.r ; tu crois
ma_3ref ; ما عرف ; verbe ; a1-10-3ref ; - ; il n’a pas su
ma_ygoul ; ما يڭول ; verbe ; b1-38-gal ; - ; quoi dire
ma_3reft ; ما عرفت ; verbe ; a1-10-3ref ; - ; je ne connais (aucun)
medrasa ; مدرسة ; nom ; a1-10-mdrasa ; - ; école
ma_katti9ch ; ما كتيقش ; verbe ; b1-38-kanti9 ; - ; tu ne crois pas
''')
u.verbe('bka','bka','بكا',['pleurer'],('a1-04-souk',0,0),([('chr','bk')],[('شر','بك')]),conj(['pleure','pleures','pleure','pleurons','pleurez','pleurent'],'pleuré','pleurer'),'defectueux','sentences.csv:62','La source donne tanbkiw et tbki ; les autres formes suivent le modèle de chra.',[
 "D7ekt 7tta bkit. || J’ai ri| jusqu’à| en pleurer.",
 "wach bkiti f had lfilm? || Est-ce que| tu as pleuré| en regardant| ce| film ?",
 "salma bkat b DDe7k. || Salma| a pleuré| de| rire.",
 "weldi kaybki f llil. || Mon fils| pleure| la|3 nuit.",
 "3lach katbki? || Pourquoi| pleures-tu ?",
 "ghadi_tbki b DDe7k! || Tu vas pleurer| de| rire !",
 "ma_tbkich, ghir kanD7ek m3ak. || Ne pleure pas,|2 je plaisante |1juste|3 avec toi.",
 "ma_bghitch nbki 9eddam nnas. || Je ne veux pas| pleurer| devant| les gens."])
u.verbe('d7ek','D7ek','ضحك',['rire','plaisanter'],('a2-33-administration',1,0),([('dfe3','D7ek'),('def3','De7k')],[('دفع','ضحك')]),conj(['ris','ris','rit','rions','riez','rient'],'ri','rire'),'regulier','sentences.csv:3','La source donne D7kt, kaD7ek, tanD7ko et nda7ko ; les autres formes suivent le modèle de dfe3. On entend kanD7ek et kanDe7ek : c’est le même mot. Avec m3a, « rire avec, plaisanter » ; avec 3la, « se moquer de ».',[
 "D7ekt bezzaf lbare7. || J’ai| beaucoup |0ri |2hier.",
 "3lach D7ekti? || Pourquoi| as-tu ri ?",
 "mama De7kat 7tta bkat. || Ma mère| a ri| jusqu’à| en pleurer.",
 "7na dima kanDe7kou f l9ism. || Nous|2 rions |1toujours|3 en| classe.",
 "3lach katD7ek? || Pourquoi| ris-tu ?",
 "ghadi_tD7ek bezzaf m3a karim. || Tu vas| beaucoup |0rire |2avec| Karim.",
 "ma_tD7ekch 3liya! || Ne te moque pas|1 de moi !",
 "bghit nD7ek chwiya. || Je voudrais| rire| un peu."])

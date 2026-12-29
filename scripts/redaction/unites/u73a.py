import re
from comp import *
u=Unite('b2-73-recit-long',('b2-73',)); u.theme='conversation'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
chayi9a ; شايقة ; adjectif ; chayi9 ; - ; captivante
chayi9 ; شايق ; adjectif ; chayi9 ; - ; captivant
moudda_Twila ; مدّة طويلة ; expression ; moudda-twila ; - ; longtemps
3endou_ma_y3awed ; عندو ما يعاود ; expression ; 3endou-ma-y3awed ; - ; il a de quoi raconter
3endha_ma_t3awed ; عندها ما تعاود ; expression ; 3endou-ma-y3awed ; - ; elle a de quoi raconter
3endi_ma_n3awed ; عندي ما نعاود ; expression ; 3endou-ma-y3awed ; - ; j’ai de quoi raconter
bda_kayDlam_l7al ; بدا كيضلام الحال ; expression ; bda-kaydlam ; - ; la nuit commence à tomber
meDlem ; مضلم ; adjectif ; medlem ; - ; sombre
meDlma ; مضلمة ; adjectif ; medlem ; - ; sombre, au féminin
jerra ; جرّة ; nom ; jerra ; - ; une trace
jjerra ; الجرّة ; nom ; jerra ; - ; la trace, la piste
men_b3id ; من بعيد ; expression ; men-b3id ; - ; de loin
tSennet ; تصنّت ; verbe ; tsennet ; - ; écoute bien
tSennti ; تصنّتي ; verbe ; tsennet ; - ; écoute bien, à une femme
tSenntou ; تصنّتو ; verbe ; tsennet ; tSennt.تصنّت.r+ou.و.s ; écoutez bien
tSennetna ; تصنّتنا ; verbe ; tsennet ; tSennet.تصنّت.r+na.نا.s ; nous avons écouté
bil ; بيل ; nom ; bil ; - ; une lampe torche
lbil ; البيل ; nom ; bil ; - ; la lampe torche
blbil ; بالبيل ; nom ; bil ; b.ب.P+l.ال.a+bil.بيل.r ; avec la lampe torche
dib ; ديب ; nom ; dib ; - ; un loup
3efrit ; عفريت ; nom ; 3efrit ; - ; un petit diable
l3efrit ; العفريت ; nom ; 3efrit ; - ; le petit diable
hadi2 ; هادئ ; adjectif ; hadi2 ; - ; calme, silencieux
had2a ; هادئة ; adjectif ; hadi2 ; - ; calme, au féminin
ddib ; الديب ; nom ; dib ; - ; le loup
dyab ; دياب ; nom ; dib ; - ; des loups
me5lou3 ; مخلوع ; adjectif ; 5le3 ; - ; effrayé
me5lou3a ; مخلوعة ; adjectif ; 5le3 ; - ; effrayée
kantre33ed ; كنترعّد ; verbe ; tre33ed ; - ; je tremble
kaytre33ed ; كيترعّد ; verbe ; tre33ed ; - ; il tremble
katre33ed ; كترعّد ; verbe ; tre33ed ; - ; elle tremble
7all_femmou ; حالّ فمّو ; expression ; 7all-femmou ; - ; bouche bée, pour « il »
7alla_femmha ; حالّة فمّها ; expression ; 7all-femmou ; - ; bouche bée, pour « elle »
7alla_femmi ; حالّة فمّي ; expression ; 7all-femmou ; - ; bouche bée, dit par une femme
7all_femmi ; حالّ فمّي ; expression ; 7all-femmou ; - ; bouche bée, dit par un homme
sa3a ; ساعة ; connecteur ; sa3a ; - ; or, voilà que
Sde9 ; صدق ; verbe ; sde9 ; - ; en fait, c’était
Sed9at ; صدقات ; verbe ; sde9 ; - ; en fait, c’était, au féminin
n9edti_7yati ; نقدتي حياتي ; expression ; n9edti-7yati ; - ; tu m’as sauvé la vie
n9ed_7yati ; نقد حياتي ; expression ; n9edti-7yati ; - ; il m’a sauvé la vie
n9ed_7yatna ; نقد حياتنا ; expression ; n9edti-7yati ; - ; il nous a sauvé la vie
n9edti_7yatna ; نقدتي حياتنا ; expression ; n9edti-7yati ; - ; tu nous as sauvé la vie
kabous ; كابوس ; nom ; kabous ; - ; un cauchemar
lkabous ; الكابوس ; nom ; kabous ; - ; le cauchemar
lli_w9e3_w9e3 ; اللي وقع وقع ; expression ; lli-w9e3-w9e3 ; - ; ce qui est fait est fait
ttalta_tabta ; التالتة تابتة ; expression ; talta-tabta ; - ; la troisième fois est la bonne
ma_t5emmemch ; ما تخمّمش ; verbe ; ma-t5emmemch ; - ; ne te casse pas la tête
ma_t5emmmich ; ما تخمّميش ; verbe ; ma-t5emmemch ; - ; ne te casse pas la tête, à une femme
brahim ; براهيم ; nom ; - ; - ; Brahim
warzazat ; ورزازات ; nom ; - ; - ; Ouarzazate
3awedha ; عاودها ; verbe ; - ; 3awed.عاود.r+ha.ها.o ; il l’a racontée
3inin ; عينين ; nom ; - ; 3in.عين.r+in.ين.s ; des yeux
7lemt ; حلمت ; verbe ; b1-59-kan7lem ; - ; j’ai rêvé, j’ai fait un rêve
9ellebna ; قلّبنا ; verbe ; a2-27-9elleb ; 9elleb.قلّب.r+na.نا.s ; nous avons cherché
bred ; برد ; verbe ; - ; - ; il a refroidi
dimarat ; ديمارات ; verbe ; - ; dimar.ديمار.r+at.ات.s ; elle a démarré
jerrebna ; جرّبنا ; verbe ; a1-11-jerreb ; jerreb.جرّب.r+na.نا.s ; nous avons essayé
jjayya ; الجايّة ; adjectif ; a1-16-jjay ; - ; la prochaine
jmel ; جمل ; nom ; a2-20-jmel ; - ; un chameau
kantmchaw ; كنتمشّاو ; verbe ; a1-12-kantmechcha ; - ; nous marchons
katsewwelni ; كتسوّلني ; verbe ; a1-10-sewwel ; katsewwel.كتسوّل.r+ni.ني.o ; elle me pose des questions
kaysm3ouh ; كيسمعوه ; verbe ; a2-30-sme3 ; kaysm3ou.كيسمعو.r+h.ه.o ; ils l’écoutent
l9inah ; لقيناه ; verbe ; a2-22-l9a ; l9ina.لقينا.r+h.ه.o ; nous l’avons trouvé
men_llewel ; من اللول ; expression ; - ; - ; depuis le début
nejma ; نجمة ; nom ; a2-34-nejma ; - ; une étoile
sibiriya ; سيبيريا ; nom ; - ; - ; la Sibérie
tab3in ; تابعين ; adjectif ; - ; tab3.تابع.r+in.ين.s ; en train de suivre
tbe3na ; تبعنا ; verbe ; - ; tbe3.تبع.r+na.نا.s ; nous avons suivi
tmechchina ; تمشّينا ; verbe ; - ; - ; nous avons marché
tsennina ; تسنّينا ; verbe ; a1-14-tsenna ; tsenni.تسنّي.r+na.نا.s ; nous avons attendu
wella_jmel ; ولّا جمل ; expression ; - ; - ; c’est devenu un chameau
ma_salitch ; ما ساليتش ; verbe ; a1-06-sala ; - ; je n’ai pas fini
ma_bgha ; ما بغا ; verbe ; a1-03-bgha ; - ; il n’a voulu (après « personne »)
ynouD ; ينوض ; verbe ; - ; - ; se lever, partir, avec « il »
me3za ; معزة ; nom ; a2-34-me3za ; - ; une chèvre
ma_y3awed ; ما يعاود ; expression ; 3endou-ma-y3awed ; - ; de quoi raconter
5le3ni ; خلعني ; verbe ; 5le3 ; 5le3.خلع.r+ni.ني.o ; il m’a fait peur
chefthoum ; شفتهم ; verbe ; a1-02-chaf ; cheft.شفت.r+houm.هم.o ; je les ai vus
ghaykounou ; غيكونو ; verbe ; a1-02-kan ; ghaykoun.غيكون.r+ou.و.s ; ils seront
jbal ; جبال ; nom ; - ; - ; des montagnes
hnaya ; هنايا ; adverbe ; - ; - ; ici
ma_Drebna ; ما ضربنا ; verbe ; - ; - ; nous n’avons pas pris
lmakan ; المكان ; nom ; - ; - ; l’endroit
ghay9der ; غيقدر ; verbe ; b1-40-9der ; - ; il se peut que
y3ejbek ; يعجبك ; verbe ; - ; y3ejb.يعجب.r+ek.ك.o ; te plaire
dar ; دار ; verbe ; a1-01-dar ; - ; il a fait
koul ; كول ; verbe ; a1-04-kla ; - ; mange
lisans ; ليصانص ; nom ; - ; - ; l’essence
7tta ; حتّى ; preposition ; - ; - ; jusqu’à, jusqu’à ce que
n3es ; نعس ; verbe ; a1-09-n3es ; - ; il s’est endormi, il a dormi
hreb ; هرب ; verbe ; - ; - ; sauve-toi
zad ; زاد ; verbe ; - ; - ; il a ajouté
kayban ; كيبان ; verbe ; b1-39-ban ; - ; il se voit
ghadyin ; غاديين ; adjectif ; - ; - ; en route, en train d’avancer
ma_3reft ; ما عرفت ; verbe ; a1-10-3ref ; - ; je ne sais pas
louTil ; لوطيل ; nom ; a1-10-outil ; - ; l’hôtel
jibi ; جيبي ; nom ; - ; - ; ma poche
l9itou ; لقيتو ; verbe ; a2-22-l9a ; l9it.لقيت.r+ou.و.o ; je l’ai trouvé
gelt_m3a_rasi ; ڭلت مع راسي ; expression ; - ; - ; je me suis dit
b9ina ; بقينا ; verbe ; b1-40-b9a ; - ; nous avons continué à
b9aw ; بقاو ; verbe ; b1-40-b9a ; - ; ils ont continué à
b9it ; بقيت ; verbe ; b1-40-b9a ; - ; j’ai continué à
b9a ; بقا ; verbe ; b1-40-b9a ; - ; il a continué à
b9at ; بقات ; verbe ; b1-40-b9a ; - ; elle a continué à
''')
u.verbe('5le3','5le3','خلع',['faire peur à (quelqu’un)'],('a2-30-loisirs',0,0),([('sme3','5le3'),('sem3','5el3'),('sm3','5l3')],[('سمع','خلع')]),conj(['fais peur à','fais peur à','fait peur à','faisons peur à','faites peur à','font peur à'],'fait peur à','faire peur à'),'regulier','sentences.csv:8717','La source donne 5le3ni, « il m’a fait peur » ; les autres formes suivent le modèle de sme3.',[
 "SSda3 5le3 Adam. || Le bruit| a fait peur à| Adam.".replace("Adam. ||","adam. ||"),
 "ma_t5le3ch{ne_fais_pas_peur_à} ddrari! || Ne fais pas peur aux| enfants !",
 "salma 5el3at brahim. || Salma| a fait peur à| Brahim.",
 "dak SSda3 kay5le3 nnas. ||0 Ce |1bruit| fait peur aux| gens.",
 "ghadi_n5le3 yassin! || Je vais faire peur à| Yassine !",
 "7na ma_5le3nach jjmel. || Nous,| nous n’avons pas fait peur au| chameau.",
 "lkelb kay5le3 ddib. || Le chien| fait peur au| loup.",
 "wach nti 5le3ti lkelb? || Est-ce que| c’est toi| qui as fait peur au| chien ?"])
u.verbe('tjemmed','tjemmed','تجمّد',['geler, être gelé (de froid)'],('a2-26-projets',0,0),([('t3ellem','tjemmed'),('t3ellm','tjemmd')],[('تعلّم','تجمّد')]),el(conj(['gèle','gèles','gèle','gelons','gelez','gèlent'],'gelé','geler')),'regulier','sentences.csv:9274','La source donne tjemmedt, « je suis gelé » ; les autres formes suivent le modèle de t3ellem. On entend aussi jmed.',[
 "tjemmedt f SSe7ra! || J’ai gelé| dans| le désert !",
 "lma tjemmed f llil. || L’eau| a gelé| pendant| la nuit.",
 "adam tjemmed, w brahim la. || Adam| a gelé,| et| Brahim,| non.",
 "salma ma_tjemmdatch. || Salma| n’a pas gelé.",
 "lbes jjellaba, ghadi_ttjemmed! || Mets| la djellaba,| tu vas geler !",
 "tjemmedna moudda_Twila. || Nous avons gelé| longtemps.",
 "ma_kantjemmedch b jjellaba. || Je ne gèle pas| avec| la djellaba.",
 "ddrari tjemmdou f lb7er. || Les enfants| ont gelé| dans| la mer."])

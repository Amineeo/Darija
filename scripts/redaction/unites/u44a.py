from comp import *
u=Unite('b1-44-entretien',('b1-44',)); u.theme='travail'
N=u.nom
N('antretyan','أنتريتيان','antretyan','entretien','l’entretien')
N('sivi','سيڤي','sivi','CV','le CV')
N('5ibra','خبرة','5ibra','expérience','l’expérience')
N('mes2ouliya','مسؤولية','mes2ouliya','responsabilité','la responsabilité')
N('mahara','مهارة','mahara','compétence','la compétence')
N('master','ماستر','master','master','le master')
N('zyada','زيادة','zyada','augmentation','l’augmentation')
N('ta5aSSouS','تخصّص','ta5assous','spécialité','la spécialité')
N('majal','مجال','majal','domaine','le domaine')
N('waDifa','وظيفة','wadifa','poste','le poste')
N('3erD','عرض','3erd','offre','l’offre')
N('patroun','پاطرون','patroun','patron','le patron')
N('meSla7a','مصلحة','mesla7a','service','le service')
N('sti9ala','استقالة','sti9ala','démission','la démission')
N('lisans','ليسانس','lisans','licence','la licence')
N('ta5arrouj','تخرّج','ta5arrouj','fin d’études','la fin d’études')
u.defs('''
moutivi ; موتيفي ; adjectif ; moutivi ; - ; motivé
lli_5eddamin_m3aya ; اللي خدّامين معايا ; expression ; lli-5eddamin-m3aya ; - ; mes collègues
lli_5eddamin_m3ak ; اللي خدّامين معاك ; expression ; lli-5eddamin-m3aya ; - ; tes collègues
n9eddem_rasi ; نقدّم راسي ; expression ; n9eddem-rasi ; - ; me présenter
nTewwer_rasi ; نطوّر راسي ; expression ; ntewwer-rasi ; - ; progresser, m’améliorer
nou9Tat_l9ouwwa ; نقطة القوّة ; expression ; nou9tat-l9ouwwa ; - ; le point fort
5eddem ; خدّم ; verbe ; 5eddem ; - ; il a embauché
5eddmouni ; خدّموني ; verbe ; 5eddem ; 5eddm.خدّم.r+ou.و.s+ni.ني.o ; ils m’ont embauché
5eddmouha ; خدّموها ; verbe ; 5eddem ; 5eddm.خدّم.r+ou.و.s+ha.ها.o ; ils l’ont embauchée
5eddmat ; خدّمات ; verbe ; 5eddem ; 5eddm.خدّم.r+at.ات.s ; elle a embauché
mkellef ; مكلّف ; adjectif ; mkellef ; - ; chargé
mkellfa ; مكلّفة ; adjectif ; mkellef ; mkellf.مكلّف.r+a.ة.s ; chargée
f_lwe9t ; ف الوقت ; expression ; f-lwe9t ; - ; à l’heure
mneDDem ; منظّم ; adjectif ; mneddem ; - ; organisé
mneDDma ; منظّمة ; adjectif ; mneddem ; mneDDm.منظّم.r+a.ة.s ; organisée
l3amal_jjama3i ; العمل الجماعي ; expression ; 3amal-jama3i ; - ; le travail d’équipe
3amal_jama3i ; عمل جماعي ; expression ; 3amal-jama3i ; - ; travail d’équipe
nnhar_kamel ; النهار كامل ; expression ; nnhar-kamel ; - ; toute la journée, à plein temps
9bel_ma ; قبل ما ; connecteur ; 9bel-ma ; - ; avant de, avant que
kan5eTTeT ; كنخطّط ; verbe ; kan5ettet ; kan.كن.p+5eTTeT.خطّط.r ; je prévois
kat5eTTeT ; كتخطّط ; verbe ; kan5ettet ; kat.كت.p+5eTTeT.خطّط.r ; tu prévois
7e99e9t ; حقّقت ; verbe ; 7e99e9t ; 7e99e9.حقّق.r+t.ت.s ; j’ai atteint, j’ai réalisé
n7e99e9 ; نحقّق ; verbe ; 7e99e9t ; n.ن.p+7e99e9.حقّق.r ; atteindre, réaliser, avec « je »
serbaya ; سربايا ; nom ; a2-17-serbay ; - ; serveuse
telt_snin ; تلت سنين ; expression ; - ; - ; trois ans
3echr_snin ; عشر سنين ; expression ; - ; - ; dix ans
snin ; سنين ; nom ; - ; - ; ans, années
chhour ; شهور ; nom ; a1-13-chher ; - ; mois, au pluriel
jani ; جاني ; verbe ; a1-05-ja ; ja.جا.r+ni.ني.o ; il m’est venu, j’ai reçu
5dem ; خدم ; verbe ; a1-12-5dem ; - ; il a travaillé
ma_jawbounich ; ما جاوبونيش ; verbe ; jaweb ; - ; ils ne m’ont pas répondu
lmajalat ; المجالات ; nom ; majal ; l.ال.a+majalat.مجالات.r ; les domaines
kanwSel ; كنوصل ; verbe ; a1-05-wselna ; kan.كن.p+wSel.وصل.r ; j’arrive
Sedd ; سدّ ; verbe ; a2-21-sedd ; - ; il a fermé
ddir ; دير ; verbe ; a1-01-dar ; - ; faire, avec « tu »
sti9alti ; استقالتي ; nom ; sti9ala ; sti9alt.استقالت.r+i.ي.o ; ma démission
hDert ; هضرت ; verbe ; a1-01-hder ; hDer.هضر.r+t.ت.s ; j’ai parlé
l9itha ; لقيتها ; verbe ; a2-22-l9a ; l9i.لقي.r+t.ت.s+ha.ها.o ; je l’ai trouvé
5eddemni ; خدّمني ; verbe ; 5eddem ; 5eddem.خدّم.r+ni.ني.o ; il m’a embauché
f_lewwel ; ف الأوّل ; adverbe ; a1-10-lewwel ; - ; au début
merrakch ; مرّاكش ; nom ; - ; - ; Marrakech
9riti ; قريتي ; verbe ; a1-12-kan9ra ; 9ri.قري.r+ti.تي.s ; tu as étudié
te5dem ; تخدم ; verbe ; a1-12-5dem ; te.ت.p+5dem.خدم.r ; travailler, avec « tu »
jak ; جاك ; verbe ; a1-05-ja ; ja.جا.r+k.ك.o ; il t’est venu, tu as reçu
jawab ; جواب ; nom ; - ; - ; réponse
ghadi_nkoun ; غادي نكون ; verbe ; a1-02-kan ; - ; je serai
ma_l9at ; ما لقات ; verbe ; a2-22-l9a ; - ; elle n’a pas trouvé
sewwlatha ; سوّلاتها ; verbe ; a1-10-sewwel ; sewwl.سوّل.r+at.ات.s+ha.ها.o ; elle lui a demandé
jawbatha ; جاوباتها ; verbe ; jaweb ; jawb.جاوب.r+at.ات.s+ha.ها.o ; elle lui a répondu
jawbatek ; جاوباتك ; verbe ; jaweb ; jawb.جاوب.r+at.ات.s+ek.ك.o ; elle t’a répondu
b7alek ; بحالك ; preposition ; a1-15-b7al ; b7al.بحال.r+ek.ك.o ; comme toi
dewwzat ; دوّزات ; verbe ; a2-18-dewwezt ; dewwz.دوّز.r+at.ات.s ; elle a passé
mas2oula ; مسؤولة ; adjectif ; a2-28-mas2oul ; mas2oul.مسؤول.r+a.ة.s ; responsable
louTil ; لوطيل ; nom ; a1-10-outil ; - ; l’hôtel, hôtel
ghadi_n3eyyTou ; غادي نعيّطو ; verbe ; a1-14-3eyyet ; - ; nous appellerons
kemmelt ; كمّلت ; verbe ; a1-10-kemmel ; kemmel.كمّل.r+t.ت.s ; j’ai terminé
9rayti ; قرايتي ; nom ; a2-26-9raya ; 9rayt.قرايت.r+i.ي.o ; mes études
tneDDem ; تنظّم ; verbe ; b1-41-neddem ; t.ت.p+neDDem.نظّم.r ; organiser, avec « tu »
n9eddem ; نقدّم ; verbe ; - ; n.ن.p+9eddem.قدّم.r ; présenter, avec « je »
kan3ref ; كنعرف ; verbe ; a1-10-3ref ; kan.كن.p+3ref.عرف.r ; je sais, je connais
nneDDem ; ننظّم ; verbe ; b1-41-neddem ; n.ن.p+neDDem.نظّم.r ; organiser, avec « je »
''')
u.verbe('jaweb','jaweb','جاوب',['répondre'],('a2-26-projets',1,0),([('7awel','jaweb'),('7awl','jawb')],[('حاول','جاوب')]),conj(['réponds','réponds','répond','répondons','répondez','répondent'],'répondu','répondre'),'regulier','sentences.csv:11497','La source donne jaweb, njaweb et katjaweb ; les autres formes suivent le modèle de 7awel.',[
 "jawebt 3la koulchi. || J’ai répondu|1,2 à tout.",
 "n9der njaweb{répondre,_avec_je} 3la had ssou2al. || Je peux| répondre|2,3 à cette| question.",
 "ma_jawbounich, w kantsenna. || Ils ne m’ont pas répondu,| et| j’attends.",
 "karim ma_kayjawebch f ttilifoun. || Karim| ne répond pas| au| téléphone.",
 "salma jawbat bzzerba. || Salma| a répondu| vite.",
 "ghadi_yjawbou ghedda. || Ils vont répondre| demain.",
 "jaweb{réponds} 3la limayl, 3afak. || Réponds| à| l’e-mail,| s’il te plaît.",
 "wach jawebti chcharika? || Est-ce que| tu as répondu| à l’entreprise ?"])
def etudes():
    PO={'1s':'mes','2sm':'tes','2sf':'tes','3sm':'ses','3sf':'ses','1p':'nos','2p':'vos','3p':'leurs'}
    b=conj(['termine','termines','termine','terminons','terminez','terminent'],'terminé','terminer')
    def g(t,p,pol):
        x=b(t,p,pol); e=f' {PO[p]} études'
        if ', ' in x: a,r=x.split(', ',1); return a+e+', '+r
        return x+e
    return g
u.verbe('t5errej','t5errej','تخرّج',['terminer ses études','obtenir son diplôme'],('a2-26-projets',0,0),([('3ellem','5errej'),('3ellm','5errj')],[('علّم','خرّج')]),etudes(),'regulier','sentences.csv:7340','La source donne t5errejt, tt5errej, nt5errej et t5errej ; les autres formes suivent le modèle de t3ellem.',[
 "t5errejt hadi 3amayn. || J’ai terminé mes études| il y a| deux ans.",
 "karim t5errej mouhandis. || Karim| a obtenu son diplôme| d’ingénieur.",
 "imta t5errejti? || Quand| as-tu terminé tes études ?",
 "salma ghadi_tt5errej{elle_va_terminer_ses_études} had l3am. || Salma| va terminer ses études| cette| année.",
 "mazal ma_t5errejtch. || 0,1Je n’ai pas encore terminé mes études.",
 "melli t5errejna, l9ina 5edma. || Quand| nous avons terminé nos études,| nous avons trouvé| un travail.",
 "bghit nt5errej w nsafer. || Je veux| terminer mes études| et| voyager.",
 "S7abi t5errjou lbare7. || Mes amis| ont obtenu leur diplôme| hier."])

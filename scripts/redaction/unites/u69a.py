import re
from comp import *
u=Unite('b2-69-registres',('b2-69',)); u.theme='politesse'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
sidi ; سيدي ; nom ; sidi ; - ; monsieur
lalla ; لالّة ; nom ; lalla ; - ; madame
moulay ; مولاي ; nom ; moulay ; - ; monsieur, avec respect
moulay_7med ; مولاي حمد ; nom ; moulay ; - ; Moulay Hmed
chrif ; شريف ; nom ; chrif ; - ; monsieur, avec respect
msa_l5ir ; مسا الخير ; expression ; msa-l5ir ; - ; bonsoir
llah_ys3ed_SSba7 ; الله يسعد الصباح ; expression ; llah-ys3ed-ssba7 ; - ; bonjour, le matin, avec chaleur
3Tini_ttisa3 ; عطيني التيساع ; expression ; 3tini-ttisa3 ; - ; fiche-moi la paix
3Tiwni_ttisa3 ; عطيوني التيساع ; expression ; 3tini-ttisa3 ; - ; fichez-moi la paix
ma_kayhemmnich ; ما كيهمّنيش ; expression ; ma-kayhemmnich ; - ; je m’en fiche
machi_choughlek ; ماشي شغلك ; expression ; machi-choughlek ; - ; ça ne te regarde pas
jme3_femmek ; جمع فمّك ; expression ; jme3-femmek ; - ; surveille ta langue
charaf ; شرف ; nom ; charaf ; - ; honneur
charaf_liya ; شرف ليا ; expression ; charaf ; - ; c’est un honneur pour moi
tcherreft ; تشرّفت ; verbe ; tcherreft ; - ; j’ai été honoré
tcherreft_b_me3riftek ; تشرّفت ب معرفتك ; expression ; tcherreft ; - ; je suis honoré de te connaître
tcherrefna ; تشرّفنا ; verbe ; tcherreft ; - ; nous sommes honorés
bkoul_fara7 ; بكلّ فرح ; expression ; bkoul-fara7 ; - ; avec joie
choukran_jazilan ; شكرا جزيلا ; expression ; choukran-jazilan ; - ; merci infiniment
men_dawa3i_sourouri ; من دواعي سروري ; expression ; dawa3i-sourouri ; - ; tout le plaisir est pour moi
2i3tidar ; إعتدار ; nom ; i3tidar ; - ; excuse
l2i3tidar ; الإعتدار ; nom ; i3tidar ; l.ال.a+2i3tidar.إعتدار.r ; les excuses
bla_2ihana ; بلا إهانة ; expression ; bla-2ihana ; - ; sans vouloir t’offenser
ma_tfhemnich_ghalaT ; ما تفهمنيش غلط ; expression ; ma-tfhemnich-ghalat ; - ; ne te méprends pas
n3am ; نعم ; expression ; n3am ; - ; oui ; comment ?
m2eddeb ; مؤدّب ; adjectif ; m2eddeb ; - ; poli, bien élevé
m2eddba ; مؤدّبة ; adjectif ; m2eddeb ; m2eddb.مؤدّب.r+a.ة.s ; polie, bien élevée
m2eddbin ; مؤدّبين ; adjectif ; m2eddeb ; m2eddb.مؤدّب.r+in.ين.s ; polis, bien élevés
lhla_y5eTTik ; لهلا يخطّيك ; expression ; lhla-y5ettik ; - ; que Dieu te garde
l7sen ; الحسن ; nom ; - ; - ; Lahcen
5adija ; خديجة ; nom ; - ; - ; Khadija
yassin ; ياسين ; nom ; - ; - ; Yassine
derri_Sghir ; درّي صغير ; expression ; - ; - ; un petit enfant
keddabin ; كدّابين ; adjectif ; b1-42-keddab ; keddab.كدّاب.r+in.ين.s ; menteurs
9bel ; قبل ; verbe ; - ; - ; accepte
moumkin ; ممكن ; expression ; a1-14-momkin ; - ; possible : est-ce que tu peux ? est-ce que je peux ?
ma_kansme3ch ; ما كنسمعش ; verbe ; a2-30-sme3 ; - ; je n’entends pas
ma_tt3amelch ; ما تتعاملش ; verbe ; t3amel ; - ; ne traite pas
blaSti ; بلاصتي ; nom ; a1-05-blasa ; blaSt.بلاصت.r+i.ي.o ; ma place
n9ter7 ; نقترح ; verbe ; b1-39-kan9tare7 ; - ; proposer, avec « je »
hDrou ; هضرو ; verbe ; a1-01-hder ; hDr.هضر.r+ou.و.s ; parlez
ma_kangoulhach ; ما كنڭولهاش ; verbe ; b1-38-gal ; - ; je ne le dis pas
ma_kangoulch ; ما كنڭولش ; verbe ; b1-38-gal ; - ; je ne dis pas
kat3amel ; كتعامل ; verbe ; t3amel ; - ; tu traites
kan9edderha ; كنقدّرها ; verbe ; 9edder ; kan.كن.p+9edder.قدّر.r+ha.ها.o ; je l’apprécie
ma_tfehminich_ghalaT ; ما تفهمينيش غلط ; expression ; ma-tfhemnich-ghalat ; - ; ne te méprends pas, à une femme
ma_kaynch_lmouchkil ; ما كاينش المشكل ; expression ; - ; - ; il n’y a pas de problème
3zizi ; عزيزي ; adjectif ; a1-15-3ziz ; 3ziz.عزيز.r+i.ي.o ; mon cher
faTi7a ; فاتحة ; nom ; - ; - ; Fatiha
lay5ellik ; لا يخلّيك ; expression ; a1-14-y5ellik ; - ; s’il te plaît
b_Tari9a ; ب طريقة ; expression ; - ; - ; d’une façon
''')
u.verbe('t3amel','t3amel','تعامل',['traiter (quelqu’un), réagir (avec m3a)'],('b1-42-excuses',1,0),([('tSale7','t3amel'),('tSal7','t3aml')],[('تصالح','تعامل')]),conj(['traite','traites','traite','traitons','traitez','traitent'],'traité','traiter'),'regulier','sentences.csv:7654','La source donne katt3amel, y3amel et l’ordre t3amel ; les autres formes suivent le modèle de tSale7. La personne ou la situation vient après m3a.',[
 "kifach katt3amel m3a nnas? || Comment|1,2 traites-tu| les gens ?",
 "l7sen kayt3amel m3a koulchi b7al b7al. || Lahcen|1,2 traite| tout le monde|4,5 de la même façon.",
 "lmoudir t3amel m3aya mezyan. || Le directeur|1,2 m’a traité| correctement.",
 "3lach katt3amel m3aya hakka? || Pourquoi|1,2 me traites-tu| comme ça ?",
 "nadia t3amlat m3ana b7al l3a2ila. || Nadia|1,2 nous a traités| comme| la famille.",
 "ma_tt3amelch m3ah b7al derri_Sghir! ||0,1 Ne le traite pas| comme| un petit enfant !",
 "ghadi_nt3amel m3a had lmouchkil bou7di. ||0,1 Je vais traiter| ce| problème| tout seul.",
 "ma_kant3amelch m3a keddabin. ||0,1 Je ne traite pas avec| des menteurs."])
u.verbe('9edder','9edder','قدّر',['apprécier, estimer'],('a1-14-telephone',0,0),([('3eyyeT','9edder'),('3eyyT','9eddr')],[('عيّط','قدّر')]),el(conj(['apprécie','apprécies','apprécie','apprécions','appréciez','apprécient'],'apprécié','apprécier')),'regulier','sentences.csv:1382','La source donne kan9edder, y9edder et l’ordre 9edder ; les autres formes suivent le modèle de 3eyyeT. À ne pas confondre avec 9der, « pouvoir » : le d est ici doublé.',[
 "kan9edder hadchi. || J’apprécie| ça.",
 "nadia kat9edder l5edma dyalek. || Nadia| apprécie|3 ton |2travail.",
 "9eddert bezzaf l7tiram dyalou. ||0 J’ai |1beaucoup |0apprécié|3 son |2respect.",
 "ma_kay9eddrouch l5edma dyali. || Ils n’apprécient pas|2 mon |1travail.",
 "wach kat9eddrou l5edma dyalna? || Est-ce que| vous appréciez|3 notre |2travail ?",
 "9edder rasek! ||0,1 Estime-toi à ta juste valeur !",
 "lmoudir ma_9edderch l2afkar dyalna. || Le directeur| n’a pas apprécié|3 nos |2idées.",
 "7na kan9eddrou had l9arar. || Nous,| nous apprécions| cette| décision."])

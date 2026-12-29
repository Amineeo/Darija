import re
from comp import *
u=Unite('b2-67-actualite',('b2-67',)); u.theme='medias'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
N('7oukouma','حكومة','7oukouma','gouvernement','le gouvernement')
N('moubadara','مبادرة','moubadara','initiative','l’initiative')
N('wazir','وزير','wazir','ministre','le ministre')
N('2inti5abat','إنتيخابات','nti5abat','élections','les élections')
N('7ari9','حريق','7ari9','incendie','l’incendie')
N('Da7iya','ضحية','da7iya','victime','la victime')
N('moujrim','مجرم','moujrim','criminel','le criminel')
N('2a7dat','أحداث','2a7dat','événements','les événements')
N('maSdar','مصدر','masdar','source','la source')
N('Sedma','صدمة','sedma','choc','le choc')
N('mihna','مهنة','mihna','profession','la profession')
N('2indar','إندار','2indar','alarme','l’alarme')
u.defs('''
3alami ; عالمي ; adjectif ; 3alami ; - ; mondial
3alamiya ; عالمية ; adjectif ; 3alami ; - ; mondiale
mou2a55aran ; مؤخّراً ; adverbe ; mou2a5aran ; - ; récemment
had_ttawa5ir ; هاد التواخر ; adverbe ; had-ttawa5ir ; - ; ces derniers temps
f_had_ttawa5ir ; ف هاد التواخر ; adverbe ; had-ttawa5ir ; - ; ces derniers temps
ttgal_liya ; تڭال ليّا ; expression ; ttgal-liya ; - ; on m’a dit
ttgal_lik ; تڭال ليك ; expression ; ttgal-liya ; - ; on t’a dit
ttgal_lina ; تڭال لينا ; expression ; ttgal-liya ; - ; on nous a dit
llahou_2a3lem ; الله أعلم ; expression ; llahou-a3lem ; - ; Dieu seul le sait
bidoun_te3li9 ; بدون تعليق ; expression ; bidoun-ta3li9 ; - ; sans commentaire
l_sou2_l7eDD ; لسوء الحضّ ; expression ; l-sou2-l7edd ; - ; par malheur
ytkeffes ; يتكفّس ; verbe ; tkeffes ; - ; empirer, avec « il »
tkeffsat ; تكفّسات ; verbe ; tkeffes ; tkeffs.تكفّس.r+at.ات.s ; elle a empiré
tkeffes ; تكفّس ; verbe ; tkeffes ; - ; il a empiré
moutir_lil2ihtimam ; متير للاهتمام ; expression ; moutir-l-l2ihtimam ; - ; intéressant
moutira_lil2ihtimam ; متيرة للاهتمام ; expression ; moutir-l-l2ihtimam ; - ; intéressante
yassin ; ياسين ; nom ; - ; - ; Yassine
5adija ; خديجة ; nom ; - ; - ; Khadija
l7sen ; الحسن ; nom ; - ; - ; Lahcen
f_l9ahwa ; ف القهوة ; expression ; - ; - ; au café
3inih ; عينيه ; nom ; a1-09-3in ; 3ini.عيني.r+h.ه.o ; ses yeux
3inina ; عينينا ; nom ; a1-09-3in ; 3ini.عيني.r+na.نا.o ; nos yeux
sewweltih ; سوّلتيه ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+ti.تي.s+h.ه.o ; tu lui as demandé
sewweltou ; سوّلتو ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+t.ت.s+ou.و.o ; je lui ai demandé
sewwelna ; سوّلنا ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+na.نا.s ; nous avons demandé
sewwelni ; سوّلني ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+ni.ني.o ; il m’a demandé
sewwlatni ; سوّلاتني ; verbe ; a1-10-sewwel ; sewwl.سوّل.r+at.ات.s+ni.ني.o ; elle m’a demandé
sewweltini ; سوّلتيني ; verbe ; a1-10-sewwel ; sewwel.سوّل.r+ti.تي.s+ni.ني.o ; tu m’as demandé
katjriw ; كتجريو ; verbe ; a2-31-jri ; kat.كت.p+jri.جري.r+w.و.s ; vous courez
ma_3elnou ; ما علنو ; verbe ; 3len ; - ; ils n’ont pas annoncé
kan7eddrek ; كنحدّرك ; verbe ; 7edder ; kan.كن.p+7eddr.حدّر.r+ek.ك.o ; je t’avertis
7eddertek ; حدّرتك ; verbe ; 7edder ; 7edder.حدّر.r+t.ت.s+ek.ك.o ; je t’ai averti
ma_sme3tich ; ما سمعتيش ; verbe ; a2-30-sme3 ; - ; tu n’as pas écouté
S7abek ; صحابك ; nom ; a1-01-sa7eb ; S7ab.صحاب.r+ek.ك.o ; tes amis
ma_7edderna ; ما حدّرنا ; verbe ; 7edder ; - ; ne nous a avertis
9erbou ; قربو ; verbe ; - ; 9erb.قرب.r+ou.و.s ; ils approchent
l7emdou_llah ; الحمد لله ; expression ; - ; - ; Dieu merci
tsala ; تسالا ; verbe ; - ; - ; il est fini
ma_3endi_ma_ngoul ; ما عندي ما نڭول ; expression ; - ; - ; je n’ai rien à dire
3emri ; عمري ; nom ; - ; 3emr.عمر.r+i.ي.o ; mon âge
ma_sme3t ; ما سمعت ; expression ; - ; - ; ce que j’ai entendu
ma_galou ; ما ڭالو ; expression ; - ; - ; ce qu’ils ont dit
ma_fhemna ; ما فهمنا ; expression ; - ; - ; ce que nous avons compris
f_chher ; ف شهر ; expression ; - ; - ; au mois de
ttgalt ; تڭالت ; verbe ; ttgal-liya ; - ; elle a été dite
ttgal ; تڭال ; verbe ; ttgal-liya ; - ; il a été dit
yTle3 ; يطلع ; verbe ; a1-16-tle3 ; y.ي.p+Tle3.طلع.r ; monter, avec « il »
ma_cheft ; ما شفت ; verbe ; a1-02-chaf ; - ; je n’ai (rien) vu
DDa7aya ; الضحايا ; nom ; da7iya ; D.ال.a+Da7aya.ضحايا.r ; les victimes
3awedt ; عاودت ; verbe ; a1-14-3awed ; 3awed.عاود.r+t.ت.s ; j’ai répété
ma_t7er9ouch ; ما تحرقوش ; verbe ; - ; - ; ne brûlez pas
ghadi_tseddou ; غادي تسدّو ; verbe ; a2-21-sedd ; - ; elle va le fermer
ghadi_tsedd ; غادي تسدّ ; verbe ; a2-21-sedd ; - ; elle va fermer
ya_latif ; يا لطيف ; expression ; - ; - ; mon Dieu !
ma_ngoulou ; ما نڭولو ; verbe ; b1-38-gal ; - ; que nous disions
msedded ; مسدّد ; adjectif ; - ; - ; fermé
chaft ; شافت ; verbe ; a1-02-chaf ; chaf.شاف.r+t.ت.s ; elle a vu
kaytkeffes ; كيتكفّس ; verbe ; tkeffes ; kay.كي.p+tkeffes.تكفّس.r ; il empire
katzid ; كتزيد ; verbe ; - ; kat.كت.p+zid.زيد.r ; elle continue à
ttkeffes ; تتكفّس ; verbe ; tkeffes ; t.ت.p+tkeffes.تكفّس.r ; empirer, avec « elle »
moul_l9ahwa ; مول القهوة ; expression ; - ; - ; le patron du café
''')
u.verbe('3len','3len','علن',['annoncer (avec 3la)'],('a2-30-loisirs',0,0),([('sme3','3len'),('sem3','3eln'),('sm3','3ln')],[('سمع','علن')]),el(conj(['annonce','annonces','annonce','annonçons','annoncez','annoncent'],'annoncé','annoncer')),'regulier','sentences.csv:20920','La source donne n3len, t3len et 3len ; les autres formes suivent le modèle de sme3. Mot des informations ; ce qu’on annonce vient après 3la.',[
 "l7oukouma 3elnat 3la moubadara jdida. || Le gouvernement|1,2 a annoncé| une initiative| nouvelle.",
 "lwazir ghadi_y3len 3la l9arar ghedda. || Le ministre|1,2 annoncera| la décision| demain.",
 "fou9ach ghadi_t3len 3la l5bar? || Quand|1,2 vas-tu annoncer| la nouvelle ?",
 "3lent 3la zzwaj dyali! ||0,1 J’ai annoncé|3 mon |2mariage !",
 "mazal ma_3elnou 3la nnata2ij. ||0,1,2 Ils n’ont pas encore annoncé| les résultats.",
 "9anat l2a5bar 3elnat 3la l5bar. || La chaîne| d’infos|2,3 a annoncé| la nouvelle.",
 "7na 3lenna 3la l7efla lbare7. || Nous,|1,2 nous avons annoncé| la fête| hier.",
 "ma_t3lench 3la walou daba! ||0,1 N’annonce| rien| maintenant !"])
u.verbe('7edder','7edder','حدّر',['avertir, mettre en garde (contre, avec men)'],('a1-14-telephone',0,0),([('3eyyeT','7edder'),('3eyyT','7eddr')],[('عيّط','حدّر')]),el(conj(['avertis','avertis','avertit','avertissons','avertissez','avertissent'],'averti','avertir')),'regulier','sentences.csv:2704','La source donne kan7eddrek et n7eddrhoum ; les autres formes suivent le modèle de 3eyyeT. Le danger vient après men. Un d simple : avec D, 7eDDer veut dire « préparer ».',[
 "kan7eddrek, l7out 5ayb! || Je t’avertis,| le poisson| n’est pas bon !",
 "7edderna jjiran men l7ari9. || Nous avons averti| les voisins| de| l’incendie.",
 "7eddertek, w ma_sme3tich liya! || Je t’avais averti,| et|2,3 tu ne m’as pas écouté !",
 "l7oukouma 7eddrat nnas men lberd. || Le gouvernement| a mis en garde| les gens| contre| le froid.",
 "wach 7edderti 5tek? || Est-ce que| tu as averti| ta sœur ?",
 "7edder S7abek! || Avertis| tes amis !",
 "ghadi_n7edder l7sen. || Je vais avertir| Lahcen.",
 "7tta_wa7ed ma_7edderna. || Personne| ne nous a avertis."])

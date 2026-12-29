import re
from comp import *
u=Unite('b2-71-proverbes',('b2-71',)); u.theme='conversation'
N=u.nom
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
ders ; درس ; nom ; ders ; - ; leçon
dders ; الدرس ; nom ; ders ; - ; la leçon
ddrous ; الدروس ; nom ; ders ; - ; les leçons
lli_7fer_chi_7oufra_kayTi7_fiha ; اللي حفر شي حفرة كيطيح فيها ; expression ; 7oufra ; - ; tel est pris qui croyait prendre
lli_bgha_l3sel_ySber_l_9riS_nn7el ; اللي بغا العسل يصبر ل قريص النحل ; expression ; l3sel-n7el ; - ; on n’a rien sans peine
lfemm_lmesdoud_ma_yde5lou_debban ; الفمّ المسدود ما يدخلو دبّان ; expression ; femm-mesdoud ; - ; le silence est d’or
sewwel_lmjerreb_w_ma_tsewwel_Tbib ; سوّل المجرّب و ما تسوّل طبيب ; expression ; sewwel-lmjerreb ; - ; l’expérience vaut mieux que la science
lmjerreb ; المجرّب ; nom ; sewwel-lmjerreb ; - ; celui qui a de l’expérience
dwam_l7al_men_lmou7al ; دوام الحال من المحال ; expression ; dwam-l7al ; - ; rien ne dure toujours
ma_ymkench_t7kem_3la_ktab_men_lghlaf_dyalou ; ما يمكنش تحكم على كتاب من الغلاف ديالو ; expression ; ktab-lghlaf ; - ; il ne faut pas se fier aux apparences
lghlaf ; الغلاف ; nom ; ktab-lghlaf ; - ; la couverture
lhoudou2_lli_kaysbe9_l3aSifa ; الهدوء اللي كيسبق العاصفة ; expression ; houdou2-3asifa ; - ; le calme avant la tempête
l3aSifa ; العاصفة ; nom ; houdou2-3asifa ; - ; la tempête
lhoudou2 ; الهدوء ; nom ; houdou2-3asifa ; - ; le calme
d5oul_l7emmam_machi_b7al_5roujou ; دخول الحمّام ماشي بحال خروجو ; expression ; d5oul-l7emmam ; - ; on n’en sort pas comme on y est entré
Dreb_l7did_ma_7eddou_s5oun ; ضرب الحديد ما حدّو سخون ; expression ; dreb-l7did ; - ; il faut battre le fer tant qu’il est chaud
l7did ; الحديد ; nom ; dreb-l7did ; - ; le fer
de99a_de99a ; دقّة دقّة ; expression ; de99a-de99a ; - ; petit à petit
ma_3emmrek_testeslem ; ما عمّرك تستسلم ; expression ; ma-testeslem ; - ; n’abandonne jamais
ma_3emmrek_testeslmi ; ما عمّرك تستسلمي ; expression ; ma-testeslem ; - ; n’abandonne jamais, à une femme
ma_3emmri_nesteslem ; ما عمّري نستسلم ; expression ; ma-testeslem ; - ; je n’abandonne jamais
tsenna_w_chouf ; تسنّا و شوف ; expression ; tsenna-w-chouf ; - ; attends de voir
tsennay_w_choufi ; تسنّاي و شوفي ; expression ; tsenna-w-chouf ; - ; attends de voir, à une femme
merra_f_ch7al ; مرّة ف شحال ; expression ; merra-f-ch7al ; - ; une fois de temps en temps
dar_l3Sa_f_rrwiDa ; دار العصا ف الرويضة ; expression ; l3sa-f-rrwida ; - ; il a mis des bâtons dans les roues
derti_l3Sa_f_rrwiDa ; درتي العصا ف الرويضة ; expression ; l3sa-f-rrwida ; - ; tu as mis des bâtons dans les roues
ferge3_rremmana ; فرڭع الرمّانة ; expression ; ferge3-remmana ; - ; il a vendu la mèche
ferg3at_rremmana ; فرڭعات الرمّانة ; expression ; ferge3-remmana ; - ; elle a vendu la mèche
ma_tferge3ch_rremmana ; ما تفرڭعش الرمّانة ; expression ; ferge3-remmana ; - ; ne vends pas la mèche
jme3_l_dwayer_zzman ; جمع ل دواير الزمان ; expression ; jme3-dwayer ; - ; mets de côté pour les mauvais jours
ma_ymkench_ykoun_3endek_koulchi ; ما يمكنش يكون عندك كلشي ; expression ; koulchi-3endek ; - ; on ne peut pas tout avoir
ddenya_hanya ; الدنيا هانية ; expression ; ddenya-hanya ; - ; tout va bien
fin_ma_kayn_l7oubb_kayn_l2iman ; فين ما كاين الحبّ كاين الإيمان ; expression ; l7oubb-l2iman ; - ; là où il y a de l’amour, il y a de la foi
l2iman ; الإيمان ; nom ; l7oubb-l2iman ; - ; la foi
labas_3lih ; لاباس عليه ; expression ; labas-3lih ; - ; il a les moyens
labas_3liha ; لاباس عليها ; expression ; labas-3lih ; - ; elle a les moyens
labas_3lihoum ; لاباس عليهم ; expression ; labas-3lih ; - ; ils ont les moyens
l7sen ; الحسن ; nom ; - ; - ; Lahcen
5adija ; خديجة ; nom ; - ; - ; Khadija
yassin ; ياسين ; nom ; - ; - ; Yassine
moulay_7med ; مولاي حمد ; nom ; b2-69-moulay ; - ; Moulay Hmed
ma_7eddi ; ما حدّي ; connecteur ; - ; - ; tant que je suis
ma_7eddek ; ما حدّك ; connecteur ; - ; - ; tant que tu es
ma_7eddou ; ما حدّو ; connecteur ; - ; - ; tant qu’il est
ma_7eddha ; ما حدّها ; connecteur ; - ; - ; tant qu’elle est
ma_7eddna ; ما حدّنا ; connecteur ; - ; - ; tant que nous sommes
ma_7eddkoum ; ما حدّكم ; connecteur ; - ; - ; tant que vous êtes
ma_7eddhoum ; ما حدّهم ; connecteur ; - ; - ; tant qu’ils sont
ma_7edd ; ما حدّ ; connecteur ; - ; - ; tant que
lmatal_kaygoul ; المثل كيڭول ; expression ; b1-60-matal ; - ; le proverbe dit
kaybeyyen ; كيبيّن ; verbe ; - ; - ; il montre
kayfekkerni ; كيفكّرني ; verbe ; b2-65-fekker ; - ; il me rappelle
kay3ni ; كيعني ; verbe ; - ; - ; il veut dire
7mra ; حمرا ; adjectif ; a1-11-7mer ; - ; rouge
ba3ha ; باعها ; verbe ; a2-19-ba3 ; ba3.باع.r+ha.ها.o ; il l’a vendue
bi3ti ; بعتي ; verbe ; a2-19-ba3 ; - ; tu as vendu
ma_dwach ; ما دواش ; verbe ; b1-61-dwa ; - ; il n’a pas parlé
dwa ; دوى ; verbe ; b1-61-dwa ; - ; il a parlé
nchriha ; نشريها ; verbe ; a1-04-chra ; nchri.نشري.r+ha.ها.o ; l’acheter, avec « je »
lisans ; ليصانص ; nom ; - ; - ; l’essence
bla_moutour ; بلا موطور ; expression ; - ; - ; sans moteur
Sberti ; صبرتي ; verbe ; b1-50-sber ; - ; tu as patienté
9ahwtou ; قهوتو ; nom ; a1-03-9ahwa ; 9ahwt.قهوت.r+ou.و.o ; son café
kayketbou ; كيكتبو ; verbe ; a2-28-kteb ; kayketb.كيكتب.r+ou.و.o ; il l’écrit
Telbou ; طلبو ; verbe ; a2-17-tleb ; Telb.طلب.r+ou.و.s ; ils ont demandé
l7sab ; الحساب ; nom ; - ; - ; le compte
kanghleT ; كنغلط ; verbe ; - ; - ; je me trompe
sektou ; سكتو ; verbe ; b1-38-sket ; sekt.سكت.r+ou.و.s ; ils se sont tus
siniti ; سينيتي ; verbe ; b2-66-sina ; - ; tu as signé
ma_sewweltich ; ما سوّلتيش ; verbe ; a1-10-sewwel ; - ; tu n’as pas demandé
chi_wa7ed ; شي واحد ; expression ; - ; - ; quelqu’un
ma_Sbertich ; ما صبرتيش ; verbe ; b1-50-sber ; - ; tu n’as pas patienté
ma_dwa ; ما دوى ; verbe ; b1-61-dwa ; - ; il n’a pas parlé (après « personne »)
dderri ; الدرّي ; nom ; - ; - ; le garçon
7fer ; حفر ; verbe ; 7oufra ; - ; il a creusé
7oufra ; حفرة ; nom ; 7oufra ; - ; un trou
kayTi7ou ; كيطيحو ; verbe ; a1-13-ta7 ; kayTi7.كيطيح.r+ou.و.s ; ils tombent
ma_ghadich_n5rej ; ما غاديش نخرج ; verbe ; a1-13-5rej ; - ; je ne sortirai pas
ghadi_ntsenna ; غادي نتسنّا ; verbe ; a1-14-tsenna ; - ; j’attendrai
ghadi_nSaweb ; غادي نصاوب ; verbe ; - ; - ; je vais réparer
ghadi_n7bes ; غادي نحبس ; verbe ; - ; - ; je vais arrêter
S3ibin ; صعيبين ; adjectif ; a2-26-s3ib ; S3ib.صعيب.r+in.ين.s ; difficiles
yDe7ek ; يضحك ; verbe ; b1-51-d7ek ; - ; rire, avec « il »
glsou ; ڭلسو ; verbe ; a2-18-gles ; gls.ڭلس.r+ou.و.s ; asseyez-vous
kant3ellemha ; كنتعلّمها ; verbe ; a2-26-t3ellem ; kant3ellem.كنتعلّم.r+ha.ها.o ; je l’apprends
t3ellemtih ; تعلّمتيه ; verbe ; a2-26-t3ellem ; t3ellemti.تعلّمتي.r+h.ه.o ; tu l’as appris
mennha ; منّها ; preposition ; - ; - ; par elle, par là
te9der ; تقدر ; verbe ; b1-40-9der ; - ; tu peux
SS7i7 ; الصحيح ; adjectif ; - ; - ; le bon, le correct
9tira7 ; اقتراح ; nom ; b2-66-9tira7 ; - ; une proposition, un conseil
ntmennaw ; نتمنّاو ; verbe ; - ; - ; espérons
ma_t3emmerch ; ما تعمّرش ; verbe ; a2-33-3emmer ; - ; ne remplis pas
dirha ; ديرها ; verbe ; a1-01-dar ; dir.دير.r+ha.ها.o ; fais-le
ySber ; يصبر ; verbe ; b1-50-sber ; - ; supporte, avec « il »
9riS ; قريص ; nom ; - ; - ; la piqûre de
nn7el ; النحل ; nom ; - ; - ; les abeilles
SSghir ; الصغير ; adjectif ; - ; - ; le petit
3emmrek_testeslem ; عمّرك تستسلم ; expression ; ma-testeslem ; - ; n’abandonne jamais
3emmrek_testeslmi ; عمّرك تستسلمي ; expression ; ma-testeslem ; - ; n’abandonne jamais, à une femme
ma_y9der ; ما يقدر ; verbe ; b1-40-9der ; - ; il ne peut (après « personne »)
bi3t ; بعت ; verbe ; a2-19-ba3 ; - ; j’ai vendu
''')
u.verbe('7kem','7kem','حكم',['juger (quelqu’un ou quelque chose, avec 3la)'],('a2-30-loisirs',0,0),([('sme3','7kem'),('sem3','7ekm'),('sm3','7km')],[('سمع','حكم')]),conj(['juge','juges','juge','jugeons','jugez','jugent'],'jugé','juger'),'regulier','sentences.csv:9563','La source donne t7kem ; les autres formes suivent le modèle de sme3. 7kem veut aussi dire « gouverner ».',[
 "ma_t7kemch 3liya daba! ||0,1 Ne me juge pas| maintenant !",
 "3lach kat7kem 3la nnas? || Pourquoi|1,2 juges-tu| les gens ?",
 "l7sen 7kem 3la yassin dghya. || Lahcen|1,2 a jugé| Yassine| vite.",
 "7na ma_7kemnach 3lik. || Nous,|1,2 nous ne t’avons pas jugé.",
 "nnas kay7ekmou 3la lghlaf. || Les gens|1,2 jugent sur| la couverture.",
 "ghadi_n7kem 3la lmakla men_be3d. ||0,1 Je jugerai| le repas| après.",
 "7tta_wa7ed ma_y9der y7kem 3lik. || Personne| ne peut|2,3 te juger.",
 "chouf mezyan, w men_be3d 7kem. || Regarde| bien,| et| après,| juge."])
u.verbe('sbe9','sbe9','سبق',['devancer, arriver avant'],('a2-31-sport',0,0),([('rbe7','sbe9'),('reb7','seb9')],[('ربح','سبق')]),conj(['devance','devances','devance','devançons','devancez','devancent'],'devancé','devancer'),'regulier','sentences.csv:9564','La source donne kaysbe9 ; les autres formes suivent le modèle de rbe7. Avec un pronom : sbe9ni, « il est arrivé avant moi ».',[
 "adam sbe9 koulchi l l9ahwa. || Adam| a devancé| tout le monde| au| café.",
 "sbe9t yassin b d9i9a. || J’ai devancé| Yassine| d’| une minute.",
 "ma_tsbe9ch nnas f SSeff. || Ne devance pas| les gens| dans| la file.",
 "ghadi_nsbe9 chchta l ddar! || Je vais devancer| la pluie| à| la maison !",
 "5adija dima katsbe9 l7sen. || Khadija|2 devance |1toujours| Lahcen.",
 "sbe9 nta, ana ghadi_ntsenna. ||1 Toi, |0passe devant ;|2 moi,| j’attendrai.",
 "ddrari seb9ou lwalidin l lb7er. || Les enfants| ont devancé| les parents| à| la mer.",
 "wach sbe9ti TToubis? || Est-ce que| tu as devancé| le bus ?"])

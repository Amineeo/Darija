from comp import *
u=Unite('b1-62-bilan',('b1-62',)); u.theme='bilan'
N=u.nom
N('bdaya','بداية','bdaya','début','le début')
N('maDi','ماضي','madi','passé','le passé')
N('joumla','جملة','joumla','phrase','la phrase')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
a5iran ; أخيراً ; adverbe ; a5iran ; - ; enfin
dakchi_3lach ; داكشي علاش ; connecteur ; dakchi-3lach ; - ; c’est pour ça que
men_wa7ed_nna7ya ; من واحد الناحية ; connecteur ; men-wa7ed-nna7ya ; - ; d’un côté
men_nna7ya_lou5ra ; من الناحية الخرى ; connecteur ; men-wa7ed-nna7ya ; - ; de l’autre côté
beddelt_ra2yi ; بدّلت رأيي ; expression ; beddelt-ra2yi ; - ; j’ai changé d’avis
beddelti_ra2yek ; بدّلتي رأيك ; expression ; beddelt-ra2yi ; - ; tu as changé d’avis
ma_beddeltch_ra2yi ; ما بدّلتش رأيي ; expression ; beddelt-ra2yi ; - ; je n’ai pas changé d’avis
awwel_merra ; أوّل مرّة ; expression ; awwel-merra ; - ; la première fois
kifma_bghiti ; كيفما بغيتي ; expression ; kifma-bghiti ; - ; comme tu veux
kifma_kat3ref ; كيفما كتعرف ; expression ; kifma-kat3ref ; - ; comme tu sais
kifma_kat3erfou ; كيفما كتعرفو ; expression ; kifma-kat3ref ; - ; comme vous savez
kifma_kat3erfi ; كيفما كتعرفي ; expression ; kifma-kat3ref ; - ; comme tu sais (à une femme)
3la_l2a9all ; على الأقلّ ; adverbe ; 3la-l2a9all ; - ; au moins
ndemti ; ندمتي ; verbe ; b1-40-ndemt ; ndem.ندم.r+ti.تي.s ; tu as regretté
ma_ndemtch ; ما ندمتش ; verbe ; b1-40-ndemt ; - ; je n’ai pas regretté
ghandem ; غندم ; verbe ; b1-40-ndemt ; ghan.غن.p+dem.دم.r ; je vais regretter
bsbabek ; بسبابك ; expression ; bsbabek ; - ; grâce à toi, à cause de toi
bsbabou ; بسبابو ; expression ; bsbabek ; - ; à cause de lui, grâce à lui
bsbabkoum ; بسبابكم ; expression ; bsbabek ; - ; grâce à vous, à cause de vous
bsbab ; بسباب ; preposition ; bsbabek ; - ; à cause de, grâce à
kayfta5er ; كيفتاخر ; verbe ; kayfta5er ; kay.كي.p+fta5er.فتاخر.r ; il est fier
kanfta5er ; كنفتاخر ; verbe ; kayfta5er ; kan.كن.p+fta5er.فتاخر.r ; je suis fier
katfta5er ; كتفتاخر ; verbe ; kayfta5er ; kat.كت.p+fta5er.فتاخر.r ; tu es fier
kan7ess_b7ala ; كنحسّ بحالا ; expression ; kan7ess-b7ala ; - ; j’ai l’impression que
ma_nTewwelch_3lik ; ما نطوّلش عليك ; expression ; ma-ntewwelch-3lik ; - ; je ne vais pas être long
ma_nTewwelch_3likoum ; ما نطوّلش عليكم ; expression ; ma-ntewwelch-3lik ; - ; je ne vais pas être long (à plusieurs)
men_llewwel_l_lle5er ; من اللوّل للّخر ; expression ; men-lewwel-l-le5er ; - ; du début à la fin
l7aSoul ; الحاصول ; adverbe ; l7asoul ; - ; bref, en fin de compte
ma_sa5ich_bik ; ما ساخيش بيك ; expression ; ma-sa5ich-bik ; - ; je n’ai pas envie de te quitter
ma_sa5yach_bik ; ما ساخياش بيك ; expression ; ma-sa5ich-bik ; - ; je n’ai pas envie de te quitter (dit par une femme)
ma_sa5ich_bikoum ; ما ساخيش بيكم ; expression ; ma-sa5ich-bik ; - ; je n’ai pas envie de vous quitter
ma_sa5yinch_bik ; ما ساخيينش بيك ; expression ; ma-sa5ich-bik ; - ; nous n’avons pas envie de te quitter
ma_3emmerni_ma_nensa ; ما عمّرني ما ننسى ; expression ; b1-37-3emmri-ma-nensa ; - ; je n’oublierai jamais
ma_3emmri_ma_nensa ; ما عمّري ما ننسى ; expression ; b1-37-3emmri-ma-nensa ; - ; je n’oublierai jamais
kifma_wa3dtek ; كيفما واعدتك ; expression ; kifma-wa3dtek ; - ; comme je te l’ai promis
lli_ban_lik ; اللي بان ليك ; expression ; lli-ban-lik ; - ; comme bon te semble
lmerra_jjaya ; المرّة الجاية ; expression ; lmerra-jjaya ; - ; la prochaine fois
ma_fesserti ; ما فسّرتي ; verbe ; fesser ; - ; tu n’as… expliqué
lme3na ; المعنى ; nom ; - ; l.ال.a+me3na.معنى.r ; le sens
ddrous ; الدروس ; nom ; a2-29-ders ; d.ال.a+drous.دروس.r ; les leçons
3awedti ; عاودتي ; verbe ; a1-14-3awed ; 3awed.عاود.r+ti.تي.s ; tu as raconté
Sef7a ; صفحة ; nom ; - ; - ; une page
bnatou ; بناتو ; nom ; a1-02-bent ; bnat.بنات.r+ou.و.o ; ses filles
9iSStek ; قصّتك ; nom ; a2-18-9issa ; 9iSSt.قصّت.r+ek.ك.o ; ton histoire
kaytlef ; كيتلف ; verbe ; a1-10-tleft ; kay.كي.p+tlef.تلف.r ; il se perd
kansewwlou ; كنسوّلو ; verbe ; a1-10-sewwel ; kan.كن.p+sewwl.سوّل.r+ou.و.s ; nous demandons
katt3ellem ; كتتعلّم ; verbe ; a2-26-t3ellem ; kat.كت.p+t3ellem.تعلّم.r ; tu apprends
ma_kanfhem ; ما كنفهم ; verbe ; a2-29-fhem ; - ; je ne comprends… (avec walou)
dda ; دّا ; verbe ; - ; - ; il a emporté
l9dim ; القديم ; adjectif ; a1-07-9dim ; l.ال.a+9dim.قديم.r ; l’ancien, le vieux
dwaw ; دواو ; verbe ; b1-61-dwa ; dwa.دوا.r+w.و.s ; ils ont parlé
lmdoun ; المدون ; nom ; a1-05-mdina ; l.ال.a+mdoun.مدون.r ; les villes
wSlou ; وصلو ; verbe ; a1-05-wselna ; wSl.وصل.r+ou.و.s ; ils sont arrivés
ma_l9iti ; ما لقيتي ; verbe ; a2-18-l9it ; - ; tu n’as… trouvé
ghadi_trje3 ; غادي ترجع ; verbe ; a2-18-rje3 ; - ; tu vas revenir
TTerbouch ; الطربوش ; nom ; b1-49-terbouch ; T.ال.a+Terbouch.طربوش.r ; le chapeau
b7alha ; بحالها ; preposition ; a1-15-b7al ; b7al.بحال.r+ha.ها.o ; comme elle
agadir ; أڭادير ; nom ; - ; - ; Agadir
SSwira ; الصويرة ; nom ; - ; - ; Essaouira
fas ; فاس ; nom ; - ; - ; Fès
rrbaT ; الرباط ; nom ; - ; - ; Rabat
Tanja ; طنجة ; nom ; - ; - ; Tanger
merrakech ; مرّاكش ; nom ; - ; - ; Marrakech
''')
u.verbe('fesser','fesser','فسّر',['expliquer'],('a1-14-telephone',0,0),([('3eyyeT','fesser'),('3eyyT','fessr')],[('عيّط','فسّر')]),el(conj(['explique','expliques','explique','expliquons','expliquez','expliquent'],'expliqué','expliquer')),'regulier','sentences.csv:16231','La source donne fesser, nfesser et tfesser ; les autres formes suivent le modèle de 3eyyeT. Un peu plus soigné que chre7 et fehhem. La personne se place après, avec l : fesser{explique#verbe@b1-62-fesser} liya.',[
 "fesser{explique#verbe@b1-62-fesser} liya, 3afak. ||0,1 Explique-moi,| s’il te plaît.",
 "daba ghadi_nfesser lik koulchi. || Maintenant,|1,2,3 je vais tout t’expliquer.",
 "l2oustad fesser dders mezyan. || Le professeur|1,3 a bien expliqué|2 la leçon.",
 "ma_fesserti walou! ||0 Tu n’as| rien |0expliqué !",
 "3lach ma_katfesserch bchwiya? || Pourquoi| n’expliques-tu pas| lentement ?",
 "salma fessrat liya lme3na. || Salma|1,2 m’a expliqué| le sens.",
 "wach t9der tfesser liya had lkelma? || Est-ce que| tu peux|2,3 m’expliquer| ce| mot ?",
 "7na kanfessrou lih, w houwa na3es! || Nous,|1,2 nous lui expliquons,| et| lui,| il dort !"])
u.verbe('le55es','le55eS','لخّص',['résumer'],('a1-14-telephone',0,0),([('3eyyeT','le55eS'),('3eyyT','le55S')],[('عيّط','لخّص')]),conj(['résume','résumes','résume','résumons','résumez','résument'],'résumé','résumer'),'regulier','sentences.csv:12377','La source donne le55eS et nle55eS ; les autres formes suivent le modèle de 3eyyeT. Mot soigné, courant à l’école et au travail.',[
 "le55eS{résume#verbe@b1-62-le55es} liya lfilm. ||0,1 Résume-moi| le film.",
 "ghadi_nle55eS lik lktab f joumla. ||0,1 Je vais te résumer| le livre| en| une phrase.",
 "nadia le55Sat lijtima3. || Nadia| a résumé| la réunion.",
 "dima kanle55eS dderS 9bel limti7an. ||1 Je résume |0toujours| la leçon| avant| l’examen." if 0 else "dima kanle55eS ddrous. ||1 Je résume |0toujours| les leçons.",
 "ma_le55eStich, 3awedti koulchi! || Tu n’as pas résumé,|1,2 tu as tout raconté !",
 "le55eSna te9rir f Sef7a we7da. || Nous avons résumé| un rapport| en|4 une |3page.",
 "wach t9der tle55eS liya l9iSSa? || Est-ce que| tu peux|2,3 me résumer| l’histoire ?",
 "ma_le55eStch lfilm mezyan. || Je n’ai pas|2 bien |0résumé|1 le film."])

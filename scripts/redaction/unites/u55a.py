import re
from comp import *
u=Unite('b1-55-sante',('b1-55',)); u.theme='sante'
N=u.nom
N('merD','مرض','merd','maladie','la maladie')
N('3ilaj','علاج','3ilaj','traitement','le traitement')
N('2a3raD','أعراض','2a3rad','symptômes','les symptômes')
N('TanSyou','طانصيو','tansyou','tension','la tension')
N('Dersa','ضرسة','dersa','dent du fond','la dent du fond')
N('7ebba','حبّة','7ebba','comprimé','le comprimé')
N('3Dem','عظم','3dem','os','l’os')
N('jism','جسم','jism','corps','le corps')
N('jelba','جلبة','jelba','vaccin','le vaccin')
N('skanir','سكانير','skanir','scanner','le scanner')
N('faSma','فاصمة','fasma','pansement','le pansement')
N('3oukkaz','عكّاز','3oukkaz','canne, béquille','la canne, la béquille')
N('9eTra','قطرة','9etra','goutte','la goutte')
N('mikroub','ميكروب','mikroub','microbe','le microbe')
u.defs('''
mriD_b_ssekkar ; مريض بالسكّر ; expression ; mrid-b-sekkar ; - ; diabétique
Tbib_ssnan ; طبيب السنان ; expression ; tbib-snan ; - ; dentiste
ma_ykoun_bas ; ما يكون باس ; expression ; ma-ykoun-bas ; - ; j’espère que ce n’est rien
n9Te3_lgarrou ; نقطع الڭارّو ; expression ; n9te3-lgarrou ; - ; arrêter de fumer, avec « je »
3la_rri9 ; على الريق ; expression ; 3la-rri9 ; - ; à jeun
telt_merrat ; تلت مرّات ; expression ; a1-09-merra ; - ; trois fois
tlata_d_lmerrat ; تلاتة د المرّات ; expression ; a1-09-merra ; - ; trois fois
menfou5 ; منفوخ ; adjectif ; menfou5 ; - ; enflé
menfou5a ; منفوخة ; adjectif ; menfou5 ; menfou5.منفوخ.r+a.ة.s ; enflée
menfou5in ; منفوخين ; adjectif ; menfou5 ; menfou5.منفوخ.r+in.ين.s ; enflés
mtabe3 ; متابع ; adjectif ; mtabe3 ; - ; qui suit un traitement
Si77i ; صحّي ; adjectif ; si77i ; - ; sain
Si77iya ; صحّية ; adjectif ; si77i ; Si77i.صحّي.r+ya.ة.s ; saine
r9i9 ; رقيق ; adjectif ; r9i9 ; - ; maigre
r9i9a ; رقيقة ; adjectif ; r9i9 ; r9i9.رقيق.r+a.ة.s ; maigre, au féminin
D3afit ; ضعافيت ; verbe ; d3afit ; D3af.ضعاف.r+it.يت.s ; j’ai maigri
D3af ; ضعاف ; verbe ; d3afit ; - ; il a maigri
kay7ekkni ; كيحكّني ; verbe ; kay7ekkni ; kay.كي.p+7ekk.حكّ.r+ni.ني.o ; ça me démange
kantwejje3 ; كنتوجّع ; verbe ; kantwejje3 ; kan.كن.p+twejje3.توجّع.r ; je souffre
kay3di ; كيعدي ; verbe ; kay3di ; kay.كي.p+3di.عدي.r ; il est contagieux
ma_kay3dich ; ما كيعديش ; verbe ; kay3di ; - ; il n’est pas contagieux
t7essen ; تحسّن ; verbe ; t7essen ; - ; il s’est amélioré
t7essnat ; تحسّنات ; verbe ; t7essen ; t7essn.تحسّن.r+at.ات.s ; elle s’est améliorée
lasourans ; لاسورانس ; nom ; lasourans ; - ; une assurance
lmikroubat ; الميكروبات ; nom ; mikroub ; l.ال.a+mikroub.ميكروب.r+at.ات.s ; les microbes
9eTrat ; قطرات ; nom ; 9etra ; 9eTr.قطر.r+at.ات.s ; gouttes
l7ebbat ; الحبّات ; nom ; 7ebba ; l.ال.a+7ebb.حبّ.r+at.ات.s ; les comprimés
Dersti ; ضرستي ; nom ; dersa ; Derst.ضرست.r+i.ي.o ; ma dent
9renfel ; قرنفل ; nom ; - ; - ; du clou de girofle
l9renfel ; القرنفل ; nom ; - ; l.ال.a+9renfel.قرنفل.r ; le clou de girofle
lklinik ; الكلينيك ; nom ; a2-23-klinik ; l.ال.a+klinik.كلينيك.r ; la clinique
l3in ; العين ; nom ; a1-09-3in ; l.ال.a+3in.عين.r ; l’œil
Tal3a ; طالعة ; adjectif ; b1-45-tale3 ; Tal3.طالع.r+a.ة.s ; élevée
Tal3in ; طالعين ; adjectif ; b1-45-tale3 ; Tal3.طالع.r+in.ين.s ; élevés
ma_t7besch ; ما تحبسش ; verbe ; b1-41-7bes ; - ; n’arrête pas
kaychoufni ; كيشوفني ; verbe ; a1-02-chaf ; kay.كي.p+chouf.شوف.r+ni.ني.o ; il me voit
ma_brit ; ما بريت ; verbe ; bra ; - ; je ne suis pas guéri
9blou ; قبلو ; preposition ; a1-12-9bel ; 9bl.قبل.P+ou.و.o ; avant lui
kaytmechcha ; كيتمشّا ; verbe ; a1-12-kantmechcha ; kay.كي.p+tmechcha.تمشّا.r ; il marche
katmechcha ; كتمشّا ; verbe ; a1-12-kantmechcha ; ka.ك.p+tmechcha.تمشّا.r ; tu marches
gal_lik ; ڭال ليك ; verbe ; a2-18-gal-liya ; - ; il t’a dit
ma_britch ; ما بريتش ; verbe ; bra ; - ; je ne suis pas guéri
ma_mazalch ; ما مازالش ; adverbe ; - ; - ; forme à éviter
ma_nakoulch ; ما ناكلش ; verbe ; a1-04-kla ; - ; ne pas manger, avec « je »
ytmechcha ; يتمشّا ; verbe ; a1-12-kantmechcha ; y.ي.p+tmechcha.تمشّا.r ; marcher, avec « il »
ntmechcha ; نتمشّا ; verbe ; a1-12-kantmechcha ; n.ن.p+tmechcha.تمشّا.r ; marcher, avec « je »
ntsenna ; نتسنّا ; verbe ; a1-14-tsenna ; n.ن.p+tsenna.تسنّا.r ; attendre, avec « je »
gal_lina ; ڭال لينا ; verbe ; b1-38-gal ; - ; il nous a dit
gal_liha ; ڭال ليها ; verbe ; b1-38-gal ; - ; il lui a dit, à elle
ma_n5afouch ; ما نخافوش ; verbe ; a2-18-5eft ; - ; ne pas avoir peur, avec « nous »
kat5ebbiha ; كتخبّيها ; verbe ; b1-38-5ebba ; kat.كت.p+5ebbi.خبّي.r+ha.ها.o ; elle la cache
smiytha ; سميتها ; nom ; a1-01-smiya ; smiyt.سميت.r+ha.ها.o ; son nom, à elle
zahra ; زهرة ; nom ; - ; - ; Zahra
brahim ; براهيم ; nom ; - ; - ; Brahim
dawatni ; داواتني ; verbe ; dawa ; daw.داو.r+at.ات.s+ni.ني.o ; elle m’a soigné
ghadi_ydawini ; غادي يداويني ; verbe ; dawa ; - ; il va me soigner
ma_tgoulhach ; ما تڭولهاش ; verbe ; b1-38-gal ; - ; ne le dis pas
ssi ; السي ; nom ; - ; - ; Si, Monsieur
yne99eS ; ينقّص ; verbe ; a1-04-n9es ; y.ي.p+ne99eS.نقّص.r ; réduire, avec « il »
yekmi ; يكمي ; verbe ; a2-23-kankmi ; y.ي.p+ekmi.كمي.r ; fumer, avec « il »
nekmi ; نكمي ; verbe ; a2-23-kankmi ; n.ن.p+ekmi.كمي.r ; fumer, avec « je »
ma_nekmich ; ما نكميش ; verbe ; a2-23-kankmi ; - ; ne pas fumer, avec « je »
ma_nb9ach ; ما نبقاش ; verbe ; b1-40-b9a ; - ; ne plus, avec « je »
douktour ; دكتور ; nom ; - ; - ; docteur
ma_yb9ach ; ما يبقاش ; verbe ; b1-40-b9a ; - ; ne plus, avec « il »
SSwira ; الصويرة ; nom ; - ; - ; Essaouira
ma_ydir ; ما يدير ; verbe ; a1-01-dar ; - ; rien à faire
kana5dou ; كناخدو ; verbe ; a1-09-5da ; kan.كن.p+a5d.اخد.r+ou.و.o ; je le prends
kata5dou ; كتاخدو ; verbe ; a1-09-5da ; kat.كت.p+a5d.اخد.r+ou.و.o ; tu le prends
ta5dou ; تاخدو ; verbe ; a1-09-5da ; t.ت.p+a5d.اخد.r+ou.و.o ; le prendre, avec « tu »
5oudou ; خودو ; verbe ; a1-09-5da ; 5oud.خود.r+ou.و.o ; prends-le
therrsat ; تهرّسات ; verbe ; a2-35-therres ; therrs.تهرّس.r+at.ات.s ; elle s’est cassée
''')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
def etre(pres,part,inf):
    P={'1s':0,'2sm':1,'2sf':1,'3sm':2,'3sf':2,'1p':3,'2p':4,'3p':5}
    ET=['suis','es','est','sommes','êtes','sont']; b=conj(pres,part,inf); S={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    def g(t,p,pol):
        if t!='passe': return b(t,p,pol)
        x=part+('e' if p in('2sf','3sf') else 's' if p in('1p','2p','3p') else ''); e=ET[P[p]]
        if pol=='negatif': return f"{S[p]} {'n’' if e[0] in 'eê' else 'ne '}{e} pas {x}"
        return f"{S[p]} {e} {x}"
    return g
u.verbe('bra','bra','برا',['guérir (être guéri)'],('b1-40-hypotheses',1,0),([('b9','br')],[('بق','بر')]),etre(['guéris','guéris','guérit','guérissons','guérissez','guérissent'],'guéri','guérir'),'defectueux','sentences.csv:33575','La source donne « daba yebra ». Se dit de la personne et de la blessure. À ne pas confondre avec dawa, « soigner ».',[
 "baba bra, l7emdoullah. || Mon père| est guéri,| Dieu merci.",
 "ma_britch, 5aSSni nrje3 3end TTbib. || Je ne suis pas guéri,| je dois| retourner| chez| le médecin.",
 "wach briti men lberd? || Est-ce que| tu es guéri| du| rhume ?",
 "jjer7a brat b had lpoumada. || La blessure| a guéri| avec| cette| pommade.",
 "kemmel ddwa, w ghadi_tbra dghya. || Continue| le médicament,| et| tu vas guérir| vite.",
 "had lmerD ma_kaybrach bla dwa. || Cette| maladie| ne guérit pas| sans| médicament.",
 "wladi braw, w daba ana lli mriD! || Mes enfants| sont guéris,| et| maintenant,| c’est moi| qui| suis malade !",
 "5oud_ra7tek 7ta tbra. || Prends ton temps| jusqu’à ce que| tu guérisses."])
v=u.verbes[-1]; v['temps_absents']=[{'temps':'imperatif','raison':'On n’ordonne pas de guérir. Pour le souhaiter : lah ychafik.'}]; v['formes']=[f for f in v['formes'] if f['temps']!='imperatif']
u.verbe('dawa','dawa','داوى',['soigner'],('a1-06-heure',0,0),([('sal','daw')],[('سالات','داوات'),('سالاو','داواو'),('سالاش','داواش'),('سالا','داوى'),('سال','داو')]),el(conj(['soigne','soignes','soigne','soignons','soignez','soignent'],'soigné','soigner')),'defectueux','sentences.csv:19781','Avec ras : dawa rasou, « il s’est soigné tout seul ».',[
 "had TTbib kaydawi weldi. || Ce| médecin| soigne| mon fils.",
 "jedda dawat rasha b l9renfel. || Ma grand-mère| s’est soignée|2 toute seule| avec| du clou de girofle.",
 "ma_tdawich rasek bou7dek, sir 3end TTbib. || Ne te soigne pas|1,2 tout seul,| va| chez| le médecin.",
 "chkoun dawa jjer7a dyalek? || Qui| a soigné|3 ta |2blessure ?",
 "had lklinik kaydawiw fiha ga3 nnas. ||0,1 Dans cette clinique,|2 on soigne |-|4 tout| le monde.",
 "ghadi_ndawi Dersti ghedda. || Je vais soigner| ma dent| demain.",
 "dawi jjer7a SSghira b lma w SSaboun. || Soigne| la |2petite |1blessure|3 avec| de l’eau| et| du savon.",
 "dawina lmech dyal jjiran. || Nous avons soigné| le chat| des| voisins."])

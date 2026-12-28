from comp import *
u=Unite('b1-41-conseils',('b1-41',)); u.theme='conseils'
N=u.nom
N('mes2ala','مسألة','mes2ala','question, affaire','l’affaire')
N('lista','ليستة','lista','liste','la liste')
N('fayda','فايدة','fayda','utilité','l’utilité')
u.defs('''
7sen_lik ; حسن ليك ; expression ; 7sen-lik ; - ; tu ferais mieux de
7sen_liya ; حسن ليا ; expression ; 7sen-lik ; - ; je ferais mieux de
7sen_lina ; حسن لينا ; expression ; 7sen-lik ; - ; nous ferions mieux de
7sen_likoum ; حسن ليكوم ; expression ; 7sen-lik ; - ; vous feriez mieux de
7sen_liha ; حسن ليها ; expression ; 7sen-lik ; - ; elle ferait mieux de
7sen_lih ; حسن ليه ; expression ; 7sen-lik ; - ; il ferait mieux de
kannSe7 ; كننصح ; verbe ; kannse7 ; kan.كن.p+nSe7.نصح.r ; je conseille
kannSe7ek ; كننصحك ; verbe ; kannse7 ; kan.كن.p+nSe7.نصح.r+ek.ك.o ; je te conseille
kaynSe7ni ; كينصحني ; verbe ; kannse7 ; kay.كي.p+nSe7.نصح.r+ni.ني.o ; il me conseille
katnSe7ni ; كتنصحني ; verbe ; kannse7 ; kat.كت.p+nSe7.نصح.r+ni.ني.o ; tu me conseilles
nSe7ni ; نصحني ; verbe ; kannse7 ; nSe7.نصح.r+ni.ني.o ; il m’a conseillé
mchToun ; مشطون ; adjectif ; mchtoun ; - ; préoccupé
mchTouna ; مشطونة ; adjectif ; mchtoun ; mchToun.مشطون.r+a.ة.s ; préoccupée
7ayer ; حاير ; adjectif ; 7ayer ; - ; perplexe, qui hésite
7ayra ; حايرة ; adjectif ; 7ayer ; 7ayr.حاير.r+a.ة.s ; perplexe, au féminin
Sari7 ; صريح ; adjectif ; sari7 ; - ; franc
Sari7a ; صريحة ; adjectif ; sari7 ; Sari7.صريح.r+a.ة.s ; franche
koun_hani ; كون هاني ; expression ; koun-hani ; - ; sois tranquille
kouni_hanya ; كوني هانية ; expression ; koun-hani ; - ; sois tranquille, à une femme
ma_thezzch_lhemm ; ما تهزّش الهمّ ; expression ; ma-thezzch-lhemm ; - ; ne te fais pas de souci
ma_thezzich_lhemm ; ما تهزّيش الهمّ ; expression ; ma-thezzch-lhemm ; - ; ne te fais pas de souci, à une femme
thezz_lhemm ; تهزّ الهمّ ; expression ; ma-thezzch-lhemm ; - ; te faire du souci
ma_t9elle9ch ; ما تقلّقش ; verbe ; ma-t9elle9ch ; - ; ne t’inquiète pas
ma_t9ell9ich ; ما تقلّقيش ; verbe ; ma-t9elle9ch ; - ; ne t’inquiète pas, à une femme
yt9elle9 ; يتقلّق ; verbe ; ma-t9elle9ch ; y.ي.p+t9elle9.تقلّق.r ; se fâcher, avec « il »
thedden ; تهدّن ; verbe ; thedden ; - ; calme-toi
theddni ; تهدّني ; verbe ; thedden ; theddn.تهدّن.r+i.ي.s ; calme-toi, à une femme
theddnou ; تهدّنو ; verbe ; thedden ; theddn.تهدّن.r+ou.و.s ; calmez-vous
tthedden ; تتهدّن ; verbe ; thedden ; t.ت.p+thedden.تهدّن.r ; te calmer
houwa_hadak ; هو هداك ; expression ; houwa-hadak ; - ; parfait, comme il faut
ma_kayn_lach ; ما كاين لاش ; expression ; ma-kayn-lach ; - ; il n’y a pas de raison de
7bes ; حبس ; verbe ; 7bes ; - ; arrête
7ebsi ; حبسي ; verbe ; 7bes ; 7ebs.حبس.r+i.ي.s ; arrête, à une femme
t7bes ; تحبس ; verbe ; 7bes ; t.ت.p+7bes.حبس.r ; arrêter, avec « tu »
n7bes ; نحبس ; verbe ; 7bes ; n.ن.p+7bes.حبس.r ; arrêter, avec « je »
7best ; حبست ; verbe ; 7bes ; 7bes.حبس.r+t.ت.s ; j’ai arrêté
9ellel ; قلّل ; verbe ; 9ellel ; - ; réduis
t9ellel ; تقلّل ; verbe ; 9ellel ; t.ت.p+9ellel.قلّل.r ; réduire, avec « tu »
n9ellel ; نقلّل ; verbe ; 9ellel ; n.ن.p+9ellel.قلّل.r ; réduire, avec « je »
9ellelt ; قلّلت ; verbe ; 9ellel ; 9ellel.قلّل.r+t.ت.s ; j’ai réduit
tfekk ; تفكّ ; verbe ; tfekk ; - ; débarrasse-toi
ntfekk ; نتفكّ ; verbe ; tfekk ; n.ن.p+tfekk.تفكّ.r ; me débarrasser
ttfekk ; تتفكّ ; verbe ; tfekk ; t.ت.p+tfekk.تفكّ.r ; te débarrasser
tfekkit ; تفكّيت ; verbe ; tfekk ; tfekki.تفكّي.r+t.ت.s ; je me suis débarrassé
moujoud ; موجود ; adjectif ; - ; - ; prêt, disponible
TToubisat ; الطوبيسات ; nom ; - ; - ; les bus
wa7d_lista ; واحد الليستة ; nom ; lista ; - ; une liste
bach_tneDDem ; باش تنظّم ; verbe ; neddem ; - ; pour organiser
llil ; الليل ; nom ; a1-06-lil ; - ; la nuit, le soir
neDDem ; نظّم ; verbe ; neddem ; - ; organise
tneDDem ; تنظّم ; verbe ; neddem ; t.ت.p+neDDem.نظّم.r ; organiser, avec « tu »
nneDDem ; ننظّم ; verbe ; neddem ; n.ن.p+neDDem.نظّم.r ; organiser, avec « je »
kantfada ; كنتفادا ; verbe ; kantfada ; kan.كن.p+tfada.تفادا.r ; j’évite
ttfada ; تتفادا ; verbe ; kantfada ; t.ت.p+tfada.تفادا.r ; éviter, avec « tu »
ntfada ; نتفادا ; verbe ; kantfada ; n.ن.p+tfada.تفادا.r ; éviter, avec « je »
tfada ; تفادا ; verbe ; kantfada ; - ; évite
listat ; ليستات ; nom ; lista ; - ; listes
DeghT ; ضغط ; nom ; deght ; - ; pression, stress
DDeghT ; الضغط ; nom ; deght ; D.ال.a+DeghT.ضغط.r ; la pression
7ala ; حالة ; nom ; 7ala ; - ; état, situation
l7ala ; الحالة ; nom ; 7ala ; l.ال.a+7ala.حالة.r ; la situation
Tbib_nefsi ; طبيب نفسي ; nom ; tbib-nefsi ; - ; un psychiatre
Tbiba_nefsiya ; طبيبة نفسية ; nom ; tbib-nefsi ; - ; une psychiatre
ti9a ; ثقة ; nom ; ti9a ; - ; confiance
tti9a ; الثقة ; nom ; ti9a ; t.ال.a+ti9a.ثقة.r ; la confiance
mekta2eb ; مكتئب ; adjectif ; mekta2eb ; - ; déprimé
mekta2ba ; مكتئبة ; adjectif ; mekta2eb ; mekta2b.مكتئب.r+a.ة.s ; déprimée
kanna9ech ; كنناقش ; verbe ; kanna9ech ; kan.كن.p+na9ech.ناقش.r ; je discute de
nna9ech ; نناقش ; verbe ; kanna9ech ; n.ن.p+na9ech.ناقش.r ; discuter de, avec « je »
tna9ech ; تناقش ; verbe ; kanna9ech ; t.ت.p+na9ech.ناقش.r ; discuter de, avec « tu »
nna9chou ; نناقشو ; verbe ; kanna9ech ; n.ن.p+na9ch.ناقش.r+ou.و.s ; discuter de, avec « nous »
r5ef_3la_rasek ; رخف على راسك ; expression ; r5ef-3la-rasek ; - ; vas-y doucement, relâche-toi
ghir_bchwiya_3lik ; غير بشوية عليك ; expression ; ghir-bchwiya-3lik ; - ; doucement, du calme
2amal ; أمل ; nom ; 2amal ; - ; espoir
l2amal ; الأمل ; nom ; 2amal ; l.ال.a+2amal.أمل.r ; l’espoir
5eTwa ; خطوة ; nom ; 5etwa ; - ; pas, étape
l5eTwa ; الخطوة ; nom ; 5etwa ; l.ال.a+5eTwa.خطوة.r ; le pas, l’étape
Sebbar ; صبّار ; adjectif ; sebbar ; - ; patient
Sebbara ; صبّارة ; adjectif ; sebbar ; Sebbar.صبّار.r+a.ة.s ; patiente
a7sen_lik ; أحسن ليك ; expression ; 7sen-lik ; - ; tu ferais mieux de
l9ima ; القيمة ; nom ; b1-39-9ima ; l.ال.a+9ima.قيمة.r ; la valeur
3Ti ; عطي ; verbe ; a2-32-3ta ; - ; donne
DDe7k ; الضحك ; nom ; a2-18-d7ekt ; D.ال.a+De7k.ضحك.r ; le rire
ghadi_nl9aw ; غادي نلقاو ; verbe ; a2-22-l9a ; - ; nous allons trouver
hDerti ; هضرتي ; verbe ; a1-01-hder ; hDer.هضر.r+ti.تي.s ; tu as parlé
jeddtou ; جدّتو ; nom ; b1-37-jedda ; jeddt.جدّت.r+ou.و.o ; sa grand-mère
kouni ; كوني ; verbe ; a1-02-kan ; koun.كون.r+i.ي.s ; sois, à une femme
lmouhimm ; المهمّ ; adjectif ; b1-39-mouhimm ; l.ال.a+mouhimm.مهمّ.r ; l’essentiel
ma_9dertich ; ما قدرتيش ; verbe ; b1-40-9der ; - ; tu n’as pas pu
ma_fhemtinich ; ما فهمتينيش ; verbe ; a2-29-fhem ; - ; tu ne m’as pas compris
ma_fiha ; ما فيها ; expression ; - ; - ; il n’y a pas
ma_kann3esch ; ما كننعسش ; verbe ; a1-09-n3es ; - ; je ne dors pas
ma_kayn3esch ; ما كينعسش ; verbe ; a1-09-n3es ; - ; il ne dort pas
ma_kayakoulch ; ما كياكلش ; verbe ; a1-04-kla ; - ; il ne mange pas
ma_nfekkerch ; ما نفكّرش ; verbe ; a2-19-nfekker ; - ; ne pas penser, avec « je »
ma_t5afch ; ما تخافش ; verbe ; a2-18-5eft ; - ; n’aie pas peur
ma_t5afich ; ما تخافيش ; verbe ; a2-18-5eft ; - ; n’aie pas peur, à une femme
ma_t5afouch ; ما تخافوش ; verbe ; a2-18-5eft ; - ; n’ayez pas peur
t5afi ; تخافي ; verbe ; a2-18-5eft ; t.ت.p+5af.خاف.r+i.ي.s ; avoir peur, à une femme
mennou ; منّو ; preposition ; a1-01-men ; menn.منّ.r+ou.و.o ; de lui, en
naSi7a ; نصيحة ; nom ; a2-23-nasi7a ; - ; conseil
nhar_ttnin ; نهار التنين ; nom ; a1-06-tnin ; - ; lundi
nhari ; نهاري ; nom ; a1-06-nhar ; nhar.نهار.r+i.ي.o ; ma journée
nje7 ; نجح ; verbe ; a2-29-nje7 ; - ; il a réussi
nsaw ; نساو ; verbe ; a2-35-nsa ; nsa.نسا.r+w.و.s ; ils ont oublié
nsay ; نساي ; verbe ; a2-35-nsa ; nsa.نسا.r+y.ي.s ; oublie, à une femme
nSifeT ; نصيفط ; verbe ; a1-14-sifet ; n.ن.p+SifeT.صيفط.r ; envoyer, avec « je »
ssahel ; الساهل ; adjectif ; a2-24-sahel ; s.ال.a+sahel.ساهل.r ; facile
t9Te3 ; تقطع ; verbe ; - ; - ; arrêter, couper avec
t9elleb ; تقلّب ; verbe ; a2-27-9elleb ; t.ت.p+9elleb.قلّب.r ; chercher, avec « tu »
tSber ; تصبر ; verbe ; a2-26-sber ; t.ت.p+Sber.صبر.r ; patienter, avec « tu »
telt_listat ; تلت ليستات ; nom ; lista ; - ; trois listes
tfekker ; تفكّر ; verbe ; a2-19-nfekker ; t.ت.p+fekker.فكّر.r ; réfléchir, avec « tu »
tjerreb ; تجرّب ; verbe ; a1-11-jerreb ; t.ت.p+jerreb.جرّب.r ; essayer, avec « tu »
tneDDmi ; تنظّمي ; verbe ; neddem ; t.ت.p+neDDm.نظّم.r+i.ي.s ; organiser, à une femme
tweSlou ; توصلو ; verbe ; a1-16-wsel ; t.ت.p+weSl.وصل.r+ou.و.s ; arriver, avec « vous »
we9tek ; وقتك ; nom ; a1-12-we9t ; we9t.وقت.r+ek.ك.o ; ton temps
we9ti ; وقتي ; nom ; a1-12-we9t ; we9t.وقت.r+i.ي.o ; mon temps
we9tou ; وقتو ; nom ; a1-12-we9t ; we9t.وقت.r+ou.و.o ; son temps
''')
u.verbe('7ka','7ka','حكا',['raconter'],('a2-27-logement',1,0),([('kra','7ka'),('kri','7ki')],[('كرا','حكا'),('كري','حكي')]),conj(['raconte','racontes','raconte','racontons','racontez','racontent'],'raconté','raconter'),'defectueux',None,'Verbe courant, presque absent de la source (ongoing/42.csv:870, kay7kiha) ; ses formes suivent le modèle de kra. On dit aussi 3awed liya.',[
 "7ki{raconte} liya chnou w9e3. || 0,1Raconte-moi|2 ce qui| s’est passé.",
 "7kit l salma koulchi. || J’ai |3tout |0raconté|1 à|2 Salma.",
 "7kat lina 3la l5edma dyalha. || 0,1Elle nous a parlé|2 de|4 son |3travail.",
 "ma_7kitch lih. || 0,1Je ne lui ai pas raconté.",
 "ghadi_n7ki lik men_be3d. || 0,1Je te raconterai| plus tard.",
 "7kaw lina 9iSSa Twila. || 0,1Ils nous ont raconté|3 une longue |2histoire.",
 "3lach ma_kat7kich{tu_ne_racontes_pas} liya? || Pourquoi|1,2 ne me racontes-tu pas ?",
 "jeddi kay7ki bezzaf. || Mon grand-père| raconte| beaucoup de choses."])
u.verbe('bda','bda','بدا',['commencer'],('b1-40-hypotheses',1,0),([('b9a','bda'),('b9i','bdi')],[('بقا','بدا'),('بقي','بدي')]),conj(['commence','commences','commence','commençons','commencez','commencent'],'commencé','commencer'),'defectueux','sentences.csv:15',None,[
 "bda{commence} b dders{la_leçon} lewwel. || Commence| par|3 la première |2leçon.",
 "bdit l5edma nhar_ttnin. || J’ai commencé| le travail| lundi.",
 "lfilm bda bekri. || Le film| a commencé| tôt.",
 "ghadi_nbda ghedda. || Je vais commencer| demain.",
 "salma bdat katjri koul_nhar. || Salma| s’est mise| à courir| tous les jours.",
 "ma_bdinach l5edma. || Nous n’avons pas commencé| le travail.",
 "imta katbdaw{vous_commencez} l5edma? || Quand| commencez-vous| le travail ?",
 "kanbda nhari b l9ahwa. || Je commence| ma journée| par| le café."])

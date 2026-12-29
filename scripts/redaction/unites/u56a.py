import re
from comp import *
u=Unite('b1-56-technologie',('b1-56',)); u.theme='technologie'
N=u.nom
N('chacha','شاشة','chacha','écran','l’écran')
N('bouTouna','بوطونة','boutouna','bouton','le bouton')
N('klavi','كلاڤي','klavi','clavier','le clavier')
N('aplikasyoun','أپليكاسيون','aplikasyoun','application','l’application')
N('TabliT','طابليط','tablit','tablette','la tablette')
N('roubou','روبو','roubou','robot','le robot')
N('tiknouloujya','تيكنولوجيا','tiknouloujya','technologie','la technologie')
N('jihaz','جهاز','jihaz','appareil','l’appareil')
N('2ichara','إشارة','2ichara','signal','le signal')
N('lamba','لامبا','lamba','lampe','la lampe')
N('moukalama','مكالمة','moukalama','appel','l’appel')
N('risala','رسالة','risala','message, lettre','le message')
N('loujisyel','لوجيسيال','loujisyel','logiciel','le logiciel')
N('prougram','پروڭرام','a2-20-prougram','programme','le programme')
N('terjama','ترجمة','terjama','traduction','la traduction')
N('briz','بريز','briz','prise','la prise')
N('5iT','خيط','5it','fil','le fil')
u.defs('''
kayTfa ; كيطفا ; verbe ; a1-14-tafi ; kay.كي.p+Tfa.طفا.r ; il s’éteint
katTfa ; كتطفا ; verbe ; a1-14-tafi ; kat.كت.p+Tfa.طفا.r ; elle s’éteint
l2ajhiza ; الأجهزة ; nom ; jihaz ; l.ال.a+2ajhiza.أجهزة.r ; les appareils
tch3el ; تشعل ; verbe ; a2-21-ch3el ; t.ت.p+ch3el.شعل.r ; s’allumer, avec « elle »
bjehd ; بجهد ; adverbe ; - ; - ; fort
bjouj ; بجوج ; adverbe ; - ; - ; tous les deux
l5Der ; الخضر ; adjectif ; a1-11-5der ; l.ال.a+5Der.خضر.r ; vert
we9tma ; وقتما ; connecteur ; we9tma ; - ; chaque fois que, quand
dicharja ; ديشارجا ; verbe ; dicharja ; - ; il s’est déchargé
nketbou ; نكتبو ; verbe ; a2-28-kteb ; n.ن.p+ketb.كتب.r+ou.و.s ; écrire, avec « nous »
ma_kaynach ; ما كايناش ; negation ; a1-07-kayn ; - ; il n’y a pas, pour un nom féminin
ttellaja ; التلاجة ; nom ; a1-07-tellaja ; t.ال.a+tellaja.تلاجة.r ; le frigo
lalarm ; لالارم ; nom ; lalarm ; - ; l’alarme
lizikoutour ; ليزيكوتور ; nom ; lizikoutour ; - ; les écouteurs
5wat ; خوات ; verbe ; 5wa ; 5w.خو.r+at.ات.s ; elle s’est vidée
Sounat ; صونات ; verbe ; a1-14-kaysouni ; Soun.صون.r+at.ات.s ; elle a sonné
ntilicharji ; نتيليشارجي ; verbe ; ntilicharji ; n.ن.p+tilicharji.تيليشارجي.r ; télécharger, avec « je »
ntkounikta ; نتكونيكطا ; verbe ; ntkounikta ; n.ن.p+tkounikta.تكونيكطا.r ; me connecter, avec « je »
tblouka ; تبلوكا ; verbe ; tblouka ; - ; il s’est bloqué
kaytblouka ; كيتبلوكا ; verbe ; tblouka ; kay.كي.p+tblouka.تبلوكا.r ; il se bloque
kantwaSel ; كنتواصل ; verbe ; kantwasel ; kan.كن.p+twaSel.تواصل.r ; je suis en contact
l2iliktrouniya ; الإلكترونية ; adjectif ; 2iliktrouni ; l.ال.a+2iliktrouni.إلكتروني.r+ya.ة.s ; électronique
lambat ; لامبات ; nom ; lamba ; lamb.لامب.r+at.ات.s ; des lampes
llambat ; اللامبات ; nom ; lamba ; l.ال.a+lamb.لامب.r+at.ات.s ; les lampes
lbouTounat ; البوطونات ; nom ; boutouna ; l.ال.a+bouToun.بوطون.r+at.ات.s ; les boutons
charjour ; شارجور ; nom ; a2-35-charjour ; - ; chargeur
lcharjour ; الشارجور ; nom ; a2-35-charjour ; l.ال.a+charjour.شارجور.r ; le chargeur
ncharjiw ; نشارجيو ; verbe ; b1-47-ncharji ; n.ن.p+charji.شارجي.r+w.و.s ; charger, avec « nous »
kancharjiw ; كنشارجيو ; verbe ; b1-47-ncharji ; kan.كن.p+charji.شارجي.r+w.و.s ; nous chargeons
kancharji ; كنشارجي ; verbe ; b1-47-ncharji ; kan.كن.p+charji.شارجي.r ; je charge
kanste3mel ; كنستعمل ; verbe ; a2-23-sta3mel ; kan.كن.p+ste3mel.ستعمل.r ; j’utilise
kanste3melha ; كنستعملها ; verbe ; a2-23-sta3mel ; kan.كن.p+ste3mel.ستعمل.r+ha.ها.o ; je l’utilise
kanste3mlou ; كنستعملو ; verbe ; a2-23-sta3mel ; kan.كن.p+ste3ml.ستعمل.r+ou.و.s ; nous utilisons
kanste3mlouh ; كنستعملوه ; verbe ; a2-23-sta3mel ; kan.كن.p+ste3ml.ستعمل.r+ou.و.s+h.ه.o ; on l’utilise
kanste3mlouha ; كنستعملوها ; verbe ; a2-23-sta3mel ; kan.كن.p+ste3ml.ستعمل.r+ou.و.s+ha.ها.o ; on l’utilise, au féminin
katste3mel ; كتستعمل ; verbe ; a2-23-sta3mel ; kat.كت.p+ste3mel.ستعمل.r ; elle utilise
kaynfe3 ; كينفع ; verbe ; - ; kay.كي.p+nfe3.نفع.r ; il sert, il est utile
katnfe3 ; كتنفع ; verbe ; - ; kat.كت.p+nfe3.نفع.r ; elle sert, elle est utile
kaynf3ou ; كينفعو ; verbe ; - ; kay.كي.p+nf3.نفع.r+ou.و.s ; ils servent, ils sont utiles
ch3lat ; شعلات ; verbe ; a2-21-ch3el ; ch3l.شعل.r+at.ات.s ; elle s’est allumée
kaych3el ; كيشعل ; verbe ; a2-21-ch3el ; kay.كي.p+ch3el.شعل.r ; il allume, il s’allume
kaych3lou ; كيشعلو ; verbe ; a2-21-ch3el ; kay.كي.p+ch3l.شعل.r+ou.و.s ; ils s’allument
ma_kaych3louch ; ما كيشعلوش ; verbe ; a2-21-ch3el ; - ; ils ne s’allument pas
ych3el ; يشعل ; verbe ; a2-21-ch3el ; y.ي.p+ch3el.شعل.r ; s’allumer, avec « il »
ch3lou ; شعلو ; verbe ; a2-21-ch3el ; ch3l.شعل.r+ou.و.o ; allume-le
Tfih ; طفيه ; verbe ; tfa ; Tfi.طفي.r+h.ه.o ; éteins-le
kattbeddel ; كتتبدّل ; verbe ; a2-21-beddel ; kat.كت.p+tbeddel.تبدّل.r ; elle change
kaychTTeb ; كيشطّب ; verbe ; - ; kay.كي.p+chTTeb.شطّب.r ; il balaie
kay9is ; كيقيس ; verbe ; - ; kay.كي.p+9is.قيس.r ; il mesure
kayt7ell ; كيتحلّ ; verbe ; a1-07-7ell ; kay.كي.p+t7ell.تحلّ.r ; il s’ouvre
kattsedd ; كتتسدّ ; verbe ; a2-21-sedd ; kat.كت.p+tsedd.تسدّ.r ; elle se ferme
kanrbeT ; كنربط ; verbe ; - ; kan.كن.p+rbeT.ربط.r ; j’attache
lma3dnous ; المعدنوس ; nom ; a2-24-me3dnous ; l.ال.a+ma3dnous.معدنوس.r ; le persil
katSewwri ; كتصوّري ; verbe ; - ; kat.كت.p+Sewwr.صوّر.r+i.ي.s ; tu filmes, à une femme
nSewwrou ; نصوّرو ; verbe ; - ; n.ن.p+Sewwr.صوّر.r+ou.و.s ; filmer, avec « nous »
tSewwer ; تصوّر ; verbe ; - ; t.ت.p+Sewwer.صوّر.r ; filmer, avec « elle »
Sewwratek ; صوّراتك ; verbe ; - ; Sewwr.صوّر.r+at.ات.s+ek.ك.o ; elle t’a filmé
Sle7t ; صلحت ; verbe ; a2-21-sle7 ; Sle7.صلح.r+t.ت.s ; j’ai réparé
bou7dna ; بوحدنا ; adverbe ; a2-18-bou7di ; bou7d.بوحد.r+na.نا.o ; tout seuls, avec « nous »
bou7dhoum ; بوحدهم ; adverbe ; a2-18-bou7di ; bou7d.بوحد.r+houm.هم.o ; tout seuls, avec « ils »
koul_merra ; كلّ مرّة ; adverbe ; a1-09-merra ; - ; à chaque fois
finma ; فينما ; connecteur ; - ; - ; partout où
7tajitek ; حتاجيتك ; verbe ; a2-33-kan7taj ; 7taji.حتاجي.r+t.ت.s+ek.ك.o ; j’ai besoin de toi
7tajitini ; حتاجيتيني ; verbe ; a2-33-kan7taj ; 7taji.حتاجي.r+ti.تي.s+ni.ني.o ; tu as besoin de moi
lfourSa ; الفرصة ; nom ; a2-26-forsa ; l.ال.a+fourSa.فرصة.r ; l’occasion
mou7imma ; مهمّة ; adjectif ; - ; - ; importante
S7i7a ; صحيحة ; adjectif ; - ; S7i7.صحيح.r+a.ة.s ; juste, exacte
nnouD ; ننوض ; verbe ; - ; n.ن.p+nouD.نوض.r ; me lever
tilifounou ; تيليفونو ; nom ; a1-14-tilifoun ; tilifoun.تيليفون.r+ou.و.o ; son téléphone
tdirha ; تديرها ; verbe ; a1-01-dar ; t.ت.p+dir.دير.r+ha.ها.o ; le faire, avec « tu »
tjawbi ; تجاوبي ; verbe ; a1-14-jaweb ; t.ت.p+jawb.جاوب.r+i.ي.s ; répondre, avec « tu », à une femme
y9edrou ; يقدرو ; verbe ; b1-40-9der ; y.ي.p+9edr.قدر.r+ou.و.s ; pouvoir, avec « ils »
yt3ellmou ; يتعلّمو ; verbe ; a2-26-t3ellem ; y.ي.p+t3ellm.تعلّم.r+ou.و.s ; apprendre, avec « ils »
ghadi_nsewwel ; غادي نسوّل ; verbe ; - ; - ; je vais demander à
goulha ; ڭولها ; verbe ; b1-38-gal ; goul.ڭول.r+ha.ها.o ; dis-le
3echr_alaf ; عشر آلاف ; nombre ; - ; - ; dix mille
tchoufouh ; تشوفوه ; verbe ; a1-02-chaf ; t.ت.p+chouf.شوف.r+ou.و.s+h.ه.o ; vous le verrez
reda ; رضا ; nom ; - ; - ; Reda
''')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.verbe('werrek','werrek','ورّك',['appuyer'],('a2-27-logement',0,0),([('9elleb','werrek'),('9ellb','werrk')],[('قلّب','ورّك')]),el(conj(['appuie','appuies','appuie','appuyons','appuyez','appuient'],'appuyé','appuyer')),'regulier','ongoing/21.csv:736','Devant une chose, avec 3la : werrek 3la lbouTouna, « appuie sur le bouton ». Mais : werrek hna, « appuie ici ».',[
 "werrek hna bach tch3el. || Appuie| ici| pour qu’|3 elle s’allume.",
 "werrekt 3la lbouTouna, walakin walou! || J’ai appuyé| sur| le bouton,| mais| rien !",
 "3lach katwerrek bjehd? werrek bchwiya! || Pourquoi| appuies-tu| si fort ?| Appuie| doucement !",
 "ma_twerrekch 3la l7mer! || N’appuie pas| sur| le rouge !",
 "nadia werrkat 3la lbouTouna w DDou ch3el. || Nadia| a appuyé| sur| le bouton| et| la lumière| s’est allumée.",
 "we9tma nwerrek hna, kayTfa. || Chaque fois que| j’appuie| ici,| il s’éteint.",
 "ghadi_nwerrkou bjouj, yallah! || Nous allons appuyer| tous les deux,| allez !",
 "werrki 3la l5Der bach tjawbi. || Appuie| sur| le vert| pour| répondre."])
u.verbe('tfa','Tfa','طفا',['éteindre'],('a2-32-fetes',0,0),([('3T','Tf')],[('عط','طف')]),el(conj(['éteins','éteins','éteint','éteignons','éteignez','éteignent'],'éteint','éteindre')),'defectueux','ongoing/40.csv:988','Deux présents à ne pas confondre : kayTfi, « il éteint (quelque chose) », et kayTfa, « il s’éteint ». Au passé, Tfa veut dire les deux.',[
 "Tfit DDou w n3est. || J’ai éteint| la lumière| et| j’ai dormi.",
 "chkoun Tfa ttelfaza? || Qui| a éteint| la télé ?",
 "ma_Tfitch lpisi lbare7. || Je n’ai pas éteint| l’ordinateur| hier.",
 "karim kayTfi tilifounou f llil. || Karim| éteint| son téléphone| la| nuit.",
 "Tfi llamba, 3afak. || Éteins| la lampe,| s’il te plaît.",
 "ma_tTfich TTabliT, mazal kantferrej! || N’éteins pas| la tablette,| je |3regarde |2encore !",
 "ghadi_nTfi l2ajhiza kamlin. || Je vais éteindre|2 tous |1les appareils.",
 "3afak, ma_tTfiwch DDou daba. || S’il vous plaît,| n’éteignez pas| la lumière| maintenant."])

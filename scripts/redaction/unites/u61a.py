from comp import *
u=Unite('b1-61-rapide',('b1-61',)); u.theme='conversation'
N=u.nom
N('nmima','نميمة','nmima','commérages','les commérages')
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
u.defs('''
bDDebT ; بالضبط ; adverbe ; b-debt ; - ; exactement
wayli ; وايلي ; expression ; wayli ; - ; quoi ! vraiment ?
3Tini_wednik ; عطيني ودنيك ; expression ; 3tini-wednik ; - ; écoute-moi bien
skout ; سكوت ; expression ; skout ; - ; silence !
fekkerni ; فكّرني ; verbe ; fekkerni ; - ; rappelle-moi
bl_mounasaba ; بالمناسبة ; expression ; bl-mounasaba ; - ; à propos, au fait
3la_koul_7al ; على كلّ حال ; expression ; 3la-koul-7al ; - ; en tout cas, de toute façon
awddi ; أودّي ; expression ; awddi ; - ; eh bien, disons
f_rasek ; فراسك ; expression ; f-rasek ; - ; tu le sais, tu sais
f_5barek ; فخبارك ; expression ; f-5barek ; - ; tu es au courant ?
3ad ; عاد ; adverbe ; 3ad ; - ; à l’instant, tout juste
nit ; نيت ; adverbe ; nit ; - ; justement, vraiment
mnouwer ; منوّر ; adjectif ; mnouwer ; - ; rayonnant
mnouwra ; منوّرة ; adjectif ; mnouwer ; mnouwr.منوّر.r+a.ة.s ; rayonnante
lli_f_9elbek_3la_lsanek ; اللي ف قلبك على لسانك ; expression ; lli-f-9elbek ; - ; tu dis ce que tu as sur le cœur
ach_kat3awed ; أش كتعاود ; expression ; ach-kat3awed ; - ; quoi de neuf ?
ach_kat3awdi ; أش كتعاودي ; expression ; ach-kat3awed ; - ; quoi de neuf ? (à une femme)
ach_5barek ; أش خبارك ; expression ; ach-5barek ; - ; comment vas-tu ?
ach_5barkoum ; أش خباركم ; expression ; ach-5barek ; - ; comment allez-vous ?
fin_ghberti ; فين غبرتي ; expression ; fin-ghberti ; - ; où étais-tu passé ?
ghbour_hada ; غبور هادا ; expression ; ghbour ; - ; ça fait longtemps !
gelbi_setta_tes3oud ; ڭلبي ستّة تسعود ; expression ; gleb-setta ; - ; change de sujet (à une femme)
gelbou_setta_tes3oud ; ڭلبو ستّة تسعود ; expression ; gleb-setta ; - ; changez de sujet
fessri ; فسّري ; verbe ; - ; - ; explique (à une femme)
gleb_setta_tes3oud ; ڭلب ستّة تسعود ; expression ; gleb-setta ; - ; change de sujet
5ellini_nkemmel ; خلّيني نكمّل ; expression ; 5ellini-nkemmel ; - ; laisse-moi finir
5elliwni_nkemmel ; خلّيوني نكمّل ; expression ; 5ellini-nkemmel ; - ; laissez-moi finir
3la_Terf_lsani ; على طرف لساني ; expression ; 3la-terf-lsani ; - ; sur le bout de la langue
wellah ; والله ; expression ; wellah ; - ; je te le jure
rani ; راني ; autre ; a2-22-rah ; ra.را.r+ni.ني.o ; moi, je… (j’insiste)
rak ; راك ; autre ; a2-22-rah ; ra.را.r+k.ك.o ; toi, tu… (j’insiste)
rakoum ; راكم ; autre ; a2-22-rah ; ra.را.r+koum.كم.o ; vous… (j’insiste)
rahoum ; راهم ; autre ; a2-22-rah ; ra.را.r+houm.هم.o ; eux, ils… (j’insiste)
rana ; رانا ; autre ; a2-22-rah ; ra.را.r+na.نا.o ; nous… (j’insiste)
ballik ; بالّيك ; expression ; - ; - ; il t’a semblé (ban lik, dit vite)
ghatji ; غتجي ; verbe ; a1-05-ja ; ghat.غت.p+ji.جي.r ; tu vas venir
ghaytzewwej ; غيتزوّج ; verbe ; b1-49-tzewwej ; ghay.غي.p+tzewwej.تزوّج.r ; il va se marier
ghattzewwej ; غتتزوّج ; verbe ; b1-49-tzewwej ; ghat.غت.p+tzewwej.تزوّج.r ; tu vas te marier
ghanakoul ; غناكل ; verbe ; a1-04-kla ; ghan.غن.p+akoul.اكل.r ; je vais manger
ghandir ; غندير ; verbe ; a1-01-dar ; ghan.غن.p+dir.دير.r ; je vais faire
gelti ; ڭلتي ; verbe ; b1-38-gal ; gel.ڭل.r+ti.تي.s ; tu as dit
geltou ; ڭلتو ; verbe ; b1-38-gal ; gel.ڭل.r+tou.تو.s ; vous avez dit
gelt_lik ; ڭلت ليك ; verbe ; b1-38-gal ; - ; je t’ai dit
hDertou ; هضرتو ; verbe ; a1-01-hder ; hDer.هضر.r+tou.تو.s ; vous avez parlé
kter_menni ; كتر منّي ; expression ; - ; - ; plus que moi
kter_mennek ; كتر منّك ; expression ; - ; - ; plus que toi
lkelma ; الكلمة ; nom ; a2-29-kelma ; l.ال.a+kelma.كلمة.r ; le mot
9aTe3tek ; قاطعتك ; verbe ; 9ate3 ; 9aTe3.قاطع.r+t.ت.s+ek.ك.o ; je t’ai interrompu
ma_t9aTe3nich ; ما تقاطعنيش ; verbe ; 9ate3 ; - ; ne m’interromps pas
kay9aTe3ni ; كيقاطعني ; verbe ; 9ate3 ; kay.كي.p+9aTe3.قاطع.r+ni.ني.o ; il m’interrompt
n9aTe3koum ; نقاطعكم ; verbe ; 9ate3 ; n.ن.p+9aTe3.قاطع.r+koum.كم.o ; vous interrompre, avec « je »
n9aT3ek ; نقاطعك ; verbe ; 9ate3 ; n.ن.p+9aT3.قاطع.r+ek.ك.o ; t’interrompre, avec « je »
jeddkoum ; جدّكم ; nom ; a1-02-jeddi ; jedd.جدّ.r+koum.كم.o ; votre grand-père
lle5ra ; اللخرة ; adjectif ; - ; - ; la dernière
fesser ; فسّر ; verbe ; - ; - ; explique
ma_fhemtch ; ما فهمتش ; verbe ; a2-29-fhem ; - ; je n’ai pas compris
ghayji ; غيجي ; verbe ; a1-05-ja ; ghay.غي.p+ji.جي.r ; il va venir
ghayjiw ; غيجيو ; verbe ; a1-05-ja ; ghay.غي.p+ji.جي.r+w.و.s ; ils vont venir
ghanmchit ; غنمشيت ; verbe ; a1-05-mcha ; - ; (forme fausse)
raki ; راكي ; autre ; a2-22-rah ; ra.را.r+ki.كي.o ; toi, tu… (à une femme)
kantsennawk ; كنتسنّاوك ; verbe ; a1-14-tsenna ; kan.كن.p+tsenna.تسنّا.r+w.و.s+k.ك.o ; nous t’attendons
sme7ou_liya ; سمحو ليا ; expression ; b1-42-sme7 ; - ; pardonnez-moi
ghadi_ytzewwej ; غادي يتزوّج ; verbe ; b1-49-tzewwej ; - ; il va se marier
7edd ; حدّ ; pronom ; - ; - ; personne
ghatmchi ; غتمشي ; verbe ; a1-05-mcha ; ghat.غت.p+mchi.مشي.r ; tu vas aller
ljaw ; الجوّ ; nom ; a1-13-jaw ; l.ال.a+jaw.جوّ.r ; le temps, la météo
5oubza ; خبزة ; nom ; a1-03-5oubz ; 5oubz.خبز.r+a.ة.s ; pain
3emmou ; عمّو ; nom ; a1-02-3emmi ; 3emm.عمّ.r+ou.و.o ; son oncle
ghatrje3i ; غترجعي ; verbe ; a2-18-rje3 ; ghat.غت.p+rje3.رجع.r+i.ي.s ; tu vas rentrer, à une femme
mmou ; مّو ; nom ; - ; - ; sa mère
''')
u.verbe('dwa','dwa','دوا',['parler'],('b1-51-humour',0,0),([('bka','dwa'),('bki','dwi'),('bk','dw')],[('بكا','دوا'),('بكي','دوي'),('بك','دو')]),conj(['parle','parles','parle','parlons','parlez','parlent'],'parlé','parler'),'defectueux','sentences.csv:4219','La source donne kadwi, tdwi, kaydwi et ndwiw ; les autres formes suivent le modèle de bka. Proche de hDer ; surtout « discuter, parler avec quelqu’un ou de quelque chose ». Avec m3a pour la personne, 3la pour le sujet. À ne pas confondre avec le nom dwa, « médicament ».',[
 "dwit m3a lmoudir. || J’ai parlé| avec| le directeur.",
 "3la men katdwiw? ||0,1 De qui| parlez-vous ?",
 "nadia katdwi bzzerba. || Nadia| parle| vite.",
 "ma_kandwich bezzaf. || Je ne parle pas| beaucoup.",
 "wach dwiti m3aha? || Est-ce que| tu as parlé| avec elle ?",
 "aji ndwiw chwiya. || Viens,| on va parler| un peu.",
 "ghadi_ydwi m3ak ghedda. || Il va parler| avec toi| demain.",
 "ma_tdwich 3la nnas! || Ne parle pas| dans le dos| des gens !"])
u.verbe('9ate3','9aTe3','قاطع',['interrompre','couper la parole'],('b1-59-etranger',0,0),([('hajer','9aTe3'),('hajr','9aT3')],[('هاجر','قاطع')]),el(conj(['interromps','interromps','interrompt','interrompons','interrompez','interrompent'],'interrompu','interrompre')),'regulier','sentences.csv:9258','La source donne n9aTe3, 9aTe3t et ma t9aTe3nich ; les autres formes suivent le modèle de hajer. La personne suit le verbe : 9aTe3tek, « je t’ai interrompu ».',[
 "sme7_liya 9aTe3tek. || Pardon,| je t’ai interrompu.",
 "ma_t9aTe3nich, 3afak! || Ne m’interromps pas,| s’il te plaît !",
 "dima kay9aTe3ni! ||1 Il m’interrompt |0toujours !",
 "wach n9der n9aTe3koum? || Est-ce que| je peux| vous interrompre ?",
 "driss 9aTe3 lmoudir. || Driss| a interrompu| le directeur.",
 "3lach kat9aT3ou lmou3ellima? || Pourquoi| interrompez-vous| la maîtresse ?",
 "ma_9aTe3tich, kount ghir kansewwel! || Je n’ai pas interrompu,|1,3 je demandais|2 seulement !",
 "l3yalat ma_kay9aT3ouch lheDra dyalo." if 0 else "drari, ma_t9aT3ouch jeddkoum! || Les enfants,| n’interrompez pas| votre grand-père !"])

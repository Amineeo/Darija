from comp import *
u=Unite('b1-46-demarches',('b1-46',)); u.theme='administration'
N=u.nom
N('mektab','مكتب','mektab','bureau','le bureau')
N('ra9m','رقم','ra9m','numéro','le numéro')
N('rechwa','رشوة','rechwa','pot-de-vin','le pot-de-vin')
N('hijra','هجرة','hijra','immigration','l’immigration')
N('rabiT','رابط','rabit','lien','le lien')
N('dawla','دولة','dawla','État','l’État')
N('te25ir','تأخير','te25ir','retard','le retard')
N('ma3louma','معلومة','ma3louma','information','l’information')
N('sit','سيت','sit','site','le site')
N('foutoukoupi','فوتوكوبي','foutoukoupi','photocopie','la photocopie')
u.defs('''
lmou7ami ; المحامي ; nom ; a2-28-mou7ami ; l.ال.a+mou7ami.محامي.r ; l’avocat
nnour ; النور ; nom ; - ; - ; la lumière
Sba7_nnour ; صباح النور ; expression ; - ; - ; bonjour, en réponse
seb3a_w_tlatin ; سبعة و تلاتين ; expression ; - ; - ; trente-sept
chchher_lli_fat ; الشهر اللي فات ; expression ; - ; - ; le mois dernier
rreb3a ; الربعة ; nombre ; a1-04-reb3a ; - ; quatre heures
men_lbare7 ; من البارح ; expression ; a1-06-lbare7 ; - ; depuis hier
ghadi_ykoun ; غادي يكون ; verbe ; a1-02-kan ; - ; il sera
kattsenna ; كتتسنّا ; verbe ; a1-14-tsenna ; kat.كت.p+tsenna.تسنّا.r ; tu attends
TToubis ; الطوبيس ; nom ; a1-12-toubis ; T.ال.a+Toubis.طوبيس.r ; le bus
tba3at ; تباعات ; verbe ; a2-19-ba3 ; t.ت.p+ba3.باع.r+at.ات.s ; elle a été vendue
makina ; ماكينة ; nom ; - ; - ; machine
lmakina ; الماكينة ; nom ; - ; l.ال.a+makina.ماكينة.r ; la machine
t3ref ; تعرف ; verbe ; a1-10-3ref ; t.ت.p+3ref.عرف.r ; savoir, avec « tu »
rri7la ; الرحلة ; nom ; - ; r.ال.a+ri7la.رحلة.r ; le voyage, le vol
nimprimi ; نيمپريمي ; verbe ; - ; n.ن.p+imprimi.يمپريمي.r ; imprimer, avec « je »
la ; لا ; adverbe ; - ; - ; non
lwer9a ; الورقة ; nom ; a1-16-wer9a ; - ; la feuille, le papier
tweDDrou ; توضّرو ; verbe ; a2-18-twedder-liya ; tweDDr.توضّر.r+ou.و.s ; ils se sont perdus
nnemra ; النمرة ; nom ; a1-14-nemra ; - ; le numéro
tchefrou ; تشفرو ; verbe ; a2-35-chfer ; t.ت.p+chefr.شفر.r+ou.و.s ; ils ont été volés
m3a_ch7al ; معا شحال ; expression ; a1-03-ch7al ; - ; à quelle heure
mamnou3a ; ممنوعة ; adjectif ; a2-23-mamnou3 ; mamnou3.ممنوع.r+a.ة.s ; interdite
yttelgha ; يتلغى ; verbe ; ttelgha ; y.ي.p+ttelgha.تلغى.r ; être annulé, avec « il »
ghadi_yttelgha ; غادي يتلغى ; verbe ; ttelgha ; - ; il va être annulé
t3eyyet ; تعيّط ; verbe ; a1-14-3eyyet ; - ; appeler, avec « tu »
nji ; نجي ; verbe ; a1-05-ja ; - ; venir, avec « je »
koulhoum ; كلهم ; pronom ; - ; - ; tous
mer7ala ; مرحلة ; nom ; mer7ala ; - ; étape
lmer7ala ; المرحلة ; nom ; mer7ala ; l.ال.a+mer7ala.مرحلة.r ; l’étape
lmara7il ; المراحل ; nom ; mer7ala ; l.ال.a+mara7il.مراحل.r ; les étapes
me7kama ; محكمة ; nom ; me7kama ; - ; tribunal
lme7kama ; المحكمة ; nom ; me7kama ; l.ال.a+me7kama.محكمة.r ; le tribunal
ladrisa ; لادريسا ; nom ; ladrisa ; - ; l’adresse
ma3loumat ; معلومات ; nom ; ma3louma ; ma3loum.معلوم.r+at.ات.s ; informations
ttelgha ; تلغى ; verbe ; ttelgha ; tt.ت.p+elgha.لغى.r ; il a été annulé
ttelghat ; تلغات ; verbe ; ttelgha ; tt.ت.p+elgh.لغ.r+at.ات.s ; elle a été annulée
lgha ; لغى ; verbe ; ttelgha ; - ; il a annulé
tsre9 ; تسرق ; verbe ; tsre9 ; t.ت.p+sre9.سرق.r ; il a été volé
tser9ou ; تسرقو ; verbe ; tsre9 ; t.ت.p+ser9.سرق.r+ou.و.s ; ils ont été volés
tser9at ; تسرقات ; verbe ; tsre9 ; t.ت.p+ser9.سرق.r+at.ات.s ; elle a été volée
ser9ou ; سرقو ; verbe ; a2-35-chfer ; ser9.سرق.r+ou.و.s ; ils ont volé
sejjel ; سجّل ; verbe ; sejjel ; - ; note, enregistre
nsejjel ; نسجّل ; verbe ; sejjel ; n.ن.p+sejjel.سجّل.r ; enregistrer, avec « je »
tsejjel ; تسجّل ; verbe ; sejjel ; t.ت.p+sejjel.سجّل.r ; enregistrer, avec « tu »
tsejjelha ; تسجّلها ; verbe ; sejjel ; t.ت.p+sejjel.سجّل.r+ha.ها.o ; l’enregistrer, avec « tu »
sejjelha ; سجّلها ; verbe ; sejjel ; sejjel.سجّل.r+ha.ها.o ; note-la, enregistre-la
ghadi_nsejjelha ; غادي نسجّلها ; verbe ; sejjel ; - ; je vais l’enregistrer
sejjelt ; سجّلت ; verbe ; sejjel ; sejjel.سجّل.r+t.ت.s ; j’ai enregistré
ntsejjel ; نتسجّل ; verbe ; ntsejjel ; n.ن.p+tsejjel.تسجّل.r ; m’inscrire
tsejjelt ; تسجّلت ; verbe ; ntsejjel ; tsejjel.تسجّل.r+t.ت.s ; je me suis inscrit
nt2ekked ; نتأكّد ; verbe ; nt2ekked ; n.ن.p+t2ekked.تأكّد.r ; vérifier, avec « je »
t2ekked ; تأكّد ; verbe ; nt2ekked ; - ; vérifie
kantchekka ; كنتشكّى ; verbe ; kantchekka ; kan.كن.p+tchekka.تشكّى.r ; je me plains
ntchekka ; نتشكّى ; verbe ; kantchekka ; n.ن.p+tchekka.تشكّى.r ; me plaindre
ttchekka ; تتشكّى ; verbe ; kantchekka ; t.ت.p+tchekka.تشكّى.r ; se plaindre, avec « tu » ou « elle »
me9boul ; مقبول ; adjectif ; me9boul ; - ; accepté, acceptable
me9boula ; مقبولة ; adjectif ; me9boul ; me9boul.مقبول.r+a.ة.s ; acceptée, acceptable
merfouD ; مرفوض ; adjectif ; merfoud ; - ; refusé
merfouDa ; مرفوضة ; adjectif ; merfoud ; merfouD.مرفوض.r+a.ة.s ; refusée
nTbe3 ; نطبع ; verbe ; ntbe3 ; n.ن.p+Tbe3.طبع.r ; imprimer, avec « je »
Tbe3 ; طبع ; verbe ; ntbe3 ; - ; imprime
yt7ell ; يتحلّ ; verbe ; yt7ell ; y.ي.p+t7ell.تحلّ.r ; être réglé, avec « il »
t7ell ; تحلّ ; verbe ; yt7ell ; t.ت.p+7ell.حلّ.r ; il a été réglé
kaytsemma ; كيتسمّى ; verbe ; kaytsemma ; kay.كي.p+tsemma.تسمّى.r ; il s’appelle
kattsemma ; كتتسمّى ; verbe ; kaytsemma ; kat.كت.p+tsemma.تسمّى.r ; elle s’appelle
kayttsta3mel ; كيتستعمل ; verbe ; kayttsta3mel ; kay.كي.p+ttsta3mel.تستعمل.r ; il s’utilise
kattsta3mel ; كتستعمل ; verbe ; kayttsta3mel ; - ; elle s’utilise
sir_w_aji ; سير و أجي ; expression ; sir-w-aji ; - ; aller et venir, des allers-retours
m3e99ed ; معقّد ; adjectif ; m3e99ed ; - ; compliqué
m3e99da ; معقّدة ; adjectif ; m3e99ed ; m3e99d.معقّد.r+a.ة.s ; compliquée
m5erbe9 ; مخربق ; adjectif ; m5erbe9 ; - ; en désordre
m5erb9in ; مخربقين ; adjectif ; m5erbe9 ; m5erb9.مخربق.r+in.ين.s ; en désordre, au pluriel
fou9ach ; فوقاش ; interrogatif ; fou9ach ; - ; quand
m3ayach ; معاياش ; interrogatif ; m3ayach ; - ; à quelle heure
tsedd ; تسدّ ; verbe ; a2-21-sedd ; t.ت.p+sedd.سدّ.r ; il a été fermé
tba3 ; تباع ; verbe ; a2-19-ba3 ; t.ت.p+ba3.باع.r ; il a été vendu
wSel ; وصل ; verbe ; a1-05-wselna ; - ; il est arrivé
weSlat ; وصلات ; verbe ; a1-05-wselna ; weSl.وصل.r+at.ات.s ; elle est arrivée
Talabi ; طلبي ; nom ; a2-33-talab ; Talab.طلب.r+i.ي.o ; ma demande
Talabha ; طلبها ; nom ; a2-33-talab ; Talab.طلب.r+ha.ها.o ; sa demande
5aSSek ; خاصّك ; verbe ; a1-16-5assni ; 5aSS.خاصّ.r+ek.ك.o ; il te faut, tu dois
5aSSou ; خاصّو ; verbe ; a1-16-5assni ; 5aSS.خاصّ.r+ou.و.o ; il lui faut, il doit
5aSS ; خاصّ ; verbe ; a1-16-5assni ; - ; il faut
ba9i_5aSSek ; باقي خاصّك ; expression ; b1-37-ba9i ; - ; il te faut encore
ma_wajedch ; ما واجدش ; adjectif ; a1-08-wajed ; - ; pas prêt
wajda ; واجدة ; adjectif ; a1-08-wajed ; wajd.واجد.r+a.ة.s ; prête
nous5a ; نسخة ; nom ; a2-33-nous5a ; - ; copie
nnous5a ; النسخة ; nom ; a2-33-nous5a ; n.ال.a+nous5a.نسخة.r ; la copie
na9eS ; ناقص ; adjectif ; - ; - ; incomplet, qui manque
2a5ir_mer7ala ; آخر مرحلة ; expression ; mer7ala ; - ; la dernière étape
dfe3tou ; دفعتو ; verbe ; a2-33-dfe3 ; dfe3.دفع.r+t.ت.s+ou.و.o ; je l’ai déposé
ddfe3 ; تدفع ; verbe ; a2-33-dfe3 ; d.ت.p+dfe3.دفع.r ; déposer, avec « tu »
hadik ; هاديك ; pronom ; a2-19-hadak ; - ; celle-là
tweDDrat ; توضّرات ; verbe ; a2-18-twedder-liya ; tweDDr.توضّر.r+at.ات.s ; elle s’est perdue
tweDDer ; توضّر ; verbe ; a2-18-twedder-liya ; - ; il s’est perdu
kayna_wa7ed ; كاينة واحد ; expression ; a1-07-kayn ; - ; il y a un, il y a une
5asra ; خاسرة ; adjectif ; a2-21-5aser ; 5asr.خاسر.r+a.ة.s ; en panne
katseddou ; كتسدّو ; verbe ; a2-21-sedd ; kat.كت.p+sedd.سدّ.r+ou.و.s ; vous fermez
kanseddou ; كنسدّو ; verbe ; a2-21-sedd ; kan.كن.p+sedd.سدّ.r+ou.و.s ; nous fermons
katsedd ; كتسدّ ; verbe ; a2-21-sedd ; kat.كت.p+sedd.سدّ.r ; elle ferme
kat7ell ; كتحلّ ; verbe ; a1-07-7ell ; kat.كت.p+7ell.حلّ.r ; elle ouvre
kat7ellou ; كتحلّو ; verbe ; a1-07-7ell ; kat.كت.p+7ell.حلّ.r+ou.و.s ; vous ouvrez
ha_hiya ; ها هي ; expression ; a1-02-hadi ; - ; la voici
ha_houwa ; ها هو ; expression ; a1-02-hada ; - ; le voici
jrit ; جريت ; verbe ; a1-12-kanjri ; jri.جري.r+t.ت.s ; j’ai couru
tbeddlat ; تبدّلات ; verbe ; b1-37-tbeddel ; tbeddl.تبدّل.r+at.ات.s ; elle a changé
ma_5eddamch ; ما خدّامش ; expression ; a2-21-ma5eddamch ; - ; ne marche pas
3Titkoum ; عطيتكم ; verbe ; a2-32-3ta ; 3Ti.عطي.r+t.ت.s+koum.كم.o ; je vous ai donné
n5oud ; ناخود ; verbe ; a1-09-5da ; n.ن.p+5oud.اخود.r ; prendre, avec « je »
chehrayn ; شهرين ; expression ; a1-13-chher ; - ; deux mois
katmchi ; كتمشي ; verbe ; a1-05-mcha ; kat.كت.p+mchi.مشي.r ; elle va
katsewwel ; كتسوّل ; verbe ; a1-10-sewwel ; kat.كت.p+sewwel.سوّل.r ; elle demande
kaygoulou ; كيڭولو ; verbe ; b1-38-gal ; kay.كي.p+goul.ڭول.r+ou.و.s ; ils disent
liha ; ليها ; preposition ; a1-14-liya ; l.ل.P+iha.يها.o ; à elle, lui
t3eSSbat ; تعصّبات ; verbe ; b1-42-t3essebt ; t3eSSb.تعصّب.r+at.ات.s ; elle s’est énervée
bghat ; بغات ; verbe ; a1-03-bgha ; bgh.بغ.r+at.ات.s ; elle a voulu
mchat ; مشات ; verbe ; a1-05-mcha ; mch.مش.r+at.ات.s ; elle est allée
sem3atha ; سمعاتها ; verbe ; a2-30-sme3 ; sem3.سمع.r+at.ات.s+ha.ها.o ; elle l’a écoutée
9ellbat ; قلّبات ; verbe ; a2-27-9elleb ; 9ellb.قلّب.r+at.ات.s ; elle a cherché
m3aha ; معاها ; preposition ; a1-02-m3a ; m3a.معا.P+ha.ها.o ; avec elle
l9aw ; لقاو ; verbe ; a2-22-l9a ; l9a.لقا.r+w.و.s ; ils ont trouvé
lkerTouna ; الكرطونة ; nom ; - ; l.ال.a+kerTouna.كرطونة.r ; le carton
fou9ou ; فوقو ; preposition ; a1-07-fou9 ; fou9.فوق.P+ou.و.o ; dessus
mektoub ; مكتوب ; adjectif ; a2-28-kteb ; - ; écrit
mektouba ; مكتوبة ; adjectif ; a2-28-kteb ; mektoub.مكتوب.r+a.ة.s ; écrite
ma_galha ; ما ڭالها ; verbe ; b1-38-gal ; - ; il ne l’a dit
De7kat ; ضحكات ; verbe ; a2-18-d7ekt ; De7k.ضحك.r+at.ات.s ; elle a ri
5dat ; خدات ; verbe ; a1-09-5da ; 5d.خد.r+at.ات.s ; elle a pris
lwe9t_lli ; الوقت اللي ; expression ; - ; - ; le temps que
men_daba_simana ; من دابا سيمانة ; expression ; a2-20-men-daba ; - ; dans une semaine
t3eyyTou ; تعيّطو ; verbe ; a1-14-3eyyet ; t.ت.p+3eyyT.عيّط.r+ou.و.s ; appeler, avec « vous »
njib ; نجيب ; verbe ; a2-17-jab ; n.ن.p+jib.جيب.r ; apporter, avec « je »
lpaspour ; الپاسپور ; nom ; a2-20-paspour ; l.ال.a+paspour.پاسپور.r ; le passeport
chchikaya ; الشكاية ; nom ; a2-35-chikaya ; ch.ال.a+chikaya.شكاية.r ; la plainte
lidara ; الإدارة ; nom ; a2-33-idara ; - ; l’administration
lkoumisariya ; الكوميسارية ; nom ; a1-10-koumisariya ; - ; le commissariat
siftou ; سيفطو ; verbe ; a1-14-sifet ; - ; envoyez
''')
def etre():
    A={'1s':'accepté','2sm':'accepté','2sf':'acceptée','3sm':'accepté','3sf':'acceptée','1p':'acceptés','2p':'acceptés','3p':'acceptés'}
    P={'1s':('je','suis','ai','vais'),'2sm':('tu','es','as','vas'),'2sf':('tu','es','as','vas'),'3sm':('il','est','a','va'),'3sf':('elle','est','a','va'),'1p':('nous','sommes','avons','allons'),'2p':('vous','êtes','avez','allez'),'3p':('ils','sont','ont','vont')}
    def g(t,p,pol):
        s,e,h,v=P[p]; a=A[p]; n=pol=='negatif'
        nv='n’' if e[0] in 'eê' else 'ne '
        if t=='present': return f'{s} {nv}{e} pas {a}' if n else f'{s} {e} {a}'
        if t=='passe': return f'{s} n’{h} pas été {a}' if n else (f'j’ai été {a}' if p=='1s' else f'{s} {h} été {a}')
        if t=='futur': return f'{s} ne {v} pas être {a}' if n else f'{s} {v} être {a}'
        return f"{'ne pas ' if n else ''}être {a}, avec « {s} »"
    return g
u.verbe('t9bel','t9bel','تقبل',['être accepté'],('b1-44-entretien',1,0),([('5errej','9bel'),('5errj','9ebl')],[('خرّج','قبل')]),etre(),'regulier','sentences.csv:14216','La source donne t9blat et t9blti ; les autres formes suivent le modèle de kteb, avec t- devant.',[
 "t9belt f l5edma! || J’ai été accepté|1 au |2travail !",
 "wach t9belti f jjami3a? || Est-ce que| tu as été accepté| à| l’université ?",
 "nadia t9eblat f had chcharika. || Nadia| a été acceptée| dans| cette| entreprise.",
 "Talabi t9bel lbare7. || Ma demande| a été acceptée| hier.",
 "ma_t9beltch had lmerra. || Je n’ai pas été accepté| cette| fois.",
 "nchallah ghadi_yt9bel ddousi. || Si Dieu veut,|2 le dossier |1sera accepté.",
 "t9belna f had lmedrasa. || Nous avons été acceptés| dans| cette| école.",
 "lwra9 lli 3Titkoum t9eblou. || Les papiers| que| je vous ai donnés| ont été acceptés."])
v=u.verbes[-1]; v['temps_absents']=[{'temps':'imperatif','raison':'On ne l’emploie presque pas.'}]; v['formes']=[f for f in v['formes'] if f['temps']!='imperatif']
u.verbe('tebbe3','tebbe3','تبّع',['suivre'],('a2-21-hotel',1,0),([('beddel','tebbe3'),('beddl','tebb3')],[('بدّل','تبّع')]),conj(['suis','suis','suit','suivons','suivez','suivent'],'suivi','suivre'),'regulier','sentences.csv:7831','La source donne tebbe3 et mtebbe3 ; les autres formes suivent le modèle de beddel.',[
 "kantebbe3 ddousi dyali koul_simana. || Je suis|2 mon |1dossier| chaque semaine.",
 "tebbe3 had lmara7il. || Suis| ces| étapes.",
 "wach tebbe3ti l5bar? || Est-ce que| tu as suivi| les nouvelles ?",
 "5aSSek ttebbe3{suivre} hadchi mezyan. || Tu dois| suivre| ça| de près.",
 "lmou7ami kaytebbe3 ddousi. || L’avocat| suit| le dossier.",
 "ma_tebbe3tch had lmousalsal. || Je n’ai pas suivi| cette| série.",
 "ghadi_ntebb3ou ddousi m3ak. || Nous allons suivre| le dossier| avec toi.",
 "nadia tebb3at chchikaya dyalha. || Nadia| a suivi|3 sa |2plainte."])

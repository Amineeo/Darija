from comp import *
u=Unite('b1-47-medias',('b1-47',)); u.theme='medias'
N=u.nom
N('jarida','جريدة','jarida','journal','le journal')
N('radyou','راديو','radyou','radio','la radio')
N('9anat','قناة','9anat','chaîne','la chaîne')
N('ma9al','مقال','ma9al','article','l’article')
N('2ichhar','إشهار','2ichhar','publicité','la publicité')
N('fisbouk','فيسبوك','fisbouk','Facebook','Facebook')
N('chabaka','شبكة','chabaka','réseau','le réseau')
N('koumountir','كومونطير','koumountir','commentaire','le commentaire')
N('kouneksyoun','كونيكسيون','kouneksyoun','connexion','la connexion')
N('siyasa','سياسة','siyasa','politique','la politique')
N('ra2is','رئيس','ra2is','président','le président')
N('7erb','حرب','7erb','guerre','la guerre')
N('2azma','أزمة','2azma','crise','la crise')
N('2icha3a','إشاعة','2icha3a','rumeur','la rumeur')
N('fDi7a','فضيحة','fdi7a','scandale','le scandale')
u.defs('''
2a5bar ; أخبار ; nom ; 2a5bar ; - ; nouvelles
l2a5bar ; الأخبار ; nom ; 2a5bar ; l.ال.a+2a5bar.أخبار.r ; les infos, les nouvelles
fl2a5bar ; فالأخبار ; nom ; 2a5bar ; f.ف.P+l.ال.a+2a5bar.أخبار.r ; aux infos
jjara2id ; الجرائد ; nom ; jarida ; j.ال.a+jara2id.جرائد.r ; les journaux
l3alam ; العالم ; nom ; l3alam ; l.ال.a+3alam.عالم.r ; le monde
kamira ; كاميرا ; nom ; kamira ; - ; caméra
lkamira ; الكاميرا ; nom ; kamira ; l.ال.a+kamira.كاميرا.r ; la caméra
oudyou ; أوديو ; nom ; oudyou ; - ; message vocal
chabakat ; شبكات ; nom ; chabaka ; chabak.شبك.r+at.ات.s ; réseaux
mzewwer ; مزوّر ; adjectif ; mzewwer ; - ; faux, falsifié
mzewwra ; مزوّرة ; adjectif ; mzewwer ; mzewwr.مزوّر.r+a.ة.s ; truquée, fausse
7a9i9i ; حقيقي ; adjectif ; 7a9i9i ; - ; vrai, réel
nSedde9 ; نصدّق ; verbe ; nsedde9 ; n.ن.p+Sedde9.صدّق.r ; croire, avec « je »
fehhemni ; فهّمني ; verbe ; fehhemni ; fehhem.فهّم.r+ni.ني.o ; explique-moi
fehhmatna ; فهّماتنا ; verbe ; fehhemni ; fehhm.فهّم.r+at.ات.s+na.نا.o ; elle nous a expliqué
fehhmou ; فهّمو ; verbe ; fehhemni ; fehhm.فهّم.r+ou.و.o ; il lui a expliqué
fehhemtini ; فهّمتيني ; verbe ; fehhemni ; fehhem.فهّم.r+ti.تي.s+ni.ني.o ; tu m’as expliqué
kayDe77ek ; كيضحّك ; verbe ; kayde77ek ; kay.كي.p+De77ek.ضحّك.r ; il fait rire
katDe77ek ; كتضحّك ; verbe ; kayde77ek ; kat.كت.p+De77ek.ضحّك.r ; elle fait rire, tu fais rire
katDe77ekna ; كتضحّكنا ; verbe ; kayde77ek ; kat.كت.p+De77ek.ضحّك.r+na.نا.o ; elle nous fait rire
De77ektini ; ضحّكتيني ; verbe ; kayde77ek ; De77ek.ضحّك.r+ti.تي.s+ni.ني.o ; tu m’as fait rire
yDe77kou ; يضحّكو ; verbe ; kayde77ek ; y.ي.p+De77k.ضحّك.r+ou.و.s ; faire rire, avec « ils »
kay5ewwef ; كيخوّف ; verbe ; kay5ewwef ; kay.كي.p+5ewwef.خوّف.r ; il fait peur
5ewweftini ; خوّفتيني ; verbe ; kay5ewwef ; 5ewwef.خوّف.r+ti.تي.s+ni.ني.o ; tu m’as fait peur
kan9erri ; كنقرّي ; verbe ; kan9erri ; kan.كن.p+9erri.قرّي.r ; j’enseigne
kat9erri ; كتقرّي ; verbe ; kan9erri ; kat.كت.p+9erri.قرّي.r ; tu enseignes, elle enseigne
nktachef ; نكتاشف ; verbe ; nktachef ; n.ن.p+ktachef.كتاشف.r ; découvrir, avec « je »
kanncher ; كننشر ; verbe ; kanncher ; kan.كن.p+ncher.نشر.r ; je publie
katncher ; كتنشر ; verbe ; kanncher ; kat.كت.p+ncher.نشر.r ; tu publies
ncher ; نشر ; verbe ; kanncher ; - ; il a publié
nchert ; نشرت ; verbe ; kanncher ; ncher.نشر.r+t.ت.s ; j’ai publié
nmse7 ; نمسح ; verbe ; nmse7 ; n.ن.p+mse7.مسح.r ; effacer, avec « je »
mse7 ; مسح ; verbe ; nmse7 ; - ; efface
mse7i ; مسحي ; verbe ; nmse7 ; mse7.مسح.r+i.ي.s ; efface, à une femme
mse7iha ; مسحيها ; verbe ; nmse7 ; mse7.مسح.r+i.ي.s+ha.ها.o ; efface-la, à une femme
mse7t ; مسحت ; verbe ; nmse7 ; mse7.مسح.r+t.ت.s ; j’ai effacé
ncharji ; نشارجي ; verbe ; ncharji ; n.ن.p+charji.شارجي.r ; télécharger, charger, avec « je »
kancharek ; كنشارك ; verbe ; charek ; kan.كن.p+charek.شارك.r ; je partage, je participe
ncharekha ; نشاركها ; verbe ; charek ; n.ن.p+charek.شارك.r+ha.ها.o ; la partager, avec « je »
charektha ; شاركتها ; verbe ; charek ; charek.شارك.r+t.ت.s+ha.ها.o ; je l’ai partagée
charkatha ; شاركاتها ; verbe ; charek ; chark.شارك.r+at.ات.s+ha.ها.o ; elle l’a partagée
charkouh ; شاركوه ; verbe ; charek ; chark.شارك.r+ou.و.s+h.ه.o ; ils l’ont partagé
charkiha ; شاركيها ; verbe ; charek ; chark.شارك.r+i.ي.s+ha.ها.o ; partage-la, à une femme
ma_tcharkihach ; ما تشاركيهاش ; verbe ; charek ; - ; ne la partage pas, à une femme
ma_tcharekch ; ما تشاركش ; verbe ; charek ; - ; ne partage pas
ma_kancharekch ; ما كنشاركش ; verbe ; charek ; - ; je ne partage pas
S7abi ; صحابي ; nom ; a1-01-sa7eb ; S7ab.صحاب.r+i.ي.o ; mes amis
Sa7ebti ; صاحبتي ; nom ; a1-01-sa7eb ; Sa7ebt.صاحبت.r+i.ي.o ; mon amie
Sa7ebtek ; صاحبتك ; nom ; a1-01-sa7eb ; Sa7ebt.صاحبت.r+ek.ك.o ; ton amie
ma_n3ref ; ما نعرف ; verbe ; a1-10-3ref ; - ; savoir, avec « sans que je »
3ell9na ; علّقنا ; verbe ; 3elle9 ; 3ell9.علّق.r+na.نا.s ; nous avons commenté
3ellemni ; علّمني ; verbe ; a2-26-t3ellem ; 3ellem.علّم.r+ni.ني.o ; apprends-moi
9ritou ; قريتو ; verbe ; a1-12-kan9ra ; 9ri.قري.r+t.ت.s+ou.و.o ; je l’ai lu
Sewwrou ; صوّرو ; verbe ; a1-02-tswira ; Sewwr.صوّر.r+ou.و.o ; il l’a filmé
Sewwrat ; صوّرات ; verbe ; a1-02-tswira ; Sewwr.صوّر.r+at.ات.s ; elle a filmé
SifTatha ; صيفطاتها ; verbe ; a1-14-sifet ; SifT.صيفط.r+at.ات.s+ha.ها.o ; elle l’a envoyée
fat ; فات ; verbe ; a2-18-l3am-lli-fat ; - ; il est passé
fat_l7al ; فات الحال ; expression ; - ; - ; c’est trop tard
galha ; ڭالها ; verbe ; b1-38-gal ; gal.ڭال.r+ha.ها.o ; il l’a dite
ma_ghadich_ykoun ; ما غاديش يكون ; verbe ; a1-02-kan ; - ; il n’y aura pas
jabetha ; جابتها ; verbe ; a2-17-jab ; jab.جاب.r+et.ت.s+ha.ها.o ; elle l’a apportée
kayjiw ; كيجيو ; verbe ; a1-05-ja ; kay.كي.p+ji.جي.r+w.و.s ; ils viennent
l3arbiya ; العربية ; nom ; - ; l.ال.a+3arbiya.عربية.r ; l’arabe
l5ebbaz ; الخبّاز ; nom ; - ; l.ال.a+5ebbaz.خبّاز.r ; le boulanger
labsin ; لابسين ; adjectif ; a1-11-labes ; labs.لابس.r+in.ين.s ; portant (des vêtements), au pluriel
merrakech ; مرّاكش ; nom ; - ; - ; Marrakech
met2ekda ; متأكدة ; adjectif ; a2-20-met2ekked ; met2ekd.متأكد.r+a.ة.s ; sûre
tt2ekdi ; تتأكدي ; verbe ; b1-46-nt2ekked ; t.ت.p+t2ekd.تأكد.r+i.ي.s ; vérifier, à une femme
ja ; جا ; verbe ; a1-05-ja ; - ; il est venu, il vient
jat ; جات ; verbe ; a1-05-ja ; ja.جا.r+t.ت.s ; elle est venue, elle vient
jay ; جاي ; adjectif ; a1-05-ja ; - ; il vient, il va venir
jaya ; جاية ; adjectif ; a1-05-ja ; jay.جاي.r+a.ة.s ; elle vient, elle va venir
3liha ; عليها ; preposition ; - ; 3li.علي.P+ha.ها.o ; sur elle, avec 3elle9 : la
wili ; ويلي ; expression ; - ; - ; oh là là
ya5dou ; ياخدو ; verbe ; a1-09-5da ; ya5d.ياخد.r+ou.و.s ; prendre, avec « ils »
l5barat ; الخبارات ; nom ; a2-18-5bar ; - ; les infos, les nouvelles
9ritiha ; قريتيها ; verbe ; a1-12-kan9ra ; 9ri.قري.r+ti.تي.s+ha.ها.o ; tu l’as lue
sme3tou ; سمعتو ; verbe ; a2-21-sme3t ; sme3.سمع.r+t.ت.s+ou.و.o ; je l’ai entendu
sme3tha ; سمعتها ; verbe ; a2-21-sme3t ; sme3.سمع.r+t.ت.s+ha.ها.o ; je l’ai entendue
7a9i9iya ; حقيقية ; adjectif ; 7a9i9i ; 7a9i9i.حقيقي.r+ya.ة.s ; vraie, réelle
l7a9i9i ; الحقيقي ; adjectif ; 7a9i9i ; l.ال.a+7a9i9i.حقيقي.r ; le vrai
l7a9i9iya ; الحقيقية ; adjectif ; 7a9i9i ; - ; la vraie
nteyye9 ; نتيّق ; verbe ; b1-38-kanti9 ; n.ن.p+teyye9.تيّق.r ; croire, avec « je »
hhh ; ههه ; expression ; - ; - ; ha ha
SifTou ; صيفطو ; verbe ; a1-14-sifet ; SifT.صيفط.r+ou.و.o ; envoie-le
SifTatou ; صيفطاتو ; verbe ; a1-14-sifet ; SifT.صيفط.r+at.ات.s+ou.و.o ; elle l’a envoyé
ma_cheftouch ; ما شفتوش ; verbe ; a1-02-chaf ; - ; je ne l’ai pas vu
jabetou ; جابتو ; verbe ; a2-17-jab ; jab.جاب.r+et.ت.s+ou.و.o ; elle l’a apporté
charkih ; شاركيه ; verbe ; charek ; chark.شارك.r+i.ي.s+h.ه.o ; partage-le, à une femme
ma_tcharkihch ; ما تشاركيهش ; verbe ; charek ; - ; ne le partage pas, à une femme
loudyou ; الأوديو ; nom ; oudyou ; l.ال.a+oudyou.أوديو.r ; le message vocal
lksida ; الكسيدة ; nom ; a2-35-ksida ; - ; l’accident
faDi7a ; فضيحة ; nom ; fdi7a ; - ; scandale
nihayat ; نهاية ; nom ; - ; - ; la fin de
jipies ; جيپييس ; nom ; - ; - ; GPS
ma_kay7tajch ; ما كيحتاجش ; verbe ; - ; - ; il n’a pas besoin
jtima3iya ; اجتماعية ; adjectif ; - ; - ; sociale, sociaux
instagram ; انستڭرام ; nom ; - ; - ; Instagram
mirikan ; ميريكان ; nom ; - ; - ; les États-Unis
kanhDerou ; كنهضرو ; verbe ; - ; kan.كن.p+hDer.هضر.r+ou.و.s ; nous parlons
ghanhDerou ; غنهضرو ; verbe ; - ; - ; nous allons parler
kantsennaw ; كنتسنّاو ; verbe ; a1-14-tsenna ; kan.كن.p+tsenna.تسنّا.r+w.و.s ; nous attendons
Sak ; صاك ; nom ; a1-11-sak ; - ; sac
l7oubb ; الحبّ ; nom ; b1-43-7oubb ; l.ال.a+7oubb.حبّ.r ; l’amour
ma_9aderch ; ما قادرش ; expression ; - ; - ; je ne peux pas
ma_kayDe77ekch ; ما كيضحّكش ; verbe ; kayde77ek ; - ; ce n’est pas drôle
9errini ; قرّيني ; verbe ; kan9erri ; 9erri.قرّي.r+ni.ني.o ; enseigne-moi
tta9afa ; الثقافة ; nom ; - ; t.ال.a+ta9afa.ثقافة.r ; la culture
lhindiya ; الهندية ; adjectif ; - ; l.ال.a+hindiya.هندية.r ; indienne
ism ; اسم ; nom ; - ; - ; nom
mousta3ar ; مستعار ; adjectif ; - ; - ; d’emprunt, faux
lwse5 ; الوسخ ; nom ; - ; l.ال.a+wse5.وسخ.r ; la saleté
serwali ; سروالي ; nom ; a1-11-serwal ; serwal.سروال.r+i.ي.o ; mon pantalon
nl9a ; نلقا ; verbe ; a2-22-l9a ; n.ن.p+l9a.لقا.r ; trouver, avec « je »
ycharji ; يشارجي ; verbe ; ncharji ; y.ي.p+charji.شارجي.r ; télécharger, avec « il »
lktouba ; الكتوبا ; nom ; a1-12-ktab ; l.ال.a+ktouba.كتوبا.r ; les livres
herrest ; هرّست ; verbe ; - ; herres.هرّس.r+t.ت.s ; j’ai cassé
kanSewwer ; كنصوّر ; verbe ; a1-02-tswira ; kan.كن.p+Sewwer.صوّر.r ; je filme, je photographie
lvidyouwat ; الڤيديوات ; nom ; a2-30-vidyou ; - ; les vidéos
ghancharek ; غنشارك ; verbe ; charek ; - ; je vais partager
tcharek ; تشارك ; verbe ; charek ; t.ت.p+charek.شارك.r ; participer, avec « tu »
b3da ; بعدا ; adverbe ; - ; - ; quand même, d’abord
ijtima3 ; اجتماع ; nom ; a2-28-jtima3 ; - ; réunion
wata2i9i ; وثائقي ; adjectif ; - ; - ; documentaire
ma_kay9oulch ; ما كيقولش ; verbe ; b1-38-gal ; - ; il ne dit pas
rebbi ; ربّي ; nom ; - ; - ; mon Dieu
7tta_7aja ; حتى حاجة ; expression ; - ; - ; rien
ma_w93at ; ما وقعات ; verbe ; a2-18-w9e3 ; - ; n’est arrivée
wa9e3 ; واقع ; adjectif ; a2-18-w9e3 ; - ; en train de se passer
mennek ; منّك ; preposition ; a1-01-men ; menn.منّ.P+ek.ك.o ; de toi
rrisala ; الرسالة ; nom ; - ; r.ال.a+risala.رسالة.r ; la lettre
SSa3i9a ; الصاعقة ; nom ; - ; S.ال.a+Sa3i9a.صاعقة.r ; la foudre
9derti ; قدرتي ; verbe ; b1-40-9der ; - ; tu as pu
ya ; يا ; expression ; - ; - ; ô, ah
ytferrjou ; يتفرّجو ; verbe ; a2-30-tferrej ; y.ي.p+tferrj.تفرّج.r+ou.و.s ; regarder, avec « ils »
kaytferrej ; كيتفرّج ; verbe ; a2-30-tferrej ; kay.كي.p+tferrej.تفرّج.r ; il regarde
''')
u.verbe('charek','charek','شارك',['partager','participer'],('a2-25-invitations',1,0),([('3awen','charek'),('3awn','chark')],[('عاون','شارك')]),conj(['partage','partages','partage','partageons','partagez','partagent'],'partagé','partager'),'regulier','sentences.csv:7834','La source donne ncharek et charekti ; les autres formes suivent le modèle de 3awen. Sur les réseaux, on entend aussi partaja, du français.',[
 "charekt lvidyou m3a S7abi. || J’ai partagé| la vidéo| avec| mes amis.",
 "wach charekti had lma9al? || Est-ce que| tu as partagé| cet| article ?",
 "nadia charkat ttSwira f fisbouk. || Nadia| a partagé| la photo| sur| Facebook.",
 "ma_kancharekch l2a5bar bla ma_n3ref. || Je ne partage pas| les nouvelles| sans| savoir.",
 "charek m3aya rrabiT, 3afak. || Partage| avec moi| le lien,| s’il te plaît.",
 "ghadi_ncharkou ttSawer lyoum. || Nous allons partager| les photos| aujourd’hui.",
 "nnas charkou had l5bar bezzaf. || Les gens|1 ont |4beaucoup |1partagé |2cette |3nouvelle.",
 "kancharek m3ahoum f had lmechrou3. || Je participe| avec eux| à| ce| projet."])
u.verbe('3elle9','3elle9','علّق',['commenter'],('a2-21-hotel',1,0),([('beddel','3elle9'),('beddl','3ell9')],[('بدّل','علّق')]),conj(['commente','commentes','commente','commentons','commentez','commentent'],'commenté','commenter',True),'regulier','sentences.csv:142','La source donne kay3elle9 3la ; les autres formes suivent le modèle de beddel.',[
 "3elle9t 3la had lma9al. || J’ai commenté|1,2 cet| article.",
 "wach 3elle9ti 3la ttSwira? || Est-ce que| tu as commenté|2,3 la photo ?",
 "nadia 3ell9at 3la lvidyou. || Nadia| a commenté|2,3 la vidéo.",
 "nnas kay3ell9ou 3la koulchi. || Les gens| commentent|2,3 tout.",
 "ma_kan3elle9ch 3la ssiyasa. || Je ne commente pas|1,2 la politique.",
 "ghadi_n3elle9 3la l2a5bar. || Je vais commenter|1,2 les infos.",
 "3elle9 3la ttSwira dyali! || Commente|1,3 ma |2photo !",
 "3ell9na 3la lmaTch. || Nous avons commenté|1,2 le match."])

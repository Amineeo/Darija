from comp import *
u=Unite('b2-91-projet',('b2-91',)); u.theme='travail'
def el(g): return lambda t,p,pol: re.sub(r'\b(j|n)e (?=[aeéèiou])',r'\1’',g(t,p,pol))
def pron(pres,part,inf,voyelle=False):
    "verbe français pronominal ; pres : 6 formes sans le pronom"
    I={'1s':0,'2sm':1,'2sf':1,'3sm':2,'3sf':2,'1p':3,'2p':4,'3p':5}; SU=['je','tu','il','nous','vous','ils']
    ME=['me','te','se','nous','vous','se']; ET=['me suis','t’es','s’est','nous sommes','vous êtes','se sont']; VA=['vais','vas','va','allons','allez','vont']
    def g(t,p,pol):
        i=I[p]; n=pol=='negatif'; s='elle' if p=='3sf' else SU[i]
        a=part+('e' if p in('2sf','3sf') else 's' if i>2 and not part.endswith('s') else '')
        m=ME[i][0]+'’' if voyelle and i in(0,1,2,5) else ME[i]+' '
        if t=='present': return f"{s} ne {m}{pres[i]} pas" if n else f"{s} {m}{pres[i]}"
        if t=='passe': return f"{s} ne {ET[i]} pas {a}" if n else f"{s} {ET[i]} {a}"
        if t=='futur': return f"{s} ne {VA[i]} pas {m}{inf}" if n else f"{s} {VA[i]} {m}{inf}"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{m}{inf}, avec « {s} »"
        return f"{'ne pas ' if n else ''}{m}{inf}, ordre, avec « {s} »"
    return g
u.defs('''
l5eTwa_jjayya ; الخطوة الجاية ; expression ; l5etwa-jjayya ; - ; la prochaine étape
l2awlawiyat ; الأولويات ; nom ; l2awlawiyat ; - ; les priorités
msta3edd ; مستعدّ ; adjectif ; msta3edd ; - ; prêt, disposé
msta3edda ; مستعدّة ; adjectif ; msta3edd ; - ; prête, disposée
msta3eddin ; مستعدّين ; adjectif ; msta3edd ; - ; prêts, disposés
ma_msta3eddch ; ما مستعدّش ; adjectif ; msta3edd ; - ; pas prêt
ma_msta3eddach ; ما مستعدّاش ; adjectif ; msta3edd ; - ; pas prête
moujoud ; موجود ; adjectif ; moujoud ; - ; disponible, présent
moujouda ; موجودة ; adjectif ; moujoud ; - ; disponible, au féminin
moujoudin ; موجودين ; adjectif ; moujoud ; - ; disponibles, au pluriel
kima_blanit ; كيما بلانيت ; expression ; kima-blanit ; - ; comme je l’avais prévu
kima_blanina ; كيما بلانينا ; expression ; kima-blanit ; - ; comme nous l’avions prévu
9errebt_nsali ; قرّبت نسالي ; expression ; 9errebt-nsali ; - ; j’ai presque fini
9errebna_nsaliw ; قرّبنا نساليو ; expression ; 9errebt-nsali ; - ; nous avons presque fini
9errebti_tsali ; قرّبتي تسالي ; expression ; 9errebt-nsali ; - ; tu as presque fini
9errebt_nsalih ; قرّبت نساليه ; expression ; 9errebt-nsali ; - ; je l’ai presque fini
ka_fari9 ; كفريق ; expression ; ka-fari9 ; - ; en équipe
mnin_nebda ; منين نبدا ; expression ; mnin-nbda ; - ; par où commencer (moi)
mnin_nebdaw ; منين نبداو ; expression ; mnin-nbda ; - ; par où commencer (nous)
7tal_daba ; حتال دابا ; adverbe ; 7tal-daba ; - ; jusqu’à présent
b3da ; بعدا ; adverbe ; b3da ; - ; d’abord
lli9a2 ; اللقاء ; nom ; lli9a2 ; - ; la réunion, la rencontre
lfaDl ; الفضل ; nom ; lfadl ; - ; le mérite
me7taj ; محتاج ; adjectif ; me7taj ; - ; qui a besoin (de)
me7taja ; محتاجة ; adjectif ; me7taj ; - ; qui a besoin, au féminin
me7tajin ; محتاجين ; adjectif ; me7taj ; - ; qui ont besoin, au pluriel
mTewwe3 ; متطوّع ; adjectif ; mtewwe3 ; - ; bénévole, volontaire
mTewwe3a ; متطوّعة ; adjectif ; mtewwe3 ; - ; bénévole, au féminin
mTewwe3in ; متطوّعين ; adjectif ; mtewwe3 ; - ; bénévoles, au pluriel
lli_3lina ; اللي علينا ; expression ; lli-3lina ; - ; ce que nous avons à
lli_3liya ; اللي عليّ ; expression ; lli-3lina ; - ; ce que j’ai à
koulchi_wajed ; كولشي واجد ; expression ; koulchi-wajed ; - ; tout est prêt
lhadaf ; الهدف ; nom ; a2-26-hadaf ; - ; le but
hadafna ; هدفنا ; nom ; a2-26-hadaf ; hadaf.هدف.r+na.نا.o ; notre but
lwlad ; الولاد ; nom ; a1-02-weld ; - ; les enfants
nddiw ; نديّو ; verbe ; - ; - ; emporter, avec « nous »
ma_kaytkellef ; ما كيتكلّف ; verbe ; tkellef ; - ; il ne s’occupe pas (avec walou)
yhezz ; يهزّ ; verbe ; - ; - ; porter, avec « il »
nhezz ; نهزّ ; verbe ; - ; - ; porter, avec « je »
TTSawer ; التصاور ; nom ; a2-20-tsawer ; T.ال.a+TSawer.تصاور.r ; les photos
yghselou ; يغسلو ; verbe ; a1-12-kanghsel ; - ; le laver, avec « il »
tghsel ; تغسل ; verbe ; a1-12-kanghsel ; - ; laver, avec « tu »
nghselou ; نغسلو ; verbe ; a1-12-kanghsel ; - ; laver, avec « nous »
femm ; فمّ ; nom ; - ; - ; une bouche
kla_llista ; كلا الليستا ; expression ; - ; - ; il a mangé la liste
klaha ; كلاها ; verbe ; a1-04-kla ; kla.كلا.r+ha.ها.o ; il l’a mangée
jitou ; جيتو ; verbe ; a1-05-ja ; - ; vous êtes venus
fari9 ; فريق ; nom ; ka-fari9 ; - ; une équipe
kan5edmou ; كنخدمو ; verbe ; a1-12-5dem ; - ; nous travaillons
n5edmou ; نخدمو ; verbe ; a1-12-5dem ; - ; travailler, avec « nous »
nwejjdou ; نوجّدو ; verbe ; a2-20-wejjed ; - ; préparer, avec « nous »
wejjedna ; وجّدنا ; verbe ; a2-20-wejjed ; - ; nous avons préparé
salina ; سالينا ; verbe ; a1-06-sala ; - ; nous avons fini
ma_salinach ; ما ساليناش ; verbe ; a1-06-sala ; - ; nous n’avons pas fini
kayddiw ; كيديّو ; verbe ; - ; - ; ils emportent, ils prennent
lmeT3am ; المطعم ; nom ; - ; - ; le restaurant
l7youT ; الحيوط ; nom ; - ; - ; les murs
ma_kan5edmouch ; ما كنخدموش ; verbe ; a1-12-5dem ; - ; nous ne travaillons pas
yddi ; يدّي ; verbe ; - ; - ; prendre, emporter, avec « il »
yjiw ; يجيو ; verbe ; a1-05-ja ; - ; venir, avec « ils »
yji ; يجي ; verbe ; a1-05-ja ; - ; venir, avec « il »
nSebghou ; نصبغو ; verbe ; - ; - ; peindre, avec « nous »
nzewwe9 ; نزوّق ; verbe ; - ; - ; décorer, avec « je »
l9ari ; القاري ; nom ; - ; - ; le lecteur
9rat ; قرات ; verbe ; - ; - ; elle a lu
kan9ra ; كنقرا ; verbe ; - ; - ; je lis, j’étudie
ma_kan3refch ; ما كنعرفش ; verbe ; a1-10-3ref ; - ; je ne sais pas
ne9ra ; نقرا ; verbe ; - ; - ; lire, avec « je »
wSelna ; وصلنا ; verbe ; a1-16-wsel ; - ; nous sommes arrivés
n3eyyTou ; نعيّطو ; verbe ; a1-14-3eyyet ; - ; appeler, avec « nous »
nSifTou ; نصيفطو ; verbe ; a1-14-sifet ; - ; envoyer, avec « nous »
dda3awat ; الدعوات ; nom ; - ; - ; les invitations
ndirouh ; نديروه ; verbe ; - ; ndirou.نديرو.r+h.ه.o ; le faire, avec « nous »
wejjdou ; وجّدو ; verbe ; a2-20-wejjed ; - ; ils ont préparé
b9at ; بقات ; verbe ; b1-40-b9a ; - ; il reste, avec un nom féminin
''')
Tm=('a2-26-projets',0,0); Dm=('a1-14-telephone',0,0)
u.verbe('tkellef','tkellef','تكلّف',['s’occuper, se charger (de, avec b)'],Tm,([('t3ellem','tkellef'),('t3ellm','tkellf'),('3ellem','kellef'),('3ellm','kellf')],[('تعلّم','تكلّف')]),pron(['occupe','occupes','occupe','occupons','occupez','occupent'],'occupé','occuper',True),'regulier','sentences.csv:6352','La source donne « ana ntkellef b lmeT3am » ; les autres formes suivent le modèle de t3ellem.',[
 "ana ntkellef b lmeT3am, w nta 3eyyeT 3la S7abek. || Moi,| je m’occupe| du| restaurant,| et| toi,| appelle|7,8 tes amis.",
 "chkoun ghadi ytkellef b TTSawer? || Qui|1,2 va s’occuper|3 des| photos ?",
 "tkellefti b koulchi, choukran! || Tu t’es occupé| de| tout,| merci !",
 "7mati kattkellef b l3cha. || Ma belle-mère| s’occupe| du| dîner.",
 "ma_kantkellefch b lflous, 3afak. || Je ne m’occupe pas| de| l’argent,| s’il te plaît.",
 "tkellef b jjmel, ana 3eyyan. || Occupe-toi| du| chameau,| moi,| je suis fatigué.",
 "tkellfou b lwlad, w 7na b lmakla. || Ils se sont occupés| des| enfants,| et| nous,| de| la nourriture.",
 "ghadi ntkellfou b l5edma ka_fari9. ||0,1 Nous allons nous occuper| du| travail| en équipe."])
u.verbe('neddem','neDDem','نظّم',['organiser'],Dm,([('3eyyeT','neDDem'),('3eyyT','neDDm')],[('عيّط','نظّم')]),el(conj(['organise','organises','organise','organisons','organisez','organisent'],'organisé','organiser')),'regulier','sentences.csv:5816','La source donne « ghadi nDDem » ; les autres formes suivent le modèle de 3eyyeT.',[
 "neDDem we9tek! || Organise| ton temps !",
 "neDDemna wa7ed l7efla f ddouwar. || Nous avons organisé|1,2 une fête|3 au| village.",
 "kanneDDem lktouba dyali b lloun. || J’organise|2 mes|1 livres|3 par| couleur.",
 "chkoun neDDem had lli9a2? || Qui| a organisé| cette| réunion ?",
 "ghadi tneDDem 5ti l3ers. ||2 Ma sœur|0,1 va organiser|3 le mariage.",
 "neDDmou l5edma b3da. || Organisez| le travail| d’abord.",
 "kayneDDmou maTch koul nhar_l7edd. || Ils organisent| un match| chaque| dimanche.",
 "ma_neDDemtch lwra9 mazal. || Je n’ai pas| organisé| les papiers| encore.".replace("|| Je n’ai pas| organisé| les papiers| encore.","|| Je n’ai pas|2 encore|0 organisé|1 les papiers.")])

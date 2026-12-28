from comp import *
u=Unite('b1-43-emotions',('b1-43',)); u.theme='emotions'
N=u.nom
N('5ouf','خوف','5ouf','peur','la peur')
N('fer7a','فرحة','fer7a','joie','la joie')
N('7oubb','حبّ','7oubb','amour','l’amour')
N('mzaj','مزاج','mzaj','humeur','l’humeur')
N('2i7sas','إحساس','2i7sas','sentiment','le sentiment')
u.defs('''
7zin ; حزين ; adjectif ; 7zin ; - ; triste
7zina ; حزينة ; adjectif ; 7zin ; 7zin.حزين.r+a.ة.s ; triste, au féminin
kanghir ; كنغير ; verbe ; kanghir ; kan.كن.p+ghir.غير.r ; je suis jaloux
mt7emmes ; متحمّس ; adjectif ; mt7emmes ; - ; enthousiaste
mt7emmsa ; متحمّسة ; adjectif ; mt7emmes ; mt7emms.متحمّس.r+a.ة.s ; enthousiaste, au féminin
mSdoum ; مصدوم ; adjectif ; msdoum ; - ; choqué
mSdouma ; مصدومة ; adjectif ; msdoum ; mSdoum.مصدوم.r+a.ة.s ; choquée
nadem ; نادم ; adjectif ; nadem ; - ; qui regrette
nadma ; نادمة ; adjectif ; nadem ; nadm.نادم.r+a.ة.s ; qui regrette, au féminin
mtwetter ; متوتّر ; adjectif ; mtwetter ; - ; tendu
mtwettra ; متوتّرة ; adjectif ; mtwetter ; mtwettr.متوتّر.r+a.ة.s ; tendue
kankreh ; كنكره ; verbe ; kankreh ; kan.كن.p+kreh.كره.r ; je déteste
ma_krehtch ; ما كرهتش ; expression ; ma-krehtch ; - ; j’aimerais bien
7chemt ; حشمت ; verbe ; 7chemt ; 7chem.حشم.r+t.ت.s ; j’ai été gêné
7chemti ; حشمتي ; verbe ; 7chemt ; 7chem.حشم.r+ti.تي.s ; tu as été gêné
kan7chem ; كنحشم ; verbe ; 7chemt ; kan.كن.p+7chem.حشم.r ; je suis gêné, je deviens timide
ma_t7chemch ; ما تحشمش ; verbe ; 7chemt ; - ; ne sois pas gêné
mou7rij ; محرج ; adjectif ; mou7rij ; - ; gênant
b9a_fiya_l7al ; بقا فيا الحال ; expression ; b9a-fiya-l7al ; - ; ça m’a fait de la peine
mfe99eS ; مفقّص ; adjectif ; mfe99es ; - ; contrarié
raDi ; راضي ; adjectif ; radi ; - ; satisfait
raDya ; راضية ; adjectif ; radi ; raDy.راضي.r+a.ة.s ; satisfaite
gales ; ڭالس ; adjectif ; gales ; - ; assis
galsa ; ڭالسة ; adjectif ; gales ; gals.ڭالس.r+a.ة.s ; assise
galsin ; ڭالسين ; adjectif ; gales ; gals.ڭالس.r+in.ين.s ; assis, au pluriel
kaygles ; كيڭلس ; verbe ; a2-18-gles ; kay.كي.p+gles.ڭلس.r ; il s’assoit
gelsat ; ڭلسات ; verbe ; a2-18-gles ; gels.ڭلس.r+at.ات.s ; elle s’est assise
wa9ef ; واقف ; adjectif ; wa9ef ; - ; debout
wa9fa ; واقفة ; adjectif ; wa9ef ; wa9f.واقف.r+a.ة.s ; debout, au féminin
nacheT ; ناشط ; adjectif ; nachet ; - ; de bonne humeur
nachTa ; ناشطة ; adjectif ; nachet ; nachT.ناشط.r+a.ة.s ; de bonne humeur, au féminin
kay5le3 ; كيخلع ; verbe ; kay5le3 ; kay.كي.p+5le3.خلع.r ; ça fait peur
kaybtasem ; كيبتسم ; verbe ; kaybtasem ; kay.كي.p+btasem.بتسم.r ; il sourit
btasmat ; بتسمات ; verbe ; kaybtasem ; btasm.بتسم.r+at.ات.s ; elle a souri
3yit_men ; عييت من ; expression ; 3yit-men ; - ; j’en ai assez de
3yit_mennek ; عييت منّك ; expression ; 3yit-men ; - ; j’en ai assez de toi
mrewwen ; مروّن ; adjectif ; mrewwen ; - ; perturbé
chouja3 ; شجاع ; adjectif ; chouja3 ; - ; courageux
kant7emmel ; كنتحمّل ; verbe ; kant7emmel ; kan.كن.p+t7emmel.تحمّل.r ; je supporte
ma_kant7emmelch ; ما كنتحمّلش ; verbe ; kant7emmel ; - ; je ne supporte pas
nt7emmel ; نتحمّل ; verbe ; kant7emmel ; n.ن.p+t7emmel.تحمّل.r ; supporter, avec « je »
tfaje2t ; تفاجأت ; verbe ; tfaje2t ; tfaje2.تفاجأ.r+t.ت.s ; j’ai été surpris
m5nou9 ; مخنوق ; adjectif ; m5nou9 ; - ; oppressé
m5nou9a ; مخنوقة ; adjectif ; m5nou9 ; m5nou9.مخنوق.r+a.ة.s ; oppressée
mtfa2el ; متفاءل ; adjectif ; mtfa2el ; - ; optimiste
mtfa2la ; متفاءلة ; adjectif ; mtfa2el ; mtfa2l.متفاءل.r+a.ة.s ; optimiste, au féminin
kan7ess_b_rasi ; كنحسّ براسي ; expression ; a2-23-7ess ; - ; je me sens
kat7ess_b_rasek ; كتحسّ براسك ; expression ; a2-23-7ess ; - ; tu te sens
kat7ess_b_rasha ; كتحسّ براسها ; expression ; a2-23-7ess ; - ; elle se sent
kay7ess_b_rasou ; كيحسّ براسو ; expression ; a2-23-7ess ; - ; il se sent
ma_kan7ess_b_walou ; ما كنحسّ بوالو ; expression ; a2-23-7ess ; - ; je ne ressens rien
5ayfin ; خايفين ; adjectif ; a2-18-5eft ; 5ayf.خايف.r+in.ين.s ; qui ont peur
ma_5ayefch ; ما خايفش ; adjectif ; a2-18-5eft ; - ; je n’ai pas peur
ma_5ayfach ; ما خايفاش ; adjectif ; a2-18-5eft ; - ; je n’ai pas peur, dit par une femme
na3sin ; ناعسين ; adjectif ; a1-12-na3es ; na3s.ناعس.r+in.ين.s ; endormis
menach ; منّاش ; interrogatif ; - ; - ; de quoi
ma_kan7melch ; ما كنحملش ; verbe ; - ; - ; je ne supporte pas
mmi ; مّي ; nom ; a1-02-lwalida ; - ; ma mère
bikoum ; بيكم ; preposition ; - ; bi.بي.r+koum.كم.o ; de vous
kanchoufek ; كنشوفك ; verbe ; a1-02-chaf ; kan.كن.p+chouf.شوف.r+ek.ك.o ; je te vois
katchoufha ; كتشوفها ; verbe ; a1-02-chaf ; kat.كت.p+chouf.شوف.r+ha.ها.o ; tu la vois
kan3erfouha ; كنعرفوها ; verbe ; a1-10-3ref ; kan.كن.p+3erf.عرف.r+ou.و.s+ha.ها.o ; nous la connaissons
kankoun ; كنكون ; verbe ; a1-02-kan ; kan.كن.p+koun.كون.r ; je suis, d’habitude
ma_tkounch ; ما تكونش ; verbe ; a1-02-kan ; - ; ne sois pas
ma_galt ; ما ڭالت ; verbe ; b1-38-gal ; - ; elle n’a… dit, avec walou
ma_tghewwetch ; ما تغوّتش ; verbe ; b1-38-kanghewwet ; - ; ne crie pas
banet ; بانت ; verbe ; b1-39-ban ; ban.بان.r+et.ت.s ; elle est apparue
s9eTti ; سقطتي ; verbe ; a2-29-s9ett ; s9eT.سقط.r+ti.تي.s ; tu as échoué
D7ekat ; ضحكات ; verbe ; a2-18-d7ekt ; D7ek.ضحك.r+at.ات.s ; elle a ri
twe77echtou ; توحّشتو ; verbe ; a1-16-twe77echt ; twe77ech.توحّش.r+t.ت.s+ou.و.o ; il me manque
ghadi_ntwe77echek ; غادي نتوحّشك ; verbe ; a1-16-twe77echt ; - ; tu vas me manquer
kay9ell9ek ; كيقلّقك ; verbe ; a2-21-m9elle9 ; kay.كي.p+9ell9.قلّق.r+ek.ك.o ; il t’inquiète
nl3eb ; نلعب ; verbe ; a1-15-l3eb ; n.ن.p+l3eb.لعب.r ; jouer, avec « je »
''')
def etat(pres,aux,part,inf):
    "« avoir peur », « être content » : aux = verbe conjugué au présent (6), part = reste au passé, inf = infinitif"
    P={'1s':0,'2sm':1,'2sf':1,'3sm':2,'3sf':2,'1p':3,'2p':4,'3p':5}; S={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    AV=['ai','as','a','avons','avez','ont']; AL=['vais','vas','va','allons','allez','vont']
    def g(t,p,pol):
        i=P[p]; s=S[p]; n=pol=='negatif'; r=pres(p); v=aux[i]; el=v[0] in 'aeo'
        if t=='present':
            if n: return f"{s} n{'’' if el else 'e '}{v} pas {r}"
            return f"{'j’' if i==0 and el else s+' '}{v} {r}"
        if t=='passe': return f"{s} n’{AV[i]} pas {part(p)}" if n else (f"j’ai {part(p)}" if i==0 else f"{s} {AV[i]} {part(p)}")
        if t=='futur': return f"{s} ne {AL[i]} pas {inf(p)}" if n else f"{s} {AL[i]} {inf(p)}"
        if t=='forme_courte': return f"{'ne pas ' if n else ''}{inf(p)}, avec « {s} »"
        return f"{'ne pas ' if n else ''}{inf(p)}, ordre, avec « {s} »"
    return g
acc=lambda p:'content'+{'2sf':'e','3sf':'e','1p':'s','2p':'s','3p':'s'}.get(p,'')
u.verbe('5af','5af','خاف',['avoir peur'],('a2-34-animaux',1,0),([('bat','5af'),('bet','5ef')],[('بتّ','خفت'),('بتنا','خفنا'),('بات','خاف')]),etat(lambda p:'peur',['ai','as','a','avons','avez','ont'],lambda p:'eu peur',lambda p:'avoir peur'),'creux','sentences.csv:21','La source donne kan5af, kat5af, n5af et 5af ; les autres formes suivent le modèle de bat.',[
 "kan5af men lklab. || J’ai peur| des|2 chiens.",
 "wach kat5af{tu_as_peur} men DDlam{l’obscurité}? || Est-ce que| tu as peur| du|3 noir ?",
 "ma_t5afch{n’aie_pas_peur,_à_un_homme}, ana m3ak. || N’aie pas peur,| je suis| avec toi.",
 "5eft bezzaf lbare7. || 0J’ai eu |1très |0peur |2hier.",
 "salma 5afet men lmouch. || Salma| a eu peur| du|3 chat.",
 "ma_kan5afch men ssafar. || Je n’ai pas peur| des|2 voyages.",
 "ghadi_t5af{elle_va_avoir_peur} ila sem3at{elle_entend} hadchi. || Elle va avoir peur| si| elle entend| ça.",
 "ddrari kay5afou men TTbib. || Les enfants| ont peur| du|3 médecin."])
u.verbe('fre7','fre7','فرح',['être content','se réjouir'],('a2-30-loisirs',0,0),([('sme3','fre7'),('sem3','fer7'),('sm3','fr7')],[('سمع','فرح')]),etat(acc,['suis','es','est','sommes','êtes','sont'],lambda p:'été '+acc(p),lambda p:'être '+acc(p)),'regulier','sentences.csv:1623','La source donne fre7t et kanfre7 ; les autres formes suivent le modèle de sme3.',[
 "fre7t melli cheftek. || J’ai été content| quand| je t’ai vu.",
 "jedda fer7at bikoum. || Grand-mère| a été contente| de vous voir.",
 "kanfre7 melli kanchoufek. || Je suis content| quand| je te vois.",
 "wach fre7ti b lkadou? || Est-ce que| tu as été content| du|3 cadeau ?",
 "ghadi_yfer7ou bezzaf. || Ils vont être |1très |0contents.",
 "ma_fre7ch b nnatija. || Il n’a pas été content| du|2 résultat.",
 "S7abi fer7ou liya. || Mes amis| ont été contents| pour moi.",
 "5aSSek tfre7{être_content,_avec_«_tu_»}! || Tu devrais| être content !"])

import re
from comp import *
u=Unite('b2-70-expressions',('b2-70',)); u.theme='conversation'
N=u.nom
def etre(pres,part,inf):
    P={'1s':0,'2sm':1,'2sf':1,'3sm':2,'3sf':2,'1p':3,'2p':4,'3p':5}
    ET=['suis','es','est','sommes','êtes','sont']; b=conj(pres,part,inf); S={'1s':'je','2sm':'tu','2sf':'tu','3sm':'il','3sf':'elle','1p':'nous','2p':'vous','3p':'ils'}
    def g(t,p,pol):
        if t!='passe': return b(t,p,pol)
        x=part+('e' if p in('2sf','3sf') else 's' if p in('1p','2p','3p') else ''); e=ET[P[p]]
        if pol=='negatif': return f"{S[p]} {'n’' if e[0] in 'eê' else 'ne '}{e} pas {x}"
        return f"{S[p]} {e} {x}"
    return g
N('wa9a7a','وقاحة','wa9a7a','insolence','l’insolence')
u.defs('''
ya_salam ; يا سلام ; expression ; ya-salam ; - ; magnifique ! ou, avec ironie, eh bien bravo !
ya_laTif ; يا لطيف ; expression ; ya-ltif ; - ; oh là là !
tfou ; تفو ; expression ; tfou ; - ; zut !
ya_rebbi ; يا ربّي ; expression ; ya-rebbi ; - ; mon Dieu !
moudhich ; مدهش ; adjectif ; moudhich ; - ; étonnant, incroyable
moudhicha ; مدهشة ; adjectif ; moudhich ; moudhich.مدهش.r+a.ة.s ; étonnante, incroyable
ma_tgoulhach ; ما تڭولهاش ; expression ; ma-tgoulhach ; - ; sans blague !
ma_tgoulihach ; ما تڭوليهاش ; expression ; ma-tgoulhach ; - ; sans blague ! (à une femme)
mezyana_fik ; مزيانة فيك ; expression ; mezyana-fik ; - ; bien fait pour toi
mezyana_fiya ; مزيانة فيا ; expression ; mezyana-fik ; - ; bien fait pour moi
mezyana_fih ; مزيانة فيه ; expression ; mezyana-fik ; - ; bien fait pour lui
berred ; برّد ; verbe ; berred ; - ; calme-toi
berrdi ; برّدي ; verbe ; berred ; berrd.برّد.r+i.ي.s ; calme-toi, à une femme
ghir_dewwezha ; غير دوّزها ; expression ; ghir-dewwezha ; - ; laisse couler
ghir_dewwziha ; غير دوّزيها ; expression ; ghir-dewwezha ; - ; laisse couler (à une femme)
f_l2a7lam_dyalek ; ف الأحلام ديالك ; expression ; f-l2a7lam ; - ; dans tes rêves
f_l2a7lam_dyali ; ف الأحلام ديالي ; expression ; f-l2a7lam ; - ; dans mes rêves
f_l2a7lam_dyalou ; ف الأحلام ديالو ; expression ; f-l2a7lam ; - ; dans ses rêves
kan7ma9_3la ; كنحماق على ; expression ; kan7ma9-3la ; - ; je suis fou de
kan7ma9_3lik ; كنحماق عليك ; expression ; kan7ma9-3la ; - ; je suis fou de toi
kan7ma9_3liha ; كنحماق عليها ; expression ; kan7ma9-3la ; - ; je suis fou d’elle, j’en raffole
kay7ma9_3la ; كيحماق على ; expression ; kan7ma9-3la ; - ; il est fou de
kat7ma9_3la ; كتحماق على ; expression ; kan7ma9-3la ; - ; elle est folle de, tu es fou de
ma_3endich_lgana ; ما عنديش لڭانة ; expression ; lgana ; - ; je n’ai pas envie, je ne suis pas d’humeur
ma_3endouch_lgana ; ما عندوش لڭانة ; expression ; lgana ; - ; il n’est pas d’humeur
ma_3endhach_lgana ; ما عندهاش لڭانة ; expression ; lgana ; - ; elle n’est pas d’humeur
mchat_liya_men_bali ; مشات ليا من بالي ; expression ; mcha-men-bal ; - ; ça m’est sorti de la tête
mchat_men_bali ; مشات من بالي ; expression ; mcha-men-bal ; - ; ça m’est sorti de la tête
mchat_men_balou ; مشات من بالو ; expression ; mcha-men-bal ; - ; ça lui est sorti de la tête
ghare9_7tta_l_lwednin ; غارق حتّى ل الودنين ; expression ; ghare9 ; - ; débordé, jusqu’au cou
ghar9a_7tta_l_lwednin ; غارقة حتّى ل الودنين ; expression ; ghare9 ; - ; débordée, jusqu’au cou
ghare9 ; غارق ; adjectif ; ghare9 ; - ; en train de couler ; débordé
ktab_meftou7 ; كتاب مفتوح ; expression ; ktab-meftou7 ; - ; un livre ouvert
lkoura_3endek ; الكورة عندك ; expression ; lkoura-3endek ; - ; la balle est dans ton camp
lkoura_3endou ; الكورة عندو ; expression ; lkoura-3endek ; - ; la balle est dans son camp
lkoura_3endi ; الكورة عندي ; expression ; lkoura-3endek ; - ; la balle est dans mon camp
lli_f_9elbou_3la_lsanou ; اللي ف قلبو على لسانو ; expression ; 9elbou-3la-lsanou ; - ; il dit tout ce qu’il pense
lli_f_9elbha_3la_lsanha ; اللي ف قلبها على لسانها ; expression ; 9elbou-3la-lsanou ; - ; elle dit tout ce qu’elle pense
lli_f_9elbi_3la_lsani ; اللي ف قلبي على لساني ; expression ; 9elbou-3la-lsanou ; - ; je dis tout ce que je pense
lli_f_9elbek_3la_lsanek ; اللي ف قلبك على لسانك ; expression ; 9elbou-3la-lsanou ; - ; tu dis tout ce que tu penses
Dreb_3ouSfourayn_b_7ajar_wa7ed ; ضرب عصفورين ب حجر واحد ; expression ; 3ousfourayn ; - ; il a fait d’une pierre deux coups
Drebt_3ouSfourayn_b_7ajar_wa7ed ; ضربت عصفورين ب حجر واحد ; expression ; 3ousfourayn ; - ; j’ai fait d’une pierre deux coups
3ouSfourayn ; عصفورين ; nom ; 3ousfourayn ; - ; deux oiseaux
bgha_ykehhelha_3maha ; بغا يكحّلها عماها ; expression ; bgha-ykehhelha ; - ; il a voulu bien faire, il a tout gâché
bghit_nkehhelha_3mitha ; بغيت نكحّلها عميتها ; expression ; bgha-ykehhelha ; - ; j’ai voulu bien faire, j’ai tout gâché
3Ta_llah_lfouraS ; عطى الله الفرص ; expression ; 3ta-llah-lfouras ; - ; ce ne sont pas les occasions qui manquent
l7sen ; الحسن ; nom ; - ; - ; Lahcen
5adija ; خديجة ; nom ; - ; - ; Khadija
yassin ; ياسين ; nom ; - ; - ; Yassine
moulay_7med ; مولاي حمد ; nom ; b2-69-moulay ; - ; Moulay Hmed
fouTa ; فوطة ; nom ; a1-12-fouta ; - ; serviette
telfaza ; تلفازة ; nom ; a1-12-telfaza ; - ; télévision
goult_lik ; ڭلت ليك ; verbe ; b1-38-gal ; - ; je t’ai dit
goult_lih ; ڭلت ليه ; verbe ; b1-38-gal ; - ; je lui ai dit
nsitini ; نسيتيني ; verbe ; a2-35-nsa ; nsiti.نسيتي.r+ni.ني.o ; tu m’as oublié
ma_cheftek ; ما شفتك ; verbe ; a1-02-chaf ; - ; que je ne t’ai pas vu
ma_ghadich_nberred ; ما غاديش نبرّد ; expression ; berred ; - ; je ne vais pas me calmer
fhemtha ; فهمتها ; verbe ; a2-29-fhem ; fhemt.فهمت.r+ha.ها.o ; je l’ai comprise
nSawebha ; نصاوبها ; verbe ; a2-35-nsaweb ; nSaweb.نصاوب.r+ha.ها.o ; je le répare
tkehhelha ; تكحّلها ; expression ; bgha-ykehhelha ; - ; bien faire
ghanmout ; غانموت ; verbe ; mout ; - ; je vais mourir
nDreb_3ouSfourayn_b_7ajar_wa7ed ; نضرب عصفورين ب حجر واحد ; expression ; 3ousfourayn ; - ; je fais d’une pierre deux coups
tDreb_3ouSfourayn_b_7ajar_wa7ed ; تضرب عصفورين ب حجر واحد ; expression ; 3ousfourayn ; - ; tu fais d’une pierre deux coups
mcha_men_bali ; مشا من بالي ; expression ; mcha-men-bal ; - ; ça m’est sorti de la tête
mcha_liya_men_bali ; مشا ليا من بالي ; expression ; mcha-men-bal ; - ; ça m’est sorti de la tête
bghiti_tkehhelha_3mitiha ; بغيتي تكحّلها عميتيها ; expression ; bgha-ykehhelha ; - ; tu as voulu bien faire, tu as tout gâché
9errebt ; قرّبت ; verbe ; b2-64-9erreb ; - ; j’ai failli, j’y étais presque
l7afalat ; الحفلات ; nom ; a1-15-7efla ; - ; les fêtes
tamaman ; تماما ; adverbe ; - ; - ; complètement
chips ; شيبس ; nom ; - ; - ; chips
l2azma ; الأزمة ; nom ; b1-47-2azma ; - ; la crise
ghadi_ddouz ; غادي دّوز ; verbe ; a2-22-daz ; - ; elle va passer
mjehhed ; مجهّد ; adjectif ; b1-52-mjehhed ; - ; fort
''')
u.defs('''
matet ; ماتت ; verbe ; mout ; mat.مات.r+et.ت.s ; elle est morte
Taret ; طارت ; verbe ; tar ; Tar.طار.r+et.ت.s ; elle s’est envolée
''')
u.verbe('mout','mat','مات',['mourir ; « mourir de », pour exagérer (avec b)'],('a2-32-fetes',1,0),([('zour','mout'),('zar','mat'),('zer','met')],[('زور','موت'),('زار','مات'),('زرت','متّ'),('زر','مت')]),etre(['meurs','meurs','meurt','mourons','mourez','meurent'],'mort','mourir'),'creux','sentences.csv:4886','La source donne ghanmout, nmout, nmoutou, ymout et kanmout ; les autres formes suivent le modèle de zar.',[
 "kanmout b jjou3! || Je meurs| de| faim !",
 "l7sen kaymout b DDe7k. || Lahcen| meurt| de| rire.",
 "ghadi_nmoutou b l5edma! || Nous allons mourir| au| travail !",
 "nnebta matet, 7it nsitha. || La plante| est morte,| parce que| je l’ai oubliée.",
 "ma_mettch b l5ouf, walakin 9errebt! || Je ne suis pas mort| de| peur,| mais| j’ai failli !",
 "wach katmouti b lberd? || Est-ce que| tu meurs| de| froid ?",
 "ddrari kaymoutou 3la l7elwa. || Les enfants| meurent| d’amour pour| les gâteaux.",
 "ma_tmoutch b jjou3, lmakla wajda! || Ne meurs pas| de| faim,| le repas| est prêt !"])
for f in u.verbes[-1]['formes']:
    if f['temps']=='passe' and f['personne']=='3sf':  # comme « Taret » et « matet », déjà employés
        f['latin']=f['latin'].replace('matt','matet'); f['parties']=[dict(p,latin='et') if p['role']=='suffixe' else p for p in f['parties']]
        u.add(f['latin'].replace(' ','_'),arabe=f['arabe'],nature='verbe',mot_id='b2-70-mout',parties=None,glose='elle est morte' if f['polarite']=='affirmatif' else 'elle n’est pas morte')
u.verbe('tar','Tar','طار',['voler (dans l’air), s’envoler'],('a2-19-achats',0,0),([('ba3','Tar'),('be3','Ter'),('bi3','Tir')],[('بيع','طير'),('باع','طار'),('بع','طر')]),conj(['vole','voles','vole','volons','volez','volent'],'volé','voler'),'creux','sentences.csv:9548','La source donne kayTir, nTir et tTir ; les autres formes suivent le modèle de ba3. « Voler » au sens de « prendre » : sre9, chfer.',[
 "lwe9t kayTir! || Le temps| file !",
 "TTiyyara Taret bekri. || L’avion| s’est envolé| tôt.",
 "ma_kay3jebnich nTir. || Je n’aime pas| voler.",
 "lflous kayTirou dghya. || L’argent| s’envole| vite.",
 "Tert b lfer7a! || Je me suis envolé| de| joie !",
 "TTir Tar men lbalkoun. || L’oiseau| s’est envolé| du| balcon.",
 "TTiyyara Taret l merrakech. || L’avion| s’est envolé| pour| Marrakech.",
 "lwer9a ghadi_tTir, sedd chcherjem! || Le papier| va s’envoler,| ferme| la fenêtre !"])
for f in u.verbes[-1]['formes']:
    if f['temps']=='passe' and f['personne']=='3sf':  # comme « Taret » et « matet », déjà employés
        f['latin']=f['latin'].replace('Tart','Taret'); f['parties']=[dict(p,latin='et') if p['role']=='suffixe' else p for p in f['parties']]
        u.add(f['latin'].replace(' ','_'),arabe=f['arabe'],nature='verbe',mot_id='b2-70-tar',parties=None,glose='elle a volé, elle s’est envolée' if f['polarite']=='affirmatif' else 'elle n’a pas volé')

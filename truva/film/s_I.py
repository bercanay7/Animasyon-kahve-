"""I: Eşikte dört duruş. Biz ŞEHRİN İÇİNDEYİZ: dünya bize bir kemerden görünür, sonra duvarı bize doğru yıkarlar.
Kahraman en küçük çocuk (turkuaz; J'de Kassandra'nın rengi: duyan iki kişi). İster: ipe dokunmak. Duyan tek o. Sonunda vazgeçer.
I01 at küçük kemere sığmaya çalışır: alnını çarpar, gözünü dayayıp içeri bakar (göz bizi bulur) · "on yılda" C01'in on çentiği parlar · "kendi elleriyle" kenarlardan parmaklar girer, tuğla söker · "açtılar" duvar iner, bütün levha dışarıda durur; toz.
I02 çocuk tekerleği iter, tekerlek oturunca at zıplar · ip atın boynuna uçar · ip boyunca şarkı söyleyen yüzler · çocuk zıplar, ıskalar, itilir, parmağının ucuyla dokunur (altın bütün ip boyunca koşar), güler, araya girer.
I03 tekerlek eşik taşına çarpar, sarsıntı bacaktan kapağa çıkar, kapak iki parmak aralanır, göz aralıktan içeri düşer: kılıç, dokuz adam. I04 dışarıda ağızlar açık kalmış, tek tek kapanır; çocuk kulağını atın bacağına dayar; atın gözü ağır ağır ona iner.
I05-06 asılırlar, yine durur; ses halkası başların üstünden geçer, geçtiği ağız kapanır, arkasından hemen açılır; çocuk eteği çeker, atı gösterir; başına çelenk geçirirler, gözüne düşer. I07 geniş: herkes zıplar, yalnız bir kişi durur, ata bakar.
I07 "susan olmadı": bütün ağızlar açık, yalnız çocuk susuyor, ata bakıyor. Dördüncü duruş en uzaktan görünür; halka surlara tırmanır.
I08 borazancılar halkayı duyar, bakışır, daha kuvvetli üfler (altın çizgi) · "söylediler": dev ağızlar çocuğun üstüne eğilir · çocuk kulaklarını kapatır, gözünü yumar, söyler. Devler çekilir; arkasından kapağın aralığı geçer, içeriden bir göz önce ona, sonra BİZE bakar (imza). Sola savrulma."""
from motor import *
from zaman import A, hikaye, Z
import motor, oyun as O, kass_oyna as KO, s_A_halk as HK, s_I_cocuk as CO, s_I_duvar as DU, ic2 as IC
from at import at
from s_I_goz import aralik_goz
import at_goz
T0, T1 = Z['SAHNE']['I'], Z['SAHNE']['J']
DEM = [q for q in (hikaye(v)[0] for v in Z['DEMIR']) if T0 < q < T1]                                   # dört demir, hikâye zamanında
# ---------------------------------------------------------------- anlar
tSIG = A('I01@sığmadı')+.03; tDUS = A('I01@Düşmanın'); tON, tYIL = A('I01@on'), A('I01@yılda$'); tGED = A('I01@gediği'); tKEN, tELL, tACT = A('I01@kendi'), A('I01@elleriyle'), A('I01@açtılar')
tTEK = A('I02@tekerlek')+.06; tTAK = A('I02@taktılar')+.05; tBOY = A('I02@boynuna'); tIPG = A('I02@geçirdiler')+.04; tCOC = A('I02@Çocuklar'); tSRK = A('I02@şarkı'); tIPE = A('I02@o'); tBIR = A('I02@bir'); tDOK = A('I02@dokunabilmek')+.20; tITI = A('I02@birbirini'); t2S = A('I02$')
tTAM = A('I03@Tam'); tESK = A('I03@eşikte'); tJ1 = min(A('I03@durdu')+.05, DEM[0]-.40); tKES = max(A('I04@Şarkı'), DEM[0]+1.0); t4S = A('I04$')
tCK = A('I05@Çektiler'); tJ2 = min(A('I05@durdu')+.05, DEM[1]-.22); tBU = max(A('I06@Bu'), DEM[1]+.5); tCAB = A('I06@çabuk'); t6S = A('I06$')
tCK3 = min(t6S-.25, DEM[2]-1.1); tJ3 = DEM[2]-.24; tUC = max(A('I07@Üçüncüde'), DEM[2]+.4); tSUS = A('I07@susan'); t7S = A('I07$')
tCK4 = min(t7S+.05, DEM[3]-.7); tJ4 = DEM[3]-.24; tDRT = max(A('I08@Dördüncüde'), DEM[3]+.4); tYUK = A('I08@yüksek'); tSOY = A('I08@söylediler'); t8S = A('I08$'); tSON = T1
tTOZ0, tTOZ1 = tACT+.75, max(tACT+1.75, A('I02@Atın')-.10)                                                # toz perdesi: örter, açılır
def duz(L, e=.03):
    """seslendirme kayınca sıra bozulmasın: her an bir öncekinden sonra"""
    o = [L[0]]; [o.append((max(q[0], o[-1][0]+e),)+tuple(q[1:])) for q in L[1:]]; return o
G = dict(s=.86, c=(521.5, 1211.), o=(668., 768.))
def grup(k): x, y, z = k; s, (cx, cy), (ox, oy) = G['s'], G['c'], G['o']; return cx+(x-ox)/s, cy+(y-oy)/s, z*s
def g2w(x, y, dx=0.): s, (cx, cy), (ox, oy) = G['s'], G['c'], G['o']; return ox+(x+dx-cx)*s, oy+(y-cy)*s
def dx_(t):
    """atın aldığı yol (grup birimi): dört duruş"""
    q = [(tSRK-.1, -150., io), (tSRK+1.2, -128., lambda u: u*u), (tJ1, -46., lambda u: u), (tCK+.10, -46.), (tJ2, -28., lambda u: .35*u*u+.65*u), (tCK3, -28.), (tJ3, -10., lambda u: .35*u*u+.65*u), (tCK4, -10.), (tJ4, 6., lambda u: .35*u*u+.65*u), (tSOY+.10, 6.), (tSOY+1.0, 26., lambda u: u*u), (tSON+.4, 104., lambda u: u)]; return kf(t, duz(q))
JOLT = [(tJ1, 1.), (tJ2, .8), (tJ3, .62), (tJ4, .5)]
def sok(t, f=1.6, d=4.2, g=1.):
    """duruşların bedende bıraktığı sarsıntı -1..1"""
    return sum(g*w*math.exp(-d*(t-a))*math.sin(2*math.pi*f*(t-a)+.35) for a, w in JOLT if t >= a)
def cek_(t): return max(O.zarf(t, tSRK, .5, max(.1, tJ1-tSRK-.5), .06)*.55, O.zarf(t, tCK-.05, .16, max(.1, tJ2-tCK-.12), .06), O.zarf(t, tCK3-.05, .16, max(.1, tJ3-tCK3-.12), .06)*.8, O.zarf(t, tCK4-.05, .16, max(.05, tJ4-tCK4-.12), .06)*.8, float(sg(t, tSOY, tSOY+.4))*.7)
# ---------------------------------------------------------------- I01: duvarın içinden
VUR = ((tKEN+.02, (452, 214), 46.), (tELL+.04, (338, 140), 66.), (tACT-.10, (240, 176), 84.), (tACT+.05, (388, 170), 116.), (tACT+.20, (312, 90), 150.), (tACT+.34, (306, 236), 172.), (tACT+.50, (446, 262), 112.))
SOK_ = ((tGED+.05, (437, 212)), (tKEN+.10, (300, 236)), (tKEN+.22, (306, 220)), (tKEN+.34, (172, 214)), (tELL+.02, (168, 232)), (tELL+.12, (300, 250)), (tELL+.20, (322, 230)), (tELL+.28, (160, 200)))
def kam_duv(t):
    y = [(T0-.3, (240, 246, 5.1)), (tSIG-.05, (238, 243, 5.35), io), (tSIG+.55, (238, 238, 5.5), io), (tDUS-.05, (239, 236, 5.8), io), (tDUS+.42, (424, 214, 4.9), git), (tGED+.1, (432, 214, 5.15), io), (tKEN+.05, (430, 214, 5.1), io), (tELL+.10, (352, 206, 3.9), git), (tACT-.05, (330, 200, 3.6), io), (tACT+.55, (320, 184, 3.0), cik), (tTOZ1, (312, 190, 3.5), io)]
    x, y_, z = yol(t, duz(y)); a, b = el(t, 2.4, 3); return x+a/z, y_+b/z, z
KIS_L = [('l_kisi_02', 0), ('l_kisi_08', 0), ('l_kisi_06', 0), ('l_kisi_07', 0), ('l_kisi_05', 0), ('l_kisi_04', 0), ('l_kisi_03', 0), ('l_kisi_01', 0)]; KIS_A = ['l_kisi_11', 'l_kisi_10', 'l_kisi_14', 'l_kisi_09', 'l_kisi_13', 'l_kisi_12', 'l_kisi_16', 'l_kisi_17', 'l_kisi_22', 'l_kisi_19', 'l_kisi_15', 'l_kisi_23', 'l_kisi_21', 'l_kisi_20', 'l_kisi_18']
def disari(t, kd):
    """kemerden görünen dünya: gerçek levha. At yaklaşır, alnını çarpar, gözünü dayar; duvar inince herkes yerinde"""
    X, Y, z = kd; ex, ey = lambda x: (x-X)*z+960, lambda y: (y-Y)*z+540; ac = float(sg(t, tELL-.1, tACT+.35)); zb = .60*(1-ac)+.47*ac
    # atın gözün gördüğü boyu (ekran px / levha birimi) ve kemerin ortasına gelen noktası
    w = kf(t, [(T0-.3, .24), (tSIG, 1.02, lambda u: u**2.2), (tSIG+.20, .84, cik), (tSIG+.50, 3.9, git), (tDUS+.30, 4.1, io), (tGED, 4.0), (tKEN+.25, .60, git), (9e9, .60)])*z/5.4 if t < tKEN+.25 else kf(t, [(tKEN+.25, .60*z/5.4), (tACT+.2, .43), (tTOZ1, .62, lambda u: u*u)])
    od = kf(t, [(T0-.3, (1866., 3030.)), (tSIG-.32, (1780., 2520.), io), (tSIG, (1752., 2470.)), (tSIG+.20, (1752., 2470.)), (tSIG+.52, (1700., 2366.), git), (tKEN-.05, (1702., 2366.)), (tKEN+.25, (1800., 2700.), git), (tACT+.3, (1890., 3010.), io), (tTOZ1, (1860., 2800.), io)])
    ad = 0 if t > tSIG else 1; yur = ad*abs(math.sin((t-T0)*7.4))*9; hx, hy = (ex(236), ey(248)-yur) if t < tKEN else (ex(236)*(1-ac)+ex(316)*ac, ey(248)*(1-ac)+ey(196)*ac)
    ko = (1890-(ex(236)-960)*.0, 2560., zb) if ac <= 0 else (1890., 2560.+450*ac, zb); K = levha('levha_z').ciz(ko, kenar=cv2.BORDER_REPLICATE); F, E = K
    sc = w/zb; bump = O.zarf(t, tSIG, .03, .02, .35); dene = O.zarf(t, tSIG+.40, .12, 1.4, .3); rt = -.05*bump+.045*dene*math.sin((t-tSIG)*2.6); c, n = math.cos(rt)*sc, math.sin(rt)*sc; u, v = od[0]-1800, od[1]-3870; x = ko[0]+(hx-960)/zb-(u*c-v*n); y = ko[1]+(hy-540)/zb-(u*n+v*c)
    bk = O.gec(t, [(T0-.5, (-.1, .1)), (tSIG+.12, (.0, -.9)), (tSIG+.56, (-1., .3)), (tSIG+.86, (.9, .2)), (tDUS-.10, at_goz.BIZ), (tDUS+.38, (.95, .15)), (tKEN+.1, (-.1, .3)), (tACT+.5, at_goz.BIZ)], .13, 0, .05); kp = max(O.zarf(t, tSIG-.01, .04, .10, .10), O.zarf(t, tDUS+.12, .05, .02, .08)*.95, O.zarf(t, tGED-.2, .05, .02, .08)*.9)
    if ac > .02:
        for j, (ad_, _) in enumerate(KIS_L): O.kisi(K, ad_, ko, t, egil=.03*math.sin(t*6+j)*ac, bas_rot=.06*math.sin(t*5+j*2), golge=.25)
        for no, (sx, sy, r0) in enumerate(((1772, 1826, 0.), (2036, 1818, .1), (2310, 1764, -.1), (2480, 1860, .15))): koy(K, f'l_sopa_{(1, 2, 4, 1)[no]}', sx, sy, ko, rot=r0+.20*math.sin(t*6.2+no*1.7), golge=.3)
    at(K, ko, x, y, sc, rot=rt, bakis=tuple(bk), kirp=kp, bas=-.09*bump+.03*ad*math.sin((t-T0)*14.8), ac=.32, gozler=0., golge=.4, t=t)
    if ac > .02:
        for j, ad_ in enumerate(KIS_A): O.kisi(K, ad_, ko, t, egil=.03*math.sin(t*6.6+j*1.3)*ac, bas_rot=.07*math.sin(t*5.4+j*2.1), ziplama=26*ac*abs(math.sin(t*5.2+j*.9)), golge=.3)
    isikla(K, t, .3, -.6, guc=.8, altin=.9, cam=.4); K[0][:] = K[0]*(1.10+.10*ac); return K
ELLER = [((282, 236), 0., 1, tKEN-.18, tKEN+.10, 1), ((189, 214), math.pi, 2, tKEN-.10, tKEN+.34, -1), ((410, 214), 0., 3, tKEN-.02, tELL+.20, 1), ((284, 252), 0., 2, tELL-.20, tELL+.12, 1), ((186, 236), math.pi, 1, tELL-.24, tELL+.02, -1)]      # (kenar, yön, kol, belirir, çeker, taraf)
def eller(K, kam, t, ust):
    """kenarlardan içeri kıvrılan parmaklar. ust: False kol (duvarın dışında), True parmaklar (duvarın üstünde)"""
    for (x, y), r, ko, t0, t1, tr in ELLER:
        a = float(sg(t, t0, t0+.10))
        if a <= 0 or t > t1+.3: continue
        c = max(0., O.vur(t, t1, .20, .0, .0)); a *= 1-float(sg(t, t1+.10, t1+.26)); dx = -tr*(c*20)-tr*(1-float(sg(t, t0, t0+.10)))*16; tt = .8*math.sin(t*40)*float(sg(t, t1-.25, t1-.05))*(t < t1); X, Y = x+dx+tt, y+6*c+tt*.6
        if ust: koy(K, 'sI_parmak', X, Y, kam, sc=1.12, ayna=tr > 0, golge=.5, gx=5, gy=8, gb=6, a=a)
        else: koy(K, f'sI_uzanan_{ko}', X-tr*4, Y, kam, sc=1.12, ayna=tr > 0, a=a)
def sopalar(K, kd, t):
    """altın sopalar dışarıdan iner, başı duvarı delip içeri girer"""
    for i, (t0, (x, y), R) in enumerate(VUR[:4]):
        u = (t-t0)/.15
        if not -1.5 < u < 2.6: continue
        yn = 1 if i % 2 else -1; r = 1.25*(1-gir(kis(u+1.5, 0, 1.5)/1.5))-.10*O.zarf(t, t0, .02, .02, .2); m = np.clip(1.6-np.hypot(xx-((x-kd[0])*kd[2]*S+W/2), yy-((y-kd[1])*kd[2]*S+H/2))/((30+14*i)*kd[2]*S), 0, 1); koy(K, f'l_sopa_{(2, 4, 1, 2)[i]}', x+yn*84, y+214, kd, sc=.86, rot=yn*(r-.30), ayna=yn < 0, golge=.5, gx=8, gy=14, gb=10, maske=m*float(1-sg(u, 1.4, 2.6)))
def duvar_kare(t):
    kd = kam_duv(t); K = disari(t, kd); L = [(tSIG, 13.), (tGED+.05, 7.)]+[(q[0], 9.+i*3) for i, q in enumerate(VUR)]; s = O.sars(t, L); eller(K, kd, t, False)
    cen = 0. if t < tON-.05 else 10*float(kis((t-tON+.05)/max(.2, tYIL-tON+.05))); ac = DU.duvar(K, kd, t, VUR, SOK_, isik=1., sars=(s[0]/kd[2], s[1]/kd[2]), centik=max(.001, cen)); eller(K, kd, t, True); sopalar(K, kd, t)
    koy(K, 'sI_yer', 0, 0, kd, ton=(.62,)*3); DU.dusen(K, kd, t, VUR, SOK_); F, E = K
    O.toz(F, kd, 236, 190, t, tSIG, en=96, yuk=-60, n=16, sure=1.3, guc=.55, renk=(.62, .62, .68), tohum=2); O.kivilcim(F, kd, 236, 186, t, tSIG, n=12, hiz=170, sure=.5, r=2.4, tohum=1, aci=1.57)
    for i, (t0, (x, y), R) in enumerate(VUR): O.toz(F, kd, x, y+20, t, t0+.02, en=R*1.5, yuk=70, n=16, sure=1.4, guc=.42, renk=(.66, .66, .72), tohum=i+3)
    isikla(K, t, -.2, -.3, guc=.75, altin=.9, cam=.25); F = parla(F, .84, 18, .40); F = yolbul(F, kam_duv, t, 30, .5); return F
@functools.lru_cache(1)
def _yumak(): r = np.random.default_rng(23); return [(r.uniform(-.12, 1.12), r.uniform(0, 1), r.uniform(.17, .36), r.uniform(0, .42), r.uniform(-1, 1), i) for i in range(46)]
def toz_perde(F, u, t):
    """u 0..1 örter, 1..2 dağılır: yerden kabaran, üstü ışık alan toz yumakları (minenin bulutları gibi yuvarlak, kıvrım çizgili)"""
    if u <= 0 or u >= 2: return F
    q = 4; h, w = H//q, W//q; Y, X = np.mgrid[0:h, 0:w].astype(f32); A_ = np.zeros((h, w), f32); C = np.zeros((h, w), f32); k = min(u, 1.); g = max(0., u-1.)
    for a, b, r0, ge, dn, i in sorted(_yumak(), key=lambda v: v[1]-v[2]):
        v = kis((k*1.55-ge-.10)/.62); v = 1-(1-v)**2.2; so = kis((g*1.35-(.42-ge)*.35-.10*b)/.62)
        if v <= 0 or so >= 1: continue
        cx = (a+.03*math.sin(t*1.3+i)+dn*.10*g)*w; cy = (1.22-(1.22-(b*1.05-.02))*v-.26*g*g)*h; r = r0*w*(.35+.75*v)*(1+.35*g); dx, dy = (X-cx)/r, (Y-cy)/r; th = np.arctan2(dy, dx); m = np.sqrt(dx*dx+dy*dy)*(1+.07*np.sin(th*5+i+t*.8*dn)+.045*np.sin(th*9-i*2)); al = np.clip((1-m)*3.4, 0, 1); al = al*al*(3-2*al)*(1-so)**1.3
        sh = np.clip(.66-.34*dy-.10*dx-.20*np.clip(m-.55, 0, 1)-.035*np.sin(m*17+th*1.5)*(m > .45), .22, 1.); C = C*(1-al)+sh*al; A_ = A_*(1-al)+al
    A_ = cv2.resize(A_, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; C = cv2.resize(C, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; A_ = np.clip(A_, 0, 1); return F*(1-A_)+C*np.array((.74, .72, .76), f32)+(A_-C)*np.array((.13, .075, .12), f32)
def ucan(F, t):
    """tozun içinden bize doğru savrulan birkaç tuğla: perde boş kalmasın"""
    K = (F, np.zeros_like(F)+.5); r = np.random.default_rng(31); L = tTOZ1+.16-tTOZ0
    for i in range(11):
        a, b, c, e = r.random(4); u = (t-tTOZ0-L*(.08+.60*a))/.58
        if 0 < u < 1: sc = 5.5+13.*u*(.5+.9*c); x = 960+(b-.5)*1500*(.55+.9*u); y = 330+(e-.6)*500+1250*u*u-260*u; koy(K, f'c_tugla_{i % 8}', x, y, (960, 540, 1.), sc=sc, rot=(a-.5)*3+u*(b-.5)*9, golge=.35, gx=10, gy=22, gb=16, ton=(.60, .60, .66), bul=1.5+4*u, a=min(1., u*7))
# ---------------------------------------------------------------- eşik dünyası: kalabalık
KIM = {'c_cocuk_10': (664, 660, .50), 'c_cocuk_9': (722, 668, .52), 'c_cocuk_8': (690, 684, .56), 'c_cocuk_7': (744, 704, .62), 'c_cocuk_6': (704, 716, .66), 'c_cocuk_5': (800, 790, .80), 'c_cocuk_4': (864, 800, .84), 'c_cocuk_3': (752, 806, .84), 'c_cocuk_2': (816, 838, .92)}
GER, ON_ = ['c_cocuk_10', 'c_cocuk_9', 'c_cocuk_8', 'c_cocuk_7', 'c_cocuk_6'], ['c_cocuk_5', 'c_cocuk_4', 'c_cocuk_3', 'c_cocuk_2']
def halka_ani(i, x, y): kx, ky = g2w(431, 945, dx_(DEM[i])); return DEM[i]+math.hypot(x-kx, y-ky)/620.
def ses_(t, j, x, y):
    """şarkının o ağızdaki gücü: halka gelince susar, duruş duruş daha çabuk açılır; üçüncüde susan olmaz"""
    g = float(sg(t, tCOC-.3+.05*(j % 4), tCOC+.1+.05*(j % 4))); k = tKES+.10+.13*(j % 5); g *= 1-float(sg(t, k, k+.14))*(1-float(sg(t, tCK+.10+.05*(j % 5), tCK+.40+.05*(j % 5)))); a = halka_ani(1, x, y); g *= 1-O.zarf(t, a+.02, .07, tBU-a+.10+.10*(j % 4), .20) if t > a else 1; return g*(1+.35*float(sg(t, tDRT, tYUK)))
def bak_(t, j, x, y):
    k = halka_ani(0, x, y); L = [(T0, (.55, -.12)), (max(k+.55, tKES-.12+.05*(j % 5)), (-.95, .12)), (tCK+.03*(j % 5), (.55, -.10))]
    if j % 3 != 1: b = halka_ani(1, x, y); L += [(b+.12, (-.9, .1)), (b+.62+.07*(j % 3), (.5, -.1))]
    return O.gec(t, L, .14, .05, .05)
def kucuk(t, j): return .05*math.sin(t*2.6+j*2.3)
def biri(K, kam, t, ad, j, **ek):
    x, y, sc = KIM[ad]; g = ses_(t, j, x, y); ck, sk = cek_(t), sok(t-.02*(j % 5)); don = O.zarf(t, tJ1, .05, max(.1, tKES-tJ1), .2) if t < tCK else 0.      # birinci duruşta ağızlar açık donar
    ag = KO.sarki(t, j, guc=min(1.15, g)) if g > .03 else 0.; ag = ag*(1-don)+(.50+.20*((j*7) % 3)/2)*g*don; hop = g*(1-don)*2.4*abs(math.sin(t*4.2+j*1.1)); w = dict(bakis=bak_(t, j, x, y), agiz=ag, egil=ck*(.055+.03*math.sin(2*math.pi*t/.62+j*.4))+.10*sk+.012*math.sin(t*2.1+j*1.7), bas_rot=kucuk(t, j)*(1-don)*max(.3, g)-.09*sk, ziplama=hop, golge=.35); w.update(ek); return KO.kisi(K, ad, kam, t, x, y, sc=sc, **w)
def ipler(t, dx):
    """ipin dünya noktaları: atın boynundan ellere, gediğin içine"""
    b = g2w(476, 806, dx); q = 13*O.zarf(t, tDOK-.24, .20, .10, .28)+9*asili(t); return [b, (706, 604+q), (770, 622+.6*q), (838, 634), (905, 610)]
def asili(t):
    """çocuk ipe asılı: 0..1 (itişmeden sonra tutunur, at durunca düşer)"""
    return float(sg(t, tITI+.62, tITI+.78))*(1-float(sg(t, tJ1+.03, tJ1+.12)))
IP_R = dict(renk=(.40, .62, .78), koyu=(.07, .07, .10))
def halat(K, kam, t, dx, u1=1.):
    P = ipler(t, dx); ck = cek_(t); s = abs(sok(t)); g = kis(.86+.14*ck-.10*O.zarf(t, tJ1+.1, .2, 3.2, .3)); titre = .9*ck*.4+3.*s; O.ip(K, kam, P, kalin=7.4, gergin=g, t=t, titre=titre, sark=46, golge=.45, u1=u1, **IP_R)
    u = (t-tDOK)/.75      # dokunuş: altın ipin iki ucuna koşar
    if 0 < u < 1.6:
        q = np.vstack([np.linspace(a, b, 24) for a, b in zip(P, P[1:])]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; m = float(np.interp(733., q[:, 0], L)/L[-1]); L /= L[-1]; X, Y, z = kam
        for yon in (-1, 1): lo, hi = sorted((m+yon*max(0, u-.45)*.9, m+yon*u*.9)); i = (L >= lo) & (L <= hi); e = q[i]; (cizgi(K[0], (e-(X, Y))*z*S+(W/2, H/2), 4.6*z*S, np.array(ALTIN)*1.35, float(1-sg(u, 1., 1.6)), E=K[1], uc=(.2, .2)) if i.sum() > 2 else None)
    return P
def yumruklar(K, kam, t, P):
    ck = cek_(t)
    for j, (n, u, r, ay) in enumerate(((1, .10, .2, False), (1, .80, .1, False), (2, .55, -.1, False), (3, .30, -.35, False))): a, b = np.array(P[n]), np.array(P[n+1]); p = a+(b-a)*u; koy(K, 'sI_yumruk', p[0]+1.5*math.sin(t*3+j), p[1]+1.0, kam, sc=.72, rot=math.atan2(*(b-a)[::-1])+r, golge=.4, gx=2, gy=4, gb=4)
# ---------------------------------------------------------------- en küçük çocuk: ne ister, ne yapar
def cocuk_(t):
    """çocuğun o anki hâli: (x, y, sc, sözlük) ya da None. Dünya birimi"""
    d = dict; tek = lambda f=8.: abs(math.sin(t*f)); wx = g2w(321.5, 0, -150)[0]; r1 = teker_yol(t)
    if t < tBOY+.35:      # tekerleği iter, oturunca çarpar, başını kaldırır
        it = float(sg(t, tTEK-.06, tTEK+.02)); x = wx+r1-60-3*it+10*O.zarf(t, tTEK, .04, .02, .2)-10*float(sg(t, tTEK+.25, tTEK+.6)); u = float(sg(t, tTEK+.30, tTEK+.52)); el = lambda dy: ('avuc', (x+44, 893+dy), 1)
        return x, 940, .98, d(govde='sI_c_govde2' if t < tTEK and math.sin(t*16) > 0 else 'sI_c_govde', ziplama=3*tek(8)*(1-it), egil=.16*(1-it)+.05*(1-u)*it, sag=el(-20) if u < .5 else ('avuc', 1.2, -.3), sol=('avuc', (x+42, 905), 1) if u < .5 else ('avuc', 1.95, .3), sol_ard=True, bakis=(.7-.3*u, .3-1.25*u), agiz=.12+.30*u, kas=.2+.6*u, bas_rot=.05-.20*u, kirp=O.zarf(t, tTEK, .03, .05, .1))
    ipy = lambda x: (lambda P: P[1][1]+(x-706)*(P[2][1]-P[1][1])/64.)(ipler(t, 0))
    if t < tTAM+.6:      # ipin altında: zıplar, ıskalar, itilir, bir daha zıplar, dokunur, güler; sonunda ipe asılır, ayakları yerden kesilir
        z1 = O.zarf(t, tIPE+.05, .16, .02, .18); z2 = O.zarf(t, tDOK-.18, .17, .05, .20); itil = -O.zarf(t, tBIR+.08, .10, .10, .25)-1.15*O.zarf(t, tITI+.05, .10, .16, .30); as_ = asili(t); x = 716+15*itil+6*float(sg(t, tIPE+.4, tDOK))+2*as_; gl = O.zarf(t, tDOK+.05, .10, .75, .2); ry = ipy(x+14); h = 20*z1+(846-(ry+2+63.8+118))*z2; el = ('avuc', (x+17, ry+2+(40*(1-z1) if t < tBIR else 26*(1-z2))), 1)
        if as_ > .02: h = (846-(ipy(x)+178))*as_+1.6*math.sin(t*5.1)*as_; return x, 846, .92, d(ziplama=h, govde='sI_c_govde2' if math.sin(t*7.5) > 0 else 'sI_c_govde', egil=.055*math.sin(t*4.4)*as_, bas_rot=.05*math.sin(t*4.4+1), sag=('tut', (x+13, ipy(x+13)+3), 1), sag_ard=True, sol=('tut', (x-12, ipy(x-12)+3), -1), sol_ard=True, bakis=(.45, -.35), agiz=KO.sarki(t, 3), gul=.6, kas=.7, kirp=0.)
        return x, 846, .92, d(ziplama=h, egil=.07*itil+.03*z1, bas_rot=-.20*(1-gl)+.10*itil, sag=el, sag_ard=True, sol=('avuc', 2.2-.9*(z1+z2), .5), bakis=(.35, -1.) if gl < .5 else (.5, -.3), agiz=max(.10+.25*(z1+z2), .62*gl), gul=gl, kas=.7, kirp=.95*gl if gl > .4 else O.kirpma(t, 5)*(t > tITI))
    if t < tKES-.3: return 716, 846, .92, d(sag=('avuc', 1.3, -.2), sol=('avuc', 1.9, .3), bakis=(-.9, -.2), agiz=.30, kas=-.5)
    tL = t4S-.10      # bacağa gider
    if t < tL: k = float(sg(t, tKES+.35, tKES+.55)); return 716, 846, .92, d(sag=('avuc', 1.3, -.2), sol=('avuc', 1.9, .3), bakis=(-.9-.1*k, -.2-.3*k), agiz=.36*(1-float(sg(t, tKES+.40, tKES+.60))), kas=-.5-.4*k, kirp=0., bas_rot=-.10*k)
    if t < tCK+.25:      # kulağını dayar
        u = io((t-tL)/.42); lx, ly = g2w(424, 1206, dx_(t)); x, y = 716+(lx-716)*u, 846+(ly-846)*u; d_ = float(sg(t, tL+.40, tL+.62)); return x, y, .92-.06*u, d(govde='sI_c_govde2' if u < .95 and math.sin(t*17) > 0 else 'sI_c_govde', ayna=False, ziplama=3*tek(8.5)*(u < .97), egil=-.10*d_, bas_rot=-.34*d_, sol=('avuc', (x-31, y-100), 1) if d_ > .3 else ('avuc', 2.2, .3), sag=('avuc', (x-14, y-76), 1) if d_ > .3 else ('avuc', 1.2, -.3), bakis=O.gec(t, [(tL, (-.6, .1)), (tL+.55, (.35, .1)), (tL+.95, (-.2, -.95))], .12, 0, .05), kas=-.75, agiz=.10*d_, kirp=O.zarf(t, tL+.80, .05, .02, .08))
    if t < tUC-.9:      # eteği çeker, gösterir; çelenk başına iner, gözüne düşer
        x, y = 742, 858; g = O.zarf(t, tBU-.35, .14, max(.2, tCAB-tBU-.1), .2); c = (t-(tBU+.55))/.22; tac = None if c < 1 else .10+.62*O.gec(t, [(tBU, 0.), (tCAB-.02, 1.), (tCAB+.62, .12)], .16, 0, .10); it = float(sg(t, tCAB+.45, tCAB+.62)); geri = float(sg(t, tCK, tCK+.4)); k = 1.6*math.sin(t*22)*g*(t < tBU+.5)
        return x, y, .92, d(ayna=False, egil=.02*k, bas_rot=.04*k, sag=('tut', (x+38+k*2.4, y-92), 1) if t < tBU+.62 else (('avuc', (x+19, y-CO.yb(-166, .92)+5*it), 1) if tCAB+.25 < t < tCAB+1.0 else ('avuc', 1.25, -.2)), sol=('dokun', math.pi+.22, -.12) if t < tCAB-.1 else ('avuc', 1.95, .2), sol_ard=False, bakis=O.gec(t, [(tJ2-.6, (.4, -.2)), (halka_ani(1, x, y)+.05, (-1., .0)), (tBU-.30, (.8, -.85)), (tBU+.45, (.9, -.6)), (tCAB+.72, (-.95, .0))], .12, 0, .05), agiz=.34*O.zarf(t, tBU-.30, .1, .8, .2)*(.6+.4*math.sin(t*13)), kas=-.5, tac=tac, tac_rot=-.05+.03*math.sin(t*9)*O.zarf(t, tCAB, .05, .1, .5))
    if t < tDRT+.3: x, y = 706, 868; return x, y, .96, d(ayna=False, bas_rot=-.10, bakis=(-1., -.35), kas=-.6, tac=.14, tac_rot=-.06, sag=('avuc', 1.35, -.2), sol=('avuc', 1.85, .2), agiz=.04)
    return None
def teker_yol(t): return -175*(1-float(cik(kis((t-tTEK+.95)/.95)))**1.0) if t < tTEK else 0.
def _aci(q, x, y, sc, ad):
    """kol tanımı -> (omuz açısı, dirsek bükümü); el hedefi verilmişse çözer"""
    return CO.ters((x+CO.OMUZ[ad][0]*sc*CO.GSC, y+CO.OMUZ[ad][1]*sc*CO.GSC), q[1], sc*CO.GSC, 1, q[2]) if isinstance(q[1], tuple) else (q[1], q[2])
def kol_yumusat(t, w, D=.17, N=6):
    """duruş değişince kol yeni yerine .17 sn'de döner (tek karede yer değiştirmesin); sıçrama yoksa dokunmaz"""
    G = [cocuk_(t-D*i/N) for i in range(N+1)]
    for ad in ('sol', 'sag'):
        L = []
        for g in G:
            if g is None or not isinstance(g[3].get(ad), tuple): break
            L.append((g[3][ad][0], *_aci(g[3][ad], *g[:3], ad)))
        if len(L) < 3: continue
        A = [L[0][1]]
        for _, a, _b in L[1:]: A.append(A[-1]+(a-A[-1]+math.pi) % (2*math.pi)-math.pi)
        if max(abs(A[i]-A[i+1])+abs(L[i][2]-L[i+1][2]) for i in range(len(L)-1)) > .34: w[ad] = (L[len(L)//2][0], sum(A)/len(A), sum(q[2] for q in L)/len(L))
    return w
def cocuk_koy(K, kam, t):
    q = cocuk_(t)
    if q is None: return
    x, y, sc, w = q; sk = sok(t); w = kol_yumusat(t, dict(w)); w['egil'] = w.get('egil', 0)+.09*sk; CO.cocuk(K, kam, t, x, y, sc, **w)
def cocuk_onde(t): return t > tBOY+.35
def esik_dunya(t, kam, golge_on=True):
    """plate + sur + at + kalabalık + ip + çocuk"""
    K = levha('164v_z').ciz(kam); g = grup(kam); dx = dx_(t); F, E = K; sk = sok(t, 1.5, 3.6); ck = cek_(t)
    for j, ad in enumerate(GER): biri(K, kam, t, ad, j+4)
    koy(K, 'sI_esik', 565-29, 865, kam, golge=.4)
    tk = float(sg(t, tTEK-.03, tTEK+.05)); tk2 = float(sg(t, tTAK-.03, tTAK+.04)); zi = yay(t-tTEK, 2.6, 6.)*5+yay(t-tTAK, 2.6, 6.)*5; dy = 16*(1-tk*.6-tk2*.4)-zi; salla = .010*(1-tk2)+.020*sk-.012*ck
    for j, ad in enumerate(('c_adam_3', 'c_adam_2', 'c_adam_1')): m = parca(ad).mil; KO.kisi(K, ad, g, t, m[0]+dx, m[1], egil=ck*(.05+.03*math.sin(2*math.pi*t/.62+j))+.08*sk, agiz=0. if ad == 'c_adam_3' else ses_(t, j, 400, 760)*KO.sarki(t, j+11), bakis=(.6, -.1), golge=.3)
    m = parca('c_araba').mil; koy(K, 'c_araba', m[0]+dx, m[1]+dy, g, golge=.3)
    for n in (2, 3): tt = tTAK if n == 3 else tTAK-.12; r = -150*(1-float(cik(kis((t-tt+.7)/.7)))) if t < tt else 0.; KO.teker(K, n, g, (dx+r)/KO.TEKER[n][3], dx+r, 0)
    if t >= tTEK-.96: KO.teker(K, 1, g, (dx+teker_yol(t)/G['s'])/51., dx+teker_yol(t)/G['s'], 0)
    kap = KO.AR+.16*float(sg(t, tJ1, tJ1+.10))+.22*sum(w*math.exp(-5*(t-a))*abs(math.cos(9*(t-a))) for a, w in JOLT if t >= a); bk = O.gec(t, [(T0, (.55, .15)), (tTEK+.05, (-.2, 1.)), (tBOY-.1, (.9, -.2)), (tIPG+.35, (.55, .15)), (t4S+1.02, (.15, 1.)), (tCK, (.8, .1)), (DEM[1]+.1, (.0, .1)), (tBU, (.6, .2)), (tUC, (.1, .9)), (tCK4, (.6, .1))], .30, 0, .02); kp = max(O.zarf(t, tIPG-.02, .05, .08, .12), O.zarf(t, tJ1, .04, .05, .1), O.zarf(t, tJ2, .04, .05, .1), O.zarf(t, tCK, .04, .04, .1), O.zarf(t, t4S+.80, .07, .04, .14)*.9)
    bas = .05*O.zarf(t, tIPG, .06, .05, .5)+.055*sk+.03*ck; yer = KO.at(K, g, parca('c_at_govde').mil[0]+dx, parca('c_at_govde').mil[1]+dy, rot=salla, t=t, ac=kap, bakis=bk, kirp=kp, bas=bas, golge=.25)
    return K, yer, g, dx
def esik_kare(t):
    kam = kam_es(t); K, yer, g, dx = esik_dunya(t, kam); F, E = K
    for j, ad in enumerate(ON_[:3]): biri(K, kam, t, ad, j)
    if not cocuk_onde(t): cocuk_koy(K, kam, t)
    ip_gelis(K, kam, t, yer, dx)
    if t >= tIPG-.02: P = halat(K, kam, t, dx); yumruklar(K, kam, t, P)
    if cocuk_onde(t) and cocuk_(t) and cocuk_(t)[1] < 850: cocuk_koy(K, kam, t)
    biri(K, kam, t, 'c_cocuk_2', 3)
    if cocuk_onde(t) and cocuk_(t) and cocuk_(t)[1] >= 850: cocuk_koy(K, kam, t)
    if t > tCK4-.1: borazan(K, kam, t)
    if tBU+.40 < t < tBU+.77: u = kis((t-tBU-.55)/.22, -.7, 1); koy(K, 'sI_tac_on', 744, 858-CO.yb(-181, .92)-120*(1-u), kam, sc=.92*CO.GSC*CO.BSC*1.04, rot=.5*(1-u), golge=.3)
    for tt, x, y in ((tTEK, 367, 938), (tTAK, 146, 934), (tJ1, 456, 938), (tJ2, 471, 938), (tJ3, 486, 938), (tJ4, 500, 938)): O.toz(F, kam, x, y, t, tt, en=120, yuk=36, n=14, sure=1.2, guc=.5, renk=(.62, .66, .66), tohum=int(x)) if tt <= t < tt+1.6 else None
    for i, d in enumerate(DEM):
        if d <= t < d+1.5: x, y = g2w(431, 945, dx_(d)); O.halka(K, kam, x, y, t, d, hiz=620, en=44, bukme=(9, 9, 6, 5)[i], altin=(2.6, 2.4, 1.9, 1.5)[i], omur=1.4, sik=2)
    lx = kf(t, [(tTOZ1, -.5), (tBOY, .2), (tIPE, -.3), (tJ1, .3), (tKES, -.3), (tCK, .3), (tUC, -.2), (tDRT, .2), (tSON, -.2)]); isikla(K, t, lx, -.5, guc=1.0, altin=1.0, cam=.6); F = parla(K[0], .84, 16, .35)
    if kam[2] > 4: F = odak(F, 0, 0, .62, 4.5, float(sg(kam[2], 4, 7)))
    return yolbul(F, kam_es, t, 30, .5)
def ip_gelis(K, kam, t, yer, dx):
    """ip havada kement olur, atın boynuna oturur, sıkılır"""
    u = kis((t-(tBOY+.05))/(tIPG-.04-tBOY-.05))
    if u <= 0 or t > tIPG: return
    b = np.array(g2w(452, 800, dx)); a = np.array((706., 604.)); h = np.array((a[0]+(b[0]-a[0])*git(u, 1.6), a[1]+(b[1]-a[1])*u-210*math.sin(math.pi*min(1, u*1.02))**.8)); th = np.linspace(0, 2*math.pi, 26); rx, ry = 44-6*u, 15+6*u; L = np.stack([h[0]+rx*np.cos(th), h[1]+ry*np.sin(th)+3*np.sin(th*2+t*9)], 1); X, Y, z = kam
    O.ip(K, kam, [tuple(a), ((a[0]+h[0])/2+20, (a[1]+h[1])/2-26*math.sin(math.pi*u)), (h[0]+rx, h[1])], kalin=7, gergin=.5, t=t, sark=30, golge=.4, **IP_R); O.ip(K, kam, [tuple(p) for p in L[::3]], kalin=7, gergin=1., t=t, golge=.4, **IP_R)
KAM_B = (470, 142, 4.2); SX, SY = 712., 868.; tHAL = max(DEM[3]+.62, tDRT-.10); tINE = tSOY-.34; tSN = tINE+.17      # borazanlar; çocuğun durduğu yer; halka yukarı varır; göz iner
def kam_es(t):
    k1 = g2w(449, 942, -46+0); go = g2w(458, 690, dx_(t)); bo = g2w(462, 770, -150); y = [(tTOZ1-.5, (330, 862, 3.7)), (tTEK-.1, (348, 858, 4.0), io), (tTEK+.45, (352, 850, 4.15), io), (tTAK+.45, (356, 838, 4.0), io), (tBOY+.25, (bo[0]+6, bo[1]-20, 3.9), git), (tIPG+.10, (bo[0]+8, bo[1]-10, 4.2), io), (tCOC-.18, (bo[0]+14, bo[1]-4, 4.1), io), (tSRK+.12, (806, 610, 4.7), git), (tIPE-.30, (812, 612, 4.95), io), (tIPE+.02, (726, 688, 5.5), git), (tITI+.2, (728, 680, 5.9), io), (tITI+1.1, (726, 678, 5.5), io), (tTAM-.05, (712, 684, 4.9), io), (tESK-.05, (470, 880, 6.0), git), (tJ1, (478, 886, 6.5), io), (tJ1+.10, (480, 884, 6.4), cik), (DEM[0]-.13, (*k1, 70.), gir),
         (DEM[0]+1.02, (*k1, 70.)), (tKES+.02, (800, 640, 4.7), cik), (t4S-.10, (806, 644, 5.1), io), (t4S+.34, (596, 664, 5.9), git), (t4S+.86, (594, 660, 6.4), io), (t4S+1.16, (go[0]+6, go[1]+10, 6.6), git), (tCK-.06, (go[0]+4, go[1]+8, 7.1), io), (tCK+.34, (700, 590, 3.25), cik), (tJ2, (700, 596, 3.45), io), (DEM[1]+.30, (690, 600, 3.6), io), (tBU-.42, (694, 604, 3.7), io), (tBU-.02, (772, 742, 5.1), git), (tCAB+.55, (768, 738, 5.5), io), (tCK3-.05, (764, 738, 5.6), io), (tCK3+.45, (532, 548, 1.98), cik), (tSUS-.16, (532, 552, 2.02), io), (tSUS+.26, (702, 716, 4.3), git), (tCK4+.02, (700, 714, 4.6), io), (tCK4+.44, (531, 428, 1.86), git), (DEM[3]+.22, (531, 420, 1.88), io), (tHAL, KAM_B, git), (tINE, (KAM_B[0]-2, KAM_B[1]+3, KAM_B[2]*1.07), io), (tINE+.34, (SX, SY-126, 5.2), git)]
    x, y_, z = yol(t, duz(y)); a, b = el(t, 2.2, 6); s = O.sars(t, [(tTEK, 8.), (tTAK, 7.), (tIPG, 8.), (tJ1, 20.), (tCK, 10.), (tJ2, 15.), (tJ3, 10.), (tJ4, 8.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
# ---------------------------------------------------------------- atın içi
tIC0, tIC1 = DEM[0]-.15, DEM[0]+1.04
def kam_ic(t):
    x, y, z = yol(t, [(tIC0, (960, 884, 11.)), (DEM[0]+.02, (985, 800, 2.6), cik), (DEM[0]+.34, (1000, 600, 1.25), io), (DEM[0]+.80, (1010, 576, 1.16), io), (tIC1, (960, 884, 13.), gir)]); a, b = el(t, 3., 1); s = O.sars(t, [(DEM[0], 9.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def ic_kare(t):
    F = IC.ic(t, olay=[(0, 'dinle'), (DEM[0]+.12, 'suclu'), (DEM[0]+.72, 'kapak')], ses=DEM[0], isik=1., aci=.12, salla=0., kam=kam_ic(t)); return yolbul(F, kam_ic, t, 30, .5)
# ---------------------------------------------------------------- I08: borazanlar, dev ağızlar, vazgeçiş
tUF = [A('I08@daha')-.02, tYUK+.02, A('I08@sesle')]
def borazan(K, kam, t):
    """halka yukarı varınca duraksarlar, bakışırlar, sonra daha kuvvetli üflerler: altın çizgiler halkayı bastırır"""
    if kam[1] > 520: return
    ic = O.zarf(t, tUF[0]-.34, .24, .06, .06); uf = max(O.zarf(t, a, .04, .16, .16) for a in tUF); tit = uf*.012*math.sin(t*70); F, E = K; X, Y, z = kam
    for no, (ad, s_, can, yon) in enumerate((('c_borazan_1', 1, (369, 187), 2.55), ('c_borazan_2', -1, (584, 163), .62))):
        bk = O.gec(t, [(0, (-.3, .3)), (tHAL-.05+.06*no, (.1, 1.)), (tHAL+.34, (.95*s_, .1)), (tUF[0]-.30, (.2*s_, -.5))], .11, 0, .05); KO.kisi(K, ad, kam, t, bakis=bk, kirp=max(uf*.75, O.kirpma(t, no)), egil=(-.055*ic+.05*uf)*s_*(1 if no == 0 else -1)*-1+tit, ziplama=3.0*ic, nefes=2.2, golge=.35)
        for k, a in enumerate(tUF):
            u = (t-a)/.62
            if not 0 < u < 1: continue
            for j in range(6):
                th = yon+(j-2.5)*.15; r0, r1 = 3+92*max(0., u-.30)/.70, 5+92*u**.55; q = np.linspace(min(r0, r1-3), r1, 16); P = np.stack([can[0]+q*math.cos(th)-math.sin(th)*1.5*np.sin(q*.16-t*30+j), can[1]+q*math.sin(th)+math.cos(th)*1.5*np.sin(q*.16-t*30+j)], 1); cizgi(F, (P-(X, Y))*z*S+(W/2, H/2), np.interp(np.linspace(0, 1, 16), [0, .3, 1], [1.2, 1.7, .4])*z*S, np.array(ALTIN)*1.10, (1-u)**.6, E=E, uc=(.3, .3))
DEV = [('c_cocuk_4', 0, (8, -287), (625, 706), 1.95, .13, (-1, 0)), ('c_cocuk_6', 0, (-25, -306), (806, 694), 1.80, -.14, (1, 0)), ('c_cocuk_2', 0, (9, -179), (716, 634), 1.85, .02, (1.35, 0)), ('c_cocuk_5', 0, (-6, -291), (584, 786), 2.05, .12, (-1, .2)), ('c_cocuk_9', 0, (-5, -250), (846, 790), 2.05, -.12, (1, .2))]      # ad, ayna, yüzün mile göre yeri, yüzün hedefi, ölçek, eğim, çekileceği yan
_q = min(1., (tSON-.26-t8S)/2.1); tKUL = t8S-.10; tKAP, tSAR, tAYR, tGOZ, tBIZ = [tKUL+v*_q for v in (.28, .42, .56, .98, 1.42)]      # elleri kulağına gider, kapar, söyler; devler çekilir; kapağın gözü görünür; bize bakar
SF, AYF = 1.9, 676-945*1.9
def hxf(t): return 721+(t-tBIZ)*22.                    # kapağın ortası: çocuğun başının tam arkasından geçer
def kam_son(t):
    y = [(tINE, (KAM_B[0]-2, KAM_B[1]+3, KAM_B[2]*1.07)), (tINE+.34, (SX, SY-126, 5.2), git), (t8S, (SX, SY-130, 5.8), io), (tAYR, (SX, SY-132, 6.1), io), (tGOZ+.1, (SX+12, SY-152, 5.9), io), (tSON-.26, (SX+17, SY-157, 6.4), io), (tSON+.10, (150, SY-150, 5.6), lambda u: u**2.2)]; x, y_, z = yol(t, duz(y)); a, b = el(t, 2.0, 11); return x+a/z, y_+b/z, z
def son_kare(t):
    kam = kam_son(t); K = levha('164v_z').ciz(kam); F, E = K; F *= .55; g = (kam[0]/SF, (kam[1]-AYF)/SF, kam[2]*SF); dx = hxf(t)/SF-431; kap_ = .43+.03*math.sin(t*2.1); yer = KO.at(K, g, 330+dx, 1262, rot=.004*math.sin(t*5), t=t, ac=kap_, bakis=(.6, .1), celenk=0)
    a = float(sg(t, tGOZ-.10, tGOZ+.22)); aralik_goz(K, g, yer, kap_, bakis=O.gec(t, [(tGOZ-1, (.7, .2)), (tGOZ+.10, (-.95, .45)), (tBIZ, (-.06, .10))], .15, 0, .04), kirp=0., a=min(1, a*1.5), gir=a, en=16.)
    ya, pa = io((t-tINE-.1)/(t8S-tINE)), io((t-tAYR)/.62); sk = float(sg(t, tSAR, tSAR+.3))
    for j, (ad, ay, (ux, uy), (fx, fy), sc, r, (cx, cy)) in enumerate(DEV):      # dev ağızlar: çocuğun üstüne eğilir, o söyleyince çekilirler
        if pa >= 1: break
        sc = sc*(.80+.20*ya); r = r*(.3+.7*ya)+.02*math.sin(t*5.2+j*1.7); u = 62*(1-ya)+250*pa; X, Y = fx+cx*u, fy+(cy-.3*(1-pa))*u*(1 if cy < 0 else .6); c, n = math.cos(r), math.sin(r); KO.kisi(K, ad, kam, t, X-(ux*c-uy*n)*sc, Y-(ux*n+uy*c)*sc+4*abs(math.sin(t*4.2+j)), sc=sc, rot=r, ayna=bool(ay), agiz=min(1., 1.25*KO.sarki(t, j, 1.15, 1.2)), bakis=((SX-X)/90*(1-pa)+.8*pa, kis((SY-150-Y)/70, -1, 1)*(1-pa)), kas=1.2, golge=.55, ton=(.90, .88, .90))
    ku = float(sg(t, tKUL, tKUL+.22)); kap = float(sg(t, tKAP-.12, tKAP)); si = .5*O.zarf(t, tSOY+.25, .2, .5, .3)
    def eli(s_):      # dirsek hep dışarıda: el önce göğüs hizasına katlanır, sonra kulağa açılır
        o = (SX+s_*15.6, SY-123.); a, m, k = (o[0]+s_*9, o[1]+60), (o[0]-s_*7.5, o[1]-1), (SX+1.5+s_*21, SY-CO.yb(-150, .96)); v = ku*2 if ku < .5 else ku*2-1; p, q = (a, m) if ku < .5 else (m, k); return ('avuc', (p[0]+(q[0]-p[0])*v, p[1]+(q[1]-p[1])*v), s_ if ku < .5 else -s_)
    sag_, sol_ = eli(1), eli(-1)
    CO.cocuk(K, kam, t, SX, SY, .96, egil=-.03*si, bas_rot=-.10*(1-ku)+.05*math.sin(t*5.2)*sk, bakis=O.gec(t, [(0, (-1., -.3)), (tSOY+.34, (-.5, -.95)), (tSOY+.62, (.7, -.8)), (tSOY+.95, (-1., -.1))], .12, 0, .04), kirp=kap, agiz=max(.10*(1-kap), .95*KO.sarki(t, 3, 1., 1.25)*sk), kas=-1.+.3*sk, tac=.14+.05*ku, tac_rot=-.06*(1-ku), sag=sag_, sol=sol_, ust=ku > .30, ziplama=2.2*sk*abs(math.sin(t*4.2)), golge=.5)
    isikla(K, t, -.2, -.5, guc=.95, altin=1., cam=.5); F = parla(K[0], .86, 16, .30); F = odak(F, 0, 0, .66, 4.5, .9); return yolbul(F, kam_son, t, 30, .5)
@functools.lru_cache(1)
def onceki():
    try:
        from film import modul
        return modul('H').kare(T0-.001).astype(f32)/255
    except Exception: return None
def kare(t, don=None):
    if tIC0 <= t < tIC1: F = ic_kare(t); k = 1-float(sg(t, tIC0, tIC0+.07)); F = O.ortu(F, k, (.02, .02, .025)); F = O.ortu(F, float(sg(t, tIC1-.10, tIC1)), (.90, .93, .96))
    elif t < (tTOZ0+tTOZ1+.16)/2: F = duvar_kare(t)
    elif t >= tSN: F = son_kare(t)
    else: F = esik_kare(t); F = O.ortu(F, 1-float(sg(t, tIC1-.02, tIC1+.22)) if t >= tIC1 else float(sg(t, tIC0-.05, tIC0)), (.90, .93, .96) if t >= tIC1 else (.02, .02, .025))
    if tTOZ0 < t < tTOZ1+.16: F = toz_perde(F, 2*kis((t-tTOZ0)/(tTOZ1+.16-tTOZ0)), t); ucan(F, t)
    u = (t-T0)/.80
    if u < 1:
        a = onceki(); F = eri(a if a is not None else np.zeros_like(F)+f32(.03), F, max(0., u), 3) if u > 0 or a is None else a
    return bitir(F, int(t*30), ken=1.)

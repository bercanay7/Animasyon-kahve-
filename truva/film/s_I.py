"""I: Eşikte dört duruş. Biz ŞEHRİN İÇİNDEYİZ: dünya bize bir kemerden görünür, sonra duvarı bize doğru yıkarlar.
Kahraman en küçük çocuk (turkuaz; J'de Kassandra'nın rengi: duyan iki kişi). İster: ipe dokunmak. Duyan tek o. Sonunda vazgeçer.
I01 at küçük kemere sığmaya çalışır: alnını çarpar, gözünü dayayıp içeri bakar (göz bizi bulur) · "on yılda" C01'in on çentiği parlar · "kendi elleriyle" kenarlardan parmaklar girer, tuğla söker · "açtılar" duvar iner, bütün levha dışarıda durur; toz.
I02 çocuk tekerleği iter, tekerlek oturunca at zıplar · ip atın boynuna uçar · ip boyunca şarkı söyleyen yüzler · çocuk zıplar, ıskalar, itilir, parmağının ucuyla dokunur (altın bütün ip boyunca koşar), güler, araya girer.
I03 tekerlek eşik taşına çarpar, sarsıntı bacaktan kapağa çıkar, kapak iki parmak aralanır, göz aralıktan içeri düşer: kılıç, dokuz adam. I04 dışarıda ağızlar açık kalmış, tek tek kapanır; çocuk kulağını atın bacağına dayar; atın gözü ağır ağır ona iner.
I05-06 asılırlar, yine durur; ses halkası başların üstünden geçer, geçtiği ağız kapanır, arkasından hemen açılır; çocuk eteği çeker, atı gösterir; başına çelenk geçirirler, gözüne düşer. I07 geniş: herkes zıplar, yalnız bir kişi durur, ata bakar.
I08 borazancılar halkayı üfleyip bastırır; dev ağızlar çocuğun üstüne eğilir; çocuk son bir kez ata bakar, çelenk kulaklarına iner, gözünü yumar, söyler. Arkasından geçen kapağın aralığında bir göz bize bakar: onu yalnız biz görürüz (imza)."""
from motor import *
from zaman import A, hikaye, Z
import motor, oyun as O, kass_oyna as KO, s_A_halk as HK, s_I_cocuk as CO, s_I_duvar as DU, ic2 as IC
from at import at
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
G = dict(s=.86, c=(521.5, 1211.), o=(668., 768.))
def grup(k): x, y, z = k; s, (cx, cy), (ox, oy) = G['s'], G['c'], G['o']; return cx+(x-ox)/s, cy+(y-oy)/s, z*s
def g2w(x, y, dx=0.): s, (cx, cy), (ox, oy) = G['s'], G['c'], G['o']; return ox+(x+dx-cx)*s, oy+(y-cy)*s
def dx_(t):
    """atın aldığı yol (grup birimi): dört duruş"""
    q = [(tSRK-.1, -150., io), (tSRK+1.2, -128., lambda u: u*u), (tJ1, -46., lambda u: u), (tCK+.10, -46.), (tJ2, -28., lambda u: .35*u*u+.65*u), (tCK3, -28.), (tJ3, -10., lambda u: .35*u*u+.65*u), (tCK4, -10.), (tJ4, 6., lambda u: .35*u*u+.65*u), (tSOY+.10, 6.), (tSOY+1.0, 26., lambda u: u*u), (tSON+.4, 104., lambda u: u)]; return kf(t, q)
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
    x, y_, z = yol(t, y); a, b = el(t, 2.4, 3); return x+a/z, y_+b/z, z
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
    # dışarıdan inen sopalar
    for i, (t0, (x, y), R) in enumerate(VUR[:4]):
        u = (t-t0)/.16
    cen = 0. if t < tON-.05 else 10*float(kis((t-tON+.05)/max(.2, tYIL-tON+.05))); ac = DU.duvar(K, kd, t, VUR, SOK_, isik=1., sars=(s[0]/kd[2], s[1]/kd[2]), centik=max(.001, cen)); eller(K, kd, t, True); sopalar(K, kd, t)
    koy(K, 'sI_yer', 0, 0, kd, ton=(.62,)*3); DU.dusen(K, kd, t, VUR, SOK_); F, E = K
    O.toz(F, kd, 236, 190, t, tSIG, en=96, yuk=-60, n=16, sure=1.3, guc=.55, renk=(.62, .62, .68), tohum=2); O.kivilcim(F, kd, 236, 186, t, tSIG, n=12, hiz=170, sure=.5, r=2.4, tohum=1, aci=1.57)
    for i, (t0, (x, y), R) in enumerate(VUR): O.toz(F, kd, x, y+20, t, t0+.02, en=R*1.5, yuk=70, n=16, sure=1.4, guc=.42, renk=(.66, .66, .72), tohum=i+3)
    isikla(K, t, -.2, -.3, guc=.75, altin=.9, cam=.25); F = parla(F, .84, 18, .40); F = yolbul(F, kam_duv, t, 30, .5); return F
@functools.lru_cache(1)
def _bulut():
    """yumuşak, kenarsız dönen bulut dokusu (2x2 döşenir)"""
    r = np.random.default_rng(5); n = 192; k = np.fft.fftfreq(n); kx, ky = np.meshgrid(k, k); q = np.hypot(kx*1.0, ky*1.35); A_ = np.where(q > 0, 1/np.maximum(q, 1e-3)**1.75, 0)*(q < .16); g = np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n)))*A_).real; g = (g/g.std()).astype(f32); return np.tile(g, (2, 2))
def toz_perde(F, u, t):
    """u 0..1 örter, 1..2 dağılır: aşağıdan kabaran, hacimli toz bulutu"""
    if u <= 0 or u >= 2: return F
    h, w = H//3, W//3; B = _bulut(); k = 192/w*1.1; f = lambda dx, dy, z: cv2.warpAffine(B, np.array([[k/z, 0, dx % 192], [0, k/z, dy % 192]], np.float64), (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_WRAP); N = f(t*26, t*34, 1.)*.62+f(-t*18+40, t*52+70, .55)*.38; v = np.linspace(-1, 1, h, dtype=f32)[:, None]
    m = np.clip(u*3.0-1.35+v*.8*(1-.5*min(u, 1))+N*.42, 0, 1) if u < 1 else np.clip((2-u)*2.7-.95+N*.42+v*.45, 0, 1); m = m*m*(3-2*m); G = cv2.GaussianBlur(N, (0, 0), max(1., 5*S)); gy = cv2.Sobel(G, cv2.CV_32F, 0, 1, ksize=3)/max(.2, S); gx = cv2.Sobel(G, cv2.CV_32F, 1, 0, ksize=3)/max(.2, S); sh = np.clip(.60+.10*N+1.5*gy+.7*gx-.10*v, .26, .98)
    m, sh = cv2.resize(m, (W, H), interpolation=cv2.INTER_CUBIC)[..., None], cv2.resize(sh, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; return F*(1-m)+m*(sh*np.array((.66, .64, .69), f32)+(1-sh)*np.array((.10, .05, .09), f32))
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
    b = g2w(476, 806, dx); return [b, (706, 604), (770, 622), (838, 634), (905, 610)]
IP_R = dict(renk=(.40, .62, .78), koyu=(.07, .07, .10))
def halat(K, kam, t, dx, u1=1.):
    P = ipler(t, dx); ck = cek_(t); s = abs(sok(t)); g = kis(.86+.14*ck-.10*O.zarf(t, tJ1+.1, .2, 3.2, .3)); titre = .9*ck*.4+3.*s; O.ip(K, kam, P, kalin=7.4, gergin=g, t=t, titre=titre, sark=46, golge=.45, u1=u1, **IP_R)
    u = (t-tDOK)/.75      # dokunuş: altın ipin iki ucuna koşar
    if 0 < u < 1.6:
        q = np.vstack([np.linspace(a, b, 24) for a, b in zip(P, P[1:])]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; L /= L[-1]; m = .335; X, Y, z = kam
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
    if t < tTAM+.6:      # ipin altında: zıplar, ıskalar, itilir, dokunur, güler, araya girer
        ipy = lambda x: 604+(x-706)*(18/64.) if x > 706 else 604-(706-x)*1.05; z1 = O.zarf(t, tIPE+.05, .16, .02, .18); z2 = O.zarf(t, tDOK-.20, .18, .05, .20); itil = O.zarf(t, tBIR+.08, .10, .10, .25)*-1+O.zarf(t, tITI+.05, .10, .16, .30)*-1.15; tut = float(sg(t, tITI+.62, tITI+.80)); x = 716+15*itil+6*float(sg(t, tIPE+.4, tDOK))+3*tut; h = 15*z1+23*z2; gl = O.zarf(t, tDOK+.05, .10, .75, .2); yur = float(sg(t, tITI+.9, tITI+1.2)); hy = ipy(x+14)+2; uz = z1 > .25 or z2 > .2
        ara = float(sg(t, tCOC+1.1, tCOC+1.35)); el = ('avuc', (x+16, hy+(16*(1-z1) if t < tBIR else 5*(1-z2))), 1)
        return x, 846, .92, d(ziplama=h+yur*2.2*tek(6.3), egil=.07*itil+.03*z1, yuk=0, bas_rot=-.20*(1-tut)*(1-gl)+.10*itil, sag=el if tut < .5 else ('tut', (x+17, hy+3), 1), sag_ard=True, sol=('avuc', 2.2-.9*(z1+z2), .5) if tut < .5 else ('tut', (x-10, hy+13), -1), sol_ard=tut > .5, bakis=(.35, -1.) if tut < .5 and gl < .5 else (.5, -.3), agiz=max(.10+.25*(z1+z2), .62*gl, KO.sarki(t, 3)*tut), gul=max(gl, .55*tut), kas=.7, kirp=.92*gl if gl > .4 else O.kirpma(t, 5)*(t > tITI))
    if t < tKES-.3: return 716, 846, .92, d(sag=('tut', (733, 614), 1), sag_ard=True, sol=('tut', (706, 618), -1), sol_ard=True, bakis=(.5, -.3), agiz=KO.sarki(t, 3), gul=.5, kas=.7)
    tL = t4S-.10      # bacağa gider
    if t < tL: k = float(sg(t, tKES+.35, tKES+.55)); return 716, 846, .92, d(sag=('tut', (733, 614+22*k), 1), sag_ard=True, sol=('avuc', 1.9, .3), bakis=(.4-1.3*k, -.3+.35*k), agiz=.42*(1-float(sg(t, tKES+.40, tKES+.60))), kas=.4-.9*k, kirp=0., bas_rot=-.10*k)
    if t < tCK+.25:      # kulağını dayar
        u = io((t-tL)/.42); lx, ly = g2w(462, 1204, dx_(t)); x, y = 716+(lx-716)*u, 846+(ly-846)*u; d_ = float(sg(t, tL+.40, tL+.62)); return x, y, .92-.06*u, d(govde='sI_c_govde2' if u < .95 and math.sin(t*17) > 0 else 'sI_c_govde', ayna=False, ziplama=3*tek(8.5)*(u < .97), egil=-.10*d_, bas_rot=-.34*d_, sol=('avuc', (x-34, y-108), 1) if d_ > .3 else ('avuc', 2.2, .3), sag=('avuc', (x-26, y-84), -1) if d_ > .3 else ('avuc', 1.2, -.3), bakis=O.gec(t, [(tL, (-.6, .1)), (tL+.55, (.35, .1)), (tL+.95, (-.2, -.95))], .12, 0, .05), kas=-.75, agiz=.10*d_, kirp=O.zarf(t, tL+.80, .05, .02, .08))
    if t < tUC-.9:      # eteği çeker, gösterir; çelenk başına iner, gözüne düşer
        x, y = 742, 858; g = O.zarf(t, tBU-.35, .14, max(.2, tCAB-tBU-.1), .2); c = (t-(tBU+.55))/.22; tac = None if c < 1 else .10+.62*O.gec(t, [(tBU, 0.), (tCAB-.02, 1.), (tCAB+.62, .12)], .16, 0, .10); it = float(sg(t, tCAB+.45, tCAB+.62)); geri = float(sg(t, tCK, tCK+.4)); k = 1.6*math.sin(t*22)*g*(t < tBU+.5)
        return x, y, .92, d(ayna=False, egil=.02*k, bas_rot=.04*k, sag=('tut', (x+38+k*2.4, y-92), 1) if t < tBU+.62 else (('avuc', (x+26, y-172+8*it), -1) if tCAB+.25 < t < tCAB+1.0 else ('avuc', 1.25, -.2)), sol=('dokun', math.pi+.22, -.12) if t < tCAB-.1 else ('avuc', 1.95, .2), sol_ard=False, bakis=O.gec(t, [(tJ2-.6, (.4, -.2)), (halka_ani(1, x, y)+.05, (-1., .0)), (tBU-.30, (.8, -.85)), (tBU+.45, (.9, -.6)), (tCAB+.72, (-.95, .0))], .12, 0, .05), agiz=.34*O.zarf(t, tBU-.30, .1, .8, .2)*(.6+.4*math.sin(t*13)), kas=-.5, tac=tac, tac_rot=-.05+.03*math.sin(t*9)*O.zarf(t, tCAB, .05, .1, .5))
    if t < tDRT-.2: x, y = 706, 868; return x, y, .96, d(ayna=False, bas_rot=-.10, bakis=(-1., -.35), kas=-.6, tac=.14, tac_rot=-.06, sag=('avuc', 1.35, -.2), sol=('avuc', 1.85, .2), agiz=.04)
    return None
def teker_yol(t): return -175*(1-float(cik(kis((t-tTEK+.95)/.95)))**1.0) if t < tTEK else 0.
def cocuk_koy(K, kam, t):
    q = cocuk_(t)
    if q is None: return
    x, y, sc, w = q; sk = sok(t); w = dict(w); w['egil'] = w.get('egil', 0)+.09*sk; CO.cocuk(K, kam, t, x, y, sc, **w)
def cocuk_onde(t): return t > tBOY+.35
def ek_teker(K, kam, t):
    """takılan tekerlekler: 1 yuvarlanarak gelir (çocuk iter), 3 ve 2 arkadan"""
    g = grup(kam); dx = -150; r = teker_yol(t)/G['s']; KO.teker(K, 1, g, (dx+r)/51., dx+r, 0)
def esik_dunya(t, kam, golge_on=True):
    """plate + sur + at + kalabalık + ip + çocuk"""
    K = levha('164v_z').ciz(kam); g = grup(kam); dx = dx_(t); F, E = K; sk = sok(t, 1.5, 3.6); ck = cek_(t)
    for j, ad in enumerate(GER): biri(K, kam, t, ad, j+4)
    koy(K, 'sI_esik', kam=kam, golge=.4)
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
    if tBU+.40 < t < tBU+.77: u = kis((t-tBU-.55)/.22, -.7, 1); koy(K, 'sI_tac_on', 744, 690-120*(1-u), kam, sc=.92, rot=.5*(1-u), golge=.3)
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
def _w(x, y, dx): return g2w(x, y, dx)
def kam_es(t):
    k1 = g2w(449, 942, -46+0); go = g2w(458, 690, dx_(t)); bo = g2w(462, 770, -150); y = [(tTOZ1-.5, (330, 862, 3.7)), (tTEK-.1, (348, 858, 4.0), io), (tTEK+.45, (352, 850, 4.15), io), (tTAK+.45, (356, 838, 4.0), io), (tBOY+.25, (bo[0]+6, bo[1]-20, 3.9), git), (tIPG+.10, (bo[0]+8, bo[1]-10, 4.2), io), (tCOC-.18, (bo[0]+14, bo[1]-4, 4.1), io), (tSRK+.12, (806, 610, 4.7), git), (tIPE-.30, (812, 612, 4.95), io), (tIPE+.02, (722, 700, 5.7), git), (tITI+.2, (724, 694, 6.2), io), (tITI+1.1, (722, 698, 5.6), io), (tTAM-.05, (708, 704, 4.9), io), (tESK-.05, (470, 880, 6.0), git), (tJ1, (478, 886, 6.5), io), (tJ1+.10, (480, 884, 6.4), cik), (DEM[0]-.13, (*k1, 70.), gir),
         (DEM[0]+1.02, (*k1, 70.)), (tKES+.02, (800, 640, 4.7), cik), (t4S-.10, (806, 644, 5.1), io), (t4S+.34, (596, 664, 5.9), git), (t4S+.86, (594, 660, 6.4), io), (t4S+1.16, (go[0]+6, go[1]+10, 6.6), git), (tCK-.06, (go[0]+4, go[1]+8, 7.1), io), (tCK+.34, (700, 590, 3.25), cik), (tJ2, (700, 596, 3.45), io), (DEM[1]+.30, (690, 600, 3.6), io), (tBU-.42, (694, 604, 3.7), io), (tBU-.02, (772, 742, 5.1), git), (tCAB+.55, (768, 738, 5.5), io), (tCK3-.05, (764, 738, 5.6), io), (tCK3+.45, (532, 548, 1.98), cik), (tUC+.2, (532, 552, 2.0), io), (t7S-.02, (590, 610, 2.35), io), (tCK4+.42, (486, 176, 4.0), git), (tDRT, (488, 172, 4.15), io), (tDRT+.9, (490, 168, 4.3), io)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 6); s = O.sars(t, [(tTEK, 8.), (tTAK, 7.), (tIPG, 8.), (tJ1, 20.), (tCK, 10.), (tJ2, 15.), (tJ3, 10.), (tJ4, 8.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
# ---------------------------------------------------------------- atın içi
tIC0, tIC1 = DEM[0]-.15, DEM[0]+1.04
def kam_ic(t):
    x, y, z = yol(t, [(tIC0, (960, 884, 11.)), (DEM[0]+.02, (985, 800, 2.6), cik), (DEM[0]+.34, (1000, 600, 1.25), io), (DEM[0]+.80, (1010, 576, 1.16), io), (tIC1, (960, 884, 13.), gir)]); a, b = el(t, 3., 1); s = O.sars(t, [(DEM[0], 9.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def ic_kare(t):
    F = IC.ic(t, olay=[(0, 'dinle'), (DEM[0]+.12, 'suclu'), (DEM[0]+.72, 'kapak')], ses=DEM[0], isik=1., aci=.12, salla=0., kam=kam_ic(t)); return yolbul(F, kam_ic, t, 30, .5)
# ---------------------------------------------------------------- I08: borazanlar, dev ağızlar, vazgeçiş
def son_kare(t): return esik_kare(t)
@functools.lru_cache(1)
def onceki():
    try:
        from film import modul
        return modul('H').kare(T0-.001).astype(f32)/255
    except Exception: return None
def kare(t, don=None):
    if tIC0 <= t < tIC1: F = ic_kare(t); k = 1-float(sg(t, tIC0, tIC0+.07)); F = O.ortu(F, k, (.02, .02, .025)); F = O.ortu(F, float(sg(t, tIC1-.10, tIC1)), (.90, .93, .96))
    elif t < (tTOZ0+tTOZ1)/2+.1: F = duvar_kare(t)
    else: F = esik_kare(t); F = O.ortu(F, 1-float(sg(t, tIC1-.02, tIC1+.22)) if t >= tIC1 else float(sg(t, tIC0-.05, tIC0)), (.90, .93, .96) if t >= tIC1 else (.02, .02, .025))
    F = toz_perde(F, 2*kis((t-tTOZ0)/(tTOZ1+.35-tTOZ0)), t); u = (t-T0)/.80
    if u < 1:
        a = onceki(); F = eri(a if a is not None else np.zeros_like(F)+f32(.03), F, max(0., u), 3) if u > 0 or a is None else a
    return bitir(F, int(t*30), ken=1.)

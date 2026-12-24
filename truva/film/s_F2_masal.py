"""F2, altın yarı (F08-F09): yalanın en güzel yeri. Her vuruş bir oyun:
  sunak   Apollon'un ışığı adamdan sunağa kayar, karanlıktan bir halat gelir, beline dolanır, onu iki kez çeker; adam geri yaslanır
  ip      yumruklar gerer, lifler atar, "koparıp"ta kopar; kamera iki yumruğun arasından geçip KAÇAR (kaçan biziz)
  kosu    sazlar iki yandan kırbaç gibi geçer, ay zıplar; "Bütün gece"de yüzüstü çamura
  saklan  ay göğü geçer; meşaleli arayıcılar sazların arkasından geçer, o başını gömer; bir mızrak ucu burnunun dibine saplanır, çekilir
  gemiler başını kaldırır: yelkenler tek tek açılır, filo onsuz gider
  ev      altın çizgi ufuktan eve koşar. Bir el uzanır (bizimki; bileğinde kopuk ip): üç kez dokunur, üçünde de dokunduğu toz olur (ev, çocuklar, baba)
  yuz     babanın tozu havada yüzünü kurar"""
from masal import *
from zaman import A, Z
import masal as M, oyun as O
us = lambda u, a, b: kis((u-a)/(b-a))
ALT = None                                             # s_F2_gercek koyar: altın yüzün altından çıkan gerçek portre
# ---------- anlar
T0 = A('F08')-.45
tSUN, tGOT, tGUN, tIPL, tKOP, tKAC = [A('F08@'+w) for w in ('Sunağa', 'götürecekleri', 'gün', 'iplerimi', 'koparıp', 'kaçtım')]
tBUT, tBAT, tSAZ, tYAT, tBENS, tYEL, tACM, tBEK = [A('F08@'+w) for w in ('Bütün', 'bataklıkta', 'sazların', 'yattım', 'bensiz', 'yelken', 'açmalarını', 'bekledim')]; e08 = A('F08$')
tART, tEVI, tNE2, tDNC, tYOL, tCOC, tYAS, tBAB, tBIR, tGOR = [A('F09@'+w) for w in ('Artık', 'evim', 'ne#2', 'dönecek', 'yolum', 'Çocuklarımı', 'yaşlı', 'babamı', 'bir', 'göremeyeceğim')]; e09 = A('F09$'); tAGL = A('F10')
kIP = tGUN+.10                                       # sunaktan yumruklara dalış biter
kKOS = tKAC+.03                                      # yumrukların arasından koşuya
kDUS = tBUT+.10                                      # yüzüstü düştüğü an
kGEM = tBENS+.30                                     # sazlardan denize
kEV = e08+.20                                        # çizgi ufuktan eve koşar
def cizgi_ek(kam, P): return [((x-kam[0])*kam[2]+960, (y-kam[1])*kam[2]+540) for x, y in P]
def karis(K, L, g):                                  # iki kareyi karıştırır
    for a, b in zip(K, L): a *= 1-g; a += b*f32(g)
    return K
# ---------- 1. sunak
NX, NY, _ = KAM['nefes']; NX -= 960; NY -= 540; GX = NX+ADAM['G'][0]; AX = GX+640      # genç adam, sunak
def cek_(t): return .46*O.vur(t, tGOT+.02, .20, .10, .10)+.54*O.vur(t, tGOT+.40, .22, .14, .08)
def kam_sunak(t):
    x, y, z = yol(t, [(T0-.6, (GX+440, NY+560, .99)), (kIP+.2, (GX+452, NY+566, 1.05), serbest(lambda u: u))]); a, b = el(t, 1.6, 4); s = O.sars(t, [(tGOT+.02, 7.), (tGOT+.40, 10.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
s_ = lambda t, a, b: float(sg(t, a, b))
def adam_(K, kam, t, x, y, ce):                       # halatın öbür ucundaki asker: sunaktan yana bakar, asılınca geriye yatar
    p, b = resim('m_adam_A'), resim('m_adam_A_bas'); r = .13*ce+.012*math.sin(t*1.9); ciz(K, 'm_adam_A', kam, 1., x+20*ce, y, sc=1., rot=r, sx=-1, parlak=.92, ortu=1); vx, vy = -(b.mil[0]-p.mil[0]), b.mil[1]-p.mil[1]; ciz(K, 'm_adam_A_bas', kam, 1., x+20*ce+vx-vy*math.sin(r), y+vy*math.cos(r), sc=1., rot=r-.10*ce, sx=-1, parlak=.92, ortu=1)
def sunak(t):
    kam = kam_sunak(t); K = zemin(kam, t); u = cek_(t); isk_ = GX+(AX-20-GX)*git(kis((t-tSUN-.02)/.36), 2.); gx, gy = NX+960, NY+14; mrk = KAM['nefes'][:2]
    ciz(K, 'm_gunes', kam, 1., gx, gy, sc=.62, rot=t*.045, derin=.9, merkez=mrk, parlak=.9, akis=(.18, 2, t*.5), ortu=1); isin(K, kam, (gx, gy), (isk_, NY+1000), 165, .55, t)
    for ad in 'ABDCE': adam(K, ad, kam, t, 1., 0., 1., .10, 1., .40, a=float(1-.85*sg(t, tSUN, tSUN+.5)))
    us_ = kis((t-tSUN-.06)/.62); sy_ = NY+985; q = .66; dx = 205*u; r1, r2 = O.zarf(t, tGOT-.02, .07, .02, .22), O.zarf(t, tGOT+.36, .07, .02, .26); egil_ = .085*(r1+r2)-.075*O.zarf(t, tGOT+.10, .10, .03, .16)-.10*O.zarf(t, tGOT+.50, .12, .3, .3); bx, by = GX+dx-14, NY+522; hz = kis((t-tSUN-.12)/.22); ger = float(sg(t, tGOT-.10, tGOT+.02)); tit = 9*math.exp(-6*max(0, t-tGOT-.02))*(t > tGOT)+12*math.exp(-6*max(0, t-tGOT-.40))*(t > tGOT+.40)
    # halat: belin üstündeki bağlı bileklerden çıkar, sarkar, sunağın ötesindeki askerin elinde biter; asker iki kez asılır
    wx_, wy_ = GX+dx+30, NY+432+4*math.sin(t*3.); ak, ay_ = AX+470, NY+1000; ce = r1+r2; hx, hy = ak-227+34*ce, ay_-473-6*ce; ge = .25+.75*max(ger*(1-.8*s_(t, tGOT+.20, tGOT+.34)), s_(t, tGOT+.34, tGOT+.42))
    adam_(K, kam, t, ak, ay_, ce); D_ = np.linspace(0, 1, 26); sk = 150*(1-ge)+16; H_ = np.stack([hx+(wx_-hx)*D_, hy+(wy_-hy)*D_+sk*4*D_*(1-D_)+tit*np.sin(t*53+D_*9)*np.sin(D_*math.pi)], 1); bl = lambda h, q=1.: [(wx_-6+22*math.cos(v), wy_+h+9*math.sin(v)) for v in np.linspace(0, 2*math.pi*q, 22)]
    adam(K, 'G', kam, t, 1., 1., 0., -.34*(1-float(sg(t, tSUN, tSUN+.3)))-.26*float(sg(t, tGOT, tGOT+.2)), 1., 1.10, dx=dx, egil_=egil_)
    halat(K, kam, [tuple(p) for p in H_], 6.5, 1., 0, t, kalin=2.2, burgu=-u*16); [halat(K, kam, bl(h), 5., 1., 0, t, kalin=1.9) for h in (-7, 5)]; halat(K, kam, [(hx+6, hy+4), (hx+16, hy+60), (hx+4, hy+130), (hx+20, hy+190+8*math.sin(t*4))], 6., 1., 0, t, kalin=2.)
    if us_ > 0:
        ciz(K, 'm_kiz_duman', kam, us(us_, .5, 1.), AX, sy_+16-440*q, sc=q*1.1, bukum=Bukum(lambda x, y: ((lambda h: (h*(15*np.sin(y*.013+t*1.5)+12*np.sin(y*.029+t*2.3)), h*4*np.sin(x*.016-t*1.3)))(np.clip((sy_-300-y)/330, 0, 1.8))), 70), akis=(.35, 3, t*.5), parlak=.92)
        ciz(K, 'sF2_sunak', kam, us_, AX, sy_+16, sc=q, ortu=1, parlak=.55+.60*math.exp(-((isk_-AX)/200)**2))
    for t0, g in ((tGOT+.02, .8), (tGOT+.40, 1.)): O.kivilcim(K[0], kam, GX+dx-10, NY+1000, t, t0, 26, 300, .5, 2.6, 3, -.5, 1.6, g)
    return K, kam, kam_sunak
# ---------- 2. ip kopar
IX, IY, _ = KAM['ip']
def kam_ip(t):
    x, y, z = yol(t, [(kIP-.10, (IX, IY+20, 1.04)), (tKOP, (IX, IY+20, 1.20), serbest(lambda u: u)), (tKOP+.18, (IX, IY+22, 1.08), serbest(cik)), (kKOS+.1, (IX, IY+16, 1.12), serbest(io))]); a, b = el(t, 2., 5); s = O.sars(t, [(tKOP+.03, 26.), (tKOP-.36, 8.), (tKOP-.17, 11.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def teller(K, kam, t):
    """ip tel tel atar: üç kol sırayla kopar, iki yana kıvrılıp fırlar; son kolla ip kopar"""
    F, E = K; X, Y, z = kam; x0, y0 = IX, IY+20
    for i, t0 in enumerate((tKOP-.36, tKOP-.17, tKOP+.0)):
        v = t-t0
        if v <= 0: continue
        u = cik(kis(v/.20)); so = 1-float(sg(t, tKOP+.01, tKOP+.09))
        if so <= 0: continue
        for yn in (-1, 1):
            for j in range(3):
                q = np.linspace(0, 1, 26); bo = (120+44*j+36*i)*u; ac = (1 if (i+j) % 2 else -1)*(.55+.25*j); th = ac*(1-(1-q)**2)*2.1*u+.12*math.sin(t*31+j*2+i)*math.exp(-5*v); dx_, dy_ = np.cumsum(np.cos(th))*bo/26, np.cumsum(np.sin(th))*bo/26; e_ = 120*kis((t-tKOP)/.09) if t > tKOP else 0.; R = np.stack([x0+yn*(22+e_+dx_), y0-6+5*i+dy_], 1); G = np.stack([(R[:, 0]-X)*z*S+W/2, (R[:, 1]-Y)*z*S+H/2], 1); cizgi(F, G, (4.6-.8*j)*z*S, ALTIN, .95*so, E=E, uc=(1, .25))
        if v < .16: isik_noktasi(F, (x0-X)*z+960, (y0-Y)*z+540, 54, .75*(1-v/.16))
def ip_(t):
    kam = kam_ip(t); K = zemin(kam, t); ger = .30+.70*float(io(kis((t-kIP+.05)/(tKOP-kIP)))); kop = kis((t-tKOP-.02)/.44); M.ip(K, kam, t, 1., ger, kop); teller(K, kam, t); return K, kam, sabit
def sabit(t): return 0., 0., 1.                       # bulanıklık yok
# ---------- 3. koşu: kaçan biziz
SX, SY, _ = KAM['saz']
@functools.lru_cache(1)
def saz_dizi(): r = np.random.default_rng(8); return [(r.uniform(-150, 150), r.uniform(-40, 40), r.choice((0, 0, 1)), r.uniform(0, 6)) for _ in range(40)]
def adimv(t): return (t-kKOS)*5.4                    # koşu adımı (rad/pi)
def kam_kosu_(t): x, y, _ = kam_kosu(t); z = math.exp(1.15*(t-kKOS)); return x/z, y/z, z          # yalnız bulanıklık için: tünel hızı
def kam_kosu(t): g = 1-float(sg(t, kDUS-.05, kDUS+.05)); return 960+g*26*math.sin(adimv(t)*math.pi*.5), 540+g*(24-52*abs(math.sin(adimv(t)*math.pi*.5)))-430*gir(kis((t-kDUS+.16)/.20)), 1.
def kosu(t):
    cx, cy, _ = kam_kosu(t); dx, dy = cx-960, cy-540; K = zemin((SX+dx*.3, SY+dy*.3, 1.), t, yildiz=.8); F, E = K; ciz(K, 'm_ay', (SX-dx*.25, SY-dy*.25-40, 1.), 1., x=SX+120, y=SY-230, sc=.8, parlak=.95, ortu=1)
    hiz = 5.2; v = (t-kKOS+.35)*hiz; D = saz_dizi(); n0 = int(v)
    for i in range(n0+7, n0-1, -1):                      # uzaktan yakına
        p = i-v; s = .34*math.exp((5.2-p)*.50)
        if s < .30 or s > 7.5: continue
        ox, oy, tur, fz = D[i % 40]; a = float(sg(s, .30, .52))*(1-float(sg(s, 4.6, 7.3))); X = 21360-ox-dx/s*1.0; yer = 300+oy*.4; Y = (1190 if tur == 0 else 990)-(yer+dy*(.4+.5*min(1.6, s)))/s
        mk = None if tur == 0 else np.clip((np.abs(xx/S-((21300-X)*s*1.+960))-(430*s))/(70*s), 0, 1).astype(f32); mk = None if tur == 0 else np.maximum(mk, np.clip((yy/S-(540+(yer+dy*(.4+.5*min(1.6, s)))-9*s))/(8*s), 0, 1))
        ciz(K, 'm_saz_on' if tur == 0 else 'm_saz_orta', (X, Y, s), 1., sx=-1. if i % 2 else 1., parlak=float(np.interp(s, [.3, 1., 3., 7], [.30, .75, .60, .28])), a=a, bul=float(np.interp(s, [.8, 2.5, 6], [0, .8, 4.])), ortu=float(sg(s, .5, 1.2)), bukum=egil(t*2.2+fz, 1190 if tur == 0 else 990, 1100, 90 if i % 2 else -90, .9, fz, 900), maske=mk)
    return K, (cx, cy, 1.), sabit
# ---------- 4. saklanma
def kam_saklan(t):
    x, y, z = yol(t, [(kDUS-.10, (SX+40, SY-240, 1.25)), (kDUS+.12, (SX-60, SY+150, 1.36), gir), (kDUS+.50, (SX-40, SY+96, 1.24), cik), (tSAZ-.05, (SX-10, SY+70, 1.12), io), (tYAT+.05, (SX-60, SY+96, 1.24), io), (tBENS-.05, (SX-30, SY+84, 1.20), io), (kGEM+.20, (SX+230, SY+10, 2.7), gir)]); a, b = el(t, 1.8, 6); s = O.sars(t, [(kDUS+.06, 20.), (tYAT-.22, 12.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def gomul(t): return O.gec(t, [(kDUS, .55), (kDUS+.50, .10), (tSAZ-.02, 1.), (tBENS-.10, .05), (kGEM+.1, -.10)], .26, .0, .06)      # başını gömme 0..1
def arayan(K, kam, ad, x, t, sc=.66, y=SY+196, yon=-1, par=.8, dur=0., egil_=0.):
    f = ord(ad); ad_ = (x-SX)*.013+f; bob = -13*abs(math.sin(ad_))*(1-dur); r = .035*math.sin(ad_)*-yon*(1-dur)+egil_; ciz(K, 'm_adam_'+ad, kam, 1., x, y+bob, sc=sc, rot=r, sx=yon if ad != 'E' else -yon, parlak=par, ortu=1, derin=.93, merkez=(SX, SY))
    if ad in 'ABCG': b = resim(f'm_adam_{ad}_bas'); p = resim('m_adam_'+ad); vx, vy = (b.mil[0]-p.mil[0])*sc*(yon if ad != 'E' else -yon), (b.mil[1]-p.mil[1])*sc; ciz(K, f'm_adam_{ad}_bas', kam, 1., x+vx-vy*math.sin(r), y+bob+vy, sc=sc, rot=r+.12*math.sin(t*3+f), sx=yon, parlak=par, ortu=1, derin=.93, merkez=(SX, SY))
def mesale(K, kam, x, y, t, sc=1., a=1.):
    """altın meşale: sap ve titreyen alev dilleri. (x,y) alevin dibi, dünya"""
    F, E = K; X, Y, z = kam; e = lambda P: np.stack([(np.asarray(P)[:, 0]-X)*z*S+W/2, (np.asarray(P)[:, 1]-Y)*z*S+H/2], 1); cizgi(F, e([(x+10*sc, y+150*sc), (x, y)]), 7*sc*z*S, ALTIN, a, E=E); cizgi(F, e([(x-13*sc, y-2), (x+13*sc, y-4)]), 9*sc*z*S, ALTIN, a, E=E)
    for i in range(6): b = (i-2.5)/2.5; h = (86-34*abs(b))*sc*(1+.22*math.sin(t*(13+i*1.7)+i*2)); q = np.linspace(0, 1, 14); cizgi(F, e(np.stack([x+b*13*sc*(1-q)+10*sc*np.sin(q*3.4+t*11+i)*q+16*sc*q*q, y-h*q], 1)), 3.6*sc*z*S, (.50, .84, 1.), a, E=E, uc=(.9, .1))
    ex, ey = (x-X)*z+960, (y-45*sc-Y)*z+540; tit = 1+.10*math.sin(t*17)+.07*math.sin(t*29); isik_noktasi(F, ex, ey, 60*sc*z, .55*a*tit, (.40, .76, 1.)); isik_noktasi(F, ex, ey, 210*sc*z, .20*a*tit, (.34, .68, 1.)); return ex, ey
def su_halka(K, kam, x, y, t, t0, n=3, hiz=230, omur=1.3, guc=1.):
    """altın su halkaları (yatık elips)"""
    F, E = K; X, Y, z = kam
    for i in range(n):
        v = t-t0-i*.13
        if not 0 < v < omur: continue
        r = 16+hiz*v**.8; th = np.linspace(0, 2*math.pi, 70); P = np.stack([(x+r*np.cos(th)*(1+.02*np.sin(5*th+i))-X)*z*S+W/2, (y+r*.20*np.sin(th)-Y)*z*S+H/2], 1); cizgi(F, P, 2.6*z*S*(1-.6*v/omur), ALTIN, guc*(1-v/omur)**1.5, E=E)
def damlacik(K, kam, x, y, t, t0, n=60, hiz=620, omur=.75, tohum=1, guc=1.):
    """altın su sıçraması"""
    v = t-t0
    if not 0 < v < omur*1.3: return
    r = np.random.default_rng(tohum); X, Y, z = kam; th = -math.pi*(.06+.88*r.random(n)); h = hiz*(.3+.8*r.random(n)); px, py = x+np.cos(th)*h*v, y+np.sin(th)*h*v*.8+900*v*v; m = py < y+6; B = np.zeros((H, W), f32); w_ = (1.2+5*r.random(n)**3)*guc*max(0, 1-v/(omur*1.3))*m; sac(B, ((px-X)*z*S+W/2).astype(f32), ((py-Y)*z*S+H/2).astype(f32), (w_*9*S*S).astype(f32)); K[0][:] += (cv2.GaussianBlur(B, (0, 0), 1.5*max(.6, S))*2.6)[..., None]*SICAK
def saklan(t):
    kam = kam_saklan(t); hz = 1-float(sg(t, kDUS+1.0, kDUS+1.7)); tg = t+2.2*float(np.interp(t, [kDUS, tSAZ], [0, 1])); K = zemin((kam[0]+900*float(io(kis((t-kDUS-.1)/(tSAZ-kDUS)))), kam[1], kam[2]), t); m = (SX, SY); C = lambda ad, **k: ciz(K, ad, kam, 1., merkez=m, **k)
    g = gomul(t); ma = kis((t-kDUS)/(tBENS-kDUS)); th = math.pi*(.88-.60*io(ma)); C('m_ay', derin=.62, x=SX+60+800*math.cos(th), y=SY+250-600*math.sin(th), ortu=1, parlak=.95)     # ay bütün gece göğü geçer
    # arayıcılar: önde meşaleli, ardında mızraklı; mızraklı tam onun önünde durur, saplar, yürür
    tSP = tYAT-.22; dr = kf(t, [(tSAZ-.42, SX+1560), (tSP-.16, SX-262), (tSP+.36, SX-300), (tBENS+.34, SX-1500)], lambda u: u); xE = kf(t, [(tSAZ-.42, SX+1130), (tSP-.10, SX-720), (tSP+.42, SX-1010), (tBENS+.2, SX-1900)], lambda u: u); ex, ey = (xE-112-kam[0])*kam[2]+960, (SY-262-kam[1])*kam[2]+540; var_ = float(sg(t, tSAZ-.40, tSAZ-.10)*(1-sg(t, tBENS-.25, tBENS+.05)))
    C('m_saz_arka', derin=.84, bukum=egil(tg, SY+195, 420, 20, .4, 0, 520), parlak=.55)
    ms = O.zarf(t, tSP-.10, .10, .16, .16); dur = float(sg(t, tSP-.18, tSP-.06))*(1-float(sg(t, tSP+.34, tSP+.46)))
    if tSAZ-.42 < t < tBENS+.34: arayan(K, kam, 'E', xE, t, par=.92, y=SY+190); mesale(K, kam, xE-112, SY-250-9*abs(math.sin(xE*.013)), t, .95, var_); arayan(K, kam, 'A', dr, t, par=.88, dur=dur, egil_=-.16*ms)
    y0 = 640; bk = Bukum(lambda x, y: ((lambda h: (-26*g*h, 132*g*h))(np.clip((y0+250-y)/330, 0, 1)**1.2*np.clip((21420-x)/150, 0, 1))), 150)
    C('m_saz_genc', sy=M._nefes(t, 1.6*(1-.9*float(sg(t, tSAZ, tSAZ+.3))*(1-float(sg(t, tBENS-.1, tBENS+.1))))), ortu=0, parlak=1.02, bukum=bk)
    if dur > 0 or ms > 0:                                # mızrak: adamın elinden burnunun dibine
        F, E = K; X, Y, z = kam; hx, hy = dr-150, SY-116; uc0 = np.array((dr-196, SY+150)); uc1 = np.array((SX-428, SY+398)); ux = uc0*(1-ms)+uc1*ms; dv = np.array((hx, hy))-ux; dv /= np.hypot(*dv); n = np.array((-dv[1], dv[0])); e = lambda p: ((p[0]-X)*z*S+W/2, (p[1]-Y)*z*S+H/2); a_ = min(1., dur+ms); son = ux+dv*(560); cizgi(F, [e(son), e(ux+dv*60)], 10*z*S, LACI, .9*a_); [cizgi(F, [e(son+n*s_), e(ux+dv*62+n*s_)], 2.6*z*S, ALTIN, a_, E=E) for s_ in (-4.5, 4.5)]
        uc_ = np.array([e(ux), e(ux+dv*46+n*14), e(ux+dv*76), e(ux+dv*46-n*14), e(ux)]); al = np.zeros((H, W), np.uint8); cv2.fillPoly(al, [np.round(uc_*16).astype(np.int32)], 255, cv2.LINE_AA, 4); al = al.astype(f32)[..., None]/255*f32(a_); F *= 1-al*.9; F += al*np.array(ALTIN, f32)*.40; cizgi(F, uc_, 3*z*S, (.5, .86, 1.), a_, E=E); cizgi(F, [e(ux), e(ux+dv*74)], 2*z*S, ALTIN, a_, E=E)
    su_halka(K, kam, SX-430, SY+400, t, tYAT-.22, 3, 260); damlacik(K, kam, SX-430, SY+398, t, tYAT-.22, 34, 380, .5, 4, .9)
    su_halka(K, kam, SX-90, SY+410, t, kDUS, 4, 420, 1.5); damlacik(K, kam, SX-90, SY+400, t, kDUS, 110, 820, .8, 2)
    C('m_saz_orta', derin=1.05, bukum=egil(tg, SY+420, 720, 40+90*math.exp(-3*max(0, t-kDUS)), .45, 1.1, 640), parlak=.92, ortu=.75); C('m_saz_on', derin=1.35, bukum=egil(tg, SY+690, 1200, 74+200*math.exp(-3*max(0, t-kDUS)), .5, 2.3, 900), parlak=.46, bul=3.2, ortu=1)
    if var_ > 0: L_ = np.exp(-(((xx/S-ex)/(600*kam[2]))**2+((yy/S-ey)/(700*kam[2]))**2))*var_; K[0][:] *= (1-.40*var_+1.0*L_)[..., None]                  # meşale yaklaştıkça sazlar yanar gibi parlar
    return K, kam, kam_saklan
# ---------- 5. gemiler onsuz gider
YX, YY, _ = KAM['yelken']
def kam_gemi(t): x, y, z = yol(t, [(kGEM-.10, (YX+10, YY+30, .62)), (kGEM+.42, (YX, YY, 1.), cik), (tBEK, (YX+10, YY+16, 1.10), io), (kEV-.05, (YX+30, YY+22, 1.18), io), (kEV+.34, (YX+1500, YY+40, 1.25), gir)]); a, b = el(t, 1.6, 8); return x+a/z, y+b/z, z
def gemiler(t):
    kam = kam_gemi(t); K = zemin(kam, t); ac = float(np.interp(t, [tYEL-.12, tACM+.42], [.18, 1.])); gt = io(kis((t-tACM-.15)/(kEV-tACM+.35)))
    yelken(K, kam, t, 1., ac=ac, git=gt); X, Y, z = kam
    o = float(sg(t, kGEM-.05, kGEM+.35)); kk = (SX-250+40*(1-o), SY+20+130*(1-o)-8*(z-1)*100, 1.22*z); g = O.gec(t, [(kGEM-.2, .3), (kGEM+.25, .0), (tBEK, .20)], .3)
    if t < kEV+.2:
        a = float(1-sg(t, kEV-.02, kEV+.16)); bk = Bukum(lambda x, y: ((lambda h: (-20*g*h, 110*g*h))(np.clip((890-y)/330, 0, 1)**1.2*np.clip((21420-x)/150, 0, 1))), 150); ciz(K, 'm_saz_orta', (kk[0], kk[1]-30, kk[2]*1.12), 1., bukum=egil(t, SY+420, 720, 40, .45, 1.1, 640), parlak=.42, ortu=.9, a=a, bul=1.6); ciz(K, 'm_saz_genc', kk, 1., ortu=1, parlak=.80, bukum=bk, sy=M._nefes(t, 1.6), a=a)
        ciz(K, 'm_saz_on', (kk[0]-60, kk[1]+40, kk[2]*1.3), 1., bukum=egil(t, SY+690, 1200, 74, .5, 2.3, 900), parlak=.40, bul=5, ortu=1, a=a)
    v = (t-kEV+.42)/.60                                 # ufuk çizgisinde sağa koşan ışık
    if v > 0: F = K[0]; hx = YX-900+3300*gir(kis(v))+200*kis(v); ex, ey = (hx-X)*z+960, (YY+40-Y)*z+540; s_ = np.linspace(0, 1, 40); P = np.stack([(hx-(1-s_)*760-X)*z*S+W/2, np.full(40, (YY+40-Y)*z*S+H/2)], 1); cizgi(F, P, 6*S, (.45, .82, 1.), .9, E=K[1], uc=(.02, 1)); isik_noktasi(F, ex, ey, 34, 1.3)
    return K, kam, kam_gemi
# ---------- 6. ev, el, toz
EX, EY, _ = KAM['ev']; PEN = (EX-262, EY+4); COC = (EX-150, EY+92); BAB = (EX-22, EY-8)       # dokunulan üç yer: pencere kanadı, çocuklar, babanın eli
def kam_ev(t): x, y, z = yol(t, [(kEV-.05, (EX-200, EY+46, 1.16)), (tEVI, (EX-60, EY+10, 1.06), serbest(io)), (tNE2, (EX-40, EY+14, 1.10), io), (tCOC, (EX-60, EY+40, 1.20), io), (tBAB, (EX-20, EY+10, 1.22), io), (tBIR+.5, (EX, EY, 1.0), io), (e09+1.5, (EX, EY, 1.0), io)]); a, b = el(t, 1.6, 2); g = 1-float(sg(t, tBIR-.1, tBIR+.4)); return x+a*g/z, y+b*g/z, z
@functools.lru_cache(1)
def ev_harita():
    """evin toz sırası: önce dokunulan pencereden dışarı doğru ev, en son kapıdan bize gelen yol"""
    p = resim('m_ev'); v = M._dagit_hazir(p, 22000, None, 5, (520, -190)); h, w = v['harita'].shape; q = 4; Y, X = np.mgrid[0:h, 0:w].astype(f32); X, Y = X*q/p.k+p.x0, Y*q/p.k+p.y0; r = np.random.default_rng(4); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(h//22+4, w//22+4)).astype(f32), (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC)+.45*cv2.resize(r.normal(size=(h//5+2, w//5+2)).astype(f32), (w, h)); g = (g-g.min())/np.ptp(g)
    d = np.hypot(X-PEN[0], Y-PEN[1])/1250; D = np.clip(.50*d+.10*(g-.4), 0, .56); yolu = (Y > 905+EY-540) & (X > EX-760) & (X < EX+300); dy = np.clip((Y-(EY+365))/190, 0, 1); D = np.where(yolu, np.clip(.62+.30*dy+.06*(g-.5), .6, 1.), D); v['harita'] = D.astype(f32); k = p.k; v['D'] = v['harita'][np.clip(((v['y']-p.y0)*k/q).astype(int), 0, h-1), np.clip(((v['x']-p.x0)*k/q).astype(int), 0, w-1)]; p._be = v; return p
def ev_toz(K, kam, u, **k): p = ev_harita(); p._dk, p._dv = ('d', 22000, None, 5, (520, -190)), p._be; return dagit(K, 'm_ev', kam, u, (520, -190), tane=22000, **k)
def el_hedef(t):
    """parmak ucunun yeri (dünya), ölçek, dönme, parmak kıvrımı 0..1"""
    y = [(kEV+.25, (EX-1150, EY+640)), (tEVI-.20, (PEN[0]-120, PEN[1]+70)), (tEVI+.02, PEN), (tEVI+.34, (PEN[0]-70, PEN[1]+30)), (tNE2, (PEN[0]-150, PEN[1]+90)), (tYOL+.1, (PEN[0]-190, PEN[1]+170)), (tCOC-.05, (COC[0]-170, COC[1]+50)), (tCOC+.26, COC), (tCOC+.62, (COC[0]-40, COC[1]-10)), (tYAS, (BAB[0]-190, BAB[1]+100)), (tBAB+.08, (BAB[0]-14, BAB[1]+6)), (tBAB+.55, (BAB[0]-10, BAB[1]+14)), (tGOR+.10, (BAB[0]-70, BAB[1]+120)), (e09+.25, (EX-900, EY+900))]
    p = kf(t, y, io); kv = O.gec(t, [(0, .25), (tEVI-.15, 0.), (tEVI+.12, .35), (tCOC-.05, .0), (tCOC+.40, .45), (tYAS, .0), (tBAB+.30, .25), (tBIR+.2, .9)], .24, .05, .10); return p[0], p[1], kv
def el_(K, kam, t, a=1.):
    x, y, kv = el_hedef(t); p = resim('sF2_el'); q = p.j['uc']['orta']; sc = .84; r = -.06+.05*math.sin(t*1.1)-.16*float(sg(t, tBIR, e09)); c, s = math.cos(r), math.sin(r); vx, vy = (q[0]-p.mil[0])*sc, (q[1]-p.mil[1])*sc; X, Y = x-(vx*c-vy*s), y-(vx*s+vy*c); k2 = kv
    f = lambda wx, wy: ((lambda u, w_: (u*(-60*k2), u*u*(92*k2)+u*0))(np.clip((((wx-X)*c+(wy-Y)*s)/sc-300)/260, 0, 1.2), 0)); ciz(K, 'sF2_el', kam, 1., X, Y, sc=sc, rot=r, ortu=1, parlak=1.04, a=a, bukum=Bukum(f, 130))
    g = lambda px, py: (X+((px-p.mil[0])*c-(py-p.mil[1])*s)*sc, Y+((px-p.mil[0])*s+(py-p.mil[1])*c)*sc); B0, B1 = p.j['uc']['bilek_ust'], p.j['uc']['bilek_alt']                   # bileğinde kopuk ip
    for j, (ka, sa) in enumerate(((-26, 0.), (6, 1.))): u = np.linspace(0, 1, 9); P = [g(B0[0]-ka*.8+(B1[0]-B0[0])*v+26*math.sin(v*math.pi), B0[1]+ka*.95+(B1[1]-B0[1])*v+16*math.sin(v*math.pi)) for v in u]; halat(K, kam, P, 15*sc, a, 0, t, kalin=2.0)
    w0 = g(B1[0]-6, B1[1]+2); sal = .5+.25*math.sin(t*2.3)+.10*math.sin(t*5.1); P = [w0]; h = sal
    for j in range(7): h = h+.26*math.sin(t*2.6-j*.7)*.35+.10; P.append((P[-1][0]+math.cos(1.25+h*.5)*30*sc, P[-1][1]+math.sin(1.25+h*.5)*30*sc))
    halat(K, kam, P, 13*sc, a, 0, t, kalin=2.0)
def ev_(t, yuz=True):
    kam = kam_ev(t); K = zemin(kam, t); m = (EX, EY); u = kis((t-kEV+.16)/(tEVI-.24-kEV)); ue = 0. if t < tEVI else float(np.interp(t, [tEVI+.02, tNE2-.06, tDNC-.05, tYOL+.42, tYOL+1.1], [0., .400, .435, .715, 1.])); F = K[0]; us_ = lambda a, b: kis((u-a)/(b-a)); kx, ky = resim('m_ev').j['kapi']
    if ue <= 0: ciz(K, 'm_ev', kam, us_(0, .82), merkez=m, ortu=1, parlak=.84, akis=(.08, 3, t*.3))
    elif ue < 1: ev_toz(K, kam, ue, merkez=m, ortu=1, parlak=.84)
    g = us_(.6, 1)*(1-kis(ue*2.6))
    if g > 0: isik_noktasi(F, (kx-kam[0])*kam[2]+960, (ky+60-kam[1])*kam[2]+540, 200*kam[2], .17*g*(1+.08*math.sin(t*3.1)+.05*math.sin(t*7.3)), (.40, .76, 1.))
    def D(ad, uu_, z, **k):
        if z <= 0: ciz(K, ad, kam, uu_, merkez=m, ortu=1, **k)
        elif z < 1: dagit(K, ad, kam, z, (520, -190), merkez=m, ortu=1, **{a: b for a, b in k.items() if a in ('x', 'y', 'sc')})
    kac = float(sg(t, tCOC-.30, tCOC+.35)); c1, c2 = resim('m_ev_cocuk_1'), resim('m_ev_cocuk_2'); hop = lambda f: -16*abs(math.sin((t-tCOC)*8.5+f))*O.zarf(t, tCOC-.45, .2, .7, .2)           # çocuklar dedelerine koşar
    D('m_ev_cocuk_2', us_(.70, .98), kis((t-tCOC-.24)/1.0), x=c2.mil[0]+44*kac, y=c2.mil[1]+hop(0), **({} if t > tCOC+.24 else dict(sy=M._nefes(t+1, 2), rot=.008*math.sin(t*1.1+1)+.05*kac)))
    if t < tKUR+.34: D('m_ev_baba', us_(.55, .92), 0., a=1-float(sg(t, tKUR, tKUR+.32)), sy=M._nefes(t, 1.4), rot=-.02*float(sg(t, tYAS-.1, tBAB)))
    D('m_ev_cocuk_1', us_(.65, .96), kis((t-tCOC-.34)/1.05), x=c1.mil[0]+36*kac, y=c1.mil[1]+hop(1.4), **({} if t > tCOC+.34 else dict(sy=M._nefes(t+2, 2), rot=.006*math.sin(t*.9)+.04*kac)))
    if ALT and t >= tACI: ALT(K, kam, t)
    if yuz and tKUR <= t < tDOK+1.2: toz_yuz(K, kam, t)
    if kEV+.25 < t < e09+.3: el_(K, kam, t, float(1-sg(t, tGOR+.25, e09+.2)))
    return K, kam, kam_ev
# ---------- 7. babanın tozu: figür -> yüz -> (yüz gözden açılır) dökülür, gözde toplanır
YUZ = (EX+46, EY+58, 1.0)                              # m_baba_yuz milinin yeri ve ölçeği: gözü portrenin gözüne oturur
tKUR, tACI, tDOK = tBAB+.10, max(tGOR+.40, e09+.46), max(e09+1.0, tAGL-.20)      # kuruluş, tutuş, açılma, döküldü
@functools.lru_cache(1)
def toz_nokta(n=46000):
    a, q = resim('m_ev_baba'), resim('m_baba_yuz'); r = np.random.default_rng(11); k, R, _, _ = a.d[0]; ys, xs = np.nonzero(R[..., 3] > 90); i = r.choice(len(ys), n); A0 = np.stack([(xs[i]+r.random(n))/k+a.x0, (ys[i]+r.random(n))/k+a.y0], 1); hx, hy = M._hedef(q, n); B0 = np.stack([(hx-q.mil[0])*YUZ[2]+YUZ[0], (hy-q.mil[1])*YUZ[2]+YUZ[1]], 1)
    for (ox, oy, rx, ry), (i0, i1) in zip(((-90, -52, 62, 50), (-186, -205, 44, 78), (-246, -28, 12, 44)), ((0, .085), (.085, .15), (.15, .165))): j = slice(int(i0*n), int(i1*n)); m = j.stop-j.start; B0[j] = np.stack([YUZ[0]+(ox+rx*r.normal(0, .55, m))*YUZ[2], YUZ[1]+(oy+ry*r.normal(0, .55, m))*YUZ[2]], 1)      # gravürde boş kalan aydınlık yerler (yanak, alın, burun) altında delik gibi kalmasın
    ia, ib = np.argsort(A0[:, 1]+.35*A0[:, 0]), np.argsort(B0[:, 1]+.35*B0[:, 0]); C = np.empty_like(A0); C[ib] = A0[ia]; return C.astype(f32), B0.astype(f32), r.random((n, 6)).astype(f32)       # üstteki toz üste gider: karışmadan kurulur
GOZ = [0., 0.]                                          # tozun toplandığı göz (masal dünyası; s_F2_gercek doldurur)
def toz_yuz(K, kam, t):
    A_, B_, r = toz_nokta(); X, Y, z = kam; n = len(A_); u = np.clip((t-tKUR-.14-.16*r[:, 0]-.14*(1-(A_[:, 1]-A_[:, 1].min())/600))/.42, 0, 1); u = u*u*(3-2*u); th = r[:, 1]*6.28; kv = np.sin(math.pi*u)*(60+150*r[:, 2]); P = A_*(1-u)[:, None]+B_*u[:, None]; px, py = P[:, 0]+kv*np.cos(th+u*3), P[:, 1]+kv*.7*np.sin(th+u*3)-60*np.sin(math.pi*u); s = 2.0; px = px+s*np.sin(t*2.1+r[:, 3]*6.28)*u; py = py+s*np.cos(t*1.7+r[:, 4]*6.28)*u
    d = np.hypot(B_[:, 0]-GOZ[0], B_[:, 1]-GOZ[1])/620; v = np.clip((t-tACI-(tDOK-tACI)*.62*np.clip(d+.10*(r[:, 2]-.5), 0, 1))/.62, 0, 1.4); ic = r[:, 5] < .05          # gözden dışa doğru çözülür; onda biri göze toplanır
    q = np.minimum(1, v); g2 = q*q*(3-2*q); dx = np.where(ic, (GOZ[0]-px)*g2, 60*np.sin(r[:, 3]*6.28+v*3)*v+(r[:, 4]-.5)*70*v); dy = np.where(ic, (GOZ[1]+4-py)*g2-90*np.sin(math.pi*q), 620*v*v*(.6+.9*r[:, 2])-30*np.sin(math.pi*np.minimum(1, v))); px, py = px+dx, py+dy; w = (.55+2.0*r[:, 4]**4)*(.55+.45*np.sin(t*9*r[:, 0]+r[:, 2]*6))*np.where(ic, np.clip((1.06-v)/.25, 0, 1), np.clip(1-v/1.05, 0, 1)**1.2); w = w*(.30+.70*u)*float(sg(t, tKUR, tKUR+.18))
    B = np.zeros((H, W), f32); sac(B, ((px-X)*z*S+W/2).astype(f32), ((py-Y)*z*S+H/2).astype(f32), (w*1.30*S*S).astype(f32)); G = cv2.GaussianBlur(B, (0, 0), .8*max(.7, S))*1.7+cv2.resize(cv2.GaussianBlur(cv2.resize(B, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 1.6*S), (W, H), interpolation=cv2.INTER_LINEAR)*1.5; G = 1.15*(1-np.exp(-G/1.15)); K[0][:] += G[..., None]*np.array((.42, .80, 1.), f32)
    a = float(sg(t, tKUR+.46, tKUR+.80))
    if a > 0 and t < tDOK: mk = None if t < tACI else yuz_acik(t, kam, ters=True); ciz(K, 'm_baba_yuz', kam, 1., YUZ[0], YUZ[1], sc=YUZ[2], a=.80*a, maske=mk, akis=(.30, 7, t*.5), merkez=kam[:2])
    return K
@functools.lru_cache(1)
def acik_gur(): r = np.random.default_rng(6); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(H//int(46*S+1)+4, W//int(46*S+1)+4)).astype(f32), (0, 0), .9), (W, H), interpolation=cv2.INTER_CUBIC)+.4*cv2.resize(r.normal(size=(H//int(12*S+1)+4, W//int(12*S+1)+4)).astype(f32), (W, H)); return g/np.abs(g).max()
def yuz_acik(t, kam, ters=False):
    """gözden dışarı açılan delik (ekran maskesi 0..1): altın maskenin altından gerçek yüz görünür"""
    X, Y, z = kam; ex, ey = (GOZ[0]-X)*z*S+W/2, (GOZ[1]-Y)*z*S+H/2; d = np.sqrt((xx-ex)**2+((yy-ey)*.92)**2)/(620*S*z)+.10*acik_gur(); f = (t-tACI)/((tDOK-tACI)*.62+.10); m = np.clip((f*1.12-d)/.10, 0, 1); m = m*m*(3-2*m); return 1-m if ters else m

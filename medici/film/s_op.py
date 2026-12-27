"""O: Defterin üçüncü sütunu. P: Kapı, son kez."""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, oda, ZA, KX, KY, oda_duvar, mektup_ac, tikla
from s_c import bos_, nokta, df_florin, acan
from s_ef import SD, df_lorenzo, df_savas, sutun1, muhur
from s_g import pul
from s_h import taban, fatih_madalya, df_medal
from s_i import df_yigin
from s_j import df_mezar, lahit
from s_kl import s_duk, tahtirevan, tumu, df_gal, df_bakir, jupiter
from s_mn import sutun7, yildizli, tablo_deniz
_agac = [Parca(kutu(-80, -80, 2080, 1240), 'agac', 8900, .02, 1.5, -.34, dikis=0)]+[Parca(kutu(-80, y, 2080, 3), 'kara', 8901+i, ton=-.2, dikis=0, a=.5) for i, y in enumerate((250, 545, 830))]
NX = (520, 1400)
def goz_b(x, P=None, t=None):
    """büyük göz; P: içindeki boşluk"""
    N_ = kemer(x, 960, 560, 860, .5); O = [Parca(kemer(x, 976, 604, 904, .5), 'altin', 8910+int(x), .1, .7, -.15, (.8, .4, .25), dikis=1.1), Parca(N_, 'karanlik', 8911+int(x), .1, 1., -.02, (1.57, .3, 0), dikis=1.)]
    return O+(kirp(oyuk(P, kenar=.7, ad=f'bos{int(x)}'), N_) if P is not None else [])
_PK = uygula(tasi(NX[0]+10, 380)@olc(1.25), siluet(tam('katil'))); _PG = uygula(tasi(NX[1]+10, 380)@olc(1.25), siluet(tam('galileo')))
def mektup_(x, y, k, w, sv, M=None): return mektup_ac(1e9 if sv >= 1 else 0, dict(suclu=0. if sv >= 1 else 1e8, ad_=0), 1., tasi(x, y)@olc(k), ) if sv >= 1 else mektup_ac(sv, dict(suclu=.2, ad_=-9), 1., tasi(x, y)@olc(k))
def s_iki(t):
    a = b('O01'); g = [sz('O01', 'iki')-.3, sz('O01', 'iki')+.1]; su = sz('O01', 'suçlu')-.35; kl = [sz('O01', 'Biri')-.05, sz('O01', 'Öteki')-.05]; O = list(_agac)+goz_b(NX[0], _PK)+goz_b(NX[1], _PG); yl = ara(t, sz('O01', "Galileo'ydu")-.1, sz('O01', "Galileo'ydu")+.6)
    if yl > 0: O += gorun(kirp(yildizli(_PG, t), kemer(NX[1], 960, 560, 860, .5)), yl)
    for i, x in enumerate(NX):
        u = otur((t-g[i])/.9); d = ara(t, kl[i], kl[i]+.75)
        if u <= 0 or d >= 1: continue
        O += T(mektup_(0, 0, 1.12, 1., min(1.01, max(0, t-su)*1.)), tasi(x+(i*2-1)*900*(1-u), 520+1150*d*d)@don((i*2-1)*(.05+.25*d)+.4*(1-u)*(1-2*i)))
    return O
ekle(b('O01', -.85), s_iki, 1.8, kam=[(b('O01'), 960, 540, 1.0), (sz('O01', 'aynı'), 960, 540, 1.0), (sz('O01', 'suçlu')+.4, 960, 540, 1.10), (sz('O01', 'Biri')+.3, 880, 540, 1.05), (sz('O01', "Galileo'ydu"), 1080, 520, 1.08), (s('O01', .5), 1120, 500, 1.15)])
def s_arka(t):
    a = b('O02'); f = sz('O02', 'belli')-.35; u = min(1, max(0, (t-f)/.9)); c = math.cos(math.pi*u); O = list(_agac)+[p.kop(ton=p.ton-.35) for p in goz_b(NX[0], _PK)+goz_b(NX[1], _PG)]; g = ara(t, a-.4, a+.5); q = zarf() if c > 0 else [Parca(kutu(-310, -200, 620, 400), 'fildis', 8930, .1, .8, -.04, dikis=1.1)]+[p.kop(a=p.a*v) for s_, y, v, r0 in (('BU ADAM', -18, ara(t, sz('O02', 'Bu')-.1, sz('O02', 'Bu')+.15), 8931), ('NE YAPTI?', 96, ara(t, sz('O02', 'ne')-.1, sz('O02', 'ne')+.15), 8950)) if v > 0 for p in harfler(s_, 0, y, 86, 'kizil', y0=r0, ton=-.05)]
    return O+T(q, tasi(960, 540+500*(1-g))@don(-.04)@olc(1.5*max(.04, abs(c)), 1.5))
ekle(b('O02', -.6), s_arka, 1.3, kam=[(b('O02'), 960, 540, 1.0), (sz('O02', 'yaptı'), 960, 540, 1.10), (s('O02', .5), 960, 540, 1.22)])
def s_duk2(t):
    a = b('O03'); T0 = b('L07'); tt = float(np.interp(t, [a-1, a+1.4, sz('O03', 'yaptığını')+.5, sz('O03', 'kimin')-.2, sz('O03', 'istediğini')+.7, a+8], [T0+6.6, T0+7.6, T0+9.4, T0+10.1, T0+12.3, T0+12.6])); v = sz('O03', 'Yine')-.2; u = (t-v)/3.6
    return s_duk(tt, T(tahtirevan(t, 'bos', 1.), tasi(1950-900*u, 700)@olc(.62)) if u > 0 else [], ara(t, sz('O03', 'verdi')-.1, sz('O03', 'verdi')+.9))
ekle(b('O03', -.7), s_duk2, 1.4, kam=[(b('O03'), 1100, 500, 1.15), (sz('O03', 'yaptığını'), 1240, 440, 1.25), (sz('O03', 'istediğini'), 960, 520, 1.0), (sz('O03', 'Yine'), 1000, 520, 1.02), (s('O03', .7), 1420, 480, 1.6)])
# --- iki satır yan yana
def kart(i, icerik, x):
    """defterin bir sütunu, tek başına"""
    x0 = goz_yer(i); D_ = [p for p in defter_sayfa() if x0-262 <= p.P[:, 0].min() and p.P[:, 0].max() <= x0+262]; return T(D_+icerik, tasi(x-x0, 0))
def s_iki_satir(t):
    a = b('O04'); u = ss((t-a+.5)/1.3); f = sz('O04', 'ödedi')-.6; od = ara(t, sz('O04', 'Floransa')-.1, f); dk = ara(t, sz('O04', 'Dük')-.3, sz('O04', 'Dük')+.4); O = list(_agac)
    L_ = kart(1, df_lorenzo()+df_savas()+acan(1, 'halk')+ad_yaz(1, 'LORENZO'), 560-900*(1-u)); G_ = kart(5, df_gal()+df_bakir()+acan(5, 'duk')+ad_yaz(5, 'GALILEO'), 1360+900*(1-u)); kt = lambda x, y, s: [Parca(kutu(x-250, -14, 500, 1108), 'kara', s, dikis=0, a=.55*y, parla=0)]
    return O+L_+G_+(kt(1360, od*(1-dk), 8940) if od > 0 else [])+(kt(560, dk, 8941) if dk > 0 else [])
ekle(b('O04', -.7), s_iki_satir, 1.5, kam=[(b('O04'), 960, 540, 1.0), (sz('O04', 'Floransa')+.3, 780, 560, 1.12), (sz('O04', 'ödedi'), 640, 640, 1.35), (sz('O04', 'Dük')+.2, 1180, 600, 1.15), (s('O04', .5), 1340, 700, 1.5)])
FY = [df_florin, df_savas, df_medal, lambda: df_yigin(1.), df_mezar, df_bakir]
def s_ucuncu(t):
    """fiyatlar, isteneni bırakıp kapıyı açanın yanına iner"""
    from s_c import df_cosimo; from s_h import df_katil; from s_i import df_cem; from s_j import df_mik
    k0 = sz('O05', 'Kapıyı')-.35; O = list(defter_sayfa())+df_cosimo()+df_lorenzo()+df_katil()+df_cem()+df_mik()+df_gal()+bos_(7); O += acan(0, 'yonetici')+acan(1, 'halk')+acan(2, 'fatih')+acan(3, 'papa2')+acan(4, 'klem')+acan(5, 'duk')+sutun7()
    for i, a_ in enumerate(('COSIMO', 'LORENZO', 'KATİL', 'CEM', 'MICHELANGELO', 'GALILEO')): O += ad_yaz(i, a_, boy=28 if i == 4 else 34)
    for i, f in enumerate(FY):
        v = otur((t-k0-(5-i)*.17)/.75); x = goz_yer(i); e = 9*math.sin(t*22+i)*ara(t, k0-.7, k0)*(v <= 0); y = 696+(1000-696)*max(0, v); r = 1-.42*max(0, v); x1 = x; x = x+138*max(0, v); O += ([Parca(daire(x, y, 66*min(1, v*2), n=40), 'fildis', 8960+i, ton=-.05, yon=(-2.3, .3, .2), dikis=1., kalk=.4)] if v > 0 else [])+[p.kop(kalk=p.kalk+.5*(0 < v < 1)) for p in T(f(), tasi(x+e*.3, y)@olc(r)@tasi(-x1, -706))]
    return O
ekle(b('O05', -.75), s_ucuncu, 1.6, sinir=(-900, -500, 4900, 1700), kam=[(b('O05'), 2830, 640, 1.2), (sz('O05', 'Bedel'), 2360, 640, 1.08), (sz('O05', 'değeri'), 2100, 640, 1.12), (sz('O05', 'açanların'), 2420, 800, 1.12), (s('O05'), 2700, 900, 1.25), (s('O05', .9), 2830, 900, 1.3)])
# ---- P: masa
PX, PY = 960, 500
_adam = siluet(sirt()[1]); _PA = uygula(tasi(PX, PY-150)@olc(1.12), _adam)
def masa_yuzu():
    """bütün film: siyah mermere kakılmış masa yüzü, ortasında bir adamlık boşluk"""
    from s_kl import teleskop; K = [('cosimo', 'yesil'), ('lorenzo', 'lapis'), ('katil', 'porfir'), ('fatih', 'turkuaz'), ('cem', 'mercan'), ('mik', 'boz'), ('papa', 'kizil'), ('galileo', 'gece'), ('annamaria', 'malakit'), ('duk', 'siena'), ('bellini', 'mercan'), ('halk', 'lapis')]; O = [Parca(kutu(-600, -500, 3120, 2080), 'agac', 8970, .02, 1.6, -.45, dikis=0), Parca(kutu(-110, -90, 2140, 1240), 'altin', 8971, ton=-.25, dikis=1.2), Parca(kutu(-84, -64, 2088, 1188), 'kara', 8972, .1, 1.4, -.05, dikis=1.)]
    for i in range(-2, 26): O += [Parca(A((i*84-40, -64), (i*84+2, -22), (i*84+44, -64)), ['kizil', 'fildis', 'malakit'][i % 3], 8980+i, dikis=.8), Parca(A((i*84-40, 1124), (i*84+2, 1082), (i*84+44, 1124)), ['kizil', 'fildis', 'malakit'][(i+1) % 3], 9010+i, dikis=.8)] if -64 <= i*84 <= 1980 else []
    n = len(K); PT = [(PX+800*np.sign(math.cos(q))*abs(math.cos(q))**.85, 520+400*math.sin(q)) for q in np.linspace(math.pi/2+.62, math.pi*2.5-.62, n)]
    for i in range(n-1): p, q = A(*PT[i]), A(*PT[(i+1) % n]); m = (p+q)/2; c = m+(m-A(PX, 530))*.16; O += [Parca(serit(egri([p, c, q], False, 10), 7, 0), 'altin', 9040+i, ton=.05, dikis=.7)]
    O += etiket(duomo(520, 660, .50, 9100), 'M|duomo|son')+etiket(T(cami(0, 0, .62, 9140), tasi(1400, 660)), 'M|cami|son')+[Parca(serit([(330, 666), (520, 674), (710, 666)], (2, 7, 2), 6), 'altin', 9170, dikis=.6), Parca(serit([(1210, 666), (1400, 674), (1590, 666)], (2, 7, 2), 6), 'altin', 9171, dikis=.6)]
    for i, (kim, z) in enumerate(K): O += pul(A(*PT[i]), bas_(kim), 94, z, 9060+i*4)
    return O
_mz = None
def s_masa_son(t):
    global _mz; _mz = _mz or masa_yuzu(); O = list(_mz); O += [Parca(serit(np.vstack([_PA, _PA[:1]]), 9, 1), 'altin', 9200, ton=-.05, dikis=1., ad='iz'), Parca(_PA, 'karanlik', 9201, .1, 1.2, -.55, dikis=1.)]
    # parlak taşta yansıma
    g = (t*.11) % 1.6-.3; O += kirp([Parca(A((PX-440+1400*g-w_, -100), (PX-440+1400*g+w_, -100), (PX-800+1400*g+w_*1.3, 1200), (PX-800+1400*g-w_*1.3, 1200)), 'fildis', 9202, dikis=0, a=.016, parla=0) for w_ in (40, 80, 120, 160, 200, 240)], _PA)
    yn = ara(t, b('P03', -.6), sz('P03', 'senin')); kay = 90*(1-ara(t, b('P03'), sz('P03', 'adın')+.2))
    if yn > 0: O += kirp([p.kop(a=p.a*.42*yn, dikis=0, parla=0) for p in T([Parca(_adam, 'gri', 9203, ton=-.25, dikis=0)], tasi(PX+kay, PY-150+40+3*math.sin(t*1.6))@olc(1.02))]+[p.kop(a=.05*yn, parla=0, dikis=0) for k_ in (1., .86, .72, .58, .44) for p in T([Parca(daire(0, -6, 44, 64, 40), 'fildis', 9204, ton=-.3, dikis=0)], tasi(PX+kay, PY-108+3*math.sin(t*1.6))@olc(1.02*k_))], _PA)
    vur = tikla(t, [sz('P01', 'çalacak')+x for x in (-.1, .22, .54)]); ze = sz('P02', 'Önce')-.3; v = ss((t-ze)/1.1); O = O if vur < .02 else [p.t(tasi(2.4*vur, 0)) for p in O]
    if v > 0: O += T(zarf(), tasi(-420+960*v, 830)@don(-.22+.10*v)@olc(.62)); pa = sz('P02', 'kendi')-.35; w = kon(t, pa, .6); O += dus([Parca(daire(1390, 830, 104, n=60), 'altin', 9210, ton=-.12, yon=(.8, .5, .3), dikis=1.1), Parca(daire(1390, 830, 84, n=56), 'altin', 9211, .3, .8, .04, (-2.3, .35, .2), dikis=.8)], w, -300)
    return O
ekle(b('P01', -1.1), s_masa_son, 2.2, kam=[(b('P01', -.4), 1500, 700, 1.9), (b('P01', 1.6), 960, 530, .92), (sz('P01', 'telefon'), 960, 530, .94), (sz('P01', 'Adının'), 960, 540, 1.05), (b('P02'), 960, 560, 1.1), (sz('P02', 'düşün'), 960, 600, 1.2), (b('P03'), 960, 500, 1.3), (s('P03', .4), 960, 440, 1.75)], sinir=(-240, -200, 2160, 1260))
ZP = dict(vur=[sz('P04', 'vermez')+x for x in (1.75, 2.12, 2.49)], adam=1e9, gel=1e9, kagit=1e9, yuz=-1)
def s_kapi_son(t):
    O = oda(t, ZP); a = sz('P04', 'kapıyı'); u = ara(t, a-.2, a+1.); so = ZP['vur'][2]+1.3
    if u > 0: O += [Parca(kutu(KX-92+dx, KY-10, 74, 14), 'kara', 9300+i, ton=-.4, dikis=0, a=u, parla=0) for i, dx in enumerate((-10, 92))]+[isik_(A((KX-100+dx, KY+5), (KX-10+dx, KY+5), (KX+10+dx*1.9, KY+240), (KX-190+dx*1.6, KY+240)), .55*u, 'kara', -.5) for dx in (-10, 92)]
    k = ara(t, so, so+.25); return O+([Parca(kutu(-60, -60, 2040, 1240), 'kara', 9310, ton=-.5, dikis=0, a=k, parla=0)] if k > 0 else [])
ekle(b('P04', -.8), s_kapi_son, 1.5, kam=[(b('P04'), 640, 660, 1.5), (s('P04'), 640, 690, 1.9), (SON, 640, 700, 2.05)])

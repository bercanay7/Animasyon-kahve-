"""Laokoon yakın planda, sağa koşarken ve halkaya takılmışken (şapkasız, iki kolu ayrı oynar; s_H_baba_yap.py parçaları). Yerel birim: 162v portre levhası, yüz SOLA bakar; ekrana aynalı çizilir."""
from motor import *
import importlib.util, portre, s_H_yilan as V, s_H_kol as KL
_s = importlib.util.spec_from_file_location('s_H_portre_kopya', portre.__file__); PK = importlib.util.module_from_spec(_s); _s.loader.exec_module(PK)      # portre'nin özel kopyası: yalnız burada şapkasız baş kullanır
_pa = PK.parca; PK.parca = lambda ad: _pa({'p_laokoon_bas': 'sH_lao_bas', 'p_laokoon_govde': 'sH_lao_govde'}.get(ad, ad))
ELI = [None]; EKR = (960., 540., 1.); O_ = (3014., 2180.)             # yüzün ortası
#   halkanın yolu (yerel): önce bel, sonra göğüs; derin + önde, - arkada
YOL = [(2560, 2620, 1), (2700, 2560, 1), (2820, 2500, 1), (2920, 2490, 1), (3040, 2512, 1), (3170, 2520, 1), (3290, 2496, 1), (3366, 2440, .2), (3352, 2380, -1), (3250, 2352, -1), (3100, 2336, -1), (2960, 2322, -1), (2872, 2326, -.3), (2846, 2352, .6), (2890, 2376, 1), (2960, 2384, 1), (3044, 2402, 1), (3144, 2420, 1), (3250, 2430, 1), (3350, 2412, .4), (3390, 2350, -.6), (3372, 2280, -1), (3390, 2210, -.4), (3440, 2160, .5), (3500, 2150, 1)]
YP, YD = np.array([q[:2] for q in YOL], np.float64), np.array([q[2] for q in YOL], np.float64); YB = V.yol_boyu(YP)
def ciz(K, t, x, y, s, fi=0., bas=0., agiz=1., kas=1., bakis=(.75, .25), kirp=0., tut=0., cek=0., sal=0., halka=None, sik=0., ayna=True, acik=False):
    """x,y: yüzün ekran yeri; s: px/birim; fi: gövdenin eğilmesi (+ sağa, öne); tut 0 koşuyor .. 1 iki eli halkada; cek: çekiş; halka: 0..1 yılanın sardığı yol (None: yok)"""
    c, n = math.cos(fi), math.sin(fi); yer = lambda px, py: (x+(-(px-O_[0])*c-(py-O_[1])*n)*s, y+(-(px-O_[0])*n+(py-O_[1])*c)*s); don = lambda a, P, M: ((P[0]-M[0])*math.cos(a)-(P[1]-M[1])*math.sin(a)+M[0], (P[0]-M[0])*math.sin(a)+(P[1]-M[1])*math.cos(a)+M[1]); kw = dict(kam=EKR, sc=s, ayna=True)
    if halka is not None:                              # yılan: başı önden gider, gövdesi yolu doldurur
        h = 380+(YB-380)*halka; P, dd = V.yol_uzerinde(YP, h, min(h-4, 2300.), YD); dar = 1-.05*sik; P = np.stack([(P[:, 0]-3090)*dar+3090, P[:, 1]+3*np.sin(P[:, 0]*.012+t*5)], 1); Q = np.array([yer(*p) for p in P]); yk = dict(derin=dd, renk='yesil', ibik=0., agiz=.55, dil=.7, golge=.5, su_=False, kuyruk=.99); en = 33.*s; V.yilan(K, Q, EKR, t, en, hangi='arka', ton=(.62, .62, .66), **yk)
    def kol_():                                        # uzak kol tek parça: omuz, dirsek, bilek; koşarken yukarı uzanır, sonra dirsekten bükülüp halkaya kapanır
        a1 = math.radians(197-4*sal)*(1-tut)+math.radians(118-5*cek)*tut; b1 = math.radians(238+7*sal)*(1-tut)+math.radians(12+4*cek)*tut; ic_ = 36*(1-tut); So = (2950.+ic_, 2278.-9*tut); D_ = (So[0]+(104+ic_)*math.cos(a1), So[1]+(104+ic_)*math.sin(a1)); Bi = (D_[0]+100*math.cos(b1), D_[1]+100*math.sin(b1)); A_, B_, C_ = yer(*So), yer(*D_), yer(*Bi); yo = KL.yen(K, A_, B_, C_, ((44-5*tut)*s, 41*s, 27*s), 'turuncu', t, golge=.35, kapak=False)      # ön kol dışarıdan aşağı iner, yüzün önünden geçmez
        if acik: KL.el_koy(K, 'uzan', *C_, yo, 112*s)
        else: KL.el_koy(K, 'yumruk', *C_, yo, (82+16*tut)*s, ayna=math.cos(yo) > 0)
        return C_, yo
    koy(K, 'sH_lao_etek', *yer(3180, 2580), rot=fi, golge=.3, **kw); ELI[:] = [None]
    if tut < .5: ELI[0] = kol_()
    koy(K, 'sH_lao_govde2', *yer(3040, 2262), rot=fi, golge=.35, **kw)
    a2 = .16*sal*(1-tut)+(.98+.10*cek)*tut; hz = lambda: (koy(K, 'sH_lao_onkol', *yer(3280, 2300), rot=fi-a2, golge=.4, **kw), koy(K, 'sH_lao_puf', *yer(3245, 2268), rot=fi-.10*a2, golge=.3, gx=3, gy=7, gb=6, **kw), koy(K, 'sH_lao_omuz', *yer(3240, 2240), rot=fi-.05*a2, golge=.45, gx=3, gy=8, gb=7, **kw))      # yakın kol: koşarken sallanır, sonra göğse gelir
    if tut < .5: hz()
    PK._koy(K, 'p_laokoon_bas', PK.yuz_laokoon(bakis, kirp, agiz, kas), *yer(3040-1*bas, 2262-1*bas), EKR, s, fi+.14*bas, dict(ayna=True, golge=.35))
    if halka is not None: V.yilan(K, Q, EKR, t, en, hangi='on', **yk)
    if tut >= .5: ELI[0] = kol_()
    koy(K, 'sH_lao_omuz2', *yer(2930, 2250), rot=fi, golge=.45, gx=3, gy=8, gb=7, **kw)
    if tut >= .5: hz()
    return yer

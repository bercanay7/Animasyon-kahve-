"""G: İki yol. Aralık 1479."""
from canli import *; from figur import _p; from esya import _kanat
from s_ab import golge, _S, KX, KY, oda_duvar
from s_c import _salon, pencereler, nokta, tuy_kalem, _yol
from s_ef import gok_yildiz, yarif, spot
_h3 = Har(18.6, 41.9, 74); FL, IS_, NA = _h3.B(11.25, 43.78), _h3.B(28.97, 41.01), _h3.B(14.25, 40.85)
YK = [IS_, _h3.B(24.5, 38.9), _h3.B(20.0, 38.2), _h3.B(17.8, 41.4), _h3.B(14.0, 43.7), FL]; YL = [FL, _h3.B(12.0, 42.6), _h3.B(13.0, 41.6), NA]
def pul(P, icerik, r=64, zemin='gece', s=0): D_ = daire(P[0], P[1], r, n=44); return etiket([Parca(daire(P[0], P[1], r*1.14, n=44), 'altin', 4100+s, ton=-.1, dikis=1.), Parca(D_, zemin, 4101+s, ton=-.05, dikis=.8)]+kirp(T(icerik, tasi(P[0], P[1]+r*.12)@olc(r/84)), D_), f'M|pul|{s}')          # baş madalyondan kopmasın: para gibi döner
def s_iki_yol(t):
    a = b('G01'); u = ss((t-sz('G01', 'Katil')+.2)/3.6)*.86; v = ss((t-sz('G01', 'Lorenzo')-.1)/2.6)*.72; O = list(_h3.parca())+nokta(IS_, 1)+nokta(NA, 2)+spot(FL, 24); O += yol_tas(YK, 'kara', u, 11, ton=-.1)+yol_tas(YL, 'kizil', v, 11)
    P, _ = yolda(YK, u); Q, _ = yolda(YL, v); g = ara(t, sz('G01', 'Katil')-.4, sz('G01', 'Katil')+.2); h = ara(t, sz('G01', 'Lorenzo')-.4, sz('G01', 'Lorenzo')+.2)
    if h > 0: O += dus(pul(Q+A(-96, 40), bas_('lorenzo', **yuz_k(t, 'lorenzo')), 62, 'mercan', 0), h, -50)
    if g > 0: O += dus(pul(P+A(34, -84), golge(bas_('katil'), .9), 62, 'gece', 10), g, -50)
    return O
ekle(b('G01', -.9), s_iki_yol, 1.8, 'dal', pen=daire(1551, 520, 72, 118), kam=[(b('G01'), 1000, 540, 1.0), (sz('G01', 'getiriliyor'), 960, 520, 1.12), (sz('G01', 'Aynı')+.6, 560, 440, 1.5), (s('G01', .3), 560, 500, 1.6)])
yerde(sz('G01', "Floransa'ya")-.2, sz('G01', 'çıkıyor')+.4, 'Floransa', FL, -56)
# --- han masası
_han = duvar(-60, -60, 1980, 800, 'agac', 420, 120, 191, -.5)
def s_han(t):
    a = sz('G02', 'yoldan')-.2; O = list(_han)+[Parca(kutu(170, 90, 420, 480), 'agac', 40, ton=-.2, dikis=1.2), Parca(kutu(200, 120, 360, 420), 'gece', 41, ton=.05, dikis=.9)]+kirp(ufuk([('gece', .1), ('gri', -.2), ('fildis', -.1)], 300, 560, 192), kutu(200, 120, 360, 420))+kirp(T(kar(t, 60, 2, 1.), tasi(100, 60)@olc(.4)), kutu(200, 120, 360, 420))+[Parca(kutu(374, 120, 12, 420), 'agac', 42, dikis=.6)]
    O += [Parca(kutu(-60, 770, 2040, 420), 'agac', 44, .1, 1.3, -.10, (1.57, .4, .1), dikis=1.1)]+mum(520, 770, 170, t, 1); ben = sz('G02', 'benim')-.15; kn = sz('G02', 'Kendimi')-.1; bz = s('G02', -.2); PR_ = lambda x0, x1: min(1, max(0, (t-x0)/(x1-x0))); lines = [(ln, PR_(a+(ben-.3-a)*ln/2, a+(ben-.3-a)*(ln+1)/2)) for ln in (0, 1)]+[(4, PR_(kn, bz))]; bv = PR_(ben, ben+.9); aktif, q_ = (0, lines[0][1]) if lines[0][1] < 1 else (1, lines[1][1]) if t < ben-.05 else (2.6, bv) if t < kn else (4, lines[2][1])
    O += T(kagit(560, 400, 0, 8), tasi(930, 940)@don(-.03)@olc(1, .66))+[p for ln, q in lines if q > 0 for p in T(yazi_satiri(-210, -110+ln*50, 420*q, 11, 4200+ln), tasi(930, 930)@don(-.03)@olc(1, .74))]+[p for p in T(harfler('BENİM', 0, 46, 104, 'kizil', 'Cinzel_900Black.ttf', y0=5560), tasi(930, 930)@don(-.03)@olc(1, .74)) if bv > (int(p.ad[4:]) if p.ad and p.ad[4:].isdigit() else 4)/5.]
    hx = 930-210+420*min(1, q_) if t > a else 1180; hy = 930+(-110+aktif*50)*.74+4*math.sin(t*12)*(t > a) if t > a else 930; L_ = yari('lorenzo', t, 1470, 330, 2.1, egik=.10, agiz=.25*(konusur(t, 'G02') if t > sz('G02', 'Düşmanın')-.1 else 0), kas=.5, bak=-.7)
    return O+kolla(L_, uzan((1338, 624), (hx+20, hy), 'mercan', (150, 140, 96), 120, elo=2.4, tut=.85, manset='kara'))+T(tuy_kalem(1.1), tasi(hx, hy+4))
ekle(b('G02', -.7), s_han, 1.7, kam=[(b('G02'), 760, 520, 1.12), (sz('G02', 'yola'), 900, 560, 1.05), (sz('G02', 'yazdı'), 1000, 640, 1.25), (sz('G02', 'benim')+.3, 1010, 670, 1.28), (sz('G02', 'bırakıyorum'), 1040, 660, 1.26), (s('G02', .4), 1060, 620, 1.3)])
# --- kıyıdaki kale
def _kale():
    O = ufuk([('gece', .1), ('porfir', .05), ('mercan', -.15), ('siena', -.1)], -20, 720, 201)+gok_yildiz(0, 18, 9); D = lambda x, y, w, h, s: [Parca(kutu(x-w/2, y-h, w, h), 'gri', s, .1, .9, -.10, (.05, .5, .15), dikis=1.), Parca(kutu(x-w/2-14, y-h-44, w+28, 50), 'gri', s+1, ton=-.02, dikis=1.)]+[Parca(kutu(x-w/2-12+i*(w+24-24)/5, y-h-76, 26, 34), 'gri', s+2+i, ton=-.05, dikis=.8) for i in range(6)]+[Parca(kemer(x, y-h*.62, 26, 60), 'altin', s+9, dikis=.7)]
    O += [_p([(-60, 1010), (-60, 640), (420, 668), (960, 640), (1500, 672), (1980, 636), (1980, 1010)], 'yesil', 4299, -.34, (1.57, .4, .1), n=7, sert=(0, 1, 5, 6), dikis=1.)]
    O += [_p([(300, 1010), (420, 860), (700, 830), (1300, 830), (1580, 870), (1720, 1010)], 'boz', 4300, -.3, (1.57, .3, .1), n=7, dikis=1.)]+[Parca(kutu(520, 470, 900, 400), 'gri', 4301, .1, 1.2, -.28, dikis=1.)]+D(520, 880, 190, 560, 4310)+D(1420, 880, 190, 560, 4330)+D(970, 860, 230, 640, 4350)
    return O
_kl = _kale(); ZX, ZY = 1210, 800
def s_kale(t):
    zi = sz('G03', 'zindanından')-.2; cx = sz('G03', 'çıkmamıştı')-.1; g = 1-ara(t, cx, cx+.5); O = list(_kl)+kapi(760, 868, 170, 270, 0, 0, 1., s=5800, kton=-.15); kr = ara(t, sz('G03', 'kralının')-.5, sz('G03', 'kralının')+.2)*(1-ara(t, sz('G03', 'konuğu')-.3, sz('G03', 'konuğu')+.3))
    O += [Parca(kemer(970, 480, 130, 190, .4), 'altin', 60, ton=-.05, dikis=.9)]+kirp(gorun(T(golge(yari('kral', t, 0, 0, 1.), .85), tasi(980, 390)@olc(.52)), kr), kemer(970, 480, 130, 190, .4))
    O += [Parca(kutu(ZX-62, ZY-86, 124, 92), 'boz', 61, ton=-.2, dikis=1.), Parca(kutu(ZX-50, ZY-76, 100, 74), 'kara', 62, ton=-.4, dikis=.8)]+([Parca(kutu(ZX-50, ZY-76, 100, 74), 'altin', 63, ton=.0, dikis=0, a=.75*g*(.85+.15*math.sin(t*11)))] if g > 0 else [])+kafes(ZX, ZY-2, 100, 74, 5, s=70); O += dalga(t, 960, 1140, 4); x = 60+(t-b('G03'))*34
    return O+T(gemi(.42), tasi(x, 1000+3*math.sin(t*2))@olc(-1, 1))
ekle(b('G03', -.7), s_kale, 1.6, kam=[(b('G03'), 900, 640, 1.08), (sz('G03', 'kralının'), 970, 460, 1.7), (sz('G03', 'önceki'), 1060, 600, 1.9), (sz('G03', 'sağ'), ZX, ZY-40, 3.4), (s('G03', .5), ZX, ZY-40, 3.8)])
kose(sz('G03', 'Napoli')-.25, sz('G03', 'sarayıydı')+.5, 'NAPOLİ')
# --- kendi çalar
_dk = duvar(-60, -60, 1980, 860, 'paesina', 250, 118, 211, -.45)+doseme(860, 1140, 960, 600, 'gri', 'boz', 3, 16, 330, 212, -.42)
def s_calar(t):
    v0 = [sz('G04', 'O')-.35+i*.36 for i in range(3)]; hz = max([math.exp(-((t-x)/.07)**2) for x in v0]+[0]); ac = ara(t, sz('G04', 'götürdü')-.2, sz('G04', 'götürdü')+1.1); u = ss((t-b('G04')+.5)/1.6); x = 1700-480*u; k = .98
    O = list(_dk)+T(kapi(720, 860, 400, 660, ac, ac, 1., s=5900, kton=-.1), tasi(2*hz, 0))+kapi_isigi(720, 860, 400, .12+.85*ac, 260, 1.); q = tam('lorenzo', t, 1. if .02 < u < .97 else 0., kollar=[((-96, 176), (-190-34*hz, 116), .9), ((-60, 240), (-96, 330), .2)] if u > .9 else None, bk=yuz_k(t, 'lorenzo', kas=.2)); return O+tasin(q, x, 1060-738*k, k)+(kar(t, 50, 7, .8))
ekle(b('G04', -.75), s_calar, 1.5, 'dal', pen=kutu(ZX-46, ZY-72, 92, 66), kam=[(b('G04'), 1100, 560, 1.02), (sz('G04', 'O'), 960, 540, 1.25), (s('G04', .5), 860, 560, 1.4)])
# --- katil girer; renklenir
def mesale(x, y, t, s=0, k=1.): f = 1+.10*math.sin(t*13+s*3)+.06*math.sin(t*21+s); return T([Parca(kutu(-9, 0, 18, 150), 'agac', 4400+s, 1.5, dikis=.8), Parca(kutu(-20, -16, 40, 24), 'gri', 4401+s, ton=-.2, dikis=.8), _p([(-22, -14), (-30, -50*f), (-8, -84*f), (2, -124*f), (16, -80*f), (30, -44*f), (20, -14)], 'mercan', 4402+s, .1, (1.3, .5, .3), n=6, dikis=.5), _p([(-11, -16), (-14, -42*f), (2, -80*f), (14, -40*f), (10, -16)], 'altin', 4403+s, .3, (1.3, .5, .3), n=6, dikis=0)], tasi(x, y)@olc(k))
def kaftanli(t, yuru, u, **k):
    """gölge 0 -> renkli 1: mavi kaftan, tilki kürkü, taba başlık"""
    r = [_p([(-14, 78), (-30, 96), (-40, 200), (-40, 330), (-52, 540), (-64, 700), (-22, 702), (-8, 520), (0, 320), (2, 180), (8, 92)], 'siena', 96, -.05, (.3, .6, .4), n=7, sert=(5, 6), dikis=.8)]+[Parca(serit([(-44+j*3-i*3.2, 120+i*46), (-26-i*2.5, 134+i*46), (-8-i*2, 124+i*46)], (1, 5, 1), 5), 'tugla', 97+i, ton=.1, dikis=0) for i in range(13) for j in (0,)]
    L = tam('katil', t, yuru, 'lapis', .06, ek=r, kemer_r='kara', **k); L += T([_p([(-42, -34), (-44, -54), (-20, -78), (16, -80), (46, -60), (50, -34), (22, -40), (-16, -36)], 'siena', 98, -.15, (1.2, .4, .3), dikis=.8)], np.eye(3)) if 1 else []
    return [p.kop(tas='karanlik' if u < e else p.tas, ton=p.ton if u >= e else -.5+.25*max(-.4, min(.4, p.ton))) for e, p in zip(np.linspace(.05, .95, len(L)), L)]
_sur = ufuk([('gece', .05), ('gece', -.05), ('porfir', -.1)], -20, 700, 221)+duvar(-60, 330, 1980, 900, 'paesina', 230, 108, 222, -.42)+[Parca(kutu(-60+i*150, 268, 96, 70), 'paesina', 223+i, ton=-.32, dikis=.9) for i in range(14)]+[Parca(kutu(-60, 890, 2040, 300), 'fildis', 240, .1, 1.3, -.32, (1.57, .3, .1), dikis=1.)]
def s_girer(t):
    a = b('G05'); u = ss((t-a-.2)/4.2); x = 1880-800*u; yr = 1. if .01 < u < .985 else 0.; X = 640; O = list(_sur)+kapi(X, 900, 420, 640, 1, 1, .55, ufuk([('gece', .1), ('porfir', .0), ('mercan', -.3)], 200, 900, 241)+[p for i in range(5) for p in ev(440+i*90, 900, 80, 150+(i*37) % 90, 4500+i*20, ['siena', 'tugla'][i % 2], ton=-.4, isik=True)], s=6000, kton=-.05)
    r_ = ara(t, sz('G05', 'Üstünde')-.2, sz('G05', 'kıyafet')+.3); k = .84; y = 1050-738*k
    for i, X_ in enumerate((x+230, )): O += tasin(tam('asker', t+i, yr, kollar=[((-80, 210), (-150, 180), .95), ((-70, 230), (-110, 320), .4)]), X_, y, k)+mesale(X_-152*k, y+92, t, 1, .9)
    O += tasin(kaftanli(t, yr, r_, kollar=[((-50, 250), (-96, 262), .8), ((-44, 256), (-90, 270), .8)], egik=.12, bk=yuz_k(t, 'katil', bak=-.7, kas=.4)), x, y, k)+tasin(tam('asker', t+.5, yr, kollar=[((-80, 210), (-150, 180), .95), ((-70, 230), (-110, 320), .4)]), x-250, y+16, k)+mesale(x-250-152*k, y+108, t, 2, .9)
    return O+kar(t, 90, 8, 1.)
ekle(b('G05', -.75), s_girer, 1.6, kam=[(b('G05'), 1180, 620, 1.12), (sz('G05', 'girdi'), 980, 620, 1.12), (sz('G05', 'Üstünde')+.2, 1040, 600, 1.4), (s('G05', .5), 1060, 600, 1.55)])
# --- tek pencere yanar, söner; sabah
_cep = duvar(-60, -60, 1980, 840, 'paesina', 220, 104, 231, -.50)
def cephe(sb=1., atla=()): return [p for i in range(5) if i not in atla for x in [220+i*370] for p in [Parca(kemer(x, 520, 190, 390, .4), 'fildis', 4600+i, ton=-.45+.2*sb, dikis=1.), Parca(kemer(x, 510, 146, 340, .4), 'kara', 4605+i, ton=-.4, dikis=.8), Parca(kutu(x-4, 180, 8, 330), 'fildis', 4615+i, ton=-.5, dikis=.4)]]
def s_pencere(t):
    v = ara(t, b('G06', .1), b('G06', .5)); so = sz('G06', 'astılar'); g = v*(1-ara(t, so-.05, so+.25)); sb = ara(t, so+.7, s('G06', .5)); O = [p.kop(ton=p.ton-.16+.20*sb) for p in _cep]
    for i in range(5): x = 220+i*370; O += [Parca(kemer(x, 520, 190, 390, .4), 'fildis', 4600+i, ton=-.45+.2*sb, dikis=1.), Parca(kemer(x, 510, 146, 340, .4), 'kara', 4605+i, ton=-.4, dikis=.8)]+([Parca(kemer(x, 510, 146, 340, .4), 'altin', 4610+i, ton=.25, dikis=0, a=g*(.9+.1*math.sin(t*13)))] if i == 2 and g > .01 else [])+[Parca(kutu(x-4, 180, 8, 330), 'fildis', 4615+i, ton=-.5, dikis=.4)]
    O += [Parca(kutu(-60, 836, 2040, 330), 'fildis', 4620, .1, 1.3, -.45+.35*sb, (1.57, .3, .1), dikis=1.)]
    if g > .01: O += [isik_(A((900, 842), (1020, 842), (1100, 1140), (820, 1140)), .42*g, 'altin', .4)]
    if sb > 0: O += [isik_(A((-60, 836), (1980, 836), (1980, 1140), (-60, 1140)), .10*sb, 'kalsedon', .3)]
    return O+(kar(t, 60, 9, 1.-.8*sb))
ekle(b('G06', -.75), s_pencere, 1.6, kam=[(b('G06'), 960, 430, 1.1), (sz('G06', 'penceresinden'), 960, 400, 1.45), (sz('G06', 'astılar')+.6, 960, 420, 1.45), (s('G06', .7), 860, 560, 1.12)])
# --- ressam: arkadan omuz, elde defter; yalnız giysi kalır
def defterik(w, h, s=0): return [Parca(kutu(-w/2-16, -h/2-14, w+32, h+28), 'agac', 4700+s, ton=-.2, dikis=1.1), Parca(kutu(-w/2, -h/2, w, h), 'fildis', 4701+s, .1, .8, .04, (.4, .2, .1), dikis=.9), Parca(serit([(-w*.02, -h/2), (0, 0), (-w*.01, h/2)], (3, 5, 3), 5), 'agac', 4702+s, ton=-.3, dikis=0, a=.5)]
def giysi(i, s=0):
    """0 başlık, 1 yelek, 2 kaftan, 3 kürk; ortası (0,0), yüksekliği ~260"""
    if i == 0: return [_p([(-104, 40), (-110, -14), (-60, -86), (24, -96), (100, -46), (116, 34), (60, 20), (-30, 28)], 'siena', 4710, -.12, (1.2, .45, .2), n=8, dikis=1.), Parca(serit([(-106, 40), (0, 24), (116, 36)], (12, 20, 12), 8), 'siena', 4711, ton=-.32, dikis=.8)]
    if i == 1: return [_p([(-70, -130), (-26, -118), (0, -70), (26, -118), (70, -130), (92, -60), (84, 130), (0, 140), (-84, 130), (-92, -60)], 'kara', 4712, .16, (.6, .6, .4), n=7, sert=(0, 2, 4, 6, 8), dikis=1.), Parca(serit([(0, -70), (2, 138)], 3, 3), 'gri', 4713, dikis=0)]+[Parca(daire(-12, -40+j*34, 6), 'gri', 4714+j, dikis=.5) for j in range(5)]+[Parca(serit([(50, -100), (62, 0), (56, 118)], (2, 6, 2), 6), 'gri', 4720, ton=.1, dikis=0, a=.5)]
    if i == 2: return [_p([(-44, -196), (0, -172), (44, -196), (96, -168), (176, 40), (186, 84), (128, 96), (88, -40), (104, 90), (146, 206), (0, 216), (-146, 206), (-104, 90), (-88, -40), (-128, 96), (-186, 84), (-176, 40), (-96, -168)], 'lapis', 4721, .12, (.2, .35, .15), n=6, sert=(0, 2, 5, 6, 9, 11, 14, 15), dikis=1.), Parca(serit([(0, -172), (0, 214)], 5, 3), 'altin', 4722, dikis=.4)]+[Parca(serit([(q*36, -110), (q*52, 40), (q*90, 204)], (2, 8, 4), 7), 'lapis', 4723+q, ton=-.4, dikis=0, a=.7) for q in (-1, 1)]+[Parca(serit([(q*124, 88), (q*184, 76)], 15, 3), 'altin', 4726+q, ton=-.1, dikis=.6) for q in (-1, 1)]
    r = R(3); C = egri([(-104, -128), (-92, -20), (-52, 74), (0, 104), (52, 74), (92, -20), (104, -128)], False, 10); m = len(C); O = [Parca(serit(C, 74, 14), 'tugla', 4730, -.02, .7, .10, (.3, .6, .4), dikis=1.)]
    for j in range(64): q = int(r.random()*(m-1)); d = C[min(m-1, q+1)]-C[max(0, q-1)]; d = d/(np.hypot(*d)+1e-6); nr = A(-d[1], d[0]); p0 = C[q]+nr*(r.random()-.5)*54; O.append(Parca(serit([p0, p0+d*12+nr*5, p0+d*30+nr*(r.random()-.5)*16], (2, 7, 1), 5), ['siena', 'agac', 'tugla', 'fildis'][int(r.random()*3.4)], 4731+j, ton=-.05, dikis=0, a=.85))
    return O+[_p([(q*104-26, -124), (q*104+26, -124), (q*108+20, -160), (q*108, -186), (q*104-18, -160)], 'fildis', 4798+q, .05, (.3, .5, .3), n=6, dikis=.8) for q in (-1, 1)]
GN = ['taba', 'siyah', 'mavi', 'tilki']; GY = [(1180, 330), (1560, 340), (1180, 740), (1560, 730)]; GAD = ['taba rengi', 'siyah saten', 'mavi', 'tilki kürkü']
def s_ressam(t):
    a = b('G07'); O = [p.kop(ton=p.ton+.06) for p in _cep]+cephe()+[Parca(kutu(-60, 836, 2040, 330), 'fildis', 4620, .1, 1.3, -.10, (1.57, .3, .1), dikis=1.)]
    d = ara(t, sz('G07', 'durdu')-.2, sz('G07', 'çizdi')); DX, DY = 1370, 620+640*(1-d); L = defterik(960, 900)+[p for i in range(3) for p in yazi_satiri(-430, -400+i*26, (260 if i < 2 else 150)*min(1, max(0, (t-sz('G07', 'çizdi'))*.8-i*.5)), 8, 4740+i)]
    r_ = sz('G07', 'Renkleri'); O += T(sirt('yesil', -.12, 'agac')[1], tasi(420-1000*ss(d), 420)@olc(1.75)); O += T(L, tasi(DX, DY)) if d > 0 else []
    for i, w in enumerate(GN):
        c = sz('G07', w)-.25; v = kon(t, c, .6); X, Y = GY[i]
        if v > 0: O += dus(T(giysi(i), tasi(X, Y+DY-620)@olc(.92 if i != 2 else .78)), v, -110)
        O += [p for p in yazi_satiri(X-110, Y+178, 220*min(1, max(0, (t-c)/1.0)), 10, 4760+i*9)] if t > c else []
    # yazan sol el: sayfanın yanından girer
    k_ = [i for i, w in enumerate(GN) if t > sz('G07', w)-.7]; i = k_[-1] if k_ else 0; tx, ty = (GY[i][0]-110+220*min(1, max(0, (t-sz('G07', GN[i])+.25)/1.0)), GY[i][1]+178) if k_ else (1060+120*math.sin(t*1.7), 330+80*math.sin(t*2.3))
    j = [q for q in range(4) if t > sz('G07', GN[q])-.7]; pr = A(tx, ty) if len(j) < 2 else A(tx, ty)*ara(t, sz('G07', GN[i])-.7, sz('G07', GN[i])-.2)+A(GY[i-1][0]+110, GY[i-1][1]+178)*(1-ara(t, sz('G07', GN[i])-.7, sz('G07', GN[i])-.2))
    H_ = T(kol((-760, 420), (-430, 330), (-96, 60), 'yesil', (170, 160, 104), uz=1500, elo=2.5, tut=.85, manset='fildis', ton=-.12), tasi(pr[0]-20, pr[1]+DY-620))+T(tuy_kalem(.95), tasi(pr[0], pr[1]+DY-616)@olc(-1, 1)); return O+(H_ if d > .3 else [])
ekle(b('G07', -.75), s_ressam, 1.7, kam=[(b('G07'), 620, 540, 1.2), (sz('G07', 'ressam'), 760, 540, 1.1), (sz('G07', 'çizdi')+.3, 1000, 540, 1.0), (sz('G07', 'dua'), 1100, 420, 1.22), (sz('G07', 'yargı'), 1120, 430, 1.25), (sz('G07', 'başlık'), 1160, 520, 1.12), (s('G07', .5), 1240, 550, 1.1)])
def s_leo(t):
    a = b('G08'); O = [Parca(kutu(-60, -60, 2040, 1240), 'fildis', 4800, .1, 1.3, -.02, (.4, .2, .1), dikis=0)]+T(giysi(2), tasi(420, 170)@olc(1.35))+T(giysi(3), tasi(960, 150)@olc(1.3)); r = R(5); y = min(1, max(0, (t-a)/(s('G08', .4)-a))); du = math.exp(-((t-sz('G08', 'Leonardo')+.15)/.25)**2)
    L = [(j, min(1, max(0, .55+y*1.6-j*.5))) for j in range(4)]; O += [p for j, q in L if q > 0 for p in yazi_satiri(1500-900*q, 610+j*74, 900*q, 15, 4810+j)]; j, q = [(j, q) for j, q in L if q > 0][-1]; x = 1500-900*q; Y = 610+j*74+5*math.sin(t*13)*(1-du)
    return O+T(kol((-900, 400), (-520, 330), (-120, 80), 'yesil', (250, 230, 150), uz=1500, elo=3.8, tut=.88, manset='fildis', ton=-.12), tasi(x-30, Y+20))+T(tuy_kalem(1.5), tasi(x, Y+6)@olc(-1, 1))
ekle(b('G08', -.6), s_leo, 1.4, kam=[(b('G08'), 960, 560, 1.12), (s('G08', .6), 900, 600, 1.25)])
isim(sz('G08', 'Leonardo')-.1, s('G08', .5), 'LEONARDO DA VINCI', y=458, renk=(120, 26, 22))
# --- iki pencere
def s_iki_pencere(t):
    a = b('G09'); O = duvar(-60, -60, 1980, 1140, 'siena', 280, 126, 251, -.55); W1, W2 = kemer(500, 960, 720, 840, .5), kemer(1420, 960, 720, 840, .5)
    O += [Parca(kemer(500, 975, 800, 920, .5), 'fildis', 4900, ton=-.2, dikis=1.2), Parca(kemer(1420, 975, 800, 920, .5), 'fildis', 4901, ton=-.2, dikis=1.2)]
    I1 = T([p.kop(ton=p.ton-.08) for p in _cep]+cephe()+[Parca(kutu(-60, 836, 2040, 330), 'fildis', 4620, .1, 1.3, -.25, (1.57, .3, .1), dikis=1.)]+kar(t, 60, 4, .8), tasi(500, 540)@olc(.86)@tasi(-960, -540))
    gv = ss((t-a)/7); I2 = ufuk([('gok', .1), ('kalsedon', .1), ('mercan', -.02), ('siena', .1)], 60, 640, 252)+[Parca(daire(1590, 520-60*gv, 62), 'altin', 4905, ton=.25, dikis=.8), _p([(1000, 660), (1160, 560), (1260, 480), (1330, 520), (1400, 600), (1560, 650), (1800, 662), (1000, 670)], 'porfir', 4906, -.1, (1.57, .4, .1), n=7, dikis=.9)]+dalga(t, 640, 1140, 6)
    O += kirp(I1, W1)+kirp(I2, W2); w = ara(t, sz('G09', 'o'), sz('G09', 'kendisini')+.3); O += kirp(T(sirt('mercan', -.06, 'kara')[1], tasi(1420, 470+3*math.sin(t*1.4)+0*w)@olc(1.25)), W2); return O
ekle(b('G09', -.75), s_iki_pencere, 1.6, kam=[(b('G09'), 1340, 560, 1.35), (sz('G09', 'görmedi'), 1340, 560, 1.4), (sz('G09', 'katili'), 760, 560, 1.15), (sz('G09', 'asılırken')+.2, 960, 560, 1.0), (s('G09', .4), 1240, 560, 1.22)])
def dal_(x, y, k, s): r = R(s); O = [Parca(serit(egri([(0, 0), (120, -30), (250, -16), (420, -70)], False, 6), (16, 5), 8), 'agac', 5000+s, dikis=.8)]; return T(O+[Parca(egri([(c+18*math.cos(q), d+18*math.sin(q)) for q in np.linspace(0, 6.28, 6)[:-1]], n=4), 'fildis' if i % 3 else 'mercan', 5001+s+i, ton=.1, dikis=.6) for i, (c, d) in enumerate([(30+r.random()*400, -70+r.random()*90) for _ in range(20)])], tasi(x, y)@olc(k, abs(k)))
def s_bahar(t):
    from s_ab import _flo; a = b('G10'); O = list(_flo)+[Parca(kutu(-60, 1006, 2040, 26), 'fildis', 5090, .1, 1., -.12, dikis=.9), Parca(kutu(-60, 1032, 2040, 110), 'paesina', 5091, .1, 1., -.30, dikis=1.)]; X = [330, 960, 1590]
    u = ss((t-a+.5)/2.2); O += tasin(atli('lorenzo', t, 1., agiz=.25), 1760-600*u, 1040, .60)
    for i, x in enumerate(X): O += [Parca(kutu(x-150, -60, 300, 40), 'agac', 5100+i, dikis=.9)]+T(can_(1.15, .42*math.sin((t-a)*6+i*1.1), s=i*20), tasi(x, -30))
    return O+dal_(-40, 240, 1.1, 40)+dal_(1960, 210, -1.1, 80)
ekle(b('G10', -.6), s_bahar, 1.3, kam=[(b('G10'), 960, 540, 1.0), (s('G10', 1.4), 960, 520, 1.06)])

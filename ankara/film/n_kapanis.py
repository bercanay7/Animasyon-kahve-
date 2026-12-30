"""Kapanış kartı (filmin kendi dosyasından ayrı çizilir, sonuna eklenir): boyasız bez, tepelerin üstünde güneş yerine son bir düğme; kurye atıyla gelir, mektubu boş yere uçar, içinden bir soru çıkar.
Düğmenin yeri YouTube'un abone öğesine, teyelli boş yer sıradaki filme ayrıldı. Dört deliğin iplikleri dört kardeşin rengi; yan yana durur, çapraz bağlanmaz. Kendi saati: 0 .. SON."""
from ortak import *
from yardim import *
import s_l                                                                                # haberci orada tanımlı
SON = {'t': 17.5}; VO = 3.15                                                              # sesin kart içindeki başlangıcı
W_ = lambda x: VO+x
T_DUG, T_SEN, T_ZK, T_AB, T_SO = W_(.80), W_(1.84), W_(3.12), W_(4.08), W_(4.96)           # düğme, o da sende, Zaman Kuryesi, abone ol, sana bir soru
BX, BY, BR = 1400, 420, 148; BOS_ = (196, 286, 836, 646)                                  # düğme; 16:9 boş yer
RENK = (rgb('c8342e'), rgb('3a62b0'), rgb('d8a21e'), rgb('2f8a4c'))                        # Süleyman, İsa, Musa, Mehmed
T_GIR, T_DUR = T_AB-.1, W_(6.1); T_UC = T_DUR+.05                                          # kurye: giriş, duruş; mektubun uçuşu
def dugme(b, x, y, R, h, t):
    b.parca(daire(x, y, R), rgb('b3242c'), 'atlas', h, 30, 26, ton=('r', x-R*.35, y-R*.4, R*1.5, rgb('e2574e'))); b.parca(daire(x, y, R*.74), rgb('a01f28'), 'atlas', h-10, 14, -12); b.kordon(daire(x, y, R*.76), rgb('d9604f'), 5, h=3, met=.2)
    q = R*.21; D = [(x+sx*q, y+sy*q) for sy in (-1, 1) for sx in (-1, 1)]; [b.parca(daire(px, py, R*.075), rgb('3a0f14'), 'kadife', h-16, 6, -8) for px, py in D]
    for i, c in enumerate(RENK):                                                           # iki çift delik, her çiftte yan yana iki renk
        u = sm(t, T_SEN+.02+.24*i, T_SEN+.24+.24*i); yy = y+(-q if i < 2 else q)+(-6.5 if i % 2 == 0 else 6.5)
        if u > 0: b.ip(egri([(x-q, yy), (x-q+q*u, yy-5*u), (x-q+2*q*u, yy)], False), c, 11, 1., 7, .6)
    a, e = T_SEN-.30, T_SEN+1.02; v = ln(t, a, e+.5)
    if 0 < v < 1:                                                                          # iğne: ipliklerin ucunda gezer, sonra sağ üste çıkar
        i = min(3, max(0, int((t-T_SEN-.02)/.24))); u = sm(t, T_SEN+.02+.24*i, T_SEN+.24+.24*i); yy = y+(-q if i < 2 else q)+(-6.5 if i % 2 == 0 else 6.5); g = 1-sm(t, a, T_SEN+.02); c = sm(t, e-.04, e+.5); igne(b, x-q+2*q*u+420*g+700*c, yy-330*g-620*c, 190, .72+math.pi, 14, (236, 230, 214), h=66, ip_=RENK[i])
def _yer(b):
    cig_bez(b)
    for P, c, c2, sd, h in (([(-60, 842), (420, 770), (980, 838), (1560, 762), (2000, 826)], '9db0a0', '8ba292', 611, 6), ([(-60, 884), (640, 838), (1240, 886), (1980, 836)], 'a9b06a', '95a058', 612, 12)): q = tepe(b, P, rgb(c), h=h, kabH=22); tarla(b, q, P, sd, rgb(c), rgb(c2), 11, 130, .8, .2)
    P = [(-60, 926), (900, 914), (1980, 930)]; q = tepe(b, P, rgb('b9a660'), h=18, kabH=26); tarla(b, q, P, 613, rgb('c2ad66'), rgb('a4954e'), 12, 120, .8, .2)
    [agac(b, x, y, s, tohum=i) for i, (x, y, s) in enumerate(((120, 866, .42), (1700, 852, .46), (1812, 866, .34)))]
def mektup(b, x, y, w, a, h=190):
    b.save(); b.tasi(x, y); b.don(a); b.parca(dik(-w/2, -w*.31, w/2, w*.31, w*.04), rgb('f6efdc'), 'atlas', h, w*.10, w*.07); b.kordon(yol([(-w/2, -w*.30), (0, w*.06), (w/2, -w*.30)]), rgb('b59c6c'), max(2, w*.03), h=2, met=0); b.parca(daire(0, w*.05, w*.085), rgb('b3242c'), 'atlas', h+6, 8, 8); b.restore()
def sahne(t, S):
    b = Bez(S); z = 1.+.022*sm(t, 0, SON['t']); b.save(); b.tasi(960, 540); b.olc(z); b.tasi(-960, -540); bas(b, 'kapyer', _yer, pay=60)
    x0, y0_, x1, y1_ = BOS_; u = sm(t, T_AB+.3, T_SO+.7)
    if u > 0:                                                                              # boş yer: sıradaki film buraya
        K = np.concatenate([np.linspace(p, q, 80, endpoint=False) for p, q in (((x0, y0_), (x1, y0_)), ((x1, y0_), (x1, y1_)), ((x1, y1_), (x0, y1_)), ((x0, y1_), (x0, y0_)))]+[np.array([[x0, y0_]])]); b.dikis(yol(K[:max(2, int(321*u))]), rgb('6d5a3a'), 30, 20, 7, .95)
    # düğme: el getirir, bırakır; iplikler geçer
    g = sm(t, T_DUG-1.60, T_DUG+.15); k = sm(t, T_DUG+.45, T_DUG+1.25); hx = lerp(BX+800, BX+BR*.72, g)+1000*k; hy = lerp(BY+430, BY+BR*.62, g)+480*k; dx, dy = (hx-BR*.72, hy-BR*.62) if t < T_DUG+.45 else (BX, BY); kalk = 1-sm(t, T_DUG+.12, T_DUG+.34)
    dugme(b, dx, dy-16*kalk, BR, 60+60*kalk, t)
    if k < 1: cig_kol(b, [(hx+1150, hy+820), (hx+470, hy+330), (hx+34, hy+34)], 160, 98, h=170, els=2.8, a=3.75, tut=False)
    u = sm(t, T_ZK-.15, T_ZK+1.0); yazi(b, 'Zaman Kuryesi', 960, 186, 124, rgb('8e2f35'), u, 'atlas', 16) if u > 0 else None
    u = sm(t, T_AB-.1, T_AB+.75); yazi(b, 'Abone ol', BX, 722, 120, rgb('8e2f35'), u, 'atlas', 16) if u > 0 else None
    # kurye: soldan dörtnala gelir, durur; mektup boş yere uçar
    v = ln(t, T_GIR, T_DUR); s = .46; X = lerp(-260, 1010, 1-(1-v)**1.7); hiz = (1-v)**.7 if v < 1 else 0.; uc = sm(t, T_UC, T_UC+.62)
    sal = sm(t, T_UC+1.2, T_UC+1.65)*(1-sm(t, T_UC+4.8, T_UC+5.4))                          # sonra el sallar
    if v > 0:
        atli(b, 'haberci', X, 962, s, 1, t*11 if v < 1 else T_DUR*11, .05+.95*hiz, .8*hiz, at_=dict(col=KULA, ortu=rgb('8e2f35'), boyun=.05, bas=.05*math.sin(t*1.6)+.10*sal*max(0, math.sin(t*3.2))), ifade=dict(bak=(.7 if uc < .5 else -.5, -.1 if uc < .5 else -.4), cat=-.2, gul=.8, goz=1.*kirp_goz(t, T_DUR+1.3, T_DUR+3.4, T_DUR+6.3)), bin=dict(dict(pelerin=rgb('8e2f35'), ruz=.2+.8*hiz+.14*math.sin(t*2.1)), **({} if sal < .01 else dict(elde=lambda c, p: el(c, p[0]-2, p[1]+6, -1.66+.52*math.sin(t*7.5), lerp(.5, 1.45, sal), KIM['haberci']['y']['ten'], False, 40), uzak=((20.8, 59.4), (79.2, 92)), kol_=((lerp(26, -40, sal), lerp(66, 2, sal)), (lerp(88, -46+36*math.sin(t*7.5), sal), lerp(92, -90+13*math.sin(t*7.5)**2, sal)))))), t=t)
        A0 = np.array([X+44, 842-6*abs(math.sin(t*11))*hiz]); B0 = np.array([(x0+x1)/2, (y0_+y1_)/2]); P = A0+(B0-A0)*uc; ac = sm(t, T_UC+.62, T_UC+1.0)
        ze = 1-sm(t, T_UC+.70, T_UC+1.12)                                                  # zarf soru büyürken arkasında küçülür
        if ze > .02: mektup(b, P[0], P[1]-150*math.sin(math.pi*uc), lerp(58, 250, uc)*ze, -.12+.5*math.sin(math.pi*uc))
        if ac > 0: b.save(); b.tasi(B0[0], B0[1]); b.olc(ac); b.don(.05*math.sin(t*1.9)); yazi(b, '?', 0, 112, 320, rgb('8e2f35'), 1., 'atlas', 60, font='Fraunces-Black.ttf', kont=rgb('d9a441')); b.restore()
    Q = dik(40, 36, 1880, 1044, 14); b.kordon(Q, rgb('a83a34'), 12, h=6, met=.2); b.restore(); return b, CIG_L, None
_k = kareci(sahne)
def kare(t, S=1.):
    a = np.asarray(_k(t, S)); f = sm(t, .55, 2.05)*(1-sm(t, SON['t']-.75, SON['t']-.08)); return a if f >= 1 else (a.astype(np.float32)*f).astype(np.uint8)

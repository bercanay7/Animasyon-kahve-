"""C04-C05: aynı hocanın önünde; kapıdaki ağabeyler. D01-D02: tozun yıktığı şehirler, iki otağ, katlana katlana ok olan mektup."""
from ortak import *
import s_c
from s_c import serit_kenar
# ---- atılan ferman, havada kitap olur
def t_at(): return kel('C03', 'vazgeçti')+.30
def T0(): return t_at()-.55
def T_oda(): return t_at()+1.55
RX_, RY_ = 960, 742                                                                      # rahlenin üstü
def kitap(b, x, y, s, a, u, cev=0., h=70):
    """u 0: dalgalanan ferman şeridi, 1: açık kitap; cev: dönen yaprak 0-1."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); L = lerp(250, 118, u); g = lerp(50, 74, u); w = (1-u)*22
    if u > .35: k = sm(u, .35, .8); b.parca(egri([(-L-12, -g*.86, 's'), (0, -g*.86-6*k, 's'), (L+12, -g*.86, 's'), (L+16, g+10, 's'), (0, g+18, 's'), (-L-16, g+10, 's')]), rgb('8c2f2a'), 'kadife', h-10, 10, 6, a=k)
    for z in (-1, 1):
        p = egri([(0, -g+6*u, 's'), (z*L*.35, -g-10*u+w*math.sin(1+z)), (z*L, -g+4*u-w, 's'), (z*L*1.02, g-w, 's'), (z*L*.4, g-14*u+w*math.sin(2+z)), (0, g+6*u, 's')]); b.parca(p, rgb('f3e6c4'), 'keten', h, 20, 9, dokuH=.4, ton=(0, 0, z*L, 0, rgb('fff6de'))); b.save(); b.kirp(p); T = skia.Path(); r = _r(311, z+2)
        for i in range(5): X = z*L*.14; T.moveTo(X, -g*.62+i*g*.32); [T.lineTo(X+z*q, -g*.62+i*g*.32+r.uniform(-4, 4)-6*u*math.sin(q/L*3)) for q in np.arange(10, L*.74, 12)]
        b.ip(T, LACI, 3.4, 1., 2., .4); b.restore(); b.kordon(p, KIZIL if u < .5 else rgb('c9a24a'), 3.4, met=.4)
    b.kivrim([(0, -g), (0, 0), (0, g)], 14, -8*u)
    if 0 < cev < 1: b.kat(sm(min(cev, 1-cev), 0, .07)); c = math.cos(math.pi*cev); q = -math.sin(math.pi*cev)*84; p = egri([(0, -g, 's'), (c*L*.9, -g+q, 's'), (c*L*.94, g+q-6, 's'), (0, g, 's')]); b.parca(p, rgb('fffaf0'), 'keten', h+22, 14, 8, dokuH=.4); b.kordon(p, KIZIL, 3.4, met=0); r = _r(311, 9); [b.ip(yol([(c*L*v, -g*.62+i*g*.32+q*v**.7+r.uniform(-4, 4)) for v in np.linspace(.14, .84, 9)]), LACI, 3.4, 1., 2., .4) for i in range(5)]; b.restore()          # dönen yaprak da yazılı
    b.restore()
# ---- hocanın odası
KP = (1660, 250, 2060, 890)
PEN = (660, 128, 1220, 443)                                                             # pencere: 16'ya 9; içinden ova görünür
def _pen_yol(d=0): x0, y0, x1, y1 = PEN; return egri([(x0-d, y1+d, 's'), (x0-d, y0-d+70), (x0+80-d*.4, y0-d+14), ((x0+x1)/2, y0-d-10), (x1-80+d*.4, y0-d+14), (x1+d, y0-d+70), (x1+d, y1+d, 's')])
def _kapi_yol(d=0): x0, y0, x1, y1 = KP; m = (x0+x1)/2; return egri([(x0-d, y1+20, 's'), (x0-d, y0+130-d*.4), (x0+70-d*.6, y0+40-d*.8), (m, y0-d), (x1-70+d*.6, y0+40-d*.8), (x1+d, y0+130-d*.4), (x1+d, y1+20, 's')])
def _c4_oda(b):
    b.parca(tum(), rgb('d9a65c'), 'kadife', 0, 1, 0, kal=1.1); r = _r(312)
    for i in range(-3, 14): x = -430+200*i+200; b.kordon(yol([(x, -430), (x, 590)]), rgb('b9803c'), 5, met=0, a=.7); [gunes_(b, x+100, y, 24, rgb('c78a3a'), rgb('a8562f'), 10, 8) for y in (60, 520) if not (PEN[0]-60 < x+100 < PEN[2]+60 and y > 90) and not (KP[0]-60 < x+100 < KP[2]+60)]
    b.parca(dik(-440, 596, 2400, 900, 2), rgb('2f6f6a'), 'kadife', 6, 40, 14); b.kordon(yol([(-440, 598), (2400, 598)]), ALTIN, 9, h=4); b.kordon(yol([(-440, 622), (2400, 622)]), rgb('d9b56a'), 5, met=0)
    for i in range(-3, 17):                                                                  # lambri kemerleri
        x = -300+165*i
        if KP[0]-110 < x < KP[2]+110: continue
        p = egri([(x-62, 830, 's'), (x-62, 712), (x-40, 668), (x, 650), (x+40, 668), (x+62, 712), (x+62, 830, 's')]); b.parca(p, (rgb('c8553a'), rgb('27507a'))[i % 2], 'atlas', 10, 20, 10); b.kordon(p, SAFRAN, 5, met=.5); gunes_(b, x, 742, 26, SAFRAN, None, 12, 18)
    # raflar, kitaplar, testi
    for y in (250, 440):
        x = 70
        while x < 470:
            w = r.uniform(22, 40); h_ = r.uniform(86, 128); c = (KIZIL, LACI, ZEYTIN, HARDAL, BORDO, TURKU)[int(r.integers(6))]; b.save(); b.tasi(x+w/2, y); b.don(r.choice([0, 0, 0, .10, -.08])); b.parca(dik(-w/2, -h_, w/2, 0, 4), c, 'kadife', 18, 9, 7); [b.kordon(yol([(-w/2, -h_*q), (w/2, -h_*q)]), ALTIN, 3.4) for q in (.22, .78)]; b.restore(); x += w+5
            if r.random() > .86: x += 60
        b.parca(dik(40, y, 520, y+20, 4), rgb('7a4a26'), 'iplik', 26, 8, 7); [b.parca(egri([(q-14, y+20, 's'), (q+14, y+20, 's'), (q+6, y+52, 's'), (q-10, y+40)]), rgb('6a3d20'), 'iplik', 14, 7, 5) for q in (90, 470)]
    b.parca(egri([(1340, 588), (1318, 520), (1346, 470), (1352, 430, 's'), (1392, 430, 's'), (1398, 470), (1426, 520), (1404, 588)]), rgb('3f7f92'), 'atlas', 20, 30, 20); b.kordon(egri([(1324, 510), (1372, 524), (1420, 510)], False), SAFRAN, 6)
    for i in range(7): a = -1.57+(i-3)*.24; Q = ornek([(1372, 432), (1372+70*math.cos(a), 432+90*math.sin(a)), (1372+120*math.cos(a)*1.2, 432+150*math.sin(a))], 10); b.ip(yol(Q), rgb('4d7a3c'), 5, 1., 3.); gunes_(b, *Q[-1], 17, (rgb('e8636a'), rgb('f2d06a'))[i % 2], rgb('b3302a'), 8, 26)
    # yer
    p = dik(-440, 846, 2400, 1500, 0); b.parca(p, rgb('8a3f2a'), 'kece', 14, 20, 8); b.kordon(yol([(-440, 848), (2400, 848)]), SAFRAN, 8, met=.4)
    for k, (y, c) in enumerate(((880, 'c98a3a'), (946, '27507a'), (1020, 'c98a3a'), (1100, '3f7a4c'))):
        for i in range(-6, 24): x = i*118+59*(k % 2); q = egri([(x-46, y, 's'), (x, y-26-3*k, 's'), (x+46, y, 's'), (x, y+26+3*k, 's')]); b.parca(q, rgb(c), 'kece', 18, 8, 5); b.dikis(q, FIL, 7, 7, 2.2)
    # kapı pervazı, perdesi
    K = skia.Op(_kapi_yol(34), _kapi_yol(0), skia.PathOp.kDifference_PathOp); b.parca(K, rgb('a8562f'), 'kadife', 26, 14, 10); b.kordon(_kapi_yol(34), ALTIN, 7); b.kordon(_kapi_yol(2), ALTIN, 6)
    K = skia.Op(_pen_yol(26), _pen_yol(0), skia.PathOp.kDifference_PathOp); b.parca(K, rgb('7a4a26'), 'iplik', 26, 12, 9); b.kordon(_pen_yol(26), ALTIN, 6)
def _disari(b):
    """Kapının ardı: ışıklı bahçe."""
    b.parca(dik(1500, 150, 2200, 1000), rgb('f6dc98'), 'bez', 2, 1, 0, kal=.4); b.parca(egri([(1500, 640), (1700, 600), (1900, 622), (2200, 590), (2200, 1000, 's'), (1500, 1000, 's')]), rgb('a9b45a'), 'kece', 4, 30, 14); agac(b, 1980, 660, .8, rgb('7f9a48'), 5); agac(b, 1730, 640, .55, rgb('8fa656'), 6); b.parca(yol([(1790, 890), (1930, 890), (1880, 640), (1850, 640)], True), rgb('f3e2b4'), 'keten', 6, 14, 5)
def rahle(b):
    p = egri([(640, 760, 's'), (960, 748), (1280, 760, 's'), (1300, 800), (1284, 936, 's'), (960, 952), (636, 936, 's'), (620, 800)]); b.parca(p, rgb('8c2f4a'), 'kadife', 58, 40, 22); [b.kivrim([(690+90*i, 790), (684+92*i, 940)], 20, 9, p) for i in range(7)]; q = egri([(632, 716, 's'), (960, 700), (1288, 716, 's'), (1306, 770, 's'), (960, 786), (614, 770, 's')]); b.parca(q, rgb('d9a441'), 'atlas', 64, 24, 12); b.kordon(q, KIZIL, 7, met=0); b.kordon(egri([(640, 916), (960, 930), (1280, 916)], False), ALTIN, 8, h=4); [gunes_(b, 720+120*i, 850+6*math.sin(i), 28, ALTIN, LACI, 12, 74) for i in range(5)]
KX3 = (('mehmed', 780, 556), ('musa', 1140, 562))                                             # iki çocuk, aralarında kitap (v7g: Mustafa odada yok, sayı dört kalır)
KS = .94
def adi(i): return kel('C04', ('Mehmed', 'Musa', 'Mustafa')[i]) if YT[0] is None or i < 2 else 1e4      # yeni metinde yalnız Mehmed ile Musa anılır
def son_adi(): return max(adi(i) for i in range(3) if adi(i) < 1e3)
def t_kalk(): return Z['C06'][1]+.35
def t_bag(): return kel('C05', 'vardı')-.10
def t_esme(): return Z['C08'][1]+2.35                                                    # doğudan esinti
def T_pen(): return Z['C08'][1]+2.65
def t_cev(): return kel('C06', 'sayfayı')-.05
def t_vur(): return kel('C06', 'öteki')-.02                                              # el sayfaya iner, yaprak geri döner
RENK = (('İsa', 1960, 806, 140), ('Süleyman', 1800, 806, 140), ('Musa', 1516, 408, 40), ('Mustafa', 1178, 372, 40), ('Mehmed', 780, 372, 40))     # C07'de adı söylenen
def ren_t(i): return kel('C07', RENK[i][0])-.08
def v6(): return YT[0] is not None                                                        # yeni metin: C07 yok, C08'e kesmeyle geçilir
KZ = None                                                                                  # n_ani: hatırlama planının kamerası
KZ_AD = None                                                                               # n_ani: (ad, x, y, renk, açılma)
def bizi(t): return sm(t, z_('C08')-.1, z_('C08')+.5)*(1-sm(t, t_esme()+.05, t_esme()+.4))
def c4_kam(t):
    k = c4_kam_(t)
    if YT[0] is not None:                                                                  # yeni kurguda iki parçanın birleştiği yerde kamera kesilmez, geri çekilir
        T = YT[0]; a = y0('C08')-.45; q = ykel('C05', 'Öteki'); e = y1('C05')
        if q-.35 < T < a or (a <= T < a+.5 and t < 150):                                                                  # İsa ile kapı; sonra geri çekilip dört kardeş
            W = (1392, 562, 1.10); u = sm(T, q-.35, q+.50); v = sm(T, e+.15, a-.12); B = (1752, 552, 1.74+.02*ln(T, q, e)); G = lambda A, B, u: (lerp(A[0], B[0], u), lerp(A[1], B[1], u), math.exp(lerp(math.log(A[2]), math.log(B[2]), u))); return G(G(k, B, u), W, v)
    return k
def c4_kam_(t):
    T = T_oda(); m = [adi(i)-.30 for i in range(3)]; K = [(T-9, (960, 540, 1.)), (T-.1, (960, 540, 1.)), (T+1.9, (915, 556, 1.18)), (m[0]-.35, (900, 552, 1.24)), (m[0]+.25, (742, 540, 2.15)), *(((m[1]-.12, (752, 540, 2.2)), (m[1]+.30, (958, 548, 2.2)), (m[2]-.20, (966, 548, 2.25)), (m[2]+.25, (1172, 536, 2.35)), (Z['C04'][1]+.25, (1176, 536, 2.40))) if m[1] < m[2] else ((m[2]-.12, (752, 540, 2.2)), (m[2]+.38, (1160, 540, 2.2)), (m[1]-.20, (1152, 540, 2.2)), (m[1]+.30, (962, 546, 2.35)), (Z['C04'][1]+.25, (958, 546, 2.40)))), (z_('C09')+.40, (420, 520, 1.86)), (kel('C09', 'iyi')+.1, (372, 524, 1.94)), (Z['C09'][1]-.25, (384, 526, 1.92)), (z_('C06')+.25, (952, 590, 1.92)), (t_kalk()+.10, (962, 584, 2.02)), (t_kalk()+1.15, (1640, 640, 1.42)), (t_bag()+.75, (1650, 640, 1.48)), (kel('C05', 'ile')+.10, (1655, 600, 1.46)), (Z['C05'][1]+.35, (1650, 596, 1.45)), (z_('C07')+.3, (1664, 594, 1.47)), (ren_t(0)-.1, (1690, 590, 1.50)), (ren_t(1)+.55, (1708, 590, 1.55)), (ren_t(2)+.15, (1500, 606, 1.72)), (ren_t(2)+.75, (1494, 606, 1.74)), (ren_t(3)+.15, (1170, 592, 1.80)), (ren_t(3)+.70, (1164, 592, 1.82)), (ren_t(4)+.15, (850, 590, 1.80)), (z_('C08')-.35, (846, 590, 1.82)), (z_('C08')+1.35, (1392, 552, 1.10)), (t_esme()-.1, (1388, 554, 1.15)), (T_pen(), (1392, 550, 1.14)), (T_pen()+1.75, (940, 285.5, 1920/560.))]
    if v6():
        m = [adi(0)-.30, adi(1)-.22]; C = Z['C04'][1]; i0 = K.index((z_('C09')+.40, (420, 520, 1.86))); i1 = [j for j, q in enumerate(K) if abs(q[0]-(z_('C07')+.3)) < 1e-6][0]
        K = [(T-9, (960, 540, 1.)), (T-.1, (960, 540, 1.)), (T+1.9, (915, 556, 1.18)), (m[0]-.35, (900, 552, 1.24)), (m[0]+.30, (782, 540, 2.15)), (m[1]-.08, (792, 540, 2.2)), (m[1]+.34, (1140, 546, 2.35)), (m[1]+.75, (1136, 546, 2.38)), (C+.05, (900, 556, 1.22))]+K[i0:i1]+[(z_('C07')+.3, (1650, 600, 1.50)), (z_('C08')-1., (1392, 562, 1.10)), (z_('C08')-.44, (1392, 562, 1.10)), (z_('C08')+1.9, (1392, 554, 1.16)), (T_pen(), (1392, 550, 1.17)), (T_pen()+1.75, (940, 285.5, 1920/560.))]
    if t <= K[0][0]: return K[0][1]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); return lerp(p[0], q[0], u), lerp(p[1], q[1], u), math.exp(lerp(math.log(p[2]), math.log(q[2]), u))
    return K[-1][1]
def uzanan(k, t):
    """Kitaba uzanan kol (0: kendi yerinde)."""
    if k == 'mehmed': return sm(t, t_cev()-.5, t_cev())*(1-sm(t, t_vur()+.7, t_vur()+1.2))
    return sm(t, t_vur()-.28, t_vur()+.04)*(1-sm(t, kel('C06', 'Çocuk')+.2, kel('C06', 'Çocuk')+.7)) if k == 'musa' else 0.
def cocuklar(b, t):
    e_ = sm(t, t_esme()+.1, t_esme()+.5)
    # Musa kalkar, kuşağı çözük koşar
    u = sm(t, t_kalk(), t_kalk()+.32); v = ln(t, t_kalk()+.15, t_kalk()+1.15); v = 1-(1-v)**1.6; X = lerp(1140, 1516, v); Y_ = lerp(562+478*KS, 900, u); BS = lerp(KS, .76, v)
    A = [1-sm(abs(t-adi(i)-.25), .3, .75) for i in range(3)]
    for i, (k, x, y) in enumerate(KX3):
        if k == 'musa' and u > 0: continue
        if GIZ.get(k, 1.) <= 0: continue
        if GIZ.get(k, 1.) < 1: b.kat(GIZ[k])
        b.save(); b.kirp(dik(300, -400, 1600, 800)); an = A[i]; s_ = 3*math.sin(t*2+i*2); ok = .5+.5*math.sin(t*1.1+i)
        yz = dict(bak=((.35, .35)[i]*(1-an), lerp(.75, 0, an)-.6*e_), kas=.3+.5*an+.6*e_, gul=.55*an+.25, agiz=.10*an, goz=(1.+.12*an)*kirp_goz(t, 113.9+i*.6, 115.7+.4*i, adi(i)+.75, 122.1+i))
        if k == 'mustafa': yz.update(gozr=rgb('58a83e'), goz=yz['goz']*1.06, gul=.2+.3*an)
        kv = sm(t, z_('C06')-.2, z_('C06')+.2)*(1-sm(t, t_kalk()+.1, t_kalk()+.6)); vu = sm(t, t_vur()-.1, t_vur()+.12)*(1-sm(t, kel('C06', 'Çocuk')-.2, kel('C06', 'Çocuk')+.3)); ku_ = sm(t, kel('C06', 'Çocuk')-.1, kel('C06', 'Çocuk')+.35)*kv; gu_ = ku_*(.5+.5*math.sin(t*15+i))
        if kv > 0: q_ = dict(mehmed=dict(bak=(lerp(.55, .9, vu), lerp(.75, -.05, vu)), gul=.6+.3*ku_, kas=.4+.5*vu, agiz=.18*vu+.30*gu_), musa=dict(bak=(lerp(.45, .95, vu), lerp(.75, .10, vu)), kas=.2+.3*ku_, cat=.95*vu, agiz=.34*vu*abs(math.sin(t*9))+.30*gu_, gul=.25-1.1*vu+.7*ku_), mustafa=dict(bak=(-.85, .25), gul=.75, agiz=.12+.34*gu_*(vu < .5)+.22*vu, kas=.5))[k]; yz.update({a: lerp(yz.get(a, 0), c, kv) if not isinstance(c, tuple) else tuple(lerp(m, n, kv) for m, n in zip(yz[a], c)) for a, c in q_.items()}); s_ += 5*gu_
        bz = bizi(t); an2 = sm(t, ren_t(3 if k == 'mustafa' else 4)-.05, ren_t(3 if k == 'mustafa' else 4)+.25)*(1-bz) if k != 'musa' else 0; bz = max(bz, an2*(1-sm(t, ren_t(3 if k == 'mustafa' else 4)+1.2, ren_t(3 if k == 'mustafa' else 4)+1.6)) if t < z_('C08')-.1 else 0); yz.update(bak=(yz['bak'][0]*(1-bz), yz['bak'][1]*(1-bz)), gul=lerp(yz['gul'], .75, bz), kas=lerp(yz['kas'], .45, bz))
        kk = dict(kol1=((-34, 70), (40, 70+6*ok)), kol2=((40, 70), (0, 78))) if k != 'mehmed' else dict(kol1=((-30, 78), (104, 60-10*ok)), kol2=((40, 60), (150+16*math.sin(t*3), 62)), tut=(True, False))
        if k == 'mehmed' and 'yz' in GIZ: yz.update({a: (tuple(lerp(p, q, GIZ['u']) for p, q in zip(yz[a], c)) if a == 'bak' else lerp(yz.get(a, 0), c, GIZ['u'])) for a, c in GIZ['yz'].items()})
        if YT[0] is not None and uzanan(k, t) > 0: kk.update(kol2=None)
        if k == 'musa' and t > t_kalk()-.08: b.tasi(x, 0); b.olc(1-.72*ln(t, t_kalk()-.08, t_kalk()), 1); b.tasi(-x, 0)          # dönerken kâğıt gibi incelir, tek karede yüz değiştirmez
        cocuk(b, k, x, y+478*KS+s_, KS, (1, -1)[i], yz, t, bas=.03*math.sin(t*1.7+i)+(.06 if i == 0 else 0)*(1-an), **kk); b.restore()
        if GIZ.get(k, 1.) < 1: b.restore()
    if u > 0 and GIZ.get('musa', 1.) > 0:
        if u < .98: b.save(); b.kirp(dik(300, -400, 1290, 800)); 
        if GIZ.get('musa', 1.) < 1: b.kat(GIZ['musa'])
        ko = (t > t_kalk()+.15)*(1-ln(v, .86, 1)); f = t*11; bg = sm(t, t_bag(), t_bag()+.35); bt = sm(t, t_bag()+.75, t_bag()+1.5); bz = max(bizi(t), sm(t, ren_t(2)-.05, ren_t(2)+.2)*(1-sm(t, ren_t(2)+1., ren_t(2)+1.4))); KU = 1-bt; s = BS; w = 12*math.sin(t*8)*ko; cx_, cy_ = X-52*s, Y_-246*s; (b.parca(serit(ornek([(cx_+14, cy_), (cx_-50*s-20*ko, cy_+66*KU), (cx_-84*s-60*ko+w, cy_+146*KU-24*ko), (cx_-112*s-110*ko, cy_+214*KU-40*ko)], 24), np.linspace(24, 32, 24)), KIM['musa']['kusak'], 'atlas', 5, 9, 6, a=min(1, KU*4)) if KU > 0 and u >= .98 else None); yz = dict(bak=(.75*(1-bz), lerp(-.35, .55, bg*(1-bt))*(1-bz)), kas=.95, cat=-1.15, gul=1.05, agiz=.25*(ko > 0)+.05, goz=1.28*kirp_goz(t, 120.9, 122.4, 123.7, z_('C07')+1.6, z_('C08')+1.)); b.save(); b.tasi(X, 0); b.olc(.28+.72*ln(t, t_kalk(), t_kalk()+.10), 1); b.tasi(-X, 0); cocuk(b, 'musa', X, Y_-10*abs(math.sin(f))*ko, BS, 1, yz, t, faz=f, yur=1.2*ko, kol1=((-40, 60), (-52+30*math.sin(f)*ko, 116)), kol2=((44, 56), (70-30*math.sin(f)*ko, 104))); b.restore()
        if u < .98: b.restore()
        else:                                                                                    # kayan kuşak: ucu yerde sürünür, sonra bağlanır
            s = BS; bx, by = X+66*s, Y_-246*s                                                    # düğüm yanda, kalçanın üstünde; önden hiçbir şey sarkmaz
            if bt > 0: [b.parca(serit(ornek([(bx, by), (bx+dx*.6, by+38), (bx+dx, by+dy)], 12), np.linspace(18, 24, 12)), KIM['musa']['kusak'], 'atlas', 40, 8, 6, a=bt) for dx, dy in ((10, 74), (32, 60))]; b.parca(egri([(bx-20, by-3), (bx, by-16), (bx+20, by-2), (bx, by+15)]), KIM['musa']['kusak'], 'atlas', 50, 9, 9, a=bt)
        if GIZ.get('musa', 1.) < 1: b.restore()
def cokuk(b, g):
    """Diz çöken kişi yerde biter: etek zemine yayılır."""
    if g > 0: b.parca(egri([(1660, 920), (1700, 884), (1820, 880), (1900, 908), (1930, 930), (1800, 944), (1680, 940)]), KIM['suleyman']['kaf'], 'kadife', 6, 40, 14, a=sm(g, .4, .9)); b.save(); b.kirp(dik(1200, -400, 2400, lerp(1000, 926, sm(g, 0, .3))))
    return True
def t_bagla(t): return sm(t, t_bag()-.25, t_bag()+.45)*(1-sm(t, kel('C05', 'ile')+.05, Z['C05'][1]+.65))
def bagla(b, t):
    """Kuşağı bağlayan iki el: çocuğun önünde, düğümün iki yanında."""
    g = t_bagla(t)
    if g < .02 or GIZ or ANI: return
    oy = 9*math.sin(t*9)*(t > t_bag()+.4)*(1-sm(t, t_bag()+1.5, t_bag()+1.8)); C = KIM['suleyman']; x = lerp(1772, 1772, g); y = lerp(904, 1086, g); bx, by = 1566, 713
    for (ox, oy_), (hx, hy), (sx_, sy_), w, h, k in (((-68, -447), (bx-24-oy, by+6), (40, 112), 52, 60, .28), ((75, -452), (bx+34+oy, by+10), (-30, 122), 58, 66, 0.)):
        p = (x+ox-30*g, y+oy_); r_ = (p[0]+(5 if k else -18), p[1]+140); e = (lerp(p[0]+(-34 if k else 32), (p[0]+hx)/2+sx_, g), lerp(p[1]+78, (p[1]+hy)/2+sy_*.62, g)); kol(b, [p, e, (lerp(r_[0], hx, g), lerp(r_[1], hy, g))], w, 38, kar(C['kaf'], SIYAH, k), h=h, ten=C['y']['ten'], els=1.35)
# ---- kapının kanadı: rüzgâr kapamak ister, İsa tutar
ISX, MIL, KEN = 1966, KP[2]+4, 216                                                         # İsa'nın yeri; menteşe; kanadın eni
KAPA = 0.                                                                                  # n_oda5: tutan gidince kapı kendi kapanır
def _soz(): return [ykel('C05', w) for w in ('Öteki', 'küçükler', 'kapıyı', 'tutardı')]
def simdi(): T = YT[0]; return T is not None and not KZ and not ANI and y0('C05')-3 < T < y0('D01')+4
def kapi_aci():
    """0 kapalı, 90 bize dik, 180 duvara yaslı."""
    T = YT[0] or 0; tit = 1.2*math.sin(T*2.1)
    if KAPA > 0: return lerp(146, 16, KAPA)
    if not simdi(): return 146+tit
    o, k, p, u = _soz(); d = ln(T, o-.10, k+.30); return lerp(146-36*d**2.2-5*math.sin(math.pi*ln(T, k+.30, k+.62)), 146, sm(T, p-.10, u+.35))+tit+(9*math.sin(T*7)*sm(T, y1('C08')+2.0, y1('C08')+2.4) if T > y1('C08') else 0)
def kapi_el():
    if not simdi(): return 1.
    o, k, p, u = _soz(); return sm(YT[0], o+.25, k+.30)
def kapi_bak():
    if not simdi(): return 0.
    o, k, p, u = _soz(); return sm(YT[0], o+.10, o+.40)*(1-sm(YT[0], u+.05, u+.50))
def kapi_nok(w, y):
    """Kanadın yüzünde nokta: w menteşeden uca 0-1, y kapalıyken yükseklik."""
    a = math.radians(kapi_aci()); k = 1+.17*math.sin(a)*w; return MIL-KEN*w*math.cos(a), 610+(y-610)*k
def isa_kol(e):
    X, Y = kapi_nok(.74, 574); hx, hy = (X-ISX)/-1.10+70, (Y-896)/1.10+404; d = math.hypot(hx, hy); g = .5*math.sqrt(max(0, 158**2-d*d))+7; ex, ey = hx/2-g*hy/d, hy/2+g*hx/d; return (lerp(-20, ex, e), lerp(80, ey, e)), (lerp(40, hx, e), lerp(118, hy, e))
def kanat(b):
    a = math.radians(kapi_aci()); N = kapi_nok; on = math.cos(a) < 0
    if abs(math.cos(a)) < .03: return
    UST = [(0, 392), (.10, 352), (.35, 300), (.70, 264), (1., 252)]; P = egri([(*N(0, 392), 's'), *[N(*q) for q in UST[1:-1]], (*N(1, 252), 's'), (*N(1, 906), 's'), (*N(0, 906), 's')])
    b.boya(yol([(MIL, 906), N(1, 910), (N(1, 906)[0]+46, 936), (MIL+34, 930)], True), (40, 20, 10), .32, 9)
    b.parca(P, kar(rgb('7a4c28'), SIYAH, .10+.22*abs(math.sin(a))), 'iplik', 40, 14, 9, aci=1.57); b.save(); b.kirp(P)
    for w in (.26, .51, .76): b.kivrim([N(w, 230), N(w, 610), N(w, 920)], 7, -8, P)
    for y in (420, 640, 850): b.parca(yol([N(0, y-15), N(1, y-15), N(1, y+15), N(0, y+15)], True), rgb('4f3220'), 'kece', 46, 7, 5); [b.parca(daire(*N(w, y), 7), ALTIN, 'sirma', 52, 5, 5) for w in (.12, .38, .63, .88)]
    b.restore(); b.kordon(P, ALTIN, 6, h=3); x, y = N(.86, 540); b.kordon(daire(x, y+16, 15*max(.35, abs(math.cos(a))), 17), ALTIN, 6, h=4)
def agabeyler(b, t):
    g = t_bagla(t); g_ = g if g > .001 and not GIZ and not ANI else 0.; bz = bizi(t); hz = [max(bz, sm(t, ren_t(j)-.05, ren_t(j)+.2)*(1-sm(t, ren_t(j)+1., ren_t(j)+1.4))) for j in (0, 1)]; f = t*6; oy = 5*math.sin(t*9)*g*(t > t_bag()+.4); i_ = sm(t, kel('C05', 'İsa')-.25, kel('C05', 'İsa')+.15); e_ = sm(t, t_esme()+.1, t_esme()+.5)
    ke, kb = kapi_el(), kapi_bak(); gi, gs = GIZ.get('isa', 1.), GIZ.get('suleyman', 1.); (b.kat(gi) if gi < 1 else b.save()); gi > 0 and boydan(b, 'isa', ISX, 896, 1.10, -1, ifade=dict(bak=(*[lerp(p_, q_, kb) for p_, q_ in zip((lerp(.55, .1, i_)*(1-hz[0])+(.5*(1-hz[0]) if t > z_('C07') else 0), .35*(1-i_)), (-.9, .30))],), kas=.4+.4*i_+.3*kb, gul=lerp(.75, 1.2, ke), agiz=.12, goz=kirp_goz(t, 121.7, 123.2, z_('C07')+.5, z_('C08')+.6)), kol1=isa_kol(ke), kol2=((36, 78), (6, 126)), tut=(ke < .5, True), t=t, bas=-.05-.10*kb); b.restore()
    om = sm(t, z_('C08')+.35, z_('C08')+1.05)*(1-sm(t, t_esme(), t_esme()+.4)); s = sm(t, kel('C05', 'Süleyman')-.2, kel('C05', 'Süleyman')+.2)*(1-i_); (b.kat(gs) if gs < 1 else b.save()); gs > 0 and cokuk(b, g) and boydan(b, 'suleyman', lerp(1772, 1752, g_), lerp(904, 1086, g_), 1.14, -1, ifade=dict(bak=(.7*(1-hz[1]), lerp(.35, .75, g)*(1-hz[1])-.5*e_), kas=.3+.3*hz[1], gul=.8, goz=1.05*kirp_goz(t, 120.6, 122.9, z_('C07')+.8, z_('C08')+1.7), agiz=.10), egil=.07*g_, kol1=((-24, 80), (20, 130)) if g_ < .02 else None, kol2=(((lerp(24, 92, om), lerp(76, 96, om)), (lerp(-10, 176, om), lerp(132, 116, om)))) if g_ < .02 else None, t=t, bas=.10*g+.05*om); b.restore(); b.restore() if g_ > 0 else None
OGUL = (('hogul1', 74, 604, .015), ('hogul2', 214, 588, -.02))                              # hocanın kendi iki oğlu
for i_, (k_, c_, tn_) in enumerate((('hogul1', '7a6a52', 'e0b48c'), ('hogul2', '5f7468', 'd8a67c'))): KIM[k_] = dict(KIM['mustafa'], kaf=rgb(c_), kusak=rgb('b89a62'), y=dict(KIM['mustafa']['y'], ten=rgb(tn_), tohum=91+i_, gozr=rgb('5a4028')), sar=dict(KIM['mustafa']['sar'], tepe=rgb(c_)))
def ogullar(b, t):
    """Hocanın kendi çocukları: övülen başkaları. Biri önüne bakar, öteki omuz silker."""
    v = sm(t, kel('C09', 'benim')-.05, kel('C09', 'benim')+.35); w = sm(t, kel('C09', 'iyi')+.05, kel('C09', 'iyi')+.4); b.save(); b.kirp(dik(-430, -400, 1600, 800))
    for i, (k, x, y, a) in enumerate(OGUL): o = 14*math.sin(math.pi*ln(t, kel('C09', 'iyi')+.2, kel('C09', 'iyi')+1.))*(i == 1); cocuk(b, k, x, y+478*.86+9*w*(i == 0)+2*math.sin(t*1.9+i)-o*.4, .86, 1, dict(bak=(lerp((.8, .7)[i], (.15, -.75)[i], w), lerp((.1, .15)[i], (.95, .1)[i], w)), kas=(.3+.5*v-.5*w*(i == 0)), cat=-.55*w, gul=lerp(.35, (-.45, .35)[i], w), agiz=.12*v*(1-w), goz=kirp_goz(t, z_('C09')+.6+.5*i, kel('C09', 'iyi')+1.1-.6*i)), t, bas=a+(.10 if i == 0 else -.07)*w)
    b.restore()
def hoca_(b, t): 
    if Z['C04'][1]-1. < t < z_('C06')+.8 and not ANI: ogullar(b, t)
    h9 = sm(t, kel('C09', 'benim')-.15, kel('C09', 'benim')+.15)*(1-sm(t, kel('C09', 'iyi')+.25, kel('C09', 'iyi')+.6)); k = max(0, math.sin(t*2.2))**3*(t < adi(0)-.3); yarim(b, 'hoca', 452, 470+3*math.sin(t*1.3), .92, 1, .05+.05*math.sin(t*1.1), uz=520, bak=(lerp(.75, -.85, h9), lerp(.55, .30, h9)), goz=.9*kirp_goz(t, 114.6, 116.4, 122.4), kas=.4+.3*k, gul=.45, agiz=konus(t, T_oda()+.6, adi(0)-.5, 11.)*.5+konus(t, z_('C09')+.2, s_('C09')-.1, 11.)*.45); kol(b, [(560, 650), (640, 730), (790, 694-16*k)], 84, 54, KIM['hoca']['kaf'], h=84, ten=KIM['hoca']['y']['ten'], els=1.7, a=.15)
def PD(t): return 64*sm(t, T_pen()+1.05, T_pen()+1.66)
GIZ = {}                                                                                   # n_oda5: kim -> görünürlük (1 tam, 0 yok)
ARA = None                                                                                 # n_oda5: çocuklarla rahle arasına çizilen
ANI = None                                                                                 # (x, y, z): başka sahnede anı olarak çizilirken sabit kamera, etiketsiz
def c4(b, t):
    cx, cy, z = ANI or KZ or c4_kam(t); b.save(); kamera(b, cx, cy, z)
    if PEN[2] > cx-990/z:
        x0, y0, x1, y1 = PEN; b.save(); b.kirp(_pen_yol(3+PD(t))); b.tasi(x0, y0); b.olc((x1-x0)/1920.)
        if t < T_pen()-.1: bas(b, 'd1sakin', lambda c: d1(c, 0.), .6)
        else: d1(b, t)
        b.restore()
    if cx+990/z > KP[0]-40: b.save(); b.kirp(_kapi_yol(3)); bas(b, 'c4dis', _disari, pay=430); b.isik(_kapi_yol(3), (255, 214, 120), .34); b.restore()
    b.save(); d_ = skia.Op(skia.Op(tum_genis(), _pen_yol(PD(t)), skia.PathOp.kDifference_PathOp), _kapi_yol(0), skia.PathOp.kDifference_PathOp); b.kirp(d_); bas(b, 'c4oda', _c4_oda, pay=430); b.restore(); r_ = sm(t, t_esme(), t_esme()+.6)
    # pencereden ve kapıdan düşen ışık; tüller
    a_ = 1-.8*sm(t, T_pen()+.3, T_pen()+1.2); [b.isik(yol([(PEN[0]+40+170*i, 440), (PEN[0]+150+170*i, 440), (PEN[0]-60+190*i, 1100), (PEN[0]-260+190*i, 1100)], True), (255, 206, 120), .13*a_, 14) for i in range(3)]
    for z_i in (-1, 1): w = 34*r_*math.sin(t*6+z_i)+8*math.sin(t*1.6); x = (PEN[0]-30 if z_i < 0 else PEN[2]+30)+z_i*250*sm(t, T_pen()+.55, T_pen()+1.6); p = egri([(x-z_i*2, 96, 's'), (x-z_i*96, 100, 's'), (x-z_i*(84-w*.3)-70*r_, 240), (x-z_i*36-150*r_+w, 400), (x-z_i*20-190*r_+w*1.4, 520, 's'), (x+z_i*30-150*r_+w*1.2, 530, 's'), (x+z_i*18, 300)]); b.parca(p, rgb('c8553a'), 'atlas', 34, 26, 16); [b.kivrim([(x-z_i*(20+24*j), 110), (x-z_i*(18+20*j)-60*r_, 280), (x-z_i*(4+14*j)-150*r_+w, 510)], 13, 8, p) for j in range(3)]
    b.kordon(yol([(PEN[0]-70, 94), (PEN[2]+70, 94)]), ALTIN, 12, h=6); fx = 560+18*math.sin(t*1.3)+50*r_*math.sin(t*4.4); b.kordon(egri([(560, -60), (560+(fx-560)*.4, 20), (fx, 92)], False), ALTIN, 5); fener(b, fx, 98, 1.25, .8)
    # kapı perdesi
    p = egri([(KP[0]-30, KP[1]-20, 's'), (KP[0]+120, KP[1]-26, 's'), (KP[0]+60, KP[1]+220), (KP[0]-20, KP[1]+360, 's'), (KP[0]-58, KP[1]+352, 's'), (KP[0]-46, KP[1]+120)]); b.parca(p, rgb('2f6f6a'), 'kadife', 38, 30, 18); [b.kivrim([(KP[0]-10+36*j, KP[1]-16), (KP[0]-20+26*j, KP[1]+180), (KP[0]-40+8*j, KP[1]+350)], 16, 9, p) for j in range(3)]
    if cx+990/z > MIL-KEN: kanat(b)
    if cx < 1560 or t > t_kalk(): hoca_(b, t) if t < T_pen()+1.2 else None
    if t > son_adi()-1.: agabeyler(b, t)
    cocuklar(b, t); bagla(b, t); (ARA(b, t) if ARA else None); rahle(b); y_ = ln(t, kel('C04', 'önünde')-.2, kel('C04', 'önünde')+.45); y2 = ln((t-t_esme()) % .42, 0, .42) if t > t_esme()+.15 else 0
    [adlik(b, ad, (780, 1140, 1178)[i], 364, (MEH, MUS, MTF)[i], sm(t, adi(i)-.10, adi(i)+.55)*(1-sm(t, z_('C06')-.35, z_('C06')+.15)), 40 if YT[0] is None else 48) for i, ad in enumerate(('Mehmed', 'Musa', 'Mustafa')) if t < z_('C06')+.2 and adi(i) < 1e3 and not ANI]
    if v6():
        for i in (2, 4):                                                                   # C08: yalnız ikisinin adı yeniden belirir
            ad, x, y, w = RENK[i]; T_ = z_('C08'); u = sm(t, T_+.25+.12*(i == 4), T_+.75+.12*(i == 4))*(1-sm(t, t_esme()-.35, t_esme()+.05))
            if u > 0 and t > T_ and not KZ and not ANI: adlik(b, ad, x, y, (ISA, SUL, MUS, MTF, MEH)[i], u, 58, w)
        for i in (1, 0):                                                                   # C05: ağabeylerin adı söylenince çıkar, "dört kardeş"te dördü birden okunur
            ad, x, y, w = RENK[i]; q = ykel('C05', ad); u = sm(YT[0], q-.08, q+.42)*(1-sm(t, t_esme()-.35, t_esme()+.05))*(YT[0] < YZ['C08'][1]+4)
            if u > 0 and not KZ and not ANI: adlik(b, ad, x+(34, -30, 0, 0)[i], y-(118 if i < 2 else 0), (ISA, SUL, MUS, MTF, MEH)[i], u, 58, w)
    elif z_('C07') < t < z_('C08')+.6: [(b.isik(daire(x, 640 if y > 500 else y+230, 190, 330 if y > 500 else 240), (255, 214, 130), .26*sm(t, ren_t(i)-.1, ren_t(i)+.25)*(1-sm(t, ren_t(i)+1.0, ren_t(i)+1.7)), 60), adlik(b, ad, x, y, (ISA, SUL, MUS, MTF, MEH)[i], sm(t, ren_t(i)-.05, ren_t(i)+.45)*(1-sm(t, z_('C08')-.25, z_('C08')+.25)), 50, w)) for i, (ad, x, y, w) in enumerate(RENK)]
    [adlik(b, ad, x, 806, c, sm(t, kel('C05', ad)-.10, kel('C05', ad)+.5)*(1-sm(t, Z['C05'][1]+.2, Z['C05'][1]+.6)), 46, 140) for ad, x, c in (('Süleyman', 1800, SUL), ('İsa', 2010, ISA)) if not ANI and not v6()]
    if KZ and KZ_AD: ad, x, y, c, u = KZ_AD; adlik(b, ad, x, y, c, u, 58, 150)
    y3 = lerp(ln(t, t_cev(), t_vur()-.05)*.80, .0, sm(t, t_vur(), t_vur()+.22)) if t_cev() < t < t_vur()+.25 else 0
    if t >= t_kon(): kitap(b, RX_, RY_-2, 1.0, 0, 1, max(y_ if y_ < 1 else 0, y2, y3))
    hm, hs = uzanan('mehmed', t), uzanan('musa', t)
    if hm > 0: lx = 960+106*math.cos(math.pi*max(y3, .02)) if t < t_vur() else 890; g_ = sm(t, t_vur()-.05, t_vur()+.3); b.kat(min(1., hm/.16)); kol(b, [(826, 646), (lerp(862, lerp(898, 868, g_), hm), lerp(700, lerp(752, 716, g_), hm)), (lerp(872, lerp(lx, 900, g_), hm), lerp(706, lerp(712-46*math.sin(math.pi*y3), 744, g_), hm))], 58, 42, KIM['mehmed']['kaf'], h=92, ten=KIM['mehmed']['y']['ten'], els=1.5, tut=False); b.restore()
    if hs > 0: b.kat(min(1., hs/.16)); kol(b, [(1088, 650), (lerp(1056, 1072, hs), lerp(712, 716, hs)), (lerp(1100, 1012, hs), lerp(722, 742, hs))], 58, 42, KIM['musa']['kaf'], h=100, ten=KIM['musa']['y']['ten'], els=1.6, tut=False); b.restore()          # kol tek karede belirip kaybolmasın
    b.restore(); return cx, cy, z
def ani(b, u, kam=(960, 612, 2.0)):
    """İki çocuk, bir kitap: ders anı ağır çekimde. u: anının içinde geçen saniye."""
    global ANI
    ANI = kam
    try: c4(b, min(son_adi()+.55+.16*u, z_('C06')-.45))
    finally: ANI = None
def ani5(b, u, kam=(1600, 585, 1.0)):
    """Süleyman küçük Musa'nın kuşağını bağlıyor: ağır çekim anı (I07)."""
    global ANI
    ANI = kam
    try: c4(b, t_bag()-.15+.42*max(0, u-.9))
    finally: ANI = None
def tum_genis(): return skia.Path().addRect(skia.Rect.MakeLTRB(-900, -900, 3000, 2000))
def t_kon(): return T_oda()-.05
SICAK = isik_((.48, -.66, .58), (1.36, 1.02, .62), (.38, .30, .24), (.18, .11, .05), [(1850, 560, 260, 620, (.75, .50, .20)), (560, 150, 150, 330, (.8, .5, .2))], (1200, 260, 1700, ((255, 236, 170), (255, 186, 96), (170, 84, 40)), (0, .45, 1), .8), 1.04, parla=.7, ruz=.35)
def c4_isik(t):
    cx, cy, z = c4_kam(t); L = dict(SICAK); L['nok'] = [((x-cx)*z+960, (y-cy)*z+540, h*z, e*z, c) for x, y, h, e, c in SICAK['nok']]; return harman(L, D1L(t), sm(t, T_pen()+.7, T_pen()+1.75))
def ucus(b, t):
    """Atılan ferman: elden çıkar, döne döne kitap olur, rahleye konar."""
    A, B = t_at(), t_kon()
    if t >= B: return
    if t < A: k = sm(t, A-.55, A-.05); x, y, a = 700+10*k, lerp(980, 560, k), -.9+.5*k; u = 0; s = .62
    else: v = ln(t, A, B); x = lerp(710, RX_, sm(v)); y = lerp(560, RY_-2, v)-430*math.sin(math.pi*v)*(1-.35*v); a = lerp(-.4-6.283, 0, 1-(1-v)**1.6); u = sm(v, .35, .85); s = lerp(.62, 1., sm(v, .2, .9))*(1+.35*math.sin(math.pi*v))
    kitap(b, x, y, s, a, u, h=120)
# ---- D01: ova ve toz
def D1L(t): u = sm(t, T_pen()+1.6, z_('D02')-.6); v = sm(t, z_('D02')-.3, z_('D02')+1.6); A = isik_((.55, -.62, .56), (1.26, 1.02, .70), (.33, .31, .30), (.14, .10, .05), [], (1500, 240, 1600, ((255, 238, 180), (246, 196, 116), (150, 120, 96)), (0, .4, 1), .65), 1.0, ruz=.7); B = isik_((.62, -.55, .56), (1.10, .80, .48), (.30, .24, .22), (.13, .08, .04), [], (1700, 330, 1500, ((255, 206, 128), (214, 126, 62), (92, 56, 48)), (0, .4, 1), .85), 1.02, ruz=1.1); C_ = isik_((-.40, -.70, .56), (1.12, .92, .72), (.30, .28, .34), (.12, .08, .06), [], (960, 330, 1500, ((255, 216, 160), (226, 140, 104), (86, 76, 124)), (0, .42, 1), .75), 1.02, ruz=.6); return harman(harman(A, B, u), C_, v)
def _d1_gok(b):
    gok(b, 1500, -520, rgb('d8b070'), rgb('f2dda6'), 34, None, 16, tohum=31, ton=.06, kal=.5); [bulut(b, x, y, s, rgb('f4e6c4'), .7, tohum=i+320, ic=rgb('fff4da'), en=1.5, h=6) for i, (x, y, s) in enumerate(((300, 210, 1.1), (900, 150, .9), (1500, 250, 1.2)))]
    P = [(-440, 560), (100, 520), (640, 556), (1200, 510), (1700, 540), (2360, 520)]; q = tepe(b, P, rgb('a08a68'), h=8, kabH=16); tarla(b, q, P, 321, rgb('b09668'), rgb('8a8a70'), 11, 140, .8, .2)
def _d1_yer(b):
    P = [(-440, 700), (200, 676), (800, 700), (1400, 672), (1900, 694), (2360, 680)]; q = tepe(b, P, rgb('b08a4a'), h=16, kabH=24); tarla(b, q, P, 322, rgb('c09a54'), rgb('8f8a48'), 11, 190, .88, .24); yolcuk(b, [(-420, 960), (400, 900), (1000, 890), (1600, 900), (2340, 940)], (70, 70), rgb('dcc08a'), 26); ot(b, np.linspace(-380, 2300, 30)+30*np.sin(np.arange(30)*2.3), 1060, 1.4, rgb('8a7f3e'), 51)
EV = []
def _evler():
    r = _r(323); O = []
    for x0, y, n, o in ((150, 742, 4, .95), (560, 716, 4, .80), (930, 752, 5, 1.0), (1330, 720, 4, .84), (1680, 748, 4, .96)):
        for i in range(n): w = r.uniform(74, 104)*o; O.append((x0+(i-n/2)*82*o, y+r.uniform(-14, 14), w, r.uniform(90, 170)*o, (rgb('e2c795'), rgb('d69a6a'), rgb('ecdcb4'), rgb('c98a58'), rgb('d8b070'))[int(r.integers(5))], int(r.integers(3)) if i != 1 else 2+int(x0 > 900 and x0 < 1000), r.random()))
    return sorted(O, key=lambda q: q[1])
def ev(b, x, y, w, h, col, tip, e, q, t):
    """Kumaş ev; e 0→1: dikişi atar, düz beze iner."""
    k = 1-(1-e)**2; hh = h*(1-.90*k); ww = w*(1+.42*k); s = 6*k*math.sin(t*7+x); T = skia.Path()
    p = egri([(x-ww/2, y+6, 's'), (x-ww/2-10*k, y-hh*.5), (x-ww/2+8*k, y-hh+16*k, 's'), (x-ww*.15, y-hh+s+10*k), (x+ww*.2, y-hh-s-8*k), (x+ww/2-6*k, y-hh+12*k, 's'), (x+ww/2+12*k, y-hh*.45), (x+ww/2, y+6, 's')]) if k > 0 else dik(x-w/2, y-h, x+w/2, y+6, 3); b.parca(p, col, 'keten', 24, 16, 9, dokuH=.45)
    if k > .1: [b.kivrim([(x+ww*(.3*j-.3), y-hh), (x+ww*(.34*j-.32), y)], 13, 8*k, p) for j in range(3)]
    if k < .7: [b.parca(dik(x+dx*w-8, y-h*.62*(1-k), x+dx*w+8, y-h*.62*(1-k)+30*(1-k), 6), rgb('4a3040'), 'bez', 27, 4, -2, a=1-k) for dx in (-.24, .20)]
    b.save(); b.tasi(x+ww*.22*k*(1 if q > .5 else -1), y-hh+4*k); b.don(k*(.35 if q > .5 else -.35)); b.olc(1+.2*k, 1-.72*k); c = (rgb('a4482f'), rgb('3f6f7f'), rgb('b0582f'), rgb('5a7f8a'))[tip % 4]
    if tip in (0, 2): b.parca(yol([(-w*.6, 3), (0, -w*.42), (w*.6, 3)], True), c, 'kadife', 30, 12, 8)
    elif tip == 1: b.parca(egri([(-w*.48, 2, 's'), (-w*.44, -w*.34), (0, -w*.62), (w*.44, -w*.34), (w*.48, 2, 's')]), c, 'kadife', 30, 22, 15); [b.kivrim([(j*w*.34, -2), (j*w*.22, -w*.38), (0, -w*.6)], 8, 5) for j in (-1, 0, 1)]
    else: b.parca(dik(-w*.30, -w*1.05, w*.30, 4, 3), kar(col, KEMIK, .3), 'keten', 26, 14, 8, dokuH=.4); b.parca(yol([(-w*.40, -w*1.02), (0, -w*1.62), (w*.40, -w*1.02)], True), c, 'kadife', 31, 12, 8)
    b.restore()
    if 0 < e < 1:                                                                            # atan dikişler
        r = _r(324, int(x)+900); [T.addPath(egri([(x+r.uniform(-w*.5, w*.5), y-h*r.uniform(.2, 1)-60*e), (x+r.uniform(-w, w)*(1+e), y-h*r.uniform(.4, 1.3)-90*e)], False)) for _ in range(7)]; b.ip(T, KEMIK, 3, 1-e, 3, .6)
def toz_x(t): T = z_('D01'); return float(np.interp(t, [T+.2, T+1.9, T+4.1, T+5.2], [2380, 1560, 60, -700]))
def ev_an(x): T = z_('D01'); return float(np.interp(-(x+60), [-2380, -1560, -60, 700], [T+.2, T+1.9, T+4.1, T+5.2]))-.25
def _d1_toz(b):
    r = _r(325); O = []
    for i in range(30): u = i/29.; O.append((60+1750*u+r.uniform(-60, 60), 905-r.uniform(20, 90+210*min(1, u*2.2)), lerp(.42, 1.15, min(1, u*2.2))*r.uniform(.8, 1.15), i))
    for x, y, s, i in sorted(O, key=lambda q: q[1]): bulut(b, x, y, s, (rgb('b5703f'), rgb('cf8a4e'), rgb('94523a'))[i % 3], .90, tohum=i+330, ic=rgb('f0c080'), h=36+(i % 5)*3, en=1.0)
def _d1_toz2(b):
    r = _r(326); [bulut(b, 760+150*i+r.uniform(-30, 30), 800+r.uniform(-16, 22), r.uniform(.42, .66), (rgb('cf8a4e'), rgb('b5703f'))[i % 2], .92, tohum=i+390, ic=rgb('f0c080'), h=44, en=1.2) for i in range(11)]
def t_cad(): return z_('D02')-.55
CB, CT = (330, 812, 1.95), (1590, 812, 1.95)                                             # Bayezid'in ve Timur'un otağı
KAC = ((rgb('8a6a2e'), 0), (rgb('5f7f3f'), 1), (rgb('8a4a6a'), 2))
def kacak(b, x, y, s, yon, i, t, yur=1.):
    """Sırtında bohça, geriye bakarak kaçan bey."""
    c = (rgb('8a6a2e'), rgb('5f7f3f'), rgb('8a4a6a'), rgb('3f6a8a'), rgb('a0522d'))[i % 5]; yk = dict(sakal=(rgb('3a261a'), rgb('9a9286'), rgb('6a4326'))[i % 3], sakalt=('kisa', 'sivri', 'top')[i % 3], sboy=.5, ten=(rgb('d6a274'), rgb('c98f64'), rgb('e0b48c'))[i % 3], en=(1.1, .92, 1.)[i % 3], burun=(1., 1.4, 1.2)[i % 3], goz=1.15, bak=(-.8, 0), kas=.8, cat=-.4, agiz=.25, tohum=50+i)
    def arka(q): b.parca(daire(-92, -330, 62, 56), kar(c, KEMIK, .45), 'kece', 2, 30, 22); b.kordon(egri([(-120, -384), (-92, -400), (-60, -380)], False), KAHVE, 6, met=0)
    adam(b, x, y-10*abs(math.sin(t*9+i))*yur*s, s, yon, c, kusak=(HARDAL, KIREM, TURKU, KIZIL)[i % 4], yuzk=yk, baslik=(lambda q: sarik(q, -6, -76, 104, 72, KEMIK, kar(c, SIYAH, .2), tepeh=40, n=4, tohum=i+3)) if i % 2 else (lambda q: bork(q, False, kar(c, KEMIK, .3))), faz=t*9+i, yur=1.35*yur, egil=.16*yur, arka=arka, kol1=((-30, 66), (30, 40)), kol2=((44, 60), (90, 84)), t=t, tohum=i)
def mektup_an():
    a = kel('D02', 'istedi')-.75; c = kel('D02', 'vermedi'); return [(a, a+.62), (a+.95, a+1.45), (c-.62, c-.20), (c+.08, c+.42)]
def t_sap(): return mektup_an()[-1][1]
def mektup(b, x, y, a, s, k, h=90, tit=0.):
    """k 0 açık yaprak, 1 ikiye, 2 dörde katlı, 3 ok ucu. Ucu +x yönünde, (x,y) uçta."""
    b.save(); b.tasi(x, y); b.don(a+tit); b.olc(s); F = lambda *v: float(np.interp(k, [0, 1, 2, 3], v)); L, g, sv = F(150, 130, 140, 170), F(104, 58, 34, 21), F(0., .10, .45, 1.); p = egri([(0, -g*(1-sv), 's'), (0, g*(1-sv), 's'), (-L*.28*sv-1, g, 's'), (-L, g*(1-.45*sv), 's'), (-L*(1-.12*sv), 0, 's'), (-L, -g*(1-.45*sv), 's'), (-L*.28*sv-1, -g, 's')]); c = kar(rgb('f4e8c8'), rgb('cfd2d2'), max(0, k-2)); b.parca(p, c, 'keten' if k < 2.4 else 'atlas', h, 14, 9+4*k, dokuH=.4)
    b.save(); b.kirp(p)
    if k < 1.2: r = _r(326); T = skia.Path(); [(T.moveTo(-L*.86, y_), [T.lineTo(-L*.86+q, y_+r.uniform(-4, 4)) for q in range(10, int(L*.72), 10)]) for y_ in np.arange(-g*.68, g*.7, 22)]; b.ip(T, LACI, 3.6, 1-.6*k, 2., .4)
    b.boya(yol([(-L-5, 0), (5, 0), (5, g+5), (-L-5, g+5)], True), (90, 60, 40), .20*min(1, k), 2); b.restore(); b.kivrim([(-L, 0), (-L*.5, 0), (0, 0)], 9, 7*min(1, k)); b.kordon(p, KIZIL if k < 2.4 else rgb('8d9296'), 3.2, met=0); b.parca(daire(-L*.62, 0, F(13, 11, 9, 6)), KIZIL, 'atlas', h+14, 8, 7); b.restore()
EB, ET = (826, 476), (1102, 476)                                                         # elleri: mektubun durakları
def d2_kam(t):
    A = kel('D02', 'Timur')-.45; S_ = t_sap(); D = z_('D01'); K = [(D+.30, (960, 540, 1.)), (D+1.25, (1700, 612, 1.62)), (D+2.0, (1580, 606, 1.52)), (D+3.1, (1015, 552, 1.05)), (D+4.6, (985, 556, 1.10)), (z_('D02')+.1, (960, 540, 1.)), (z_('D02')+1.7, (1120, 590, 1.20)), (z_('D02')+3.0, (1130, 590, 1.22)), (kel('D02', 'kaçanlar')+.95, (800, 590, 1.22)), (A, (820, 588, 1.24)), (A+.9, (962, 560, 1.62)), (S_-.34, (962, 566, 1.70)), (S_+.10, (962, 846, 3.0)), (S_+.9, (964, 838, 3.4))]
    if t <= K[0][0]: return K[0][1]
    for (a, p), (c, q) in zip(K, K[1:]):
        if t < c: u = sm(t, a, c); return lerp(p[0], q[0], u), lerp(p[1], q[1], u), math.exp(lerp(math.log(p[2]), math.log(q[2]), u))
    return K[-1][1]
def etek(b, kay):
    """Mor örtünün ucu: koz() ile aynı ölçü, sol ucu (962, 868)."""
    F = lambda x, y: (962+(x+700)*.84+kay, 868+(y-6)*.84); p = egri([(*F(-700, 6), 's'), F(-676, -190), F(-628, -350), F(-560, -520), (*F(200, -900), 's'), (*F(400, 10), 's'), F(-300, 24), F(-520, 20)]); b.parca(p, rgb('6e2a5c'), 'kadife', 40, 120, 70, pay=8, ton=('r', *F(-100, -800), 588, rgb('a04a7a'))); [b.kivrim([F(x, y) for x, y in q], 70, 60, p) for q in ([(-470, -680), (-580, -400), (-650, -20)], [(-340, -800), (-420, -500), (-560, 0)], [(-240, -770), (-270, -420), (-360, 10)])]; K = [F(-694, -26)]+[F(q, -8+10*math.sin(i*1.3)) for i, q in enumerate(range(-600, 260, 80))]; b.kordon(egri(K, False), ALTIN, 9, h=5); b.kordon(egri([(x, y-24) for x, y in K], False), ALTIN, 6, h=4); sacak(b, K, ALTIN, 26, 50, 7)
def d1(b, t):
    """Ova: şehir, toz, atlı; sonra iki otağ ve mektup. t=0: sakin hâli."""
    cx, cy, z = d2_kam(t); T = z_('D01'); tc = t_cad(); xd = toz_x(t); b.save(); kamera(b, cx, cy, z); bas(b, 'd1gok', _d1_gok, pay=430); bas(b, 'd1yer', _d1_yer, pay=430); ks = sm(t, tc+.1, tc+1.2); sa = 1-sm(t, tc+.2, tc+1.5)
    for x, y, w, h, c, tip, q in _EVL:
        th = ev_an(x); e = ln(t, th, th+.70)
        if ks < 1: b.save(); b.tasi(x, y); b.olc(1, 1-.98*ks); b.tasi(-x, -y); ev(b, x, y, w, h, c, tip, e, q, t); b.restore()
    # toz evlerin üstünden geçer, Timur tozun önünde ağır ağır yürür
    if T < t < tc+1.6: inc = 1-.22*sm(t, T+2.4, T+4.6); bas(b, 'd1toz', _d1_toz, x=xd, y=14*math.sin(t*1.3), a=.92*sa*inc, pay=430)
    g = ln(t, T-.6, tc+.4); X = lerp(2290, 1500, g**.6)
    if T-.2 < t < tc+1.0:                                                                 # arkasındaki atlılar tozun içinden belirir
        import s_d; b.kat(1-sm(t, tc-.35, tc+.45))
        for i in range(9): xi = X-520+165*i+lerp(1100, 0, sm(t, T+.2+.12*i, T+3.2)); s_d.suvari(b, xi, 742+9*(i % 3), .60, -1, t*6+i, .8*sa, 0, 0, t, i % 3) if xi < 2350 and t < tc+.45 else None
        b.restore()
    if T-.6 < t < tc+1.0: bas(b, 'd1toz2', _d1_toz2, x=lerp(1500, 0, g**.6), y=9*math.sin(t*1.1+1), a=.95*sa, pay=430)      # kadraj dışından girer; ortada belirmez
    if T-.6 < t < tc+1.0: b.kat(1-sm(t, tc+.5, tc+.95)); b.save(); b.tasi(X, 886); b.olc(-1.02, 1.02); at(b, 0, 0, 1, 1, (2420-X)*.017, col=rgb('5a4a48'), yele=SIYAH, yur=.8, ortu=rgb('24405a'), t=t, tohum=8, dizgin=ALTIN); K = KIM['timur']; binici(b, dict(K['y'], bak=(.6, .05), kas=.1, goz=.78*kirp_goz(t, 127.9, 129.8)), bork, kaf=K['kaf'], kusak=K['kusak'], kurk=K['kurk'], pelerin=rgb('3a2a3a'), ruz=1.2, faz=(2420-X)*.017, t=t); b.restore(); b.restore()
    if T+.4 < t < tc+.9:
        for i in range(7): u = (t*.9+i*.143) % 1; bulut(b, X+90+330*u, 925-60*u, .20+.34*u, rgb('dcae72'), .7*(1-u)*sm(u, 0, .18)*sa*sm(t, T+.4, T+.9)*(1-sm(t, tc+.35, tc+.88)), tohum=i+350, ic=rgb('f3d8a4'), h=70)
    if t > tc:
        for (x, y, s), c, i in ((CB, KIZIL, 1), (CT, rgb('1d4650'), 2)):
            k = yay(t, tc+.12*i, tc+.85+.12*i, 1.2)
            if k > .02: b.save(); b.tasi(x, y); b.olc(1+.5*(1-min(1, k)), k); cadir(b, 0, 0, s, c, .55, i, ALTIN if i == 1 else rgb('d8dce0')); b.restore()
        A = kel('D02', 'Timur')-.45; M = mektup_an(); of = [sm(t, M[1][1], M[1][1]+.3)+sm(t, M[2][0], M[2][0]+.2)*0, sm(t, M[0][1]+.05, M[0][1]+.35)]
        # iki hükümdar otağın yanından çıkar
        u1, u2 = sm(t, tc+.9, tc+1.9), sm(t, tc+.9, tc+1.9)
        def sal(q0): return math.sin(math.pi*ln(t, q0-.28, q0+.22))                            # atış
        kb = max(sal(M[1][0]), sal(M[3][0]-.02)); kt = max(sal(M[0][0]), sal(M[2][0])); o2 = max(of[1]*.7, sm(t, kel('D02', 'vermedi')-.3, kel('D02', 'vermedi')))
        def dikil(x, y, k): b.tasi(x, y); b.olc(1+.35*(1-min(1, k)), max(.02, k)); b.tasi(-x, -y)          # otağ gibi yerden kabarır
        kd = yay(t, tc+.62, tc+1.15, 1.1)
        def ikisi():
            b.save(); dikil(lerp(360, 640, u1), 874, kd); boydan(b, 'bayezid', lerp(360, 640, u1), 874, .97, 1, ifade=dict(bak=(.85, .1-.5*(0 < t-M[0][0] < .3)), cat=1.1*o2, kas=.2-.3*o2, goz=(1.+.12*o2)*kirp_goz(t, 133.0, 135.4, 137.1), agiz=konus(t, kel('D02', 'vermedi')-.25, kel('D02', 'vermedi')+.35)), faz=t*6, yur=.8*(0 < u1 < 1), kol1=((-34, 74), (22, 128)), kol2=tuple(tuple(lerp(p, q, sm(t, A-.1, A+.35)) for p, q in zip(P, Q)) for P, Q in zip(((40, 74), (60, 132)), ((lerp(52, 60, kb), lerp(52, 6, kb)), (lerp(108, 128, kb), lerp(-6, -66, kb))))), t=t, bas=.04*math.sin(t*1.3)); b.restore()
            b.save(); dikil(lerp(1560, 1288, u2), 876, kd); boydan(b, 'timur', lerp(1560, 1288, u2), 876, .96, -1, ifade=dict(bak=(.85, .1), cat=.4+.7*of[0], kas=.1, goz=(.8+.1*of[0])*kirp_goz(t, 132.6, 134.9, 138.5), agiz=konus(t, kel('D02', 'geri')-.2, kel('D02', 'istedi')+.3)), faz=t*6, yur=.8*(0 < u2 < 1), kol1=((-34, 74), (22, 128)), kol2=tuple(tuple(lerp(p, q, sm(t, A-.1, A+.35)) for p, q in zip(P, Q)) for P, Q in zip(((40, 74), (60, 132)), ((lerp(52, 60, kt), lerp(52, 6, kt)), (lerp(104, 124, kt), lerp(-6, -66, kt))))), t=t, bas=.03*math.sin(t*1.1+1)); b.restore()
        # kaçanlar: hepsi Timur'un yanından Bayezid'e koşar; varınca onun arkasına geçer
        for i in range(3):
            t0 = z_('D02')+.02+.34*i; u = ln(t, t0, t0+1.75)
            if u > 0: x = lerp(1440, 250+82*i, u); b.save(); dikil(x, 846+8*i, ln(u, 0, .13)); kacak(b, x, 846+8*i, .60, -1 if u < 1 else 1, i, t, float(u < 1)); b.restore()
        for i in range(2):
            t0 = kel('D02', 'kaçanlar')-.35+.36*i; u = ln(t, t0, t0+1.6)
            if u > 0: x = lerp(1440, 496+66*i, u); b.save(); dikil(x, 850+8*i, ln(u, 0, .13)); kacak(b, x, 850+8*i, .60, -1 if u < 1 else 1, i+3, t, float(u < 1)); b.restore()
        ikisi() if kd > .02 else None; S_ = t_sap(); (etek(b, 760*(1-sm(t, S_-.42, S_-.02))) if t > S_-.45 else None)
        if t > M[0][0]-.6:
            i = max([j for j in range(4) if t >= M[j][0]] or [-1])
            if i < 0: _orta(b, ET, -1, math.pi+.25, .55*sm(t, M[0][0]-.6, M[0][0]-.32)+.004, 0)
            elif t < M[i][1]:
                v = ln(t, *M[i])
                if i < 3: p, q, dp = (ET, EB, -1) if i % 2 == 0 else (EB, ET, 1); a = (math.pi if i % 2 == 0 else 0)+(1 if i % 2 == 0 else -1)*(.55*math.cos(math.pi*v)); _orta(b, (lerp(p[0]+dp*YM, q[0]-dp*YM, v), lerp(p[1], q[1], v)-86*math.sin(math.pi*v)), 0, a, .62, i+.35*v)
                else: x, y = lerp(EB[0]+YM+38, 962, v), lerp(EB[1]-30, 872, v*v)-70*math.sin(math.pi*v)*(1-v); a = lerp(-.7, 1.62, sm(v, 0, .8)); mektup(b, x, y, a, lerp(.62, .56, v), lerp(2.4, 3., sm(v, 0, .5)))
            elif i < 3: p, d = (EB, 1) if i % 2 == 0 else (ET, -1); kk = lerp(i+.35, i+1., sm(t, M[i][1], M[i][1]+.25)); a0 = (math.pi-.55 if i % 2 == 0 else .55); a1 = (-.55 if i == 0 else math.pi+.55 if i == 1 else -.7); _orta(b, p, d, lerp(a0, a1, sm(t, max(M[i][1], M[i+1][0]-.34), M[i+1][0])), .60, kk)          # elde katlanır, öbür yana çevrilir
            else: ok_sapli(b, 962, 872, t-S_)
        for j in range(5):
            q = t-S_-.02*j
            if 0 < q < .7: bulut(b, 962+(j-2)*(16+70*q), 878-6*j*0-30*q, .05+.12*q, rgb('e0c088'), .8*(1-q/.7), tohum=j+340, h=60)
    b.restore(); return cx, cy, z
YM = 40                                                                                    # mektubun ortası elin bu kadar dışında: kenarından tutulur
def _orta(b, p, d, a, s, k): L = float(np.interp(k, [0, 1, 2, 3], (150, 130, 140, 170)))*s*.5; mektup(b, p[0]+d*YM+L*math.cos(a), p[1]-8+L*math.sin(a), a, s, k)
def ok_sapli(b, x, y, q): mektup(b, x, y, 1.62, .56, 3., 96, .16*math.exp(-max(0, q)*5)*math.sin(q*46))
_EVL = _evler()
def sahne(t, S):
    b = Bez(S); T = T_oda(); v = sm(t, t_at()-.02, T-.10)
    if t < T:
        b.save(); b.tasi(0, 1240*v); s_c.c2(b, t); b.restore(); L = s_c.c2_isik(t); k = sm(t, t_at()-.5, t_at()-.05)
        ia = k*(1-sm(t, t_at()+.25, t_at()+.7)); b.save(); b.tasi(0, 1240*v); (kol(b, [(560, 1090), (640, 930+300*(1-ia)), (696, 640+500*(1-ia))], 138, 88, KIM['bayezid']['kaf'], h=96, ten=KIM['bayezid']['y']['ten'], els=2.6, a=-1.35) if ia > 0 else None); b.restore()
        if v > 0: b.save(); b.tasi(0, -1240*(1-v)); b.kirp(dik(-400, -400, W+400, 1240)); c4(b, t); b.restore(); b.kordon(yol([(-40, 1240*v), (W+40, 1240*v)]), ALTIN, 13*(v < 1)+.1, h=8)
        ucus(b, t); return b, harman(L, c4_isik(t), sm(v, .2, .9)), None
    if t < T_pen()+1.75:
        c4(b, t); L = c4_isik(t); q = t-t_kon(); e = 152.43
        if YT[0] is not None and e-.02 < t < e+1.2: L = dict(L, esin=(t-e+143.39, sm(t, e, e+1.2)))                 # yeni kurgu burada eski saati 9 sn atlar: rüzgâr sıçramasın
        return b, L, (halka(S, 960, 760, 40+900*q, 9*math.exp(-q*5)) if 0 < q < .7 else None)
    d1(b, t); q = t-t_sap(); return b, D1L(t), (halka(S, 960, 600, 60+1300*q, 12*math.exp(-q*4)) if 0 < q < .8 else None)
kare = kareci(sahne)
# ---- D03'ün başı: ok, örtünün eteğini yere mıhlamış
def koz_basi(b, t):
    import s_d
    T = s_d.T_k(); u = sm(t, T-.05, T+1.35); z = math.exp(math.log(3.4)*(1-u)); X0, Y0 = 702., 967.; v = sm(t, s_d.T_k(), s_d.T_hi()+.6); ix, iy, iz = lerp(1000, 960, v), lerp(560, 540, v), lerp(1.10, 1.0, v); sx, sy = (X0-2-ix)*iz+960, (Y0-30-iy)*iz+540; b.save(); kamera(b, lerp(sx, 960, u), lerp(sy, 540, u), z/lerp(iz, 1., u)); s_d.koz(b, t); kamera(b, ix, iy, iz); q = t-t_sap(); c = ln(t, s_d.T_hi()-.45, s_d.T_hi()-.02)
    if c < 1: b.save(); b.tasi(-190*c, -420*c+680*c*c); b.tasi(X0, Y0+2); b.don(-3.6*c); b.olc(1.+.35*sm(t, T+.3, T+1.3)); ok_sapli(b, 0, 0, q); b.restore()
    b.restore()
def koz_acilis(t, S):
    """s_d.sahne'nin ilk parçası: T_k'dan Hindistan'a kadar."""
    import s_d
    T = s_d.T_k(); g = Bez(S); koz_basi(g, t); u = ln(t, T-.02, T+.16)
    if u < 1: f = Bez(S); d1(f, t); f.koy(g.resim(), 0, 0, S, u); return f, harman(D1L(t), s_d.KOZ, u), None
    return g, s_d.KOZ, None
def olay():
    M = mektup_an(); return [(t_at(), 'kumas_atilir', .5, .5), (t_kon(), 'kitap_konar', .6, .4), (kel('C04', 'önünde')-.2, 'sayfa_cevrilir', .5, .6)]+[(t_kalk()+.15, 'ayak_kosu', .4, 1.), (t_bag()+.8, 'kumas_bag', .4, .6), (t_esme(), 'ruzgar', .7, 6.5), (t_esme()+.2, 'sayfa_cevrilir', .5, 1.5), (z_('D01')+.4, 'nal_yavas', .5, 4.)]+[(z_('D01')+.9+.72*i, 'kumas_coker', .6, .7) for i in range(5)]+[(t_cad()+.1, 'cadir_acilir', .6, .9), (z_('D02')+.1, 'ayak_kosu', .4, 2.4), (kel('D02', 'kaçanlar')-.3, 'ayak_kosu', .4, 2.)]+[(m[0], 'kagit_ucar', .5, .5) for m in M]+[(t_sap(), 'ok_saplanir', .9, .5)]

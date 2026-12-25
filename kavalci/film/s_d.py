"""D: son sayfa ve büyük oyun."""
from ortak import *; from ortak import _yol
PARS = 'F0DDB0'
NOT = ['Notandum miraculum valde rarum quod accidit in opido', 'Hamelen anno domini M CC LXXXIIII ipso die Johannis et', 'Pauli. quidam adolescens de XXX annis pulcher et omnino', 'bene vestitus erat. Omnes eum in persona videntes etiam', 'vestitum eius admirabantur. intravit per pontem et Wesere', 'portam. Et omnes pueri fere in numero CXXX eum sequebantur']
@bellek
def _satirlar(tohum, w, n, a=150):
    """okunmayan sık el yazısı (kitabın öteki sayfaları)"""
    v = Vit(w, n*34); r = R_(tohum)
    for i in range(n):
        x = 0.; W_ = w*(1 if i < n-1 else .6)
        while x < W_-30:
            g = r.uniform(24, 90); P_ = []; k = int(g/9)
            for j in range(k*2): P_.append((x+j*4.5, i*34+24-(13 if j % 2 else 0)-r.choice((0, 0, 0, 9))*(j % 2)))
            v.cz(egri(P_, False, .7), 3.6, .7, .7, a=a) if len(P_) > 2 else None; x += g+14
    return v.levha()
def _sayfa(v, x, y, w, h, tohum, renk=PARS, yazili=True, al=1.):
    v.cam(egri([(x, y+6), (x+w*.5, y-6), (x+w, y+6), (x+w+4, y+h*.5), (x+w, y+h), (x+w*.5, y+h+8), (x, y+h), (x-4, y+h*.5)], True, .2), renk, 9, tohum, oyna=.05)
    if yazili:
        for j in (0, 1): v.koy(_satirlar(tohum % 5*2+j, round(w*.40), 18), x+w*(.07+.47*j), y+60)
T1, T2, T3, T4 = B['D'], Z['D02'][0]-.4, Z['D03'][0]-.4, Z['D04'][0]-.4
def D1(t):
    """yapraklar sağdan sola akar gibi geçer (kamera sağa); sonuncuda durur"""
    v = Vit(); v.koy(gokyuzu(51, 2100, 1120, ZUMRUT, 1, 60), -40-6*(t-T1), -10); v.kur = 9; u = ara_(t, T1+.2, sz('D01', 'sayfasına')); P_ = 1010; n = 15; s = 1-(1-u)**2.4; X0 = s*n*P_; kay = 9*max(0, t-sz('D01', 'sayfasına'))
    for i in range(n+1):
        x = 440+i*P_-X0-kay
        if -1000 < x < 1960: 
            for q in range(5, 0, -1): v.cam(kutu(x+q*7, 126+q*5, 960, 850), ton(PARS, .80+.03*(5-q)), 4, q, oyna=.02)
            _sayfa(v, x, 120, 960, 850, i, ton(PARS, 1-.012*(i % 4)), i < n)
    x = 440+n*P_-X0-kay
    if x < 1950:
        v.koy(_satirlar(9, 384, 11), x+67, 180); v.koy(_satirlar(8, 384, 9), x+67+451, 180); a = [sz('D01', 'birkaç')-.25+i*.13 for i in range(6)]; es = sz('D01', 'daha')-.1
        for i, L in enumerate(NOT):
            k = yumusak(t, a[i], a[i]+.4); e = yumusak(t, es, es+.8)*(1-yumusak(t, Z['D01'][1]-.1, Z['D01'][1]+.5))
            if k > 0: 
                if e > 0: yazi(v, L, x+48-10*e, 700+i*46-9*e, 33, R('8A5A2A'), 'fr', orta=False, al=.55*e)
                yazi(v, L, x+48, 700+i*46, 33, R('1A0F0A'), 'fr', orta=False, al=k)
        z = yumusak(t, a[0]-.2, a[-1]+.8); 
    else: z = 0.
    if x < 1950:
        with v.yer(KX+4, KY-8, .92): 
            m = kutu(-130, -340, 268, 420)
            kk = yumusak(t, sz('D01', 'sayfasına')-.6, sz('D01', 'sayfasına'))
            if kk > 0:
                with v.kat(kk): v.cam(m, KOBALT, 10, 6); bezekli(v, m, .4); inci(v, kutu(-116, -326, 240, 392), 6); kiz(v)
    hz = abs(P_*n*(1-(1-min(1, u+.004))**2.4-(1-(1-max(0, u-.004))**2.4))/.008/(sz('D01', 'sayfasına')-T1-.2)/30*.4) if 0 < u < 1 else 0; nn = int(hz*OLC)|1
    iy = [(x+480, 860, 420, .5*yumusak(t, sz('D01', 'birkaç')-.3, sz('D01', 'birkaç')+.6)), (960, 480, 700, .2), sagdan(t)]
    return dict(v=v, kay=6*(t-T1), odak=iy, E=1.05, son=(lambda im: cv2.blur(im, (nn, 1))) if nn > 2 else None)
def D2(t):
    """gün, kapı, sayı: üç söz yanar"""
    v = Vit(); u = t-T2; kay = 14*(u-3.5); v.kur = 9; v.cam(kutu(-20, -20, 1960, 1130), PARS, 0, 2, oyna=.05); bz = 118; S_ = [(0, 'ipso die Johannis et Pauli'), (1, 'per pontem et Wesere portam'), (2, 'pueri fere in numero CXXX')]
    an = (sz('D02', 'gün'), sz('D02', 'kapı'), sz('D02', 'sayı')); lab = ('26 HAZİRAN', 'BATI KAPISI', '130 ÇOCUK'); ke = (('ipso die ', 'Johannis et Pauli', YAKUT), ('per pontem et ', 'Wesere portam', ZUMRUT), ('pueri fere in numero ', 'CXXX', KOBALT))
    for i, s in S_:
        y = 330+i*270; x = 470-kay; k = yumusak(t, an[i]-.1, an[i]+.25); on, vu, c = ke[i]; w0 = _yol(on, bz, 'fr')[1]; w1 = _yol(vu, bz, 'fr')[1]
        if k > 0:
            q = egri([(x+w0-26, y-104), (x+w0+w1*.5, y-112), (x+w0+w1+24, y-104), (x+w0+w1+34, y-36), (x+w0+w1+24, y+34), (x+w0+w1*.5, y+42), (x+w0-26, y+34), (x+w0-34, y-36)], True, .4)
            with v.kat(k): v.cam(q, c, 10, 3+i); bezekli(v, q, .4)
        yazi(v, on, x, y, bz, R('24140C'), 'fr', orta=False); q_, _ = _yol(vu, bz, 'fr'); p = skia.Path(q_); p.offset(x+w0, y); v.C.drawPath(p, skia.Paint(AntiAlias=True, Color=R(karis('24140C', 'FFF6DC', k))))
        if k > 0: yazi(v, lab[i], x+w0+w1*.5, y+104, 50, R('5A2414'), 'cz', al=k)
    with v.yer(KX+4-kay*.0, KY-8, .92): m = kutu(-130, -340, 268, 420); v.cam(m, KOBALT, 10, 6); bezekli(v, m, .4); inci(v, kutu(-116, -326, 240, 392), 6); kiz(v)
    return dict(v=v, kay=kay, odak=[(1000, 200+270*sum(t > a for a in an), 380, .35), sagdan(t)], E=1.05)
def D3(t):
    """satır köprü olur"""
    v = Vit(); u = t-T3; kay = 16*(u-3.3); m = yumusak(t, T3+.1, T3+1.7); bz = 150; S_ = 'per pontem et Wesere portam'; w = _yol(S_, bz, 'fr')[1]; y = 640
    v.koy(gokyuzu(4, 2600, 1120, KOBALT, 1, 100), -kay*.4-100, -10)
    if m < 1:
        with v.kat(1-m): v.cam(kutu(-20, -20, 1960, 1130), PARS, 0, 2, oyna=.05)
    v.kur = 9; gx = 1500-kay
    def kapi():
        for x0, h, r in ((gx-20, 560, KEHRI), (gx+290, 560, KEHRI)): 
            for j in range(7): v.cam(kutu(x0-60, 740-(j+1)*70, 120, 70), (r, SARI)[j % 2], 8, 100+j+int(x0) % 7)
            v.cam(cok([(x0-82, 252), (x0, 90), (x0+82, 252)]), YAKUT, 9, 120)
        for j in range(3): v.cam(kutu(gx+40+j*64, 320, 64, 110), (SUT, AK)[j % 2], 8, 130+j)
        v.cam(kemer(gx+46, 740, 178, 300), '1A1008', 10, 131); v.cam(kemer(gx+66, 740, 138, 272), SARI, 7, 132)
        v.koy(sokak(3, 1600, 742), gx+350, 0)
    if m > 0:
        with v.kat(m): kapi()
    # su
    for i in range(9):
        for j in range(5): x = -140+i*260+(j % 2)*130-kay*(1+j*.05)+18*math.sin(t*1.4+j+i); yy = 860+j*52; v.cam(egri([(x, yy), (x+70, yy-26), (x+140, yy), (x+210, yy+20), (x+270, yy), (x+270, yy+60), (x, yy+60)], True, .5), (GOK, KOBALT, TURKU, ton(GOK, .85))[(i+j) % 4], 7, i*7+j) if m > .02 and yy+80 > 0 else None
    # köprünün kemerleri harflerin altından büyür
    for i in range(5):
        x0 = -60+i*330-kay; H_ = 210*esnek(ara_(t, T3+.4+i*.16, T3+1.3+i*.16)); 
        if H_ > 4:
            v.cam(cok([(x0, y+24), (x0+330, y+24), (x0+330, y+24+H_), (x0+290, y+24+H_), (x0+165, y+24+H_*.42), (x0+40, y+24+H_), (x0, y+24+H_)]), (KEHRI, 'B98A4A')[i % 2], 9, 60+i)
            for k in range(3): v.cz(egri([(x0+30+k*110, y+30), (x0+36+k*110, y+24+H_*.36)]), 4, a=150)
    v.cam(kutu(-60-kay, y+4, 1660, 34), SARI, 9, 5); x = 60-kay; q_ = skia.Path(_yol(S_, bz, 'fr')[0]); q_.offset(x, y-4)
    if m > 0: v.C.drawPath(q_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=13*m, StrokeJoin=skia.Paint.kRound_Join, Color=R('050506')))
    v.C.drawPath(q_, skia.Paint(AntiAlias=True, Color=R(karis('24140C', 'FFE9A8', m))))
    a = Z['D03'][0]+1.6; px = kar(-160, gx+130, ara_(t, a-1.2, Z['D03'][1]+.45)); v.kur = 10
    with v.icinde(kutu(-100, 0, gx+138+100, 1100)):
        with v.yer(px, y-6, .56): kavalci(v, t, yuru=t*5.2, ac=.3)
    v.kur = 9
    with v.yer(KX, KY+66, .92): v.cam(kutu(-90, -6, 180, 200), 'B98A4A', 10, 9); kiz(v)
    return dict(v=v, kay=kay, odak=[(1560, 420, 420, .45*m), sagdan(t)], E=1.15)
def D4(t):
    """gümüş kaval: kasaba üstünde kayar"""
    v = Vit(); u = t-T4; v.koy(gokyuzu(61, 2300, 1120, GECE, 1, 70, (GECE, KOBALT, ton(GECE, 1.4), ton(KOBALT, .7))), -60-u*20, -10); v.kur = 11
    y0, y1 = 330, 750; q = kutu(-40, y0, 1840, y1-y0); v.cam(q, 'DCE8F0', 14, 3, oyna=.03); s = Vit(1920, 1080); s.koy(sokak(1, 5200, 742), -200-u*330, 0); s.koy(yer_(5, 5200), -200-u*330, 0); L = s.levha()
    with v.icinde(q):
        n = 34                                                       # silindir yansıması: ince yatay dilimler
        for i in range(n):
            a = (i+.5)/n; f = math.asin(2*a-1)/math.pi+.5; sy = 260+f*640; h = (y1-y0)/n+1; al = .80*(math.sin(math.pi*a))**.55; bk = 26*math.sin(a*9+u*3); src = skia.Rect(0, sy*OLC, 1920*OLC, (sy+640/n)*OLC); dst = skia.Rect.MakeXYWH(-40+bk, y0+(y1-y0)*i/n, 1840, h); P_ = skia.Paint(Alpha=int(255*al), BlendMode=skia.BlendMode.kMultiply); v.C.drawImageRect(L.C, src, dst, skia.SamplingOptions(skia.FilterMode.kLinear), P_)
        v.C.drawRect(skia.Rect(-40, y0+44, 1900, y0+92), skia.Paint(AntiAlias=True, Color=R('FFFFFF', 150))); v.golge(q, (0, y1+10), (0, y1-130), 190); v.golge(q, (0, y0-10), (0, y0+40), 130)
    for x in (300, 760, 1220): v.cam(kutu(x-22, y0-16, 44, y1-y0+32), SARI, 11, 7+x)
    v.cam(egri([(1780, y0-30), (1830, y0-50), (1870, 540), (1830, y1+50), (1780, y1+30)], True), SARI, 13, 8); [v.cam(egri([(1850, 540), (1900, 540+s_*60), (2010, 540+s_*330), (2100, 540+s_*320), (2060, 540+s_*60)], True), 'D5E6F0', 13, 9+s_) for s_ in (-1, 1)]
    ds = [530, 990, 1450]; n_ = [T4+.5+i*.52 for i in range(9)]
    for i, x in enumerate(ds): v.boya(elips(x, 505, 52, 46), 250)
    for i, x in enumerate(ds):                                        # parmaklar deliklere basar
        b = .5+.5*math.sin(t*5.2+i*2.1); y = kar(505, 330, ss(b)); v.cam(uzuv([(x-120, -120), (x-50, y-230), (x, y)], [150, 138, 104], 10), TEN, 12, 20+i, oyna=.05); v.cam(egri([(x-30, y+16), (x-34, y-26), (x, y-44), (x+34, y-22), (x+32, y+18), (x, y+36)], True), karis(TEN, AK, .5), 6, 24+i, oyna=.03); v.cz(egri([(x-100, y-190), (x-50, y-206), (x-2, y-176)]), 6); v.cam(uzuv([(x-140, -140), (x-96, 20)], [190, 176], 3), (YAKUT, ZUMRUT, YAKUT)[i], 12, 27+i)
    for i, a in enumerate(n_):
        q_ = t-a
        if 0 < q_ < 1.4: v.cam(elips(1840+q_*260, 540-(90+i % 3*70)*q_+(i % 2)*80, 30*min(1, q_*5), 34*min(1, q_*5)), COC[i % 10][0], 9, 40+i)
    with v.yer(KX-20, KY+176, .62): kiz(v, renk='DCE8F0', kur=11)
    return dict(v=v, kay=u*20, odak=[(960, 430, 700, .3), (1920, 540, 420, .5)], E=1.12)
# ---- büyük oyun
TM = AN['meydan']; N1, N2 = NOTA['oyun1'], NOTA['oyun2']; TR = Z['D08'][1]-.15
KOC = [(336, 868, 1.0, 0, dict(kol=(1.9, -2.2), bacak=(.5, -.4), diz=(.2, .7))), (446, 1000, 1.1, 1, dict(kol=(.9, 1.2), bacak=(.1, -.1))), (560, 850, .96, 2, dict(kol=(-1.2, 2.4), bacak=(.7, -.5), diz=(0, .9))), (676, 1004, 1.1, 3, dict(kol=(-.6, -.9), bacak=(-.2, .3))), (782, 862, .98, 4, dict(kol=(2.6, -2.6), bacak=(.3, -.3))), (892, 1000, 1.08, 5, dict(kol=(-1.4, 1.3), bacak=(.0, .1))), (990, 852, .95, 6, dict(kol=(.4, 2.2), bacak=(-.5, .5), diz=(-.2, .5))), (1092, 992, 1.06, 7, dict(kol=(1.2, -.3), bacak=(.2, -.2))), (1180, 848, .94, 8, dict(kol=(-2.1, .6), bacak=(.4, -.1), diz=(.3, 0)))]
R9 = [GOK, 'C85A8A', SARI, MOR, KIZIL, TURKU, YOSUN, KEHRI, 'E8E05A']; R9B = [YAKUT, KOBALT, ZUMRUT, SARI, GOK, VISNE, MOR, ZUMRUT, KOBALT]; SAC9 = [KEHRI, '5A3418', '7A4A26', SARI, '3A2414', KEHRI, '5A3418', SARI, '7A4A26']
def oyun_ani(t, i):
    """i. çocuğun gitmişliği 0..1"""
    if t < TR: return yumusak(t, N1[i]+.05, N1[i]+1.75)
    if t < N2[0]-.1: return 1-yumusak(t, TR+i*.03, TR+.45+i*.03)
    return yumusak(t, N2[i]+.02, N2[i]+.72)
def cocuklar(v, t, isikli=None):
    dur = yumusak(t, TM+3.1, TM+3.9); v.kur = 9
    for x, y, s, i, P_ in sorted(KOC, key=lambda q: q[1]):
        g = oyun_ani(t, i); f = t*(4.2+i*.37)+i; o = (1-dur); d = {k: tuple(a*(1-dur*.72)+(.35*math.sin(f+j*pi))*o for j, a in enumerate(q)) if k != 'diz' else tuple(a*o for a in q) for k, q in P_.items()}; zp = -abs(math.sin(f))*34*o*(i % 3 != 1); kw = dict(tohum=i+2, etek=i % 2 == 1, sacb='uzun' if i % 2 else 'kase', egil=.05*math.sin(f)*o, **d)
        with v.yer(x, y+zp, s):
            if g > 0: ac_ = 1. if t > TR-.5 else yumusak(t, N1[9]+.9, Z['D07'][0]+.6); cocuk(v, t, bos=karis(karis(R9[i], '8E948C', .72), karis(AK, SUT, .3), ac_), **kw)
            if g < 1:
                with v.kat(1-g): cocuk(v, t, R9[i], R9B[i], SAC9[i], goz=(kar(.2 if i % 2 else -.2, .8, dur), 0), gulus='gul' if dur < .5 else ('sas' if i % 3 == 0 else 'gul'), bas=.06*dur, **kw)
def elbise(t):
    """on iki şeridin rengi: giden çocukların rengi eklenir"""
    c = list(CIZGI*3); yer = [1, 4, 7, 10, 3, 8, 5, 11, 0]
    for i in range(9): g = oyun_ani(t, i); c[yer[i]] = karis(c[yer[i]], R9[i], g)
    return c
def kus(v, x, y, s, t, renk, rot=0.):
    """camdan kuş"""
    k = math.sin(t*15); 
    with v.yer(x, y, s, rot): v.cam(uzuv([(-6, 0), (-50, -50-52*k), (-96, -40-92*k)], [54, 50, 8], 8), ton(renk, .85), 7, 1); v.cam(egri([(-66, 14), (-20, -18), (34, -24), (60, -14), (84, -8), (58, 4), (20, 24), (-26, 20)], True), renk, 7, 2); v.cam(cok([(-58, 8), (-120, -6), (-112, 30)]), ton(renk, 1.15), 7, 3); v.cam(uzuv([(8, -2), (-26, -58-60*k), (-70, -66-110*k)], [58, 56, 8], 8), ton(renk, 1.1), 7, 4); v.boya(elips(56, -11, 4.5)); [v.cz(egri([(0-j*14, -10-j*20*(1+k)*.5), (-22-j*16, -34-j*24*(1+k)*.7)]), 3.4, a=160) for j in range(3)]
def meydan(t, tekrar=False):
    v = Vit(); kay = 5*(t-(N1[0] if not tekrar else N2[0])); v.koy(gokyuzu(4, 2300, 780), -kay*.4-60, 0); v.koy(sokak(6, 3000, 742), -kay-100, 0); v.koy(yer_(5, 3000), -kay-90, 0); v.kur = 8
    with v.yer(KX-kay, KY-40, .92): kiz(v)
    with v.yer(-kay, 0): cocuklar(v, t)
    gir = esnek(ara_(t, TM+2.5, TM+3.7), .6) if not tekrar else 1.; px = kar(2300, 1560, gir)-kay; n = N1 if not tekrar else N2; top = sum(yumusak(t, a, a+.5) for a in n[:9])/9; vur = max([math.exp(-(t-a)*3.) for a in n if t >= a] or [0]); ac = .3+top*.9+.35*vur; v.kur = 10
    c = elbise(t); 
    if top > 0 and not tekrar:                                          # pelerin tavus kuyruğu gibi açılır
        for i in range(9):
            g = oyun_ani(t, i)
            if g > 0: a = -2.55+i*.245+.02*math.sin(t*2+i); L = 620*esnek(g, 1.1); P_ = [(px, 620), (px+L*.55*math.cos(a)-20, 620+L*.55*math.sin(a)), (px+L*math.cos(a), 620+L*math.sin(a))]; v.cam(uzuv(P_, [20, 96, 122], 10), R9[i], 8, 200+i); v.cam(elips(P_[2][0]-22*math.cos(a), P_[2][1]-22*math.sin(a), 34), ton(R9B[i], 1.1), 6, 210+i); v.boya(elips(P_[2][0]-22*math.cos(a), P_[2][1]-22*math.sin(a), 12)); v.cz(egri(P_), 5, a=180)
    with v.yer(px, 1010, .93): kavalci(v, t, yuru=(t*5.5 if gir < 1 and gir > 0 else 0), ac=ac, renk=c, sol=(MOR, VISNE, MOR), goz=(.5, .1))
    if not tekrar:
        for i, a in enumerate(n):
            q = t-a
            if 0 < q < 2.4: v.kur = 7; e = 1-(1-min(1, q/2.4))**2; kus(v, px+150+q*210, 700-e*560+30*math.sin(q*5+i), .75+.25*min(1, q*3), t+i*.3, R9[i % 9] if i < 9 else SARI, -.5+.2*q)
    return v, kay, px, vur
def D5(t):
    v, kay, px, vur = meydan(t); s = yumusak(t, N1[9]+1.4, N1[9]+2.6); O = [(px, 460, 480, .55*yumusak(t, TM+2.6, TM+3.6)*(1-s)+.5*vur), (620, 860, 460, .30+.35*s), sagdan(t, 1.4)]; X, Y = izgara()
    su = 1-.55*s/(1+np.exp(-(X-1180)/70)); return dict(v=v, kay=kay, odak=O, sus=su, E=1.15)
def D6(t):
    v, kay, px, vur = meydan(t, True); X, Y = izgara(); g = [oyun_ani(t, i) for i in range(9)]; YER = [1, 4, 7, 10, 3, 8, 5, 11, 0]; bas = yumusak(t, TR, TR+.6)
    # renk kurşunun içinden sağa akar
    for i, (x, y, s, _, _) in enumerate(KOC):
        q = t-N2[i]
        if 0 <= q < 1.05:
            y0 = y-150*s; hx = px-70+YER[i]*13; P_ = [(x-kay, y0), (x-kay+120, y0-40-(i % 3)*50), ((x+px)/2, 690-(i % 4)*46), (px-150, 760), (hx, 800)]; e0, e1 = ss(max(0, q-.32)/.73), ss(q/.75); pt = egri([ara(P_, e0+(e1-e0)*j/20) for j in range(21)]); 
            for c, w, h in ((v.C, 58, '050506'), (v.C, 44, R9[i]), (v.C, 13, 'FFFFFF')): c.drawPath(pt, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, Color=R(h)))
            v.K.drawPath(pt, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=44, StrokeCap=skia.Paint.kRound_Cap, BlendMode=skia.BlendMode.kClear))
    top = sum(g)/9; r = 90+260*top; sag = 1/(1+np.exp(-(X-1270)/60)); par = np.exp(-(((X-px)/(150+120*top))**2+((Y-760)/300)**2)); su = 1-bas*sag*(1-.95*top*np.minimum(1, par*1.5)-.05); su = su*(1-.25*bas*(1-sag))+1.1*top*par*bas
    son = yumusak(t, N2[9]+.9, N2[9]+1.8); O = [(700, 880, 520, .45*bas), (KX, 700, 180, .0)]; return dict(v=v, kay=kay, odak=O, sus=np.clip(su, .03, 2), E=1.15)
T7 = Z['D09'][0]-.55
def D7(t):
    """elbisenin içi: her şerit bir çocuk"""
    v = Vit(); u = t-T7; v.cam(kutu(-20, -20, 1960, 1130), '0A0A0C', 0, 1); v.kur = 14; n = 11; w = 206; kay = 26*u; renk = [YAKUT]+R9+[ZUMRUT]
    for i in range(-1, n+1):
        c = renk[i % 11]; x = -120+i*w-kay; A = [(x+26*math.sin(j*.6+t*.9+i*.25), -30+j*190) for j in range(7)]; B_ = [(p[0]+w, p[1]) for p in [(x+26*math.sin(j*.6+t*.9+(i+1)*.25), -30+j*190) for j in range(7)]]; q = egri(A+B_[::-1], True, .5); v.cam(q, c, 15, 10+i, yon=0); bezekli(v, q, .4, al=.55)
        if 1 <= i % 11 <= 9:
            j = i % 11-1; k = yumusak(t, T7+.25+j*.09, T7+.75+j*.09)
            with v.icinde(q):
                with v.kat(k):
                    with v.yer(x+w*.5+18*math.sin(1.9+t*.9+i*.25), 470+(j % 2)*70, .80): v.kur = 9; yuz(v, SAC9[j], ten=karis(TEN, c, .18), agiz='gul' if j % 2 else 'kapali', goz=(-.3, 0), kur=11, cocuk=True, sacbicim='uzun' if j % 2 else 'kase', tohum=j+3, kirp=.92 if ((t+j*.9) % 3.3) < .12 else 0)
        for s_ in (.3, .7): v.cz(egri([(x+w*s_+26*math.sin(m*.6+t*.9+i*.25), 640+m*90) for m in range(6)]), 7, .1, .4, a=170)
    return dict(v=v, kenar_=False, odak=[(960, 480, 900, .45)], E=1.15, bulut=.2)

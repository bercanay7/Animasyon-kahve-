"""Cam kişiler. Yerel ölçü: ayak (0,0), yukarı eksi. Kavalcı ~960 birim, çocuk ~340."""
from vitray import *
import math
sin, cos, pi = math.sin, math.cos, math.pi
def don(p, a, o=(0, 0)): x, y = p[0]-o[0], p[1]-o[1]; return (o[0]+x*cos(a)-y*sin(a), o[1]+x*sin(a)+y*cos(a))
def uzuv(P, W_, n=14):
    """P eğrisi boyunca kalınlığı W_ (liste) ile değişen kapalı biçim"""
    P = [np.array(p, float) for p in P]; A, B = [], []
    for i in range(n+1):
        u = i/n; p = ara(P, u); d = ara(P, min(1, u+.02))-ara(P, max(0, u-.02)); d = d/(np.hypot(*d)+1e-6); w = np.interp(u, np.linspace(0, 1, len(W_)), W_)*.5; N = np.array([-d[1], d[0]]); A.append(p+N*w); B.append(p-N*w)
    return egri(A+B[::-1], True)
def seritler(c, Lk, Rk, renkler, u0=0., u1=1., kur=None, n=10, tohum=1, kivrim=True):
    """sol ve sağ kenar eğrileri arasını dikey cam şeritlerle doldurur"""
    m = len(renkler)
    for i, r in enumerate(renkler):
        a, b = i/m, (i+1)/m; A, B = [], []
        for j in range(n+1):
            v = u0+(u1-u0)*j/n; l, q = ara(Lk, v), ara(Rk, v); A.append(l+(q-l)*a); B.append(l+(q-l)*b)
        c.cam(egri(A+B[::-1], True, .5), r, kur, tohum+i, yon=0 if i < m/2 else pi)
        if kivrim: O = [A[j]*.55+B[j]*.45 for j in range(2, n)]; c.cz(egri(O), 3.4, .1, .4, a=170)
# ---- yüz: baş yarıçapı 100'e göre, 3/4 sağa bakar
def yuz(c, sac=KEHRI, ten=TEN, goz=(0., 0.), kirp=0., agiz='kapali', kas=0., kur=9, cocuk=False, tohum=5, sacbicim='kivir', t=0.):
    # arka saç
    if sacbicim == 'kivir': S = [(-58, 62), (-112, 40), (-122, -12), (-108, -66), (-62, -108), (0, -122), (58, -106), (88, -64), (80, -30), (10, -10), (-30, 60)]
    elif sacbicim == 'uzun': S = [(-60, 130), (-118, 118), (-128, 20), (-112, -62), (-62, -108), (0, -122), (60, -106), (94, -58), (100, 20), (104, 116), (56, 126), (30, 0)]
    else: S = [(-64, 34), (-104, 30), (-112, -30), (-92, -84), (-46, -114), (6, -122), (62, -106), (92, -58), (90, -8), (40, -20), (-20, -20)]
    c.cam(egri(S, True), sac, kur, tohum)
    for k in range(9 if sacbicim != 'uzun' else 7):
        a = pi*(1.02+k*.115); x, y = 92*cos(a), -14+92*sin(a)
        if sacbicim == 'kivir': c.cz(egri([(x-14, y+10), (x-16, y-8), (x+2, y-16), (x+13, y-3), (x+4, y+7), (x-4, y+1)]), 4.6, .3, .3)
        elif sacbicim == 'uzun': c.cz(egri([(x*.35, -112+abs(x)*.1), (x*.98, y+6), (x*1.12, 60), (x*1.08, 112)]), 4., .3, .2)
        else: c.cz(egri([(x*.25, -114), (x*.8, y-6), (x*1.02, y+26)]), 4.4, .4, .2)
    # yüz camı
    Y = [(-50, -58), (-60, -8), (-50, 44), (-22, 86), (16, 108), (46, 84), (66, 34), (72, -18), (56, -64), (4, -78)] if not cocuk else [(-56, -52), (-72, 0), (-60, 50), (-22, 84), (22, 86), (60, 58), (78, 12), (74, -30), (54, -62), (0, -74)]
    q = egri(Y, True); c.cam(q, ten, kur, tohum+1, oyna=.07)
    with c.icinde(q):
        c.golge(q, (-70, 20), (-6, 6), 150); c.golge(q, (10, 112), (14, 58), 120); c.golge(q, (0, -84), (0, -40), 110); c.C.drawPath(egri([(26, 40), (52, 30), (60, 44), (40, 58)], True), skia.Paint(AntiAlias=True, Color=skia.ColorSetA(BOYA, 26)))
        for (x, y, a) in ((44, 34, 44), (-26, 40, 40)) if cocuk else (): c.C.drawCircle(x, y, 19, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), 19, [R('C8402E', a*2), R('C8402E', 0)])))
    # kaş ve burun tek çizgi
    c.cz(egri([(-42, -30-kas*8), (-22, -42-kas*12), (2, -32-kas*4)]), 6.5, .2, .4)
    c.cz(egri([(68, -28-kas*8), (48, -42-kas*12), (24, -32-kas*4), (20, -8), (33, 26), (24, 35), (10, 33)]), 6., .3, .5)
    for sx, w in ((-20, 1.), (47, .84)):  # gözler
        gx, gy = goz; e = max(.06, 1-kirp); U = [(sx-24*w, -8), (sx-6*w, -8-16*e), (sx+12*w, -8-13*e), (sx+25*w, -5)]; A = [(sx+25*w, -5), (sx+8*w, -4+9*e), (sx-10*w, -5+8*e), (sx-24*w, -8)]
        qe = egri(U+A[1:-1], True)
        if e > .15:
            c.C.drawPath(qe, skia.Paint(AntiAlias=True, Color=R('F6F1DE', 235)))
            with c.icinde(qe): c.C.drawCircle(sx+gx*13*w, -10+gy*8, 10.5, skia.Paint(AntiAlias=True, Color=BOYA)); c.C.drawCircle(sx+gx*13*w+3, -14+gy*8, 2.6, skia.Paint(AntiAlias=True, Color=R('F6F1DE')))
        c.cz(egri(U), 6.8, .4, .5); c.cz(egri(A), 3., .3, .3)
    if agiz == 'kaval': c.cz(egri([(20, 52), (31, 47), (40, 52), (32, 58), (21, 54)]), 5, .5, .5); c.cz(egri([(2, 50), (8, 60), (4, 70)]), 3)
    elif agiz == 'gul': m = egri([(0, 48), (24, 58), (50, 46), (40, 66), (20, 70), (6, 60)], True); c.boya(m, 225); c.cz(egri([(-8, 45), (0, 49), (24, 59), (50, 46), (57, 42)]), 5)
    elif agiz == 'sas': c.boya(elips(24, 60, 9, 12), 230)
    else: c.cz(egri([(4, 54), (18, 57), (27, 55), (44, 52)]), 5.4, .3, .3); c.cz(egri([(15, 67), (24, 69), (33, 66)]), 3)
def el(c, x, y, a, s=1., ten=TEN, kur=7, parmak=4, tohum=77):
    with c.yer(x, y, s, a):
        c.cam(egri([(-20, -17), (4, -22), (30, -20), (46, -10), (46, 10), (28, 20), (2, 20), (-20, 15)], True), ten, kur, tohum, oyna=.06)
        for i in range(parmak-1): yy = -10+i*10; c.cz(egri([(10, yy), (26, yy-1), (46, yy)]), 3.6, .3, .6)
CIZGI = [YAKUT, AK, ZUMRUT, AK]
def kaval(c, x, y, a, s=1., kur=6):
    """tuhaf biçimli gümüş kaval: boğumlu, ucu iki ağızlı bir çiçek gibi açılan boru"""
    with c.yer(x, y, s, a):
        for i in range(5): x0 = -8+i*66; c.cam(egri([(x0, -9-i*1.3), (x0+33, -11.5-i*1.3), (x0+66, -10-i*1.3), (x0+66, 10+i*1.3), (x0+33, 11.5+i*1.3), (x0, 9+i*1.3)], True, .2), 'DCEBF4', kur, 400+i, oyna=.12)
        for i in range(6): c.boya(elips(62+i*34, -3, 5.2), 240)
        for sg in (-1, 1): c.cam(egri([(320, 0), (350, sg*10), (384, sg*34), (418, sg*70), (442, sg*66), (438, sg*34), (414, sg*8), (372, 0)], True), 'C9E0EE' if sg < 0 else 'E8F2F6', kur, 420+sg, oyna=.12); c.cz(egri([(342, sg*7), (388, sg*26), (424, sg*56)]), 3.4)
        c.cam(egri([(312, -16), (326, -19), (338, 0), (326, 19), (312, 16)], True), SARI, kur, 430)
def kavalci(c, t=0., yuru=0., ac=0., renk=None, sol=None, kafa=0.):
    """yuru: adım evresi (dönü), 0'da ayakta. ac: elbisenin eteği ne kadar kabarık"""
    C_ = renk or CIZGI; k = c.kur; b = sin(t*2.1)*5; sal = sin(t*1.7)*10; bob = -abs(sin(yuru))*12 if yuru else 0
    f = sin(yuru)*70 if yuru else 34; ff = -sin(yuru)*70 if yuru else -40; ka = max(0, cos(yuru))*46 if yuru else 0; kb = max(0, -cos(yuru))*46 if yuru else 0
    with c.yer(0, bob):
        for (hx, fx, kl, sr, th) in ((-26, ff, kb, (ZUMRUT, AK, YAKUT), 30), (28, f, ka, (YAKUT, AK, ZUMRUT), 40)):  # bacaklar
            H_, D, B = (hx, -330), (hx+fx*.55+kl*.55, -180-kl*.35), (hx+fx, -34-kl*.9)
            q = uzuv([H_, D, B], [74, 54, 34]); 
            c.cam(q, sr[0], k*.8, th)
            with c.icinde(q): c.cam(uzuv([(H_[0]+6, H_[1]), (D[0]+4, D[1]), (B[0]+2, B[1])], [26, 18, 12]), sr[1], k*.55, th+1)
            c.kursun(q, k*.8); c.cz(egri([(D[0]-15, D[1]-14), (D[0]+2, D[1]-4), (D[0]+18, D[1]-10)]), 4)
            c.cam(egri([(B[0]-24, B[1]-6), (B[0]-26, B[1]+28), (B[0]+20, B[1]+34), (B[0]+84, B[1]+30), (B[0]+64, B[1]+12), (B[0]+20, B[1]-8)], True), KAHVE, k*.8, th+2)
        # pelerin: solda savrulan bezekli kobalt
        pl = [(-70, -690), (-150, -600), (-190-ac*40, -440+sal), (-250-ac*90+sal, -250), (-330-ac*150+sal*2, -96+b*2)]; pr = [(-20, -690), (-60, -560), (-70, -400), (-96, -240), (-130-ac*30+sal, -110)]
        for i in range(3):
            q = egri([ara(pl, j/8)*(1-i/3)+ara(pr, j/8)*(i/3) for j in range(9)]+[ara(pl, j/8)*(1-(i+1)/3)+ara(pr, j/8)*((i+1)/3) for j in range(8, -1, -1)], True, .5); c.cam(q, (MOR, VISNE, MOR)[i] if not sol else sol[i], k*.8, 45+i, yon=0); c.cz(egri([ara(pl, j/8)*(1-(i+.5)/3)+ara(pr, j/8)*((i+.5)/3) for j in range(1, 9)]), 5, .1, .5, a=200)
        # uzun çizgili ceket
        e = 1+ac*.35; Lk = [(-80, -676), (-84, -600), (-62, -508), (-84, -410), (-112*e+sal*.6, -290), (-146*e+sal*1.5, -150+b)]; Rk = [(88, -676), (90, -600), (66, -508), (90, -410), (118*e+sal*.6, -290), (150*e+sal*1.5, -158-b)]
        n = 12; seritler(c, Lk, Rk, [C_[i % len(C_)] for i in range(n)], .0, .42, k*.62, tohum=50); seritler(c, Lk, Rk, [C_[(i+1) % len(C_)] for i in range(n)], .38, 1., k*.62, tohum=70)
        gv = egri([ara(Lk, j/10) for j in range(11)]+[ara(Rk, j/10) for j in range(10, -1, -1)], True, .5)
        with c.icinde(gv): c.golge(gv, (-150, -300), (-40, -320), 150); c.golge(gv, (160, -300), (92, -300), 70)
        for i in range(5): u = .14+i*.18; p0, p1 = ara(Lk, .45)*(1-u)+ara(Rk, .45)*u, ara(Lk, .97)*(1-u)+ara(Rk, .97)*u; c.cz(egri([p0, p0*.55+p1*.45+(9*sin(i*2+t), 0), p1]), 6.5, .1, .6, a=215)
        for y0, y1 in ((-532, -496),): c.cam(egri([(-66, y0+4), (0, y0+14), (70, y0+4), (72, y1), (0, y1+12), (-68, y1)], True), SARI, k*.75, 90)
        for i in range(6): c.boya(elips(-50+i*20, -506+4*cos(i*.9), 4.6), 215)
        inci(c, [ara(Lk, .985)*(1-u)+ara(Rk, .985)*u+(0, 10*sin(u*pi)) for u in np.linspace(0, 1, 9)], 7.5)
        # kaval ve kollar
        ax = .30+.02*sin(t*2.1); mx, my = 40, -748; ucx = lambda d: (mx+d*cos(ax), my+d*sin(ax))
        for (om, dr, u, th, cc) in (((-78, -640), (4, -528), ucx(120), 110, (ZUMRUT, AK)), ((84, -640), (196, -560), ucx(212), 120, (YAKUT, AK))):
            if th == 120: kaval(c, mx, my, ax, 1., k*.6)
            q1, q2 = uzuv([om, ((om[0]+dr[0])/2, (om[1]+dr[1])/2+8), dr], [70, 66, 58]), uzuv([dr, ((dr[0]+u[0])/2+4, (dr[1]+u[1])/2+6), (u[0]-4, u[1]+18)], [58, 50, 34])
            for q, (r1, r2), h in ((q1, cc, th), (q2, cc[::-1], th+4)): c.cam(q, r1, k*.8, h)
            for i in range(3): v = .2+i*.27; p = np.array(om)*(1-v)+np.array(dr)*v; w = np.array(dr)*(1-v)+np.array(u)*v; c.cz(egri([(p[0]-26, p[1]-12), (p[0]+2, p[1]+4), (p[0]+26, p[1]+2)]), 3.6, a=190); c.cz(egri([(w[0]-20, w[1]-8), (w[0], w[1]+6), (w[0]+20, w[1]+6)]), 3.4, a=190)
            el(c, u[0], u[1]+8, ax-.5 if th == 110 else ax-.9, .86, kur=k*.7, tohum=th+8)
        # yakalık: dilimli omuzluk
        dis = [(-112, -640), (-84, -606), (-50, -622), (-16, -590), (22, -612), (56, -594), (90, -616), (114, -640), (92, -690), (44, -716), (-38, -716), (-88, -690)]
        q = egri(dis, True, .35); c.cam(q, KEHRI, k*.85, 130)
        for i in range(5): x = -80+i*40; c.cz(egri([(x*.45, -710), (x*.85, -664), (x*1.0, -622)]), 4, .2, .5, a=200)
        # baş, külah, tüy
        with c.yer(8, -792, .82, kafa):
            yuz(c, SARI, agiz='kaval', goz=(.5, .2), kur=k, tohum=140, kirp=.9 if (t % 4.3) < .12 else 0)
            tp = (-150+sin(t*1.3)*10, -214); c.cam(egri([(-104, -62), (-88, -120), (-60, -176), (-108, -206), tp, (-120, -238), (-40, -236), (40, -176), (98, -66), (0, -86)], True, .6), YAKUT, k, 150)
            c.cam(egri([(-60, -176), (-20, -196), (12, -200), (44, -160), (70, -112), (20, -132), (-50, -128), (-80, -118)], True, .4), ZUMRUT, k*.8, 151)
            c.cam(egri([(-126, -48), (-120, -78), (0, -104), (112, -78), (120, -50), (0, -74)], True, .6), AK, k*.85, 152)
            for i in range(7): c.boya(cok([(-100+i*32, -62-20*sin((i+.7)*.42)), (-88+i*32, -72-20*sin((i+.7)*.42)), (-76+i*32, -62-20*sin((i+.7)*.42)), (-88+i*32, -54-20*sin((i+.7)*.42))]), 200)
            ty = [(70, -96), (112, -170), (104+sin(t*1.9)*8, -262), (60+sin(t*1.9)*14, -318)]; c.cam(uzuv(ty, [10, 44, 46, 8]), GOK, k*.7, 153); c.cz(egri(ty), 4.4)
            for i in range(7): u = .2+i*.1; p = ara(ty, u); c.cz(egri([p, (p[0]+18, p[1]-16)]), 3, a=180); c.cz(egri([p, (p[0]-17, p[1]-12)]), 3, a=180)
def cocuk(c, t=0., r1=GOK, r2=YAKUT, sac=KEHRI, kol=(.6, -.6), bacak=(.25, -.25), diz=(0., 0.), egil=0., gulus='gul', sacb='kase', etek=False, goz=(.3, 0), tohum=1, bas=0., ten=TEN):
    """kol/bacak açıları: 0 aşağı, + sağa/öne (dönü)"""
    k = c.kur; h = 118
    with c.yer(0, -h):
        for i, (a, d) in enumerate(zip(bacak, diz)):
            hx = -15+30*i; p1 = (hx+56*sin(a), 56*cos(a)); p2 = (p1[0]+56*sin(a-d), p1[1]+56*cos(a-d)); c.cam(uzuv([(hx, -8), p1, p2], [34, 28, 20]), r2, k, tohum*10+i); f = a-d
            c.cam(egri([(p2[0]-13, p2[1]-7), (p2[0]-12, p2[1]+10), (p2[0]+22, p2[1]+11), (p2[0]+30, p2[1]+3), (p2[0]+10, p2[1]-9)], True), KAHVE, k*.9, tohum*10+2+i)
        with c.yer(0, 0, 1, egil):
            def kolciz(i): a = kol[i]; sx = -38+76*i; d1 = (sx+48*sin(a), -106+48*cos(a)); d2 = (d1[0]+46*sin(a*1.25), d1[1]+46*cos(a*1.25)); c.cam(uzuv([(sx, -108), d1, d2], [33, 29, 22]), ton(r1, .86), k, tohum*10+5+i); c.cam(elips(d2[0]+4*sin(a), d2[1]+4*cos(a), 13), ten, k*.8, tohum*10+7+i, oyna=.06)
            kolciz(0); g = 64 if etek else 52; y1 = 34 if etek else 14
            q = egri([(-40, -128), (0, -136), (40, -128), (44, -70), (g, y1-6), (g*.4, y1+6), (-g*.4, y1+4), (-g, y1-6), (-44, -70)], True, .45); c.cam(q, r1, k, tohum*10+9)
            for x in (-20, 2, 22): c.cz(egri([(x*.5, -62), (x*1.1, -20), (x*1.7, y1-2)]), 4.4, .2, .5, a=190)
            c.cam(egri([(-46, -72), (0, -64), (46, -72), (46, -56), (0, -48), (-46, -56)], True), SARI, k*.75, tohum*10+10); kolciz(1)
            with c.yer(4, -180, .58, bas): yuz(c, sac, ten=ten, agiz=gulus, goz=goz, kur=k*.9/.58, cocuk=True, sacbicim=sacb, tohum=tohum*10+12, kirp=.92 if ((t+tohum*1.37) % 3.7) < .12 else 0)

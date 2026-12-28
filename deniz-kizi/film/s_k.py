"""K: kırpıntılardan saydam kız, havanın kızları, sıcak şehir, masadaki mektup, ışık gözyaşı, gemide görülmeyen konuk; deniz yaprağa döner."""
from kara import *; from kara import _d, _pen; from saat import Z, kel; from s_f import konus; from s_i import a_, b_, gok_j, _ust; import s_i, s_j, s_b, s_h
from s_j import kopuk_yer, parca, NK
SACS = (rgb('f6ecd0'), rgb('dccfae')); USTS = rgb('dcecee'); ETS = rgb('f3f9f8')
def T_k3(): return a_('K03')-1.0
def T_k4(): return a_('K04')-1.15
def T_k5(): return a_('K05')-1.2
def T_k6(): return b_('K05')+.75                                                             # damlayla aşağı iniş
def T_k6b(): return kel('K06', 'prense')-.75
def T_k7(): return a_('K07')-1.15
def t_yap(): return b_('K07')-.75                                                            # deniz yaprağa döner
def hkiz(c, x, y, s, t, rot=0., yon=1, a=.60, sal=.3, kb=(96, 30), ka=(-70, 60), basa=-.1, h=7, sacr=SACS, ust=USTS, L=230, **k):
    """Havanın kızı: saydam, ayaksız; (x,y) beli."""
    if a <= .01: return
    c.save(); c.saveLayerAlpha(None, int(255*min(1, a))); c.translate(x, y); c.rotate(rot*yon); insan(c, 0, 205*s, s, yon, t, **{**dict(ust=ust, etek=(ETS, 176, 250+10*math.sin(t*2), -abs(sal)*2.2-.25*math.sin(t*1.9)), sactur='uzun', sac_=dict(L=L, n=11, a0=2.35+.12*math.sin(t*1.4)), sacr=sacr, kolr=ust, h=h, gul=.45, yanak=.35, kas=.35, kb=kb, ka=ka, basa=basa), **k}); c.restore(); c.restore()
# ---- K01-K02
KX, KY = 700, 480
def hedef(i):
    r = np.random.default_rng(700+i); q = i % 11; f = r.random()
    if q < 2: b = r.uniform(0, 6.3); return 24*math.cos(b)*r.random()**.5+4, -230+30*math.sin(b)*r.random()**.5
    if q < 4: return r.uniform(-22, 24), r.uniform(-165, -10)
    if q == 4: return -30-60*f, -240+110*f
    return r.uniform(-1, 1)*(26+72*f), 230*f
def t_kal(i): u = i/(NK-1.); a = Z['K01'][0]; return a+2.35 if i == 0 else a+3.35 if i == 1 else a+4.2+3.0*u**.75
SIRA = np.random.default_rng(3).permutation(NK)
def kare_k1(c, t):
    a1, b1 = Z['K01']; a, b = Z['K02']; ty = kel('K02', 'Yükseliyordu')-.2; tc = kel('K02', 'Çevresinde')-.5; ts = kel('K02', '"Kimlere')-.1; tv = kel('K02', 'Yine')-.1; ti = kel('K02', 'Ama artık')-.2; U = 560*sm(t, ty-1.2, ty+2.6)-330*sm(t, ti-.6, ti+1.8); z = 1+.16*sm(t, a1, a1+3.6)*(1-sm(t, a-.6, a+1.8))
    c.save(); kam(c, 960-60*(z-1)/.16*0, 540+170*(z-1)/.16, z); c.save(); c.translate(0, U); s_j.kare_j6(c, t, False, False)
    gm = sm(t, ti-.5, ti+1.6)
    if gm > 0: c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -700, W+60, 776)); gemi(c, 1500-60*sm(t, ti, b+2), 770+190*(1-gm)+4*math.sin(t*1.3), .62, t, 1.2*math.sin(t), 0, 26+10*math.sin(t*2.2)*sm(t, ti+1.2, ti+1.8), 0, 0, h=6); c.restore(); dalga_kati(c, 768, 11, 380, -t*.9, kar(rgb('4a9aa4'), rgb('6db3b8'), .4), 16, 8)
    for i in range(NK):                                                                    # daha kalkmamış kırpıntılar
        j = SIRA[i]; v = t-t_kal(i); x, y, w, a_1 = kopuk_yer(j, t); q = 0 if v > -.5 else 1; tit = (v > -1.1)*sm(v, -1.1, -.2)
        if v < 0: parca(c, x, y-6*tit*abs(math.sin(t*9)), w*.8, a_1+.5*tit*math.sin(t*11), .45+.35*tit*abs(math.sin(t*9)), 2+4*tit, AK if j % 9 else (MERCAN if j % 18 else ALTIN))
    dalga_kati(c, 1000, 9, 460, t*.8+1, rgb('2f7f8c'), 26, 10); c.restore()
    [bulut(c, x+5*(t-a), y+U*.55-560, s, rgb('fbe3c6'), 8, i, .9) for i, (x, y, s) in enumerate(((250, 330, 1.0), (1500, 420, .9), (980, 160, .8)))]
    ol = sm(t, a-.9, a+1.2); kx = KX+18*math.sin(t*.7); ky = KY+300*(1-sm(t, a-1.2, ty+1.2))+12*math.sin(t*1.1); s = 1.22; uy = sm(t, a+1.0, a+1.7); kon = konus(t, ts, ts+1.1, 10)
    for i, (X, Y, s_, r_, yn, d_) in enumerate(((250, 300, .92, 8, 1, 0), (1120, 250, .86, -6, -1, .5), (330, 760, .80, 14, 1, .9), (1240, 640, .90, 4, -1, .25))):   # öteki kızlar
        q = sm(t, tc+d_, tc+d_+1.6); g = 1-sm(t, ti+.2, ti+2.2)*.55; (hkiz(c, X+(1-q)*(-620 if yn > 0 else 760)+14*math.sin(t*.8+i*2), Y-260*(1-q)+16*math.sin(t*1.1+i*1.7), s_, t+i*1.3, r_+30*(1-q), yn, .50*q*g+.02, kb=(92, 20), ka=(-60, 80), ust=(rgb('d6e6ee'), rgb('e9e2ee'), rgb('dcefe4'), rgb('f0e6da'))[i], gul=.6, goz=1 if (t+i) % 3.7 < 3.58 else 0) if q > 0 else None)
    if t > tv-.3 or t > ts:                                                                # sesi: ince saydam şerit; geminin yanından geçer, kimse dönmez
        u1 = sm(t, ts, ts+1.8)*.42+.58*sm(t, tv, ti+2.6); q = np.linspace(0, u1, 90); hx, hy = kx+s*50, ky-s*188; x = hx+(1980-hx)*q; y = hy+(640-hy)*q**1.6+70*np.sin(q*9-t*1.5)*np.sin(np.pi*np.clip(q*1.05, 0, 1)); (kurdele(c, np.stack([x, y], 1), 22, -t*1.1, 9, 6, a=.62) if u1 > .03 else None)
    if ol > 0: hkiz(c, kx, ky, s, t, 5*math.sin(t*.6), 1, .66*ol, .18, kb=(88-20*uy, 60-30*uy+10*math.sin(t*1.2)), ka=(-66, 70), basa=-.05-.10*sm(t, tc, tc+.6)+.14*sm(t, ti, ti+.8), goz=uy*(1.08 if (t % 3.9) < 3.78 else 0), agiz=kon, gul=.1+.4*sm(t, tv, tv+.6)-.3*sm(t, ti+1.2, ti+2.2), kas=.6*uy, h=9)
    for i in range(NK):
        j = SIRA[i]; v = t-t_kal(i); D = 1.9+.5*((j*7) % 10)/10.; u = v/D
        if v < 0 or t > a+2.6: continue
        x0, y0, w, a_1 = kopuk_yer(j, t); y0 += U; hx, hy = hedef(j); X, Y = kx+hx*s, ky+hy*s; q = min(1, u); q = q*q*(3-2*q); x = x0+(X-x0)*q+130*math.sin(q*math.pi)*math.sin(j*1.7+q*4); y = y0+(Y-y0)*q-60*math.sin(q*math.pi); al = 1-sm(t, a+.6, a+2.6)*(u >= 1)
        parca(c, x, y, w*(.8-.25*q), a_1+v*2.4*(1-q)+t*.2, .35+.65*abs(math.sin(v*3.2+j)), 10*(1-q)+3, AK if j % 9 else (MERCAN if j % 18 else ALTIN), max(0, al))
    c.restore()
# ---- K03: sıcak şehir
EV = [(-60, 300, 430, 'e9c089', 2), (250, 380, 560, 'f3dcae', 2), (640, 330, 400, 'd99a6a', 2), (980, 420, 610, 'f7e6c2', 0), (1420, 340, 450, 'e2ad78', 2), (1770, 400, 540, 'f0d09c', 2), (2180, 300, 420, 'd99a6a', 1), (2490, 400, 600, 'f3dcae', 2), (2900, 340, 460, 'e9c089', 2)]
PX, PY, PW_, PH_ = 1190, 780, 236, 300                                                      # çocuğun penceresi: tabanın ortası
def perde2(c, x, y, w, h, t, es, z, n=3, col=rgb('fdf6e6')):
    """Penceredeki ince perde; es: içeri dolan esinti."""
    s = np.linspace(0, 1, 9); K = [[(x+z*(w/2-(w*.15)*i-es*(26+40*i)*q**1.4-es*6*math.sin(q*6+t*5+i)), y-h+4+(h-6)*q*(1-.10*es)) for q in s] for i in range(n+1)]
    for i in range(n): kagit(c, yol(K[i]+K[i+1][::-1], True), kar(col, rgb('dcb98c'), .35*(i % 2)), 4)
def ev(c, i, t, es):
    x, w, h, col, np_ = EV[i]; y = 1010; col = rgb(col); kagit(c, _d(x, y-h, x+w, y+200), col, 12); kagit(c, _d(x-12, y-h-22, x+w+12, y-h+6, 3), kar(col, (255, 250, 235), .4), 7)
    if np_ == 0: return
    for r in range(2):
        for k in range(np_):
            X = x+w*(k+.5)/np_+(0 if np_ > 1 else 0); Y = y-h+176+190*r; p = _pen(X, Y, 84, 122); kagit(c, p, rgb('4f5f7d'), 0); golge(c, p, 0); e = es(X, Y); perde2(c, X, Y, 92, 126, t+k, e, -1, 2); perde2(c, X, Y, 92, 126, t+k+1, e, 1, 2); kagit(c, _d(X-56, Y-2, X+56, Y+10, 2), kar(col, (90, 50, 40), .35), 4)
def perde3(c, t, es):
    """Çocuğun perdesi: esinti sola dayalı bezi yukarı ve içeri kaldırır; sağdaki dar kalır."""
    s = np.linspace(0, 1, 12)
    for z, n, g in ((1, 2, .30), (-1, 4, .62)):
        X0 = PX+z*(PW_/2+4); K = []
        for i in range(n+1): w = PW_*g*i/n; K.append([(X0-z*(w*(1-.10*q)+(es*(88 if z < 0 else -30)*q**1.5*(.4+.6*i/n))+es*7*math.sin(q*7-t*4+i*.5)), PY-PH_+2+(PH_-4)*q*(1-(.70*es*(.62+.38*i/n) if z < 0 else 0))-(34*es*math.sin(math.pi*q)*(z < 0))) for q in s])
        for i in range(n): kagit(c, yol(K[i]+K[i+1][::-1], True), kar(rgb('fdf6e6'), rgb('dcb98c'), .35*(i % 2)), 5)
def palmiye(c, x, y, s, t, es=0.):
    P = [(x+18*math.sin(q*1.7)*s-30*es*q*q, y-330*s*q) for q in np.linspace(0, 1, 9)]; kagit(c, serit(P, np.linspace(30, 17, 9)*s), rgb('9a6a45'), 7); X, Y = P[-1]; [kagit(c, yaprak(X, Y, -math.pi/2+b-.5*es+.05*math.sin(t*2+b*3), 170*s, 24*s, .28*(1 if b > 0 else -1)), kar(rgb('5d8f5a'), rgb('3f6f52'), abs(b)/2), 6) for b in (-1.9, -1.25, -.6, .05, .7, 1.3, 1.95)]
def serin(c, x, y, r, u, col, i): b = u*9+i; (kagit(c, yaprak(x+r*math.cos(b), y+r*.5*math.sin(b*1.3), b, 34, 11), col, 7, math.sin(math.pi*min(1, max(0, u)))) if 0 < u < 1 else None)
def kare_k3(c, t):
    a, b = Z['K03']; T3 = T_k3(); ts = kel('K03', '"Sıcakta')-.2; tc = kel('K03', 'Çiçeklerin')-.2; tu = kel('K03', 'Üç yüz')-.25; tk = kel('K03', 'kendi ruhumuzu')-.1; ta = kel('K03', 'Çok acı')-.4; tv = kel('K03', 'Artık')-.1; tb_ = kel('K03', 'Kimsenin')-.1
    CX, CY, CZ = ara(t, [(T3, (700, 520, 1.)), (ts-.4, (960, 520, 1.03)), (ts+1.7, (1160, 640, 2.35)), (tu-.5, (1172, 640, 2.45)), (tu+1.1, (1180, 470, 1.0)), (ta-.1, (1200, 460, 1.02)), (ta+1.3, (900, 330, 2.05)), (b+1.5, (890, 325, 2.15))]); sz = CZ
    zemin(c, rgb('f2b26f'), (0, 0, 0, 900, rgb('fbe7bd'))); c.save(); kam(c, CX, CY, CZ, .35); c.drawCircle(1500, 210, 150, duz(rgb('fff3d2'), .55)); kagit(c, skia.Path().addCircle(1500, 210, 104), rgb('fff6de'), 8); c.restore()
    c.save(); kam(c, CX, CY, CZ, .6); [kagit(c, _d(x, 560-h, x+w, 1300), k, 8) for x, w, h, k in ((-200, 330, 60, rgb('e6ab74')), (160, 260, 130, rgb('ecbb84')), (520, 380, 40, rgb('e6ab74')), (930, 240, 150, rgb('ecbb84')), (1300, 420, 70, rgb('e6ab74')), (1760, 300, 140, rgb('ecbb84')), (2050, 400, 50, rgb('e6ab74')))]; kagit(c, egri([(1010, 416, 's'), (1010, 372), (1050, 330), (1090, 372), (1090, 416, 's')], True), rgb('8fc3bb'), 6); c.restore()
    c.save(); kam(c, CX, CY, CZ); xo = 150+1050*sm(t, T3-.2, ts+.7); es = lambda X, Y: .15+.85*sm(xo+320-X, 0, 300) if t < tu+3 else .5
    for i in (0, 2, 4, 6, 8, 1, 5, 7): ev(c, i, t, es)
    palmiye(c, 560, 1010, 1.05, t, .5); palmiye(c, 1700, 1010, .9, t, .5)
    ev(c, 3, t, es); se = sm(t, ts+.9, ts+2.2); p = _d(PX-PW_/2, PY-PH_, PX+PW_/2, PY, 4); kagit(c, p, rgb('7f5f86'), 0, isik=(0, PY-PH_, 0, PY, rgb('a9788a'))); c.save(); c.clipPath(p, True)
    kagit(c, _d(PX-130, PY-150, PX-92, PY+30, 10), rgb('6d4a3c'), 5); kagit(c, _d(PX-140, PY-36, PX+140, PY+30, 3), rgb('8a5b46'), 5); kagit(c, egri([(PX-110, PY-40, 's'), (PX-102, PY-84), (PX-40, PY-88), (PX+4, PY-56), (PX-8, PY-34, 's')], True), rgb('fbf4e4'), 5)   # yatak, yastık
    ck, cz = (rgb('d6a074')), ((52, 40, 44), (34, 26, 30)); nf = 2*math.sin(t*1.7); c.save(); c.translate(PX-30, PY-104+nf*.3); c.rotate(-64); c.scale(1.0, 1.0); boyun(c, -6, 14, -16, 50, 3, ck, 22, 28); bas_yan(c, 0, 0, 0, 1., 1, ten=ck, sacr=cz, onsac=False, goz=0, h=4, gul=-.35+1.25*se, kas=.5-.5*se, yanak=.5, kirpik=0); from_ = s_h.erkek_sac; from_(c, cz, 'kisa'); c.restore()
    kagit(c, egri([(PX+14, PY-62, 's'), (PX+44, PY-82+nf), (PX+90, PY-74+nf*.6), (PX+140, PY-60, 's'), (PX+140, PY+30, 's'), (PX-14, PY+30, 's')], True), rgb('8fbfb4'), 6); [c.drawPath(yol([(PX+20+34*k, PY-70), (PX+26+34*k, PY)]), kalem(rgb('5f9488'), 2, .7)) for k in range(4)]
    for k, (dx, dy) in enumerate(((-62, -150), (-28, -160), (0, -138))): o = 1-sm(t, ts+1.2+.25*k, ts+1.8+.25*k); (kagit(c, damla(PX+dx, PY+dy+5*(1-o)+2*math.sin(t+k), 5.5), rgb('d7f0f2'), 3, o) if o > 0 else None)
    e1 = .10+.95*sm(t, ts+.3, ts+1.2)*(1-.35*sm(t, tu, tu+2)); perde3(c, t, e1); c.restore(); golge(c, p, 0); kagit(c, _d(PX-PW_/2-18, PY-2, PX+PW_/2+18, PY+16, 3), rgb('c98d5c'), 6); [kagit(c, _d(*q, 3), rgb('c98d5c'), 5) for q in ((PX-PW_/2-14, PY-PH_-12, PX+PW_/2+14, PY-PH_+3),)]
    CC = (GUL, SEFT, rgb('f7e3ec'), ALTIN)                                                 # çiçek kokusu: taçyapraklar
    for i in range(34):
        v = (t-tc-.075*i)/2.2; x0, y0 = PX-620+60*math.sin(i*2.1), PY-430+130*math.sin(i*1.3)
        if 0 < v < 1: q = v; x = x0+(PX-60+70*math.sin(i)-x0)*q; y = y0+(PY-70+14*math.sin(i*3)-y0)*q**.8+34*math.sin(q*8+i); kagit(c, yaprak(x, y, q*7+i, 24, 9), CC[i % 4], 6, min(1, v*6, (1-v)*7))
    sg = sm(t, tu, tu+2.0)                                                                  # üç yüz çentikli şerit gökte
    if sg > 0:
        g = sm(t, ta-.2, ta+1.2); s_ = np.linspace(0, sg, 80); X = 560+1330*s_; Y = 262+34*np.sin(s_*6-t*1.2)-30*np.sin(np.pi*s_); P = np.stack([X, Y], 1); c.saveLayerAlpha(None, int(255*(1-.75*g))); kagit(c, serit(P, 46), AK, 11); r = skia.Path(); [(r.moveTo(560+1330*q, 262+34*math.sin(q*6-t*1.2)-30*math.sin(math.pi*q)-21), r.lineTo(560+1330*q, 262+34*math.sin(q*6-t*1.2)-30*math.sin(math.pi*q)-(-1 if i % 10 == 0 else 9))) for i in range(100) for q in [(i+.5)/100.] if q < sg]; c.drawPath(r, kalem(rgb('8d6f8f'), 2.8)); x, y = P[-1]; kr = sm(t, tk, tk+.8); (parla(c, x+10, y, 150*kr, ALTIN, .8*kr), kagit(c, damla(x+14, y, 19*kr), ALTIN, 6)) if kr > 0 else None; c.restore(); hkiz(c, x+70, y+150, .74, t+2, -8, -1, .6*(1-.7*g), kb=(64, -34), ka=(60, 0))
    # uçan kızlar
    gd = sm(t, ts-.2, ts+1.); 
    for i, (dx, dy, s_, d_) in enumerate(((-330, -40, .74, 0), (-560, 70, .66, .4), (240, -90, .70, .2))): x = xo-120+dx+(1400*sm(t, ts+.4+d_, ts+3.2+d_)); (hkiz(c, x, 300+dy-150*sm(t, ts+.2, ts+1.4)+18*math.sin(t*1.4+i*2), s_, t+i, 52, 1, .56, kb=(120, -30), ka=(-50, 40), ust=(rgb('d6e6ee'), rgb('e9e2ee'), rgb('dcefe4'))[i]) if x < 3000 else None)
    yk = sm(t, ts-.1, ts+1.1); kx = (xo-120)*(1-yk)+905*yk; ky = 330*(1-yk)+(812-402*sm(t, tu-.6, tu+1.2))*yk+8*math.sin(t*1.3); ge = sm(t, ta, ta+1.2)
    if ge > 0: q = ge; hkiz(c, 1190+500*(1-q), 428+10*math.sin(t*1.2), .98, t+1, 0, -1, .60*q, kb=(100, 96), ka=(40, 130), ust=rgb('d6e6ee'), gul=.55, agiz=konus(t, ta+.3, b, 8)*.8, kas=.5)
    hkiz(c, kx, ky, .98, t, 50*(1-yk), 1, .72, kb=(130-20*ge-20*yk*(1-ge), 30+70*ge+16*math.sin(t*2.4)*(1-ge)), ka=(-50+80*ge, 60+80*ge), gul=.5-.7*sm(t, ta, ta+.5)+1.0*sm(t, tv, tv+.8), kas=.4+.3*ge, basa=-.05+.10*sm(t, ta, ta+.5)-.12*sm(t, tv, tv+.6), h=8, goz=1.05 if (t % 3.8) < 3.67 else 0); c.restore()
# ---- K04: masada mektup; satır ipliğe döner, makas ipliği keser
def kare_k4(c, t):
    a, b = Z['K04']; T4 = T_k4(); ty = kel('K04', 'Bir dostuna')-.6; tk = kel('K04', 'Kızın')-.35; ts = kel('K04', 'bağlamamıştı')-.05; bir = ts+1.15; m = sm(t, tk, tk+.9); c.save(); kam(c, 940, 700, 1.30+.04*sm(t, T4, b+1)); s_b.oda_b(c, t, 0, makas_=0, katli_=0, deste_=False)
    MX, MY = 900, 850; c.save(); c.translate(MX, MY+20*m); c.rotate(-2.5); c.scale(1, .80-.12*m); kagit(c, _d(-270, -190, 270, 190, 3), rgb('fbf3df'), 12)
    yz = ln(t, T4+.5, tk-.1)*6
    for i in range(6):
        q = max(0., min(1., (yz-i-.2*(i > 0))/(1-.2*(i > 0)))); L = (430, 400, 440, 380, 420, 300)[i]
        if q > 0 and not (i == 5 and m > 0): s = np.linspace(0, q, 50); c.drawPath(yol(list(zip(-220+L*s, -130+48*i+7*np.sin(s*70+i)*np.sin(s*23+2*i)))), kalem(rgb('4a3f63'), 4))
    c.restore()
    if m <= .5:                                                                            # yazan el
        i = min(5, int(yz)); q = min(1., yz-i); L = (430, 400, 440, 380, 420, 300)[i]; px, py = MX-220+L*q, MY+(-130+48*i)*.8-0; w_ = sm(q, 0, .2) if i else 1.; q = max(0., (q-.2)/.8) if i else q; Lo = (430, 400, 440, 380, 420)[i-1]; px, py = (MX-220+Lo*(1-w_), MY+(-130+48*(i-1+w_))*.8-22*math.sin(math.pi*w_)) if w_ < 1 else (MX-220+L*q, py); g = 1-sm(t, T4+.1, T4+.6)+sm(t, tk-.05, tk+.45); c.save(); c.translate(700*g, 260*g); kagit(c, yol([(px, py), (px+16, py-26), (px+196, py-226), (px+176, py-238), (px+4, py-22)], True), rgb('f4ead6'), 9); kagit(c, yaprak(px+70, py-90, -.86, 210, 30), rgb('dfe8ea'), 8); s_b.el_b(c, px+205, py-30, 2.92, 1.05, -1, .75); c.restore()
    if m > 0:                                                                              # iki kâğıt insan ve aralarındaki iplik
        kes = t > ts; X1, X2, Y = 640, 1180, 930; o = yay(ln(t, tk+.1, tk+1.0)); y1, y2 = Y-.66*300, Y-.66*300; yu = 46*sm(t, ts+.7, ts+2.4)
        for z_, f in ((0, lambda: insan(c, 0, 0, .74, -1, t, **{**PRENS, **dict(kb=(40, 150), ka=(-10, 160), gul=.1)})), ): c.save(); c.translate(X2, Y); c.scale(1, max(.02, o)); f(); c.restore()
        c.save(); c.translate(X1, Y-yu); c.scale(1, max(.02, o)); kiz(c, 0, 0, .74, 1, t, kb=(60, 120), ka=(20, 160), gul=.1+.5*sm(t, ts+.4, ts+1.2), basa=-.12*sm(t, ts+.4, ts+1.2)); c.restore(); xa, xb = X1+16, X2-16; ya = Y-215
        if not kes: s = np.linspace(0, 1, 190); yb = ya+34*np.sin(np.pi*s)*(1-.9*m); xs = xa+(xb-xa)*s; x0, y0 = MX-220+300*s, MY+110*.8*0+90+7*np.sin(s*70+5)*np.sin(s*23+10); (c.drawPath(yol(list(zip(x0+(xs-x0)*m, y0+(yb-y0)*m))), kalem(kar(rgb('4a3f63'), ALTIN, m), 4+3*m)))
        else:
            v = t-ts; [c.drawPath(yol([(x0+z_*L_*q, y0+260*min(1, v*1.6)**2*q*q*.55+8*math.sin(q*6+t*2)) for q in np.linspace(0, 1, 24)]), kalem(ALTIN, 6)) for x0, z_, L_, y0 in ((xa, 1, 236*(1-.4*min(1, v)), ya-yu), (xb, -1, 236*(1-.4*min(1, v)), ya))]
        gm = sm(t, tk+.7, ts-.35); br = sm(t, bir, bir+.9); gi = sm(t, bir+.9, bir+1.7); ac = .50*(1-sm(t, ts-.18, ts))+.03; mx, my = 910+430*(1-gm)+240*br, ya+150+330*(1-gm)+64*br; an = -math.pi/2-.10-.85*br; makas(c, mx, my, an, 1.05, ac, 20*(1-br)+6); s_b.el_b(c, mx+96+60*br+560*gi, my+150-20*br+200*gi, -2.15-.35*br, 1.0, -1, .8*(1-br)+.05); s_b.el_b(c, 250-560*(1-gm)-620*gi, 960+60*gi, -.10, 1.0, 1, .15)
    c.restore()
# ---- K05: ışık gözyaşı
def kare_k5(c, t):
    a, b = Z['K05']; T5 = T_k5(); tl = a+.15; ta = kel('K05', 'ilk')-.1; k = sm(t, ta, ta+.6); isk = sm(t, ta+.35, ta+1.3); du = max(0., t-(b+.15)); z = ara(t, [(T5, (960, 540, 1.)), (tl+1.2, (960, 540, 1.03)), (ta+.3, (800, 420, 1.62)), (b+.6, (800, 420, 1.66))]); zemin(c, rgb('8fc7d6'), (0, 0, 0, 1080, rgb('fbe6c0'))); c.save(); kam(c, *z); gunes(c, 1420, 420, 330, t, h=12); parla(c, 1420, 420, 900, rgb('fff0c8'), .35); [bulut(c, x+5*(t-T5), y, s, rgb('fdf3df'), 9, i, .95) for i, (x, y, s) in enumerate(((240, 180, 1.1), (1050, 900, 1.3), (1700, 860, 1.)))]
    q = sm(t, tl, tl+1.3); s = 2.35; X, Y = 660, 1330+8*math.sin(t*1.1); c.saveLayerAlpha(None, int(255*.74)); insan(c, X, Y, s, 1, t, ust=USTS, etek=(ETS, 190, 220, .1*math.sin(t)), sactur='uzun', sac_=dict(L=235, n=12, a0=2.2, dal=.14), sacr=SACS, kolr=USTS, h=11, gul=.2+.3*q, kas=.6, yanak=.4, basa=-.10-.12*q+.10*k, kb=(66+48*q, 110-150*q), ka=(40+50*q, 140-190*q), bak=.3, goz=(1.-.25*k) if (t % 4.1) < 3.97 else 0, damla_=k if du <= 0 else 1, dolgu=kar(rgb('3f6f80'), rgb('ffe08a'), isk)); c.restore()
    bs = -.10-.12*q+.10*k; hx, hy = X+s*(12+30*math.sin(bs)), Y-s*425; dx, dy = hx+s*20, hy+s*22; (parla(c, dx, dy, 170*isk, rgb('ffe9a8'), .75*isk) if isk > 0 else None)
    if du > 0 and t < T_k6(): yy = dy+20+520*du*du; parla(c, dx, yy, 130, rgb('ffe9a8'), .8); kagit(c, damla(dx, yy, 13), rgb('ffe08a'), 8)
    c.restore()
# ---- K06: gemide
def guverte_yan(c, t, on=None, arka=None):
    """I01'deki küpeşte, gündüz."""
    zemin(c, rgb('a9d5da'), (0, 0, 0, 760, rgb('fbe6c0'))); kagit(c, skia.Path().addCircle(300, 250, 92), rgb('fff1cf'), 10); parla(c, 300, 250, 420, rgb('fff1cf'), .4); [bulut(c, x+5*(t-580), y, s, rgb('fdf3df'), 9, i, .95) for i, (x, y, s) in enumerate(((620, 160, .9), (1420, 240, .8)))]; dalga_kati(c, 664, 9, 380, t*.9, rgb('6db9b8'), 14, 8); dalga_kati(c, 720, 11, 450, -t*.8, rgb('58aaae'), 18, 9)
    kagit(c, _d(1390, -80, 1462, 700, 8), rgb('8a5b46'), 9); kagit(c, egri([(1462, 40, 's'), (1700, 90), (1980, 60, 's'), (1990, 470, 's'), (1700, 520), (1462, 470, 's')], True), KREM, 12); (arka() if arka else None)
    [kagit(c, egri([(x-7, 744, 's'), (x-4, 704), (x-10, 676), (x-4, 648, 's'), (x+4, 648, 's'), (x+10, 676), (x+4, 704), (x+7, 744, 's')], True), rgb('a87350'), 4) for x in range(640, 1390, 58)]; kagit(c, _d(590, 630, 1396, 650, 8), rgb('b98a5e'), 6); kagit(c, egri([(550, 684, 's'), (690, 708), (1400, 734), (W+80, 734, 's'), (W+80, 1100, 's'), (900, 1100, 's'), (740, 960), (620, 814)], True), rgb('7d4a38'), 14); [c.drawPath(yol([(640+40*i, 774+46*i), (W+80, 788+46*i)]), kalem(rgb('5a3328'), 4)) for i in range(4)]; kagit(c, yol([(562, 696), (W+80, 750), (W+80, 770), (576, 720)], True), rgb('d9a441'), 4); (on() if on else None); dalga_kati(c, 936, 15, 450, t*.9, rgb('3f929c'), 22, 10)
def kare_k6(c, t):
    a, b = Z['K06']; tk = kel('K06', 'Köpüğe')-.2; tb = kel('K06', 'biliyormuş')-.1; ti = kel('K06', 'Kız')-.35; to = kel('K06', 'gelini alnından')-.1; tp = kel('K06', 'prense')-.3; s = 1.12; CX, CY, CZ = ara(t, [(T_k6(), (960, 540, 1.)), (tk+.2, (960, 540, 1.02)), (ti, (900, 500, 1.12)), (to+.4, (840, 400, 1.42)), (tp+1, (840, 400, 1.46))]); c.save(); kam(c, CX, CY, CZ)
    in_ = sm(t, ti, to+.1); op = sm(t, to, to+.45)*(1-sm(t, tp-.35, tp+.2)); sr = sm(t, to+.1, to+.5); ey = sm(t, a+.3, a+1.); ge = sm(t, tp-.2, tp+.6)
    def arka():
        insan(c, 1190, 716, s, -1, t, **{**PRENS, **dict(kb=(60, 118), ka=(40, 150), basa=.05+.34*ey-.32*ge, gul=-.35, kas=.7, goz=(.9 if (t % 4.3) < 4.17 else 0), bak=.3)})
        gelin(c, 860, 716, s, -1, t, sal=.03, kb=(66, 122), ka=(44, 146), basa=.05+.32*ey-.16*op, gul=-.25+.5*sr*op, kas=.6, goz=(.9-.85*op) if (t % 3.9) < 3.78 else 0, sac_=dict(L=190, n=10, a0=1.95+.26*sr*(1-.5*sm(t, tp, tp+1)), dal=.12+.25*sr))
    def on():                                                                              # suda kalan son köpük
        pass
    guverte_yan(c, t, on, arka); [kagit(c, skia.Path().addCircle(180+58*i+14*math.sin(i*3+t*.6), 850+34*math.sin(i*2.3)+5*math.sin(t*1.4+i), 9+7*abs(math.sin(i*1.9))), KOPUK, 4) for i in range(9)]
    if in_ > 0: x = -330+(652+330)*in_+16*op; y = 330+(476-330)*in_-150*math.sin(math.pi*in_)*(1-in_)-66*op+7*math.sin(t*1.4); hkiz(c, x, y, s*.98, t, 66*(1-in_)+10*op, 1, .70*sm(t, ti, ti+.5), .2, kb=(70+34*op, 60+10*op), ka=(-50, 90), basa=-.04+.26*op, gul=.3+.25*op, goz=1-.9*op, h=8)
    c.restore()
def _k5_damla():
    """K05'in düşen damlası T_k6 anında ekranın neresinde: geçiş oradan devralır."""
    b = Z['K05'][1]; bs = -.10-.12+.10; X, Y, s = 660, 1330+8*math.sin(T_k6()*1.1), 2.35; dx, dy = X+s*(12+30*math.sin(bs))+s*20, Y-s*425+s*22; yy = dy+20+520*(T_k6()-b-.15)**2; return 960+(dx-800)*1.66, 540+(yy-420)*1.66
def kare_k6w(c, t):
    """Damlayla aşağı: gök kayar, altından gemi gelir."""
    T6 = T_k6(); u = sm(t, T6, T6+1.35)
    if u >= 1: return kare_k6(c, t)
    c.save(); c.translate(0, -H*u); kare_k5(c, t); c.restore(); c.save(); c.translate(0, H*(1-u)); c.clipRect(skia.Rect.MakeLTRB(-60, 0, W+60, H)); kare_k6(c, t); c.restore()
    s_ = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, H*(1-u)-190), (0, H*(1-u)+190)], [renk(rgb('fbe6c0'), 0), renk(rgb('fbe6c0'), min(1, u*7)), renk(rgb('fbe6c0'), 0)])); c.drawRect(skia.Rect.MakeLTRB(-60, H*(1-u)-190, W+60, H*(1-u)+190), s_); xa, ya = _k5_damla(); y_ = sm(u, 0, .7); x, y = xa+(800-xa)*y_, ya+(640-ya)*y_+60*math.sin(math.pi*u)-120*u; parla(c, x, y, 130, rgb('ffe9a8'), .8*(1-sm(u, .8, 1))); kagit(c, damla(x, y, 21.6), rgb('ffe08a'), 8, 1-sm(u, .8, 1))
def kare_k6b(c, t):
    """Üçüncü kez aynı iki yüz: bu kez kız saydam, prens içinden bakar."""
    a, b = Z['K06']; tp = kel('K06', 'prense')-.2; tg = kel('K06', 'Prens onu')-.15; T7 = T_k7(); zemin(c, rgb('9fd6d4'), (0, 0, 0, 800, rgb('fdf0cf'))); bulut(c, 420+5*(t-T7), 170, 1.1, rgb('fdf3df'), 9, 2); bulut(c, 1330+5*(t-T7), 130, .9, rgb('fdf3df'), 9, 5); dalga_kati(c, 640, 10, 380, t*.9, rgb('6db9b8'), 14, 9); dalga_kati(c, 740, 13, 450, -t*.9, rgb('4aa0a4'), 18, 9)
    gu = sm(t, tp, tp+.7); isk = math.exp(-((t-tg-.55)/.42)**2); s_h.ikiyuz(c, t, 1., gul=.1+.85*gu-.75*sm(t, tg+1.3, tg+2.2), kas=.5, pg=-.25+.55*isk, pb=.24*(1-sm(t, tp-.2, tp+.9)), say=1., pbak=-.25, kg=1-.55*sm(t, tg+1.4, T7+.6)); dalga_kati(c, 985, 15, 520, t+1, rgb('2f8089'), 28, 10)
    if -.6 < t-tg < 2.4: v = t-tg; parla(c, 500+900*v, 540-60*math.sin(v*1.3), 480, rgb('ffe9a8'), .85*sm(v, -.6, 0)*(1-sm(v, 1.5, 2.4)))   # D08'deki ışık, bu kez kızdan prense
# ---- K07: gemi uzaklaşır; deniz yaprak olur
def acik_deniz(c, t):
    a, b = Z['K07']; T7 = T_k7(); u = ln(t, T7, b+3); zemin(c, rgb('8fc7d6'), (0, 0, 0, 700, rgb('fbe0b4'))); gunes(c, 1240, 560, 300, t, h=12); [bulut(c, x+6*(t-T7), y, s, rgb('fdf3df'), 9, i, .95) for i, (x, y, s) in enumerate(((330, 190, 1.1), (900, 120, .8), (1660, 230, 1.)))]; dalga_kati(c, 640, 9, 330, t*.9, rgb('7cc3bf'), 14, 7); s = .92-.52*u**.8; c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -60, W+60, 716)); gemi(c, 860+430*u, 706-44*u+4*math.sin(t*1.3), s, t, 1.1*math.sin(t), 0, 28, 0, 0, h=7); c.restore(); dalga_kati(c, 700, 12, 390, -t*.8, rgb('58aaae'), 18, 8); dalga_kati(c, 800, 15, 460, t*.8+1, rgb('3f929c'), 22, 9); dalga_kati(c, 930, 19, 520, -t*.7+2, rgb('2c7682'), 26, 10)
    for i in range(16): r = np.random.default_rng(40+i); parca(c, 180+r.random()*1300+8*math.sin(t*.5+i), 860+r.random()*140+4*math.sin(t+i), 8+8*r.random(), r.uniform(0, 6), .5, 3, AK if i % 7 else MERCAN)
    for i, (x, y, s_) in enumerate(((330, 420, .62), (560, 330, .52), (150, 300, .48))): hkiz(c, x+(130+20*i)*(t-T7)*.55, y-34*(t-T7)*.5+10*math.sin(t*1.3+i), s_, t+i, 48, 1, .62-.10*i, kb=(120, -30), ka=(-50, 40), h=6)
def kare_k7(c, t):
    ty = t_yap(); u = 1-ln(t, ty, ty+2.7); (acik_deniz(c, t) if u >= .999 else s_b.oda_b(c, t, u, lambda q: acik_deniz(q, t), makas_=0))
def kare_k7w(c, t):
    T7 = T_k7(); u = sm(t, T7, T7+1.1)
    if u >= 1: return kare_k7(c, t)
    kare_k6b(c, t); e = 1090-1230*u; c.save(); p = _ust(e, t); golge(c, p, 26); c.clipPath(p, True); acik_deniz(c, t); c.restore(); c.drawPath(_ust(e, t, 0), kalem(KOPUK, 12))

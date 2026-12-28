"""D06-D08: batış, gece boyu suyun üstünde iki baş, sabah kıyı; ışık gibi geçen gülüş."""
from dunya import *; from dunya import _d; from saat import Z, kel; import s_d2
a_ = lambda i: Z[i][0]
MERMER = rgb('e6ece8')
def T_dal(): return a_('D06')-1.35                                                         # kare suya iner
def t_yuz(): return kel('D06', 'Bütün')-.35                                                # yeniden yüzey
def T_kiyi(): return a_('D07')-1.5
def prens(c, x, y, s, a, t, ton=None, yuz=1, **k): c.save(); c.translate(x, y); c.rotate(a); insan(c, 0, 395*s, s, yuz, t, **{**PRENS, **dict(ka=(-20, 150), kb=(24, 150), ay=((-20, 0), (20, 0)), ton=ton), **k}); c.restore()   # (x,y) boyun
def batis(c, t):
    T0 = T_dal(); a = a_('D06'); ks = kel('D06', 'Kız önce')-.3; hat = kel('D06', 'Sonra')-.1; ty = t_yuz(); ins = min(hat+.95, ty-1.45); zemin(c, rgb('1a5563'), (0, -200, 0, 1100, rgb('0d2f3a'))); isinlar(c, 1080, -120, t, 9, AK, .10, 1300, 1.7); r = np.random.default_rng(8)
    for i in range(9): v = (t-T0-.12*i); x, y = r.uniform(120, 1820), -160+r.uniform(150, 230)*v-120*(i % 3); c.save(); c.translate(x, y); c.rotate(r.uniform(-50, 50)+22*v*(-1)**i); kagit(c, _d(-70-8*i, -11, 70, 11, 3) if i % 3 else yol([(-60, -44), (66, -30), (40, 52), (-30, 40)], True), kar(KAHVE if i % 3 else KREM, rgb('0d2f3a'), .35), 10); c.restore()
    k = sm(t, ins, ins+.75); uc = ln(t, ins+.55, ty+.25); cek = 1150*uc*uc; px, py = 1130-40*sm(t, a, hat), -260+800*(1-(1-ln(t, T0+.3, ins))**1.8)-cek; vv = sm(t, ty, ty+1.05); py = max(py, -140+1330*vv+150-420*vv) if t > ins+.55 else py
    if vv < .42: prens(c, px, py, 1.28, -24+16*sm(t, a, ins)-10*k, t, goz=0, ka=(-70+10*math.sin(t*1.3), -96), kb=(96+8*math.sin(t*1.1), -84), ay=((-34, -6), (30, -26)), basa=-.22, gul=0)
    for i in range(16): v = (t-a-.3-.23*i); s_ = 1-i/18.; (0 < v < 2.6 and t > a and kabarcik(c, px+62+26*math.sin(v*5+i), py+cek*0-40-300*v, (15-7*(i % 3))*s_, min(1, v*4)*min(1, 2.6-v)))
    sev = sm(t, ks, ks+.7)*(1-sm(t, hat, hat+.45)); kor = sm(t, hat, hat+.5); gx = 560+330*0+(px-150-560)*k; gy = 640+70*(1-sm(t, T0+.5, T0+1.8))-46*sev+(py+30-640)*k*(1 if t > ins else 0); gx = -260+(gx+260)*sm(t, T0+.35, T0+1.6)
    ka, kb = ((40+70*sev, -30-74*sev), (70+50*sev, 40-62*sev)); ka = (ka[0]*(1-k)+128*k, ka[1]*(1-k)-6*k); kb = (kb[0]*(1-k)+140*k, kb[1]*(1-k)+46*k)
    if vv < .42: denizkizi(c, gx, gy, 1.34, 1, t, a0=1.25-.05*k+.30*uc, kiv=(.05, .15, .35), vur=.16+.22*k, hiz=2.4+6*k, basa=-.18*sev+.05*kor-.12*uc, ka=ka, kb=kb, sac_=dict(L=270, n=12, a0=2.3-.4*uc), gul=.4+.6*sev-1.3*kor, kas=.4*sev+1.*kor, goz=1.+.14*kor, agiz=.35*sev+.30*kor*(1-k), bak=.3)
    kabarciklar(c, t, 18, 4, 100, W-100, 90)
def kare_d6(c, t):
    T0, ty = T_dal(), t_yuz(); u = sm(t, T0, T0+1.15); v = sm(t, ty, ty+1.05)
    if u < 1:
        c.save(); c.translate(0, -420*u); s_d2.firtina(c, t); c.restore(); e = 1060-1240*u; c.save(); p = _ust(e, t); golge(c, p, 26); c.clipPath(p, True); batis(c, t); c.restore(); c.drawPath(_ust(e, t, 0), kalem(KOPUK, 12))
    elif v <= 0: batis(c, t)
    else:
        gece(c, t)
        if v < 1: e = -140+1330*v; c.save(); p = _ust(e, t); golge(c, p, 26); c.clipPath(p, True); c.translate(0, 420*v); batis(c, t); c.restore(); c.drawPath(_ust(e, t, 0), kalem(KOPUK, 12))
def _ust(e, t, k=1): x = np.linspace(-60, W+60, 64); y = e+30*np.sin(x/190.+t*2.1)+13*np.sin(x/77.-t*1.4); return yol(([(-60, H+500)] if k else [])+list(zip(x, y))+([(W+60, H+500)] if k else []), bool(k))
def safak(t): return sm(t, T_kiyi()-1.6, T_kiyi()+1.2)
def gok_d(c, t):
    q = sm(t, t_yuz()+.3, t_yuz()+2.); g = safak(t); ust = kar(kar(rgb('232a4c'), GECE, q), rgb('9fcfd0'), g); alt = kar(kar(rgb('454d70'), rgb('33407a'), q), rgb('fde3b8'), g); zemin(c, ust, (0, 0, 0, 800, alt))
    if g < 1:                                                                              # gece geçer: yıldızlar döner
        c.save(); c.translate(960, 760); c.rotate(-10*(t-t_yuz())); c.translate(-960, -760); r = np.random.default_rng(12); [yildiz(c, 960+R*math.cos(b), 760+R*math.sin(b), 4+5*r.random(), KREM, (1-g)*q*(.45+.55*r.random())) for R, b in ((240+1150*r.random()**.7, r.uniform(0, 6.283)) for _ in range(150))]; c.restore()
def ikibas(c, t, x, y, s=1.5):
    """Kız onun başını suyun üstünde tutuyor."""
    sl = 4*math.sin(t*1.3); prens(c, x+96, y+58, s, -58+sl, t, goz=0, basa=-.10, kb=(60, 150), ka=(-30, 150), gul=0); denizkizi(c, x-150, y-34, s*1.04, 1, t, a0=1.45, kiv=(0, .1, .2), basa=-.06+.05*math.sin(t*.8), ka=(140, 74), kb=(150, 98), sac_=dict(L=215, n=11, a0=2.55), gul=.05, kas=.35, bak=.35, goz=.95 if (t % 3.1) < 2.95 else 0)
def denizler(c, t, y=(690, 800, 905), g=0., on=None):
    A = 1-.55*g; k = [kar(a, b, g) for a, b in ((rgb('2b4f7a'), rgb('6db9b8')), (rgb('203f68'), rgb('4aa0a4')), (rgb('162d50'), rgb('2f8089')))]; dalga_kati(c, y[0], 26*A, 470, t*1.2, k[0], 17, 9); dalga_kati(c, y[1], 34*A, 540, -t*1.4, k[1], 23, 10); (on() if on else None); dalga_kati(c, y[2], 40*A, 610, t*1.5+2, k[2], 30, 12)
def gece(c, t):
    vv = sm(t, t_yuz(), t_yuz()+1.05); y = min(690, -140+1330*vv+70)+16*math.sin(t*1.4); gok_d(c, t); (vv < 1 and vv >= .42 and y < 660 and ikibas(c, t, 960, y)); denizler(c, t, g=safak(t), on=(lambda: ikibas(c, t, 960, y)) if vv >= .42 and y >= 660 else None)
# ---- kıyı
def t_birak(): return T_kiyi()+1.5
def t_mer(): return kel('D07', 'mermer')-.35
def t_sak(): return kel('D07', 'Kız kayaların')-.3
def t_bir(): return kel('D08', 'çevresindeki')-.1                                          # gülüşün başladığı an
KUM = rgb('f0d9a8'); GELR = rgb('c9dfe8'); KIZ2 = dict(sacr=((92, 56, 40), (66, 38, 30)))
def limon(c, x, y, s, t, i=0):
    kagit(c, serit(np.array([(x, y), (x+6*s, y-70*s), (x-4*s, y-150*s)]), np.array([26*s, 19*s, 13*s])), rgb('8a5a3c'), 6); r = np.random.default_rng(i+3); P = [(x+math.cos(b)*92*s*(1+.12*(j % 2)), y-215*s+math.sin(b)*82*s*(1+.12*(j % 2))) for j, b in enumerate(np.linspace(0, 2*np.pi, 16, endpoint=False))]; kagit(c, egri(P), rgb('5f9a6d'), 9)
    for j in range(16): b, q = r.uniform(0, 6.28), r.uniform(10, 74); kagit(c, yaprak(x+math.cos(b)*q*s, y-215*s+math.sin(b)*q*s, b+.1*math.sin(t+j), 38*s, 12*s), kar(rgb('5f9a6d'), rgb('8dbf86') if j % 2 else rgb('3f7a58'), .6), 3)
    for j in range(7): b, q = j*2.4+i, 24+9*j; kagit(c, yaprak(x+math.cos(b)*q*s-13*s, y-212*s+math.sin(b)*q*.85*s, .35, 30*s, 13*s), rgb('f6cf4e'), 5)
def yapi(c, x, y, s=1.):
    """Beyaz yapı: üç kemerli uzun bir ev, kiremit çatı."""
    kagit(c, _d(x-300*s, y-190*s, x+300*s, y+40*s), rgb('fbf6ea'), 10); kagit(c, yol([(x-336*s, y-186*s), (x-268*s, y-262*s), (x+268*s, y-262*s), (x+336*s, y-186*s)], True), rgb('d9755a'), 8)
    for i in range(5): q = x+(-232+116*i)*s; p = skia.Path(); w, h = 35*s, 128*s; p.moveTo(q-w, y); p.lineTo(q-w, y-h*.6); p.cubicTo(q-w, y-h*1.08, q+w, y-h*1.08, q+w, y-h*.6); p.lineTo(q+w, y); p.close(); c.drawPath(p, boya(rgb('c9b99f') if i != 2 else rgb('8a5a3c')))
def yatan(c, x, y, s, a, t, ton=None, **k):
    """Kalça yerde; gövde a derece yatık (0 dik oturur, -80 yatar); bacaklar kumda uzanır."""
    b = math.radians(-a); vx, vy = 196*math.cos(b)-6*math.sin(b)*1, 196*math.sin(b)+6*math.cos(b); L = (vx, -205+vy+16); c.save(); c.translate(x, y); c.rotate(a); insan(c, 0, 205*s, s, 1, t, **{**PRENS, **dict(ton=ton, ay=((L[0]-4, L[1]+3), (L[0]+4, L[1]-3))), **k}); c.restore()
def kaya(c, t):
    for P, k, h in (([(-60, 760, 's'), (20, 610), (120, 640), (190, 560), (300, 640), (380, 770), (430, 980, 's'), (-60, 980, 's')], rgb('7d8a92'), 14), ([(-60, 850, 's'), (70, 742), (170, 790), (262, 734), (372, 836), (470, 1010, 's'), (-60, 1010, 's')], rgb('5f6d78'), 18)): yield P, k, h
def kisi_yuru(c, x, y, s, yon, t, hiz, **k): q = math.sin(t*7)*hiz; insan(c, x, y-6*abs(q), s, yon, t, ay=((-14-34*q, -10*max(0, q)), (16+34*q, -10*max(0, -q))), **k)
def kare_d78(c, t):
    T0 = T_kiyi(); tb = t_birak(); g = safak(t); g2 = sm(t, T0, T0+1.3); pan = sm(t, T0-.0, T0+2.0); gok_d(c, t); a8, b8 = Z['D08']; tm, ts, tg = t_mer(), t_sak(), t_bir(); sx = 2100*(1-pan)
    kagit(c, skia.Path().addCircle(560, 520-330*sm(t, T0-1.6, T0+7), 70), rgb('fff1cf'), 12, g2)
    bulut(c, 900+8*(t-T0)+.2*sx, 170, 1.15, rgb('fdf3df'), 9, 3, g2); bulut(c, 1560+6*(t-T0)+.2*sx, 250, .85, rgb('fdf3df'), 9, 5, g2)
    c.save(); c.translate(sx*.7, 0); kagit(c, egri([(560, 760, 's'), (860, 640), (1200, 560), (1560, 520), (2060, 540, 's'), (2060, 1100, 's'), (560, 1100, 's')]), rgb('a9c79a'), 10); yapi(c, 1490, 548, 1.); limon(c, 1010, 640, 1.0, t, 1); limon(c, 1900, 590, 1.12, t, 2); limon(c, 1200, 612, .74, t, 4); c.restore()
    A = 1-.55*g; k = [kar(a, b, g) for a, b in ((rgb('2b4f7a'), rgb('6db9b8')), (rgb('203f68'), rgb('4aa0a4')), (rgb('162d50'), rgb('2f8089')))]; dalga_kati(c, 690, 26*A, 470, t*1.2, k[0], 17, 9)
    dalga_kati(c, 800+60*pan, 34*A, 540, -t*1.4, k[1], 23, 10)
    c.save(); c.translate(sx, 0); kagit(c, egri([(700, 1300, 's'), (690, 1010), (770, 900), (930, 842), (1180, 800), (1500, 764), (2160, 740, 's'), (2160, 1300, 's')]), KUM, 14); kagit(c, egri([(840, 1010, 's'), (905, 862), (990, 772), (1090, 760), (1190, 812), (1360, 868), (1900, 1010, 's'), (2100, 1300, 's'), (820, 1300, 's')]), kar(KUM, rgb('d9b985'), .35), 9); c.restore()
    bir = t > tb+.42; mr = sm(t, tm, tm+.8)*(1-sm(t, ts+.9, ts+1.7))
    if not bir: ikibas(c, t, 960+100*pan, 690+16*math.sin(t*1.4)*(1-pan)+30*pan)
    # ---- kıyıdakiler
    otur = sm(t, kel('D08', 'Prens')-.2, kel('D08', 'Prens')+.9); uy = sm(t, kel('D08', 'Prens')-.4, kel('D08', 'Prens')); X, Y = 1190, 858; gel = sm(t, a8-.5, a8+1.7); kal = sm(t, b8+.2, b8+1.0); ay_ = kal
    isk = lambda i: math.exp(-((t-tg-(.35, .65, .95, 0.12)[i])/.30)**2)                    # ışığın üstünden geçtiği an
    if bir:
        for i, (hx, col, sc, sr, et) in enumerate(((1668, rgb('b98a5a'), 1.0, (120, 116, 118), 0), (1782, rgb('8a86b8'), .98, (70, 46, 36), 1), (1896, rgb('6f9a8c'), 1.02, (40, 34, 38), 0))):
            v = ln(t, a8+1.3+.25*i, a8+3.1+.25*i); hiz = 1 if 0 < v < 1 else 0; xx = 2150+100*i-(2150+100*i-hx)*(v*v*(3-2*v)); gl = sm(t, tg+.2+.22*i, tg+.5+.22*i); v > 0 and kisi_yuru(c, xx, 838+6*i, sc*1.06, -1, t+i, hiz, ust=col, alt=rgb('8a6a50'), sacr=(sr, tuple(int(q*.7) for q in sr)), kirpik=et, gul=-.2+1.2*gl, kas=.5, basa=.06-.10*gl, kb=(60-20*gl, 90-40*gl), ka=(40, 120), **(dict(etek=(kar(col, KREM, .3), 170, 200, .04*math.sin(t*3)), sactur='uzun', sac_=dict(L=150, n=8)) if et else {}))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -60, W+60, 905))
        nef = 1+.012*math.sin(t*2.2)
        PZ = dict(goz=uy*(1 if (t % 4.1) < 3.98 else 0), basa=-.10*(1-otur)-.06*otur, gul=1.*sm(t, tg-.1, tg+.3), kb=(24+34*otur, 150-10*otur), ka=(-20-30*otur, 150+4*otur), agiz=0, kas=.5*otur); a_g = -46+38*otur; yatan(c, X, Y, 1.30*nef, a_g, t, **PZ)
        if mr > 0: c.save(); q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(X-700, 300, X+400-(1160)*(1-1), 1000)); e = X+330-1000*mr; q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(e, 200, X+500, 1000)); c.clipPath(q, True); yatan(c, X, Y, 1.30*nef, a_g, t, ton=MERMER, basa=-.10, kb=(24, 150), ka=(-20, 150)); c.restore()
        c.restore()
        if gel > 0:                                                                       # onu bulan kız
            v = ln(t, a8-.5, a8+1.9); hz = 1 if v < 1 else 0; xk = 2060-(2060-1532)*(v*v*(3-2*v)); eg = sm(t, a8+1.7, a8+2.4); gl = sm(t, tg-.05, tg+.35); kisi_yuru(c, xk, 852, 1.10, -1, t, hz, ust=GELR, etek=(GELR, 190, 205, .05*math.sin(t*3)+.10*hz), kusak=rgb('5f86b5'), yaka=AK, sactur='uzun', sac_=dict(L=190, n=10), **KIZ2, gov=.20*eg, basa=.16*eg, kb=(74+20*eg, 70+20*eg), ka=(50, 120), gul=.2+.8*gl, kas=.7*eg*(1-gl), agiz=.4*eg*(1-gl)*(1 if t < a8+3 else 0), kolr=GELR)
    # ---- kaya ve kız
    sk = sm(t, ts, ts+1.7); L_ = math.exp(-((t-tg-1.62)/.34)**2); sonr = sm(t, tg+1.9, tg+2.6)
    if bir and sk < 1: q = sk; TD_ = ts+.36; dn_ = max(.05, math.sin(math.pi/2*min(1., abs(t-TD_)/.13))); xk = 850+(250-850)*q; yk = 742+26*math.sin(t*1.5)*(1-q)+40*math.sin(math.pi*q)-20*q; c.save(); c.translate(xk, 0); c.scale(dn_, 1); c.translate(-xk, 0); denizkizi(c, xk, yk+30*0, 1.42, 1 if t < TD_ else -1, t, a0=1.4 if t < TD_ else 1.05, kiv=(0, .2, .3), vur=.2, basa=.10*(1-q), ka=(120, 30) if t < TD_ else (70, 60), kb=(136, 62) if t < TD_ else (60, 90), sac_=dict(L=230, n=11), gul=.4, kas=.3, bak=.2); c.restore()
    for i, (P, k_, h_) in enumerate(kaya(c, t)):
        c.save(); c.translate(-520*(1-pan), 0); kagit(c, egri(P), kar(k_, rgb('2a3350'), .6*(1-g)), h_); c.restore()
        if i == 0 and sk >= 1: ya = 726-10*sm(t, a8, a8+1)+3*math.sin(t*1.3)+26*sonr; denizkizi(c, 250, ya, 1.42, 1, t, a0=1.5, basa=-.04+.06*sonr, sac_=dict(L=200, n=10, a0=2.7), gul=.1+.7*L_-.7*sonr, kas=.5+.4*L_, bak=.4, goz=1.08 if (t % 3.9) < 3.78 else 0); [kagit(c, skia.Path().addCircle(212+q_*22, ya-150+abs(q_-1.6)*10+3*math.sin(t*2+q_), 13+3*math.sin(q_*2)), KOPUK, 4) for q_ in range(-1, 5)]
    c.save(); c.translate(0, 0); c.rotate(3.6*pan); y3 = 905+30*pan; ka_ = yay(ln(t, tb-.25, tb+.55)) if t < tb+.42 else 1; dal = math.sin(math.pi*ln(t, tb-.35, tb+1.5))**1.3 if tb-.35 < t < tb+1.5 else 0; dalga_kati(c, y3-430*dal, 40*A+30*dal, 610, t*1.5+2, k[2], 30, 12); c.restore()
    if tg-.2 < t < tg+2.8: bx = 1250-(t-tg)*1.0*640 if t > tg else 1250; ax = 1-sm(t, tg+2.2, tg+2.8); parla(c, bx, 610+60*math.sin((t-tg)*1.3), 460, rgb('ffe9a8'), .92*sm(t, tg-.2, tg+.15)*ax)

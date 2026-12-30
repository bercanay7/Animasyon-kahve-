"""E01-E02: su tası elden ele; tasın kuru dibi savaş düzeni olur; öndeki atlılar karşı safa döner."""
from ortak import *
import s_d
from s_d import RX, KUSAK, konus
TKK = .42; DIP = .72; SF = RX*DIP/1112.                                                   # tasın ölçeği; dibin yarıçapı; savaş alanı (1920x1080) dibe bu ölçekle sığar
def T0(): return s_d.T_ge()
def T_eg(): return Z['E01'][1]-.05                                                       # tas bize doğru eğilir
def T_sv(): return z_('E02')-.12                                                           # savaş alanı kareyi doldurdu
# ---- tas: s_d.kase'nin eğilebilen ve suyu azalan hâli (eg=0, su=1 iken onunla aynı)
def tas_(b, t, yuru, su=1., eg=0., H_=(), ic=None, suk=1.):
    cv, ry = math.cos(eg*1.571), lerp(104., 505., math.sin(eg*1.571))
    def _t(th, v): k = v/470.; w = RX*(1-.42*max(0, k)**2.); return w*math.sin(th), v*cv+ry*(1-.45*k)*math.cos(th)
    ku = lambda v0, v1: yol([_t(q, v0) for q in np.linspace(-1.571, 1.571, 41)]+[_t(q, v1) for q in np.linspace(1.571, -1.571, 41)], True); ci = lambda v, a=1.44: yol([_t(q, v) for q in np.linspace(-a, a, 41)])
    if cv > .03:
        if cv > .5: b.parca(yol([(-190, 440*cv), (190, 440*cv), (230, 520*cv), (-230, 520*cv)], True), rgb('8a5a22'), 'sirma', 20, 26, 14)
        b.parca(skia.Op(ku(0, 470), daire(0, 0, RX, ry), skia.PathOp.kUnion_PathOp), rgb('24407e'), 'kadife', 30, 120, 60); B_ = ku(56, 250); b.parca(B_, rgb('e58a3c'), 'atlas', 34, 30, 6, ton=(0, 120*cv, 0, 340*cv, rgb('ffd27a'))); b.save(); b.kirp(B_); b.parca(ku(196, 262), rgb('6a5a34'), 'kece', 36, 14, 8); b.parca(ku(212, 262), rgb('8a7a3e'), 'kece', 37, 10, 5); [b.dikis(ci(v), rgb('c8b060'), 8, 6, 1.8, .8, 1.) for v in (224, 236)]; x, y = _t(.16, 96); b.parca(daire(x, y, 20, 20*cv), rgb('ffe9a0'), 'atlas', 36, 14, 4); dt = .262; n0 = int(math.floor((yuru-1.3)/dt))
        for i in range(n0, n0+11):
            th = i*dt-yuru
            if abs(th) < 1.30: x, y = _t(th, 212); x2, y2 = _t(th+.05, 212); q = yuru*30+i*1.7; b.save(); b.tasi(x, y); b.don(math.atan2(y2-y, x2-x)); b.olc(max(.25, math.cos(th)), max(.05, cv)); fil_yan(b, 0, 0, .108, 1, q, hort=[(-440, -560), (-530, -500), (-600, -420), (-660, -350), (-712, -300), (-728, -262)], kulak=.4*math.sin(q*.8), t=t, tohum=i % 5+1, ortu=(KIZIL, LACI, rgb('6e2a5c'), ZEYTIN)[i % 4], kuleb=(LACI, rgb('8a2a3a'), HARDAL, KIZIL)[i % 4]); b.restore()
        b.restore(); [b.kordon(ci(v, 1.571), ALTIN, w, h=5) for v, w in ((52, 9), (254, 9), (36, 5), (272, 5))]; [gunes_(b, *_t(q, 330), 26*math.cos(q)+2, ALTIN, KIZIL, 12, 60) for q in np.linspace(-1.1, 1.1, 7)] if cv > .4 else None
    A = daire(0, 0, RX, ry); b.parca(A, rgb('17295a'), 'kadife', 60, 20, -10); b.save(); b.kirp(A); rr = ry/RX
    for k in (.3, .62, .9): v = k*300; b.dikis(daire(0, v*cv, RX*(1-.28*k), ry*(1-.28*k)), rgb('6d86c4'), 14, 12, 3, .7)     # iç duvarın dikişleri
    D_ = daire(0, 330*cv, RX*DIP, ry*DIP)
    if su < .98 or suk < 1: b.parca(D_, rgb('c79a56'), 'kece', 48, 30, 8, ton=('r', 0, 330*cv, 380, rgb('dcb873'))); (b.save(), b.kirp(D_), b.tasi(0, 330*cv), b.olc(SF, SF*lerp(rr, 1, sm(eg, .72, 1.))), b.tasi(-960, -540), ic(b), b.restore()) if ic and eg > .25 else b.dikis(daire(0, 330*cv, RX*.5, ry*.5), rgb('8a5f30'), 16, 10, 5)
    if su > .015:
        d = (1-su)*300; w = RX*lerp(.70, .93, su)*sm(su, -.02, .34); W_ = daire(0, 10*su+d*cv, w, w*rr*.925); (b.kat(suk) if suk < 1 else None); b.parca(W_, rgb('3f86a8'), 'atlas', 58, 30, 6, ton=('r', -120, -10+d*cv, 420, rgb('ffcf86'))); b.save(); b.kirp(W_)
        for a in H_:
            if 0 <= a < 1.3:
                for j in range(3):
                    q = a*1.5-.22*j
                    if q > 0: k = q*RX*.9; g = math.exp(-a*1.9); b.kordon(daire(0, 10+d*cv, max(4, k), max(1, k*rr*.93)), rgb('e8f6fa'), 7*g+1, a=min(1, g*1.3), h=7*g, met=.3)
        b.dikis(egri([(-300*w/RX, 6+d*cv), (-180*w/RX, -20+d*cv), (-40, -26+d*cv)], False), rgb('d8f0f4'), 22, 14, 4, .8); b.restore(); (b.restore() if suk < 1 else None)
    b.restore(); b.kordon(A, ALTIN, 15, h=7); b.kordon(daire(0, 3, RX*.94, ry*.88 if eg < .02 else ry*lerp(.88, .945, min(1, eg*3))), rgb('c98a2c'), 6, h=3)
def parmak_(b, x, y, zz, T, s=1.):
    b.save(); b.tasi(x, y); b.olc(-zz*s, s); b.parca(egri([(-70, 0), (-52, -30), (-16, -22), (2, 14), (0, 66), (-34, 88), (-66, 74), (-78, 36)]), T, 'ten', 98, 26, 14)
    for i in range(4): p = egri([(-24, -4+20*i), (20, -7+20*i), (44-4*abs(i-1.2), -3+20*i), (50-4*abs(i-1.2), 5+20*i), (42-4*abs(i-1.2), 13+20*i), (16, 14+20*i), (-24, 14+20*i)]); b.parca(p, T, 'ten', 104+i, 10, 8); b.ip(egri([(-8, 15+20*i), (20, 15+20*i), (42-4*abs(i-1.2), 13+20*i)], False), kar(T, (92, 34, 22), .7), 2.6, .8, 1.2)
    p = egri([(-58, -14), (-40, -44), (-10, -62), (10, -60), (12, -46), (-8, -34), (-22, -8)]); b.parca(p, T, 'ten', 112, 12, 9); b.ip(egri([(-22, -8), (-8, -34), (12, -46)], False), kar(T, (92, 34, 22), .7), 2.4, .7, 1.); b.restore()
# ---- sıradaki askerler
ASK = ((dict(sakal=rgb('5a3a22'), sakalt='yok', biyik=1.35, ten=rgb('cf9468'), en=1.06, burun=1.15, tohum=51), rgb('8a5a44'), lambda c: bork(c, False, rgb('f0e8d4'), rgb('c9a24a'), 90, .95)),
       (dict(sakal=rgb('2c1c16'), sakalt='kisa', sboy=.7, biyik=1.1, ten=rgb('b97b52'), en=1.16, burun=.95, tohum=52), rgb('4f6a66'), lambda c: sarik(c, -6, -76, 124, 78, rgb('ddd0ae'), rgb('7a4a34'), n=5, tepeh=40, tohum=52)),
       (dict(sakal=rgb('a59c8e'), sakalt='uzun', sboy=.42, biyik=1.1, yas=.9, ten=rgb('d09a72'), en=.96, burun=1.3, tohum=53), rgb('6b5a4c'), lambda c: bork(c, False, rgb('c8b48e'), rgb('5a4030'), 88, .72)))
MX = (0., 800., 1600.)
ASKE = (ASK[0], ({k: v for k, v in KIM['musa']['y'].items() if k not in ('cat', 'kas', 'gul', 'agiz', 'bak', 'goz')}, MUS, lambda c: sarik(c, 0, -76, tohum=52, **{**KIM['musa']['sar'], 'en': 128, 'boy': 78})), ASK[2])        # v6: tası içenlerden biri Musa
def _pas(t):
    """Tasın kimde olduğu: 0..2 arası yol; (x, y, eğim, su, [her askerin tutuşu], [içişi])."""
    T = T0(); a, c = z_('E01')+1.15, kel('E01', 'yorgun,')-1.05; p = sm(t, a, a+1.05)+sm(t, c, c+.95); x = p*800.; f = p-math.floor(p) if p < 2 else 0
    ic = [sm(t, T+1.45, T+1.95)*(1-sm(t, T+2.85, T+3.4)), sm(t, a+1.05, a+1.55)*(1-sm(t, c-.5, c)), 0.]; tut = [1-sm(t, a+.42, a+.75), sm(t, a-.1, a+.5)*(1-sm(t, c+.40, c+.72)), sm(t, c-.1, c+.5)]
    su = 1-.42*sm(t, T+1.9, T+2.9)-.36*sm(t, a+1.5, c-.4)-.12*sm(t, kel('E01', 'susuz')-.5, kel('E01', 'susuz')+.2)-.10*sm(t, T_eg()+.1, T_sv()-.25); return x, 815-238*max(ic)+34*math.sin(math.pi*f), .10*math.sin(2*math.pi*f)-.05*ic[1], su, tut, ic
def _sic_gok(b):
    gok(b, 1250, -420, rgb('e3bd76'), rgb('fff0c2'), 34, None, 16, tohum=21, ton=.06); b.parca(daire(1290, -34, 105), rgb('fff6d4'), 'atlas', 3, 50, 10); b.dikis(daire(1290, -34, 90), rgb('fffdf0'), 12, 10, 3.6)
def _sic_orta(b):
    P = [(-60, 500), (500, 470), (1100, 510), (1700, 460), (2400, 500), (2960, 480)]; q = tepe(b, P, rgb('c9a562'), h=5, kabH=16); tarla(b, q, P, 22, rgb('d2b06a'), rgb('b39a58'), 12, 150, .85, .15); r = _r(311); mizrak(b, np.linspace(20, 2880, 96)+r.uniform(-9, 9, 96), 560, 352, rgb('7a5636'), 5, rgb('fbf0d0'), 7, .07, (rgb('a8483a'), rgb('6e3a30'), rgb('c0803a')))
    for i in range(24):                                                                    # yorgun kalabalık: oturan, mızrağa yaslanan
        x = 60+i*122+r.uniform(-26, 26); y = 640+r.uniform(-16, 26)+(34 if i % 2 else 0); c = (rgb('9a6a4a'), rgb('6f7a66'), rgb('8a5546'), rgb('7a6a50'), rgb('a88a5a'))[i % 5]; Y = ASK[i % 3]; adam(b, x, y+104*(i % 2), .62, (1, -1)[int(r.integers(2))], c, kusak=(rgb('8c3a2a'), rgb('3f6a66'), rgb('b8862e'))[i % 3], yuzk=dict(Y[0], goz=.35, bak=(0, .8), tohum=60+i), baslik=Y[2], bas=.16, egil=.05, kol1=((-20, 80), (34, 60)), tohum=i)
    p = skia.Path(); [p.addCircle(x, 742+r.uniform(-8, 8), r.uniform(44, 62)) for x in np.linspace(-20, 2920, 40)]; p.addRect(skia.Rect.MakeLTRB(-60, 742, 2960, 1100)); p.setFillType(skia.PathFillType.kWinding); b.parca(p, rgb('d9b878'), 'kece', 16, 40, 22); b.pusla(rgb('f2dcab'), .22)
def gen(b, ad, f, w, h, k=1., x=0., y=0., a=1.):
    """w x h boyunda önbellekli katman."""
    key = ('gen', ad, b.S, k, w, h, getattr(f, '__module__', ''), getattr(f, '__qualname__', ''))
    if key not in _ON:
        while len(_ON) >= EN_COK: _ON.pop(next(iter(_ON)))
        q = Bez(b.S*k, w, h, saydam=True); f(q); _ON[key] = q.resim()
    else: _ON[key] = _ON.pop(key)
    b.koy(_ON[key], x, y, b.S*k, a)
def ter(b, x, y, u, s=1.):
    if 0 < u < 1: Y = y+46*u*u*s; b.parca(egri([(x, Y-13*s, 's'), (x+7*s, Y+2*s), (x, Y+9*s), (x-7*s, Y+2*s)]), rgb('bfe0ea'), 'atlas', 80, 6, 6)
def asker(b, i, t, cx, tx, ty, tut, ic, su):
    Y, kf, bs = ASKE[i]; s = 1.22; so = 6*math.sin(t*2.5+i*1.3); b.save(); b.tasi(MX[i], 446+so*.6); bust(b, 0, 0, s, 1, kf, None, None, cap=kar(kf, FIL, .5), kusak=(rgb('8c3a2a'), KIREM, rgb('3f6a66'))[i % 3], uz=760, tohum=51+i, omuz=1.02+.012*so/6)
    dx = np.clip((tx-MX[i])/420., -1, 1); g = .58-.30*ic; gk = kirp_goz(t, T0()+1.2+i*.9, T0()+3.7+i*1.3, T0()+6.1+i*.4, T0()+7.5+i*.7); a = .05*dx-.10*ic+.012*math.sin(t*1.7+i); b.save(); b.don(a); yuz(b, 0, 0, s, goz=max(.05, g*gk+.22*(tut > .5 and ic < .1)), bak=(.85*dx, .75-.5*ic), agiz=.16*(1-ic)*(.5+.5*math.sin(t*2.5+i*1.3)), kas=.35, cat=-.35, gul=-.25, **Y); b.save(); b.olc(s); bs(b); b.restore(); [ter(b, X, y0, ((t+f) % 2.4)/1.1, 1.1) for X, y0, f in ((104, -66, .3+i*.7), (-106, -50, 1.5+i*.5))]; b.restore(); b.restore()
def eller(b, i, t, tx, ty, tut, on):
    """Kollar tastan önce (on=False), parmaklar sonra."""
    if tut < .02: return
    Y, kf, _ = ASKE[i]; T = Y['ten']
    for zz in (-1, 1):
        hx, hy = lerp(MX[i]+zz*300, tx+zz*RX*TKK*.80, tut), lerp(1240, ty+122, tut)
        if not on: kol(b, [(MX[i]+zz*262, 900), ((MX[i]+zz*330+hx+zz*60)/2, max(1000, hy+130)), (hx+zz*24, hy+16)], 118, 72, kf, h=60, ten=T, els=2.6, a=-1.57-zz*.75, manset=rgb('d8c49a'))
        elif tut > .5: parmak_(b, hx, hy-14, zz, T, .95)
def e1(b, t):
    T = T0(); tx, ty, ta, su, tut, ic = _pas(t); eg = sm(t, T_eg(), T_sv()-.02); u = sm(t, T, T+1.75); Tk = kel('E01', 'susuz'); yb = 815+TKK*s_d._tas(0, 150)[1]
    z = math.exp(lerp(math.log(5.75/TKK), math.log(1.30), u)); w = (1/z-TKK/5.75)/(1/1.30-TKK/5.75); cx = lerp(0, tx+lerp(60, 90, sm(t, T+3, T+5))+90*sm(t, Tk-1.2, Tk-.2), w); cy = lerp(yb, 640, w); z *= 1-.08*math.sin(math.pi*min(1, tx/1600.)); k = sm(t, T_eg()+.05, T_sv()); z = math.exp(lerp(math.log(z), math.log(1/(SF*TKK)), k)); w2 = (1-k)**2; cx, cy = lerp(tx, cx, w2), lerp(ty, cy, w2)
    bas(b, 'e1gok', _sic_gok, pay=40); b.save(); kamera(b, cx, cy, z)
    if z < 9:
        b.save(); b.tasi(.45*cx-700, 0); gen(b, 'e1orta', _sic_orta, 2940, 1100, .8, -40, 0); b.restore()
        r = _r(312); [bulut(b, -500+560*i+40*math.sin(t*.4+i), 900+20*(i % 2), 1.1, rgb('ecd39c'), .7, tohum=i+300, ic=rgb('fff2cc'), h=20) for i in range(6)]
        # atın kuru dudağı tasa uzanır
        h = sm(t, Tk-1.1, Tk-.25); hx, hy = lerp(2520, 2010, h), lerp(330, 610, h)+8*math.sin(t*2.); b.save(); b.tasi(hx, hy); b.olc(-1, 1); at_boyun(b, 0, 0, [(-90, 110), (-190, 300), (-260, 620)], 190, 380, KIR, rgb('5a4c46'), 6); b.restore()
        for i in range(3):
            if abs(MX[i]-cx) < 1500: asker(b, i, t, cx, tx, ty, tut[i], ic[i], su)
        for i in range(3): eller(b, i, t, tx, ty, tut[i], False)
    b.save(); b.tasi(tx, ty); b.don(ta*(1-eg)); b.olc(TKK); tas_(b, t, (t-s_d.T_ka())*.11, su, eg, (), lambda c: saf(c, t)); b.restore()
    if z < 9:
        for i in range(3): eller(b, i, t, tx, ty, tut[i], True)
        b.save(); b.tasi(hx, hy-20); b.olc(-1, 1); at_bas(b, 0, 0, 1.75, .30+.26*h+.05*math.sin(t*5)*h, KIR, rgb('5a4c46'), .62, kulak=-.3, agiz=.35+.25*math.sin(t*5)*h, dizgin=rgb('8a4a34'), tohum=6, soluk=1.); b.restore()
    b.restore()
SICAK = isik_((.36, -.78, .60), (1.36, 1.16, .84), (.36, .33, .32), (.18, .13, .07), [], (1290, 170, 1600, ((255, 248, 210), (255, 220, 140), (214, 150, 80)), (0, .4, 1), .8), 1.0, ruz=.35)
# ---- E02: tasın dibinde iki saf
RENK = dict(os=(rgb('b0362e'), rgb('8a2a30'), rgb('efe4cc'), rgb('c9a24a')), ti=(rgb('1f4a56'), rgb('24605e'), rgb('dfe6e2'), rgb('4a2c1c')))
_AT = {}
def atlicik(k, S, ren, faz):
    """Küçük atlı çıkartması: k tip (0-2), ren 'os' ya da 'ti', faz 0-3."""
    a = (k, S, ren, faz)
    if a not in _AT:
        R = RENK[ren]; b = Bez(S*1.15, 230, 262, saydam=True); b.tasi(112, 238); b.olc(.36); f = faz*math.pi/2+.4; q = (rgb('9a6a44'), KIR, YAGIZ, DORU)[(k+(1 if ren == 'ti' else 0)) % 4]; b.dol = 2.2
        at(b, 0, 0, 1, 1, f, col=q, yele=kar(q, SIYAH, .6), yur=.85, ortu=R[0], tohum=k+3, dizgin=R[1], ortud=R[3] if ren == 'os' else rgb('e6dcc0')); igne(b, 70, -640, 470, .10, 13, rgb('f2ead8'), h=20); b.parca(egri([(64, -600, 's'), (-40, -590), (-150, -572, 's'), (-110, -536), (-160, -494, 's'), (-40, -506), (56, -500, 's')]), R[0], 'atlas', 30, 20, 12)
        binici(b, dict(ASK[k % 3][0], goz=1.1, bak=(.8, 0)), (lambda c: bork(c, False, R[2], R[3], 96, .9)) if k % 2 == 0 else (lambda c: kulah(c, -4, -62, R[2], R[3], uc=.55, en=96)), kaf=R[1], kusak=HARDAL, faz=f, bb=.58, kol_=((26, 60), (100, 20))); _AT[a] = b.resim()
    return _AT[a]
def _koy_at(b, k, ren, x, y, t, yon=1, s=1., hiz=0., i=0):
    fz, gn = hiz if isinstance(hiz, tuple) else (t*hiz, 1. if hiz else 0.); f = int((fz+i*1.7) % 4) if hiz else i % 2*2; hp = -7*gn*abs(math.sin((fz+i*1.7)*math.pi/2)); im = atlicik(k, b.S, ren, f); b.save(); b.tasi(x, y+hp); b.olc(s*yon, s); b.koy(im, -112, -238, b.S*1.15); b.restore()
def _saf_zemin(b):
    r = _r(321)
    for i in range(11): x, y = r.uniform(80, 1840), r.uniform(60, 1020); g = egri([(x+r.uniform(120, 230)*math.cos(q)*(1+.2*r.random()), y+r.uniform(60, 110)*math.sin(q)) for q in np.linspace(0, 6.28, 9)[:-1]]); b.parca(g, kar(rgb('c79a56'), (rgb('a9803e'), rgb('e2c17e'), rgb('b0925a'))[i % 3], .55), 'bez', 2, 20, 6, a=.8); b.dikis(g, rgb('8f6a34'), 11, 9, 2.6, .8)
    for i, R in enumerate((1060, 850, 640, 430)): b.kordon(daire(960, 540, R, R*.82), (rgb('8a5f30'), rgb('b98a44'))[i % 2], 7, met=0, h=3) if i % 2 == 0 else b.dikis(daire(960, 540, R, R*.82), rgb('7d5428'), 20, 13, 5)
def safi(yon, R, n, a=.72): return [(960-yon*R*math.cos(q), 560+R*.80*math.sin(q)) for q in np.linspace(-a, a, n)]
def saf(b, t):
    """Yukarıdan savaş düzeni: solda Osmanlı, sağda Timur; ortada öndeki Tatar atlıları."""
    b.parca(dik(-1400, -1300, W+1400, H+1300, 4), rgb('c79a56'), 'kece', 0, 1, 0, ton=('r', 960, 540, 1100, rgb('dcb873'))); bas(b, 'safz', _saf_zemin, .9, pay=170); T = z_('E02'); g = kel('E02', 'Öndeki')-.25; q0 = kel('E02', 'safına')-.28; so = sm(t, T-.1, T+.5); il = so*18+16*sm(t, T, g); ger = 46*sm(t, q0+.35, q0+1.0); L = []; yur = (4*min(t, g+.3)+3*max(0., min(t-q0-.35, .85)), so*(1-sm(t, g+.02, g+.3))+sm(t, q0+.35, q0+.5)*(1-sm(t, q0+.95, q0+1.2)))
    for j, (R, n) in enumerate(((850, 6), (680, 5))):
        L += [(y, 0, (i+j) % 3, 'os', x+il-ger, 1, yur, i+j*3) for i, (x, y) in enumerate(safi(1, R, n))]; L += [(y, 0, (i+j+1) % 3, 'ti', x-il*.6, -1, 0, i+j*5) for i, (x, y) in enumerate(safi(-1, R, n))]
    n = 7
    for i in range(n):                                                                    # öndekiler: yürür, ortadan katlanır, döner, renk değiştirir
        o = abs(i-(n-1)/2); y = 215+118*i; x0 = 640-12*o; tq = q0+.21*o; x = x0+il+(1165-x0)*sm(t, g, tq+.12)+40*sm(t, tq+.25, tq+.9); c = math.cos(math.pi*ln(t, tq, tq+.34)); L.append((y+4, 1, i % 3, 'os' if c > 0 else 'ti', x, math.copysign(max(.16, abs(c)), c), (3*min(t, g)+8*max(0., min(t-g, tq+.9-g))+3*max(0., t-tq-.9), so), i))
    for X, Y_, s in ((1660, 420, .20), (1700, 760, .22)): L.append((Y_, 2, s, None, X-il*.5, 1, 0, 0))
    for y, tip, k, ren, x, yon, hz, i in sorted(L, key=lambda q: q[0]):
        if tip == 2: fil_yan(b, x, y, k, 1, .4*math.sin(t), t=t, kulak=.4*math.sin(t*2.2), ortu=rgb('1f4a56'), kuleb=rgb('24605e'))
        else: _koy_at(b, k, ren, x, y, t, yon, 1.02 if tip else .96, hz, i)
        if tip == 1 and g+.2 < t < q0+.21*abs(i-3)+.9: u = (t*2.4+i*.37) % 1; bulut(b, x-yon*(90+60*u), y-6, .22+.2*u, rgb('f0d79c'), .7*(1-u)*sm(u, 0, .22)*sm(t, g+.2, g+.5)*(1-sm(t, q0+.21*abs(i-3)+.5, q0+.21*abs(i-3)+.9)), tohum=i+330, h=30)
    b.isik(tum(), (255, 232, 180), .16*math.exp(-abs(t-T)*6))
SAFI = isik_((-.42, -.72, .58), (1.30, 1.10, .82), (.36, .33, .32), (.14, .10, .06), [], (960, 520, 1500, ((255, 236, 180), (240, 190, 110), (150, 90, 50)), (0, .45, 1), .45), 1.0, ruz=.3)
def sahne(t, S):
    b = Bez(S); T = T0()
    if t < T_sv(): e1(b, t); L = harman(harman(KUSAK, SICAK, sm(t, T+.3, T+1.6)), SAFI, sm(t, T_eg()+.2, T_sv())); return b, L, None
    saf(b, t); D_ = [halka(S, 960, 540, 60+1500*(t-q), 11*math.exp(-(t-q)*3.2)) for q in (z_('E02')-.02, z_('E02')+.62) if 0 < t-q < .9]; return b, SAFI, topla(*D_) if D_ else None
kare = kareci(sahne)
def olay():
    T = T0(); a, c = z_('E01')+1.15, kel('E01', 'yorgun,')-1.05; q = kel('E02', 'safına')-.28
    return [(T+.2, 'esinti sıcak', .4, 9.), (T+1.9, 'yudum', .5, .9), (a+.45, 'tas el değiştirir', .4, .3), (a+1.5, 'yudum', .4, .8), (c+.45, 'tas el değiştirir', .4, .3), (kel('E01', 'susuz')-.2, 'at soluğu', .6, 1.), (T_eg(), 'tas döner', .4, .9), (z_('E02')-.02, 'davul', 1., .8), (z_('E02')+.62, 'davul', .9, .8), (kel('E02', 'Öndeki')-.25, 'at sürüsü tırıs', .7, 2.6), (q, 'kumaş katlanır', .8, .6), (q+.5, 'at sürüsü durur', .5, .8)]
__all__ = [n for n in globals() if not n.startswith('__')]

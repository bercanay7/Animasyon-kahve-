"""D: bahaneler. Gül yaprağı suya, suyun halkası kemere, sarmaşık kaftana, kaftanın dalgası denize döner. Yerel eksen C ile aynı (y+OY)."""
from ortak import *; from saat import *
import s_c
OY = 950.; Y0 = 2330.; X0 = 1400.; O = (1400., 2080.); GUL = (1596., 610.); YX = 1480.; DER = (176, 124, 82); TEN = (243, 214, 186); ALT = (226, 170, 76)
def hut_kalk(): return kel('D01', '"O gül')-1.15
def tl(): return Z['D02'][0]-.35                                                         # yaprak suya değer
def tp(): return Z['D02'][1]+.45                                                         # ördek suya atlar
def T4(): return Z['D03'][1]+1.3
def T5(): return Z['D04'][1]+1.3
def kam1():
    a, b = Z['D01']; e3 = Z['D03'][1]; return [(a-.8, a+.6, 1470, 600, 1.72), (b-.1, tl()+.35, 1560, 2140, 1.30), (tp()-.5, tp()+1.6, X0+30, 1955, 1.14), (tp()+2.2, e3-.5, X0+60, 1990, 1.30), (e3-.4, e3+1.25, O[0], O[1]+30, 2.3)]
PET = [(kt, i, 360*(i+r)/n, L) for kt, (n, r, L) in enumerate(((8, 0, 100), (7, .4, 76), (5, .1, 50))) for i in range(n)]; SP = 4
def petal(c, q, col): y = yol([(0, 0), (-q*.34, -q*.42), (-q*.26, -q*.88), (0, -q*.80), (q*.26, -q*.88), (q*.34, -q*.42)], True); c.drawPath(y, dolgu(col)); c.drawPath(y, kalem(TAH, 2.4)); c.drawLine(0, -q*.1, 0, -q*.58, kalem(kar(col, TAH, .35), 2))
PC = (kar(MER, TAH, .12), MER, kar(MER, AK, .35))
def yaprak_yeri(t):                                                                      # son yaprağın yolu
    a, b = Z['D01'][1]-.15, tl(); u = max(0., min(1., (t-a)/(b-a))); return GUL[0]-10-(GUL[0]-10-YX)*u+75*math.sin(u*9)*math.sin(math.pi*u), GUL[1]+110+(Y0+4-GUL[1]-110)*u**1.35, .5*math.sin(u*11)*(1-u)+(1.57 if u >= 1 else 1.57*u), u
def d1(k, c, d, t):
    a, b = Z['D01']; s = 2.05; x, y = GUL
    if t < tl()+.5:
        if t > a-.6:                                                                      # gül açılır, dökülür
            ab = kel('D01', 'güle')-.6; df = kel('D01', 'haftaya')-.1; dt = (b-.35-df)/len(PET); sira = sorted(range(len(PET)), key=lambda i: ((i*13) % 20)+(100 if i == SP else 0)); f = {i: df+dt*n_ for n_, i in enumerate(sira)}; f[SP] = b-.15
            P_ = bez((1596, 735), (1610, 700), (1590, 660), (1596, 620), 12); sap(c, P_, 15, ZUM, sm(t, a-.5, a+.1))
            for i, (kt, _, an, L) in enumerate(PET):
                g = yay((t-ab-.28*kt-.05*(i % 8))/.9)
                if g > .02 and t < f[i]: c.save(); c.translate(x, y); c.rotate(an+5*math.sin(t*1.1+i)*.5); c.scale(s*(.35+.65*g), s*g); petal(c, L, PC[kt]); c.restore()
            t > ab-.3 and (c.drawCircle(x, y, 26, dolgu(ALT)), c.drawCircle(x, y, 26, kalem(TAH, 2.6)))
            for i, (kt, _, an, L) in enumerate(PET):
                u = t-f[i]
                if u >= 0 and i != SP and u < 3: r = math.radians(an); X = x+math.sin(r)*L*.4*s+45*math.sin(u*3.1+i)-20*u; Y = y-math.cos(r)*L*.4*s+70*u+210*u*u; c.save(); c.translate(X, Y); c.rotate(an+60*math.sin(u*2.6+i)); c.scale(s*.8, s*.8*(.45+.55*abs(math.cos(u*2.4+i)))); c.translate(0, L*.4); petal(c, L, PC[kt]); c.restore()
            q = (t-(a-.6))/1.0; oy = 62; soy = t > kel('D01', '"Ben')-.05; X, Y = 1604, 660                                 # bülbül
            if soy:                                                                       # ötüş: gagadan çıkan ince sarmallar
                u0 = t-kel('D01', '"Ben'); gx, gy = X-92, Y-86; f_ = lambda v: (gx-20*v-60*v*v+30*math.sin(v*7-t*2.4)*min(1, v*3), gy-26*min(1, v*6)-215*v); n_ = 30; vm = min(1, u0/1.3)
                serit(c, np.array([f_(v*vm) for v in np.linspace(0, 1, n_)]), np.linspace(2, 6, n_), KOB)
                for i in range(7): v = ((u0*.42+i/7) % 1.); v < vm and u0*.42 > v-.02 and (yildiz(c, *f_(v), (15+7*(i % 3))*sm(v, 0, .2)*(1-sm(v, .85, 1)), (MER, KOB, TUR)[i % 3]))
            gc_ = sm(t, a-.55, a+.35); kus(c, 'bulbul', 1596+(X-1596)*gc_, 677+(Y-677)*gc_, 1.38+.62*gc_, donus(1+sm(t, a-.5, a-.2)) if t < a-.2 else -1, egim=-.42+.05*math.sin(t*2.2), gaga=(.55+.45*math.sin(t*13))*(.5+.5*math.sin(t*2.9)) if soy else 0, goz=1-.88*sm(t, kel('D01', 'O bana')-.3, kel('D01', 'O bana')) , bas=-.28*(.5+.5*math.sin(t*2.9)) if soy else 0, kuy=.07*math.sin(t*8 if soy else t), bak=(.3, -.3), t=t)
        hk = hut_kalk(); hi = kel('D01', '"O gül')-.05                                    # hüthüt gelir, konar, söyler
        if t > hk:
            u = (t-hk)/(hi-hk); XH, YH = 1085, 604; K_ = t < b and t > hi
            if u < 1: e = yay(u*.97); pz, yk = ucus(t*2.9); kus(c, 'huthut', 960+(XH-960)*e, 618+(YH-618)*e-120*math.sin(math.pi*u)+yk*(1-u), 1.45, 1, egim=-.15-.35*sm(u, .6, 1), bacak=u > .7 or u < .15, ibik=.15, **pz)
            else: kus(c, 'huthut', XH, YH+8*(1-yayl(t, hi, .45)), 1.45, 1, egim=-.34+.05*math.sin(t*1.7), ibik=.1+.9*yayl(t, hi, .5), gaga=.55*abs(math.sin(t*11)) if K_ else 0, bak=(1, .1), bas=.05*math.sin(t*3), goz=goz2(t, 1), t=t, **(kapan((t-hi)/.2, ucus(hi*2.9)[0]) if t < hi+.2 else {}))
    if t > b-.4 and t < T4()+.1: su_harabe(k, c, d, t)
    if t > b-.15 and t < tl()+.02: X, Y, r, u = yaprak_yeri(t); u < 1 and (c.save(), c.translate(X, Y), c.rotate(math.degrees(r)), c.scale(1.55, 1.55*(.4+.6*abs(math.cos(u*8)))), c.translate(0, 40), petal(c, 100, PC[0]), c.restore())
def yatik(c, x, y, a=0., s=1.): c.save(); c.translate(x, y); c.rotate(math.degrees(a)); c.scale(s, s); y_ = yol([(-66, -20), (-30, 2), (6, 4), (62, -26), (48, 10), (8, 24), (-40, 16)], True); c.drawPath(y_, dolgu(PC[0])); c.drawPath(y_, kalem(TAH, 3)); c.drawPath(yol([(-44, -2), (0, 13), (40, -4)]), kalem(kar(MER, TAH, .4), 2)); c.restore()
def goz2(t, k): u = (t*.37+k*.29) % 1.; return 1-sm(1-abs(u-.5)/.016, 0, 1)
def kiyi(x): return Y0+30-128*sm(x, 1640, 1900)+10*math.sin(x*.013)
SUP = {}
def su_deseni():                                                                         # pul pul su çizgisi
    if 'p' not in SUP:
        p = skia.Path()
        for r in range(15):
            for i in range(46): p.addArc(skia.Rect.MakeXYWH(-300+i*80+(40 if r % 2 else 0), Y0+36+r*36, 80, 54), 200, 140)
        SUP['p'] = p
    return SUP['p']
def ordek_yer(t):
    q = Z['D02'][0]; c1, c2, c3 = kel('D02', 'çıkıp')+.1, kel('D02', 'geldi')+.35, kel('D02', 'ama'); dn = kel('D02', 'aklı'); s = 2.0; ay = (66*.34+14)*s*.95; yn = 1.; yn = math.cos(math.pi*sm(t, dn, dn+.35)); j0, j1 = tp()-.62, tp()
    ck = tl()+.22; xs = lambda v: 1452+190*sm(v, ck+.2, c1+.35)
    if t < ck: return None
    if t < c1: return xs(t), Y0-16+190*(1-yayl(t, ck, .55))+3*math.sin(t*3), 1, dict(egim=-.25*(1-sm(t, ck, ck+.6)), bacak=False, bak=(.6, -.6*(1-sm(t, ck+.5, ck+.9))), goz=sm(t, ck+.1, ck+.3)), s
    if t < c3: u = (t-c1)/(c3-c1); x0 = xs(c1); x = x0+(1850-x0)*(u*.55+.45*sm(u)); w = sm(u, 0, .4); y = (Y0-16)*(1-w)+(kiyi(x)-ay)*w-6*abs(math.sin(x*.045))*w; return x, y, 1, dict(egim=-.35*math.sin(math.pi*min(1, u*1.6))+.10*math.sin(x*.045), adim=x*.045, bak=(.6, .1), kuy=.12*math.sin(x*.09)), s
    if t < j0: K_ = t > kel('D02', '"Ben'); return 1850, kiyi(1850)-ay+7*sm(t, j0-.3, j0), yn if abs(yn) > .12 else .12*(1 if yn > 0 else -1), dict(egim=-.06+.05*math.sin(t*2)+.18*sm(t, j0-.3, j0), gaga=.8*abs(math.sin(t*10)) if K_ and t < Z['D02'][1] else 0, bas=.18*sm(t, dn, dn+.4), bak=(.9, .35), kuy=.10*math.sin(t*9)*sm(t, dn, dn+.3), goz=goz2(t, 2), **(kapan((j0-t)/.22, ucus(j0*4)[0]) if t > j0-.22 else {})), s
    if t < j1+.35: u = (t-j0)/(j1-j0); pz, _ = ucus(t*4); return 1850+(X0-1850)*min(u, 1.2), kiyi(1850)-ay+(Y0-kiyi(1850)+ay+10)*u*u-330*u*(1-u), -1, dict(egim=-.3+.9*u+.42*(1-sm(u, 0, .4)), bas=.18*(1-sm(u, 0, .4)), bacak=u < .5, gaga=.7*sm(u, 0, .2), **pz), s
    return None
RNG = [(476, KUM, 17), (396, SOL, 15), (316, KUM, 13), (238, TUR, 11)]; KOP = {(0, j) for j in (10, 11, 12, 13, 14)} | {(1, 11)}
MEV = [((206, 226, 206), 'cicek'), ((140, 196, 210), 'yaz'), ((224, 176, 108), 'guz'), ((30, 48, 110), 'kis')]
_r = np.random.default_rng(21); TOZ = [(_r.uniform(-900, 900), _r.uniform(-760, 40), _r.uniform(.6, 1.3), _r.uniform(0, 6.28)) for _ in range(90)]
def mevsim(t):                                                                           # kaçıncı mevsim (gerçel)
    a = kel('D03', '"Hazine')-.1; b = Z['D03'][1]-.2; return 8.0*max(0., min(1., (t-a)/(b-a)))
def su_harabe(k, c, d, t):
    t0 = tp(); q3 = Z['D03'][0]; e3 = Z['D03'][1]; K_ = lambda j, i, col, a: (c.save(), c.translate(0, -OY), karo(c, d, j, i, col, a), c.restore()); m = mevsim(t); nj, ni = d.n; gir = sm(t, t0+.5, t0+1.6)
    hq = 1-sm(t, t0+.9, t0+1.8); hq > 0 and bas(c, s_c.hel_c(), 1560, Y0-1000, 1, 1, hq)
    if gir > 0:                                                                          # mevsimler karo karo değişir
        for j in range(nj):
            for i in range(ni):
                if d.Y[j, i]-OY > Y0+130: continue
                r = math.hypot(d.X[j, i]-X0, d.Y[j, i]-OY-Y0+200)/900+.12*abs(d.R[j, i, 0]); u = m-min(.8, r*.8); n = int(max(0, u)); f = sm(u-n, 0, .28) if n > 0 else 1.; A_, B_ = MEV[(n-1) % 4][0], MEV[n % 4][0]; K_(j, i, kar(A_, B_, f), sm(t, t0+.4+r*.9, t0+.9+r*.9)); 0 < u-n < .5 and n > 0 and d.egx.__setitem__((j, i), .07*math.sin((u-n)*12)*math.exp(-(u-n)*7))
        n = int(max(0, m-.35)); f = (m-.35)-n; tip = MEV[n % 4][1]; al = sm(f, 0, .15)*(1-sm(f, .85, 1.))*gir if m < 7.9 else 1.
        for x, y, r, h in TOZ:
            x += X0; y += Y0
            if tip == 'cicek': yildiz(c, x+8*math.sin(t+h), y, 13*r, (232, 150, 140), al)
            elif tip == 'yaz' and h < .95: bulut(c, x+26*f, y-160, 105*r*sm(al), AK, 1., 1)
            elif tip == 'guz': yy = (y-Y0+760+f*420*r) % 800-760+Y0; c.save(); c.translate(x+40*math.sin(f*7+h), yy); c.rotate(math.degrees(h+f*5)); c.scale(1, .5+.5*abs(math.cos(f*9+h))); c.drawPath(yol([(-20*r, 0), (0, -9*r), (22*r, 0), (0, 9*r)], True), dolgu(MER if h < 3 else (170, 84, 40), al)); c.restore()
            elif tip == 'kis': yy = (y-Y0+760+f*230*r) % 800-760+Y0; c.drawCircle(x+18*math.sin(f*5+h), yy, 6.5*r, dolgu(AK, al))
    od = ordek_yer(t); ks = 1-sm(t, t0+.7, t0+1.7)
    if ks > 0:                                                                            # kıyı: sağda tümsek
        dx = 700*(1-ks); X = np.linspace(1560, 2700, 40); p = yol([(x+dx, kiyi(x)) for x in X]+[(2700+dx, Y0+700), (1500+dx, Y0+700)], True); c.drawPath(p, dolgu(ZUM)); c.drawPath(p, kalem(TAH, 3)); c.save(); c.clipPath(p, True); [c.drawPath(yol([(x+dx, kiyi(x)+26*n_) for x in X]), kalem(TUR, 5)) for n_ in (1, 2, 3)]; c.restore()
        for i, x in enumerate((2080, 2150, 2230, 2320, 2420)): [lale, karanfil][i % 2](c, x+dx, kiyi(x)+6, -1.57+.06*math.sin(t*1.5+i)+.12*(i-2), 125, (MER, KOB, MER, KOB, MER)[i], 1.)
        [yaprak(c, x+dx, kiyi(x)+8, -1.57+.3*(i % 3-1)+.05*math.sin(t*1.8+i), 95, 22, TUR, KOB, .3*(1 if i % 2 else -1)) for i, x in enumerate((1770, 2040, 2115, 2195, 2270, 2370))]
    if od: x, y, yn, pz, s = od; kus(c, 'ordek', x, y, s, yn, t=t, **pz); hx, hy = bas_yeri('ordek', x, y, s, yn, pz['egim'], dy=-1.0); j_ = max(0, t-(tp()-.62)); yatik(c, hx-6*yn+130*j_, hy-8-260*j_+620*j_*j_, .08*math.sin(t*4)+pz['egim']*.6*yn+3*j_, .66)
    if t > tp()+.1: yatik(c, 1560+40*(t-tp()), Y0-6+5*math.sin(t*2.2)+60*(1-min(1, (t-tp()-.1)*4)), .1*math.sin(t*1.9), 1.)
    kem = sm(t, t0+.22, t0+1.6); kem > 0 and harabe(c, t, kem)
    # su
    X = np.linspace(-400, 3400, 90); dl = 5*np.sin(X*.021+t*1.8)+3*np.sin(X*.047-t*2.3); 
    for rr, tt in ((tl(), 6.), (t0, 26.)): u = t-rr; u > 0 and dl.__iadd__(-tt*math.exp(-u*1.6)*np.exp(-((abs(X-(YX if rr != t0 else X0))-u*420)/70)**2)*np.cos((abs(X-(YX if rr != t0 else X0))-u*420)/40))
    ys = yol(list(zip(X, Y0+dl))+[(3400, Y0+800), (-400, Y0+800)], True); c.drawPath(ys, dolgu(TUR)); c.save(); c.clipPath(ys, True); c.translate(20*math.sin(t*.6), 0); c.drawPath(su_deseni(), kalem(KOB, 5)); c.restore(); c.drawPath(yol(list(zip(X, Y0+dl))), kalem(TAH, 4)); c.drawPath(yol(list(zip(X, Y0+dl+11))), kalem(AK, 6))
    for x_, rr, nn, gg in ((YX, tl(), 3, .55), (X0, t0, 4, 1.)):                         # halkalar (suya yatık)
        for i in range(nn):
            u = t-rr-.16*i
            if u > 0: R = (RNG[i][0] if nn == 4 else 260-70*i)*yay(u/1.25)*(1 if nn == 4 else 1.3); al = (1-sm(u, .9, 2.0)); c.drawArc(skia.Rect.MakeXYWH(x_-R, Y0+22-R*.17, 2*R, R*.44), 0, 180 if kem > .02 and nn == 4 else 360, False, kalem(AK, 7*gg*(1-.4*min(1, u)), al))
    u = t-t0
    if 0 < u < 1.1:
        for i in range(16): v = -2.7+2.25*i/15; h_ = 430+170*((i*7) % 5)/4; X_ = X0+math.cos(v)*h_*.62*u; Y_ = Y0+math.sin(v)*h_*1.25*u+900*u*u; Y_ < Y0+8 and (c.drawCircle(X_, Y_, 11-5*u, dolgu(TUR)), c.drawCircle(X_, Y_, 11-5*u, kalem(TAH, 2.2)))
    if t > e3-3.5: saz(c, d, t, O, max(0, min(1, (t-kel('D03', 'Diyelim'))/(e3+.75-kel('D03', 'Diyelim')))), sm(t, e3+.25, e3+1.0), K_)
def harabe(c, t, g):
    """Su halkaları doğrulur, taş kemer olur; dış halkanın sağı yıkık."""
    e = .22+.86*yay(g*1.05); bh = 215*sm(g, .25, 1); wk = sm(g, .35, .95); q3 = Z['D03'][0]; ic = RNG[3][0]-40
    def nok(R, th, yk=0): sn = math.sin(th); return X0+R*math.cos(th), Y0-bh-R*e*sn*(1+.20*wk*max(0, sn-.72)/.28)
    if wk > .05: P = [nok(ic+8, th) for th in np.linspace(math.pi, 0, 24)]; p = yol([(X0-ic-8, Y0+20)]+P+[(X0+ic+8, Y0+20)], True); c.drawPath(p, dolgu(GEC, wk))
    if wk > .4:                                                                          # sandık ve baykuş
        c.save(); c.translate(X0, Y0-6+(1-sm(g, .6, 1))*190); c.scale(1.35, 1.35); c.drawRect(skia.Rect.MakeLTRB(-88, -78, 88, 4), dolgu(MER)); c.drawPath(yol([(-92, -76), (-88, -118), (-50, -134), (50, -134), (88, -118), (92, -76)], True), dolgu(kar(MER, TAH, .18)))
        [c.drawRect(skia.Rect.MakeLTRB(*q), kalem(TAH, 3.4)) for q in ((-88, -78, 88, 4),)]; c.drawPath(yol([(-92, -76), (-88, -118), (-50, -134), (50, -134), (88, -118), (92, -76)], True), kalem(TAH, 3.4)); [(c.drawRect(skia.Rect.MakeLTRB(x-8, -132, x+8, 4), dolgu(ALT)), c.drawRect(skia.Rect.MakeLTRB(x-8, -132, x+8, 4), kalem(TAH, 2.4))) for x in (-58, 58)]; c.drawRect(skia.Rect.MakeLTRB(-17, -92, 17, -52), dolgu(ALT)); c.drawRect(skia.Rect.MakeLTRB(-17, -92, 17, -52), kalem(TAH, 3)); c.drawCircle(0, -76, 5, dolgu(TAH)); c.restore()
        by = Y0-6-181-114+(1-sm(g, .6, 1))*190; ac = sm(t, q3-.3, q3+.1); kn = kel('D03', '"Hazine') < t < kel('D03', '"Diyelim') and not (kel('D03', 'dedi') < t < kel('D03', '"Bekli')); hu = kel('D03', '"Diyelim'); yas = sm(t, hu, Z['D03'][1]); baykus(c, X0, by, 1.62, goz=ac*goz2(t*1.3, 0)*(1-.42*yas), bak=(-.9*sm(t, hu-.4, hu)*(1-sm(t, hu+1.4, hu+1.8)), .25), bas=(.09*math.sin(t*9) if kn else 0)+.16*math.sin(t*.8)*(1-yas)+.42*sm(t, hu+.5, hu+.9)*(1-sm(t, hu+2.2, hu+2.7)), t=t)
    for i, (R, col, n) in enumerate(RNG):
        w = 4+(76-4)*wk; T_ = np.linspace(math.pi, 0, n+1)
        if wk < .06:
            c.drawPath(yol([nok(R, th) for th in np.linspace(math.pi, 0, 30)]), kalem(AK, 7)); c.drawPath(yol([nok(R, th) for th in np.linspace(math.pi, 0, 30)]), kalem(TAH, 1.5, .4)); continue
        for j in range(n):
            if (i, j) in KOP and wk > .3: continue
            a_, b_ = T_[j], T_[j+1]; sars = 0; Q = [nok(R, a_), nok(R, (a_+b_)/2), nok(R, b_), nok(R-w, b_), nok(R-w, (a_+b_)/2), nok(R-w, a_)]; p = skia.Path(); p.addPoly([skia.Point(*q) for q in Q], True); cc = kar(col, AK if (i+j) % 2 else TAH, .10+.05*((i*3+j*5) % 3)); c.drawPath(p, dolgu(kar(AK, cc, wk))); c.drawPath(p, kalem(TAH, 1.5+1.5*wk))
        for z in (-1, 1):                                                                # ayaklar
            for h in range(2 if bh > 20 else 0):
                if i == 0 and z == 1 and h == 1: continue
                x0 = X0+z*R; x1 = X0+z*(R-w); y1 = Y0+14-(bh+14)*h/2; y0 = Y0+14-(bh+14)*(h+1)/2; q = skia.Rect.MakeLTRB(min(x0, x1), y0, max(x0, x1), y1); c.drawRect(q, dolgu(kar(col, AK if (h+i) % 2 else TAH, .12))); c.drawRect(q, kalem(TAH, 3))
    if wk > .3:                                                                          # düşmüş taşlar
        for x, y, a, s in ((X0+545, Y0-20, .3, 1.), (X0+640, Y0+4, -.5, .8), (X0-560, Y0-4, .15, .7)): y += (1-sm(g, .5, 1))*90; c.save(); c.translate(x, y); c.rotate(math.degrees(a)); r = skia.Rect.MakeXYWH(-46*s, -30*s, 92*s, 60*s); c.drawRect(r, dolgu(KUM)); c.drawRect(r, kalem(TAH, 3)); c.restore()
    hu = kel('D03', '"Diyelim'); u = (t-hu+1.1)/1.05                                      # hüthüt yıkık taşa konar
    if u > 0:
        XH, YH = X0+545, Y0-20-30-46
        if u < 1: e_ = yay(u*.97); pz, yk = ucus(t*2.9); kus(c, 'huthut', XH+800*(1-e_), YH-420*(1-e_)+yk*(1-u), 1.5, -1, egim=-.15-.35*sm(u, .6, 1), bacak=u > .7, ibik=.15, **pz)
        else: kus(c, 'huthut', XH, YH+8*(1-yayl(t, hu-.05, .45)), 1.5, -1, egim=-.34+.05*math.sin(t*1.7), ibik=.1+.9*yayl(t, hu-.05, .5), gaga=.55*abs(math.sin(t*11)) if t < Z['D03'][1] else 0, bak=(1, 0), bas=.05*math.sin(t*3)+.25*sm(t, Z['D03'][1]-.3, Z['D03'][1]+.3), t=t, **(kapan((t-hu+.05)/.2, ucus((hu-.05)*2.9)[0]) if t < hu+.15 else {}))
def _saz():
    r = np.random.default_rng(5); Y, S = [], []
    for n_, yy in enumerate((-330, -200, -70, 60, 190, 320)):
        yn = 1 if n_ % 2 else -1; X = np.linspace(-1010*yn, 1010*yn, 60); P = np.stack([X, yy+46*np.sin(X/118.+n_*1.3)], 1); S.append(P)
        for j in range(12): i = 3+int(j*4.7); d = P[min(59, i+1)]-P[i-1]; z = 1 if j % 2 else -1; Y.append((n_, i/59., P[i], math.atan2(d[1], d[0])+z*r.uniform(.55, .95), r.uniform(105, 150), r.uniform(30, 40), -.5*z, j % 4))
    return S, Y
SAZ = _saz(); SAZC = [(n_, i/59., SAZ[0][n_][i]) for n_ in range(6) for i in ((14, 40) if n_ % 2 else (26, 52))]
def saz(c, d, t, o, G, m, K_=None):
    """Sarmaşık (m=0) → kaftan deseni (m=1). G: duvarı kaplama."""
    if m > 0 and K_:
        for j in range(d.n[0]):
            for i in range(d.n[1]): r = math.hypot(d.X[j, i]-o[0], d.Y[j, i]-OY-o[1])/900; v = sm(m*1.5-r*.7-.12*abs(d.R[j, i, 1]), 0, .4); v > 0 and K_(j, i, MER, v)
    c.save(); c.translate(*o); S, Y = SAZ; g_ = lambda n_, u: G*2.05-u*.95-.08*n_
    for n_, P in enumerate(S): v = max(0, min(1, (G*2.05-.08*n_)/.95)); v > .02 and sap(c, P, 9, kar(ZUM, ALT, m), v)
    for n_, u, p, a, L, en, eg, cc in Y:
        g = yay(g_(n_, u)/.22); g > .02 and yaprak(c, float(p[0]), float(p[1]), a+.03*math.sin(t*1.6+u*9), L, en, kar((ZUM, (44, 140, 96), ZUM, TUR)[cc], (AK, SOL, AK, TUR)[cc], m), kar(TUR, KOB, m), eg, 2.2, g)
    for n_, u, p in SAZC: g = g_(n_, u)/.25; g > .05 and gul(c, float(p[0]), float(p[1]), 40, kar(SOL, KOB, m), min(1, g), tah=2.)
    c.restore()
# ------------------------------------------------------------------ kaftan
V = (O[0]-1180, O[1]+480)
def cintemani(c, t, u, sira=(0, 9), x0=-2700, x1=-500, renk_=AK, kay=0.):                 # u: 0 kumaş (kesik çizgi), 1 deniz (boydan boya)
    for r in range(*sira):
        yy = -640+r*150
        for w in (0, 1):
            y = yy+w*44
            for i in range(int((x1-x0)/620)+2):
                a = x0+i*620+(310 if r % 2 else 0)+kay; L = 420+206*u; X = np.linspace(a, a+L, 22); q = np.linspace(0, 1, 22); k = 15*(np.sin(np.pi*q)**.6*(1-u)+u)+5*u*np.sin(X/90+r); m_ = y+17*np.sin(X/67.+r*.9+t*2.2*u)+9*u*np.sin(X/180.-t*1.3+r); p = skia.Path(); p.addPoly([skia.Point(float(x), float(z)) for x, z in zip(np.concatenate([X, X[::-1]]), np.concatenate([m_-k*.5-2, (m_+k*.5+2)[::-1]]))], True); c.drawPath(p, dolgu(renk_)); u < .9 and c.drawPath(p, kalem(TAH, 2.4, 1-u))
def kam4():
    a, b = Z['D04']; q = T4(); return [(q+.05, q+1.75, O[0]+300, O[1]-330, .62), (kel('D04', 'Gözünde')-.3, kel('D04', 'Gözünde')+1.2, O[0]+640, O[1]-420, .86), (kel('D04', '"Beni')-.7, kel('D04', '"Beni')+.7, O[0]+560, O[1]-380, .70), (b-.15, b+1.25, *V, 1.7)]
def _bord(c):
    c.drawRect(skia.Rect.MakeXYWH(-120, -90, 240, 180), dolgu(KOB)); [c.drawRect(skia.Rect.MakeXYWH(-120, y, 240, 14), dolgu(TUR)) for y in (-90, 76)]; lale(c, 0, 66, -1.57, 96, AK, ic=MER); [yaprak(c, z*8, 62, -1.57+z*.95, 104, 26, AK, SOL, .5*z, 2.2) for z in (-1, 1)]; [yildiz(c, z*98, -34, 17, MER) for z in (-1, 1)]
def bordur(c): im = sprite('bord', 240, 184, _bord); [bas(c, im, -2400+240*i, y) for i in range(30) for y in (O[1]-1060, )]
def kare_d4(t):
    cx, cy, z = kam(t, (O[0], O[1]+30, 2.3), kam4()); k = Kare(t, cx, cy+OY, z); c, d = k.c, k.d; d.isx = .02*t; c.translate(0, OY); bas(c, s_c.hel_c(), O[0]+300, O[1]-300, 1.5, 1, .9); bordur(c); c.save(); c.translate(*O); sal = 6*math.sin((t-T4())*1.1)*sm(t, T4(), T4()+1.5); c.translate(0, sal)
    # kol: içte yapraklı kumaş
    p = yol([(-1000, -210), (-200, -262), (540, -290), (575, 0), (560, 300), (-200, 350), (-1000, 430)], True); r = skia.Path(); r.addPoly([skia.Point(*q) for q in ((-1000, -230), (545, -292), (575, 0), (560, 304), (-1000, 440))], True); c.drawPath(r, dolgu(MER)); c.save(); c.clipPath(r, True); c.translate(0, -sal*0); saz(c, d, t*0+T4(), (0, 0), 1., 1.); c.restore(); c.drawPath(r, kalem(TAH, 7))
    # yumruk (kalın deri eldiven)
    e = yol([(520, -240), (700, -262), (900, -250), (1010, -150), (1020, 40), (960, 190), (760, 236), (520, 250)], True); c.drawPath(e, dolgu(DER)); c.drawPath(e, kalem(TAH, 7))
    for i in range(4): y = -168+i*92; q = yol([(1020, y-44), (870, y-50), (770, y-34), (760, y+14), (850, y+40), (1016, y+44), (1050, y)], True); c.drawPath(q, dolgu(kar(DER, AK, .10+.04*(i % 2)))); c.drawPath(q, kalem(TAH, 6))
    q = yol([(560, 150), (640, 20), (800, 0), (900, 40), (890, 100), (760, 110), (700, 200)], True); c.drawPath(q, dolgu(kar(DER, TAH, .12))); c.drawPath(q, kalem(TAH, 6)); mn = skia.Rect.MakeLTRB(500, -306, 590, 318); c.drawRect(mn, dolgu(KOB)); c.drawRect(mn, kalem(TAH, 6)); [yildiz(c, 545, -260+i*92, 24, AK) for i in range(7)]
    # şahin
    ye = kel('D04', 'eliyle')+.1; ag = sm(t, ye-.75, ye-.4)*(1-sm(t, ye+.05, ye+.25))+.55*abs(math.sin(t*22))*(ye+.3 < t < ye+.9); K_ = kel('D04', '"Benim') < t < kel('D04', 'dedi') or kel('D04', '"Beni eliyle') < t < ye-.8; sb = 4.7; fx, fy = 800, -262-(62*.34+22)*sb*.94
    for z_ in (-1, 1): c.drawPath(yol([(fx-10+z_*28, -262), (fx+80+z_*20, -200), (fx+60, -90+20*math.sin(t*1.7+z_)), (fx+110, 40)]), kalem(TAH, 11)); c.drawPath(yol([(fx-10+z_*28, -262), (fx+80+z_*20, -200), (fx+60, -90+20*math.sin(t*1.7+z_)), (fx+110, 40)]), kalem(ALT, 5))
    kus(c, 'sahin', fx, fy, sb, 1, egim=-.62+.03*math.sin(t*1.4)+.10*sm(t, ye-.7, ye-.1)*(1-sm(t, ye+.2, ye+.8)), gaga=max(ag, .45*abs(math.sin(t*10)) if K_ else 0), bas=.10*math.sin(t*1.1)+.25*sm(t, ye-.7, ye-.1)*(1-sm(t, ye+.2, ye+.8)), baslik=True, kuy=.05*math.sin(t*1.9)+.25, t=t)
    # besleyen el
    h = sm(t, ye-1.7, ye-.15)*(1-sm(t, ye+.25, ye+1.4)); h > 0 and el(c, fx+330+900*(1-h), fy-205-330*(1-h)+6*math.sin(t*3), t < ye+.12)
    # dış kaftan
    p = yol([(-2700, -900), (-1500, -640), (-640, -380), (-560, 100), (-590, 800), (-760, 1300), (-2700, 1700)], True); c.drawPath(p, dolgu(KOB)); c.save(); c.clipPath(p, True); w = sm(t, T5()-1.2, T5()); c.save(); c.translate(0, -sal*w); cintemani(c, t, 0.); benek(c, t, 1.); c.restore(); c.drawPath(p, kalem(ALT, 74)); c.drawPath(p, kalem(TAH, 14)); c.restore()
    c.restore(); return k
def benek(c, t, a, dus=0.):                                                               # üç benek
    if a <= 0: return
    for r in range(9):
        for i in range(5):
            x = -2700+i*620+(310 if r % 2 else 0)+520; y = -640+r*150+22
            for j, (dx, dy) in enumerate(((-27, 17), (27, 17), (0, -27))): yy = y+dy+dus*dus*(600+140*((i+j+r) % 3)); c.drawCircle(x+dx, yy, 21*a, dolgu(AK if (r+i) % 2 else MER)); c.drawCircle(x+dx, yy, 21*a, kalem(TAH, 2.6, a))
def el(c, x, y, lokma):                                                                  # (x,y): parmak ucu
    c.save(); c.translate(x, y); c.rotate(-14); K = [[(0, 6), (70, -44), (170, -70), (270, -40)], [(230, 66), (150, 62), (70, 40), (6, 16)], [(120, -4), (90, 60), (130, 104), (220, 100)], [(150, 10), (130, 92), (170, 140), (250, 126)]]
    y_ = yol([(200, -84), (330, -100), (520, -80), (540, 110), (360, 150), (220, 130), (170, 40)], True)
    for P in K[2:]: c.drawPath(yol(P), kalem(TAH, 58)); c.drawPath(yol(P), kalem(TEN, 46))
    c.drawPath(y_, dolgu(TEN)); c.drawPath(y_, kalem(TAH, 6)); 
    if lokma: q = yol([(-62, 6), (-40, -22), (8, -16), (26, 22), (-6, 42), (-50, 34)], True); c.drawPath(q, dolgu(kar(MER, TAH, .1))); c.drawPath(q, kalem(TAH, 5))
    for P in K[:2]: c.drawPath(yol(P), kalem(TAH, 56)); c.drawPath(yol(P), kalem(TEN, 44))
    c.drawPath(yol([(200, -40), (330, -78), (500, -58), (500, 88), (350, 122), (240, 90)], True), dolgu(TEN)); r = skia.Path(); r.addPoly([skia.Point(*q) for q in ((470, -130), (1500, -330), (1500, 420), (480, 170))], True); c.drawPath(r, dolgu(MER)); c.save(); c.clipPath(r, True); [(yaprak(c, 600+i*96, -150+(i*131) % 330, .7+(i*1.9) % 2.4, 62, 15, (SOL, TUR, KOB)[i % 3], None, .3), i % 3 == 0 and gul(c, 640+i*96, -90+(i*97) % 260, 26, KOB)) for i in range(9)]; c.restore(); c.drawPath(r, kalem(TAH, 7)); m = skia.Path(); m.addPoly([skia.Point(*q) for q in ((440, -132), (520, -146), (530, 184), (450, 172))], True); c.drawPath(m, dolgu(KOB)); c.drawPath(m, kalem(TAH, 6)); [yildiz(c, 484+3*i, -92+58*i, 17, AK) for i in range(5)]; c.restore()
# ------------------------------------------------------------------ deniz
BAL = (V[0]-760, V[1]+330)
def kam5(): a, b = Z['D05']; q = T5(); return [(q+.05, q+2.0, V[0]+120, V[1]-190, .60), (kel('D05', 'Ama')-.8, kel('D05', 'Ama')+.8, V[0]-420, V[1]+110, 1.02), (kel('D05', 'Ama')+1.0, kel('D05', 'Ama')+2.1, V[0]-330, V[1]-150, .80), (kel('D05', '"deniz')-.4, b+1.4, V[0]+260, V[1]-260, .50)]
def kare_d5(t, ad=False):
    cx, cy, z = kam(t, (*V, 1.7), kam5()); k = Kare(t, cx, cy+OY, z); c, d = k.c, k.d; d.isx = .02*t; q = T5(); u = sm(t, q-.1, q+1.4); b = Z['D05'][1]; c.translate(0, OY); c.save(); c.translate(*O)
    c.drawRect(skia.Rect.MakeLTRB(-4200, -2600, 3000, 2600), dolgu(KOB))
    if u > 0:                                                                            # dalga şeritleri arası renk
        for r in range(-9, 13): X = np.linspace(-4000, 2600, 80); yy = -640+r*150; m1 = yy+44+17*np.sin(X/67.+r*.9+t*2.2)+9*np.sin(X/180.-t*1.3+r); m2 = m1+106-14*np.sin(X/67.+r*.9+t*2.2); p = skia.Path(); p.addPoly([skia.Point(float(x_), float(y_)) for x_, y_ in zip(np.concatenate([X, X[::-1]]), np.concatenate([m1, m2[::-1]]))], True); c.drawPath(p, dolgu((TUR, LAC, KOB)[r % 3], u))
    cintemani(c, t, u, (-9, 13), -4000-(620 if False else 0), 2600); benek(c, t, 1-sm(t, q+.3, q+.9), max(0, t-q-.05))
    if u > .3:                                                                           # köpük kıvrımları dalgalarla yürür
        for r in range(-9, 13):
            for i in range(6): x = -3900+i*1130+(565 if r % 2 else 0)+((t*70*(1 if r % 2 else .7)) % 1130); y = -640+r*150+17*math.sin(x/67.+r*.9+t*2.2)-6; bulut(c, x, y, 105, AK, sm(u, .3+.1*(i % 3), .9), 1)
    c.restore()
    # kıyı ve balıkçıl
    ks = sm(t, q+.5, q+1.8); x0, y0 = BAL; y1 = y0+(1-ks)*1500; P = [(x0-1500, y1-60), (x0-700, y1-66), (x0-150, y1-20), (x0+210, y1+36), (x0+420, y1+150), (x0+300, y1+420), (x0-200, y1+900), (x0-1500, y1+1000)]; p = yol(P, True); c.drawPath(p, dolgu(KUM)); c.drawPath(p, kalem(AK, 26)); c.drawPath(p, kalem(TAH, 5)); [c.drawCircle(x0-900+i*97 % 1100, y1+60+(i*61) % 400, 7, dolgu(kar(KUM, TAH, .35))) for i in range(34)]
    ic = kel('D05', 'Ama'); uz = sm(t, ic-1.0, ic-.1)*(1-sm(t, ic+1.1, ic+1.9)); K_ = kel('D05', '"Bir') < t < b and not kel('D05', 'dedi') < t < kel('D05', '"deniz'); s = 3.3; by = y1-30-(50*.34+112)*s*.95; bk = sm(t, b+.2, b+.9)
    bhx, bhy = bas_yeri('balikcil', x0+70, by, s, 1, -.30+.80*uz, 0+1.15*uz, 1.2, 0.); c.drawCircle(bhx, bhy, 380, skia.Paint(Shader=skia.GradientShader.MakeRadial((bhx, bhy), 380, [renk(KOB, .92), renk(KOB, .80), renk(KOB, 0)], [0, .45, 1]), AntiAlias=True)); kus(c, 'balikcil', x0+70, by, s, 1, egim=-.30+.80*uz, boyun=.0+1.15*uz+.06*math.sin(t*1.2), bas=1.05*uz+.05*math.sin(t*1.7)-.35*bk, gaga=(.5*abs(math.sin(t*9)) if K_ else .10*uz), goz=goz2(t, 1)*(.72 if not bk else 1), bak=(.8, .5*uz-.8*bk), t=t, solgun=.3)
    if ad and t > b+1.6: baslik(k, d, t, b+1.7, z)
    return k
def baslik(k, d, t, t0, z):                                                              # karolar döner, arkalarında gece ve ad
    B = k.arka(); B.save(); B.resetMatrix(); B.drawRect(skia.Rect.MakeWH(1920, 1080), dolgu(GEC)); r = np.random.default_rng(4); Y_ = [(r.uniform(0, 1920), r.uniform(0, 1080), r.uniform(6, 13)) for i in range(70)]; [yildiz(B, x, y, q, a=.45+.45*math.sin(t*1.5+i)) for i, (x, y, q) in enumerate(Y_) if not (230 < x < 1690 and 430 < y < 790)]
    import os; tf = skia.Typeface.MakeFromFile(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'don-kisot', 'film', 'font', 'EBGaramond_500Medium.ttf')); f = skia.Font(tf, 310); G = [f.measureText(h) for h in 'SİMURG']; x = 960-(sum(G)+5*34)/2
    for h, g in zip('SİMURG', G): B.drawString(h, x, 720, f, dolgu(AK)); x += g+34
    d.isx += .55*sm(t, t0+2.2, t0+5.2)
    u = min(1, max(0, (t-t0-.5)/2.6)); y = 40+270*yay(u); a = -.30+.55*math.cos(2.6*math.pi*u)*(1-u)**.7; X = 960+240*math.sin(2.6*math.pi*u+.5)*(1-u); tuy(B, X-150*math.cos(a), y-150*math.sin(a), a, .78); B.restore()
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            X = (d.X[j, i]-d.cx)*d.z; Y = (d.Y[j, i]-d.cy)*d.z; r_ = math.hypot(X+500, Y-250); u = (t-t0-r_/1500-.08*abs(d.R[j, i, 0]))/.55; d.don[j, i] = math.pi*sm(u); 0 < u-1 < 2 and d.egx.__setitem__((j, i), .10*math.sin((u-1)*9)*math.exp(-(u-1)*2.6))

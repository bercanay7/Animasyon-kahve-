"""C: kral arayanlar. Kuşlar beyaz duvara konar; hüthüt söyler, yol dal gibi uzar, bahaneler başlar. Yerel eksen: ekran (960,540) → duvar (960,1490)."""
from ortak import *; from saat import *; from s_a import dag, KOPYA, son_ucanlar
OY = 950.                                                                                # A sahnesinin son kamerası burada durur
D1 = [bez((-420, 740), (60, 900), (260, 640), (770, 690), 46), bez((2340, 780), (1880, 930), (1660, 650), (1170, 700), 46), bez((-420, 380), (0, 500), (240, 280), (610, 372), 40), bez((2340, 390), (1960, 500), (1720, 280), (1330, 376), 40), bez((-300, 1110), (300, 990), (1500, 1170), (2300, 1030), 60), bez((-420, 60), (100, 170), (300, -30), (640, 70), 36), bez((2340, 40), (1900, 160), (1700, -20), (1300, 74), 36)]
Y1 = [yapraklar(9, 150, 11), yapraklar(9, 150, 12), yapraklar(8, 135, 13), yapraklar(8, 135, 14), yapraklar(12, 150, 15), yapraklar(7, 130, 16), yapraklar(7, 130, 17)]
CIC = [(0, .27, 'l', 1), (0, .985, 'g', 1), (1, .30, 'k', 1), (1, .985, 'g', 0), (2, .98, 'l', 0), (3, .98, 'k', 0), (4, .10, 'l', 1), (4, .46, 'k', 1), (4, .60, 'l', 1), (4, .93, 'g', 1), (2, .30, 'k', 1), (3, .28, 'l', 1), (5, .98, 'g', 0), (6, .98, 'l', 0), (1, .56, 'l', 1), (0, .56, 'k', 1)]
def _ust(P, u): i = max(1, min(len(P)-2, int(u*(len(P)-1)))); return float(P[i][0]), float(P[i][1])
SUR = [('tavus', 0, .38, 1.35, 1), ('ordek', 4, .335, 1.32, 1), ('bulbul', 1, .66, 1.38, -1), ('sahin', 3, .63, 1.30, -1), ('balikcil', 4, .715, 1.28, -1), ('papagan', 2, .60, 1.32, 1), ('karga', 0, .70, 1.25, 1), ('keklik', 4, .20, 1.35, 1), ('guvercin', 2, .86, 1.25, 1), ('kirlangic', 3, .85, 1.32, -1), ('turna', 1, .38, 1.20, -1), ('serce', 0, .90, 1.42, 1), ('saksagan', 1, .90, 1.25, -1), ('turac', 4, .86, 1.32, -1), ('serce', 2, .42, 1.36, 1), ('guvercin', 3, .44, 1.25, -1), ('karga', 1, .16, 1.25, -1), ('papagan', 5, .60, 1.2, 1), ('kirlangic', 0, .17, 1.3, 1), ('saksagan', 5, .84, 1.2, 1), ('bulbul', 6, .62, 1.3, -1), ('turac', 6, .86, 1.2, -1), ('ordek', 1, .02, 1.2, -1), ('sahin', 5, .36, 1.2, 1), ('karga', 6, .38, 1.2, -1), ('kirlangic', 4, .02, 1.3, 1), ('guvercin', 4, .99, 1.25, -1)]
_h = np.random.default_rng(8); HEL = [(200+i*430+_h.uniform(-60, 60), 190+j*400+_h.uniform(-50, 50), _h.uniform(150, 205), 1 if (i+j) % 2 else -1, _h.uniform(0, 6)) for i in range(7) for j in range(5)]
def bacak_boy(tr, s): return (TUR_[tr]['H']*.34+TUR_[tr]['bc'])*s
def yer(k): tr, d_, u, s, yon = SUR[k]; x, y = _ust(D1[d_], u); return x, y-bacak_boy(tr, s)*.93-2
def bak_(k, t, hedef=None):                                                              # bakış ve baş: seyrek, ani; hedef verilirse ona döner
    n = math.floor(t*.55+k*.37); r = np.random.default_rng(n*97+k*13+5); a = r.uniform(-.5, 1.); b = (np.random.default_rng((n-1)*97+k*13+5)).uniform(-.5, 1.); f = sm((t*.55+k*.37)-n, 0, .16); return b+(a-b)*f
def goz_(k, t): u = (t*.41+k*.293) % 1.; return 1-sm(1-abs(u-.5)/.018, 0, 1)
def kon(c, k, t, t0, ofk=(0, 0), don=1., **p):                                                   # uçuşla gelir, kanat açar, oturur
    tr, d_, u, s, yon = SUR[k]; x, y = yer(k); q = (t-t0)/1.25
    if q <= 0: return
    if q < 1:
        e = yay(q*.98); sx, sy = x-yon*1500-150*(k % 3), y-760+190*(k % 5); X = sx+(x-sx)*e; Y = sy+(y-sy)*e+110*math.sin(math.pi*q)*(1 if k % 2 else -.4); pz, yk = ucus(t*3.1+k*.37); kus(c, tr, X, Y+yk*(1-q), s, yon, egim=-.12-.42*sm(q, .55, .95), bacak=q > .7, **{**pz, 'kanat_': pz['kanat_']+20*sm(q, .6, 1)}); return
    if t < t0+1.25+.20 and 'kanat_' not in p: p = {**p, **kapan((t-t0-1.25)/.20, {**ucus((t0+1.25)*3.1+k*.37)[0], 'kanat_': ucus((t0+1.25)*3.1+k*.37)[0]['kanat_']+20})}
    b = bak_(k, t); otr = yayl(t, t0+1.25, .45); kus(c, tr, x+ofk[0], y+ofk[1]+7*(1-otr), s, yon*don, **{**dict(egim=(-.35 if TUR_[tr]['by'] < 40 else -.15)+.03*math.sin(t*1.3+k), bak=(.4*b, .15*math.sin(t*.9+k)), bas=.14*b, goz=goz_(k, t), kuy=.05*math.sin(t*2.1+k)+(.25*math.exp(-(t-t0-1.25)*4)), t=t), **p})
def tac(c, x, y, s, tur_, a=1.):                                                         # ülkelerin kralları: yalnız başlıklar
    c.save(); c.translate(x, y); c.scale(s*a, s*a); ln = 2.6
    if tur_ == 0:                                                                        # kavuk ve sorguç
        [(lambda p: (c.drawPath(p, dolgu(AK if i % 2 else SOL)), c.drawPath(p, kalem(TAH, ln))))(yol([(-62+6*i, 30-13*i), (-30, 44-15*i), (30, 44-15*i), (62-6*i, 30-13*i), (34, 6-14*i), (-34, 6-14*i)], True)) for i in range(4)]; p = yol([(-24, -36), (0, -78), (24, -36)], True); c.drawPath(p, dolgu(MER)); c.drawPath(p, kalem(TAH, ln)); yaprak(c, 0, -20, -1.5, 92, 26, TUR, KOB, .4, ln)
    elif tur_ == 1:                                                                      # dilimli taç
        p = skia.Path(); p.addPoly([skia.Point(*q) for q in ((-60, 42), (-66, -30), (-36, 2), (-20, -52), (0, -6), (20, -52), (36, 2), (66, -30), (60, 42))], True); c.drawPath(p, dolgu((232, 176, 74))); c.drawPath(p, kalem(TAH, ln)); [(c.drawCircle(x_, y_, 8, dolgu(MER)), c.drawCircle(x_, y_, 8, kalem(TAH, ln*.8))) for x_, y_ in ((-66, -34), (-20, -57), (20, -57), (66, -34))]; [c.drawCircle(x_, 24, 7, dolgu(KOB)) for x_ in (-36, -12, 12, 36)]
    elif tur_ == 2:                                                                      # sivri külah, kürk kenar
        p = yol([(-46, 22), (-26, -40), (6, -80), (28, -36), (46, 22)], True); c.drawPath(p, dolgu(KOB)); c.drawPath(p, kalem(TAH, ln)); c.drawPath(yol([(-20, -30), (8, -50), (30, -20)]), kalem(MER, 7)); p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(-60, 14, 120, 34), 17, 17); c.drawPath(p, dolgu(KUM)); c.drawPath(p, kalem(TAH, ln)); [c.drawOval(skia.Rect.MakeXYWH(x_, 24, 6, 12), dolgu(TAH)) for x_ in (-42, -20, 2, 24, 42)]
    else:                                                                                # tolga ve tuğ
        p = yol([(-52, 40), (-46, -10), (0, -46), (46, -10), (52, 40)], True); c.drawPath(p, dolgu(SOL)); c.drawPath(p, kalem(TAH, ln)); c.drawPath(yol([(-48, 12), (0, 22), (48, 12)]), kalem(KOB, 9)); c.drawLine(0, -46, 0, -64, kalem(TAH, 6)); serit(c, np.array([(0, -62), (22, -86), (52, -82), (74, -58)]), 17, MER)
    c.restore()
def kafdagi(c, x, y, s, a=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx, w, h, col, ic in ((-330, 520, 430, KOB, SOL), (330, 540, 460, KOB, SOL), (0, 640, 760, TUR, KOB), (-170, 420, 300, ZUM, TUR), (190, 440, 280, ZUM, TUR)): dag(c, dx, 0, w, h, col, ic, a, 46)
    [bulut(c, x_, 40+8*(i_ % 2), 175, AK if i_ % 2 else SOL, 1., 1 if i_ % 2 else -1) for i_, x_ in enumerate((-480, -250, -20, 210, 450))]; bulut(c, -260, -350, 130, AK); bulut(c, 240, -440, 140, AK, 1., -1); c.restore()
def yol_dal():                                                                           # hüthütün ayağından dağa kıvrıla kıvrıla
    P = [(960, 700), (1240, 640), (1500, 560), (1560, 470), (1300, 440), (900, 450), (560, 420), (420, 330), (640, 270), (1000, 300), (1330, 280), (1460, 200), (1240, 150), (960, 170), (740, 130), (700, 60), (880, 20), (1080, 30), (1140, -30), (1010, -70), (955, -120)]; Q = []
    for i in range(len(P)-1):
        a, b, c_, d_ = P[max(0, i-1)], P[i], P[i+1], P[min(len(P)-1, i+2)]; Q += [(b[0]+(c_[0]-b[0])*u+.0, b[1]+(c_[1]-b[1])*u) if False else tuple(.5*((2*b[m])+(-a[m]+c_[m])*u+(2*a[m]-5*b[m]+4*c_[m]-d_[m])*u*u+(-a[m]+3*b[m]-3*c_[m]+d_[m])*u**3) for m in (0, 1)) for u in np.linspace(0, 1, 9)[:-1]]
    return np.array(Q+[P[-1]])
YOL = yol_dal()
def hel_c(): return dolgu_im('hel_c', 3000, 2000, HEL)
def gelis(k): return Z['C01'][0]-1.1+.13*((k*7) % 19)
def kucuk_c(c, t, c1):                                                                   # sayfadan gelen küçük kuş: ördek konunca dalın altına kaçar
    q = max(0., t-gelis(1)-1.15)/.55; s = 2.0-.8*sm(t, c1-1.6, c1+.9); yk = 1000+76-.93*41*s; X = 690+150*q; Y = yk-90*math.sin(math.pi*min(1, q*1.15))+330*max(0, q-.45)
    if q < 1.7: kus(c, 'kuyruksallayan', X, Y, s, -1 if q <= 0 else 1, egim=-.30+.5*min(1, q), kuy=.30*max(0, math.sin(t*13))*(math.sin(t*1.9) > -.2), bak=(1, 0), bas=.25*sm(t, c1-.4, c1)-.3*sm(t, c1+.6, c1+.9), t=t)
def kare_c(t):
    c1, c2, c3, c4, c5 = (Z[i][0] for i in ('C01', 'C02', 'C03', 'C04', 'C05')); q0 = sm(t, c1-1.6, c1+1.6); z = .435+.565*q0; cx, cy = 960+20*math.sin(t*.4)*(1-q0), 540; w = sm(t, c2-.3, c2+1.3); z *= 1+.34*w; cy += 60*w; w = sm(t, kel('C02', 'Kaf')-.3, kel('C02', 'O bize')-.1); z *= 1-.32*w; cy += -170*w; w = sm(t, c4-.2, c4+1.2); z *= 1+.10*w; cy += 60*w; w = sm(t, kel('C04', 'Sonra'), kel('C04', 'Sonra')+1.4); z *= 1-.08*w; cy -= 90*w; w = sm(t, c5-.5, c5+.7); z *= 1+.24*w; cy += 215*w
    w = sm(t, c3-.3, c3+1.3)*(1-sm(t, c4-.3, c4+.7)); cy -= 290*w; z *= 1+.06*w
    if 'D01' in Z: cx, cy, z = kam(t, (cx, cy, z), s_d.kam1())
    k = Kare(t, cx, cy+OY, z); c, d = k.c, k.d; d.isx = .02*t
    if t < c1+1: son_ucanlar(c, t)
    if t < Z['B03'][1]+.85: yazi(c, 'SIR', 960, 1590, 620, KOB, 1-sm(t, Z['B03'][1]+.3, Z['B03'][1]+.8))     # B duvarındaki söz burada söner
    c.translate(0, OY)
    if cy-540/z > 1500: s_d.d1(k, c, d, t); return k
    bul = 'D01' in Z and t > Z['D01'][0]-.6
    hq = sm(t, c1-1.2, c1+1.2); hq > 0 and bas(c, hel_c(), 960, 540, 1, 1, hq)
    # Kaf Dağı: laleler dağ olur
    kf = kel('C02', 'Kaf'); uz = kel('C02', 'O bize')+.6; g = yay((t-kf+.5)/1.3); u = sm(t, uz, uz+1.8); lal = sm(t, kf-.75, kf-.1)
    if lal > 0:
        s = .74-.36*u; y = 395-215*u; dgs = sm(g, .25, .8)
        if dgs < 1: [lale(c, 960+dx*s, y-(h*s-134)*g*.0, -1.57, (150+h*1.05*sm(g, .1, .9))*.76*s, col, lal, .35+.9*g) for dx, h, col in ((-330, 430, KOB), (330, 460, KOB), (0, 760, TUR))]
        if dgs > 0: c.saveLayerAlpha(None, int(255*dgs)); kafdagi(c, 960, y+12, s*(.86+.14*dgs)); c.restore()
        if t > c3-.4:                                                                    # dünyanın bittiği yer: dağın ardında karo yok
            for j in range(d.n[0]):
                for i in range(d.n[1]):
                    Y = d.Y[j, i]-OY; X = d.X[j, i]
                    if Y < y-300*s-280: v = sm(t, c3-.2+.5*abs(d.R[j, i, 0])*.6+max(0, (y-300*s-Y))/900, c3+.5+.5*abs(d.R[j, i, 0])*.6+max(0, (y-300*s-Y))/900); d.olc[j, i] = 1-v if abs(X-960) > 130 or Y < y-760*s-150 else 1
    # yol
    ys = kel('C04', 'Sonra')-.2; yg = sm(t, ys, kel('C04', 'Yıllar')+1.0)
    if yg > 0: dal(c, YOL, 15, MER, yg, [(u_, z_, 74-34*u_, 20-8*u_, cc, None) for u_, z_, cc in zip(np.linspace(.05, .95, 22), [1, -1]*11, [ZUM, TUR]*11)], t)
    # tüy: hüthütün arkasından süzülür, "bize yakın" derken önden geçer
    tt = kel('C02', 'O tüy'); q = (t-tt+.6)/3.4
    if 0 < q < 1 and t < kel('C02', 'O bize')-.2: a = -.4+.5*math.cos(q*9); X = cx+(420+150*math.sin(q*9)-60*q)/z; Y = cy+(-640+1180*q)/z; tuy(c, X, Y, a, .95)
    if 'B03' in Z and t < c1+3.2: kucuk_c(c, t, c1)
    for i, (P, y_) in enumerate(zip(D1, Y1)): gg = sm(t, c1-1.7+.18*i, c1+.5+.18*i); gg > 0 and dal(c, P, 16 if i != 4 else 19, ZUM if i == 4 else TUR, gg, y_, t)
    for j, (b_, u_, tr_, yk_) in enumerate(CIC):
        x, y = _ust(D1[b_], u_); g_ = sm(t, c1-.7+.09*j, c1+.4+.09*j); a_ = -1.57+(.35 if b_ % 2 else -.35)+.04*math.sin(t*1.4+j)
        if g_ > 0: (lale(c, x, y, a_, 100, MER if j % 2 else KOB, g_) if tr_ == 'l' else karanfil(c, x, y, a_, 112, MER if j % 3 else KOB, g_) if tr_ == 'k' else gul(c, x, y, 74, MER if yk_ else KOB, g_))
    # ülkelerin kralları: üst sırada dört başlık, beşinci karo boş
    ku = kel('C01', 'Her ülkenin'); bo = kel('C01', 'kuşların'); cik = 1-sm(t, c2-.35, c2+.1)
    if t > ku-.1 and cik > 0:
        for i in range(5):
            x = 960+(i-2)*240; X = (math.floor(x/240)+.5)*240; Y = (math.floor((120+OY)/240)+.5)*240-OY; e = yayl(t, ku+.28*i, .45)*cik if i < 4 else 0
            if i < 4: c.drawRect(skia.Rect.MakeXYWH(X-120, Y-120, 240, 240), dolgu([KOB, AK, TUR, AK][i], min(1, e))); tac(c, X, Y+6, 1.25, i, e)
            elif t > bo-.2: e = sm(t, bo-.1, bo+.3)*cik; c.drawRect(skia.Rect.MakeXYWH(X-120, Y-120, 240, 240), dolgu(AK, e)); c.drawRect(skia.Rect.MakeXYWH(X-98, Y-98, 196, 196), kalem(MER, 7, e*(.75+.25*math.sin(t*5)))); j_, i_ = int((Y+OY)//240)-d.j0, int(X//240)-d.i0; 0 <= j_ < d.n[0] and 0 <= i_ < d.n[1] and d.sir.__setitem__((j_, i_), 1)
    # kuşlar
    d1_ = Z['D01'][0] if 'D01' in Z else 1e9; ck = kel('C04', 'Kuşlar'); ink = kel('C04', 'Yıllar')
    for i in range(len(SUR)):
        if bul and i == 2: continue
        p = {}; x, y = yer(i); s_ = SUR[i][4]
        if bo-.1 < t < c2+.4: X = 1440; p = dict(bak=(max(-1, min(1, (X-x)*s_/500)), -.8), bas=-.30 if (X-x)*s_ > 0 else -.12)
        elif c2+.4 < t < ck: p = dict(bak=(max(-1, min(1, (960-x)*s_/400)), .1))
        if ck-.1 < t < ink+1.6:                                                          # coşku: kanat çırpar; yol uzadıkça kanatlar birer birer iner
            dur = ink-.5+.10*((i*5) % 19); e = sm(t, ck+.05*(i % 5), ck+.25+.05*(i % 5))*(1-sm(t, dur, dur+.35)); f = math.sin(t*15+i)
            if e > .05: p = dict(kanat_=25+48*f*e, elg=-22*math.cos(t*15+i), ac=1., gaga=.5*max(0, math.sin(t*9+i*2)), bas=-.2); kon(c, i, t, gelis(i), (0, -9*abs(f)*e), **p); continue
        if t > c5-.4: m = sm(t, c5-.2+.16*(i % 6), c5+.15+.16*(i % 6))*(1-sm(t, d1_-.5+.1*(i % 5), d1_-.1+.1*(i % 5))); tr = SUR[i][0]; sr = {6: 0, 12: 1, 11: 2, 2: 3, 14: 4, 15: 5, 8: 6, 3: 7, 1: 8, 4: 9}.get(i, 10+i % 4); q_ = c5-.05+.11*sr; g_ = d1_+.9+.09*sr; p = dict(don=donus(sm(t, q_, q_+.24)-sm(t, g_, g_+.3)), **[dict(bak=(.6, -.7*m), bas=-.25*m), dict(bas=1.1*m, bak=(0, 1.*m), boyun=.5*m), dict(bak=(.7, .2)), dict(goz=1-.85*m, bak=(1, 0))][i % 4])
        kon(c, i, t, gelis(i), **p)
    # hüthüt
    hg = c2-1.2
    if t > hg and not ('D01' in Z and t > s_d.hut_kalk()):
        q = (t-hg)/1.25; X, Y = 960, 700-bacak_boy('huthut', 1.45)*.93; P0 = bez((800, 742), (900, 690), (1040, 700), (1130, 735), 20); dal(c, P0, 16, ZUM, sm(t, hg-.3, hg+.6), [(.3, 1, 70, 20, TUR, KOB), (.8, -1, 70, 20, TUR, KOB)], t); ib = .05+.95*yayl(t, kel('C02', 'İbiği'), .5); ib = ib if t > kel('C02', 'İbiği') else .1; kon_ = t > kel('C02', '"Bizim')-.05 and t < Z['C02'][1]+.1; ga = .55*abs(math.sin(t*11))*(.4+.6*abs(math.sin(t*2.3))) if kon_ else 0
        if q < 1: e = yay(q); pz, yk = ucus(t*2.9); kus(c, 'huthut', X-900*(1-e), Y-520*(1-e)-60*math.sin(math.pi*q)+yk*(1-q), 1.45, 1, egim=-.12-.4*sm(q, .6, 1), bacak=q > .7, ibik=.1, **pz)
        else: kus(c, 'huthut', X, Y+8*(1-yayl(t, hg+1.25, .45)), 1.45, donus(sm(t, c5+.75, c5+1.0)-sm(t, c5+1.65, c5+1.9)), egim=-.32+.05*math.sin(t*1.7)-(.10*sm(t, uz-.4, uz) if t < c4 else 0), ibik=min(1.1, ib)*(1-.75*sm(t, c5+.5, c5+1.6)), gaga=ga, bas=.06*math.sin(t*3.1)*(1 if kon_ else .3)-(.30*sm(t, kf-.2, kf+.4)*(1-sm(t, c4-.3, c4)) if t < c4 else 0), bak=(.5, -.6*sm(t, kf-.2, kf+.4)*(1-sm(t, c4-.3, c4))), goz=goz_(3, t), kuy=.05*math.sin(t*2), **(kapan((t-hg-1.25)/.2, ucus((hg+1.25)*2.9)[0]) if t < hg+1.45 else {}))
    yk_ = (t-kel('C02', 'O bize')+.35)/1.9                                               # yakın: tüy gözümüzün önünden geçer
    if 0 < yk_ < 1: X = 1960-2700*yk_; Y = 60+560*yk_+80*math.sin(yk_*7); tuy(c, X, Y, 2.6+.5*math.sin(yk_*6), 2.0)
    if 'D01' in Z and t > Z['D01'][0]-1.5: s_d.d1(k, c, d, t)
    return k
import s_d

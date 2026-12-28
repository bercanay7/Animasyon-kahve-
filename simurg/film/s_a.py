"""A: tüy. Gece duvarı kaplar, tüy iner, kopyaları karo karo çoğalır, kopyalar kanat olur."""
from ortak import *; from saat import *
YER_ = (1010., 1500.); R_ = np.random.default_rng(3); YIL = [(R_.uniform(-300, 2200), R_.uniform(-500, 1150), R_.uniform(7, 15), R_.uniform(0, 6)) for _ in range(120)]
def tuy_yeri(t):                                                                         # sarkaç salınışı: yanlarda yavaşlar ve hafif yükselir
    a, b = Z['A01'][0]-2.0, kel('A02', 'ortasına')+.1; u = max(0., min(1., (t-a)/(b-a))); f = 2*math.pi*(1.75*u); g = 330*(1-u)**.75; x = YER_[0]+g*math.sin(f+.4)-0*u; y = -330+(YER_[1]+330)*(u**1.05)-46*(1-u)*abs(math.sin(f+.4)); hiz = math.cos(f+.4)*(1-u)**.6
    return x, y, -.25+.62*hiz*(1 if u < 1 else 0)-.10*u, u
def cevre(c, t, gn):                                                                     # Çin: bulut bantları, kayalar, dolunay
    for x, y, r, f in YIL:
        a = gn(x, y)*(.55+.45*math.sin(t*1.5+f))
        if a > .05: yildiz(c, x, y, r, a=a)
    a = gn(1560, 180); a > 0 and (c.drawCircle(1560, 180, 118, dolgu(AK, a)), c.drawCircle(1560, 180, 118, kalem(SOL, 5, a)), [c.drawCircle(1560+dx, 180+dy, r, dolgu(SOL, a*.5)) for dx, dy, r in ((-36, -28, 22), (30, 22, 30), (18, -50, 12), (-44, 40, 13))])
    for i, (x, y, s, yon, col) in enumerate(((330, 420, 150, 1, SOL), (1500, 560, 170, -1, TUR), (260, 900, 190, 1, TUR), (1720, 980, 160, 1, AK), (840, 1010, 120, -1, SOL))): q = gn(x, y); q > .5 and bulut(c, x+26*math.sin(t*.25+i), y, s, col, 1., yon)
def dag(c, x, y, w, h, col, ic, a=1., dip=1500.):                                                    # dilimli çini kayası
    P = [(x-w*.5, y), (x-w*.36, y-h*.42), (x-w*.20, y-h*.46), (x-w*.06, y-h), (x+w*.07, y-h*.90), (x+w*.18, y-h*.50), (x+w*.34, y-h*.40), (x+w*.5, y)]; p = yol(P+[(x+w*.5, y+dip*.5), (x+w*.44, y+dip), (x-w*.44, y+dip), (x-w*.5, y+dip*.5)], True); c.drawPath(p, dolgu(col, a)); c.save(); c.clipPath(p, True)
    for i in range(1, 4): c.drawPath(yol([(q[0]+(x-q[0])*.13*i, q[1]+h*.17*i) for q in P]), kalem(ic, 15-3*i, a))
    c.restore(); c.drawPath(p, kalem(TAH, 3, a))
def zemin(c, t, g):
    if g <= 0: return
    for x, y, w, h, col, ic in ((260, 1560, 760, 420, TUR, KOB), (1690, 1580, 820, 470, TUR, KOB), (960, 1640, 900, 250, KOB, SOL), (560, 1720, 700, 230, ZUM, TUR), (1430, 1740, 760, 250, ZUM, TUR)): dag(c, x, y+(1-g)*600, w, h, col, ic)
    for i, x in enumerate((120, 700, 1240, 1830)): bulut(c, x+20*math.sin(t*.3+i), 1690-30*(i % 2)+(1-g)*600, 170, AK, 1., 1 if i % 2 else -1)
KOPYA = [(AK, TUR, KOB, MER), (KOB, AK, SOL, MER), (AK, KOB, SOL, MER), (TUR, AK, KOB, MER), (AK, MER, KOB, TUR), (GEC, TUR, AK, MER), (AK, ZUM, KOB, MER), (MER, AK, KOB, TUR)]
def kop_im(v, ev):                                                                       # ev: 0 toz, 1 çizgi, 2 boya
    zm, an, ic, gz = KOPYA[v]; a = -1.05+.28*((v*5) % 4-1.5); return sprite(('kop', v, ev), 260, 260, lambda c: tuy(c, -86*math.cos(a)*1.02, -86*math.sin(a)*1.02, a, .43, 1. if ev == 2 else 0., 1. if ev else 0., 1. if ev == 0 else 0., an, ic, gz))
TURL = [k for k in TUR_ if k not in ('kuyruksallayan',)]
def kus_uc(c, t, X, Y, kn, tr, h, t0):                                                    # tüy → kanat → kuş; sonra karosundan çıkar, karo beyaz kalır
    q = max(0., t-t0); X2 = X+q*q*520*(1+.2*h[0])+q*60; Y2 = Y-q*q*190*(1+.3*h[1])+26*math.sin(q*3+h[3])*min(1, q); X2 < 3600 and bas(c, ucan(tr, t*2.6+h[4]), X2, Y2, .62*sm(kn, .3, .85), 1, sm(kn, .3, .7), -.18*min(1, q))
def tur_sec(h, i, j): return TURL[int(abs(h[3])*977+i*7+j*11) % len(TURL)]
def son_ucanlar(c, t):                                                                   # C başlarken gökte kalanlar
    d = Duvar(960+20*math.sin(t*.4), 1490, .435, 240)
    for j in range(d.n[0]):
        for i in range(d.n[1]): X, Y = float(d.X[j, i]), float(d.Y[j, i]); h = d.R[j, i]; kus_uc(c, t, X, Y, 1.6, tur_sec(h, i+d.i0, j+d.j0), h, Z['A04'][0]+1.7+.55*abs(float(h[2])))
def kare_a(t):
    A3 = Z['A03'][0]; A4 = Z['A04'][0]; x, y, a, u = tuy_yeri(t); cy = 540+max(0, min(1, 1))*0; w = sm(t, Z['A01'][0]-.2, kel('A02', 'ortasına')+.3); cy = 330+(1240-330)*w; uz = sm(t, A3-.1, kel('A03', 'Bütün')+.6); z = 1-.565*uz; cy += 250*uz
    k = Kare(t, 960+20*math.sin(t*.4), cy, z); c, d = k.c, k.d; T0 = -1.0; nj, ni = d.n; d.isx = .02*t; d.sir[:] = .55+.45*sm(t, 0, 1.2)
    gec = lambda X, Y: sm(t-T0-(Y+400)/1500*1.1, 0, .55)
    for j in range(nj):
        for i in range(ni): g = sm(t-T0-(d.Y[j, i]+400)/1500*1.1-.45*abs(d.R[j, i, 4])*.5, 0, .4); g > 0 and karo(c, d, j, i, GEC if (i+d.i0+j+d.j0) % 2 else kar(GEC, LAC, .35), g)
    cevre(c, t, gec); tz = kel('A02', 'ortasına')+.1; zemin(c, t, yay((t-Z['A01'][0]-.9)/1.8)); q = (t-kel('A02', 'Kuşu')+.2)/1.7                      # gökten geçen gölge
    if 0 < q < 1: p = skia.Paint(Color=renk((4, 9, 34), .80), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22), AntiAlias=True); X = -900+3900*q; Y = 1010-150*q; c.save(); c.translate(X, Y); c.rotate(-6); c.drawPath(yol([(520, 0), (260, -50), (60, -330), (-160, -420), (-60, -120), (-420, -30), (-820, 40), (-420, 60), (-40, 110), (-200, 420), (60, 330), (270, 60)], True), p); c.restore()
    if t > tz: dalga(d, *YER_, t-tz, 1050, 190, .20)
    # kopyalar: tüyden dışa doğru her karoda toz, çizgi, boya
    if t > A3-.05:
        son = kel('A03', 'Bütün')+1.4; ku = []
        for j in range(nj):
            for i in range(ni):
                X, Y = float(d.X[j, i]), float(d.Y[j, i]); r = math.hypot((X-YER_[0]-60)*.8, Y-YER_[1]+60); t1 = A3+.1+(son-A3-.6)*min(1, r/2100)**.8+.15*abs(d.R[j, i, 0]); q = t-t1
                if q <= 0: continue
                v = (((i+d.i0+99)*73856093 ^ (j+d.j0+99)*19349663 ^ 0x5bd1) // 7) % 8; v = 0 if v == 7 and (i+d.i0+j+d.j0) % 3 else v; e = sm(q, 0, .22); kn = kanatla(t, r, d.R[j, i, 5]); t0 = Z['A04'][0]+1.7+.55*abs(float(d.R[j, i, 2])); gi = sm(t, t0+.10, t0+.55); karo(c, d, j, i, AK, e); gi < 1 and karo(c, d, j, i, KOPYA[v][0], e*(1-gi))
                for ev, (p0, p1) in enumerate(((.05, .3), (.32, .62), (.66, 1.0))): al = sm(q, p0, p1)*(1-sm(q, .7, 1.0) if ev == 0 else 1); al > 0 and kn < 1 and bas(c, kop_im(v, ev), X, Y, 1+.05*math.sin(q*3)*(1-min(1, q)), 1, al*(1-sm(kn, .45, .8)), kn*1.2)
                d.egx[j, i] += .10*math.exp(-q*3.2)*math.sin(q*9); d.sir[j, i] = min(d.sir[j, i], .25+.75*sm(q, .7, 1.3)); kn > .3 and ku.append((X, Y, kn, tur_sec(d.R[j, i], i+d.i0, j+d.j0), d.R[j, i], t0))
        for q_ in ku: kus_uc(c, t, *q_)
    if t < A3+.6 or True:
        s = 1.22; a2 = a if t < tz else -.35+.05*math.exp(-(t-tz)*2)*math.sin((t-tz)*9); al = 1-sm(t, A3+1.0, A3+1.5)
        if al > 0: X, Y = (x, y) if t < tz else YER_; c.save(); p = skia.Paint(Color=renk(SOL, .30*al), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60), AntiAlias=True); c.drawOval(skia.Rect.MakeXYWH(X-250, Y-150, 500, 300), p); c.restore(); tuy(c, X-232*math.cos(a2), Y-232*math.sin(a2), a2, s)if al >= 1 else None
    return k
def kanatla(t, r, z): return max(0., min(1.6, (t-Z['A04'][0]-.05-.9*min(1, r/2300)-.12*z)/.55))

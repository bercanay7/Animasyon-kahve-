"""E02-E03: gözdeki ışığın içinden duvar açılır; hüthüt karoları dolaşır, herkes havalanır; küçük kuş saymaya kalkar; ayın üstü kararır."""
from ortak import *; from saat import *; from s_a import TURL, KOPYA, tur_sec, kus_uc
import s_e
CX, CY, ZE = 960., 3400., .435
BG = [AK, KOB, TUR, (238, 226, 196), MER, SOL, ZUM, GEC]
def ozet(i, j): return ((i+99)*73856093 ^ (j+99)*19349663) & 0x7fffffff
def karo_kus(tr, v):                                                                      # karosunda duran kuş: renk, dal, çiçek
    def f(c):
        zem = BG[v]; koyu = sum(zem) < 420; dc = (AK if koyu else ZUM); P = bez((-125, 74), (-40, 104), (40, 58), (125, 84), 24); sap(c, P, 9, dc); [yaprak(c, *P[i], a, 44, 14, (SOL if koyu else TUR), None, .3) for i, a in ((3, -.9), (8, 1.), (15, .7), (20, -1.))]; (lale(c, -92, 70, -1.35, 50, MER if v != 4 else AK) if v % 2 else karanfil(c, 92, 70, -1.7, 52, MER if v != 4 else AK)); s = 1.14 if TUR_[tr]['by'] < 40 else .86; s *= .9 if tr == 'tavus' else 1.; kus(c, tr, 0+(26 if tr == 'tavus' else 0), 82-s_e.ayak(tr, s), s, 1, egim=-.32 if TUR_[tr]['by'] < 40 else -.16)
    return sprite(('kk', tr, v), 260, 260, f)
YER_K = (4, 15)                                                                           # küçük kuşun karosu (i, j)
KUCX, KUCY = (YER_K[0]+.5)*240, (YER_K[1]+.5)*240
def T8(): return Z['E02'][1]+7.2                                                          # küçük kuş da kalkar
def T9(): return Z['E03'][1]+.3
def kalk(i, j, h):                                                                        # her karonun havalanış anı: dalga dalga
    a = kel('E02', 'Yola')-.1; r = math.hypot((i+.5)*240-CX-900, ((j+.5)*240-CY)*1.2); return a+r/560+.55*abs(float(h[0]))
def hut_gez(t):                                                                           # hüthüt karodan karoya: cevap verdiği karo canlanır
    a = Z['E02'][0]-.9; u = (t-a)/4.4; return CX-2500+5300*u, CY-620+430*math.sin(u*8.5)+900*max(0, u-.75), u
def gok(c, d, t, w0, faz=0):                                                              # gece karoları aşağıdan yukarı değil, uçuş yönünden gelir
    for j in range(d.n[0]):
        for i in range(d.n[1]): g = sm(t, w0(d.X[j, i], d.Y[j, i])+.25*abs(d.R[j, i, 0]), w0(d.X[j, i], d.Y[j, i])+.55+.25*abs(d.R[j, i, 0])); g > 0 and karo(c, d, j, i, GEC if (i+d.i0+j+d.j0) % 2 else kar(GEC, LAC, .35), g)
_q = np.random.default_rng(12); SEL = [(_q.uniform(-1.35, 1.35), _q.normal(0, .36), _q.choice([.42, .62, .62, .9, .9, 1.3], p=[.2, .25, .2, .17, .13, .05]), _q.uniform(0, 1), int(_q.integers(0, 99)), _q.uniform(.6, 1.3)) for _ in range(330)]; SEL.sort(key=lambda s: s[2])
def sel(c, t, cx, cy, z, g, on=True):                                                     # kuş seli, kameraya göre: iki yana salınan ırmak
    for x, y, s, f, tr, h in SEL:
        if (s > 1.) != on: continue
        X = ((x+1.6+(t*.018*h*(1.5-s*.4))) % 3.2)-1.6; yy = y*(1-.25*abs(X))+.16*math.sin(X*2.6+t*.5); X2 = cx+X*1250/z; Y2 = cy+yy*640/z+(30*math.sin(t*1.7+f*6))/z; q = g*1.35-(X+1.6)/3.2*.35-.3*f
        if q <= 0: continue
        Y2 += (1-yay(q))*1500/z; X2 -= (1-yay(q))*900/z; kx, ky = cx-40/z, cy+40/z; dx, dy = X2-kx, (Y2-ky)*1.25; rr = math.hypot(dx, dy)+1; R0 = (250+90*s)/z; X2, Y2 = (kx+dx/rr*(R0+rr*.45), ky+dy/rr*(R0+rr*.45)/1.25) if rr < R0/.55 else (X2, Y2); bas(c, ucan_g(TURL[tr % len(TURL)], t*(2.5+.5*h)+f), X2, Y2, s*.55/z*(1.15 if on else 1.), 1, 1, -.12-.10*math.cos(X*2.6+t*.5))
AY = (6200., 1500., 560.)                                                                 # ayın yeri ve yarıçapı (duvar)
def ay(c, x, y, r, a=1., hl=1.):
    for k, q in ((1.5, .10), (1.22, .16)): c.drawCircle(x, y, r*k, dolgu(SOL, a*q*hl))
    c.drawCircle(x, y, r, dolgu((250, 244, 222), a)); c.drawCircle(x, y, r, kalem(SOL, r*.035, a)); [c.drawCircle(x+dx*r, y+dy*r, q*r, dolgu((222, 214, 190), a*.7)) for dx, dy, q in ((-.36, -.28, .19), (.30, .22, .26), (.18, -.50, .10), (-.44, .40, .11), (.52, -.22, .08))]
_g = np.random.default_rng(5); GOL = [(_g.uniform(0, 1), _g.normal(0, .55), _g.uniform(.75, 1.7), _g.uniform(0, 1), int(_g.integers(0, 99)), _g.uniform(.8, 1.25)) for _ in range(210)]
def golgeler(c, t):                                                                       # kuş gölgeleri ayın üstünden geçer; arttıkça ay kararır
    a = kel('E03', 'Öyle')-.6; b = Z['E03'][1]+1.6; x0, y0, r = AY; c.save(); p = skia.Path(); p.addCircle(x0, y0, r); c.clipPath(p, True)
    for f, y, s, h, tr, v in GOL:
        t0 = a+(b-a-2.2)*(.5+.5*math.copysign(abs(2*f-1)**1.35, 2*f-1)); q = (t-t0)/(1.9/v)
        if -.05 < q < 1.05: bas(c, golge(TURL[tr % len(TURL)], t*2.6+h), x0-r*1.4+2.8*r*q, y0+y*r*1.05-r*.22*math.sin(q*3), s*.66, 1, .94, -.08)
    c.restore()
def kam_f0():
    e3 = Z['E03'][0]; q = T8(); o = kel('E03', 'Öyle'); return [(q-3.4, q-1.6, KUCX+40, KUCY-10, 1.25), (q+.2, q+1.9, KUCX+1900, KUCY-1300, .62), (q+1.9, o-.3, AY[0]-1900, AY[1]+330, .60), (o-1.1, o+1.0, AY[0], AY[1], .62)]
def kucuk_yer(t):                                                                         # küçük kuş: karosunda bekler, sonra ırmağın içinde
    q = T8(); u = max(0., t-q)
    if u == 0: return KUCX, KUCY+82-s_e.ayak('kuyruksallayan', 1.5), 1.5
    cx, cy, z = kam(t, (CX, CY, ZE), kam_f0()); w = sm(u, 0, 1.7); return (KUCX+500*u*u*(1-w)+(cx-(-60)/z)*w if False else KUCX+(cx-40/z-KUCX)*w), KUCY+20+(cy+40/z-KUCY)*w-150*math.sin(math.pi*min(1, u/1.7)), 1.5+(1.75/z-1.5)*w
def kare_f0(t):
    cx, cy, z = kam(t, (CX, CY, ZE), kam_f0()); k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t; q8 = T8(); e2, e3 = Z['E02'][0], Z['E03'][0]; ku = []
    hx, hy, hu = hut_gez(t); gb = q8+.9
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0, j+d.j0; X, Y = float(d.X[j, i]), float(d.Y[j, i]); h = d.R[j, i]
            if not (-7 < I < 16 and 7 < J < 22): continue
            if (I, J) == YER_K: g = sm(t, e2+.6, e2+1.0); karo(c, d, j, i, (246, 240, 220), g*(1-sm(t, q8+.1, q8+.5))); continue
            o = ozet(I, J); tr = TURL[o % len(TURL)]; v = (o//17) % 8; ta = Z['E01'][1]+.75+abs((X-CX)/2300+1)*1.55+.35*abs(h[1]); g = sm(t, ta, ta+.35); t0 = kalk(I, J, h); u = t-t0
            if g <= 0: continue
            gi = sm(u, .05, .5)
            if gi < 1: karo(c, d, j, i, BG[v], g*(1-gi))
            hz = .06*math.exp(-abs(t-ta-.2)*5)*math.sin((t-ta)*22)
            if u < .06: bas(c, karo_kus(tr, v), X, Y+3*math.sin(t*2+o)*0, 1+.05*math.sin(math.pi*sm(t, ta, ta+.5)), 1, g); d.egx[j, i] += hz*2
            else:
                if u < .5: c.save(); c.restore()
                ku.append((X, Y, u, tr, h, o)); d.egx[j, i] += .11*math.exp(-u*3)*math.sin(u*10)
    if t > gb: gok(c, d, t, lambda X, Y: gb+max(0, (6000-X)/9000+(Y-1000)/5200)*1.0+max(0, X-KUCX)/7000)
    if t > gb+.5:
        for i in range(90): x, y = 600+(i*911) % 8200, -600+(i*577) % 3900; a = sm(t, gb+1, gb+2); math.hypot(x-AY[0], y-AY[1]) > AY[2]*1.3 and yildiz(c, x, y, 13+i % 5*3, a=a*(.45+.45*math.sin(t*1.4+i))*(1-sm(t, Z['F01'][0]-2.4, Z['F01'][0]-1.55)))
        ag = sm(t, gb+.6, gb+1.8); sn_ = 1-sm(t, Z['F01'][0]-2.4, Z['F01'][0]-1.55); ay(c, *AY, ag, sn_); golgeler(c, t)
        for i, (dx, dy, s, yn) in enumerate(((-1500, 700, 330, 1), (1250, -500, 300, -1), (-2300, -300, 300, 1), (900, 820, 360, 1), (-3400, 800, 330, -1))): bulut(c, AY[0]+dx+30*math.sin(t*.3+i), AY[1]+dy, s, (SOL, AK, TUR)[i % 3], sm(t, gb+.8+.2*i, gb+1.8+.2*i)*sn_, yn)
    for X, Y, u, tr, h, o in ku:                                                          # karodan çıkıp sağ yukarı akar
        e = u*u; X2 = X+130*u+420*e*(1+.25*h[0]); Y2 = Y-60*u-150*e*(1+.3*h[1])+30*math.sin(u*3+h[3]); s = .62+.40*min(1, u); X2 < cx+1300/z and bas(c, ucan_g(tr, t*(2.4+.3*h[2])+h[4]), X2, Y2, s, 1, 1, -.10-.14*min(1, u))
    if hu < 1.25: pz, yk = ucus(t*2.8); kus(c, 'huthut', hx, hy+yk*2, 3.3, 1, egim=-.12+.05*math.cos(hu*8.5), bacak=False, ibik=.85, gaga=.5*abs(math.sin(t*9)), t=t, **pz)
    gs = sm(t, q8+1.2, q8+3.6)*(1-sm(t, Z['E03'][1]-.6, Z['E03'][1]+1.2)); gs > 0 and sel(c, t, cx, cy, z, gs, False)
    x, y, s = kucuk_yer(t); u = t-q8; g = sm(t, e2+.6, e2+1.0); by = kel('E03', 'Bir,'); br = kel('E03', 'Bıraktı')
    if u < 0: et = sm(t, q8-1.6, q8-1.3)-sm(t, q8-1.0, q8-.7); g > 0 and (c.saveLayerAlpha(None, int(255*g)) if g < 1 else c.save(), s_e.kucuk(c, t, x, y, s, donus(et), egim=-.32+.14*sm(u, -.45, -.1)-.2*sm(u, -.1, 0), bak=(.6, -.3), bas=-.12*sm(t, q8-2.4, q8-2.)*(1-sm(u, -.4, -.2)), kuy=s_e.salla(t)), c.restore())
    elif t < Z['E03'][1]+1.2:
        n = [sm(1-abs(t-kel('E03', w)-.1)/.28, 0, 1) for w in ('Bir,', 'iki,', 'üç...')]; cık = sm(t, Z['E03'][1]-.3, Z['E03'][1]+1.0); pz, yk = ucus(t*4.1); X, Y = x+2600*cık, y-900*cık
        for m, (dx, dy, tr) in enumerate(((-560, -300, 'papagan'), (180, -390, 'turna'), (640, -180, 'karga'))):   # sayılan üç kuş yanından geçer
            q = (t-kel('E03', ('Bir,', 'iki,', 'üç...')[m])+.9)/1.9
            if 0 < q < 1.15: XX, YY = x+(dx-500+1000*q)/z, y+(dy+60*math.sin(q*5))/z; n[m] > .02 and yazi(c, str(m+1), XX+40/z, YY-120/z-14*n[m]/z, 170/z, (255, 214, 96), n[m]); bas(c, ucan_g(tr, t*2.6+m*.3), XX, YY, 1.2/z, 1, sm(q, 0, .1)*(1-sm(q, 1., 1.15)), -.12)
        sasa = sm(t, br-.1, br+.2); kus(c, 'kuyruksallayan', X, Y+yk*s, s, 1, egim=-.14, bacak=u < .12, bas=-.30*sum(n)*.8+.25*sasa*math.sin(t*6)*(1-sm(t, br+.9, br+1.3)), bak=(.5, -.8*max(n)), gaga=.5*max(n), t=t, **pz)
    gs > 0 and sel(c, t, cx, cy, z, gs, True); return k

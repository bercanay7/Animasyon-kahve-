"""E: beş bahane yan yana (D06), küçük kuş (D07), hüthüt (D08), Attar'ın sayfası ve göz (E01). Duvar ekseni D05 ile aynı (OY eklenmiş)."""
from ortak import *; from saat import *; import s_c, s_d, s_b
PX, PW, YT, YZ = -960., 720., 2640., 3840.                                               # beş pano: x başı, eni; üstü, zemini
def ayak(tr, s): return bacakb(tr, s)*.94
def bacakb(tr, s): return (TUR_[tr]['H']*.34+TUR_[tr]['bc'])*s
def goz1(t, k): u = (t*.33+k*.27) % 1.; return 1-sm(1-abs(u-.5)/.02, 0, 1)
def pano_zemin(c, n, t):
    x0 = PX+n*PW; r = skia.Rect.MakeLTRB(x0, YT, x0+PW, YZ); c.save(); c.clipRect(r, True); bg = (KOB, MER, GEC, TUR, kar(AK, KUM, .5))[n]; c.drawRect(r, dolgu(bg)); xm = x0+PW/2
    if n == 0:
        for q in range(9): y = YT+120+q*140; X = np.linspace(x0-20, x0+PW+20, 40); c.drawPath(yol([(x, y+15*math.sin(x/62.+q+t*1.6)) for x in X[::3]]), kalem((TUR, SOL)[q % 2], 26)); q % 2 and bulut(c, x0+200+q*70 % 420, y+60, 92, AK, 1., 1)
        K = yol([(x0-60, YZ-390), (x0+200, YZ-420), (x0+470, YZ-350), (x0+PW+60, YZ-300), (x0+PW+60, YZ+60), (x0-60, YZ+60)], True); c.drawPath(K, dolgu((240, 228, 200))); c.drawPath(K, kalem(AK, 26)); c.drawPath(K, kalem(TAH, 5)); [c.drawCircle(x0+40+i*83 % 660, YZ-270+(i*47) % 240, 6, dolgu(kar(KUM, TAH, .3))) for i in range(18)]
    if n == 1:
        for q in range(8):
            for w in range(3): X, Y = x0+130+w*250+(125 if q % 2 else 0), YT+110+q*150; [c.drawCircle(X+dx, Y+dy, 17, dolgu(AK if q % 2 else (232, 176, 74))) for dx, dy in ((-22, 14), (22, 14), (0, -22))]
    if n == 2:
        [yildiz(c, x0+60+(i*173) % 610, YT+60+(i*97) % 640, 9+i % 4*3, AK, .5+.5*math.sin(t*1.7+i)) for i in range(16)]; c.save(); c.translate(xm, YZ+2); c.scale(2.1, 2.1); c.drawRect(skia.Rect.MakeLTRB(-88, -78, 88, 4), dolgu(MER)); c.drawPath(yol([(-92, -76), (-88, -112), (-50, -124), (50, -124), (88, -112), (92, -76)], True), dolgu(kar(MER, TAH, .18))); c.drawRect(skia.Rect.MakeLTRB(-88, -78, 88, 4), kalem(TAH, 3)); c.drawPath(yol([(-92, -76), (-88, -112), (-50, -124), (50, -124), (88, -112), (92, -76)], True), kalem(TAH, 3))
        [(c.drawRect(skia.Rect.MakeLTRB(x-8, -122, x+8, 4), dolgu(s_d.ALT)), c.drawRect(skia.Rect.MakeLTRB(x-8, -122, x+8, 4), kalem(TAH, 2))) for x in (-58, 58)]; c.drawRect(skia.Rect.MakeLTRB(-15, -90, 15, -54), dolgu(s_d.ALT)); c.drawRect(skia.Rect.MakeLTRB(-15, -90, 15, -54), kalem(TAH, 2.6)); c.restore()
    if n == 3:
        for q in range(17):
            for w in range(9): c.drawArc(skia.Rect.MakeXYWH(x0-40+w*88+(44 if q % 2 else 0), YT+30+q*72, 88, 70), 200, 140, False, kalem(KOB, 6))
        [bas(c, sprite('nil', 200, 160, lambda c: lale(c, 0, 60, -1.57, 100, AK, 1., .8, ic=MER)), x0+130+i*230, YT+330+(i % 2)*190, 1.) for i in range(3)]
    if n == 4:
        for z in (-1, 1): [yaprak(c, xm+z*(270-20*i), YZ-250*i, -1.57+z*(.5-.1*i), 230, 58, ZUM, TUR, -.4*z) for i in range(4)]
        P = bez((xm+150, YZ), (xm+250, YZ-420), (xm+60, YZ-700), (xm+170, YZ-880), 24); sap(c, P, 22, ZUM); gul(c, xm+165, YZ-900, 205, MER, 1., .30*sm(math.sin(t*.8)*.5+.5)); [petal_(c, xm-250+i*120, YZ-26-14*(i % 2), 40*i+20) for i in range(5)]
    c.restore()
    for z, w in ((TAH, 40), (AK, 30), ((222, 170, 78), 8)): c.drawRect(skia.Rect.MakeLTRB(x0+22, YT+22, x0+PW-22, YZ+40), kalem(z, w))
def petal_(c, x, y, a): c.save(); c.translate(x, y); c.rotate(a); c.scale(.55, .3); s_d.petal(c, 100, MER); c.restore()
KU = [('balikcil', 3.3, 0), ('sahin', 3.4, 95), ('baykus', 3.5, 0), ('ordek', 3.5, 40), ('bulbul', 4.1, -90)]
def pano_kus(c, n, t, t0):
    """Beşi de bize bakar gibi durur: önce birbirine, sonra öne; "haklıydı" derken çenesini kaldırır."""
    tr, s, dx = KU[n]; x = PX+(n+.5)*PW+dx; hk = kel('D06', 'Kendince') if t < Z['D07'][0] else 1e9; ce = sm(t, hk+.1*n, hk+.35+.1*n)*(1-sm(t, hk+1.5, hk+2.)); yn = 1 if n < 3 else -1; g = goz1(t, n)*(1-.55*ce)
    if tr == 'baykus': baykus(c, x, YZ-2.1*124-74*s, s, goz=g, bak=(.5*math.sin(t*.9), .1-.6*ce), bas=.10*math.sin(t*.8)+.05*ce, t=t); return
    b = dict(egim=(-.30 if TUR_[tr]['by'] < 40 else -.18)+.02*math.sin(t*1.3+n), bas=.05*math.sin(t*1.1+n)-.30*ce, bak=(.5, -.4*ce), goz=g, kuy=.05*math.sin(t*1.7+n), t=t, baslik=tr == 'sahin'); kus(c, tr, x, YZ-ayak(tr, s), s, yn, **b)
    if tr == 'ordek': hx, hy = bas_yeri(tr, x, YZ-ayak(tr, s), s, yn, b['egim'], dy=-1.); s_d.yatik(c, hx-8, hy-14, .1*math.sin(t*2)-.15, 1.6)
KZ = (-330., 0.)                                                                          # küçük kuşun durduğu yer
def karinca(c, x, y, t, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3): f = math.sin(t*18+i*2.1)*5; [c.drawLine(-6+i*7, -7, -6+i*7+z*5+f, 1, kalem(TAH, 1.8)) for z in (-1, 1)]
    [c.drawOval(skia.Rect.MakeXYWH(x_-w/2, -13-h/2+4, w, h), dolgu(TAH)) for x_, w, h in ((-12, 15, 11), (0, 9, 8), (10, 10, 9))]; c.drawLine(14, -12, 20, -18, kalem(TAH, 1.6)); g = yol([(4, -20), (16, -34), (34, -30), (28, -17), (14, -14)], True); c.drawPath(g, dolgu((226, 180, 96))); c.drawPath(g, kalem(TAH, 1.8)); c.restore()
def kucuk(c, t, x, y, s, yn, **p): kus(c, 'kuyruksallayan', x, y, s, yn, **{**dict(egim=-.30, bak=(.5, 0), goz=goz1(t*1.2, .4), t=t), **p})
def salla(t, h=13.): return .34*max(0, math.sin(t*h))*(math.sin(t*1.9) > -.35)
def kucuk_e(c, t):                                                                        # D07-E01: yürür, konuşur, siner, yeniden sallar
    a = Z['D07'][0]-.5; b = kel('D07', 'Kuyruk')-.1; s = 1.95; ay = ayak('kuyruksallayan', s); u = max(0., min(1., (t-a)/(b-a))); x = -760+(KZ[0]+760)*(u*.8+.2*sm(u)); go = 1 if u < 1 else 0
    kn = kel('D07', '"Karınca') < t < kel('D07', 'dedi') or kel('D07', '"Ben o') < t < Z['D07'][1]; ka = kel('D07', '"Karınca'); by = kel('D07', 'ya ölürüm'); bs = kel('D07', '"Ben o'); sy = kel('D07', 'Beni saymayın') if 'Beni saymayın' in SOZ['D07'] else Z['D07'][1]-1; h8 = Z['D08'][0]
    kk = sm(t, ka-.2, ka+.1)*(1-sm(t, bs-.3, bs)); pn = sm(t, by-.15, by+.05)*(1-sm(t, sy-.3, sy)); si = sm(t, sy-.1, sy+.35)*(1-sm(t, kel('D08', 'yürü'), kel('D08', 'yürü')+.4)); dur = sm(t, h8-1.0, h8-.8)*(1-sm(t, kel('D08', 'sen de')+.2, kel('D08', 'sen de')+.5)); yk = sm(t, h8-.9, h8-.4)*(1-sm(t, Z['E01'][0]-.5, Z['E01'][0]))
    p = dict(egim=-.30+.10*kk+.24*si, bas=.34*kk+.42*si-.34*yk+.05*math.sin(t*2.3), bak=(.6, .6*kk+.7*si-.7*yk), adim=x*.075 if go else None, gaga=.8*abs(math.sin(t*12)) if kn else 0, kuy=salla(t)*(1-dur)*(1-.8*si))
    if pn > .1: p.update(kanat_=6+46*pn*math.sin(t*22), elg=-14*math.cos(t*22), ac=1., kboy=.62+.3*pn)
    if t > Z['E01'][0]-.4: e = Z['E01'][0]; son = kel('E01', 'Yolu'); p.update(bas=.10*math.sin(t*1.7)*(1-sm(t, son-.4, son)), bak=(.35, 0), goz=max(goz1(t, .7), sm(t, son-.3, son)), egim=-.30)
    X = x-26*si-70*pn*0; kucuk(c, t, X, YZ-ay-5*abs(math.sin(x*.075))*go-10*pn*abs(math.sin(t*13)), s, 1, **p); return X, YZ-ay, s
def goz_yeri(t): s = 1.95; T = TUR_['kuyruksallayan']; r = T['bas']; er = r*.448; hx, hy = bas_yeri('kuyruksallayan', KZ[0], YZ-ayak('kuyruksallayan', s), s, 1, -.30, dx=0, dy=0); return hx+(r*.26+.35*er*.55+er*.18)*s, hy+(-r*.16-er*.2)*s   # gözdeki ışık: içinden duvar açılır
def hut_e(c, t):                                                                          # D08: gölge düşer, hüthüt iner
    a = Z['D08'][0]; k0 = a-1.15; s = 2.9; x, y = 150., YZ-ayak('huthut', s); u = (t-k0)/1.15; kc = Z['D08'][1]+.55; al = 1.
    if u <= 0: return
    kn = kel('D08', '"Sus') < t < kel('D08', 'dedi') or kel('D08', '"Herkes') < t < Z['D08'][1]
    if u < 1: e = yay(u*.97); pz, yk = ucus(t*2.9); kus(c, 'huthut', x+900*(1-e), y-620*(1-e)+yk*2*(1-u), s, -1, egim=-.15-.35*sm(u, .6, 1), bacak=u > .7, ibik=.2, **pz)
    else: eg = sm(t, kel('D08', '"Sus')-.3, kel('D08', '"Sus'))*(1-.6*sm(t, Z['D08'][1], Z['D08'][1]+.5)); kus(c, 'huthut', x, y+9*(1-yayl(t, k0+1.15, .45)), s, -1, egim=-.34+.30*eg, bas=.14*eg+.05*math.sin(t*3), ibik=.15+.85*yayl(t, kel('D08', '"Sus')-.2, .5), gaga=.6*abs(math.sin(t*11)) if kn else 0, goz=goz1(t, .2), bak=(.6, .3), t=t, **(kapan((t-k0-1.15)/.2, ucus((k0+1.15)*2.9)[0]) if t < k0+1.35 else {}))
def golge_e(c, t):
    a = Z['D08'][0]; g = sm(t, a-1.0, a-.2)*(1-sm(t, Z['D08'][1]+.2, Z['D08'][1]+.9))
    if g > 0: p = skia.Paint(Color=renk((8, 10, 30), .42*g), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26), AntiAlias=True); x = -60-250*g; q = yol([(x+520, YZ), (x+250, YZ-230), (x+330, YZ-520), (x+150, YZ-470), (x-20, YZ-600), (x-160, YZ-560), (x-120, YZ-420), (x-420, YZ-330), (x-110, YZ-300), (x-60, YZ-120), (x-120, YZ)], True); c.drawPath(q, p)
def sayfa(c, d, t):                                                                       # Attar'ın sayfası küçük kuşun çevresinde açılır
    a = Z['E01'][0]-1.1; b = kel('E01', 'Ben onu')-.2; an = kel('E01', 'sonra bir')
    if t < a: return
    for j in range(d.n[0]):
        for i in range(d.n[1]): r = math.hypot(d.X[j, i]-KZ[0], (d.Y[j, i]-YZ+90)*1.2); g = sm(t, a+r/1100+.1*abs(d.R[j, i, 0]), a+.4+r/1100+.1*abs(d.R[j, i, 0])); w = sm(t, b+r/1000, b+.45+r/1000); g > 0 and karo(c, d, j, i, kar((246, 238, 214), AK, w), g)
    g = 1-sm(t, b, b+.7)
    for i in range(16):                                                                   # yazı satırları; sonra kuşun üstüne de yazılır
        y = YZ-620+i*62; X = np.linspace(KZ[0]-760, KZ[0]+760, 150); us = 5 < i < 11; t0 = an+.12*(i-6) if us else a+.5+.09*i; v = sm(t, t0, t0+1.1); n = int(150*v)
        if n < 3: continue
        P = [(float(x), y+9*math.sin(x*.095+i*2)+5*math.sin(x*.23+i)) for x in X[:n]]; c.drawPath(yol(P), kalem(TAH, 6.5, g*(.85 if not us else .9)))
def ilk_kare(c): pass
def kam_e():
    e = Z['E01']; yl = kel('E01', 'Yolu'); gx, gy = goz_yeri(0); return [(Z['D06'][0]-2.4, Z['D06'][0]-.4, 840, 3340, .50), (Z['D06'][1]+.05, Z['D07'][0]+.9, -290, YZ-150, 1.55), (Z['D08'][0]-1.2, Z['D08'][0]+.2, -160, YZ-190, 1.36), (Z['D08'][1]+.1, e[0]+.5, KZ[0]+40, YZ-120, 1.8), (yl-.5, yl+.7, gx, gy, 4.6), (Z['E01'][1]-.75, Z['E01'][1]+.95, gx, gy, 480.)]
def T6(): return Z['D06'][0]-2.5                                                          # denizden panolara geçiş başı
def T7(): return Z['E01'][1]+.95                                                          # göz bebeği kareyi doldurur
def sahne(c, d, t):
    c.drawRect(skia.Rect.MakeLTRB(-6000, YZ, 7000, YZ+240), dolgu((222, 206, 170))); [(lambda x: (c.drawPath(yol([(x, YZ+190), (x+60, YZ+90), (x+120, YZ+190)]), kalem(MER, 10)), yildiz(c, x+60, YZ+150, 24, KOB)))(-5880+240*i) for i in range(52)]; c.drawLine(-6000, YZ, 7000, YZ, kalem(TAH, 7)); c.drawLine(-6000, YZ+238, 7000, YZ+238, kalem(TAH, 5))
    [pano_zemin(c, n, t) for n in range(5)]
    for n in (1, 2, 3, 4): pano_kus(c, n, t, 0)
    if t > Z['D07'][0]-.6: ka = kel('D07', 'kadar gücüm') if 'kadar gücüm' in SOZ['D07'] else 0; karinca(c, KZ[0]+430-95*max(0, t-ka+1.0) if t > ka-1.4 else 4000, YZ+6, t, 1.5)
def kare_e(t):
    a = T6()
    if t < a+2.3 and t < Z['D06'][0]+.4: k = s_d.kare_d5(t); cx, cy, z = k.d.cx, k.d.cy, k.d.z; B = k.arka(); don = 1
    else: k = None; don = 0
    if don:
        c, d = B, k.d; sahne(c, d, t); pano_kus(c, 0, t, 0)
        for j in range(d.n[0]):
            for i in range(d.n[1]): r = abs(d.X[j, i]+470)/2600*1.15+.12*abs(d.R[j, i, 0])+.05*abs(d.Y[j, i]-3400)/1000; u = (t-a-1.25+r)/.5; d.don[j, i] = math.pi*sm(u); 0 < u-1 < 2 and d.egx.__setitem__((j, i), .10*math.sin((u-1)*9)*math.exp(-(u-1)*2.6))
        return k
    cx, cy, z = kam(t, son_d5(), kam_e()); k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t; ka = Z['E01'][0]-1.1
    if t < ka+1.6: sahne(c, d, t); golge_e(c, t)
    if t > ka: sayfa(c, d, t)
    if t > Z['D07'][0]-.6:
        an = kel('E01', 'sonra bir'); bn = kel('E01', 'Ben onu'); mu = sm(t, ka+.3, ka+1.0)*(1-sm(t, bn-.1, bn+.6)); sol_ = 1-.84*sm(t, an+.3, kel('E01', 'anmaz')+.3)*(1-sm(t, bn-.15, bn+.4))
        if mu > 0: P = s_b.murekkep(1-mu); P.setAlpha(int(255*sol_)); c.saveLayer(None, P); kucuk_e(c, t); c.restore()
        else: kucuk_e(c, t)
    if t < ka+1.6:
        if t > ka: c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 0, 0))
        pano_kus(c, 0, t, 0); hut_e(c, t)
        if t > ka: c.restore()
    if t > ka and t < ka+1.2: al = 1-sm(t, ka+.2, ka+.8); al > 0 and (c.saveLayerAlpha(None, int(255*al)), pano_kus(c, 0, t, 0), hut_e(c, t), c.restore())
    return k
def son_d5(): return s_d.kam(T6()+2.3, (*s_d.V, 1.7), s_d.kam5())[0], s_d.kam(T6()+2.3, (*s_d.V, 1.7), s_d.kam5())[1]+950, s_d.kam(T6()+2.3, (*s_d.V, 1.7), s_d.kam5())[2]

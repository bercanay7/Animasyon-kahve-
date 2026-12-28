"""G: beyazın içinde kapı, eşikte kalanlar, sayım, bekçi, pervane, açılış. Kuşlar 10x3 karoda durur; bir karo boş."""
from ortak import *; from saat import *; import s_e, s_b, s_f1, s_f2, s_f3
from s_f3 import cevre
BX, BY_ = s_f3.BX(), s_f3.BY_
IX = round((BX-1200)/240); IY = 21; GX = (IX+5)*240.; GY = IY*240.                       # ızgaranın sol üst karosu; kapının ortası ve eşiği
KADRO = ['huthut', 'kirlangic', 'papagan', 'serce', 'turna', 'karga', 'guvercin', 'bulbul', 'saksagan', 'keklik', 'ordek', 'balikcil', 'sahin', 'serce', 'kirlangic', 'papagan', 'guvercin', 'karga', 'bulbul', 'turna', 'saksagan', 'kirlangic', 'sahin', 'keklik', 'balikcil', 'serce', 'ordek', 'guvercin', 'papagan']   # yirmi dokuz
def boyu(tr): T = TUR_[tr]; return .86 if tr in ('turna', 'balikcil') else 1.0 if tr in ('saksagan', 'papagan', 'sahin', 'karga', 'ordek') else 1.18
def yorgun(tr, n, hal, m=.42, ss=2.):                                                    # eşikteki kuş: boyası uçmuş, tüyü eksik. hal 0 bitkin, 1 gözü kapalı, 2 başı kalkık; n<0 yıpranmamış
    def f(c):
        s = boyu(tr)*ss; r = np.random.default_rng(100+n); q = dict(egim=.02, bas=.50, boyun=.20, goz=.50) if hal == 0 else dict(egim=.04, bas=.56, boyun=.22, goz=.05) if hal == 1 else dict(egim=-.30, bas=-.08, goz=1., bak=(.4, -.5))
        if n < 0: c.save()
        else: c.saveLayer(None, solukluk(m))
        c.translate(0, 105*ss-s_e.ayak(tr, s)); kus(c, tr, 0, 0, s, 1, ibik=.25 if n == 0 else 1., tah=2.6, **q)
        if n >= 0:
            L, H = TUR_[tr]['L']*s, TUR_[tr]['H']*s; sil = skia.Paint(BlendMode=skia.BlendMode.kClear, AntiAlias=True)
            for i in range(6):                                                           # dökülen tüyün yeri: kuyrukta ve kanat ucunda çentik; kenarı yanık
                x = -L*(.62+.42*r.random()) if i < 4 else -L*(.18+.22*r.random()); y = H*(-.05+.22*r.random()) if i < 4 else H*(-.02+.16*r.random()); a = r.uniform(-.5, .5)+(1.57 if i % 2 else -1.57); w = L*.055; h = H*(.40+.24*r.random()); P = [(x+math.cos(a+1.57)*w*k_+math.cos(a)*h*j_, y+math.sin(a+1.57)*w*k_+math.sin(a)*h*j_) for k_, j_ in ((-1.6, 1), (-.7, .25), (0, 0), (.8, .3), (1.5, 1))]; p = yol(P, True); yk_ = kalem((58, 44, 38), 9*ss/2); yk_.setBlendMode(skia.BlendMode.kSrcATop); c.drawPath(yol(P), yk_); c.drawPath(p, sil)
            if n == 0: bx, by = bas_yeri(tr, 0, 0, s, 1, q['egim'], q.get('boyun', 0), -1.25, -1.05); c.drawPath(yol([(bx-16*s, by-34*s), (bx+4*s, by+6*s), (bx+13*s, by-30*s)], True), sil)
        c.restore()
    k_ = ('yor2', tr, n, hal, m if n >= 0 else 0)
    if n < 0: return sprite(k_, int(300*ss), int(300*ss), f)
    if k_ not in _TEK: _TEK[k_] = tek_parca(sprite(k_, int(300*ss), int(300*ss), f))
    return _TEK[k_]
_TEK = {}
def tek_parca(im):                                                                       # gövdeden kopan parçalar atılır: dökülen tüy gitmiştir
    a = np.array(im.toarray()); n, L, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 40).astype(np.uint8), connectivity=8)
    if n > 2: b = 1+int(np.argmax(st[1:, 4])); m_ = cv2.dilate((L == b).astype(np.uint8), np.ones((3, 3), np.uint8)); a[m_ == 0] = 0
    return skia.Image.fromarray(a[..., [2, 1, 0, 3]].copy()).withDefaultMipmaps()
def karo_yeri(n): return (IX+n % 10+.5)*240, (IY+n//10+.5)*240
def yon_(n): return 1 if n % 10 < 5 else -1
def rakam(c, s, x, y, a, col=KOB, boy=74): yazi(c, s, x, y, boy, col, a)
def say_an():                                                                            # yirmi dokuz karonun sayılma anları
    a, b = kel('G03', 'Küçük'), kel('G03', 'Yirmi yedi')-.25; T = [a+(b-a)*(i/26.)**.85 for i in range(26)]; return T+[kel('G03', w)+.12 for w in ('Yirmi yedi', 'Yirmi sekiz', 'Yirmi dokuz')]
def inis(n): return kel('G02', 'Önünde')-1.1+.06*((n*11) % 29)                               # eşiğe varış
def KP(): return GX-360., GY+240*3.5                                                   # küçük kuşun karosu: ızgaranın altında, ayrı
def aksam(t): return sm(t, Z['G04'][1]+.1, Z['G05'][0]+.4)
def ISI(t): return sm(t, kel('G07', 'açıldı')-.25, kel('G07', 'açıldı')+1.4)
def T11(): return Z['H01'][0]-.15                                                        # perdenin duvarına geçiş
def kam_g(t):
    g = lambda i: Z['G0%d' % i]; ka = kel('G02', 'Kanatları'); kr = kel('G05', '"Kralımızı'); so = kel('G05', '"Siz olsanız'); return kam(t, (BX, BY_, .80), [(g(1)[0]-1.1, g(1)[1]+.2, GX, GY-560, .43), (g(2)[0]-.7, g(2)[0]+2.0, GX, GY+400, .74), (ka-.6, ka+.5, GX-640, GY+300, 1.36), (ka+.5, g(2)[1]+.5, GX+420, GY+330, 1.36), (g(2)[1]+.6, g(3)[0]+.9, GX, GY+400, .74), (g(3)[1]+.1, g(4)[1]+.2, GX, GY+80, .165), (g(4)[1]+.9, g(5)[0]+.7, GX, GY-420, .95), (kr-.45, kr+.4, GX-160, GY+560, 1.05), (so-.5, so+.6, GX, GY-150, .60), (g(5)[1]+.1, g(6)[0]+.9, GX+30, GY-610, .92), (g(6)[1]+.1, g(7)[0]+.1, GX, GY+60, .50), (g(7)[1]+.5, T11()-.03, GX, GY-600, 2.42)])
def kapi_g(c, d, t, ac, isik):
    a = Z['G01'][0]; u = sm(t, a-1.25, a+.35); v = (t-a+.15)/1.25; P = [kemer_(480, 900, 1500), kemer_(560, 915, 1600), kemer_(620, 930, 1680), duz_([(GX-760, GY), (GX-760, GY-1840), (GX+760, GY-1840), (GX+760, GY)]), duz_([(GX-760, GY), (GX+760, GY)]), duz_([(GX, GY), (GX, GY-1500)])]
    if v < 1.6:                                                                          # önce çizgisi
        for i, p in enumerate(P):
            m = skia.PathMeasure(p, False); q = skia.Path(); w = yay(u*1.35-.07*i); w > 0 and m.getSegment(0, m.getLength()*w, q, True) and c.drawPath(q, kalem(KOB, 9, 1-sm(v, .9, 1.5)))
    if v <= 0: return
    c.save(); cl = skia.Path()
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            X, Y = float(d.X[j, i]), float(d.Y[j, i])
            if abs(X-GX) < 880 and GY-2000 < Y < GY: r = v*1.5-(GY-Y)/1900-.10*abs(float(d.R[j, i, 0])); r > 0 and cl.addRect(skia.Rect.MakeXYWH(X-120, Y-120, 240, 240)); 0 < r < 1 and d.egx.__setitem__((j, i), d.egx[j, i]+.12*math.sin(r*12)*math.exp(-r*4))
    v < 2 and c.clipPath(cl); c.clipRect(skia.Rect.MakeLTRB(GX-775, GY-1900, GX+775, GY)); c.translate(GX-s_b.DX, GY-s_b.DY); s_b.kapi(c, ac, isik, 0, t); c.restore()
def duz_(P): p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in P], False); return p
def kemer_(w, h1, h2): return s_b.kemer(w, h1, h2, GX, GY)
def vurus(t): return sum(math.exp(-max(0, t-q)*9)*(t > q) for q in (kel('G05', '"Siz kimsiniz')-.35, kel('G05', 'Haydi')-.1))
BK = [(-96, 0), (-104, -180), (-112, -380), (-118, -540), (-92, -606), (-46, -632), (-40, -660), (-50, -740), (-92, -772), (-72, -806), (-30, -816), (-22, -836), (0, -846), (22, -836), (30, -816), (76, -804), (92, -770), (50, -740), (40, -660), (46, -632), (92, -606), (118, -540), (112, -380), (104, -180), (96, 0)]
def bekci_ici(c, t, q):                                                                  # aralıkta duran bekçi: kaftan, sarık, asa; kuşlara yukarıdan bakar
    if q < 40: return
    X = GX-16; g5 = Z['G05']; s1, kr, so, hy = (kel('G05', w) for w in ('"Siz kimsiniz', '"Kralımızı', '"Siz olsanız', 'Haydi')); kon = s1 < t < s1+1.0 or so < t < g5[1]; sal = 3*math.sin(t*1.1); eg = 5*sm(t, s1-.3, s1+.1)*(1-sm(t, kr, kr+.4))+5*math.sin((t-hy)*7)*sm(t, hy-.1, hy+.1)*(1-sm(t, hy+1.1, hy+1.5)); goz = s_e.goz1(t, .7)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(GX-q, GY-1500, GX+q, GY)); c.translate(X, GY); c.save(); c.skew(-sal/776, 0)
    kf = yol([(-96, 4), (-104, -180), (-112, -380), (-118, -540), (-92, -606), (-40, -632), (40, -632), (92, -606), (118, -540), (112, -380), (104, -180), (96, 4)], True); c.drawPath(kf, dolgu(MER)); c.save(); c.clipPath(kf, True)
    [c.drawCircle(x+(26 if (y//70) % 2 else 0)+u*11, y-v*17, 8.5, dolgu(AK)) for y in range(-560, 0, 70) for x in range(-104, 120, 72) for u, v in ((-1, 0), (1, 0), (0, 1))]; c.drawRect(skia.Rect.MakeLTRB(-26, -640, 26, 10), dolgu(LAC)); [c.drawCircle(0, y, 7, dolgu(s_b.ALTIN)) for y in range(-590, 0, 44)]; c.drawRect(skia.Rect.MakeLTRB(-130, -372, 130, -326), dolgu(TUR)); c.drawRect(skia.Rect.MakeLTRB(-130, -372, 130, -326), kalem(TAH, 5)); c.restore(); c.drawLine(-26, -636, -26, 0, kalem(TAH, 4)); c.drawLine(26, -636, 26, 0, kalem(TAH, 4)); c.drawPath(kf, kalem(TAH, 7))
    c.save(); c.translate(0, -640); c.rotate(eg); yz = yol([(-46, -96), (-49, -58), (-38, -20), (0, 6), (38, -20), (49, -58), (46, -96)], True); c.drawPath(yz, dolgu(s_b.TEN)); c.drawPath(yz, kalem(TAH, 5)); a_ = (7*abs(math.sin(t*13)) if kon else 0)
    sk = yol([(-50, -66), (-44, -34), (-20, -40), (0, -46), (20, -40), (44, -34), (50, -66), (48, -14), (26, 30+a_), (0, 48+a_), (-26, 30+a_), (-48, -14)], True); c.drawPath(sk, dolgu((58, 48, 60))); c.drawPath(sk, kalem(TAH, 4)); c.drawOval(skia.Rect.MakeLTRB(-13, -27-a_*.4, 13, -19+a_), dolgu((176, 74, 60)))
    for z in (-1, 1): e = skia.Rect.MakeLTRB(z*21-12, -78-6*goz, z*21+12, -78+6*goz); goz > .12 and (c.drawOval(e, dolgu(AK)), c.drawCircle(z*21+1, -75, 5.2*min(1, goz), dolgu(TAH))); c.drawOval(e, kalem(TAH, 3.4)); c.drawPath(yol([(z*8, -92), (z*22, -99), (z*37, -92)]), kalem(TAH, 6))
    c.drawPath(yol([(-2, -80), (-7, -58), (4, -55)]), kalem(TAH, 3.6)); tk = yol([(-30, -150), (-22, -196), (0, -206), (22, -196), (30, -150)], True); c.drawPath(tk, dolgu(MER)); c.drawPath(tk, kalem(TAH, 5)); sr = yol([(-70, -102), (-92, -132), (-72, -166), (-20, -176), (30, -176), (76, -164), (92, -130), (68, -102), (0, -94)], True); c.drawPath(sr, dolgu(AK)); c.save(); c.clipPath(sr, True); [c.drawPath(yol([(-100+i*44, -88), (-70+i*44, -132), (-12+i*44, -180)]), kalem(SOL, 7)) for i in range(5)]; c.restore(); c.drawPath(sr, kalem(TAH, 6)); c.restore(); c.restore()
    dy = -26*vurus(t); c.drawLine(118, dy, 124, -800+dy, kalem(TAH, 20)); c.drawLine(118, dy, 124, -800+dy, kalem((190, 130, 80), 11)); c.drawCircle(124, -812+dy, 24, dolgu(s_b.ALTIN)); c.drawCircle(124, -812+dy, 24, kalem(TAH, 5)); kl = yol([(84, -588), (128, -500), (140, -420+dy), (100, -404+dy), (72, -470)], True); c.drawPath(kl, dolgu(MER)); c.drawPath(kl, kalem(TAH, 6)); c.drawOval(skia.Rect.MakeLTRB(98, -440+dy, 146, -400+dy), dolgu(s_b.TEN)); c.drawOval(skia.Rect.MakeLTRB(98, -440+dy, 146, -400+dy), kalem(TAH, 5)); c.restore()
def bekci(c, t):                                                                         # yere düşen uzun gölgesi
    g = Z['G05']; a = sm(t, g[0]-.1, g[0]+1.1)*(1-sm(t, g[1]-.2, g[1]+.6)); 
    if a <= 0: return
    p = skia.Paint(Color=renk((10, 16, 60), .42*a), AntiAlias=True); c.drawPath(yol([(GX-16+x*(1.0+.0006*-y), GY-y*1.22*a) for x, y in BK], True), p); q = kalem((10, 16, 60), 18, .42*a); c.drawLine(GX+104, GY+2, GX+170, GY+(1010-34*vurus(t))*a, q); c.drawCircle(GX+172, GY+(1034-34*vurus(t))*a, 27, p)
def pervane(c, x, y, s, t, a=1.):                                                        # pervane böceği: dört kanat, telli duyarga
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(26*math.sin(t*2.3)); c.scale(s, s); w = .28+.72*abs(math.sin(t*17)); 
    for z in (-1, 1):
        c.save(); c.scale(z*w, 1)
        for P, col, ic in (([(4, -6), (40, -64), (86, -74), (92, -34), (52, -2), (6, 4)], (222, 178, 120), (150, 86, 56)), ([(4, 2), (48, 4), (66, 34), (40, 62), (14, 34)], (238, 208, 160), (206, 120, 70))): p = yol(P, True); c.drawPath(p, dolgu(col, a)); c.save(); c.clipPath(p, True); c.drawPath(yol([(P[2][0]-26, P[2][1]-10), (P[2][0]-14, P[2][1]+30), (P[2][0]-34, P[2][1]+70)]), kalem(ic, 9, a)); c.restore(); c.drawPath(p, kalem(TAH, 4, a))
        c.drawCircle(60, -44, 9, dolgu(KOB, a)); c.drawCircle(60, -44, 9, kalem(TAH, 2.6, a)); c.restore()
    c.drawOval(skia.Rect.MakeLTRB(-8, -26, 8, 40), dolgu((120, 72, 52), a)); c.drawOval(skia.Rect.MakeLTRB(-8, -26, 8, 40), kalem(TAH, 3.4, a)); [c.drawPath(yol([(z*3, -24), (z*14, -46), (z*30, -56)]), kalem(TAH, 3, a)) for z in (-1, 1)]; c.restore()
def isik_kutle(c, x, y, r, a, col=(255, 236, 190)): a > 0 and c.drawCircle(x, y, r, skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [renk(col, a), renk(col, a*.45), renk(col, 0)], [0, .35, 1]), AntiAlias=True))
def kare_g(t):
    cx, cy, z = kam_g(t); k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t+.8; g = lambda i: Z['G0%d' % i]; ak = aksam(t); isi = ISI(t); d.derz = 1.6 if z > .3 else 1.6*z/.3
    g5 = g(5); bk_ = sm(t, g5[0]-.5, g5[0]+.9)*(1-sm(t, g5[1]-.2, g5[1]+.8)); ac = .045*sm(t, g5[0]-.4, g5[0]+.5)+.60*bk_+(1.-.045)*sm(t, kel('G07', 'açıldı')-.3, kel('G07', 'açıldı')+1.6); T_ = say_an(); nn = {}
    for n in range(29): nn[(IY+n//10, IX+n % 10)] = n
    kx, ky = KP(); kj, ki = math.floor(ky/240), math.floor(kx/240); isik_ = lambda X, Y: max(0, 1-math.hypot((X-GX)*.8, max(0, Y-GY+200))/2100)
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            J, I = j+d.j0, i+d.i0; X, Y = float(d.X[j, i]), float(d.Y[j, i]); q = max(0, min(1, ak*1.6-.6*min(1, abs(Y-GY)/2500)-.12*abs(float(d.R[j, i, 0])))); n = nn.get((J, I)); kk = (J, I) == (kj, ki); taban = kar(GEC, LAC, .5) if (I+J) % 2 else GEC
            if q > 0: karo(c, d, j, i, taban if n is None and not kk else kar(AK, SOL, .28), q)
            if isi > 0: f = isik_(X, Y); w = sm(isi*2.3-(1-f)*1.25-.12*abs(float(d.R[j, i, 1])), 0, .22); karo(c, d, j, i, kar((255, 236, 184), (240, 206, 140), (1-f) if (I+J) % 2 else (1-f)*.6), w)
            if n is not None:
                u = t-T_[n]
                if u > 0: d.egx[j, i] += .13*math.sin(u*10)*math.exp(-u*3.4); karo(c, d, j, i, (255, 226, 140), .75*sm(u, 0, .08)*math.exp(-u*2.2)); rakam(c, str(n+1), X-84*yon_(n), Y-66, sm(u, 0, .12)*(1-sm(t, g(4)[1]+.3, g(4)[1]+1.2)))
    if ac > .02 and isi < 1:                                                             # aralıktan yere düşen ışık
        w = 26+480*(1-math.cos(min(ac, .5)*1.42))*.92; a = sm(ac, 0, .04)*(1-isi)*ak; c.drawPath(duz_([(GX-w, GY), (GX-w*1.5-200, GY+1500), (GX+w*1.5+200, GY+1500), (GX+w, GY)]), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(GX, GY), skia.Point(GX, GY+1500)], [renk((255, 224, 150), .85*a), renk((255, 224, 150), 0)]), AntiAlias=True))
    kapi_g(c, d, t, ac, .25*(t > g5[0]-.5)*0+1.)
    if ak > 0: c.drawRect(skia.Rect.MakeLTRB(GX-775, GY-1850, GX+775, GY), dolgu(GEC, .34*ak*(1-isi)))
    if ac > .1: c.save(); c.clipPath(kemer_(480, 900, 1500), True); u = sm(ac, .1, .8); q = 480*(1-math.cos(ac*1.42)); s_h.perde_kapi(c, t, GX, GY-750, q, bk_ > 0); c.restore(); bk_ > 0 and bekci_ici(c, t, q)
    gl = ak*sm(ac, .004, .04)*(1-sm(ac, .05, .30 if t > g(6)[0] else .16))                  # aralıktaki ışık: kapı açıldıkça içerininkine karışır
    if gl > 0: s = 480*(1-math.cos(ac*1.42)); isik_kutle(c, GX, GY-560, 620, .55*gl); c.drawPath(yol([(GX-max(6, s*6), GY), (GX-3, GY-1470), (GX+3, GY-1470), (GX+max(6, s*6), GY)], True), dolgu((255, 242, 206), gl)); isik_kutle(c, GX, GY-560, 230, .9*gl*(.92+.08*math.sin(t*7)))
    p6 = g(6); pa = sm(t, p6[0]-.3, p6[0]+.4)*(1-sm(t, kel('G07', 'açıldı')+.2, kel('G07', 'açıldı')+.8))
    if pa > 0: th = (t-p6[0])*3.3; R = 300-120*sm(t, p6[0], p6[1]); pervane(c, GX+R*math.cos(th)*1.25, GY-560+R*.72*math.sin(th*1.0)+30*math.sin(t*5), 1.15, t, pa)
    # kuşlar
    if z > .1:
        for n in range(29):
            tr = KADRO[n]; X, Y = karo_yeri(n); u = (t-inis(n)); yn = yon_(n)
            if u < 0: continue
            if u < 1.0:                                                                  # yorgun iniş
                w = yay(u); bas(c, ucan2(tr, t*2.+n*.3, 'sol', solukluk(.42)), X-yn*620*(1-w), Y-300*(1-w)+14, boyu(tr)*.94, yn, 1, .12); continue
            v = u-1.0; nef = 1+.022*math.sin(t*2.1+n*1.7); don_ = sm(t, g5[0]+.3+.02*n, g5[0]+.9+.02*n) if True else 0; kalk = sm(t, T_[n]-.05, T_[n]+.1)*(1-sm(t, T_[n]+1.3, T_[n]+1.8)) if n < 26 else sm(t, T_[n]-.05, T_[n]+.1)*(1-sm(t, T_[n]+2.2, T_[n]+2.7)); kr = kel('G05', '"Kralımızı'); so = kel('G05', '"Siz olsanız'); kalk = max(kalk, sm(t, kr-.4+.01*n, kr-.1+.01*n)*(1-sm(t, so+.6+.02*n, so+1.+.02*n)), sm(t, kel('G06', 'Dönmediler')-.1+.012*n, kel('G06', 'Dönmediler')+.25+.012*n)); gk = s_e.goz1(t*.8, n*.37) < .5; h = 2 if kalk > .5 else 1 if gk else 0; im = yorgun(tr, n, h); cok = .16*math.exp(-v*3)*math.cos(v*9); c.save(); c.translate(X, Y+105); c.scale(yn/2, nef*(1-cok)/2); c.drawOval(skia.Rect.MakeLTRB(-120, -12, 120, 14), dolgu(SOL if ak < .5 else (120, 140, 180), .5)); c.drawImage(im, -im.width()/2, -im.height()/2-210, SO); c.restore()
            if isi > 0: isik_kutle(c, X+yn*24, Y+6, 130, .75*isi*(1-sm(t, kel('G07', 'açıldı')+2., kel('G07', 'açıldı')+3.)), (255, 206, 110))
        kucuk_g(c, t, kx, ky, isi)
    bekci(c, t) if t < g5[1]+1 else None
    v = t-kel('G05', 'Haydi')+.1; 0 < v < 3 and dalga_kit(d, GX+200, GY+700, v, 1300, .10)
    return k
def kucuk_g(c, t, x, y, isi):
    u = t-inis(4)-.6; s = 1.42
    if u < 0: return
    if u < 1: w = yay(u); pz, yk = ucus(t*3.6); kus(c, 'kuyruksallayan', x-700*(1-w), y-260*(1-w)+yk, s, 1, egim=-.1, bacak=False, t=t, **pz); return
    T_ = say_an(); g3 = Z['G03']; say = sm(t, g3[0]-.3, g3[0])*(1-sm(t, g3[1]+.4, g3[1]+.9)); n = sum(sm(1-abs(t-q-.05)/.16, 0, 1) for q in T_[23:]); m = sum(t > q for q in T_)-1; tx, ty = karo_yeri(max(0, m)); bk = (max(-1, min(1, (tx-x)/700)), max(-1, min(1, (ty-y)/500))) if say > .5 else (.3, -.5); yn = 1 if say < .5 or tx >= x-60 else -1; kn = kel('G05', '"Kralımızı') < t < kel('G05', '"Siz olsanız')-.1 or kel('G06', '"Pervane') < t < kel('G06', 'dediler'); dk = sm(t, Z['G05'][0], Z['G05'][0]+.4)
    kus(c, 'kuyruksallayan', x, y+105-s_e.ayak('kuyruksallayan', s), s, yn, egim=-.34, bas=-.22-.12*n-.10*dk+(.10*abs(math.sin(t*11)) if kn else 0), bak=bk, gaga=.7*abs(math.sin(t*12)) if kn else .5*n, kuy=s_e.salla(t)*(.5+.5*say), goz=s_e.goz1(t, .3), t=t); isik_kutle(c, x+20, y+10, 130, .75*isi*(1-sm(t, kel('G07', 'açıldı')+2., kel('G07', 'açıldı')+3.)), (255, 206, 110))
import s_h

"""F07-F10: beş pano (yitenler), Birlik (tek çizgi), Hayret (gece gündüz), Yokluk (beyaz)."""
from ortak import *; from saat import *; from s_a import TURL, dag
import cv2, s_e, s_f0, s_f1, s_d, s_c
PY = 3840.; EN = 720.; BOY = 1200.                                                       # panoların üstü, eni, boyu
def PX0(): return s_f2.CX4()-120-1680-240
def PNX(n): return PX0()+(n+.5)*EN
AKB = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([0, 0, 0, 0, .955, 0, 0, 0, 0, .957, 0, 0, 0, 0, .935, 0, 0, 0, 1, 0]))
def beyaz(c, x, y, s, yn=1, a=0., im=None, kenar=(120, 140, 170)):                        # yitenin yeri: boyasız kuş
    c.save(); c.translate(x, y); c.rotate(math.degrees(a)); c.scale(s*yn, s); w, h = im.width(), im.height(); p = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([0, 0, 0, 0, kenar[0]/255, 0, 0, 0, 0, kenar[1]/255, 0, 0, 0, 0, kenar[2]/255, 0, 0, 0, 1, 0]))
    for q in range(8): c.drawImage(im, -w/2+5*math.cos(q*.785), -h/2+5*math.sin(q*.785), SO, p)
    c.drawImage(im, -w/2, -h/2, SO, AKB); c.restore()
def dur(tr, **p): return sprite(('dur', tr, str(p)), 520, 420, lambda c: kus(c, tr, 0, 0, 1.6, 1, **p))
def sivri(c, x, y):                                                                       # susuz sıradağ: köşeli, yarıklı, tepesi iğne gibi
    k = lambda P: (lambda q: (q.addPoly([skia.Point(x+a, y+b) for a, b in P], True), q)[1])(skia.Path())
    for P, col in (([(-400, 40), (-400, -380), (-330, -520), (-262, -430), (-190, -500), (-60, -260), (60, -300), (180, -560), (250, -470), (330, -640), (400, -520), (400, 40)], (206, 156, 108)), ([(-400, 40), (-400, -150), (-300, -290), (-236, -240), (-120, -520), (-84, -480), (0, -760), (46, -640), (84, -660), (170, -380), (214, -420), (320, -170), (400, -250), (400, 40)], (170, 112, 74))): c.drawPath(k(P), dolgu(col)); c.drawPath(k(P), kalem(TAH, 6))
    for P in ([(0, -760), (46, -640), (84, -660), (170, -380), (214, -420), (320, -170), (400, -250), (400, 40), (120, 40), (150, -120), (60, -260), (90, -420), (24, -560)], [(-120, -520), (-84, -480), (-60, -400), (-96, -250), (-50, -120), (-80, 40), (-170, 40), (-150, -160), (-190, -270)]): c.drawPath(k(P), dolgu((132, 82, 58)))
    for P in ([(-300, -290), (-280, -180), (-320, -60)], [(-20, -560), (-34, -420), (10, -300), (-20, -150)], [(214, -420), (226, -260), (270, -140)]): q = skia.Path(); q.moveTo(x+P[0][0], y+P[0][1]); [q.lineTo(x+a, y+b) for a, b in P[1:]]; c.drawPath(q, kalem(TAH, 5))
def pano(c, n, t):
    x0 = PX0()+n*EN; y0 = PY; r = skia.Rect.MakeLTRB(x0, y0, x0+EN, y0+BOY); c.save(); c.clipRect(r, True); xm = x0+EN/2
    if n == 0:                                                                           # deniz
        c.drawRect(r, dolgu(LAC)); X = np.linspace(x0-30, x0+EN+30, 40)
        for q in range(11):
            y = y0+260+q*88; m = y+16*np.sin(X/62.+q+t*1.5); p = yol(list(zip(X[::2], m[::2]))+[(x0+EN+30, y0+BOY+40), (x0-30, y0+BOY+40)], True); c.drawPath(p, dolgu((TUR, KOB, LAC)[q % 3])); c.drawPath(yol(list(zip(X[::2], m[::2]))), kalem(AK, 10))
            if q == 4: beyaz(c, xm-10+16*math.sin(t*.8), y0+640+12*math.sin(t*1.1), 1.35, 1, .42+.05*math.sin(t*.9), ucan('karga', .30))
        for i in range(7): c.drawCircle(xm+90+24*math.sin(t+i), y0+560-60*i+(t*30 % 60)*-1+60, 9+i % 3*4, kalem(AK, 4))
    if n == 1:                                                                           # dağ başı
        c.drawRect(r, dolgu((236, 200, 140))); c.drawCircle(xm+190, y0+190, 84, dolgu(MER)); c.drawCircle(xm+190, y0+190, 84, kalem(TAH, 5)); sivri(c, xm, y0+BOY); beyaz(c, xm+6, y0+BOY-815, 1.05, 1, 0, dur('keklik', egim=-.02, bas=.75, boyun=.5, goz=.1))
    if n == 2:                                                                           # güneş
        c.drawRect(r, dolgu((246, 190, 92))); gx, gy = xm+30, y0+330
        for i in range(18): a = i*math.pi/9+t*.06; L = 330 if i % 2 else 250; c.save(); c.translate(gx, gy); c.rotate(math.degrees(a)); p = yol([(0, -150), (-30, -190), (12, -240), (-6, -L), (34, -230), (30, -170)], True); c.drawPath(p, dolgu((222, 84, 40) if i % 2 else MER)); c.drawPath(p, kalem(TAH, 4)); c.restore()
        c.drawCircle(gx, gy, 168, dolgu((252, 222, 130))); c.drawCircle(gx, gy, 168, kalem(TAH, 6)); c.drawCircle(gx, gy, 136, kalem(MER, 7)); beyaz(c, xm-20, y0+830+14*math.sin(t*.9), 1.60, 1, .22, ucan('turna', .12)); [telek_(c, xm-150+i*110, y0+930+((t*70+i*97) % 260), .6*math.sin(t+i), 1.1) for i in range(3)]
    if n == 3:                                                                           # hasta, geride
        c.drawRect(r, dolgu((112, 138, 178))); [c.drawPath(yol([(x0-20, y0+200+i*300), (x0+240, y0+170+i*300), (x0+520, y0+215+i*300), (x0+760, y0+185+i*300)]), kalem((136, 160, 196), 60)) for i in range(4)]
        for i in range(7): bas(c, golge(TURL[(i*3) % len(TURL)], t*2+i*.2), xm-120+i*72+18*math.sin(t+i), y0+320-i*30+(i % 2)*46, .30, 1, .75, -.1)
        P = bez((x0-30, y0+860), (x0+240, y0+800), (x0+420, y0+850), (x0+640, y0+770), 40); dal(c, P, 22, (120, 84, 62), 1., [(.35, 1, 90, 24, (160, 120, 60), None), (.8, -1, 80, 22, (160, 120, 60), None)], t); beyaz(c, xm-40, y0+752, 1.1, 1, 0, dur('guvercin', egim=.10, bas=.55, boyun=.45, goz=.2))
    if n == 4:                                                                           # güzel bir yer
        c.drawRect(r, dolgu((250, 240, 208))); 
        for i, (dx, h, col, tp_) in enumerate(((-290, 560, KOB, 0), (-220, 330, MER, 1), (-130, 700, MER, 2), (120, 760, KOB, 1), (210, 430, MER, 0), (290, 610, (232, 160, 60), 2), (30, 240, KOB, 2), (-40, 880, MER, 1))): X = xm+dx; Y = y0+BOY-90; T2 = (X+20*math.sin(t*.9+i), Y-h); sap(c, bez((X, Y), (X-16, Y-h*.4), (X+16, Y-h*.7), T2, 20), 12, ZUM); [yaprak(c, X, Y-h*q, -1.57+zz*.8, 100, 26, (ZUM, TUR)[i % 2], None, -.3*zz) for q, zz in ((.25, 1), (.45, -1), (.65, 1))]; [lale, karanfil][tp_](c, *T2, -1.57+.05*math.sin(t+i), 128, col) if tp_ < 2 else gul(c, *T2, 88, col)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0+BOY-96, x0+EN, y0+BOY), dolgu(ZUM)); c.drawLine(x0, y0+BOY-96, x0+EN, y0+BOY-96, kalem(TAH, 6)); [yildiz(c, x0+50+i*78, y0+BOY-44, 17, AK) for i in range(9)]
        kus(c, 'bulbul', xm+10, y0+BOY-96-s_e.ayak('bulbul', 2.7), 2.7, -1, egim=-.20, goz=.06, bas=-.05, gaga=.10, t=0); sm_ = sm(t, kel('F07', 'oturmuş'), Z['F07'][1]+.6)
        for i in range(9):                                                               # sarmaşık ayaklarından yürür
            g = yay(sm_*1.6-.09*i); g > 0 and yaprak(c, xm-150+i*40, y0+BOY-92, -1.57+.35*((i % 3)-1), 90+50*(i % 2), 26, (ZUM, TUR)[i % 2], None, .4*(1 if i % 2 else -1), 2.4, g)
    c.restore(); c.drawRect(skia.Rect.MakeLTRB(x0+14, y0+14, x0+EN-14, y0+BOY-14), kalem(TAH, 30)); c.drawRect(skia.Rect.MakeLTRB(x0+14, y0+14, x0+EN-14, y0+BOY-14), kalem(AK if n < 4 else (222, 170, 78), 22))
def telek_(c, x, y, a, s): c.save(); c.translate(x, y); c.rotate(math.degrees(a)); c.scale(s, s); p = yol([(-34, 0), (-8, -13), (30, -6), (38, 0), (28, 9), (-8, 10)], True); c.drawPath(p, dolgu(AK)); c.drawPath(p, kalem((120, 140, 170), 4)); c.restore()
SIRA = ['Kimi denizde', 'Kimi dağ', 'Kiminin', 'Kimi hastalanmış', 'Kimi de güzel']
def panolar(c, d, t):                                                                    # pano karo karo belirir (her söz bir pano)
    for n in range(5):
        a = kel('F07', SIRA[n])-.55
        if t < a: continue
        x0 = PX0()+n*EN; ic = [(j, i) for j in range(d.n[0]) for i in range(d.n[1]) if x0 < d.X[j, i] < x0+EN and PY < d.Y[j, i] < PY+BOY]; cl = skia.Path(); tam = t > a+1.2
        for j, i in ic:
            if tam or t > a+.045*((i*7+j*5) % 11): cl.addRect(skia.Rect.MakeXYWH((i+d.i0)*240, (j+d.j0)*240, 240, 240)); u = t-a-.045*((i*7+j*5) % 11); u < 1.5 and d.egx.__setitem__((j, i), .10*math.sin(u*11)*math.exp(-u*3))
        c.save(); c.clipPath(cl); pano(c, n, t); c.restore()
def kam_f7(t):
    f = Z['F07']; K = [(kel('F07', SIRA[n])-.75, kel('F07', SIRA[n])+.45, PNX(n)+(0 if n < 4 else -60), PY+600+(0 if n < 4 else 160), .82 if n < 4 else 1.18) for n in range(1, 5)]; return kam(t, (PNX(0), PY+600, .82), K+[(f[1]+.3, Z['F08'][0]+.1, BX(), BY_-70, .53), (kel('F08', 'küçük')+.2, kel('F08', 'küçük')+1.6, BX(), BY_, .62)])
def BX(): return PNX(4)-120+2160
BY_ = PY+720.
def kare_f7(t):
    cx, cy, z = kam_f7(t); k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t+.8; panolar(c, d, t); t > Z['F07'][1]+.1 and birlik(c, d, t, cx, cy, z); return k
# ------------------------------------------------------------------ Birlik: tek çizgi
_K = {}
def cevre(tr, k, n=16, N=72):                                                            # kuşun dış çizgisi, gagadan başlayıp dönen N nokta (sprite ekseninde)
    if (tr, k, n, N) not in _K:
        im = ucan(tr, (k+.5)/n) if n == 16 else sprite(('ucn', tr, k, n), 520, 420, lambda c: (lambda p: kus(c, tr, 0, 10+p[1], 1., egim=-.12, bacak=False, tah=2.8, **p[0]))(ucus((k+.5)/n))); a = np.zeros((420, 520, 4), np.uint8); im.readPixels(skia.ImageInfo.Make(520, 420, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, 520*4, 0, 0); m = cv2.morphologyEx((a[..., 3] > 128).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9) if n == 16 else (17, 17), np.uint8)); C = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0].astype(float); C = np.roll(C, -int(np.argmax(C[:, 0])), 0); s = np.r_[0, np.cumsum(np.hypot(*np.diff(np.r_[C, C[:1]], axis=0).T))]; q = np.linspace(0, s[-1], N+1); D = np.r_[C, C[:1]]; _K[(tr, k, n, N)] = np.stack([np.interp(q, s, D[:, 0]), np.interp(q, s, D[:, 1])], 1)-[260, 210]
    return _K[(tr, k, n, N)]
def cevre_ak(tr, f, N, n=48): k = int(math.floor(f*n)); u = f*n-k; return cevre(tr, k % n, n, N)*(1-u)+cevre(tr, (k+1) % n, n, N)*u     # büyük çizgi kuş: kanat her karede yürür
NB = 36; _b = np.random.default_rng(17)
def yerler():
    P = []
    for i in range(NB): r_, s_ = i//9, i % 9; x = (s_-4)*300+(70 if r_ % 2 else -70)+_b0[i, 0]*60; P.append((x, (r_-1.5)*300-60+_b0[i, 1]*60))
    return P
_b0 = _b.uniform(-1, 1, (NB, 2)); YB = yerler(); SB = [(r*9+(s if r % 2 == 0 else 8-s)) for r in range(4) for s in range(9)]   # yılankavi sıra
def cizgi_nokta(t, tk):                                                                  # bütün kuşlar tek kalemde: (nokta dizisi, bağ mı)
    P, G = [], []
    for m, i in enumerate(SB):
        tr = TURL[(i*7+2) % len(TURL)]; f = t*2.3+i*.17; C = cevre(tr, int(f*16) % 16)*.74; x, y = YB[i]; x += 24*math.sin(t*.8+i); y += 22*math.sin(t*1.3+i*1.7); P.append(C+[BX()+x, BY_+y]); G.append(np.zeros(len(C)))
        if m < NB-1: P.append(None); G.append(None)
    for q in range(1, len(P), 2): a, b = P[q-1][-1], P[q+1][0]; dx = b[0]-a[0]; P[q] = bez(a, (a[0]+90, a[1]+70), (b[0]+90, b[1]-70), b, 20); G[q] = np.ones(20)
    return np.concatenate(P), np.concatenate(G)
def birlik(c, d, t, cx, cy, z):
    f8 = Z['F08']; a = f8[0]-1.9; am = kel('F08', 'ama'); bi = kel('F08', 'bir çıkıyordu'); sn = f8[1]; f9 = Z['F09'][0]; P, G = cizgi_nokta(t, 0); dol = 1-sm(t, am-.3, am+.6); bg = sm(t, am-.1, bi+.05); u = sm(t, bi-.35, bi+1.0); kc = sm(t, f9-2.0, f9-.6)
    for i in range(NB):                                                                  # renkli kuşlar; sonra boyaları çekilir
        g = sm(t, a+.035*i, a+.6+.035*i)
        if g > 0 and dol > 0: x, y = YB[i]; tr = TURL[(i*7+2) % len(TURL)]; bas(c, ucan(tr, math.floor((t*2.3+i*.17)*16)/16.), BX()+x+24*math.sin(t*.8+i)-900*(1-yay((t-a-.035*i)/1.2)), BY_+y+22*math.sin(t*1.3+i*1.7), .74, 1, g*dol)
    x, y = kuc8(t)
    if t > am-.4 and kc < 1:
        n = len(P); Bk = cevre_ak('guvercin', t*1.5, n-1)*(4.3-2.6*0)+[BX()+60, BY_-90+20*math.sin(t*1.2)]
        if kc > 0: H = cevre_ak('kuyruksallayan', t*4.1, n-1)*2.0+[x, y]; Bk = Bk*(1-kc)+H*kc
        w = np.clip(u*1.6-np.linspace(0, .6, n), 0, 1); w = (w*w*(3-2*w))[:, None]; Q = P*(1-w)+Bk*w; al = sm(t, am-.4, am+.2)*(1-sm(kc, .8, 1.)); kl = 9+7*u-6*kc; i = 0
        if bg >= 1 or u > 0: serit2(c, Q, kl, al)
        else:
            m = np.flatnonzero(np.diff(np.r_[2, G, 2])); 
            for q in range(len(m)-1):
                s_, e_ = m[q], m[q+1]; S = Q[s_:e_]
                if G[s_] == 1: v = max(0., min(1., bg*1.9-.9*q/len(m))); S = S[:max(2, int(len(S)*v))] if v > 0 else S[:0]
                len(S) > 1 and serit2(c, S, kl, al)
    s = 2.0; pz, yk = ucus(t*4.1); sy = [kel('F08', 'küçük'), kel('F08', 'ne zaman')]; n = sum(sm(1-abs(t-sy[0]-.35*i-.3)/.2, 0, 1) for i in range(5)); g = sm(t, a+.5, a+1.3); kus(c, 'kuyruksallayan', x-1200*(1-yay((t-a-.3)/1.4)), y+yk*s*.6, s, 1, egim=-.18, bacak=False, bas=-.35-.16*n+.4*sm(t, bi+.2, bi+.6)*math.sin(t*5)*(1-sm(t, bi+1.4, bi+1.8)), bak=(.7, -.6), gaga=.6*n, goz=s_e.goz1(t, .3), t=t, **pz)
    s_f1.yazi_vadi(c, 'BİRLİK', t, kel('F08', 'Birlik'), kel('F08', 'küçük')+.5, BX(), BY_-800, KOB, 270)
def serit2(c, Q, w, a): p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in Q], False); c.drawPath(p, kalem(LAC, w, a))
def kuc8(t): w = sm(t, Z['F09'][0]-2.2, Z['F09'][0]-.5); return BX()-1000+1000*w, BY_+640-640*w
def kare_f8(t):
    w = sm(t, Z['F09'][0]-2.0, Z['F09'][0]-.2); cx, cy, z = kam_f7(t); z = z+(.86-z)*w; cx = cx+20*math.sin((t-Z['F08'][0])*.4)*sm(t, Z['F08'][0], Z['F08'][0]+2)*(1-w); a = Z['F09'][0]-1.4; k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t+.8; t < Z['F08'][0]+1 and panolar(c, d, t)
    if t < Z['F09'][0]-.5: birlik(c, d, t, cx, cy, z)
    if t > a: hayret(k, t)
    return k
# ------------------------------------------------------------------ Hayret
def hal(I, J, t):                                                                        # karonun yüzü: 0 gündüz, 1 gece; dalga dalga döner (kesirli: dönüyor)
    a = Z['F09'][0]-1.2; r = math.hypot(I*240+120-BX(), J*240+120-BY_)/1500; o = (I+J) % 2; ko = kel('F09', 'Bir ses'); T = [a+r*.9+.5*o, a+1.7+r*.8+.3*(1-o), a+3.3+(I-J) % 5*.14+r*.3, kel('F09', '"Sen')+r*.7, kel('F09', '"Bilm')+.35+r*.5]; v = float(o == 0 and 0)
    n = 0; f = 0.
    for q in T:
        if t > q: n += 1; f = min(1., (t-q)/.5)
    return n, f, o
def ciz_gun(c, t, x, y, s, gece, cik):
    pz, yk = ucus(t*4.1); so = kel('F09', '"Sen'); ce = kel('F09', '"Bilm'); bk = sm(t, so-.4, so); kn = ce < t < kel('F09', 'dedi'); q = dict(egim=-.22, bacak=False, bas=-.30*bk+.12*math.sin(t*3), bak=(.6, -.6*bk), gaga=.7*abs(math.sin(t*12)) if kn else 0, t=t, **pz)
    if gece:
        c.save(); c.translate(0, 2*y); c.scale(1, -1); c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([-.62, -.62, -.62, 0, 1.12, -.55, -.55, -.55, 0, 1.12, -.36, -.36, -.36, 0, 1.06, 0, 0, 0, 1, 0]))); kus(c, 'kuyruksallayan', x, y+yk*s, s, 1, **q); c.restore(); c.restore()
    else: kus(c, 'kuyruksallayan', x, y+yk*s, s, 1, **q)
def kon9(t): a = Z['F09'][0]; w = sm(t, a-1.6, a+1.0); so = kel('F09', '"Sen'); v = 1-sm(t, so-.8, so-.1); return BX()+430*math.sin((t-a)*1.15)*w*v, BY_+190*math.sin((t-a)*1.9)*w*v, 2.0+3.6*sm(t, a-1.3, a+.8)
def hayret(k, t):
    d = k.d; a = Z['F09'][0]; f10 = Z['F10']; gd, gc_ = (tuval() for _ in range(2)); G1, G2 = gd.getCanvas(), gc_.getCanvas(); x, y, s = kon9(t); cx, cy, z = d.cx, d.cy, d.z; L, H_ = 1000/z+260, 560/z+260
    for g, gece in ((G1, 0), (G2, 1)):
        g.clear(0); d.ekle(g); r = skia.Rect.MakeLTRB(cx-L, cy-H_, cx+L, cy+H_); g.drawRect(r, dolgu(GEC if gece else (250, 226, 150)))
        if gece: [yildiz(g, cx-L+(i*397) % (2*L), cy-H_+(i*211) % (2*H_), 12+i % 4*5, AK, .6+.4*math.sin(t*2+i)) for i in range(60)]; g.drawCircle(BX()+820, BY_-420, 130, dolgu((250, 244, 222))); [bulut(g, BX()-900+i*700, BY_+430-(i % 2)*560, 190, KOB, 1., 1) for i in range(4)]
        else: g.drawCircle(BX()+820, BY_-420, 130, dolgu(MER)); g.drawCircle(BX()+820, BY_-420, 130, kalem(TAH, 6)); [bulut(g, BX()-900+i*700, BY_+430-(i % 2)*560, 190, AK, 1., 1) for i in range(4)]; [lale(g, BX()-1200+i*300, BY_+760, -1.57+.08*math.sin(t*1.5+i), 210, MER if i % 2 else KOB) for i in range(9)]
        ciz_gun(g, t, x, y, s, gece, 0)
    ig, ic_ = gd.makeImageSnapshot(), gc_.makeImageSnapshot(); B = k.yb.getCanvas() if k.yb is not None else k.arka(); c = k.c; ce = kel('F09', '"Bilm'); yk = sirala()
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0, j+d.j0; n, f, o = hal(I, J, t); X0, Y0 = (I*240-cx)*z+960, (J*240-cy)*z+540; r = skia.Rect.MakeXYWH(X0-1, Y0-1, 240*z+2, 240*z+2); yuz = lambda m: None if m == 0 else (ig, ic_)[(m+o) % 2]
            def koy(cc, im):
                if im is not None: cc.save(); cc.resetMatrix(); cc.clipRect(r); cc.clear(0) if False else cc.drawImage(im, 0, 0); cc.restore()
            if n > 0:
                u = sm(f); koy(c, yuz(n-1)) if u < 1 else koy(c, yuz(n)); 
                if u < 1: koy(B, yuz(n)); d.don[j, i] = math.pi*u
                d.egx[j, i] += .08*math.sin(f*9)*(1-f)
            qd = ((I*7+J*13) % 4) if (I+3*J) % 3 else 0; rq = sm(t, ce+.5+.05*((I*5+J*3) % 9), ce+1.0+.05*((I*5+J*3) % 9)); d.rot[j, i] = qd*math.pi/2*rq
            tb = yok_an(I, J, yk); d.bos[j, i] = sm(t, tb, tb+.7); d.sir[j, i] = 1
def sirala(): return None
def yok_an(I, J, _=None):                                                                # Yokluk: karolar kenardan içe beyazlar, en son küçük kuşun göğsü
    a = Z['F10'][0]-1.2; b = kel('F10', 'Biz')+.2; r = math.hypot((I*240+120-BX()-130)/1.35, J*240+120-BY_-40)/1150; r = min(1, r); o = ((I*73+J*151) % 17)/17.; return a+(b-a)*min(1., max(0., (1-r)*.86+.14*o)) if r > .13 else b
def kare_f9(t):
    f10 = Z['F10']; a = f10[1]; k = Kare(t, BX(), BY_, .86-.06*sm(t, Z['F09'][0], a)); d = k.d; d.isx = .02*t+.8; 
    if t < a+2: hayret(k, t); s_f1.yazi_vadi(k.ust(), 'HAYRET', t, kel('F09', 'Hayret'), kel('F09', 'gece')+.9, BX(), BY_-330, MER, 250, AK); yok_yazi(k, t)
    q = sm(t, a-.3, a+2.0)*(1-sm(t, Z['G01'][0]-2.0, Z['G01'][0]-.6)); d.derz = 1.6*(1-.80*q); u = t-a-2.6; d.isx += .5*sm(u, 0, 3.5)
    iz = sm(t, kel('F10', 'Biz')-.3, kel('F10', 'Biz')+.5)*(1-sm(t, a+.6, a+3.6))
    if iz > 0: x, y, s = kon9(t); U = k.ust(); vur = math.exp(-((t*1.05) % 1.)*5); U.saveLayer(None, skia.Paint(Alpha=int(255*iz*(.40+.24*vur)), ColorFilter=skia.ColorFilters.Matrix([.30, .30, .30, 0, .10, .30, .30, .30, 0, .16, .30, .30, .30, 0, .32, 0, 0, 0, 1, 0]))); kus(U, 'kuyruksallayan', x, y, s, 1, egim=-.22, bas=-.05, goz=1-sm(t, a, a+.6), t=0); U.restore()       # sesi çıkmayan son nefes
    return k
def yok_yazi(k, t):
    U = k.yu.getCanvas(); f = s_b_f(250); s = 'YOKLUK'; G = [f.measureText(h) for h in s]; X = BX()-(sum(G)+25*5)/2; a = kel('F10', 'Yokluk'); b = kel('F10', 'Attar')-.1
    for i, (h, g) in enumerate(zip(s, G)): q = sm(t, a-.15+.05*i, a+.15+.05*i)*(1-sm(t, b+.22*i, b+.7+.22*i)); q > 0 and (U.drawString(h, X, BY_-330, f, skia.Paint(Color=renk(AK, q), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16)), U.drawString(h, X, BY_-330, f, dolgu(KOB, q))); X += g+25
def s_b_f(b): import s_b; return s_b.fnt(b)
import s_f2

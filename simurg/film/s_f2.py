"""F04-F06: Bilgi (dönen karolarda bin yol), İhtiyaçsızlık (rüzgâr karoları birer birer beyaza çevirir), rüzgâr dinince kalanlar."""
from ortak import *; from saat import *; from s_a import TURL
import s_e, s_f0, s_f1
T_ = 240.
def f4x(): return s_f1.kam_f3(Z['F04'][0]-1.2)[0]
def CX4(): return round(f4x()/240)*240+120.
CY4 = 600.
# -- yönler: 0 → (sol-üst, sağ-alt), 1 → (üst-sağ, sol-alt); her karoda iki çeyrek yay
def _son(tohum): return (np.random.default_rng(tohum).random((64, 64)) < .5).astype(int)
GIR = {0: (-1, 0, 2), 1: (0, -1, 3), 2: (1, 0, 0), 3: (0, 1, 1)}                           # çıkış kenarı → komşu ve onun giriş kenarı (0 sol,1 üst,2 sağ,3 alt)
ES = {0: {0: 1, 1: 0, 2: 3, 3: 2}, 1: {1: 2, 2: 1, 0: 3, 3: 0}}
def yay_n(i, j, e, o):                                                                    # (i,j) karosuna e kenarından gir: yay noktaları ve çıkış
    f = ES[o][e]; K = {(0, 1): (0, 0), (2, 3): (1, 1), (1, 2): (1, 0), (0, 3): (0, 1)}[tuple(sorted((e, f)))]; O = {0: (0, .5), 1: (.5, 0), 2: (1, .5), 3: (.5, 1)}; a, b = O[e], O[f]; k = np.array(K, float); p, q = np.array(a)-k, np.array(b)-k; w = np.linspace(0, math.pi/2, 9)[:, None]; return (np.array([i, j])+k+p*np.cos(w)+q*np.sin(w))*T_, f
def izle_(S, i, j, e, n=26):
    P = []; T = []
    for _ in range(n):
        Q, f = yay_n(i, j, e, S[j & 63, i & 63]); P.append(Q if not P else Q[1:]); T.append((i, j, tuple(sorted((e, f))))); di, dj, e = GIR[f]; i += di; j += dj
        if abs(i-IC) > 8 or abs(j-JC) > 5: break
    return np.concatenate(P), T
IC = JC = 0; YOLLAR = None
KIMLER = [('papagan', MER), ('ordek', TUR), ('sahin', KOB), ('bulbul', (232, 160, 60)), ('karga', LAC), ('guvercin', (120, 150, 200)), ('kirlangic', (190, 40, 80)), ('saksagan', (70, 74, 90)), ('keklik', (150, 110, 140)), ('turna', (90, 170, 120))]
def kur():                                                                                # en uzun, birbirine değmeyen on yolu bulan tohum
    global IC, JC, YOLLAR
    if YOLLAR is not None: return
    IC, JC = math.floor(CX4()/240), math.floor(CY4/240); eniyi = None
    for th in range(60):
        S = _son(th); G = []; kul = set()
        for i0, j0, e in [(IC-6, JC+dj, 0) for dj in range(-3, 4)]+[(IC+di, JC-4, 1) for di in range(-5, 6, 2)]+[(IC+di, JC+4, 3) for di in range(-5, 6, 2)]:
            P, T = izle_(S, i0, j0, e)
            if len(T) >= 8 and not kul & set(T): kul |= set(T); G.append((len(T), P, T))
        G.sort(key=lambda g: -g[0]); s = sum(g[0] for g in G[:10]) if len(G) >= 8 else 0
        if eniyi is None or s > eniyi[0]: eniyi = (s, S, G[:10])
    YOLLAR = eniyi
def zaman4(i, j):                                                                         # karonun dönüş anları
    r = np.random.default_rng((i*131+j*977) & 0xffff); a = kel('F04', 'bin')-.5; b = kel('F04', '"Herkesin')-.25; m = 2*int(r.integers(1, 3)); return a, b, sorted(r.uniform(a, b-.5, m+1))
def kare_f4(t):
    kur(); _, S, G = YOLLAR; f4, f5 = Z['F04'], Z['F05']; w = sm(t, f4[0]-1.8, f4[0]+.6); s3 = s_f1.kam_f3(t); cx, cy, z = s3[0]+(CX4()-s3[0])*w, 540+(CY4-540)*w, s3[2]+(.66-s3[2])*w; w = sm(t, f5[0]-2.0, f5[0]-.45); z += (.56-z)*w
    if t < f4[0]-.3: k = s_f1.kare_f3(t); d0 = k.d; d = Duvar(cx, cy, z); k.y = tuval(); k.c = k.y.getCanvas(); k.c.clear(0); k.d = d; d.ekle(k.c); s_f1_kalan(k, t, cx, z); 
    else: k = Kare(t, cx, cy, z)
    c, d = k.c, k.d; d.isx = .02*t+.8; son = kel('F04', '"Herkesin'); hz = 720.
    TZ = {}
    for n, (L, P, T) in enumerate(G): 
        for q, (i, j, y) in enumerate(T): TZ[(i, j, y)] = (n, son+.15*(n % 4)+(q+.5)*T_*.785/hz)
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0, j+d.j0; g = sm(t, f4[0]-1.6+.35*abs(d.R[j, i, 0])+.10*abs(I-IC), f4[0]-1.1+.35*abs(d.R[j, i, 0])+.10*abs(I-IC))
            if g <= 0: continue
            karo(c, d, j, i, AK if (I+J) % 2 else (228, 236, 240), g); a, b, D = zaman4(I, J); so = S[J & 63, I & 63]; D = D[:len(D)//2*2] if so == 0 else D[:len(D)//2*2-1] if len(D) % 2 == 0 else D; o = 0; ro = 0.
            for v in D:
                if t > v: o ^= 1; u = (t-v)/.42; ro = -math.pi/2*(1-yayl(t, v, .42)) if u < 2.5 else 0.
            if t > b: o = so
            d.rot[j, i] = ro; d.egx[j, i] += .10*math.sin(ro*3); c.save(); c.clipRect(skia.Rect.MakeXYWH(I*T_-1, J*T_-1, T_+2, T_+2)); c.translate(I*T_, J*T_)
            for kk, pr in (((0, 0), (0, 1)), ((1, 1), (2, 3))) if o == 0 else (((1, 0), (1, 2)), ((0, 1), (0, 3))):
                q = skia.Rect.MakeXYWH(kk[0]*T_-T_/2, kk[1]*T_-T_/2, T_, T_); ba = {(0, 0): 0, (1, 0): 90, (1, 1): 180, (0, 1): 270}[kk]; col = TUR; f = TZ.get((I, J, pr)); 
                if f and t > f[1]: col = KIMLER[f[0]][1]
                c.drawArc(q, ba, 90, False, kalem(TAH, 30, g)); c.drawArc(q, ba, 90, False, kalem(col, 22, g)); c.drawArc(q, ba, 90, False, kalem(AK, 4, .8*g)); m = math.radians(ba+45); X, Y = kk[0]*T_+math.cos(m)*T_/2, kk[1]*T_+math.sin(m)*T_/2; yaprak(c, X, Y, m-.6, 62, 19, col if col != TUR else ZUM, None, .3, 2.2, g, al=1.)
            c.restore()
    if f4[0]-.8 < t < f4[0]+1.2: s_f1.yazi_vadi(c, 'BİLGİ', t, kel('F04', 'Bilgi')+90, 0, cx, 300, KOB)
    U = k.ust(); s_f1.yazi_vadi(U, 'BİLGİ', t, kel('F04', 'Bilgi'), kel('F04', 'Küçük')-.2, cx, CY4-250, KOB, 300, AK)
    for n, (L, P, T) in enumerate(G):                                                    # her kuş kendi dalında
        tr = KIMLER[n][0]; q = (t-son-.15*(n % 4))*hz; x0, y0 = P[0]; m = q/(T_*.0982); i = min(len(P)-2, max(0, int(m))); f = m-i; A, B = P[i], P[i+1]; gl = sm(t, f4[0]-1.2+.1*n, f4[0]-.3+.1*n)
        if q < 0: X = x0+90*(1 if x0 < CX4()-1000 else 0); Y = y0+(130 if y0 < CY4-800 else -130 if y0 > CY4+800 else 0)+16*math.sin(t*2+n); yn = 1 if X < CX4()+200 else -1; X -= yn*900*(1-gl); eg = 0
        elif m >= len(P)-2: continue
        else: X, Y = A+(B-A)*f; C = P[min(len(P)-1, i+5)]; yn = 1 if C[0] >= A[0] else -1; eg = math.atan2(C[1]-A[1], abs(C[0]-A[0])+40)*.7*yn; w = sm(q, 0, 300); X = X*w+(1-w)*(x0+90*(x0 < CX4()-1000)); Y = Y*w+(1-w)*(y0+(130 if y0 < CY4-800 else -130 if y0 > CY4+800 else 0))
        al = 1-sm(t, f5[0]-1.0, f5[0]-.45); al > 0 and bas(U, ucan(tr, t*2.6+n*.3), X, Y, .95, yn, al, eg)
    # küçük kuş sorar, hüthüt cevap verir
    kx, hx = cx-380, cx+360; so = kel('F04', '"Hangisi'); ce = son; e5 = sm(t, f5[0]-1.9, f5[0]-.9); a = f4[0]-.8; g = yay((t-a)/1.2)
    w5 = sm(t, f5[0]-1.8, f5[0]-.8); a5_ = 1-sm(t, f5[0]-.65, f5[0]-.42); kx = kx+((IC+.5)*240-kx)*w5; a5_ < 1 and U.saveLayerAlpha(None, int(255*a5_))      # sonraki duvardaki yerine süzülür
    s_f1.kucuk_f(U, t, (s_f1.kam_f3(t)[0]-60)*(1-w4(t))+kx*w4(t), 580+80*w4(t)+((JC+.5)*240-660)*w5, 1.75+.60*w4(t)-.93*w5, 0., gaga=.7*abs(math.sin(t*12)) if so < t < Z['F04'][0]+(kel('F04', 'diye')-Z['F04'][0]) else 0, bas=.35*math.sin(t*2.6)*sm(t, kel('F04', 'yol bin'), kel('F04', 'yol bin')+.5)*(1-sm(t, ce, ce+.5)), bak=(.8, .3*math.sin(t*3))); a5_ < 1 and U.restore()
    gh = yay((t-kel('F04', 'Küçük')+.4)/1.0)*(1-sm(t, f5[0]-1.7, f5[0]-.8)); pz, yk = ucus(t*2.8); gh > 0 and kus(U, 'huthut', hx+1500*(1-gh), 590+yk*2+20*math.sin(t*1.4), 2.3, -1, egim=-.16, bacak=False, ibik=.3+.7*sm(t, ce-.2, ce+.1), gaga=.6*abs(math.sin(t*11)) if (ce < t < kel('F04', 'dedi')) or kel('F04', '"İki') < t < f4[1] else 0, bas=.05*math.sin(t*3), t=t, **pz)
    return k
def w4(t): return sm(t, Z['F04'][0]-1.8, Z['F04'][0]+.6)
def s_f1_kalan(k, t, cx, z):                                                              # önceki vadinin son hali (kamera ortak)
    c, d = k.c, k.d; xs = s_f1.ATES()+s_f1.UZ
    for j in range(d.n[0]):
        for i in range(d.n[1]): o = (i+d.i0+j+d.j0) % 2; karo(c, d, j, i, AK if o else kar(AK, SOL, .16))
    D = [bez((xs-300, 1130), (xs+300, 900), (xs+900, 1050), (xs+1500, 860), 40), bez((xs-100, -60), (xs+400, 160), (xs+900, -20), (xs+1500, 190), 40)]; [dal(c, P, 16, TUR, 1., s_f1.s_c.Y1[i], t) for i, P in enumerate(D)]; [gul(c, *P[i], 70, MER if i % 2 else KOB) for P in D for i in (12, 25, 37)]
    sx = s_f1.kam_f3(t)[0]; ESKI = {K_[0]: i for i, K_ in enumerate(s_f1.KUSL) if K_[5]}; [s_f1.bir_kus(c, tr, sx+dx+90*math.sin(t*.7+i)+1500*sm(t, Z['F04'][0]-1.8, Z['F04'][0]-.4), yy+26*math.sin(t*1.6+i*1.3), s, t, ESKI.get(tr, i)*.37) for i, (tr, dx, yy, s) in enumerate(s_f1.GEC_K)]
# ------------------------------------------------------------------ rüzgâr
KK = lambda: (IC, JC)                                                                     # küçük kuşun karosu
def kayip(I, J):                                                                          # rüzgârın o karoyu aldığı an (soldan sağa üç hamle); kalan için None
    o = s_f0.ozet(I+7, J+3); a = kel('F05', 'Kim')-.4; b = Z['F06'][0]-1.4
    if (I, J) == KK(): return None
    if o % 100 < 21: return None
    h = (o//100) % 5; t0 = a+(b-a-1.3)*[.0, .28, .5, .72, 1.][h]; return t0+(I-IC+10)*.055+.25*((o//700) % 7)/7.
def ruz(t): a = Z['F05'][0]-1.0; b = Z['F06'][0]; return sm(t, a, a+1.6)*(1-sm(t, b-.9, b+.3))*(.62+.38*math.sin(t*1.25)**2)
_z = np.random.default_rng(44); TEL = [(_z.uniform(0, 1), _z.uniform(-1.1, 1.1), _z.uniform(.7, 1.5), _z.uniform(900, 2100), _z.uniform(.7, 1.3), int(_z.integers(0, 3)), 1 if _z.random() < .5 else -1) for _ in range(46)]
def teller(c, t, cx, cy, z, g):                                                           # rüzgâr telleri: uzun çizgi, ucunda kıvrım
    for f, y, s, L, v, k_, yn in TEL:
        q = (f+t*.42*v) % 1.; X = cx+(q*3.6-1.5)*960/z; Y = cy+y*540/z; a = g*sm(q, 0, .12)*(1-sm(q, .85, 1.))
        if a < .03: continue
        u = np.linspace(0, 1, 34); P = [(X-L*s*(1-w), Y+34*math.sin(w*5+f*9+t*2)*(1-w*.5)) for w in u]; x1, y1 = P[-1]; R = 62*s; th = np.linspace(0, 4.6, 20); K = [(x1+R*(1-w/6.2)*math.sin(w), y1-yn*R*(1-(1-w/6.2)*math.cos(w))+yn*0) for w in th]; W_ = np.concatenate([np.linspace(1, 15*s, 34), np.linspace(15*s, 5, 19)]); Q = np.array(P+K[1:]); serit(c, Q, W_+7, TAH, a=a*.8); serit(c, Q, W_, (AK, SOL, TUR)[k_], a=a)
def telek(c, x, y, a, s, col): c.save(); c.translate(x, y); c.rotate(math.degrees(a)); c.scale(s, s); p = yol([(-34, 0), (-8, -13), (30, -6), (38, 0), (28, 9), (-8, 10)], True); c.drawPath(p, dolgu(col)); c.drawPath(p, kalem(TAH, 3)); c.drawLine(-48, 0, 30, 0, kalem(TAH, 3)); c.restore()
def tur5(I, J): return TURL[s_f0.ozet(I, J) % len(TURL)], (s_f0.ozet(I, J)//17) % 8
def kam_f5(t):
    f5, f6 = Z['F05'], Z['F06']; return kam(t, (CX4(), CY4, .56), [(f5[0]+.5, f5[1], CX4(), CY4, .72), (f5[1], f6[0]-1.2, CX4()+0, CY4, .44), (f6[0]-.6, f6[0]+1.4, CX4(), CY4, .80), (kel('F06', 'hepsini')-.5, kel('F06', 'Kötü')+.6, CX4()+60, CY4, .41), (f6[1]+.25, Z['F07'][0]+.1, s_f3.PNX(0), s_f3.PY+600, .82)])
def duvar5(k, c, d, t, geri=False):                                                       # kuş duvarı: karosunda rüzgâra karşı uçanlar
    r = ruz(t); f6 = Z['F06'][0]; B = None
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0, j+d.j0
            if abs(I-IC) > 11 or abs(J-JC) > 6: continue
            X, Y = float(d.X[j, i]), float(d.Y[j, i]); dal_ = math.sin(t*9-X/260.+d.R[j, i, 0])*r; d.egx[j, i] += .10*dal_
            if (I, J) == KK(): karo(c, d, j, i, (246, 240, 220)); continue
            tk = kayip(I, J); tr, v = tur5(I, J)
            if tk is not None and t > tk+.42: 0 < t-tk-.42 < 1.5 and d.egx.__setitem__((j, i), d.egx[j, i]+.12*math.sin((t-tk)*12)*math.exp(-(t-tk-.42)*3)); continue
            karo(c, d, j, i, s_f0.BG[v]); u = 0 if tk is None else max(0, t-tk)/.42; yr = sm(t, f6-.8, f6+.6)
            bas(c, ucan(tr, t*(2.6+1.4*r)+I*.3+J*.7), X+10*r*math.sin(t*11+I)+6, Y+8*math.sin(t*7+J*2)*(.4+r), .56, -1 if yr < .5 else (-1 if (I+J) % 2 else 1), 1, .16*r)
            if u > 0: d.don[j, i] = math.pi*sm(u)
            J == JC-1 and abs(I-IC) <= 4 and pl(t, I) > 0 and karo(c, d, j, i, LAC, pl(t, I))
def pl(t, I): a = kel('F05', 'İhtiyaç')-.1; b = kel('F05', 'Kimseye')+.35; return sm(t, a+.05*abs(I-IC), a+.25+.05*abs(I-IC))*(1-sm(t, b+.05*(I-IC+4), b+.25+.05*(I-IC+4)))
def telekler(U, t, z):                                                                    # giden kuşun ardından savrulan tüy
    for I in range(IC-10, IC+11):
        for J in range(JC-6, JC+7):
            tk = kayip(I, J)
            if tk is None or not 0 < t-tk < 3.2: continue
            u = t-tk-.1; o = s_f0.ozet(I, J); s = 1.1+.5*(o % 5)/5; X = (I+.5)*240+520*u+420*u*u; Y = (J+.5)*240-40*u+50*math.sin(u*5+o % 7); u > 0 and telek(U, X, Y, .4*math.sin(u*8+o % 9), s, TUR_[tur5(I, J)[0]]['sirt'])
def yavas(t):                                                                             # rüzgâr dinince inen birkaç tüy (F07'ye kadar)
    a = Z['F06'][0]-.8; return [(CX4()-900+i*271 % 2100, CY4-900-260*(i % 5)+230*(t-a)+0*i, i) for i in range(16)]
def kare_f5(t):
    kur(); f5, f6 = Z['F05'], Z['F06']; a = f5[0]-1.9
    if t < f5[0]-.4:                                                                      # yolların karoları döner, arkalarında kuş duvarı
        k = kare_f4(t); d = k.d; B = k.arka(); eski = d.don.copy(); duvar5(k, B, d, t); d.don[:] = eski
        for j in range(d.n[0]):
            for i in range(d.n[1]): u = (t-a-.055*(i+d.i0-IC+9)-.15*abs(d.R[j, i, 0]))/.45; d.don[j, i] = math.pi*sm(u); u > 0 and d.rot.__setitem__((j, i), 0)
    else: cx, cy, z = kam_f5(t); k = Kare(t, cx, cy, z); k.d.isx = .02*t+.8; duvar5(k, k.c, k.d, t); k.arka()
    cx, cy, z = k.d.cx, k.d.cy, k.d.z; r = ruz(t); U = k.ust() if t >= f5[0]-.4 else k.yu.getCanvas(); r > .02 and teller(U, t, cx, cy, z, min(1, r*1.5)); telekler(U, t, z); g = sm(t, a+.9, a+1.25); x, y = (IC+.5)*240, (JC+.5)*240; din = sm(t, f6[0]-.6, f6[0]+.3)
    if t >= a+.9:
        pz, yk = ucus(t*(4.1+1.6*r)); ko = kel('F06', 'Kötü'); sa = sm(t, kel('F06', 'ilk'), kel('F06', 'ilk')+.4)*(1-sm(t, ko-.1, ko+.3)); yn = donus(sm(t, f6[0]+.5, f6[0]+.8)-sm(t, ko-.9, ko-.6)); s = 1.42; U.save(); 
        if g < 1: U.saveLayerAlpha(None, int(255*g))
        if din < 1: kus(U, 'kuyruksallayan', x+(22*r)*math.sin(t*13)+34*r, y+yk+9*math.sin(t*9)*r, s, -1, egim=-.10+.18*r, bacak=False, goz=1-.55*r, bas=.2*r, kuy=.25*math.sin(t*16)*r, t=t, **(pz if din < .98 else {}))
        else: kus(U, 'kuyruksallayan', x, y+82-s_e.ayak('kuyruksallayan', s)+0, s, -yn, egim=-.30+.12*sm(t, ko, ko+.6), bas=.22*math.sin(t*2.7)*sa+.32*sm(t, ko, ko+.7), bak=(.5*math.sin(t*2.7)*sa+.3, -.3*sa+.6*sm(t, ko, ko+.6)), goz=s_e.goz1(t, .1), t=t, **(kapan((t-f6[0]-.3)/.2, pz) if t < f6[0]+.5 else {}))
        g < 1 and U.restore(); U.restore()
        if kel('F05', 'İhtiyaç') < t+.3: s_f1.yazi_vadi(U, 'İHTİYAÇSIZLIK', t, kel('F05', 'İhtiyaç')+.1, kel('F05', 'Kimseye')-.1, x, (JC-.5)*240+74, AK, 224, LAC)
    if t > f6[0]-.8: [telek(U, X+70*math.sin(t*1.3+i), Y, .5*math.sin(t*1.3+i+1.2), 1.5, (SOL, TUR, (226, 138, 92), KOB)[i % 4]) for X, Y, i in yavas(t)]
    if t > f6[1]: s_f3.panolar(k.c, k.d, t)
    return k
import s_f3

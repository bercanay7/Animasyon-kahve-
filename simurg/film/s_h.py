"""H: perdeler, ayna, sayım, oyun, büyük kuş, sönen duvar, son karo. Dışarısı solda, ayna sağda; ayna çizgisi AYX."""
from ortak import *; from saat import *; import s_e, s_b, s_f1, s_g, simurg_kus as bk
from s_f3 import cevre
IX = s_g.IX+40; IY = 16; AYX = (IX+5)*240.; HY = (IY+3)*240.; X0 = IX*240.; Y0 = IY*240.   # sol ızgara 5x6: X0..AYX, Y0..; ayna AYX..AYX+1200
KN = 9                                                                                    # küçük kuşun hücresi: 5. sütun, 2. sıra (büyük kuşun gözü)
SIRAL = [n for n in range(30) if n != KN]                                                 # öbür yirmi dokuz hücre
def hucre(n): return X0+(n % 5+.5)*240, Y0+(n//5+.5)*240
def TUR30(n): return 'kuyruksallayan' if n == KN else s_g.KADRO[SIRAL.index(n)]
# ------------------------------------------------------------------ perdeler
PRN = [(MER, KOB), (KOB, MER), (TUR, KOB), (ZUM, MER), (SOL, KOB)]
PRC = [MER, KOB, TUR, (228, 168, 84), (226, 132, 104), (142, 184, 226), (146, 208, 196), (248, 214, 140), (250, 214, 190), (206, 226, 242), (214, 238, 226), (252, 238, 200), (254, 248, 232)]
def perde(c, i, u, t, x, y, s, a=1.):                                                    # iki kanat, yana toplanır; i büyüdükçe sade ve açık
    W_, H_ = 480*s, 760*s; q = min(1., i/9.); col = PRC[min(12, i)]; ck = PRN[i % 5][1]; n = 16; v = np.linspace(0, 1, n)
    for z in (-1, 1):
        ic = W_*(u*(.42+.62*np.sin(v*math.pi*.55)**1.3)-.012); dalg = 10*s*np.sin(v*9+t*3+i)*(u > .02)*(1-u*.5); xi = x+z*np.minimum(W_*1.02, np.maximum(-4*s, ic+dalg)); yy = y-H_+2*H_*v; P = list(zip(xi, yy))+[(x+z*W_*1.15, y+H_*1.05), (x+z*W_*1.15, y-H_*1.05)]; p = yol([P[0]]+P[1:], True); c.drawPath(p, dolgu(col, a)); c.save(); c.clipPath(p, True)
        for f in range(1, 6): fx = xi+(x+z*W_-xi)*f/6.; c.drawPath(yol(list(zip(fx, yy))), kalem(kar(col, TAH, .30-.18*q), 5*s*(1+u), a*(.8-.5*q)))
        if q < .85:
            m = [18, 15, 12, 9, 7, 5, 4, 3, 2][min(8, i)]
            for b in range(m): r = (b*.618) % 1.; e = (b+.5)/m; k_ = min(n-1, int(e*n)); X = float(xi[k_]+(x+z*W_-xi[k_])*(.14+.74*r)); Y = float(yy[k_]); w = (1-.45*u); B = 62*s*(1-.35*q); gul(c, X, Y, B*w, ck, a) if b % 3 == 0 else lale(c, X, Y+B*.5, -1.57+.2*z, B*1.5*w, AK if ck != AK else MER, a, ic=ck) if b % 3 == 1 else yildiz(c, X, Y, B*.36, AK, a)
        c.restore(); hx = xi; c.drawPath(yol(list(zip(hx+z*13*s, yy))), kalem(kar(s_b.ALTIN, (250, 240, 214), q*.7), 20*s, a)); c.drawPath(yol(list(zip(hx, yy))), kalem(TAH, 4.5*s*(1-.5*q), a))
def acilis(i): a = kel('H01', 'kalktı')-.35; b = kel('H01', 'bir perde daha')-.15; y = kel('H01', 'Yüzlerce')-.25; return a if i == 0 else b if i == 1 else y+.24*(i-2)
NP = 13
def perdeler(c, t, x, y, taban=2.15):                                                    # arkadan öne: açılanın ardında bir sonraki
    cc = sum(yay((t-acilis(i)-.10)/(.95 if i < 2 else .55))*(.55 if i < 2 else 1.) for i in range(NP))
    for i in range(NP-1, -1, -1):
        d_ = i*.30-cc*.30+1; 
        if d_ < .30: continue
        u = yay((t-acilis(i))/(1.1 if i < 2 else .55))
        if i > 0 and (t-acilis(i-1)) < 0: continue
        perde(c, i, u, t, x, y, taban/d_ if d_ < 1 else taban*(.86+.14/d_), 1-sm(u, .92, 1.) if i > 1 else 1-sm(d_, .55, .32))
def perde_kapi(c, t, x, y, ac, bos=False):
    c.drawRect(skia.Rect.MakeLTRB(x-ac, y-760, x+ac, y+760), dolgu((255, 236, 184)))
    if bos: return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x-ac, y-760, x+ac, y+760)); perde(c, 0, 0., t, x, y, 1.02); s_g.isik_kutle(c, x, y+120, 760, .55*(1-sm(t, kel('G07', 'açıldı')+1.6, kel('G07', 'açıldı')+3.4))); c.restore()
# ------------------------------------------------------------------ anlar
def AY(): return kel('H02', 'güneş')-.45                                                   # aynanın parlaması
def varis(n): return kel('H02', 'İçeride')-.75+.05*((n*13) % 30)                            # kuşların içeri girişi
SAYS = sorted(SIRAL, key=lambda n: (-max(abs(n//5-KN//5), abs(n % 5-KN % 5)), math.atan2(n//5-KN//5+.1, n % 5-KN % 5-.1)))      # sayım uzaktan başlar, son iki kuş küçük kuşun yanındadır
def sayH():                                                                              # aynadakiler: yirmi sekizinci ve yirmi dokuzuncu sözle, otuzuncu küçük kuş
    a, b = kel('H03', 'Küçük')+.2, kel('H03', 'Yirmi sekiz')-.25; T = {}
    for m, n in enumerate(SAYS): T[n] = a+(b-a)*(m/27.)**.85 if m < 27 else kel('H03', ('Yirmi sekiz', 'Yirmi dokuz')[m-27])+.12
    T[KN] = kel('H04', 'Otuz')+.08; return T
def DON(): return Z['H07'][0]-.05                                                          # karoların büyük kuşa döndüğü an
def KON(): return kel('H08', 'o küçük')+.35                                                # küçük kuşun göze konuşu
def TUYA(): return Z['H09'][0]+.35                                                         # tüyün kopuşu
def kam_h(t):
    kx, ky = hucre(KN); M = AYX; h3 = Z['H03'][0]; ot = sayH()[KN]; ds = kel('H05', 'Dışarıda'); return kam(t, (M, HY, .72), [(h3-.5, h3+1.3, M+90, ky+110, 1.24), (ot-.5, ot+2.0, M+120, ky+30, 1.62), (ds-.75, ds+.25, M, HY, .72), (kel('H05', 'Eksik')-.75, kel('H05', 'Eksik')+.95, M, ky+20, 2.05), (Z['H06'][0]-1.1, Z['H06'][0]+.5, M, HY-330, .50), (DON()+1.7, DON()+3.4, M, HY, .72), (kel('H08', 'Aynaya')-.4, kel('H08', 'Aynaya')+1., M+260, HY-40, .80), (kel('H08', 'Kendilerine')-.4, kel('H08', 'Kendilerine')+1., M-260, HY-40, .80), (kel('H08', 'Yirmi')-.5, kel('H08', 'Yirmi')+1.2, M-330, HY-300, 1.18), (Z['H09'][0]-.9, Z['H09'][0]+1.0, M-150, HY+50, .74)])
def kus_im(tr, hal, n): return s_g.yorgun(tr, SIRAL.index(n), hal, .20)
def dur(c, tr, x, y, yn, t, n, hal=2, s=1.):
    im = kus_im(tr, hal, n); nef = 1+.018*math.sin(t*2.3+n*1.7); c.save(); c.translate(x, y+105); c.scale(yn/2*s, nef/2*s); c.drawImage(im, -im.width()/2, -im.height()/2-210, SO); c.restore()
def kucukH(t):                                                                           # küçük kuşun hali: (x, y, s, yön, uçuyor mu, seçenekler); dışarıdaki
    kx, ky = hucre(KN); s = 1.30; yk = 105-s_e.ayak('kuyruksallayan', s); T = sayH(); h3 = Z['H03']; ot = T[KN]; e5 = kel('H05', 'Eksik'); say = sm(t, h3[0]-.2, h3[0])*(1-sm(t, h3[1]+.3, h3[1]+.7)); sal = s_e.salla(t, 13)*(sm(t, ot+.3, ot+.5)*(1-sm(t, ot+2.4, ot+2.8))+.4); yak = sm(t, e5-.5, e5+.8)*(1-sm(t, Z['H06'][0]-.8, Z['H06'][0]+.2)); ks = kel('H05', 'Kendini'); eg = sm(t, ks-.1, ks+.4)*(1-sm(t, Z['H05'][1]+.9, Z['H05'][1]+1.4)); m = [n for n in T if n != KN and T[n] < t]; tx, ty = hucre(max(m, key=lambda n: T[n])) if m else (kx, ky); tx = 2*AYX-tx; n_ = sum(sm(1-abs(t-T[n]-.05)/.16, 0, 1) for n in SAYS[25:]); dn = DON()
    p = dict(egim=-.32-.05*yak, bas=-.10*say*(ty < ky)-.10*n_+.42*eg, boyun=.10*eg, bak=(max(-1, min(1, (tx-kx)/700)), max(-1, min(1, (ty-ky)/500))) if say > .5 else (.7*(1-eg)+.1, .8*eg-.1), kuy=sal, goz=s_e.goz1(t, .3), gaga=.5*n_, t=t)
    x = kx+34*yak+(6 if yak else 0)*0; y = ky+yk
    if t < varis(KN)+.9: w = yay((t-varis(KN))/.9); return x-900*(1-w), y-200*(1-w), s, 1, True, dict(egim=-.15, t=t)
    if t > dn-.35:                                                                       # karolar dönerken havalanır, bakar, sonra göze konar
        k = KON(); a = sm(t, dn-.35, dn+.7); b = yay((t-k+.75)/.75) if t > k-.75 else 0; X = kx-40+120*math.sin((t-dn)*.8)*(1-b); Y = ky+470+46*math.sin((t-dn)*1.7); X = x+(X-x)*a; Y = y+(Y-y)*a; gx, gy, gs = kx-8, ky+6, .98; X = X+(gx-X)*b; Y = Y+(gy-Y)*b-90*math.sin(math.pi*b); S = s+.35*a; S = S+(gs-S)*b
        if t > k: v = t-k; return gx, gy, gs, 1, False, dict(egim=-.30, bak=(.5, -.1), kuy=s_e.salla(t, 13)*.8, goz=s_e.goz1(t, .3), t=t, bas=.10*math.exp(-v*3)*math.cos(v*10))
        ay_ = kel('H08', 'Aynaya'); kd = kel('H08', 'Kendilerine'); yn = donus(sm(t, kd-.1, kd+.2)-sm(t, kd+1.6, kd+1.9)); return X, Y, S, yn, True, dict(egim=-.22, bas=-.45*(1-b), bak=(.6, -.7), t=t)
    return x, y, s, 1, False, p
def ciz_kucuk(c, K, t, ayna=False):
    x, y, s, yn, uc, p = K
    if ayna: x = 2*AYX-x; yn = -yn
    if uc: pz, yk = ucus(t*4.0); kus(c, 'kuyruksallayan', x, y+yk*s*.7, s, yn, bacak=False, **pz, **p)
    else: kus(c, 'kuyruksallayan', x, y, s, yn, **p)
def ic_kus(c, t, g):                                                                     # büyük kuşun içindeki yirmi dokuz: beyaz çizgiyle
    for n in SIRAL:
        x, y = (n % 5+.5)*240, (n//5+.5)*240; tr = TUR30(n); C = cevre(tr, (n*3+int(t*5)) % 16 if False else (n*5) % 16)*(.40 if tr not in ('turna', 'balikcil', 'sahin') else .34); a = g*(.80+.20*math.sin(t*1.6+n)); p = skia.Path(); p.addPoly([skia.Point(float(x+u), float(y+v)) for u, v in C[::1]], True); c.drawPath(p, dolgu(AK, .13*a)); c.drawPath(p, kalem(TAH, 9, .45*a)); c.drawPath(p, kalem(AK, 4.6, a)); h = C[0]; c.drawCircle(float(x+h[0]-17), float(y+h[1]-5), 3.6, dolgu(AK, a))
CC = [TUR, KOB, MER, ZUM]
def kiri(c, n, a, ters=False):                                                           # karonun kenarındaki anlamsız çizgi parçaları (büyük kuşun kesiğinden)
    x, y = (n % 5)*240., (n//5)*240.; c.save(); r = skia.Path(); r.addRect(skia.Rect.MakeXYWH(x, y, 240, 240)); r.addRect(skia.Rect.MakeXYWH(x+15, y+15, 210, 210)); r.setFillType(skia.PathFillType.kEvenOdd); c.clipPath(r, True); c.saveLayerAlpha(None, int(255*a)); bk.buyuk(c, 0.); c.restore(); c.restore()
def sahne(c, d, t, B=None):
    dn = DON(); AYt = AY(); T = sayH(); pr = sm(t, AYt, AYt+.5); cik = sm(t, AYt+1.0, AYt+2.4); h5 = kel('H05', 'Dışarıda'); an = kel('H05', 'Aynada'); L30 = Z['H05'][1]+.35; h6 = Z['H06'][0]
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0-IX, j+d.j0-IY; X, Y = float(d.X[j, i]), float(d.Y[j, i]); ay = I >= 5; ii = 9-I if ay else I; n = J*5+ii if 0 <= ii < 5 and 0 <= J < 6 else None; o = (I+J) % 2
            if ay and n is not None: karo(c, d, j, i, kar(kar((255, 232, 150), (255, 246, 206), o), kar((232, 238, 244), (206, 218, 234), .7*o), sm(t, AYt+1.3, AYt+2.7)), pr)                                         # ayna camı
            elif n is not None: karo(c, d, j, i, kar((250, 244, 226), AK, .5*o), 1.)
            else: karo(c, d, j, i, kar((246, 232, 198), (238, 220, 180), o), 1.)
            if n is None: continue
            u = t-T[n] if ay else -1
            if u > 0: d.egx[j, i] += .13*math.sin(u*10)*math.exp(-u*3.4); karo(c, d, j, i, (255, 224, 130), (.8 if n != KN else 1.)*sm(u, 0, .08)*math.exp(-u*(2.2 if n != KN else .8)))
            v = t-(h5 if not ay else an)-.02*n
            if v > 0 and (ay or n != KN): karo(c, d, j, i, (255, 224, 130), .55*sm(v, 0, .1)*math.exp(-v*2.)); d.egx[j, i] += .08*math.sin(v*10)*math.exp(-v*3.4)
    if t < dn+1.2: rk(c, t, T, h5, L30)
def rk(c, t, T, h5, L30):                                                                # karoların numaraları
    sn = 1-sm(t, DON()-.4, DON()); no = {n: m+1 for m, n in enumerate(SAYS)}; no[KN] = 30; e5 = kel('H05', 'Eksik'); sak = 1-sm(t, e5-.3, e5+.3)*(1-sm(t, Z['H06'][0]-.5, Z['H06'][0]+.3))     # yakın planda yalnız onun sayısı kalır
    for n in range(30):
        x, y = hucre(n); a = sm(t, T[n], T[n]+.12)*sn; a > 0 and yazi(c, str(no[n]), 2*AYX-x+68, y-68, 62, KOB if n != KN else MER, a*(sak if n != KN else 1))
        q = sm(t, h5+.02*n, h5+.02*n+.15) if n != KN else sm(t, L30, L30+.25); q > 0 and yazi(c, str(no[n]), x-68, y-68, 62, KOB if n != KN else MER, q*sn*(sak if n != KN else 1))
def cerceve(c, a):                                                                       # aynanın kenarı
    r = skia.Rect.MakeLTRB(AYX, Y0, AYX+1200, Y0+1440); [c.drawRect(r, kalem(q, w, a)) for q, w in ((TAH, 34), (s_b.ALTIN, 26), (TAH, 8), (AK, 3))]
def kuslar(c, t, ayna):
    T = sayH(); AYt = AY(); g = 1. if not ayna else sm(t, AYt+1.0, AYt+2.4); dn = DON(); f2 = kel('H02', 'göremediler')
    if g <= 0: return
    if g < 1: c.saveLayerAlpha(None, int(255*g))
    for n in SIRAL:
        x, y = hucre(n); tr = TUR30(n); u = t-varis(n); yn = 1
        if u < 0: continue
        if u < .9 and not ayna: w = yay(u/.9); bas(c, ucan(tr, t*2.6+n*.3), x-900*(1-w), y-160*(1-w)+14, s_g.boyu(tr)*.94, 1); continue
        ara_ = sm(t, f2-.9+.03*n, f2-.7+.03*n)-sm(t, f2+.25+.03*n, f2+.45+.03*n); yn = donus(ara_) if t < f2+2 else 1; h = 1 if s_e.goz1(t*.8, n*.37) < .5 else 2; dur(c, tr, 2*AYX-x if ayna else x, y, -yn if ayna else yn, t, n, h)
    g < 1 and c.restore()
def yazilar(c, t):                                                                       # sî + murg
    U = Y0-90; a6 = Z['H06']; f = s_b.fnt(360); f2 = s_b.fnt(200); so = kel('H06', 'sî demek'); mu = kel('H06', 'murg.'); bi = kel('H06', 'sî murg.'); dn = DON(); cik = 1-sm(t, dn+1.9, dn+2.5); w1, w2 = f.measureText('SÎ'), f.measureText('MURG'); q = sm(t, bi-.5, bi+.2); x1 = -620+(620-(w1+w2+70)/2)*q; x2 = 420+(-(w1+w2+70)/2+w1+70-420)*q; r = sm(t, dn-.75, dn-.2); x1 += 35*r; x2 -= 35*r
    for s, x, a, al, w in (('SÎ', x1, so, 'otuz', w1), ('MURG', x2, mu, 'kuş', w2)):
        g = sm(t, a-.12, a+.12)*cik; g > 0 and c.drawString(s, AYX+x, U, f, dolgu(KOB, g)); h = sm(t, a-1.2, a-.9)*cik*(1-q); h > 0 and c.drawString(al, AYX+x+(w-f2.measureText(al))/2, U-338, f2, dolgu(MER, h))
def tuy_yol(t):                                                                          # kopan tüy: baştaki gibi salınarak iner
    a = TUYA(); b = Z['H10'][0]-.7; u = max(0., min(1., (t-a)/(b-a))); x = X0+300+(230*math.sin(u*9.2)*(1-.3*u)+330*u)*sm(u, 0, .12); y = Y0+640+(1440+330-640)*(u**1.15); return x, y, -2.75+(2.25+.75*math.cos(u*9.2))*sm(u, 0, .16)*(1-.12*u), u
def h_son(): return DON()-.2
def isin(c, t, a):                                                                       # aynadan taşan güneş: eşit olmayan ışın dilimleri
    g = sm(t, a, a+.35)*(1-sm(t, a+1.5, a+3.0))
    if g <= 0: return
    X, Y = AYX+600, HY; r = 420+2600*yay((t-a)/1.1); P = skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(X, Y), 2700, [renk((255, 236, 160), .95*g), renk((255, 214, 110), .55*g), renk((255, 214, 110), 0)], [0, .45, 1]), AntiAlias=True)
    for i in range(17): b = i*2*math.pi/17+.12*(t-a)+.09*math.sin(i*5.1); w = .075+.05*((i*7) % 5)/5.; p = skia.Path(); p.addPoly([skia.Point(float(X+q*math.cos(e)), float(Y+q*math.sin(e))) for q, e in ((60, b), (r, b-w), (r, b+w))], True); c.drawPath(p, P)
def cam(c, t, a):                                                                        # camın üstünden arada bir geçen ışık: ayna olduğu unutulmasın
    q = ((t-a-2.6) % 4.6)/1.5
    if t < a+2.6 or q > 1: return
    x = AYX-500+2300*q; c.save(); c.clipRect(skia.Rect.MakeLTRB(AYX+14, Y0+14, AYX+1186, Y0+1426)); [c.drawPath(yol_([(x+dx, Y0+1500), (x+dx+w, Y0+1500), (x+dx+w+520, Y0-60), (x+dx+520, Y0-60)]), dolgu((255, 255, 255), al)) for dx, w, al in ((0, 190, .34), (250, 46, .26))]; c.restore()
def yol_(P): p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in P], True); return p
def kare_h(t):
    dn = DON(); cx, cy, z = kam_h(t); k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t+.3; AYt = AY(); tp = acilis(NP-1)+.9; K = kucukH(t); ta = TUYA()
    if t < dn+1.6: sahne(c, d, t); kiri_hep(c, t); kuslar(c, t, False); pr = sm(t, AYt, AYt+.5); pr > 0 and cerceve(c, pr); kuslar(c, t, True)
    if t > dn: buyuk_sahne(k, t, dn)
    U = c if t < dn-.4 else k.ust()
    if t < tp+.6: e_ = sm(t, s_g.T11()+.2, s_g.T11()+1.5); perdeler(c, t, AYX, HY-504*(1-e_), 3.428+(2.40-3.428)*e_)     # kapıdaki perdenin tam üstüne oturur, sonra yerine çekilir
    if t > AYt-.1 and t < AYt+4:                                                         # aynanın ilk parlayışı
        g = sm(t, AYt, AYt+.45)*(1-sm(t, AYt+1.0, AYt+2.8)); s_g.isik_kutle(c, AYX+600, HY, 1500, g, (255, 238, 180)); d.guc = .9+1.2*g; f = t-AYt; dalga_kit(d, AYX+600, HY, f, 1300, .2)
    if AYt < t < h_son(): isin(U, t, AYt); cam(U, t, AYt)
    if t >= varis(KN):
        cik = sm(t, AYt+1.0, AYt+2.4); ks = kel('H05', 'Kendini'); kz = sm(t, ks+.1, ks+.7)*(1-sm(t, Z['H06'][0]-.6, Z['H06'][0]))
        for ay in (False, True):
            if ay and cik < 1: 
                if cik <= 0: continue
                U.saveLayerAlpha(None, int(255*cik))
            kk_ = sm(t, dn+.2, dn+1.)*(1-sm(t, KON()-.4, KON())); kk_ > 0 and s_g.isik_kutle(U, 2*AYX-K[0] if ay else K[0], K[1]-30, 250, .62*kk_, (255, 240, 200))
            ciz_kucuk(U, K, t, ay); kz > 0 and s_g.isik_kutle(U, (2*AYX-K[0]-26 if ay else K[0]+26), K[1]-4, 62*(1+.12*math.sin(t*6)), .85*kz, (255, 150, 90)); ay and cik < 1 and U.restore()
    t > Z['H06'][0]-.2 and t < dn+2.6 and yazilar(U, t)
    ot = sayH()[KN]; kr = .50*sm(t, ot-.05, ot+.35)*(1-sm(t, kel('H05', 'Dışarıda')-.8, kel('H05', 'Dışarıda')-.1))+.46*sm(t, kel('H05', 'Eksik')-.2, kel('H05', 'Eksik')+.6)*(1-sm(t, Z['H06'][0]-1., Z['H06'][0]))
    if kr > 0: k.kar = np.full(d.n, kr, np.float32); [k.kar.__setitem__((KN//5+IY-d.j0, i_+IX-d.i0), 0.) for i_ in (KN % 5, 9-KN % 5) if 0 <= KN//5+IY-d.j0 < d.n[0] and 0 <= i_+IX-d.i0 < d.n[1] and (i_ >= 5 or t > kel('H05', 'Dışarıda')-1.)]     # sözü edilen kuş ışıkta kalır
    if t > ta-.1: x, y, a, u = tuy_yol(t); al = sm(t, ta-.1, ta+.1)*(1-sm(u, .93, 1.)); al > 0 and (s_g.isik_kutle(U, x, y, 520, .55*al*sm(u, .02, .12), (255, 236, 190)), tuy(U, x-300*math.cos(a), y-300*math.sin(a), a, 1.55, 1., 1.)) if al > .3 else None; k.kar = sonme(d, t, x, y, u)
    return k
def sonme(d, t, x, y, u):                                                                # ışık tüyle birlikte küçülür: uzaktaki karolar önce söner
    R = 2700*(1-u)**1.25+330; r = np.hypot(d.X-x, (d.Y-y)*1.1)+260*d.R[..., 0]; g = np.clip((r-R)/300., 0, 1)*sm(u, .0, .05); return np.maximum(g*g*(3-2*g), sm(u, .93, 1.)).astype(np.float32)
def kiri_hep(c, t):                                                                      # sayımdan önce bile karoların kenarında duran parçalar; oyunda parlar
    g = sm(t, kel('H06', 'Otuz kuş')-.5, kel('H06', 'Otuz kuş')+1.2)
    if g <= 0: return
    im = kiri_im(); c.drawImage(im, X0, Y0, SO, skia.Paint(Alpha=int(255*g))); c.save(); c.translate(2*AYX-X0, Y0); c.scale(-1, 1); c.drawImage(im, 0, 0, SO, skia.Paint(Alpha=int(200*g))); c.restore()
def kiri_im(): return sprite('kiri', 1200, 1440, lambda c: (c.translate(-600, -720), [kiri(c, n, 1.) for n in range(30)]))
def buyuk_sahne(k, t, dn):                                                               # karolar arka yüzüne döner: büyük kuş
    d = k.d; bit = t > dn+1.6; B = k.c if bit else k.arka(); kon = KON(); gz = sm(t, kon+.05, kon+.6); kp = 1-sm(1-abs(t-kon-2.6)/.10, 0, 1); ta = TUYA(); sars = .10*math.exp(-max(0, t-ta)*3)*math.sin(max(0, t-ta)*9)*(t > ta); fl = .05*math.sin((t-dn-2.2)*2.1)*sm(t, dn+2., dn+2.6)*(1-sm(t, dn+5., dn+5.8))
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0-IX, j+d.j0-IY; ay = I >= 5; ii = 9-I if ay else I; n = J*5+ii if 0 <= ii < 5 and 0 <= J < 6 else None; o = (I+J) % 2
            if n is None: karo(B, d, j, i, kar((246, 232, 198), (238, 220, 180), o), 1.); continue
            if n != KN: karo(B, d, j, i, LAC if not ay else kar(LAC, SOL, .16), 1.)
            else: karo(B, d, j, i, (250, 250, 246), 1.)
            if not bit and n != KN: q = t-dn-.055*((ii*7+J*11) % 13); u = sm(q, 0, .5); d.don[j, i] = math.pi*u; d.egx[j, i] += .10*math.sin(max(0, q-.5)*12)*math.exp(-max(0, q-.5)*4)*(q > .5)
    for ay in (False, True):
        B.save(); B.translate(2*AYX-X0, Y0) if ay else B.translate(X0, Y0); ay and B.scale(-1, 1); e = skia.Rect.MakeXYWH(960, 240, 240, 240)
        if gz < 1: B.save(); B.clipRect(e); B.saveLayerAlpha(None, 34); bk.buyuk(B, t, fl); B.restore(); B.restore()                     # boyanmamış yüz: solgun izi durur
        if gz < 1: B.save(); B.clipRect(e, skia.ClipOp.kDifference); bk.buyuk(B, t, fl+sars*.5); B.restore()
        if gz > 0: B.save(); r = skia.Path(); r.addCircle(1080, 360, 175*gz+2); B.clipRect(e); B.clipPath(r, True); B.drawRect(e, dolgu(LAC)); bk.buyuk(B, t, fl+sars*.5); bk.goz(B, max(.03, gz*kp), t); B.restore()
        gz >= 1 and (bk.buyuk(B, t, fl+sars*.5), bk.goz(B, max(.03, kp), t)); ic_kus(B, t, sm(t, dn+.6, dn+1.6)*(1-.45*sm(t, dn+4., dn+6.))); B.restore()
    cerceve(B, 1.); f = t-dn-1.1
    if f > 0: dalga_kit(d, X0+1080, Y0+360, f, 1500, .16); d.guc = .9+.7*sm(1-abs(f-.8)/1., 0, 1)
    f = t-kon-.1
    if f > 0: dalga_kit(d, X0+1080, Y0+360, f, 1500, .22)
    yn = kel('H08', 'Aynaya'), kel('H08', 'Kendilerine')
    for q, x in ((yn[0]+.7, AYX+600), (yn[1]+.9, AYX-600)): dalga_kit(d, x, HY, t-q, 1400, .16)
# ------------------------------------------------------------------ son
def cam_isigi(im, t):                                                                    # siyah ekranın üstünden bir kez geçen yansıma: ekranın kendisi cam
    a = Z['H10'][0]-.55; q = (t-a)/3.4
    if not 0 < q < 1: return im
    h, w = im.shape[:2]; x = (np.arange(w)[None, :]/w*1920+np.arange(h)[:, None]/h*1080*.55); m = -500+3100*q; g = 21*np.exp(-((x-m)/150)**2)+13*np.exp(-((x-m-330)/34)**2); g = (g*math.sin(math.pi*q)**.7)[..., None]*np.array([.80, .90, 1.15]); return np.clip(im+g, 0, 255).astype(np.uint8)
def kare_son(t):                                                                         # karanlık; sonra tek karo yanar, yanında boş bir ayna karosu
    a = kel('H11', 'Onu')+.05; k = Kare(t, 120, 120, 1.55+.12*sm(t, a, a+8)); c, d = k.c, k.d; d.isx = .02*t; k.kar = np.ones(d.n, np.float32); u = t-a; v = t-a-1.5
    for j in range(d.n[0]):
        for i in range(d.n[1]):
            I, J = i+d.i0, j+d.j0
            if J == 0 and I in (0, 1): g = (sm(u, 0, .35) if I == 0 else sm(v, 0, .9)); k.kar[j, i] = 1-g; karo(c, d, j, i, AK if I == 0 else (214, 224, 236)); d.egx[j, i] += .12*math.sin((u if I == 0 else v)*9)*math.exp(-max(0, u if I == 0 else v)*2.4); 
    s = 1.30; w = sm(t, a+2.2, a+2.5); gz = s_e.goz1(t, .3)
    if u > -.1: kus(c, 'kuyruksallayan', 120, 120+100-s_e.ayak('kuyruksallayan', s), s, 1, egim=-.32, bas=-.12*sm(1-abs(t-a-2.9)/.2, 0, 1)-.12*sm(1-abs(t-a-3.4)/.2, 0, 1), bak=(.8*w+.2, 0), kuy=s_e.salla(t, 13)*(sm(u, .4, .7)), goz=gz, t=t); yazi(c, '30', 204, 54, 62, MER, sm(u, .3, .6))
    if v > 0:                                                                            # ayna karosu: içinden ışık geçer
        q = (v*.33) % 1.6; c.save(); c.clipRect(skia.Rect.MakeXYWH(242, 2, 236, 236)); [c.drawPath(yol([(240+300*(q-.3)+dx, 260), (240+300*(q-.3)+dx+w_, 260), (240+300*q+dx+w_+60, -20), (240+300*q+dx+60, -20)], True), dolgu((255, 255, 255), al)) for dx, w_, al in ((0, 60, .75), (78, 16, .5))]; c.restore(); c.drawRect(skia.Rect.MakeXYWH(250, 10, 220, 220), kalem(s_b.ALTIN, 9)); yazi(c, '31', 424, 66, 62, KOB, sm(t, a+3.2, a+3.7))
    return k

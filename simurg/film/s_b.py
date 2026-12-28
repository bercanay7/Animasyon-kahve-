"""B: kapı (A05), adın değişmesi (B01), aktar dükkânı (B02), sayfadan duvara (B03). Kapının nişleri rafların gözü olur; kuş sayfadan kalkıp duvara geçer."""
from ortak import *; from saat import *; import s_a, os
DX, DY = 960., 2560.; HW, HD = 240., 300.; ALTIN = (222, 170, 78); AHS = (150, 96, 60); TEN = (196, 146, 108); ISIK = (255, 246, 222)
KUC = (690., 1950.); KAY = -3360.                                                        # küçük kuşun C duvarındaki yeri; B duvarı C'den bu kadar yukarıda
def kemer(w, h1, h2, x=DX, y=DY): p = skia.Path(); p.moveTo(x-w, y); p.lineTo(x-w, y-h1); p.cubicTo(x-w, y-h1-(h2-h1)*.55, x-w*.42, y-h2+(h2-h1)*.22, x, y-h2); p.cubicTo(x+w*.42, y-h2+(h2-h1)*.22, x+w, y-h1-(h2-h1)*.55, x+w, y-h1); p.lineTo(x+w, y); p.close(); return p
SEK = [[(-44, 0), (-60, -12), (-62, -60), (-56, -120), (-64, -146), (-40, -164), (-38, -184)], [(-36, 0), (-58, -20), (-82, -72), (-76, -122), (-42, -152), (-34, -176)], [(-40, 0), (-66, -30), (-70, -74), (-44, -112), (-18, -138), (-16, -204)], [(-52, 0), (-56, -40), (-74, -92), (-66, -134), (-46, -152), (-46, -166)]]
RNK = [(AK, KOB, MER), (KOB, AK, TUR), (TUR, AK, KOB), (AK, ZUM, KOB), (MER, AK, KOB), (AK, TUR, MER)]
def kav_sekil(k): S = SEK[k % 4]; return yol(S+[(-x, y) for x, y in S[::-1]], True), S[-1]
def kav_cic(c, k, g=1.): _, mt, cc = RNK[k % 6]; y = -40; (lale(c, 0, y, -1.57, 62, cc, g) if k % 3 == 0 else karanfil(c, 0, y, -1.57, 74, cc, g) if k % 3 == 1 else gul(c, 0, -82, 36, cc, g))
def kavanoz(c, k, boya=1, cic=True):                                                     # dip (0,0); boya 0: kapı oyması
    p, (bx, by) = kav_sekil(k); g, mt, cc = RNK[k % 6] if boya else (kar(TUR, AK, .30), KOB, KOB); c.drawPath(p, dolgu(g)); c.save(); c.clipPath(p, True); [c.drawLine(-100, y, 100, y, kalem(mt, w)) for y, w in ((-10, 7), (-22, 2.5), (-138, 7), (-126, 2.5))]; c.restore(); c.drawPath(p, kalem(TAH, 3))
    kp = yol([(bx-8, by), (bx, by-16), (0, by-30), (-bx, by-16), (-bx+8, by)], True); c.drawPath(kp, dolgu(cc if boya else mt)); c.drawPath(kp, kalem(TAH, 3)); c.drawCircle(0, by-36, 9, dolgu(cc if boya else mt)); c.drawCircle(0, by-36, 9, kalem(TAH, 2.6)); cic and kav_cic(c, k)
def nis_im(k, boya, cic=True):
    def f(c):
        c.scale(2, 2); c.translate(-120, -150); c.drawRect(skia.Rect.MakeLTRB(0, 0, 240, 300), dolgu(kar(LAC, KOB, .25) if boya else TUR)); r = yol([(22, 274), (22, 90), (60, 40), (120, 18), (180, 40), (218, 90), (218, 274)], True)
        if boya: c.drawRect(skia.Rect.MakeLTRB(0, 0, 240, 26), dolgu((9, 19, 58), .55))
        else: c.drawPath(r, dolgu(kar(TUR, KOB, .55))); c.drawPath(r, kalem(AK, 3.5))
        c.save(); c.translate(120, 272); kavanoz(c, k, boya, cic); c.restore(); q = AHS if boya else KOB; c.drawRect(skia.Rect.MakeLTRB(0, 274, 240, 300), dolgu(q)); c.drawRect(skia.Rect.MakeLTRB(0, 274, 240, 300), kalem(TAH, 3)); c.drawRect(skia.Rect.MakeLTRB(-6, 0, 6, 274), dolgu(q)); c.drawRect(skia.Rect.MakeLTRB(234, 0, 246, 274), dolgu(q)); c.drawLine(6, 0, 6, 274, kalem(TAH, 3)); c.drawLine(234, 0, 234, 274, kalem(TAH, 3))
    return sprite(('nis', k, boya, cic), 480, 600, f)
def kno(i, r): return (abs(i*7+r*5+i*r*3)+(i < 0)) % 12
def nis(c, i, r, u, olc=1., cic=True): x, y, k = i*HW+120, DY-1500+r*HD+150, kno(i, r); u < 1 and bas(c, nis_im(k, 0), x, y, .5*olc); u > 0 and bas(c, nis_im(k, 1, cic), x, y, .5*olc, 1, u)
def kapi(c, ac, isik=1., u=0., t=0.):                                                    # ac 0 kapalı..1 açık
    ic = kemer(480, 900, 1500); dis = kemer(620, 930, 1680)
    if u < 1:
        a = 1-u; r = skia.Rect.MakeLTRB(DX-760, DY-1840, DX+760, DY+400); c.drawRect(r, dolgu(KOB, a)); c.drawRect(r, kalem(TUR, 26, a)); c.drawRect(skia.Rect.MakeLTRB(DX-730, DY-1810, DX+730, DY+400), kalem(AK, 5, a))
        for z in (-1, 1):                                                                # kemer üstü köşelikler: rumi dal ve gül
            if u < .5: gul(c, DX+z*560, DY-1560, 112, MER, 1-2*u); gul(c, DX+z*330, DY-1690, 66, AK, 1-2*u); [lale(c, DX+z*690, DY-140-260*i, -1.57, 78, (AK, MER)[i % 2], 1-2*u, ic=KOB) for i in range(5)]
        c.drawPath(dis, dolgu(AK, a)); c.drawPath(dis, kalem(TAH, 7, a)); c.drawPath(kemer(560, 915, 1600), dolgu(TUR, a)); c.drawPath(kemer(560, 915, 1600), kalem(TAH, 5, a))
        if ac > 0: g = skia.GradientShader.MakeRadial(skia.Point(DX, DY-620), 1000, [renk(kar(GEC, ISIK, isik)), renk(kar(GEC, (246, 214, 150), isik))]); c.drawPath(ic, skia.Paint(Shader=g, AntiAlias=True))
    c.save(); u < 1 and c.clipPath(ic, True)
    for z in (-1, 1):
        q = max(.10, math.cos(ac*1.42)); c.save(); c.translate(DX+z*480, 0); c.scale(q, 1); c.translate(-(DX+z*480), 0)
        for r in range(5):
            for i in ((2, 3) if z < 0 else (4, 5)): nis(c, i, r, u)
        if ac > 0: c.drawRect(skia.Rect.MakeLTRB(DX+min(0, z*480), DY-1500, DX+max(0, z*480), DY), dolgu(LAC, .45*ac))
        u < 1 and c.drawRect(skia.Rect.MakeLTRB(DX+min(0, z*480), DY-1500, DX+max(0, z*480), DY), kalem(TAH, 7, 1-u)); c.restore()
    c.restore(); u < 1 and c.drawPath(ic, kalem(TAH, 8, 1-u))
F_ = {}
def fnt(b):
    if b not in F_: F_[b] = skia.Font(skia.Typeface.MakeFromFile(os.path.join(YER, '..', '..', 'don-kisot', 'film', 'font', 'EBGaramond_500Medium.ttf')), b); F_[b].setEdging(skia.Font.Edging.kAntiAlias)
    return F_[b]
def dizi(s, b, ar=.09): f = fnt(b); G = [f.measureText(h) if h != ' ' else b*.22 for h in s]; return _dizi(s, G, -(sum(G)+b*ar*(len(s)-1))/2, b*ar)   # harf ortaları
def _dizi(s, G, x, ek):
    o = []
    for h, g in zip(s, G):
        if h != ' ': o.append(x+g/2)
        x += g+ek
    return o
HB = 400; W1, W2, W3 = 'SİMURG', 'SİMURG U ANKA', 'ZÜMRÜDÜANKA'; ESL = (0, 1, 2, 4, 3, 5, 6, 7, 8, 9, 10); C1 = 'SİMURGUANKA'
def ad(c, t):                                                                            # harfler kendi yerinde döner, yer değiştirir
    P1, P2, P3 = dizi(W1, HB), dizi(W2, HB), dizi(W3, HB); f = fnt(HB); t1 = Z['A05'][1]+.15; t2 = kel('B01', 'Eskiler'); tu = kel('B01', 'Simurg u'); t3 = kel('B01', 'Söylene'); t4 = Z['B01'][1]; ts = kel('B01', 'Simurg.')
    for j in range(11):
        e = sm(t, tu-.25, tu+.55); g = sm(t, t1+.09*j, t1+.09*j+.45) if j < 6 else sm(t, tu+.30+.10*(j-6), tu+.70+.10*(j-6)); v = sm(t, t3+.25+.16*j, t3+.85+.16*j); k = ESL[j]
        if g <= 0: continue
        x = (P1[j]+(P2[j]-P1[j])*e if j < 6 else P2[j]); x += (P3[k]-x)*v; h = C1[j] if v < .5 else W3[k]; y = 660-26*sm(1-abs(t-ts-.05*j)/.22, 0, 1)*(j < 6)-24*math.sin(max(0, t-t3)*7+j*.8)*sm(t, t3, t3+.3)*(1-sm(t, t4-.5, t4+.1)); (j == 3) and (y := y-150*math.sin(math.pi*v)); (j == 4) and (y := y+110*math.sin(math.pi*v))
        q = abs(math.cos(math.pi*v)) if h != C1[j] or v < .5 and C1[j] != W3[k] else 1.; c.save(); c.translate(DX+x, y); c.scale(max(.02, q)*(.3+.7*g), 1); c.drawString(h, -f.measureText(h)/2, 0, f, dolgu(AK, g)); c.restore()
def nisabur(c, u):                                                                       # raftaki pencere: kerpiç evler, serviler, dağ (kubbe, kule yok)
    if u <= 0: return
    x0, y0 = 480., DY-1500; c.saveLayerAlpha(None, int(255*u)); r = skia.Rect.MakeLTRB(x0+4, y0+4, x0+476, y0+598); c.save(); c.clipRect(r, True); c.drawRect(r, dolgu(kar(TUR, AK, .45))); c.drawCircle(x0+350, y0+130, 46, dolgu(ALTIN)); s_a.dag(c, x0+130, y0+430, 420, 260, SOL, AK); s_a.dag(c, x0+390, y0+440, 400, 190, KOB, SOL)
    for i, (x, w, h, col) in enumerate(((20, 110, 130, KUM), (120, 96, 176, kar(KUM, AHS, .22)), (208, 120, 120, kar(KUM, AK, .35)), (318, 92, 160, KUM), (398, 110, 116, kar(KUM, AHS, .3)))):
        q = skia.Rect.MakeLTRB(x0+x, y0+500-h, x0+x+w, y0+520); c.drawRect(q, dolgu(col)); c.drawRect(q, kalem(TAH, 3)); c.drawRect(skia.Rect.MakeLTRB(x0+x-5, y0+488-h, x0+x+w+5, y0+504-h), dolgu(kar(col, TAH, .18))); [c.drawRect(skia.Rect.MakeXYWH(x0+x+16+j*(w-46), y0+530-h, 14, 24), dolgu(LAC)) for j in range(2)]
    for x, h in ((112, 200), (306, 230), (452, 180)): p = yol([(x0+x, y0+512), (x0+x-20, y0+470), (x0+x-15, y0+512-h*.6), (x0+x, y0+512-h), (x0+x+15, y0+512-h*.6), (x0+x+20, y0+470)], True); c.drawPath(p, dolgu(ZUM)); c.drawPath(p, kalem(TAH, 3))
    b = skia.Rect.MakeLTRB(x0+4, y0+508, x0+476, y0+598); c.drawRect(b, dolgu(KOB)); c.drawRect(b, kalem(TAH, 3)); yazi(c, 'NİŞABUR', x0+240, y0+577, 72); c.restore(); c.drawRect(r, kalem(AHS, 14)); c.drawRect(skia.Rect.MakeLTRB(x0-3, y0-3, x0+483, y0+600), kalem(TAH, 3)); c.restore()
def aktar_kavanoz(c, u, t):                                                              # iki gözlük büyük kavanoz: AKTAR → ATTAR
    if u <= 0: return
    x0, y0 = -240., DY-1500+600; c.saveLayerAlpha(None, int(255*u)); c.drawRect(skia.Rect.MakeLTRB(x0+3, y0, x0+477, y0+274), dolgu(kar(LAC, KOB, .25))); c.save(); c.translate(x0+240, y0+273); p = yol([(-150, 0), (-196, -30), (-206, -120), (-180, -190), (-120, -216), (-116, -232), (116, -232), (120, -216), (180, -190), (206, -120), (196, -30), (150, 0)], True); c.drawPath(p, dolgu(AK)); c.save(); c.clipPath(p, True)
    [c.drawLine(-230, y, 230, y, kalem(KOB, w)) for y, w in ((-14, 12), (-192, 10), (-30, 3), (-178, 3))]; c.restore(); c.drawPath(p, kalem(TAH, 4)); k = yol([(-126, -230), (-110, -256), (0, -272), (110, -256), (126, -230)], True); c.drawPath(k, dolgu(MER)); c.drawPath(k, kalem(TAH, 4))
    v = sm(t, kel('B02', 'Attar')-.35, kel('B02', 'Attar')+.15); f = fnt(100); X = dizi('AKTAR', 100, .05); X2 = dizi('ATTAR', 100, .05)
    for j, h in enumerate('AKTAR'): q = 1.; h = ('T' if v >= .5 else 'K') if j == 1 else h; q = max(.03, abs(math.cos(math.pi*v))) if j == 1 else 1.; c.save(); c.translate(X[j]+(X2[j]-X[j])*v, -72); c.scale(q, 1); c.drawString(h, -f.measureText(h)/2, 0, f, dolgu(MER if j == 1 and v > 0 else KOB)); c.restore()
    c.restore(); c.drawRect(skia.Rect.MakeLTRB(x0, y0+274, x0+480, y0+300), dolgu(AHS)); c.drawRect(skia.Rect.MakeLTRB(x0, y0+274, x0+480, y0+300), kalem(TAH, 3)); c.restore()
SAY = (1330., 1800., 1890., 2500.)                                                       # sayfa
def satir(i, g): x0, y0, x1, _ = SAY; y = y0+92+i*34; X = np.linspace(x0+70, x1-70, 60); X = X[:max(2, int(60*g))]; return [(float(x), y+7*math.sin(x*.16+i*2)+4*math.sin(x*.41+i)) for x in X]
def murekkep(u): m = 1-u; L = (.2126, .7152, .0722); M = []; [M.extend([(1-m)*(1 if a == b else 0)+m*L[b]*.9 for b in range(3)]+[0, m*o]) for a, o in enumerate((.16, .13, .10))]; return skia.Paint(ColorFilter=skia.ColorFilters.Matrix(M+[0, 0, 0, 1, 0]))
def kalkis(): return kel('B03', 'çini duvarında')-.55
def konus(): return kel('B03', 'Çininin')-.15
def kucuk_b(c, t):                                                                       # sayfadaki kuş: mürekkep → kanat → duvar
    a, b = kalkis(), konus(); P0 = (1600., 2300.); P1 = (KUC[0], KUC[1]+KAY); u = max(0., min(1., (t-a)/(b-a))); g = sm(t, kel('B02', 'ama kuşlarla'), kel('B02', 'ama kuşlarla')+1.2); ren = sm(u, .05, .6)
    if g <= 0: return
    e = sm(u); x = P0[0]+(P1[0]-P0[0])*e+260*math.sin(math.pi*e); y = P0[1]+(P1[1]-P0[1])*e-160*math.sin(math.pi*e); s = 1.9+(2.0-1.9)*e; c.saveLayer(None, murekkep(ren)) if ren < 1 else c.save()
    if g < 1: c.clipRect(skia.Rect.MakeLTRB(P0[0]-300, P0[1]-300, P0[0]-220+480*g, P0[1]+300))
    if 0 < u < 1: pz, yk = ucus(t*3.4); kus(c, 'kuyruksallayan', x, y+yk, s, -1, egim=-.3, bacak=u < .12 or u > .9, t=t, **pz)
    else: kus(c, 'kuyruksallayan', x, y+7*(1-yayl(t, b, .4))*(u >= 1), s, -1, egim=-.30, kuy=.30*max(0, math.sin(t*13))*(math.sin(t*1.9) > -.2)*(u >= 1 or t > a-.5), goz=1 if u >= 1 or t > a-.4 else 1, bak=(1, 0), t=t, **(kapan((t-b)/.2, ucus(b*3.4)[0]) if u >= 1 and t < b+.2 else {}))
    c.restore()
def attar(c, t):                                                                         # arkadan; sarık, kaftan, kamış kalem
    ya = kel('B02', 'bir aktar'); g = max(0., t-ya+1.2)/.62; i = min(9, int(g)); f = min(1., (g-i)/.76) if i < 9 else 1.; x0, y0, x1, y1 = SAY; dr = sm(t, kel('B02', 'ama kuşlarla')+1.1, kel('B02', 'ama kuşlarla')+1.7)
    m = skia.Rect.MakeLTRB(1180, 2440, 2760, 3400); c.drawRect(m, dolgu(AHS)); c.drawRect(m, kalem(TAH, 5)); c.drawRect(skia.Rect.MakeLTRB(1160, 2420, 2780, 2470), dolgu(kar(AHS, KUM, .25))); c.drawRect(skia.Rect.MakeLTRB(1160, 2420, 2780, 2470), kalem(TAH, 5))
    r = skia.Rect.MakeLTRB(*SAY); c.drawRect(skia.Rect.MakeLTRB(x0+14, y0+14, x1+14, y1+14), dolgu(TAH, .35)); c.drawRect(r, dolgu((246, 238, 214))); c.drawRect(skia.Rect.MakeLTRB(x0+26, y0+26, x1-26, y1-26), kalem(ALTIN, 6)); c.drawRect(r, kalem(TAH, 5)); [c.drawPath(yol(satir(j, 1. if j < i else f)), kalem(TAH, 5.5)) for j in range(min(i+1, 9))]
    if i < 8 and g-i > .76: p_ = satir(i, 1.)[-1]; q_ = satir(i+1, 0.)[0]; r_ = sm((g-i-.76)/.24); uc = (p_[0]+(q_[0]-p_[0])*r_, p_[1]+(q_[1]-p_[1])*r_-40*math.sin(math.pi*r_))     # kalem satır başına döner
    else: uc = satir(i, f)[-1] if i < 9 else (1500+230*sm(t, kel('B02', 'ama kuşlarla'), kel('B02', 'ama kuşlarla')+1.2), 2230+90*math.sin(t*5)*(1-dr)); uc = (uc[0]+(1240-uc[0])*dr, uc[1]+(2560-uc[1])*dr)
    c.save(); s = 6*math.sin(t*1.2)
    # hokka
    h = yol([(1990, 2420), (1976, 2380), (1990, 2340), (2050, 2340), (2064, 2380), (2050, 2420)], True); c.drawPath(h, dolgu(KOB)); c.drawPath(h, kalem(TAH, 4)); gul(c, 2020, 2382, 24, AK)
    B = yol([(420, 3300), (452, 2700), (520, 2420), (650, 2270), (800, 2215+s*.4), (960, 2215+s*.4), (1110, 2270), (1240, 2420), (1310, 2700), (1340, 3300)], True); c.drawPath(B, dolgu(KOB)); c.save(); c.clipPath(B, True)
    for q in range(5):
        for w in range(5): X = 470+w*210+(105 if q % 2 else 0); Y = 2330+q*170; (gul(c, X, Y, 44, (AK, MER)[(q+w) % 2]), yaprak(c, X+50, Y+20, .7, 74, 20, TUR, None, .3), yaprak(c, X-50, Y-14, 3.7, 74, 20, TUR, None, .3))
    c.restore(); c.drawPath(B, kalem(TAH, 7)); c.drawPath(yol([(800, 2215+s*.4), (880, 2262+s*.4), (960, 2215+s*.4)]), kalem(ALTIN, 16)); [c.drawPath(yol(P), kalem(TAH, 4)) for P in ([(600, 2400), (590, 2560), (610, 2760)], [(1160, 2400), (1172, 2560), (1150, 2760)])]
    n = skia.Rect.MakeLTRB(826, 2110, 934, 2250); c.drawRect(n, dolgu(TEN)); c.drawLine(826, 2130, 826, 2222, kalem(TAH, 5)); c.drawLine(934, 2130, 934, 2222, kalem(TAH, 5)); c.save(); c.translate(880, 2050+s); c.rotate(3*math.sin(t*.7)+(6 if t > ya else 0)); [(c.drawOval(skia.Rect.MakeXYWH(z*112-16, 6, 32, 56), dolgu(TEN)), c.drawOval(skia.Rect.MakeXYWH(z*112-16, 6, 32, 56), kalem(TAH, 4))) for z in (-1, 1)]
    sc = yol([(-104, 20), (-92, 92), (-40, 118), (40, 118), (92, 92), (104, 20)], True); c.drawPath(sc, dolgu((150, 146, 140))); c.drawPath(sc, kalem(TAH, 4)); q = yol([(-150, 10), (-168, -50), (-120, -128), (-20, -160), (90, -140), (160, -70), (152, 6), (80, 44), (-70, 46)], True); c.drawPath(q, dolgu(AK)); c.save(); c.clipPath(q, True)
    for k in range(6): c.drawPath(yol([(-190, -96+34*k), (-40, -60+34*k-10*k), (190, -150+34*k)]), kalem(SOL, 6))
    c.restore(); c.drawPath(q, kalem(TAH, 6)); kt = yol([(-30, 30), (18, 34), (26, 150), (10, 262), (-34, 258), (-22, 150)], True); c.drawPath(kt, dolgu(AK)); c.drawPath(kt, kalem(TAH, 5)); c.drawLine(-2, 60, -10, 236, kalem(SOL, 5)); c.restore()
    om, dr_, bl = (1130., 2400.), (1250., 2620.), (uc[0]-66, uc[1]+110); KP = np.array([((1-v)**2*om[0]+2*(1-v)*v*(dr_[0]+70)+v*v*bl[0], (1-v)**2*om[1]+2*(1-v)*v*(dr_[1]+150)+v*v*bl[1]) for v in np.linspace(0, 1, 26)]); KW = np.interp(np.linspace(0, 1, 26), [0, .35, .75, 1], [168, 196, 172, 146])
    serit(c, KP, KW+14, TAH); serit(c, KP, KW, KOB); [(gul(c, *KP[q_i], 34, (MER, AK)[q_n % 2]), yaprak(c, KP[q_i][0]+36, KP[q_i][1]+18, .5, 56, 16, TUR, None, .3), yaprak(c, KP[q_i][0]-34, KP[q_i][1]-14, 3.5, 56, 16, TUR, None, .3)) for q_n, q_i in enumerate((6, 13, 20))]; [c.drawPath(yol([tuple(KP[q_i]+(-30, 74)), tuple(KP[q_i]+(6, 40)), tuple(KP[q_i]+(20, 0))]), kalem(TAH, 4)) for q_i in (9, 11)]; a = math.atan2(bl[1]-dr_[1], bl[0]-dr_[0]); c.save(); c.translate(*bl); c.rotate(math.degrees(a)); c.drawRect(skia.Rect.MakeLTRB(-22, -74, 14, 74), dolgu(ALTIN)); c.drawRect(skia.Rect.MakeLTRB(-22, -74, 14, 74), kalem(TAH, 5)); c.restore()
    c.drawLine(uc[0], uc[1], uc[0]+120, uc[1]+150, kalem(TAH, 15)); c.drawLine(uc[0]+4, uc[1]+5, uc[0]+118, uc[1]+148, kalem(ALTIN, 8)); hx, hy = uc[0]+18, uc[1]+72; E = yol([(hx-74, hy+44), (hx-60, hy-8), (hx-8, hy-34), (hx+44, hy-22), (hx+62, hy+20), (hx+30, hy+70), (hx-30, hy+84)], True); c.drawPath(E, dolgu(TEN)); c.drawPath(E, kalem(TAH, 5)); [c.drawPath(yol([(hx+48-9*k, hy-14+24*k), (hx+6-6*k, hy-6+24*k), (hx-14, hy+8+22*k)]), kalem(TAH, 4)) for k in range(3)]; c.restore()
KONAN = [(1, 1, 'bulbul', 0.), (-1, 1, 'serce', .5), (6, 1, 'kirlangic', .25), (5, 0, 'guvercin', .8), (1, 3, 'papagan', .65), (7, 2, 'saksagan', 1.0), (8, 0, 'karga', .95), (4, 2, 'turac', .4)]
def raf_kuslari(c, t):                                                                   # kavanozdaki çiçek kuş olup kapağa konar
    t0 = kel('B02', 'ama kuşlarla')-.35
    for i, r, tr, g in KONAN:
        q = t-t0-g*1.3; x = i*HW+120; k = kno(i, r); y = DY-1500+r*HD+272; c.save(); c.translate(x, y); kav_cic(c, k, 1-sm(q, 0, .35)); c.restore()
        if q > .1: ty = y+kav_sekil(k)[1][1]-44; s = .98; by = ty-bacak(tr, s); u = min(1., (q-.1)/.75); e = yay(u); X = x+70*math.sin(math.pi*e); Y = y-82+(by-(y-82))*e; pz, yk = ucus(t*3.6+i*.3); kus(c, tr, X, Y+yk*.6*(1-u)+6*(1-yayl(q, .85, .4))*(u >= 1), s*(.25+.75*e), 1 if (i+r) % 2 else -1, egim=-.3, t=t+i, gaga=.6*abs(math.sin(t*10+i)) if u >= 1 and math.sin(t*2.2+i*1.7) > .1 else 0, **(pz if u < 1 else kapan((q-.85)/.2, pz) if q < 1.05 else {}))
def bacak(tr, s): return (TUR_[tr]['H']*.34+TUR_[tr]['bc'])*s*.95
def koku(c, t):                                                                          # koku satardı: kapaklardan kıvrılan çiçekli dallar
    t0 = kel('B02', 'İlaç')-.1; t1 = kel('B02', 'Adı da')
    for n, (i, r, d_) in enumerate(((2, 3, 0.), (3, 2, .5), (4, 3, .95), (1, 2, 1.2))):
        g = sm(t, t0+d_, t0+d_+1.3); al = 1-sm(t, t1+.6, t1+1.6)
        if g <= 0 or al <= 0: continue
        x = i*HW+120; y = DY-1500+r*HD+272+kav_sekil(kno(i, r))[1][1]-46; v = np.linspace(0, 1, 40); P = [(x+(46*math.sin(w*9+t*1.1+n)*w+20*w), y-300*w) for w in v[:max(2, int(40*g))]]; c.drawPath(yol(P[::2]+[P[-1]]), kalem(ALTIN, 6, al)); [yildiz(c, *P[m], 15-m*.12, (AK, MER, SOL)[(m//6+n) % 3], al) for m in range(6, len(P), 6)]
def kamB():
    b2, b3 = Z['B02'][0], Z['B03'][0]; b1 = Z['B01'][0]; return [(b1-1.2, b1+1.0, 960, 1110, .47), (b2-.5, b2+1.5, 760, 1430, 1.30), (kel('B02', 'bir aktar')-.7, kel('B02', 'bir aktar')+.9, 1190, 2150, .92), (kel('B02', 'İlaç')-.3, kel('B02', 'İlaç')+1., 760, 1900, 1.02), (kel('B02', 'Adı da')-.5, kel('B02', 'Adı da')+.6, 20, 1800, 1.75), (kel('B02', 'Kitabı')-.3, kel('B02', 'Kitabı')+1.4, 1010, 1830, .82), (b3-.5, b3+.9, 1560, 2140, 1.22), (kalkis()-.05, konus()+.1, 960, 1490+KAY, .435), (kel('B03', 'üstünde')-1.5, kel('B03', 'üstünde')+.3, KUC[0]-20, KUC[1]+KAY-60, 1.7), (kel('B03', 'Ustalar')-.35, kel('B03', 'Ustalar')+.75, 960, 1490+KAY, .435)]
def kare_b(t):
    a5 = Z['A05'][0]; b2 = Z['B02'][0]; cx, cy, z = kam(t, (960+20*math.sin(t*.4), 1490, .435), kamB()); son = sm(t, konus()-.6, konus()+.1); cx += 20*math.sin(t*.4)*son*(1-0) if t > kalkis() else 0; k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t; ic = t < b2+1.7; ka = sm(t, a5-1.4, a5-.2)
    if ic:
        for j in range(d.n[0]):                                                          # gece kenarlardan kapıya kapanır
            for i in range(d.n[1]): rr = math.hypot(d.X[j, i]-DX, (d.Y[j, i]-1700)*1.3); g = sm(t, a5-1.5+.9*(1-min(1, rr/2300))+.12*d.R[j, i, 0], a5-1.1+.9*(1-min(1, rr/2300))+.12*d.R[j, i, 0]); g > 0 and karo(c, d, j, i, GEC if (i+d.i0+j+d.j0) % 2 else kar(GEC, LAC, .35), g)
        t < a5+.6 and s_a.son_ucanlar(c, t)                                               # A'dan gökte kalanlar
        kg = sm(t, a5-.9, a5-.1); ac = .62*sm(t, a5-.35, a5+.9)*(1-sm(t, kel('A05', 'Ama')+.5, Z['A05'][1]+.1)); isik = 1-.72*sm(t, kel('A05', 'Ama')-.1, Z['A05'][1]); u = sm(t, b2-.1, b2+1.0)
        [yildiz(c, x, y, r, a=.7*kg*(1-u)*(.5+.5*math.sin(t*1.5+f))) for x, y, r, f in [(-1100+i*331 % 4200, 300+(i*577) % 2200, 9+i % 6, i) for i in range(40)] if not (120 < x < 1800 and y > 640) and not (-700 < x < 2700 and y < 780)]
        if ac > 0: c.drawOval(skia.Rect.MakeLTRB(DX-1000*ac-200, DY-1750, DX+1000*ac+200, DY+300), skia.Paint(Color=renk(ISIK, .34*isik*ac), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 150), AntiAlias=True))
        if kg > 0: c.saveLayerAlpha(None, int(255*kg)) if kg < 1 else c.save(); kapi(c, ac, isik, u, t); c.restore()
        for n in range(9):                                                               # kapıya ulaşanlar
            q = (t-a5+1.1-.24*n)/2.0
            if 0 < q < 1: e = sm(q); sx, sy = (-900 if n % 2 else 2900), 700+230*(n % 5); X = sx+(DX-sx)*e+0*n; Y = sy+(DY-640-sy)*e-240*math.sin(math.pi*e); bas(c, ucan(s_a.TURL[(n*5+2) % len(s_a.TURL)], t*2.7+n*.31), X, Y, 1.9-1.25*e, 1 if n % 2 else -1, 1-sm(q, .86, 1.))
        tq = (t-Z['B01'][0]+.9)/(b2-Z['B01'][0]+.6)                                     # adı aranan kuşun tüyü, harflerin arkasından iner
        if 0 < tq < 1: s_a.tuy(c, 960+760*math.sin(tq*9.4+.6)*(1-.45*tq), -330+2500*tq-90*abs(math.sin(tq*9.4+.6)), -.35+.75*math.cos(tq*9.4+.6), 1.9, sm(tq, 0, .06)*(1-sm(tq, .90, 1.)))
        ga_ = 1-sm(t, b2-.55, b2-.10)
        if ga_ > 0: c.saveLayerAlpha(None, int(255*ga_)) if ga_ < 1 else c.save(); ad(c, t); c.restore()
    if t > b2-.1:                                                                        # raflar kapıdan dışa doğru açılır
        kc = kel('B02', 'ama kuşlarla')-.35; bos = {(i, r) for i, r, _, _ in KONAN}
        for r in range(-1, 6):
            for i in range(-6, 14):
                x, y = i*HW+120, DY-1500+r*HD+150
                if abs(x-cx) > 960/z+200 or abs(y-cy) > 540/z+220: continue
                kp = 2 <= i <= 5 and 0 <= r <= 4; g = 1. if kp and not ic else sm(t, b2+.25+math.hypot(x-DX, y-1800)/1900, b2+.65+math.hypot(x-DX, y-1800)/1900)
                if g > 0 and not (kp and ic): nis(c, i, r, 1., .4+.6*g if g < 1 else 1., (i, r) not in bos)
        y = DY-1500-HD; q = sm(t, b2+1., b2+1.5); q > 0 and y > cy-540/z-80 and (c.drawRect(skia.Rect.MakeLTRB(-1500, y-46, 3400, y+4), dolgu(AHS, q)), c.drawRect(skia.Rect.MakeLTRB(-1500, y-46, 3400, y+4), kalem(TAH, 5, q)))
        nisabur(c, sm(t, b2+.35, b2+1.0)); aktar_kavanoz(c, sm(t, b2+1.6, b2+2.0), t); t > b2+1.3 and (raf_kuslari(c, t), koku(c, t), attar(c, t)) if cy > -900 else None
    kucuk_b(c, t); kn = konus()                                                          # duvar: mat gelir, sır kuştan yayılır
    if t > kalkis():
        X, Y = KUC[0], KUC[1]+KAY; R = np.hypot(d.X-X, d.Y-Y); sr = kel('B03', 'üstünde'); m = sm(t, kalkis(), kn); s_ = np.clip((t-sr-R/1500)/.6, 0, 1); d.sir[:] = np.where(d.Y < 700, 1-m*(1-(.06+.94*s_*s_*(3-2*s_))), 1.); dalga(d, X, Y, t-sr, 1500, 260, .20); d.isx += .62*sm(t, kel('B03', 'Ustalar')-.2, Z['B03'][1]+.5); d.guc = .9+.5*sm(1-abs(t-kel('B03', 'Ustalar')-.9)/1.2, 0, 1)
        g = sm(t, kel('B03', 'Ustalar'), kel('B03', 'Ustalar')+.5)*(1-sm(t, Z['B03'][1]+.3, Z['B03'][1]+.8)); g > 0 and yazi(c, 'SIR', 960, 1590+KAY, 620, KOB, g)
    return k

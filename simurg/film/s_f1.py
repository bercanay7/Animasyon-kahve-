"""F01-F04: ay kemer olur, yedi kemer iç içe; Arayış (yükler dökülür), Aşk (lale alevleri, sır), Bilgi (dallar kopup bağlanır)."""
from ortak import *; from saat import *; from s_a import TURL, dag; from s_c import tac; from s_b import kemer, kavanoz
import s_e, s_f0, s_d
KUMR = (232, 208, 160); VR = [KUMR, MER, TUR, SOL, KOB, LAC, (255, 226, 150)]             # yedi vadinin rengi; en içtekinde ışık
AX, AY_, AR = s_f0.AY
def T10(): return Z['F01'][1]+1.75                                                       # birinci kemerden içeri
GW = (1180., 1400., 2250.); ZK = .42                                                     # kapıların boyu; duvarın yakınlığı
def olcek(i, c, e): return 1/max(.02, 1+.42*i-c+e*i)                                      # i: 0 en yakın kemer .. 6 en uzak
def kem(s, da=0.): return kemer(GW[0]*s-da, GW[1]*s-da*.6, GW[2]*s-da*1.35, AX, AY_+GW[2]*s*.46)
_VD = [(0, 1035), (150, 985), (300, 800), (520, 690), (620, 450), (880, 330), (980, 60), (1290, -130), (1420, -450), (1790, -680), (2050, -1080), (2560, -1500)]
def vadi(s, i=0, da=0.):                                                                 # iki yamacın arası: üstü göğe açık, dibi sivri
    k = lambda m: 1+.09*math.sin(i*2.1+m*1.7); sag = [(AX+max(0, x*s*k(m)-da*.75), AY_+y*s-da*(1.3 if m == 0 else .8)) for m, (x, y) in enumerate(_VD)]; sol = [(AX-max(0, x*s*k(m+5)-da*.75), AY_+y*s-da*.8) for m, (x, y) in enumerate(_VD)][:0:-1]
    p = yol(sol+sag); T_ = AY_-max(4600, 4600*s); p.lineTo(sag[-1][0]+4700*s, T_); p.lineTo(sol[0][0]-4700*s, T_); p.close(); return p
def ay_kemer(u):                                                                         # ay daireden sivri kemere
    n = 72; a = np.linspace(0, 2*math.pi, n, endpoint=False)-math.pi/2; C = np.stack([AX+AR*np.cos(a), AY_+AR*np.sin(a)], 1); m = skia.PathMeasure(kem(olcek(6, 0, 0)), True); L = m.getLength(); Q = np.array([(lambda v: (v.x(), v.y()))(m.getPosTan(L*i/n)[0]) for i in range(n)]); Q = np.roll(Q, -int(np.argmin(Q[:, 1])), 0); r = skia.Path(); r.addPoly([skia.Point(*v) for v in (C*(1-u)+Q*u)], True); return r
def kemerler(c, t, cc, e, acilis=None, orta=(None, None), a=1.):
    for i in range(7):
        s = olcek(i, cc, e); g, q = (1., 1.) if acilis is None else acilis(i)
        if q <= 0: continue
        if s > 6: c.drawRect(skia.Rect.MakeLTRB(AX-4000, AY_-3000, AX+4000, AY_+3000), dolgu(VR[i], q)); continue
        s *= .72+.28*g; q *= a; k_ = min(3., s/.6); c.save()
        if orta[0] is not None: c.translate(orta[0]-AX, orta[1]-AY_); c.translate(AX, AY_); c.scale(orta[2], orta[2]); c.translate(-AX, -AY_)
        c.drawPath(vadi(s, i), dolgu(VR[i], q)); c.drawPath(vadi(s, i), kalem(TAH, 11*k_, q)); i < 6 and [c.drawPath(vadi(s, i, w_*s+8), kalem(AK if i != 3 else KOB, h_*k_, q)) for w_, h_ in ((60, 8), (120, 4))]
        c.restore()
def kare_f1(t):
    a, b = Z['F01']; t0 = T10(); cx, cy, z = kam(t, (AX, AY_, .62), [(a-1.2, a+.8, AX, AY_, ZK)]); k = Kare(t, cx, cy, z); c, d = k.c, k.d; d.isx = .02*t
    for j in range(d.n[0]):
        for i in range(d.n[1]): karo(c, d, j, i, GEC if (i+d.i0+j+d.j0) % 2 else kar(GEC, LAC, .35))
    for i in range(110): x, y = AX-2700+(i*911) % 5400, AY_-1600+(i*577) % 3200; yildiz(c, x, y, 11+i % 5*3, a=(.45+.45*math.sin(t*1.4+i))*sm(t, a-1.5, a-.7))
    u = sm(t, a-1.5, a-.3); cc = .985*sm(t, b-.35, t0+.1)**1.25; e = 1.9*sm(t, b-.35, t0+.1)
    ay_s = 1-.70*sm(t, a-1.35, a-.25); ay_y = AY_-620*sm(t, a-1.35, a+.1); ay_x = AX+330*sm(t, a-1.35, a+.1); ay_a = 1-sm(t, a+.4, a+1.1)
    def ay_ciz(): c.drawCircle(ay_x, ay_y, AR*ay_s, dolgu((250, 244, 222), ay_a)); c.drawCircle(ay_x, ay_y, AR*ay_s, kalem(SOL, 20*ay_s, ay_a)); [c.drawCircle(ay_x+dx*AR*ay_s, ay_y+dy*AR*ay_s, q*AR*ay_s, dolgu((222, 214, 190), .7*ay_a)) for dx, dy, q in ((-.36, -.28, .19), (.30, .22, .26), (.18, -.50, .10), (-.44, .40, .11), (.52, -.22, .08))]
    if t > a-1.0: kemerler(c, t, cc, e, lambda i: (yayl(t, a-.5+.27*(5-i)-(.18 if i == 6 else 0), .5), sm(t, a-.5+.27*(5-i)-(.18 if i == 6 else 0), a-.3+.27*(5-i))))
    ay_ciz()
    for i in range(26):                                                                  # kuşlar kapıya doğru akar
        q = (t-a+.6-.11*i)/2.7
        if 0 < q < 1: h = (i*37 % 19)/19.; yn = 1 if i % 4 else -1; X = AX-(2700-200*(i % 3))*(1-q)**1.2*yn; Y = AY_+1000*(h-.35)*(1-q)+150*math.sin(q*6+i)*(1-q); bas(c, ucan(TURL[(i*7+1) % len(TURL)], t*2.7+i*.31), X, Y, 1.35-1.0*q, yn, 1-sm(q, .85, 1.))
    kq = (t-a-.8)/3.2; kq > 0 and kucuk_f(c, t, AX-1900*(1-yay(kq)), AY_+500-260*yay(kq), 2.3+.6*sm(t, b, t0)); return k
# ------------------------------------------------------------------ Arayış
ZY = 860.; HIZ = 430.; X0 = 0.
def yurx(t): return X0+HIZ*(t-T10())                                                      # kamera kuşlarla birlikte ilerler
def ATES(): return yurx(Z['F03'][0]-1.4)+900                                              # lale tarlasının başı
_r = np.random.default_rng(31)
YUK = ['gul', 'inci', 'sandik', 'tac', 'kavanoz', 'kese', 'inci', 'tac', 'gul', 'kavanoz', 'kese', 'gul']
KUSL = [('kirlangic', -900, 330, 1.75, 'gul', 1), ('bulbul', -560, 500, 1.75, 'gul', 1), ('papagan', -300, 290, 1.7, 'kese', 1), ('baykusl', 330, 480, 1.6, 'sandik', 0), ('guvercin', 640, 250, 1.6, 'inci', 1), ('tavus', 930, 430, 1.4, 'tac', 0), ('karga', -860, 610, 1.6, 'inci', 1), ('keklik', 600, 620, 1.55, 'kese', 0), ('ordek', 60, 330, 1.5, 'kavanoz', 1)]
def yuk(c, ad, x, y, s=1., a=0.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    if ad == 'gul': sap(c, [(0, 0), (4, 40), (-4, 84)], 8, ZUM); gul(c, 0, 0, 44)
    elif ad == 'inci': c.drawPath(yol([(-34, 0), (-30, 30), (0, 54), (30, 30), (34, 0), (0, -12)], True), kalem(TAH, 11)); c.drawPath(yol([(-34, 0), (-30, 30), (0, 54), (30, 30), (34, 0), (0, -12)], True), kalem(s_d.ALT, 6)); q_ = yol([(-15, 56), (0, 46), (15, 56), (0, 84)], True); c.drawPath(q_, dolgu(MER)); c.drawPath(q_, kalem(TAH, 3))            # taşlı kolye
    elif ad == 'boncuk': [(c.drawCircle(math.cos(q)*36, 26+math.sin(q)*30, 10, dolgu(AK)), c.drawCircle(math.cos(q)*36, 26+math.sin(q)*30, 10, kalem(TAH, 2.6))) for q in np.linspace(0, 2*math.pi, 12)[:-1]]
    elif ad == 'sandik': c.translate(0, 74); c.scale(.62, .62); [(c.drawRect(skia.Rect.MakeLTRB(-88, -78, 88, 4), p), c.drawPath(yol([(-92, -76), (-88, -112), (-50, -124), (50, -124), (88, -112), (92, -76)], True), q)) for p, q in ((dolgu(MER), dolgu(kar(MER, TAH, .18))), (kalem(TAH, 4), kalem(TAH, 4)))]; [(c.drawRect(skia.Rect.MakeLTRB(v-8, -122, v+8, 4), dolgu(s_d.ALT)), c.drawRect(skia.Rect.MakeLTRB(v-8, -122, v+8, 4), kalem(TAH, 2.6))) for v in (-58, 58)]
    elif ad == 'tac': tac(c, 0, 26, .80, 1)
    elif ad == 'kavanoz': c.translate(0, 84); c.scale(.46, .46); kavanoz(c, 5, 1)
    else: p = yol([(-10, 0), (-16, 14), (-40, 44), (-30, 78), (30, 78), (40, 44), (16, 14), (10, 0)], True); c.drawPath(p, dolgu((196, 140, 88))); c.drawPath(p, kalem(TAH, 3)); c.drawLine(-15, 14, 15, 14, kalem(MER, 7)); yildiz(c, 0, 48, 15, AK)
    c.restore()
def cicekli_zemin(c, x0, x1, t):
    a = math.floor(x0/240)*240; X = np.arange(a, x1+240, 60.); y = lambda x: ZY+16*np.sin(x/310.)+9*np.sin(x/127.); p = yol(list(zip(X, y(X)))+[(X[-1], ZY+700), (X[0], ZY+700)], True); c.drawPath(p, dolgu((206, 164, 104))); c.drawPath(yol(list(zip(X, y(X)))), kalem(TAH, 6)); c.drawPath(yol(list(zip(X, y(X)+26))), kalem(MER, 6))
    for i in range(int(a/240), int(x1/240)+2): x = i*240+60*((i*7) % 3); yaprak(c, x, float(y(x)), -1.57+.3*((i % 3)-1), 60+20*(i % 2), 18, ZUM, None, .3); yildiz(c, x+90, float(y(x))+110+60*(i % 3), 18, AK)
    return y
def bir_kus(c, tr, x, y, s, t, f, m=0., yn=1, **p):                                       # m: tozlu, solgun (ateşten önce)
    if tr == 'baykusl':
        q = math.sin(t*9+f); c.save(); c.translate(x, y); c.saveLayer(None, solukluk(m)) if m > 0 else c.save(); [(lambda P: (c.drawPath(yol(P, True), dolgu(LAC)), c.drawPath(yol(P, True), kalem(TAH, 4))))([(zz*30*s, -20*s), (zz*110*s, (-60*q-10)*s), (zz*170*s, (-70*q+30)*s), (zz*100*s, (-20*q+34)*s), (zz*40*s, 30*s)]) for zz in (-1, 1)]; baykus(c, 0, 0, s*.95, t=t, goz=s_e.goz1(t, f)); c.restore(); c.restore(); return
    if m > 0: c.saveLayer(None, solukluk(m))
    pz, yk = ucus(t*2.5+f); kus(c, tr, x, y+yk*s*.8, s, yn, egim=-.14, bacak=False, t=t, **{**pz, **p}); m > 0 and c.restore()
def birak(i): f = kel('F02', 'bırakman')-.1; return f+.05+(kel('F02', 'orada')-f-1.0)*((i*5) % 11)/11.
def pus(t): return .36*sm(t, T10(), T10()+2.)                                             # yol tozu
def vadi1(k, c, d, t):
    t0 = T10(); sx = yurx(t); L = 1000/k.d.z; cz = ATES()
    for j in range(d.n[0]):
        for i in range(d.n[1]): X = d.X[j, i]; r = sm(X, cz-900, cz+500); o = (i+d.i0+j+d.j0) % 2; karo(c, d, j, i, kar(kar(KUMR, AK, .30*o), (120, 26, 24) if o else (92, 20, 28), r))
    g = 1-sm(t, t0+.1, t0+1.5); g > .01 and kemerler_uzak(c, t, sx, g); tepeler(c, sx, L, cz)
    y = cicekli_zemin(c, sx-L-300, sx+L+300, t); return y
def tepeler(c, sx, L, cz):
    for i in range(int((sx-L)/900)-1, int((sx+L)/900)+2):
        (i*900 < cz-500) and (dag(c, i*900+200, ZY+60, 760, 330+90*(i % 3), (216, 178, 116), (240, 220, 176)), bulut(c, i*900+620, 140+70*(i % 3), 150, AK, 1., 1 if i % 2 else -1))
def kemerler_uzak(c, t, sx, g):                                                          # F01'in son hali: geride kalan altı yamaç tepelerin ardında kapanır
    c.save(); s = ZK/.92; c.translate(sx, 540); c.scale(s*g, s); c.translate(-AX, -AY_); V_ = VR[0]; kemerler_ic(c, t, g); c.restore()
def kemerler_ic(c, t, g):
    for i in range(1, 7): s = olcek(i, .985, 1.9); k_ = min(3., s/.6); c.drawPath(vadi(s, i), dolgu(VR[i], min(1, g*6))); c.drawPath(vadi(s, i), kalem(TAH, 11*k_, min(1, g*6)))
def dusen(t, i, x0, y0, tb):                                                             # bırakılan yük: düşer, seker, geride kalır
    u = t-tb; yz = ZY-58; h = max(1., yz-y0); T_ = math.sqrt(2*h/1500.); X = x0+HIZ*.55*min(u, T_+.5)
    if u < T_: return X, y0+750*u*u, u*90*(1 if i % 2 else -1)
    v = u-T_; b = .36; T2 = 2*b*T_; yy = yz-(750*T2*T2/4*4*(v/T2)*(1-v/T2) if v < T2 else 0); return X, yy, T_*90*(1 if i % 2 else -1)*(1-sm(v, 0, .4))
def kare_f2(t):
    t0 = T10(); b = Z['F02'][1]; f3 = Z['F03'][0]; z = .92-.10*sm(t, t0, t0+2.); sx = yurx(t); k = Kare(t, sx, 540, z); c, d = k.c, k.d; d.isx = .02*t; d.sir[:] = 1-.62*sm(t, t0, t0+2.5); y = vadi1(k, c, d, t); m = pus(t); ata = ATES()
    laleler(c, t, ata, sx+1100/z); yazi_vadi(c, 'ARAYIŞ', t, kel('F02', 'Arayış'), kel('F02', 'Burada')+1.2, sx, 112, MER, 200)
    for i, (tr, dx, yy, s, yk, br) in enumerate(KUSL):                                   # önce kalanlar ve bırakanlar
        g = yay((t-t0+.6-.08*i)/1.3); x = sx+dx*1.12-1500*(1-g); yb = yy+22*math.sin(t*1.5+i*1.7); tb = birak(i)
        if br:
            u = t-tb; yb -= 150*sm(u, 0, .8)*(1-.35*sm(u, .8, 2.2)); ay = ayh(tr, s)
            bir_kus(c, tr, x, yb, s, t, i*.37, m, gaga=.6*sm(u, 0, .1)*(1-sm(u, .3, .5)) if u > 0 else 0)
            if u < 0: yuk(c, yk, x-6, yb+ay, 1.12, 6*math.sin(t*2+i))
            else: X, Y, a = dusen(t, i, yurx(tb)+dx*1.12, yy+22*math.sin(tb*1.5+i*1.7)+ay, tb); yuk(c, yk, X, Y, 1.12, a)
        else:                                                                            # bırakamayan: ağırlaşır, yere iner, geride kalır
            ti = kel('F02', 'orada')-1.1+.32*(i % 4); u = t-ti; ay = ayh(tr, s); zy = ZY-84*1.12-ay+6; w = sm(u, 0, 1.0); Y = yb+(zy-yb)*w; X = x if u < 1.0 else yurx(ti+1.0)+dx*1.12+60*yay((u-1)/.5)
            yuk(c, yk, X-6, Y+ay, 1.12, 6*math.sin(t*2+i)*(1-w))
            if u < 1.0 or tr == 'baykusl': bir_kus(c, tr, X, Y, s, t*(1+.5*w), i*.37, m) if u < 1 else (c.saveLayer(None, solukluk(m)), baykus(c, X, Y-8, s*.95, goz=.65, bas=.1*math.sin(t), t=t), c.restore())
            else: c.saveLayer(None, solukluk(m)); kus(c, tr, X, ZY-84*1.12-s_e.ayak(tr, s)+4, s, 1, egim=-.25, bas=.3, goz=.6, t=t); c.restore()
    s_g.isik_kutle(c, sx-110/z, 650, 300, .55, (255, 248, 226)); kucuk_f(c, t, sx-110/z, 650, 1.75, m*.25); return k
def inen(c, t, i, m):                                                                     # bırakamayanın yerdeki hali (iki vadide de aynı)
    tr, dx, yy, s, yk, br = KUSL[i]; ti = kel('F02', 'orada')-1.1+.32*(i % 4); u = t-ti; X = yurx(ti+1.0)+dx*1.12+60*yay((u-1)/.5); ay = ayh(tr, s); yuk(c, yk, X-6, ZY-84*1.12-ay+6+ay, 1.12, 0); c.saveLayer(None, solukluk(m))
    baykus(c, X, ZY-84*1.12-ay+6-8, s*.95, goz=.65, bas=.1*math.sin(t), t=t) if tr == 'baykusl' else kus(c, tr, X, ZY-84*1.12-s_e.ayak(tr, s)+4, s, 1, egim=-.25, bas=.3, goz=.6, t=t); c.restore()
def f2_yeri(t, i): tr, dx, yy, s, yk, br = KUSL[i]; u = t-birak(i); return dx*1.12, yy+22*math.sin(t*1.5+i*1.7)-150*sm(u, 0, .8)*(1-.35*sm(u, .8, 2.2)), s
def ayh(tr, s): return 62*s if tr == 'baykusl' else (TUR_[tr]['H']*.52+4)*s
def kucuk_f(c, t, x, y, s, m=0., **p): pz, yk = ucus(t*4.1); m > 0 and c.saveLayer(None, solukluk(m)); kus(c, 'kuyruksallayan', x+30*math.sin(t*.9), y+yk*s+24*math.sin(t*1.3), s, 1, egim=-.14, bacak=False, t=t, **{**dict(bak=(.5, -.2), goz=s_e.goz1(t*1.2, .4)), **pz, **p}); m > 0 and c.restore()
def yazi_vadi(c, s, t, a, b, x, y, col, boy=190, golge_=None):                            # vadinin adı: harf harf yazılır, geçince silinir
    f = s_b.fnt(boy); G = [f.measureText(h) for h in s]; ek = boy*.10; X = x-(sum(G)+ek*(len(s)-1))/2
    for i, (h, g) in enumerate(zip(s, G)):
        q = sm(t, a-.15+.05*i, a+.15+.05*i)*(1-sm(t, b+.04*i, b+.3+.04*i))
        if q > 0: c.save(); c.translate(X, y+16*(1-q)); golge_ and c.drawString(h, 0, 0, f, skia.Paint(Color=renk(golge_, q), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16, StrokeJoin=skia.Paint.kRound_Join)); c.drawString(h, 0, 0, f, dolgu(col, q)); c.restore()
        X += g+ek
import s_b
# ------------------------------------------------------------------ Aşk
def alev(c, x, y, h, f, t, col=((206, 44, 26), (236, 122, 40), (252, 206, 96)), a=1.):    # laleden doğan alev: üç kat, uçları kıvrılır
    for k_, (cc, q) in enumerate(zip(col, (1., .70, .40))):
        H = h*q*(1+.08*math.sin(t*7+f*3+k_)); w = h*.27*q; s = lambda v: h*.16*v*math.sin(t*4.2+f*5-v*2.6+k_*.5); P = [(x+s(0), y), (x-w*.8+s(.15), y-H*.12), (x-w+s(.35), y-H*.36), (x-w*.50+s(.62), y-H*.62), (x-w*.62+s(.80), y-H*.80), (x-w*.10+s(.86), y-H*.76), (x+s(1.05), y-H*1.02), (x+w*.34+s(.8), y-H*.70), (x+w*.72+s(.62), y-H*.78), (x+w*.58+s(.5), y-H*.52), (x+w+s(.3), y-H*.30), (x+w*.7+s(.1), y-H*.08)]; p = yol(P, True); c.drawPath(p, dolgu(cc, a)); k_ == 0 and c.drawPath(p, kalem(TAH, 5, a))
UZ = 5200.                                                                                # ateşin boyu
def laleler(c, t, x0, x1):                                                               # lale tarlası; ateş soldan sağa tutuşur
    f3 = Z['F03'][0]; ats = kel('F03', 'ateş')-.35
    for sr in range(3):
        for i in range(int(UZ/150)):
            x = x0+120+i*150+50*sr; 
            if not (x1-3300 < x < x1+300): continue
            y = ZY+20+sr*88; tt = ats+max(0, (x-yurx(ats)+500))/2600+.25*((i*7+sr*3) % 5)/5.; g = sm(t, tt, tt+.6); H = (250+90*((i*5+sr) % 4)+(300*(1-sr*.25))*sm(x, x0+500, x0+1500)*(1-sm(x, x0+UZ-900, x0+UZ-200)))*(.8+.2*math.sin(i*1.7))
            if g < 1: sap(c, [(x, y+60), (x+3, y), (x, y-90)], 9, ZUM); lale(c, x, y-86, -1.57+.05*math.sin(t*1.5+i), 105*(1-.2*g), MER, 1., .35+.5*g)
            if g > 0: alev(c, x, y+30, H*g, i*.7+sr, t)
def duman(c, t, sx, z):
    g = sm(t, kel('F03', 'akıl')-.5, kel('F03', 'akıl')+.5); x0 = ATES()
    if g <= 0: return
    for i in range(16): x = x0+300+i*360+80*math.sin(t*.4+i); y = 150-60*(i % 3)-((t*46+i*61) % 170); bulut(c, x, y, 190+30*(i % 3), kar((150, 146, 158), AK, .25*(i % 2)), g*(1-.35*((t*46+i*61) % 170)/170), 1 if i % 2 else -1); helezon(c, x+120, y+210, 110, 1 if i % 2 else -1, (176, 170, 180), .7*g, 9, i)
GEC_K = [('karga', -880, 330, 1.7), ('sahin', -480, 230, 1.55), ('papagan', -120, 330, 1.65), ('guvercin', 620, 430, 1.6), ('kirlangic', 830, 200, 1.7), ('ordek', -560, 520, 1.6), ('serce', 240, 200, 1.8), ('keklik', 330, 500, 1.55)]
def kam_f3(t):
    a = Z['F03'][0]; g0 = kel('F03', 'Geçenler')-.5; g1 = g0+2.4; v = yurx(min(t, a-.4)); dr = sm(t, a-.6, a+1.2); son = ATES()+UZ+700; x = v+(ATES()+520-yurx(a-.4))*sm(t, a-.6, a+1.8)+18*max(0, min(t, g0)-a); x = x+(son-x)*sm(t, g0, g1+.2); return x+70*max(0, t-g1), 540, .82-.10*sm(t, a, a+3)+.14*sm(t, g0, g1)
def kare_f3(t):
    a, b = Z['F03']; sx, cy, z = kam_f3(t); k = Kare(t, sx, cy, z); c, d = k.c, k.d; d.isx = .02*t; x0 = ATES(); xs = x0+UZ
    for j in range(d.n[0]):
        for i in range(d.n[1]): X = float(d.X[j, i]); o = (i+d.i0+j+d.j0) % 2; r = sm(X, x0-900, x0+500)*(1-sm(X, xs-300, xs+300)); ak = sm(X, xs-300, xs+300); karo(c, d, j, i, kar(kar(kar(KUMR, AK, .30*o), (120, 26, 24) if o else (92, 20, 28), r), AK if o else kar(AK, SOL, .16), ak)); isi_ = sm(X, x0+200, x0+1500)*(1-sm(X, xs-900, xs-100))*sm(t, a+.6, a+3.); d.isi[j, i] = isi_*(.15+.12*math.sin(t*3+d.R[j, i, 0]*3))*sm(d.Y[j, i], 200, 1000); d.sir[j, i] = .28+.10*(1-sm(t, a-.8, a+.8))+.72*sm(X, xs-500, xs+100)
    t < a+3 and tepeler(c, sx, 1000/z, x0); cicekli_zemin(c, sx-1100/z-300, min(sx+1100/z+300, xs+400), t); g0 = kel('F03', 'Geçenler')-.5
    for j in range(d.n[0]):
        for i in range(d.n[1]): X = float(d.X[j, i]); X > xs-260 and karo(c, d, j, i, AK if (i+d.i0+j+d.j0) % 2 else kar(AK, SOL, .16), 1. if X > xs else .75)
    if sx+1000/z > xs: D = [bez((xs-300, 1130), (xs+300, 900), (xs+900, 1050), (xs+1500, 860), 40), bez((xs-100, -60), (xs+400, 160), (xs+900, -20), (xs+1500, 190), 40)]; [dal(c, P, 16, TUR, 1., s_c.Y1[i], t) for i, P in enumerate(D)]; [gul(c, *P[i], 70, MER if i % 2 else KOB) for P in D for i in (12, 25, 37)]
    duman(c, t, sx, z); m0 = pus(1e9); dur = kel('F03', 'Sonunu'); arka_ = []
    if t < a+3:                                                                          # Arayış'ta kalanlar geride kalır; bülbül de geriler
        [inen(c, t, i, m0) for i, K_ in enumerate(KUSL) if not K_[5]]; qx, qy, qs = f2_yeri(t, 1); bir_kus(c, 'bulbul', yurx(a-.8)+HIZ*.55*(t-a+.8)+qx, qy, qs, t, .37, m0)
    w = sm(t, a-.8, a+1.3); ESKI = {K_[0]: i for i, K_ in enumerate(KUSL) if K_[5]}
    for i, (tr, dx, yy, s) in enumerate(GEC_K):                                          # ateşe mat girer, sırlı çıkar
        X_, yb = dx+90*math.sin(t*.7+i), yy+26*math.sin(t*1.6+i*1.3); j_ = ESKI.get(tr); fz = (i if j_ is None else j_)*.37
        if w < 1: qx, qy, qs = f2_yeri(t, j_) if j_ is not None else (dx-2300, yy, s); X_ += (qx-X_)*(1-w); yb += (qy-yb)*(1-w); s = s+(qs-s)*(1-w)
        x = sx+X_+1500*sm(t, Z['F04'][0]-1.8, Z['F04'][0]-.4); e = sm(x, xs-1000, xs-350); m = m0*(1-e); bir_kus(c, tr, x, yb, s, t, fz, m if m > .02 else 0)
        if .2 < e: [yildiz(c, x+70*math.cos(q*2.1+t*2), yb-30+60*math.sin(q*2.1+t*2), 13*max(0, math.sin(t*5+q*1.7))*(1-sm(x, xs+500, xs+1600)), (255, 226, 140)) for q in range(5)]
    # sonunu düşünen: ateşin önünde durur
    xd = x0-230; yd = ZY-s_e.ayak('turac', 1.7)+4; 
    if t > a-1: c.saveLayer(None, solukluk(m0)); u = (t-dur+1.0)/1.0; (kus(c, 'turac', xd-700*(1-yay(u)), yd-300*(1-yay(u)), 1.7, 1, egim=-.2, t=t, **ucus(t*2.6)[0]) if u < 1 else kus(c, 'turac', xd, yd, 1.7, donus(sm(t, dur+1.1, dur+1.35)), egim=-.28, bas=-.25*math.sin(max(0, t-dur)*1.6)*(t > dur), goz=s_e.goz1(t, .3), t=t)) if u > 0 else None; c.restore()
    kx = sx-60; e = sm(kx, xs-1000, xs-350); kx = kx-(110/z-60)*(1-w); w < 1 and s_g.isik_kutle(c, sx-110/z, 650, 300, .55*(1-w), (255, 248, 226)); kucuk_f(c, t, kx, 650-70*w-90*sm(t, a+.3, a+1.5)*(1-e), 1.75, .3*m0*(1-e) if e < .97 else 0, goz=1-.75*sm(kx, x0+300, x0+1200)*(1-e))
    laleler(c, t, x0, sx+1100/z); yazi_vadi(c, 'AŞK', t, kel('F03', 'Aşk'), kel('F03', 'Attar')+1.6, sx, 40, (255, 226, 150), 260)
    pr = kel('F03', 'Çininin'); f = t-pr
    if f > -.2: dalga_kit(d, xs-200, 540, f+.2, 1700, .26); d.isx += .8*sm(f, -.2, 1.8); d.guc = .9+.8*sm(1-abs(f-.9)/1.1, 0, 1)
    return k
import s_c
import s_g

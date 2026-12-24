"""Eşik dünyası (E): yandan görülen kapı. Solda surun dışı ve at, ortada kırık söve ile taş eşik, sağda şehir ve ipi çekenler. Yer çizgisi y=0; tekerleğin eşiğe dayandığı an W=0.
Her şey tek ölçüden yürür: W_(t) ön tekerleğin eşiğe uzaklığı. Teker aldığı yol kadar döner, at onunla gider, ip onunla gerilir, çekenler onunla adım atar.
s_I.py anlarını anlar(globals()) ile verir."""
import math, functools, numpy as np, cv2
from motor import *
import motor, oyun as O, kass_oyna as KO, s_I_insan as IN, s_I_cocuk as CO
from s_I_goz import budak_goz
R_, ON, HH = 60., 185., 40.; XC = -59-math.sqrt(R_*R_-(R_-HH)**2)      # tekerin yarıçapı, dingilin at ortasından uzaklığı, eşiğin yüksekliği; dayanma yeri
HS, HY = .84, -57.                                                      # atın ölçeği ve toynağının yerden yüksekliği (araba tablası)
def anlar(g): globals().update({k: v for k, v in g.items() if (k[0] == 't' and isinstance(v, (int, float))) or k in ('DEM', 'T0', 'T1')})
def sg1(t, a, b): return float(sg(t, a, b))
# ---------------------------------------------------------------- yol
GERI = 150.
def W_(t):
    """ön tekerin eşiğe uzaklığı (birim). Duruşlar: çarpar, sekip geri yuvarlanır; her çekişte karenin onda birinden çok yol alır; dördüncüden sonra tırmanır"""
    a = tTAM-1.05
    if t < tSRK: return -430.
    if t < a: u = (t-tSRK)/(a-tSRK); return -430+100*(.25*u*u+.75*u)
    if t < tJ1: u = (t-a)/(tJ1-a); return -330*(1-u)+10*math.sin(2*math.pi*2.5*u)*(1-u)
    for tj, tp, tn, T in ((tJ1, tCK+.05, tJ2, 1.45), (tJ2, tCK3+.04, tJ3, 1.2), (tJ3, tCK4+.02, tJ4, .95)):
        if t < tn:
            if t < tp: v = kis((t-tj-.05)/T); s = t-tj-.05-T; return -GERI*(v*v*(3-2*v))-(0 if s < 0 else 5*math.exp(-3*s)*math.sin(s*7))
            v = (t-tp)/(tn-tp); return -GERI*(1-(.25*v+.75*v*v))
    h = [(tJ4, 0.), (tJ4+.16, -12.), (tJ4+.40, -15.)]
    for q in (tDRT-.10, tDRT+.52): h += [(q, h[-1][1]), (q+.17, 5., cik), (q+.42, -14.)]
    h += [(tYUK-.02, -14.), (tYUK+.14, 0., cik), (tSOY-.04, 56.6, lambda u: .45*u+.55*u*u), (tSOY+.42, 150., lambda u: .7*u+.3*u*u), (tKAR, 296.), (tKAR+.4, 380., cik)]; o = [h[0]]
    for q in h[1:]: o.append((max(q[0], o[-1][0]+.02),)+tuple(q[1:]))
    return kf(t, o)
def kalk(w):
    """tekerin eşikte yükselmesi"""
    c = math.sqrt(R_*R_-(R_-HH)**2); return 0. if w <= 0 else math.sqrt(R_*R_-(c-w)**2)-(R_-HH) if w < c else HH
JOLT = lambda: ((tJ1, 1.), (tJ2, .8), (tJ3, .66), (tJ4, .55))
def sok(t, f=1.55, d=3.9): return sum(g*math.exp(-d*(t-a))*math.sin(2*math.pi*f*(t-a)+.25) for a, g in JOLT() if t >= a)      # + : öne savrulma
def cek_(t):
    """ipe asılmanın gücü 0..1"""
    e = (.50+.16*math.sin((t-tSRK)*2*math.pi/1.15))*sg1(t, tSRK-.25, tSRK+.25) if t < tTAM-1.05 else 0.; e = max(e, (.78+.18*math.sin((t-tTAM)*2*math.pi/.93))*sg1(t, tTAM-1.10, tTAM-.95)) if t < tJ1+.04 else 0.
    if t < tJ1+.05: return e
    if t < tJ4: return max(e, O.zarf(t, tCK-.10, .20, max(.1, tJ2-tCK-.08), .10), O.zarf(t, tCK3-.10, .18, max(.1, tJ3-tCK3-.06), .10), O.zarf(t, tCK4-.10, .16, max(.05, tJ4-tCK4-.04), .10))
    return .80+.20*max(O.zarf(t, tDRT-.16, .12, .12, .25), O.zarf(t, tDRT+.46, .12, .12, .25), sg1(t, tYUK-.15, tYUK+.05))
def PX(t):
    """çekenlerin yeri: atla birlikte yürürler; at geri yuvarlanınca öne sürüklenirler"""
    if t < tJ1: return W_(t)
    q = [(tJ1, 0.), (tJ1+.22, 10., cik), (tJ1+1.15, -58., io), (tCK+.10, -58.), (tJ2, 0., lambda u: .4*u+.6*u*u), (tJ2+.20, 8., cik), (tJ2+1.0, -52., io), (tCK3+.08, -52.), (tJ3, 0., lambda u: .4*u+.6*u*u), (tJ3+.18, 7., cik), (tJ3+.85, -48., io), (tCK4+.05, -48.), (tJ4, 0., lambda u: .5*u+.5*u*u), (tYUK, 6., io), (tSOY, 58., lambda u: u*u), (tKAR+.3, 330., lambda u: .55*u+.45*u*u)]; o = [q[0]]
    for v in q[1:]: o.append((max(v[0], o[-1][0]+.02),)+tuple(v[1:]))
    return kf(t, o)
# ---------------------------------------------------------------- temas karanlığı
def temas(K, kam, L):
    """ayağın, tekerin yere değdiği yer koyulur. L: [(x, y, yarı en, yarı boy, güç)]"""
    F = K[0]; X, Y, z = kam; q = z*S
    for x, y, a, b, g in L:
        cx, cy, ra, rb = (x-X)*q+W/2, (y-Y)*q+H/2, a*q, b*q; x0, x1, y0, y1 = int(max(0, cx-2.4*ra)), int(min(W, cx+2.4*ra)), int(max(0, cy-2.4*rb)), int(min(H, cy+2.4*rb))
        if x1-x0 > 1 and y1-y0 > 1: F[y0:y1, x0:x1] *= (1-g*np.exp(-((xx[y0:y1, x0:x1]-cx)/ra)**2-((yy[y0:y1, x0:x1]-cy)/rb)**2))[..., None]
# ---------------------------------------------------------------- at ve araba
def durus(t):
    """(Xh, arabanın eğimi, tekerin yüksekliği, atın kendi esnemesi)"""
    w = W_(t); u = kalk(w); s = sok(t); Xh = XC+w-ON; on = 0. if t >= tTEK+.02 else -24*(1-O.zarf(t, tTEK-.16, .10, .04, .04)*1.5); z_ = yay(t-tTEK, 2.4, 6.)*7+yay(t-tTAK, 2.6, 7.)*3 if t < tBOY else 0.; r = -math.asin(kis((u+on+z_)/(2*ON), -.4, .4))+.010*s; return Xh, r, u, .050*s-.022*cek_(t)*(t < tJ4)-.03*O.zarf(t, tYUK, .3, tSOY-tYUK, .4)
def araba_nokta(t):
    """arabaya bağlı noktayı (x: at ortasına göre, y) dünyaya: arka dingilin çevresinde döner"""
    Xh, r, u, e = durus(t); c, s = math.cos(r), math.sin(r); o = (Xh-ON, -R_); return lambda x, y: (o[0]+(x+ON)*c-(y+R_)*s, o[1]+(x+ON)*s+(y+R_)*c), r
def at_yeri(t):
    """atın levhadaki noktası -> E dünyası"""
    T, r = araba_nokta(t); e = durus(t)[3]; m = T(4, HY-2); c, s = math.cos(r+e)*HS, math.sin(r+e)*HS; return (lambda px, py: (m[0]+(px-335)*c-(py-1300)*s, m[1]+(px-335)*s+(py-1300)*c)), r+e
def teker_koy(K, kam, x, y, aci, ton=None, sc=1.): koy(K, 'c_teker_1', x, y, kam, sc=R_/51.8*sc, rot=aci, ton=ton); koy(K, 'sI_dingil', x, y, kam, sc=sc, rot=aci, ton=ton)
def ilmek(K, kam, yer, t, on, u=1., a=1.):
    """boyundaki ip: arka yarısı boynun ardında, ön yarısı önünde. u: sıkılma"""
    th = np.linspace(0, math.pi, 13) if on else np.linspace(math.pi, 2*math.pi, 13); k = 1-u
    for dy, dx in ((0, 0), (-11, 1.5)): P = [yer(426+dx+(51+30*k)*math.cos(v)-3*math.sin(v), 806+dy+(27+10*k)*math.sin(v)+5*math.cos(v)) for v in th]; O.ip(K, kam, P[::2], kalin=7.2, gergin=1., t=t, golge=.45 if on else 0., a=a, **IPR)
    if on and u > .6: a_, b_, c_ = yer(466, 806), yer(472, 832), yer(480, 846); O.ip(K, kam, [a_, b_], kalin=9.5, gergin=1., t=t, golge=.4, a=a, **IPR); O.ip(K, kam, [yer(470, 822), c_], kalin=6., gergin=1., t=t, a=a, **IPR)
def mizrak(K, kam, yer, rot=0., sc=.60):
    """Laokoon'un mızrağı sağrıda saplı durur (kam ve yer: 164v'nin atına göre)"""
    p = parca('l_mizrak'); u, m = np.array(p.j['uc'], float), np.array(p.mil, float); d = (m-u)*np.array((-1., 1.))*sc; r = rot-.10; c, s = math.cos(r), math.sin(r); x, y = yer(196, 926); koy(K, p, x+d[0]*c-d[1]*s, y+d[0]*s+d[1]*c, kam, sc=sc, rot=r, ayna=True)
IPR = dict(renk=(.42, .64, .80), koyu=(.07, .07, .10))
def at_grubu(K, kam, t, bakis=(.55, .15), kirp=0., teker=True, ip=True, on=True, ses=0.):
    """uzak tekerler, eşik, araba, at, ilmek, yakın tekerler"""
    T, r = araba_nokta(t); yer, ra = at_yeri(t); Xh, _, u, e = durus(t); w = W_(t); don = (w+.8*u)/R_; koyu = (.34, .34, .36)
    for x in (-ON, ON): p = T(x+26, -R_-58); koy(K, 'c_teker_1', p[0], p[1], kam, sc=R_/51.8*.94, rot=don+.8, ton=koyu)
    temas(K, kam, [(Xh+8, -34, 250, 34, .62)]+[(Xh-ON, -1, 46, 7, .85)]+([(Xh+ON, -1 if u < 3 else -HH, 46, 7, .85*(1-kis((u-3)/12) if u < 20 else 1.))] if t > tTEK else []))
    koy(K, 'sI_araba', *T(0, 0), kam, rot=r); g = (0, 0, 0)
    X, Y, z = kam; s = HS; mil = parca('c_at_govde').mil; m = yer(*mil); gk = ((X-m[0])/s+mil[0], (Y-m[1])/s+mil[1], z*s); ey = lambda a, b: ((a-mil[0])*math.cos(ra)-(b-mil[1])*math.sin(ra)+mil[0], (a-mil[0])*math.sin(ra)+(b-mil[1])*math.cos(ra)+mil[1])
    p = T(4, HY); temas(K, kam, [(yer(*q)[0], yer(*q)[1]-1, 26, 6, .6) for q in ((226, 1294), (290, 1300), (372, 1234), (418, 1246))])
    if ip: ilmek(K, gk, ey, t, False)
    mizrak(K, gk, ey, ra); KO.at(K, gk, mil[0], mil[1], rot=ra, t=t, ac=0., bakis=bakis, kirp=kirp, bas=.05*sok(t-.06)+.012*math.sin(t*1.3), golge=0.); kapak_titre(K, gk, ey, t)
    if ip: ilmek(K, gk, ey, t, True)
    budak_goz(K, gk, ey, a=0., delik=0.)
    if teker:
        p = T(-ON, -R_); teker_koy(K, kam, p[0], p[1], don)
        if on: teker_koy(K, kam, Xh+ON, -R_-u, don)
    return yer
# ---------------------------------------------------------------- kim, ne zaman nereye bakar
def don(t, L, sure=.15):
    """başın yönü: L = [(an, yön)...]"""
    v = L[0][1]
    for (a, p), (b, q) in zip(L, L[1:]):
        if t >= b: v = p+(q-p)*float(git((t-b)/sure, 1.8))
    return v
CEK = [dict(x=258, g='bordo', b='sI_bas_a2', k='lacivert'), dict(x=386, g='lacivert', b='l_kisi_09_bas', k='zeytin'), dict(x=512, g='kahve', b='l_kisi_11_bas', k='bordo', elbise=True), dict(x=640, g='zeytin', b='l_kisi_18_bas', k='kahve'), dict(x=766, g='bordo', b='c_cocuk_4_bas', k='zeytin')]      # şapkalı genç, sakallı adam, kadın, sarıklı yaşlı, çelenkli kız
SES = [('c_cocuk_5', 262, -84, .97, 1), ('c_cocuk_6', 393, -88, .95, -1), ('c_cocuk_4', 646, -84, 1.0, 1), ('c_cocuk_7', 776, -90, .80, 1)]      # arka sıra: çekenlerin arasında, gövdeleriyle görünür
YAV = [dict(tip='bor', x=322, y=34, sc=1.06, u=-72), dict(tip='sar', x=452, y=40, sc=1.10, u=-60), dict(tip='lac', x=700, y=36, sc=1.04, u=-66)]      # u: elinin ipteki yeri, çekenlere göre
HIZ = 760.                                                                      # demir sesinin halkası (birim/sn): başlar halka onlara varınca döner
def varis(i, x, y): return DEM[i]+.02+math.hypot(x+300, y+330)/HIZ              # sesin o başa varışı
def tek_bas(): return [(tBU+.34, -1), (tBU+.86, 1)]                             # ikincide yalnız sakallı adam döner, vazgeçer
def bakan(t, kim, x, y, yon=1):
    """başın yönü ve gözler: birinci demirde herkes, ikincide tek kişi (vazgeçer), üçüncüde ve dördüncüde kimse"""
    j = O.hash_(kim); f = (j*7.3) % 1; v = min(varis(0, x, y), tKES+.42); v += dict(c1=.40, c2=.44, s2=.30).get(kim, 0.); L = [(0, yon), (v+.05*f, -1), (tCK-.30+.22*f, yon)]
    if kim == 'c1': L += tek_bas()
    bak = any(a <= t < b for a, b in zip([q[0] for q in L[1::2]], [q[0] for q in L[2::2]])); y_ = don(t, L); return y_, ((-1., -.12) if bak else (.35*yon+.25*math.sin(t*.9+j), -.05+.1*math.sin(t*.7+j)))
def donuk(t): return O.zarf(t, tJ1+.05, .04, max(.2, tKES-tJ1), .30)            # birinci duruşta herkes donar
def ses_(t, j):
    """şarkının o ağızdaki gücü: birincide donup kapanır, ikincide kısa kesilir, üçüncüde susmaz, dördüncüde yükselir"""
    k = tKES+.11+.13*(j % 5); g = sg1(t, tSRK-.45+.05*(j % 5), tSRK-.05+.05*(j % 5))*(1-sg1(t, k, k+.14)*(1-sg1(t, tCK+.10+.07*(j % 5), tCK+.42+.07*(j % 5)))); g *= 1-O.zarf(t, DEM[1]+.02+.03*(j % 4), .08, max(.1, tBU-DEM[1]-.05+.09*(j % 4)), .22); return g*(1+.40*sg1(t, DEM[3]+.35, tDRT+.2))
def agiz(t, j, no):
    g = ses_(t, j); d = donuk(t); a = KO.sarki(t, no, guc=min(1.2, g)) if g > .03 else 0.; b = bagir(t); a = a*(1-b)+b*(.55+.45*KO.sarki(t, no, 1., 1.25)); return min(1., a*(1-d)+(.42+.22*((j*7) % 3)/2)*g*d)
def bagir(t): return sg1(t, tDRT-.12, tDRT+.08)                                 # dördüncüde gözler yumulur, ağızlar bağırır
# ---------------------------------------------------------------- ip
def ip_ucu(t): return at_yeri(t)[0](478, 836)
def el_yeri(t, i):
    """i. çekenin iki elinin ipteki yeri ve gövdesi"""
    q = CEK[i]; u = cek_(t-.02*i); X = q['x']+PX(t-.02*i); a, b = X-66-22*u, X-28-24*u; h = lambda x: (-128-(6-1.0*i)*1.)*(1-u)+(-196+(q['x']-258)*.045)*u; g_ = zemin_y(X); return X, u, (a, h(a)-3*u-g_), (b, h(b)-g_)
def ip_y(t, x, L):
    """çizilen ipin x'teki yüksekliği"""
    P = ip_nok(t, L); q = [p for p in P]
    for a, b in zip(q, q[1:]):
        if a[0] <= x <= b[0]: v = (x-a[0])/max(1e-6, b[0]-a[0]); return a[1]+(b[1]-a[1])*v+4*v*(1-v)*SARK*(1-gerg(t))*math.hypot(b[0]-a[0], b[1]-a[1])/400
    return q[-1][1]
SARK = 118.
def gerg(t): return kis(.05+1.05*cek_(t))
def ip_nok(t, L):
    X = L[-1][0]; return [ip_ucu(t)]+L+[(X+66, -84), (X+92, -20), (X+150, 5)]
def halat(K, kam, t, L):
    P = ip_nok(t, L); g = gerg(t); O.ip(K, kam, P, kalin=8., gergin=g, t=t, titre=1.5*cek_(t)+2.6*abs(sok(t))*(t > tJ1), sark=SARK, golge=.35, **IPR)
    u = (t-tDOK)/.75                                                            # dokunuş: altın ipin iki ucuna koşar
    if 0 < u < 1.6:
        q = np.vstack([np.stack([np.linspace(a[0], b[0], 26), np.linspace(a[1], b[1], 26)+4*np.linspace(0, 1, 26)*(1-np.linspace(0, 1, 26))*SARK*(1-g)*math.hypot(b[0]-a[0], b[1]-a[1])/400], 1) for a, b in zip(P, P[1:-2])]); l = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; m = float(np.interp(dok_x(t), q[:, 0], l)/l[-1]); l /= l[-1]; X, Y, z = kam
        for yon in (-1, 1): lo, hi = sorted((m+yon*max(0, u-.45)*.9, m+yon*u*.9)); i = (l >= lo) & (l <= hi); e = q[i]; (cizgi(K[0], (e-(X, Y))*z*S+(W/2, H/2), 5.*z*S, np.array(ALTIN)*1.35, float(1-sg(u, 1., 1.6)), E=K[1], uc=(.2, .2)) if i.sum() > 2 else None)
def dok_x(t): return PX(t)+128
# ---------------------------------------------------------------- çekenler, söyleyenler, çocuklar
def zemin_y(x): return HH*float(sg(x, -74, -52)*(1-sg(x, 172, 196)))                # eşiğin üstünden geçen basamağa çıkar
def cekenler(K, kam, t, kim=range(5), esik=True):
    L, YM, T_ = [], [], []; sv = sum(g*O.zarf(t, a+.03, .10, .05, .45) for a, g in JOLT()); d = donuk(t)
    for i in kim:
        q = CEK[i]; X, u, a, b = el_yeri(t, i); r = lambda v: (lambda w: (w[0], w[1]))(v); y, bk = bakan(t, f'c{i}', X, -300); ay = IN.adimlar(X, 34, 9, i*.29); ay = tuple((dx-12, k) for dx, k in ay); gz = [zemin_y(X+dx) if esik else 0. for dx, _ in ay]; T_ += [(X+dx, -g_, 22, 5, .7*(1-k/14)) for (dx, k), g_ in zip(ay, gz)]; yz = zemin_y(X) if esik else 0.; ay = tuple((dx, k+g_-yz) for (dx, k), g_ in zip(ay, gz)); n = 1-d
        s_ = n*.035*math.sin((t*2.05+i*.37)*math.pi); L.append((i, q, X, u, a, b, y, bk, ay, s_, sv, yz))
    temas(K, kam, T_)
    for i, q, X, u, a, b, y, bk, ay, s_, sv, yz in L:
        B = IN.insan(K, kam, t, X, -yz, q['g'], q['b'], q['k'], yat=.05+.50*u+.30*sv*(1-u)+s_*.5, cok=4+26*u+6*sv, kal=-4+28*u+10*sv, ayak=ay, diz=-1, sol=a, sag=b, dirsek=(1, 1), yon=y, bakis=bk, kirp=max(bagir(t), O.kirpma(t, i*3+1) if d < .5 else 0.), elbise=q.get('elbise', False), agiz=agiz(t, i, i*2+1), kas=1.35 if u > .5 else 1.15, bas_rot=-.10*u+s_-.05*y*(1-u), nefes=1-.9*d, tohum=i*1.7, sal=-.10*u+.10*sv, golge=.12, bsc=q.get('bsc', 1.)); YM += [B['sol'], B['sag']]
    return YM
def soyleyenler(K, kam, t, L=None):
    d = donuk(t); L = SES if L is None else L; temas(K, kam, [(x, y, 40, 8, .7) for _, x, y, _, _ in L])
    for j, (ad, x, y, sc, yn) in enumerate(L):
        g = ses_(t, j+2)*(1-d); yb = y-300*sc; yo, bk = bakan(t, f's{j}', x, yb, yn); kisi2(K, kam, t, ad, x, y, sc, yo, bk, agiz(t, j+2, j+7), max(bagir(t), O.kirpma(t, j+20) if d < .5 else 0.), .03*math.sin(t*2.1+j*1.7)*(1-d), .05*math.sin(t*2.6+j*2.3)*(1-d), 3.2*g*abs(math.sin(t*4.2+j*1.1)), ton=(1.20, 1.18, 1.20), btn=(1., .98, 1.))
def kisi2(K, kam, t, ad, x, y, sc, yon, bakis, ag, kirp=0., egil=0., bas_rot=0., zip_=0., ayna=False, ton=None, bul=0., btn=None):
    """164v figürü: gövdesi yerinde, başı ayrıca döner"""
    p = parca(ad); th = O.hash_(ad); s_ = -1 if ayna else 1; P, Q = O.omurga(p, t, egil*s_, 0., 1., th); y = y-zip_; koy(K, p, x, y, kam, sc=sc, ayna=ayna, kukla=(P, Q), ton=ton, bul=bul, golge=.12, gx=2, gy=4, gb=4); b = parca(ad+'_bas'); hx, hy, ha = O.tasi(P, Q, *b.mil); IN.bas_koy(K, kam, t, ad+'_bas', x+(hx-p.mil[0])*sc*s_, y+(hy-p.mil[1])*sc, sc, yon, ha*s_+bas_rot, bakis, kirp, ag, None, btn or ton, bul, .15)
def yavrular(K, kam, t, L, Lp, kim=None):
    """üç büyükçe çocuk ipe tutunmuş yürür. Lp: ipin el noktaları"""
    d = donuk(t); L = [dict(q, y=(lambda x: 8+(q['y']-8)*float(sg(x, 200, 256))-zemin_y(x))(q['x']+PX(t-.03*j))) for j, q in enumerate(L)]; temas(K, kam, [(q['x']+PX(t), q['y'], 26, 6, .7) for q in L])      # sövenin ardından geçer, içeride öne çıkar
    for j, q in enumerate(L):
        x = q['x']+PX(t-.03*j); g = ses_(t, j+1); yo, bk = bakan(t, f'y{j}', x, -160); hx, hx2 = x-29, x+29; iy = lambda v: ip_y(t, v, Lp); yuk = max(0., -iy(x)-205*q['sc'])*0; h = abs(math.sin(t*7.2+j*2.1))*(2.6 if abs(PX(t+.05)-PX(t-.05)) > 1.2 or g*(1-d) > .3 else 0.)
        e1 = ('tut', (hx, max(iy(hx), q['y']-h-206*q['sc'])), -1); e2 = ('tut', (hx2, max(iy(hx2), q['y']-h-206*q['sc'])), 1); CO.cocuk(K, kam, t, x, q['y'], q['sc'], tip=q['tip'], ziplama=h, sol=e1, sag=e2, sol_ard=True, sag_ard=True, bas_yon=yo, bakis=bk, agiz=agiz(t, j+1, j+3), gul=.0, kas=.5-1.1*(yo < 0), kirp=max(bagir(t), O.kirpma(t, j+9) if d < .5 else 0.), bas_rot=.05*math.sin(t*3.1+j)*(1-d), egil=.04*math.sin(t*3.6+j)*(1-d)-.05*cek_(t), govde='sI_c_govde2' if math.sin(t*14+j*2) > 0 and h > .5 else 'sI_c_govde', golge=.12, nefes=1-.9*d)
# ---------------------------------------------------------------- söve, çentikler
CX = [50+15.5*i for i in range(4)]; CY = -188.
def tCEN(i): return DEM[i]+(.95, .62, .46, .42)[i]                               # i. çentiğin düştüğü an
def centikler(K, kam, t):
    """M sahnesindeki sayının aynısı: | || ||| ||||"""
    F, E = K
    for i in range(4):
        u = kis((t-tCEN(i))/.17)
        if u <= 0: continue
        x = CX[i]; P = np.stack([np.array([x-4.6, x+.8, x+4.6]), np.array([CY-28, CY, CY+28])], 1); P = egri(P, 30); n = max(3, int(30*u)); q = np.stack(ek_(kam, P[:n, 0], P[:n, 1]), 1); k = 6.6*kam[2]*S; cizgi(F, q+(.42*k, .1*k), k*.55, (.62, .86, .98), .75, uc=(.4, .3)); cizgi(F, q, k, (.10, .085, .10), 1., uc=(.6, .25)); O.toz(F, kam, x, CY+20, t, tCEN(i)+.06, en=22, yuk=16, n=6, sure=.8, guc=.5, renk=(.62, .70, .78), tohum=i+40)
def uzak_sove(K, kam): koy(K, 'sI_sove', 58+42, -93, kam, sc=.94, ton=(.46, .44, .48))
@functools.lru_cache(1)
def _moloz(): r = np.random.default_rng(7); return sorted([(-6-26*u+r.uniform(-20, 22)+(54 if i % 5 == 0 else 0), 34+178*u**1.1+r.uniform(-6, 6), r.uniform(.62, .95), r.uniform(-.7, .7), i % 8) for i, u in enumerate(np.linspace(0, 1, 17))], key=lambda q: q[1])
def moloz(K, kam):
    """elleriyle yıktıkları duvarın tuğlaları: kırla kaldırımın birleştiği yerde yığılı"""
    L = _moloz(); temas(K, kam, [(x, y+7, 30*q, 8*q, .75) for x, y, q, _, _ in L]); [koy(K, f'c_tugla_{n}', x, y, kam, sc=1.5*q, rot=r, ton=(.72, .70, .74)) for x, y, q, r, n in L]
def sove(K, kam, t): temas(K, kam, [(58, 16, 78, 10, .8)]); koy(K, 'sI_sove', 58, 0, kam, golge=.0, ton=(.86, .86, .88)); centikler(K, kam, t)
# ---------------------------------------------------------------- en küçük çocuk: duyan tek o; sayan da o
def _aci(q, x, y, sc, ad, s_=1): return CO.ters((x+s_*CO.OMUZ[ad][0]*sc*CO.GSC, y+CO.OMUZ[ad][1]*sc*CO.GSC), q[1], sc*CO.GSC, s_, q[2]) if isinstance(q[1], tuple) else (q[1], q[2])
def yumusat(f, t, w, D=.17, N=6):
    """duruş değişince kol yeni yerine .17 sn'de döner"""
    G = [f(t-D*i/N) for i in range(N+1)]
    for ad in ('sol', 'sag'):
        L = []
        for g in G:
            if g is None or not isinstance(g[3].get(ad), tuple) or g[3].get('ayna') != G[0][3].get('ayna'): break
            L.append((g[3][ad][0], *_aci(g[3][ad], *g[:3], ad, -1 if g[3].get('ayna') else 1)))
        if len(L) < 3: continue
        A = [L[0][1]]
        for _, a, _b in L[1:]: A.append(A[-1]+(a-A[-1]+math.pi) % (2*math.pi)-math.pi)
        if max(abs(A[i]-A[i+1])+abs(L[i][2]-L[i+1][2]) for i in range(len(L)-1)) > .34: w[ad] = (L[len(L)//2][0], sum(A)/len(A), sum(q[2] for q in L)/len(L))
    return w
SY = -28.                                                                       # eşiğin sağ basamağında durur
def tac_(t): return None if t < tCAB else .10+.52*O.vur(t, tCAB, .13, 0, .10)-.30*O.vur(t, tCAB+.75, .20, 0, .08)
def kucuk_esik(t):
    """dört duruş boyunca: ipte sallanır, at durunca düşer, dönüp bakar, taşa bir çentik atar; dördüncüde bakmadan çizer"""
    d = dict; yur = lambda f=8.: abs(math.sin(t*f)); Lh = [p for i in range(5) for p in el_yeri(t, i)[2:]]; X0_ = PX(t)+128
    if t < tJ1+.06: h = -ip_y(t, X0_, Lh)-180; sal = math.sin(t*4.6); return X0_, 0., .96, d(ziplama=h, govde='sI_c_govde2' if math.sin(t*6) > 0 else 'sI_c_govde', egil=.09*sal, bas_rot=.05*math.sin(t*4.6+1), sol=('tut', (X0_-17, ip_y(t, X0_-17, Lh)+4), -1), sag=('tut', (X0_+17, ip_y(t, X0_+17, Lh)+4), 1), sol_ard=True, sag_ard=True, bakis=(.4, -.2), agiz=max(.3, KO.sarki(t, 3)), gul=.75, kas=.6, kirp=0.)
    k = max([i for i in range(4) if t >= DEM[i]-.02], default=-1); c = tCEN(max(k, 0)); xd = 124+4*max(k, 0); v = kis((t-tJ1-.06)/.30); x = 128+(xd-128)*v if k < 1 else xd-4*(1-sg1(t, DEM[k]+.1, DEM[k]+.3)); y0 = -60+(SY+60)*v*v; hop = 0.
    e = float(sg(t, c-.26, c-.08))*(1-float(sg(t, c+.26, c+.44))) if k >= 0 else 0.; g = kis((t-c)/.17); hx, hy = CX[max(k, 0)]+7, CY-24+50*g; ses = (ses_(t, 3) if k < 2 else 1.)*(1-donuk(t)); bak = [(0, 1), (DEM[0]+.20, -1), (tCK+.10, 1), (DEM[1]+.16, -1), (tCAB+.12, 1), (DEM[2]+.18, -1), (tSUS-.05, 1)]; yo = don(t, bak, .14); onde = any(a <= t < b for a, b in ((DEM[0]+.20, tCK+.10), (DEM[1]+.16, tCAB+.12), (DEM[2]+.18, tSUS-.05)))
    if tCK+.2 < t < tJ2 or tCAB+.5 < t < tJ3 or tSUS < t: hop = 4*yur(7.4)*min(1., ses)
    w = d(ziplama=hop, bas_yon=yo, bakis=(-1., -.55) if onde else (.5, -.1), agiz=(.30*(1-e) if onde else 0.)+(0. if onde else min(1., KO.sarki(t, 3, guc=min(1.15, ses)))) if t > tJ1+.5 else .55, kas=-.8 if onde else .3, egil=-.06*e, bas_rot=-.06*e-(.10 if onde else 0.)*(1-e)+.05*math.sin(t*4)*(hop > .5), tac=tac_(t), tac_rot=-.05, sag=('avuc', 1.35-.25*hop/4, -.25), sol=('avuc', 1.85+.25*hop/4, .25), sol_ard=False, kirp=O.kirpma(t, 5) if not onde else 0., nefes=1-.9*donuk(t))
    if e > .02: a, b = (x-16*1.0, y0-122*1.0), (hx, hy); w['sol'] = ('dokun', (a[0]+(b[0]-a[0])*e+(1-e)*-10, a[1]+(b[1]-a[1])*e+(1-e)*58), 1)
    if t > tYUK-.1: u = kis((t-tYUK+.1)/.40); x = x+38*u; y0 = SY+(58)*u*u-26*math.sin(math.pi*u); w.update(ziplama=3*yur(7.4)*(u >= 1), bas_yon=1)      # teker tırmanırken basamaktan iner
    if t > tSOY+.10: q = sg1(t, tSOY+.10, tSOY+.40); w.update(kirp=q, agiz=max(w['agiz'], .8*q), egil=-.08*q, bas_rot=-.10*q)      # o da gözünü yumup söyler (elleri aşağıda)
    return x, y0, .96, w
def kucuk_koy(K, kam, t, f=None, **ek):
    f = f or kucuk_esik; q = f(t)
    if q is None: return
    x, y, sc, w = q; w = yumusat(f, t, dict(w)); w.update(ek); z_ = w.get('ziplama', 0); yer_ = y if z_ < 40 else 2.; temas(K, kam, [(x, yer_, 24, 5, .7*(1-kis(z_/60)))]); w['egil'] = w.get('egil', 0)+.06*sok(t); CO.cocuk(K, kam, t, x, y, sc, golge=.12, **w)
    u = (t-tCAB+.26)/.26                                                        # çelenk arkasındaki kadının elinden başına düşer
    if 0 < u < 1: v = u*u; koy(K, 'sI_tac_on', x+26*(1-v), y-CO.yb(-181, sc)-96*(1-v), kam, sc=sc*CO.GSC*CO.BSC*1.04, rot=.6*(1-v), golge=.2)
# ---------------------------------------------------------------- demir sesi: karından yayılan halka, sürgünün titremesi
def demir(K, kam, t):
    """dört duruşta aynı işaret: kapaktan yayılan tek, ince altın halka"""
    F, E = K; z = kam[2]*S
    for d in DEM:
        u = t-d
        if not 0 <= u < 1.75: continue
        x, y = at_yeri(d+.02)[0](431, 945); cx, cy = (x-kam[0])*z+W/2, (y-kam[1])*z+H/2; r = (26+HIZ*u)*z; R = np.sqrt((xx-cx)**2+(yy-cy)**2); th = np.arctan2(yy-cy, xx-cx); k = S*(3.4+.9*np.sin(th*7+1.3)); a = float(1-sg(u, 1.05, 1.75)); m = np.clip((k/2-np.abs(R-r))+.5, 0, 1)*a; g = np.exp(-((R-r)/(9*S))**2)*.20*a; F *= (1-m)[..., None]; F += m[..., None]*np.array(ALTIN, f32)*1.45+g[..., None]*np.array(ALTIN, f32)
def kapak_titre(K, kam, yer, t):
    """sürgülü kapak sesle yerinde zangırdar"""
    for d in DEM:
        u = t-d
        if 0 <= u < .75: g = 4.4*math.exp(-4.2*u); a, b, r = g*math.sin(u*95), g*.7*math.sin(u*121+1), .035*math.exp(-4.2*u)*math.sin(u*104); KO.kapak(K, kam, 0., lambda px, py: yer(427+(px-427)-(py-944)*r+a, 944+(py-944)+(px-427)*r+b))
def golge_at(K, kam, t):
    """at kapıdan girerken gölgesi söyleyenlerin üstünden geçer, sonra kadrajı kapatır"""
    u = sg1(t, tSOY-.10, tKAR-.05)
    if u <= 0: return
    F, E = K; yer, r = at_yeri(t); G = (np.zeros_like(F), np.zeros_like(E)); s = HS*1.42; x, y = yer(330, 1262); X, Y = x+150+175*u, 60.; koy(G, 'c_at_govde', X, Y, kam, sc=s, rot=.05, dolu=((1., 1., 1.), 1.)); m = parca('c_at_bas').mil; koy(G, 'c_at_bas', X+(m[0]-330)*s, Y+(m[1]-1262)*s+4, kam, sc=s, rot=.05, dolu=((1., 1., 1.), 1.)); g = cv2.GaussianBlur(np.clip(G[0][..., 0], 0, 1), (0, 0), 15*S)*min(1., u*3); ic = sg((xx-(118-kam[0])*kam[2]*S-W/2)/(26*kam[2]*S), 0, 1); F *= (1-.66*g*ic)[..., None]; k = sg1(t, tSOY+.55, tKAR-.02); F *= 1-.95*k*k
# ---------------------------------------------------------------- "Çocuklar şarkı söylüyor, o ipe bir kez dokunabilmek için birbirini itiyordu"
ITIS = [dict(tip='bor', x=66, y=26, sc=1.10, f=0.), dict(tip='lac', x=206, y=22, sc=1.12, f=1.7), dict(tip='sar', x=284, y=40, sc=1.06, f=3.1)]
def itme(t):
    """omuzların çarpması: +1 sağa, -1 sola. Küçük önce ıskalar, sonra aradan geçer, dokunur; itilir, sonunda ipe asılır"""
    return -1.*O.zarf(t, tIPE+.20, .10, .08, .30)+.9*O.zarf(t, tBIR+.05, .09, .06, .22)-1.1*O.zarf(t, tITI+.03, .10, .07, .22)+1.1*O.zarf(t, tITI+.40, .10, .06, .22)
def kucuk_itis(t):
    Lh = [p for i in range(5) for p in el_yeri(t, i)[2:]]; iy = lambda x: ip_y(t, x, Lh); X = dok_x(t); m = itme(t); z1 = O.zarf(t, tIPE-.02, .16, .03, .18); z2 = O.zarf(t, tDOK-.20, .19, .06, .22); as_ = sg1(t, tITI+.60, tITI+.76); d = dict; sc = .96; yur = abs(math.sin(t*6.6)); x = X+6+17*m*(1-as_)-16*(1-sg1(t, tBIR+.15, tDOK-.15))*(1-as_); g = O.zarf(t, tDOK+.04, .10, .60, .22)
    if as_ > .02: h = (-iy(x)-176)*as_; sal = math.sin((t-tITI)*4.8); return x, 20*(1-as_), sc, d(ziplama=h, govde='sI_c_govde2' if math.sin(t*6.4) > 0 else 'sI_c_govde', egil=.12*sal*as_, bas_rot=.06*math.sin(t*4.8+1), sol=('tut', (x-19, iy(x-19)+4), -1), sag=('tut', (x+19, iy(x+19)+4), 1), sol_ard=True, sag_ard=True, bakis=(.3, -.2), agiz=.55, gul=1., kas=.7, kirp=0.)
    ry = iy(x+15); h = 16*z1+max(0., (34-ry-5)-(122+66)*sc*CO.GSC)*z2+3*yur*(1-z2); ucu = lambda v: ('avuc', (x+21, iy(x+21)+5+v), 1)
    return x, 34., sc, d(ziplama=h, egil=.09*m, bas_rot=-.16*(1-g)+.09*m, sag=ucu(44*(1-z1)*(t < tBIR)+(0 if t < tBIR else 30*(1-z2)*(1-g))), sag_ard=False, sol=('avuc', 2.0-.2*(z1+z2), .5), bakis=(.35, -1.) if g < .5 else (.5, -.3), agiz=max(.12+.30*(z1+z2), .62*g, .5*KO.sarki(t, 3)*(t < tIPE)), gul=g, kas=.7, kirp=.95*g if g > .4 else O.kirpma(t, 5)*(t > tITI))
def itisenler(K, kam, t, Lh, ard=True):
    m = itme(t)
    for j, q in enumerate(ITIS):
        s_ = 1 if q['x'] > 128 else -1; yak = max(0., m*s_)-.45*max(0., -m*s_); x = PX(t)+q['x']-s_*14*yak+4*math.sin(t*1.9+q['f']); hop = abs(math.sin(t*5.2+q['f'])); h = 9*hop**2; iy = lambda v: ip_y(t, v, Lh); r = 206*q['sc']; ux = x+(-20 if s_ > 0 else 20)*(j < 2); e = lambda dx, k: ('tut' if q['y']-h-r < iy(x+dx)+6 else 'avuc', (x+dx, max(iy(x+dx)+2, q['y']-h-r+k)), 1 if dx > 0 else -1)
        temas(K, kam, [(x, q['y'], 26, 6, .7*(1-h/14))]); CO.cocuk(K, kam, t, x, q['y'], q['sc'], tip=q['tip'], ziplama=h, sol=e(-24, 0), sag=e(26, 10), sol_ard=True, sag_ard=True, egil=-s_*.10*yak+.03*math.sin(t*3.+j), bas_rot=.06*math.sin(t*3.3+q['f'])-s_*.07*yak, bas_yon=-s_ if j < 2 else -1, bakis=(-.45*s_, -.7), agiz=KO.sarki(t, j+2, 1., 1.1), kas=.4, gul=.5*(j == 2), govde='sI_c_govde2' if hop > .5 else 'sI_c_govde', golge=.12)
def ip_kare(t, kam):
    K = levha('sI_esik').ciz(kam); koy(K, 'sI_sove', 100, -93, kam, sc=.94, ton=(.60, .57, .60)); koy(K, 'sI_esik2', 0, 0, kam); at_grubu(K, kam, t, bakis=(.6, .2)); Lh = [p for i in range(5) for p in el_yeri(t, i)[2:]]; YM = cekenler(K, kam, t, range(4)); halat(K, kam, t, Lh); IN.yumruklar(K, kam, YM)
    itisenler(K, kam, t, Lh); kucuk_koy(K, kam, t, kucuk_itis)
    return K
def kam_ip(t): u = kis((t-tCOC)/(tTAM-1.05-tCOC)); z = 2.36+.28*io(u); a, b = el(t, 2., 6); return PX(t)+206-26*io(u)+a/z, -186-6*io(u)+b/z, z
# ---------------------------------------------------------------- "Atın ayaklarına tekerlek taktılar"
def teker_yol(t): return 250*(1-float(cik(kis((t-tTEK+.98)/.98)))**1.06) if t < tTEK else 0.
def usta(K, kam, t):
    """yakın tekeri iten adam (arkada) ve küçük çocuk; oturunca çocuk alnını çarpar, başını kaldırıp ata bakar"""
    wx = XC+W_(t)+teker_yol(t); it = sg1(t, tTEK, tTEK+.10); d = sg1(t, tTEK+.20, tTEK+.50); X = wx+152+18*d; yr = -(teker_yol(t)); ay = IN.adimlar(yr, 34, 8); temas(K, kam, [(X+dx, 4, 22, 5, .7) for dx, _ in ay]); IN.insan(K, kam, t, X, 4, 'kahve', 'sI_bas_s3', 'bordo', bsc=.94, yat=-.50*(1-d)+.05*d-.10*O.zarf(t, tTEK, .03, .02, .15), cok=16*(1-d), kal=8*(1-d), ayak=tuple((dx+10, k) for dx, k in ay), diz=-1, sol=(wx+38+24*d, -112-24*d), sag=(wx+60+34*d, -84-40*d), el='avuc', dirsek=(-1, -1), yon=-1, bakis=(-.8, .5) if d < .5 else (-.8, -.7), agiz=.12+.3*d, kas=1.3, tohum=2., golge=.12)
def kucuk_teker(t):
    wx = XC+W_(t)+teker_yol(t); it = O.zarf(t, tTEK, .03, .03, .16); u = sg1(t, tTEK+.26, tTEK+.50); x = wx+110-9*it+8*u; h = 3*abs(math.sin(t*8.4))*(t < tTEK-.05); return x, 26., 1.0, dict(ayna=True, govde='sI_c_govde2' if t < tTEK-.03 and math.sin(t*16.8) > 0 else 'sI_c_govde', ziplama=h, egil=-.17*(1-u)-.10*it, sol=('avuc', (wx+58, -90), 1) if u < .5 else ('avuc', 1.9, .3), sag=('avuc', (wx+61, -62), 1) if u < .5 else ('avuc', 1.1, -.4), sol_ard=False, sag_ard=False, bakis=(-.7, .3) if u < .5 else (-.6, -1.), agiz=.14+.40*u, gul=.7*u, kas=.2+.6*u, bas_rot=.10*u-.05, kirp=O.zarf(t, tTEK, .03, .05, .10))
def cekicci(K, kam, t):
    """arabanın öte yanından eğilip dingilin kamasına vuran adam"""
    k = max(O.zarf(t, tTEK-.05, .30, .10, .10), 0.); ind = kis((t-tTAK+.09)/.09)*(t < tTAK+.02)+(1-sg1(t, tTAK+.05, tTAK+.40))*(t >= tTAK+.02); X = XC+W_(t)+34; a = -2.05+1.62*ind; h = (X-22-10*ind, -238+58*ind); L = 62; IN.insan(K, kam, t, X+14, -74, 'bordo', 'sI_bas_a2', 'lacivert', yat=-.12-.24*ind, cok=10+16*ind, diz=-1, sol=h, sag=(X+4, -168+20*ind), el=('tut', 'avuc'), dirsek=(-1, 1), yon=-1, bakis=(-.3, 1.), agiz=.25*ind, kas=1.4, tohum=1., golge=.12); koy(K, 'sI_tokmak', *h, kam, rot=math.pi-(-a) if False else a+math.pi/2+.55*0, golge=.12)
def teker_kare(t, kam):
    K = levha('sI_esik').ciz(kam); don_ = lambda: None
    if t < tTEK+.02:      # teker takılmadan önce arabanın burnu kütüğün üstünde
        cekicci(K, kam, t); at_grubu(K, kam, t, on=False, ip=False, bakis=(.5, .8)); x = XC+W_(t); koy(K, 'c_tugla_3', x-44, -16, kam, sc=3.0, ton=(.5, .5, .55)); usta(K, kam, t); wx = x+teker_yol(t); temas(K, kam, [(wx, 2, 46, 7, .8)]); teker_koy(K, kam, wx, -R_+2, teker_yol(t)/R_)
    else: cekicci(K, kam, t); at_grubu(K, kam, t, ip=False, bakis=O.gec(t, [(0, (.5, .8)), (tTAK+.1, (.7, .2))], .2)); usta(K, kam, t)
    kucuk_koy(K, kam, t, kucuk_teker); F = K[0]; x = XC+W_(t)
    for tt, g in ((tTEK, .55), (tTAK, .3)): O.toz(F, kam, x, 2, t, tt, en=130, yuk=44, n=14, sure=1.0, guc=g, renk=(.58, .64, .66), tohum=int(tt*7) % 50); 
    O.kivilcim(F, kam, x, -R_, t, tTAK, n=10, hiz=150, sure=.4, r=2., tohum=4); return K
def kam_teker(t): u = kis((t-tTOZ1+.4)/(tBOY-tTOZ1+.3)); z = 2.92+.16*io(u); a, b = el(t, 2., 3); s = O.sars(t, [(tTEK, 9.), (tTAK, 7.)]); return -556-8*io(u)+(a+s[0])/z, -146+(b+s[1])/z, z
# ---------------------------------------------------------------- "boynuna ip geçirdiler"
def kement(t):
    """halkanın merkezi, yarıçapı, sıkılması: havada açılır, kulakların üstünden iner, boyna oturur"""
    u = kis((t-tBOY-.02)/(tIPG-.05-tBOY-.02)); yer = at_yeri(t)[0]; b = yer(426, 806); a = (-352., -452.); p = kis(u/.62); q = kis((u-.55)/.45); x = a[0]+(yer(442, 610)[0]-a[0])*io(p); y = a[1]+(yer(442, 604)[1]-a[1])*cik(p)-34*math.sin(math.pi*p); x += (b[0]-x)*io(q); y += (b[1]-y)*gir(q)**.7 if q > 0 else 0.; return (x, y), 62-19*io(q), 17+6*q, u
def boyun_kare(t, kam):
    K = levha('sI_esik').ciz(kam); sik = sg1(t, tIPG-.05, tIPG+.10); (cx, cy), rx, ry, u = kement(t); T, r = araba_nokta(t); yer, ra = at_yeri(t); bitti = t >= tIPG-.05; X = -318.; cek = sg1(t, tIPG-.06, tIPG+.16); kol = O.zarf(t, tBOY-.10, .16, .16, .30)
    def yay_(on): th = np.linspace(0, math.pi, 13) if on else np.linspace(math.pi, 2*math.pi, 13); O.ip(K, kam, [(cx+rx*math.cos(v), cy+ry*math.sin(v)+3*math.sin(2*v+t*9)*(1-u)) for v in th][::2], kalin=6.4, gergin=1., t=t, golge=.3 if on else 0., **IPR)
    if not bitti and u > 0: yay_(False)
    at_grubu(K, kam, t, ip=bitti, bakis=O.gec(t, [(0, (.7, .2)), (tBOY+.10, (.9, -.6)), (tIPG+.12, (.55, .5)), (tIPG+.55, (.8, .15))], .13, 0, .05), kirp=O.zarf(t, tIPG-.02, .05, .07, .12))
    if not bitti and u > 0: yay_(True)
    e1 = (X-52-20*cek-16*kol, -236-150*kol+30*cek); e2 = (X-14-22*cek-10*kol, -214-150*kol+26*cek); Lh = [e1, e2]; son = yer(478, 836) if bitti else (cx+rx, cy)
    if u > 0: O.ip(K, kam, [son]+Lh+[(X+40, -110), (X+74, -20)], kalin=6.8, gergin=.35+.65*cek, t=t, titre=2.4*O.zarf(t, tIPG, .03, .05, .5), sark=90, golge=.3, **IPR)
    IN.insan(K, kam, t, X, 0, 'bordo', 'sI_bas_a2', 'lacivert', yat=-.16*kol+.42*cek, cok=8+16*cek, kal=14*cek, ayak=((-36, 0), (16, 0)), sol=e1, sag=e2, yon=-1, bakis=(-.9, -.6), agiz=.35*kol+.15, kas=1.3, dirsek=(1, 1), tohum=1., golge=.12); IN.yumruklar(K, kam, []); return K
def kam_boyun(t): u = kis((t-tBOY+.2)/(tCOC-tBOY+.2)); z = 2.42+.12*io(u); a, b = el(t, 2., 4); s = O.sars(t, [(tIPG, 8.)]); return -548-14*io(u)+(a+s[0])/z, -428+4*io(u)+(b+s[1])/z, z

"""A: atın içi, demir, "Duydun mu?"; kapağın aralığından dışarı; dört demirde dört geri sıçrama; üç yüz bize bakar; atın gözünün karanlığı."""
from motor import *
from zaman import A, hikaye, Z
from cerceve import genis
import cerceve, oyun as O, at_goz
from at import at
try: import ic2 as IC
except ImportError: import ic as IC
AD = '164v' if os.path.exists(f'{VERI}/duzey/164v.json') and os.path.exists(f'{VERI}/duzey/c_164v.json') else 'x164v'
DEM = [d for d in Z['DEMIR'] if d < A('A04')]                                     # 1.62 + dört vuruş (bu sahnede donma yok: video zamanı = hikâye zamanı)
D0, D4 = DEM[0], DEM[1:5]; tBIZ = A('A01')-.12; tDIS = A('A02')-.06; tCEK = A('A02@çektiler'); tC2 = A('A03@çektiler'); tY1, tY2, tY3 = A('A04')-.30, A('A04@aptal')-.12, A('A04@mıydı')-.10; tAT = A('A05')-.16; tB = A('B01')-.5
OLAY = [(0, 'dinle'), (D0+.10, 'suclu'), (tBIZ, 'biz')]
# ---------- kameralar: içerisi (ic dünyası) ve baskı (164v birimi)
def kam_ic(t):
    x, y, z = yol(t, [(0, (960, 560, 1.10)), (D0-.30, (960, 548, 1.02), io), (D0+.55, (985, 556, 1.10), io), (tBIZ+.55, (1080, 560, 1.22), io), (tDIS-.42, (1070, 575, 1.30), io), (tDIS+.02, (960, 807, 26.), gir)])
    a, b = el(t, 3.0, 1); s = O.sars(t, [(D0, 7.), (D0-.34, 9.)]); yur = 1-float(sg(t, D0-.42, D0-.26))                                     # at yürürken içerisi yalpalar, durunca öne savrulur
    return x+a/z+s[0]/z+yur*9*math.sin(t*4.1)/z, y+b/z+s[1]/z+yur*(7*abs(math.sin(t*8.2))-4)/z, z
SAG_, KAR = (415, 946), (430, 955)
def kam_dis(t):
    y = [(tDIS-.05, (418, 950, 15.)), (tDIS+.75, (505, 905, 2.75), cik), (tCEK-.10, (520, 895, 2.95), io), (tCEK+.40, (500, 905, 2.60), cik), (A('A03')-.05, (480, 930, 2.55), io), (A('A03@durdu')+.05, (424, 952, 5.2), git), (D4[0]-.05, (424, 953, 5.6), io)]
    for d, q in zip(D4, [(400, 960, 2.55), (490, 860, 1.42), (528, 735, .86), (528, 712, .52)]): y += [(d-.02, y[-1][1], io), (d+.17, q, cik)]
    y += [(tC2-.05, (500, 760, .62), io), (tC2+.45, (505, 770, .60), cik), (tY1-.22, (520, 800, .66), io), (tY1+.16, (548, 846, 9.5), git), (tY2-.16, (549, 845, 9.9), io), (tY2+.18, (512, 752, 9.0), git), (tY3-.16, (513, 751, 9.4), io), (tY3+.18, (858, 996, 9.4), git), (tAT-.10, (860, 994, 9.9), io), (tAT+.10, (1100, 780, 9.0), gir)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 5); s = O.sars(t, [(d, 15.) for d in D4]+[(tCEK, 13.), (tC2, 9.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def kam_at(t):
    x, y, z = yol(t, [(tAT+.08, (1360, 2560, 1.6)), (tAT+.42, (1738, 2392, 2.55), cik), (A('A05@Biliyorum')+.1, (1740, 2388, 2.72), io), (A('A05@oradaydım'), (1722, 2378, 3.5), io), (tB-.10, (1692.3, 2361.7, 105.), lambda u: git(u, 2.6))]); a, b = el(t, 1.6, 9); return x+a/z, y+b/z, z
def ic_kare(t):
    k = kam_ic(t); F = IC.ic(t, olay=OLAY, ses=D0, isik=kf(t, [(0, .35), (.7, 1.), (tDIS-.4, 1.), (tDIS, 2.2)]), karanlik=kf(t, [(0, .85), (.9, 0.)]), kam=k); F = yolbul(F, kam_ic, t, 30, .5)
    g = float(sg(t, tDIS-.17, tDIS-.01)); return O.ortu(F, g, (.93, .95, .97))
def dis_kare(t):
    k = kam_dis(t); K = genis(AD, k); F, E = K; x, y, z = k
    lx = kf(t, [(tDIS, -.6), (tCEK, .3), (D4[0], -.5), (D4[3], .5), (tC2, -.2), (tY1, .3), (tY3, -.3)])
    vurus_ = max([math.exp(-5.5*(t-d)) for d in D4 if t >= d] or [0.]); isikla(K, t, lx, -.45, guc=.95+1.3*vurus_, altin=1.05, cam=.7)
    O.halka(K, k, *KAR, t, A('A03@demir'), hiz=620, en=70, bukme=5, altin=2.6, omur=2.2, sik=3)
    F = F*(1+.10*vurus_); F = parla(F, .84, 16, .35)
    if z < .7:                                       # çerçeveli geniş plan: oda karanlık
        F *= (.12+.88*np.clip(1.25-np.sqrt((uu/.62)**2+(vv/1.15)**2), 0, 1))[..., None]*(1-float(sg(z, .55, .7)))+float(sg(z, .55, .7))
    if z > 4: F = odak(F, 0, 0, .55, 5., float(sg(z, 4, 8)))
    F = yolbul(F, kam_dis, t, 30, .5); g = 1-float(sg(t, tDIS-.02, tDIS+.30)); return O.ortu(F, g, (.93, .95, .97))
def at_kare(t):
    k = kam_at(t); K = levha('levha').ciz(k); u = O.vur(t, A('A05@Biliyorum')-.02, .16, 0, .06); b = tuple(p+(q-p)*kis(u, -.1, 1.1) for p, q in zip(at_goz.SAG, at_goz.BIZ)); kp = O.zarf(t, A('A05@Biliyorum')-.30, .08, .02, .12)*.9
    at(K, k, bakis=b, kirp=kp, bas=.045*u-.035, ard=True, t=t); F, E = K; isikla(K, t, kf(t, [(tAT, .8), (tB, -.3)]), -.4, guc=.9, altin=1., cam=.55); F = parla(F, .88, 14, .30); F = odak(F, 0, 0, .7, 5., float(sg(k[2], 3, 4.5))*(1-float(sg(k[2], 9, 16)))); F = yolbul(F, kam_at, t, 30, .5)
    return F*(1-float(sg(t, tB-.34, tB-.12)))
def kare(t, don=None):
    if t < tDIS: F = ic_kare(t); r = 1.
    elif t < tAT+.09: F = dis_kare(t)
    else: F = at_kare(t)
    return bitir(F, int(t*30), ken=1.)

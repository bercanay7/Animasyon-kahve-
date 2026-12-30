"""J25: herkes kalkmış; terzi kalmış. Fener ışığında Musa'nın sökülen kolunu diker, ipliği makasıyla keser. Aynı makas Çamurlu'da yeniden görünür."""
from ortak import *
from yardim import *
from beyler_ import *
from s_h import kf
from s_i import sofra_yan
from s_k import makas
K = lambda s, son=False: ykel('J25', s, son)
MX, MY, MS = 690, 452, 1.02                                                                # Musa
SX, SY, SS = 1262, 520, .96                                                                # Saruca
YR = [(838, 716), (872, 706), (906, 704), (940, 710), (972, 724)]                          # kolun üstündeki yırtık
def T0(): return y0('J25')-1.3
def T_dk(): return K('oturup')-.35                                                         # iğne girer
def T_ks(): return K('dikti', True)+.28                                                    # makas
N = 5
def bat(t):
    """Atılan dikiş (0..N) ve iğnenin çekilişi (0: bezde, 1: ip gergin)."""
    a, e = T_dk(), K('dikti')+.15; u = ln(t, a, e)*N; i = min(N-1, int(u)); f = min(1., u-i); return i+f, (sm(f, .15, .62)*(1-sm(f, .74, 1.)) if t < e else 1.*sm(t, e, e+.3)*(1-sm(t, T_ks()+.25, T_ks()+.8)))
def kam(t): return kf(t, (T0()+.2, (690, 563, .487)), (K('terzisiydi')+.1, (960, 545, .98)), (K('oturup')-.2, (975, 535, 1.10)), (K('sökülen')+.1, (980, 610, 1.62)), (T_ks()+.1, (985, 620, 1.74)), (T_ks()+.75, (955, 600, 1.34)), (T_ks()+1.7, (960, 640, 1.13)), (T_ks()+3., (960, 644, 1.12)))
def terzi(b, t):
    cx, cy, z = kam(t); T = T0(); d, c = bat(t); ks = T_ks(); b.save(); b.tasi(1920, 0); b.olc(-1, 1); kamera(b, cx, cy, z); oda(b)                      # ayna: Çamurlu'da aynı terzi aynı kolu aynı yandan tutar
    [bos_yer(b, x, 560, .62, .85, kal=1.15) for x in (-300, 40, 1640, 1980)]                # gidenlerin yeri teyelli kalmış
    ye = sm(t, ks+.35, ks+.95); bk = kf(t, (T, (.2, .55)), (K('biri'), (.2, .55)), (K('terzisiydi')+.3, (.85, .25)), (K('Belki'), (.85, .30)), (K('Musa')-.2, (.75, .75)), (ks+.4, (.75, .75)), (ks+.8, (.85, .10)))
    yarim(b, 'musa', MX, MY+3*math.sin(t*1.3), MS, 1, .03+.03*ye, uz=520, bak=bk, kas=.25+.2*ye, cat=lerp(.45, -.35, sm(t, K('Saruca')-.1, K('oturup'))), gul=lerp(-.3, 1.5, ye), goz=lerp(.92, .74, sm(t, K('Belki'), K('sökülen')))*kirp_goz(t, T+1.4, K('Saruca')+.6, K('kolunu')+.2, ks+1.5))
    ge = sm(t, K('biri')-.35, K('Saruca')+.15); xs = lerp(2640, SX, ge); eg = .05+.05*sm(t, K('oturup')-.4, K('oturup')+.2)*(1-ye)
    yarim(b, 'saruca', xs, SY+4*math.sin(t*1.7+1)+16*abs(math.sin(t*6.5))*(1-ge)*(ge > 0), SS, -1, eg, uz=640, bak=(lerp(.75, .8, ye), lerp(lerp(.35, .95, sm(t, K('Belki'), K('oturup'))), .1, ye)), kas=.3, gul=.8+.8*ye, goz=lerp(.92, .80, sm(t, K('oturup'), K('Musa')))*kirp_goz(t, K('Saruca')+.9, K('akşam')+.2, ks+1.1))
    sofra_yan(b, 330, 1640, 800, t=t)
    fener(b, 1492, 664, 1.5, 1.)
    [(b.parca(dik(x-17, 744, x+17, 790, 5), q, 'iplik', 90, 10, 10), [b.parca(dik(x-22, y-5, x+22, y+5, 3), rgb('8a5a30'), 'iplik', 94, 5, 5) for y in (744, 790)]) for x, q in ((404, rgb('a83a34')), (462, MUS))]
    # Musa'nın uzattığı kol; dirseğin üstünde yırtık, altından gömleğin beyazı
    A = KIM['musa']; ten = A['y']['ten']; kol(b, [(520, 676), (452, 838), (560, 786)], 100, 62, A['kaf'], h=100, ten=ten, els=2.1, tut=False)
    kol(b, [(806, 660), (936, 752), (1106, 772)], 112, 74, A['kaf'], h=112, ten=ten, els=2.2, tut=False, a=.10)
    ac = [max(0., min(1., 1-(d-i*1.0))) for i in range(5)]; w = [20*a*(.55+.45*math.sin(math.pi*(i+.5)/5)) for i, a in enumerate(ac)]
    ust, alt = [(x, y-v) for (x, y), v in zip(YR, w)], [(x+2, y+v+2) for (x, y), v in zip(YR, w)]
    if max(w) > .6: Q = egri([(YR[0][0]-14, YR[0][1]+4, 's')]+ust+[(YR[-1][0]+14, YR[-1][1]+6, 's')]+alt[::-1]); b.parca(Q, FIL, 'keten', 172, 6, -6); b.kordon(Q, kar(MUS, SIYAH, .45), 5, h=4, met=0); [b.ip(egri([(x+9*k, y-v), (x+9*k+5, y-v+9)], False), MUS, 3, .9, 2) for (x, y), v in zip(YR, w) if v > 6 for k in (-1, 1)]
    for i in range(int(math.ceil(d-.02))):                                                 # atılan dikişler: eğik, sık, koyu altın
        f = min(1., (d-i)*2.2); x, y = YR[min(4, i)]; [b.kordon(yol([(x+q-5, y-19), (x+q+6, y-19+40*f)]), rgb('8a3418'), 6.5, h=7, met=0) for q in (-10, 8)]
    # iğne ve iplik
    i = min(N-1, int(d)); px, py = YR[i]; nx, ny = lerp(px+30, 1128, c), lerp(py-16, 566, c)+6*math.sin(t*3)*(c > .9); so = t > ks+.02
    if T_dk() < t: q = egri([(px+4, py), (lerp(px+20, (px+nx)/2, c), lerp(py-20, (py+ny)/2+34*(1-c)+10, c)), (nx, ny)], False) if not so else None; (b.ip(q, rgb('8a3418'), 5, 1., 4, .7) if q else (b.ip(egri([(px+4, py), (px+26, py-24), (px+44, py-8+30*ln(t, ks, ks+.4))], False), rgb('8a3418'), 5, 1., 4, .7), b.ip(egri([(nx, ny), (nx-30, ny+50), (nx-22+10*math.sin(t*4), ny+104)], False), rgb('8a3418'), 5, 1., 4, .7)))
    C = KIM['saruca']; te = C['y']['ten']; bz = ge
    if bz > .6: b.kat(sm(bz, .6, .95)); igne(b, nx+16, ny-10, 62, 2.30, 7); kol(b, [(xs-128, 712), (lerp(xs-96, xs-58, c), lerp(858, 826, c)), (nx+44, ny-22)], 88, 50, C['kaf'], h=182, ten=te, els=1.9, a=-2.6); b.restore()
    # makas: sofradan kalkar, ipliği keser
    m = sm(t, ks-.75, ks-.15)*(1-sm(t, ks+.45, ks+1.05)); hx, hy = lerp(1330, 1252, m), lerp(792, 716, m); ax, ay = lerp(1.62, 1.571, m), .0; ag = .24*(1-sm(t, ks-.10, ks+.02))*m+.03          # makas masanın hizasında, terzinin boynundan uzakta
    makas(b, hx-20, hy-20*(1-m), .62, -1.571+.10*(1-m), ag); (b.kat(sm(ge, .90, .995)), kol(b, [(xs+140, 700), (xs+240, 846), (hx+92, hy+6)], 84, 50, C['kaf'], h=186, ten=te, els=1.9, a=math.pi+.1), b.restore()) if ge > .9 else None
    ad = sm(t, K('Saruca')-.1, K('Saruca')+.4)*(1-sm(t, K('oturup')-.35, K('oturup')+.05)); ((b.save(), b.tasi(1250, 0), b.olc(-1, 1), b.tasi(-1250, 0), adlik(b, 'Terzi Saruca', 1250, 268, rgb('8e3b46'), ad, 50), b.restore()) if ad > 0 else None); b.restore(); return cx, cy, z
def L_(t, q):
    cx, cy, z = q; ti = 1+.05*math.sin(t*11)*math.sin(t*3.7); return isik_((-.42, -.62, .62), (.66, .60, .66), (.19, .19, .30), (.05, .05, .08), [(960-(1492-cx)*z, (720-cy)*z+540, 180*z, 860*z, tuple(1.05*ti*v for v in (1.0, .60, .27)))], (960, 200, 1300, ((150, 130, 160), (80, 74, 116), (24, 26, 54)), (0, .4, 1), .45), 1.14, ruz=.15, parla=.6)
def sahne(t, S): b = Bez(S); q = terzi(b, t); return b, L_(t, q), None
kare = kareci(sahne)

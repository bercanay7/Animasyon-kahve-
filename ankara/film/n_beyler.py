"""J10-J15: Musa'nın sofrası. Kaftanların altından bir an kızıl çıkar; Musa kime baksa onun yeri teyelli bir boşluk olur. Sonra biri gerçekten boşalır, öbürünün sahanı kayar, kalanlar uzaklaşır."""
from ortak import *
from beyler_ import *
from s_h import kf
from s_i import sofra_yan, sahan, minder_ot
from s_j import _j_oda, MUSA_L
K0 = lambda s, son=False: ykel('J10', s, son)
K5 = lambda s, son=False: ykel('J15', s, son)
def T0(): return y0('J10')-1.4
Y_ = [('bey0', 250, .62, 1), ('bey1', 530, .64, 1), ('evrenos', 1400, .70, -1), ('bey2', 1690, .62, -1)]
def BAK(): a, c = K0('her birine')-.15 if False else K0('Belki')+.55, K0('Bu'); d = (c-a)/4.; return [a+d*i for i in range(4)]      # sırayla kime bakıyor
def uz_(t): return sm(t, K5('Kalanlar')+.1, y1('J15')+.9)
def kam(t):
    B = BAK(); q = uz_(t); return kf(t, (T0(), (960, 545, 1.0)), (K0('beylere'), (960, 550, 1.05)), (K0("Süleyman'ın")-.6, (560, 560, 1.36)), (K0('beyiydi')+.2, (1420, 560, 1.36)), (B[0]-.05, (330, 545, 1.75)), (B[1], (520, 545, 1.78)), (B[2]-.25, (560, 545, 1.78)), (B[2]+.35, (1370, 540, 1.78)), (B[3]+.3, (1600, 545, 1.78)), (K0('Bu')+.15, (1010, 500, 1.70)), (K0('gidecek')+.3, (960, 500, 1.80)), (K5('Kimini')-.1, (800, 545, 1.30)), (K5('kiminin'), (740, 560, 1.26)), (K5('Kalanlar'), (900, 555, 1.06)), (y1('J15')+1., (960, 572, .85)), (y1('J15')+2., (960, 572, .83)))
def masa(b, t):
    B = BAK(); q = uz_(t); X = lambda x: 960+(x-960)*(1+.55*q); cx, cy, z = kam(t); b.save(); kamera(b, cx, cy, z)
    oda(b)
    [minder_ot(b, X(x), 815, 170, c) for x, c in ((250, rgb('7a3a4a')), (530, rgb('8a6a2a')), (1400, rgb('4a5a6a')), (1690, rgb('3f6f4a')))]; minder_ot(b, 960, 800, 300, rgb('8c2230')); hg = sm(t, K0('hangi')-.15, K0('hangi')+.25)*(1-sm(t, K5('Kimini')-.55, K5('Kimini')-.2)); ol, ml = K5('öldürttü'), K5('malını')
    gz = kf(t, (T0(), (.0, .1)), (K0('çevresindeki')-.2, (0, .1)), (K0('çevresindeki')+.2, (-.85, .1)), (K0('bakti' if False else 'beylere')+.35, (.85, .1)), (B[0]-.4, (.85, .1)), (B[0], (-.95, .1)), (B[1]+.5, (-.7, .1)), (B[2]-.1, (.8, .1)), (K0('Bu')-.1, (.95, .1)), (K0('Bu')+.3, (-.1, .2)), (K0('gece'), (-.6, .15)), (K0('gidecek')+.2, (.6, .15)), (ol-.25, (-.75, .2)), (ml+.2, (-.95, .25)), (K5('Kalanlar')+.2, (-.95, .1)), (K5('ondan')+.3, (.95, .1)), (y1('J15')+.6, (0, .5)))
    yarim(b, 'musa', 960, 470, .92, 1, .02*math.sin(t*1.2), uz=480, cat=.9-.7*sm(t, y1('J15'), y1('J15')+.8), bak=gz, kas=-.05+.35*hg, goz=.95*kirp_goz(t, B[0]-.5, K0('Bu')-.05, K5('Kalanlar'))); [kol(b, [(960+z*170, 670), (960+z*250, 800), (960+z*110, 742)], 96, 60, MUS, h=98, ten=KIM['musa']['y']['ten'], els=2.1) for z in (-1, 1) if z > 0 or not ml-.63 < t < ml+1.38]
    kor = sm(t, K5('Kalanlar')-.1, K5('Kalanlar')+.4)
    for i, (k, x, s, yo) in enumerate(Y_):
        bo = sm(t, B[i]-.05, B[i]+.22)*(1-sm(t, B[i]+.62, B[i]+1.0)) if i < 9 else 0; bo = max(bo, hg); dus = ln(t, ol-.12, ol+.36) if i == 1 else 0; bo1 = 1. if dus >= 1 else bo; f = K0("Süleyman'ın")-.55+.38*i; kz = sm(t, f, f+.25)*(1-sm(t, f+.85, f+1.35)); r = kar(KIM[k]['kaf'], SUL, .92*kz); XX = X(x)+3.2*kor*math.sin(t*(37+3*i)); g = 1-bo1
        bos_yer(b, X(x), 545 if k == 'evrenos' else 560, s, bo1*(1-.0*kor)); 
        if g > .02 and dus < 1:
            b.save() if g >= 1 else b.kat(g); b.save(); b.tasi(0, 560*dus*dus); bey(b, k, XX, 545 if k == 'evrenos' else 560, s, yo, t, r, a=(.0 if i != 1 else .35*dus)-.05*kor*1, bak=(lerp(.15, .9, kor), lerp(.5, .05, kor)), goz=(lerp(.85, 1.2, kor) if k != 'evrenos' else .04 if t > K5('Kalanlar') else .85)*kirp_goz(t, f+.4, B[i]-.2, ol+.5+.1*i), kas=.1+.8*max(kor, sm(t, ol, ol+.3)*(i != 1)), cat=lerp(.2, -.5, kor), agiz=0); b.restore(); b.restore()
    sofra_yan(b, X(110), X(1810), 800, None, t); q0 = sm(t, ml-.35, ml+.65)
    for i, (x, n) in enumerate(((250, 1), (470, 0), (720, 2), (960, 3), (1180, 1), (1690, 0))): sahan(b, lerp(X(x), 770-96*(1-i), q0) if i < 2 and q0 > 0 else X(x), 772-(9 if i < 2 else 0)*q0, 72, n)
    # öldürttü: sarığı sofrada kalır
    if t > ol-.1: d = ln(t, ol-.05, ol+.4); hz = 1-(1-d)**2; b.kat(sm(t, ol-.1, ol-.04)); b.save(); b.tasi(X(545), lerp(500, 754, d*d)-26*math.sin(math.pi*ln(t, ol+.4, ol+.62))); b.don(.32*hz); sarik(b, 0, 0, 80, 56, rgb('f0e6d0'), KIM['bey1']['sar']['tepe'], n=5, tepeh=30, tohum=92); b.restore(); b.restore()
    # malını aldı: sarı kol iki sahanı kendine çeker
    if ml-.75 < t < ml+1.5: b.kat(sm(t, ml-.75, ml-.63)*(1-sm(t, ml+1.38, ml+1.5))); k_ = sm(t, ml-.63, ml-.30)*(1-sm(t, ml+.75, ml+1.38)); hx = lerp(lerp(820, 600, k_), 800, q0) if q0 < 1 else lerp(820, 800, k_); hx = lerp(840, hx, k_) ; lx = lerp(330, 690, q0); hx = lerp(850, lx+170*(1-q0)*.0+60, k_); kol(b, [(lerp(790, 800, k_), 671), (lerp(716, min((800+lx+60)/2, 730), k_), lerp(752, lerp(738, 742, q0), k_)), (lerp(850, lx+60, k_), lerp(742, 764, k_))], 95, 60, MUS, h=lerp(150, 164, k_), ten=KIM['musa']['y']['ten'], els=2.1, a=lerp(math.pi*.0, math.pi, sm(k_, .15, .5))); b.restore()          # öndeki kol, sofradaki koldan karışarak ayrılır
    b.restore()
GEC = dict(MUSA_L, key=(.30, -.70, .56), kr=(.46, .54, .86), ort=(.14, .17, .30), yer=(.05, .05, .09), arka=(960, 200, 1300, ((120, 140, 200), (60, 74, 130), (20, 26, 56)), (0, .4, 1), .45), nok=[(960, 470, 260, 520, (.42, .24, .10))])
def isik_b(t): return harman(MUSA_L, GEC, sm(t, K0('hangi')-.2, K0('hangi')+.35)*(1-sm(t, K5('Kimini')-.6, K5('Kimini')-.1)))
def sahne(t, S): b = Bez(S); masa(b, t); return b, isik_b(t), None
kare = kareci(sahne)

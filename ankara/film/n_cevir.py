"""I15: Mehmed izin verdi. Akçe sofrada fır döner: bir yüzü sarı, bir yüzü kızıl. Hangisi düşerse düşsün; el akçenin üstüne kapanır."""
from ortak import *
from yardim import *
from s_h import kf
import s_i8, s_i
K5 = lambda s, son=False: ykel('I15', s, son)
MX, MY, AR = 960, 654, 118                                                                 # akçe: ayakta, sofranın üstünde
def T0(): return y0('I15')-1.0
def T_el(): return K5('eksilecekti')+.18                                                   # elin kapandığı an
def aci(t):
    """Akçenin dönüşü (yarım tur = bir yüz). Güven derken sarı yüz bize bakar; hesap derken hızlanır; Kim yenilirse: sarı, yenilsin: kızıl."""
    q = [(T0()-.1, 0.), (T0()+1.0, .0), (K5('verdi')+.2, 3.0), (K5('kardeşine')+.1, 6.0), (K5('güvendi')+.45, 6.10), (K5('hesabı'), 8.0), (K5('basitti')+.4, 12.0), (K5('yenilirse')+.05, 14.0), (K5('yenilsin')-.05, 14.12), (K5('yenilsin')+.25, 15.0), (K5('bir')-.1, 15.10), (T_el()+.1, 19.4)]
    return float(np.interp(t, [a for a, _ in q], [v for _, v in q]))
def _yuz_akce(b, kim, r, yan=0.):
    """Akçenin yüzü: kendi renginde, içinde o kardeş."""
    c = KIM[kim]['kaf']; b.parca(daire(0, 0, r), GUM, 'atlas', 118, 12, 10); D = daire(0, 0, r*.86); b.parca(D, kar(c, FIL, .16), 'kadife', 126, 10, 6); b.save(); b.kirp(D); b.tasi(0, r*.10); yarim(b, kim, 0, -r*.12, r/245., 1, 0., uz=430, bak=(.0, .0), kas=.2); b.restore(); b.kordon(D, ALTIN, 6, h=5)
    if yan > 0: b.parca(daire(0, 0, r+1), kar(GUM, SIYAH, .12), 'atlas', 140, 12, 10, a=yan)          # yan dönerken yalnız gümüş kenarı görünür
GUM = rgb('ced3da')
def akce(b, t):
    a = aci(t); c = math.cos(math.pi*a); k = abs(c); i = int(round(a)) % 2; el = sm(t, T_el()-.14, T_el()+.02)
    if t > T_el()+.14 or t < T0()+.80: return
    b.kat(1-sm(t, T_el()+.02, T_el()+.14)); b.tasi(MX, lerp(MY, 784, el)); b.C.drawPath(daire(0, (AR+10)*(1-el), AR*(.35+.6*k), 13), _p(Color=renk((10, 10, 0), .45*(1-el)), MaskFilter=bul(8))); b.don(.05*math.sin(t*9)*(k < .97)); b.olc(lerp(max(.10, k), 1.1, el), lerp(1., .20, el))          # el üstüne inerken yere yatar
    _yuz_akce(b, ('musa', 'suleyman')[i], AR, 1-sm(k, .16, .40)); b.restore()
def oda_(b, t):
    b.save(); b.tasi(0, 0); bas(b, 'oda11', s_i8._oda11, 1.3, pay=60); b.save(); b.kirp(s_i8._pen11(3)); b.parca(dik(780, 60, 1140, 500), rgb('2a3568'), 'atlas', 1, 1, 0); yildizlar(b, 14, 5, 420); b.restore(); b.restore()
def cevir(b, t):
    a = T0(); bs, kb = K5('hesabı'), K5('Kim'); e = T_el(); g = sm(t, K5('kardeşine')-.2, K5('güvendi'))*(1-sm(t, K5('Belki de')-.1, bs+.3)); h = sm(t, bs-.2, K5('basitti')+.2); v = sm(t, e+.15, e+.7)
    cx, cy, z = kf(t, (a, (960, 540, 1.04)), (K5('güvendi'), (960, 520, 1.16)), (K5('Belki de'), (960, 516, 1.18)), (kb+.2, (960, 480, 1.52)), (e, (960, 486, 1.58)), (e+2.2, (960, 480, 1.66)))
    b.save(); b.tasi((960-cx)*.2, (540-cy)*.35); b.tasi(960, 540); b.olc(1+(z-1)*.45); b.tasi(-960, -540); oda_(b, t); b.restore(); b.save(); kamera(b, cx, cy, z)
    dy = 5*math.sin(t*37)*math.exp(-9*max(0, t-e))*(t >= e); iz = .35*math.sin(math.pi*aci(t))*(1-g)*(1-v)
    yarim(b, 'mehmed', 960, 352+3*math.sin(t*1.4)+dy, 1.12, 1, .0, uz=620, bak=(iz*.5, lerp(lerp(.85, .75, g), .0, v)), kas=lerp(.35, -.15, h)-.1*v, cat=lerp(-.15*g, .55, h), gul=lerp(1.6*g, -.35, h), goz=lerp(lerp(.92, 1.0, g), .74, h)*kirp_goz(t, a+1.6, K5('Belki de')+.2, e+1.0), agiz=0)
    s_i.sofra_yan(b, 60, 1860, 800, t=t)
    # el: verdi sözünde akçeyi çevirir, sonda üstüne kapanır
    f = sm(t, a+.35, a+.75)*(1-sm(t, K5('verdi')+.1, K5('verdi')+.7)); M = KIM['mehmed']; tM = M['y']['ten']; el = sm(t, e-.30, e)
    kol(b, [(690, 640), (560, 850), (lerp(720, 800, f), lerp(790, 742, f))], 112, 66, M['kaf'], h=112, ten=tM, els=2.2, tut=False, a=-.15)
    if t > e-.02:                                                                          # yassılan akçenin kenarı elin altından görünür
        b.C.drawPath(daire(MX, 796, AR*1.12, 20), _p(Color=renk((10, 10, 0), .4), MaskFilter=bul(8))); b.parca(daire(MX, 786, AR*1.10, 21), kar(GUM, SIYAH, .22), 'sirma', 116, 9, 8); b.kordon(daire(MX, 786, AR*.96, 16), SUL, 5, h=4)
    akce(b, t); hx, hy = lerp(1210, 1000, el), lerp(790, 756+dy, el)-150*math.sin(math.pi*sm(t, e-.34, e+.02)); kol(b, [(1230, 640), (1372, 860), (hx+30, hy)], 112, 66, M['kaf'], h=136, ten=tM, els=2.5 if t > e-.3 else 2.2, tut=False, a=math.pi+.05)
    b.restore(); return cx, cy, z
def L_(t, q):
    cx, cy, z = q; a = aci(t); i = int(round(a)) % 2; k = abs(math.cos(math.pi*a)); s = 1-sm(t, T_el()-.05, T_el()+.10); c = ((1.5, 1.02, .26), (1.5, .24, .16))[i]; h = sm(t, K5('hesabı')-.2, K5('basitti')+.3); g = (.30+.55*h)*(.35+.65*k)*s
    return isik_((-.10, -.72, .66), tuple(lerp(p, r, h) for p, r in zip((1.0, .84, .62), (.46, .48, .56))), (.27, .26, .32), (.10, .08, .06), [((MX-cx)*z+960, (MY-40-cy)*z+540, 130*z, 640*z, tuple(g*v for v in c))], (960, 300, 1500, ((230, 200, 150), (150, 120, 96), (50, 50, 66)), (0, .4, 1), .5), 1.06, ruz=.2, parla=.6)
def sahne(t, S): b = Bez(S); q = cevir(b, t); return b, L_(t, q), None
kare = kareci(sahne)

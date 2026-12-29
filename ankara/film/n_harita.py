"""I13 ve I14'ün başı: uzun yol. Aynı ülke haritası (G01), aradan yıllar geçmiş: kızıl iki yakada, yeşil doğuda.
Musa sarı ipliğini kısa yola sürer, kızıl sınırda durur, güneye döner; Karaman çadırına dalarız. Sonra çadırdan geri çıkılır, iplik kuzeye çıkar, ekmek kabuğundan kayık denizi geçer (n_izin'de sininin üstünde kurulan plan burada yapılır)."""
from ortak import *
from s_h import kf
import s_g
from s_g import RUM, BUR, AMA, BEY, merkez
from n_izin import kabuk
A_ = lambda s, son=False: ykel('I13', s, son)
B_ = lambda s, son=False: ykel('I14', s, son)
def T0(): return y0('I13')-.9
def T_da(): return A_("Osmanlı'nın")-.30                                                   # çadıra dalış
def T1(): return y0('I14')-1.05
def T_kiyi(): return B_('Karadeniz')-.12
def T_son(): return B_('asker')-.35
KAR_ = (1230, 762)                                                                         # Karaman çadırının ağzı
KISA = [(1300, 470), (1210, 452), (1120, 446), (1062, 452)]
GUNEY = [(1062, 452), (1046, 505), (1064, 580), (1078, 660), (1130, 738), (1228, 768)]
KUZEY = [(1228, 768), (1130, 738), (1078, 660), (1064, 570), (1062, 450), (1064, 366), (1052, 330)]
DENIZ = [(1052, 330), (1000, 236), (880, 172), (760, 176), (650, 248), (604, 330)]
def _sabit(b):
    """Yerinde duran parçalar: beylikler, kızıl, yeşil."""
    for j, (P, col, dx, dy) in enumerate(BEY):
        M = merkez(P); b.save(); b.tasi(dx, dy); b.parca(egri(P), kar(rgb(col), rgb('c8b48e'), .42 if j != 3 else .12), 'kece', 12, 26, 11); b.dikis(egri([tuple(M+(np.array(q)-M)*.90) for q in P]), kar(rgb(col), KEMIK, .55), 14, 9, 4, .9); b.restore()
    for P, col in ((RUM, SUL), (BUR, SUL), (AMA, MEH)):
        p = egri(P); M = merkez(P); b.save(); b.tasi(0, -9); b.parca(p, col, 'kadife', 42, 34, 24)
        if col is SUL: b.save(); b.kirp(p); [gunes_(b, M[0]+dx, M[1]+dy, 25, ALTIN, rgb('7a1626'), 46, 24) for dx, dy in ((-170, -34), (-60, 24), (52, -36), (160, 22), (-172, 80), (54, 90), (-60, -100))]; b.restore()
        b.dikis(egri([tuple(M+(np.array(q)-M)*.92) for q in P]), kar(col, KEMIK, .5), 15, 10, 4.6, 1.); b.kordon(p, ALTIN, 7, h=5); b.restore()
def zemin(b, t):
    bas(b, 'hrarka', s_g._hr_arka, 1.3, pay=290); bas(b, 'uysabit', _sabit, 1.9, pay=60)
    for j, (P, col, dx, dy) in enumerate(BEY): M = merkez(P); s_g.sancakcik(b, M[0]+dx-4, M[1]+dy+34, rgb(col), t, j, 1.35 if j == 3 else 1.)
def iz(b, P, u, faz=0.):
    """Musa'nın ardında kalan sarı dikiş."""
    if u <= .01: return
    Q = np.array(ornek(P, 120)); n = max(3, int(120*u)); p = yol(Q[:n]); b.C.drawPath(p, skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=13, Color=renk((40, 20, 10), .28), AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap)); b.dikis(p, MUS, 24, 13, 8.5, 1., 2.2)
def binek(b, t, P, u, hiz, s=.34):
    """Haritanın üstünde küçük atlı Musa."""
    x, y, a = yol_nokta(P, u); yo = -1 if math.cos(a) < -.05 else 1; b.boya(daire(x, y+4, 60*s/.34, 12), (20, 6, 16), .35, 8); return x, y, yo
def atli_(b, t, x, y, yo, hiz, s=.34, **i): atli(b, 'musa', x, y+4, s, yo, t*9.5, .06+.94*hiz, .35*hiz, at_=dict(col=DORU, ortu=rgb('7a4a1c'), boyun=.05), ifade=dict(dict(bak=(.8, 0), cat=.3, goz=1.), **i), bin=dict(pelerin=rgb('c98f1e'), ruz=.3+.7*hiz), t=t)
def yon_(t, A): return 1. if not A else 1-2*sm(t, *A)
def cekil(t, a, b_): return max(0., min(1., (t-a)*(b_-t)*8/((b_-a)**2)))
def kunye(b, ad, x, y, col, t, T): b.save(); b.tasi(x, y); b.olc(.52); s_g.levha(b, ad, 0, 0, col, t, T); b.restore()
def mehmed_(b, t, kg): b.boya(daire(1386, 474, 76, 15), (20, 6, 16), .4, 9); boydan(b, 'mehmed', 1386, 470, .50, -1, dict(bak=(.75, .1), goz=1.*kirp_goz(t, kg)), t=t, kol1=((-40, 62), (-6, 104)), kol2=((44, 66), (30, 112)))
def guney(b, t):
    T = T0(); a, dr, ge, on, gu, da = T+.55, A_('yoldan')+.05, A_('gitti', True), A_('Önce'), A_('güneye'), T_da(); u, v = sm(t, a, dr), sm(t, on-.35, da-.02)
    cx, cy, cz = kf(t, (T, (1180, 460, 1.34)), (dr, (1070, 450, 1.72)), (on-.30, (1064, 456, 1.80)), (gu+.35, (1140, 600, 1.72)), (da, (1218, 716, 2.10)), (da+.8, (1230, 754, 2.7))); b.save(); kamera(b, cx, cy, cz); zemin(b, t)
    mehmed_(b, t, T+1.5)
    kunye(b, 'Karaman', 1304, 622, rgb('2f7a86'), t, gu-.35); iz(b, KISA, u); iz(b, GUNEY, v); du = sm(t, dr+.15, dr+.45)*(1-sm(t, on-.45, on-.2))
    if v <= 0: x, y, yo = binek(b, t, KISA, u, 1.); hz = cekil(t, a, dr)
    else: x, y, yo = binek(b, t, GUNEY, v, 1.); hz = cekil(t, on-.35, da-.10)
    d = sm(t, on-.52, on-.22); yo = -1 if d < .5 else 1                                  # kızıl sınırda durur, atını çevirir
    b.save(); b.tasi(x, y); b.olc(max(.12, abs(math.cos(math.pi*d))), 1); b.tasi(-x, -y); b.kat(1-sm(t, da-.10, da+.06)); atli_(b, t, x, y, yo, hz, .34*(1-.72*sm(t, da-.32, da+.02)), kas=.7*du, cat=.3+.4*du, bak=(.8, -.2*du)); b.restore(); b.restore(); b.restore()
def kuzey(b, t):
    T = T1(); c, kd, ge, so = B_('Sonra')-.15, T_kiyi(), B_('geçti'), T_son(); u, w = sm(t, c, kd), sm(t, kd+.02, so+.25)
    cx, cy, cz = kf(t, (T-.2, (1230, 754, 2.4)), (c+.1, (1190, 660, 1.72)), (kd-.15, (1040, 400, 1.60)), (ge, (850, 300, 1.52)), (so+.2, (720, 320, 1.74)), (so+1.2, (690, 330, 1.86))); b.save(); kamera(b, cx, cy, cz); zemin(b, t); mehmed_(b, t, c+.9)
    yazi(b, 'Karadeniz', 856, 296, 92, rgb('eef6f2'), sm(t, kd-.35, ge+.05), 'atlas', 16, kont=rgb('2f6a80'))
    b.boya(daire(456, 396, 76, 15), (20, 6, 16), .4, 9); boydan(b, 'suleyman', 430, 392, .50, 1, dict(bak=(.2+.55*sm(t, ge-.2, ge+.2), -.1), kas=.5*sm(t, ge, ge+.3), goz=(1.+.15*sm(t, ge, ge+.3))*kirp_goz(t, ge-.5)), t=t, kol1=((-40, 62), (-6, 104)), kol2=((44, 66), (30, 112)))
    iz(b, KUZEY, u); iz(b, DENIZ, w); bi = sm(t, kd-.12, kd+.10)
    if bi < 1: x, y, _ = binek(b, t, KUZEY, u, 1.); b.kat((1-bi)*sm(t, c-.12, c+.12)); atli_(b, t, x, y, -1, cekil(t, c, kd), .34*(.65+.35*sm(t, c-.3, c+.2))); b.restore()
    if bi > 0: x, y, a = yol_nokta(DENIZ, w); b.save(); b.kat(bi); kabuk(b, x, y+3*math.sin(t*4), a+math.pi/2+.06*math.sin(t*3.1), .62+.10*(1-bi)); b.restore(); b.restore()
    b.restore()
def sahne(t, S): b = Bez(S); guney(b, t); return b, s_g.HARITA, None
def sahne2(t, S): b = Bez(S); kuzey(b, t); return b, s_g.HARITA, None
kare = kareci(sahne); kare2 = kareci(sahne2)

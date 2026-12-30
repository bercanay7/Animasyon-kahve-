"""I04'ün ikinci yarısı: n_kar'ın tersi. Aynı kar, aynı yer; bu kez kızıllar Musa'ya doğru gelir, yaklaştıkça sarıya döner. En önde sakalı yolunmuş ağa, yaya."""
from ortak import *
from yardim import *
from s_h import kf
import s_e
from s_i import _g_gok, _g_yer, GECEKAR
from n_kar import gen_sirt, MX, MY
KG = lambda s, son=False: ykel('I04', s, son)
def T0(): return KG('gitti')-.75
def kam(t): T = T0(); return kf(t, (T, (1180, 640, 1.34)), (KG('katıldı', True), (900, 640, 1.14)), (KG('Bu')-.1, (980, 636, 1.0)), (y1('I04')+1.6, (900, 640, 1.10)))
def gelenler(b, t):
    T = T0(); a = KG('arkasından')-.35
    for i in range(7):
        u = ln(t, a+.30*i, a+.30*i+3.6); v = 1-(1-u)**1.7
        if u <= 0: continue
        x0, y0_, x1, y1_ = 2060+90*(i % 3), 742+10*(i % 2), 1130+108*((i*3) % 7), 872+40*((i*2) % 3); s = lerp(.50, .82+.04*((i*2) % 3), v); X, Yy = lerp(x0, x1, v), lerp(y0_, y1_, v); r = kar(SUL, MUS, sm(v, .42, .72)); hz = max(0., min(1., (1-u)*3)); w = (t*2.+i*.3) % 1
        (bulut(b, X+140+110*w, Yy+8, .2+.28*w, rgb('eef1f8'), .7*(1-w)*sm(w, 0, .2)*hz, tohum=i+830, h=24, n=5) if hz > .1 else None); (s_e.sancak(b, X+84*s, Yy-6*s, s, r, t+i, -1, ruz=1.2) if i in (0, 3) else None); er(b, X, Yy, s, -1, t*8+i*1.9, hz*.8, r, (40, 47, 55, 61, 33, 38, 44)[i], t, hz, mizrakli=False)
def sahne_(b, t):
    T = T0(); cx, cy, z = kam(t); b.save(); b.tasi((960-cx)*.05, (560-cy)*.08); bas(b, 'ggok', _g_gok, 1., pay=120); b.restore(); b.save(); kamera(b, cx, cy, z); bolge(b, 'gyer', _g_yer, -900, 480, 2900, 1300, .7); gen_sirt(b); gelenler(b, t)
    [er(b, MX-250-150*i, MY-40+24*(i % 2), .84, 1, i, 0., MUS, 33+i, t+i, 0., mizrakli=False) for i in range(2)]; s_e.sancak(b, MX-200, MY-30, .96, MUS, t, 1, ruz=1.2)
    k, g = KG('katıldı'), KG('gidenler'); gu = sm(t, KG('geliyordu')-.3, KG('geliyordu')+.4); atli(b, 'musa', MX, MY, 1.0, 1, .4, .0, 0., at_=dict(col=DORU, ortu=rgb('7a4a1c'), boyun=.04+.03*math.sin(t*1.1), kulak=.4), ifade=dict(cat=lerp(.55, .05, gu), kas=.15+.5*sm(t, k-.2, k+.3)*(1-gu)+.3*gu, bak=kf(t, (T, (.8, .15)), (k+.6, (.75, .3)), (KG('arkasından')+.3, (.85, -.05)), (y1('I04')+2, (.85, .0))), gul=2.4*gu, agiz=.03*gu, goz=1.*kirp_goz(t, T+1.1, g+.2)), bin=dict(pelerin=rgb('c98f1e'), ruz=.7), t=t)
    # ağa: yaya, bir eli yolunmuş çenesinde
    q = ln(t, T-.3, k+.45); x = lerp(1500, 1010, 1-(1-q)**1.4); yu = min(1., (1-q)*4); boydan(b, 'aga', x, 1006, .94, -1, ifade=dict(bak=(.8, -.35), kas=.6, cat=-.3, goz=1.02*kirp_goz(t, k+.9, g+.7), sakalt='kisa', sboy=.18, agiz=.0), faz=t*7.2, yur=yu, kol2=((52, 60), (lerp(52, 76, 1), 8)), kol1=((-34, 74), (10, 130)), t=t, bas=.05+.10*sm(t, k+.35, k+.7)*(1-sm(t, k+1.1, k+1.5))); b.restore(); kar_yagisi(b, t, 100, a=1., ruz=-90)
def sahne(t, S): b = Bez(S); sahne_(b, t); return b, GECEKAR, None
kare = kareci(sahne)

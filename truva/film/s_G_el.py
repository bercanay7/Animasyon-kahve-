"""G04: göğe kalkan el (imza an). Yen ayrı kat: yukarıda başlar, sıyrılınca bilekteki ip izi görünür. Yıldızlar parmak aralarında yanar, altın ipliklerle parmaklara bağlanır.
el(K, x, y, sc, rot, yen, kapan)      x,y: avucun ekran yeri (1080p px); yen 0: iz örtülü, 1: sıyrılmış; kapan 0..1: parmaklar toplanır
uc_(i, x, y, sc, rot, kapan)          i. parmağın ucunun ekran yeri · YILDIZ: parmak aralarındaki yıldızların el birimiyle yeri
gok(t, kam, gece)                     gerçek levhanın göğü, gece 0..1"""
from motor import *
import portre as PO
from s_G_goz import Yama
AVUC = (84., 118.); UC = [(9, 66), (22, 32), (40, 9), (74, 13), (127, 58)]; AC = [(-13, -5), (-9, -3), (-1, -4), (12, -4), (13, -1)]; KOK = [(40, 100), (52, 88), (62, 80), (92, 74), (116, 100)]      # serçe, yüzük, orta, işaret, baş parmak
YILDIZ = [(16, 10, .95, 1), (60, -12, 1.15, 2), (116, 22, 1.0, 4)]                      # parmak uçlarının üstü: (x, y, boy, bağlandığı parmak)
AGIZ = [(63.4, 197), (64.6, 208), (67.6, 219), (73, 229.4), (81, 238.4), (91, 245.2), (102, 248.4), (112, 248.8), (121.4, 247.6)]     # yenin ağzı: kolun önünden geçen altın şerit
@functools.lru_cache(1)
def _katlar():
    """(kol+el, yenin arkası, yenin önü)"""
    p = parca('l_el_goge'); k, R, E = p.d[0]; h, w = R.shape[:2]; X, Y = lambda x: (x-p.x0)*k, lambda y: (y-p.y0)*k; q = lambda P: np.round(np.stack([X(np.array(P)[:, 0]), Y(np.array(P)[:, 1])], 1)*16).astype(np.int32)
    kol = np.zeros((h, w), np.uint8); cv2.fillPoly(kol, [q([(-9, -9), (200, -9), (138, 150), (127.6, 166), (126.4, 176), (129.4, 188), (132.4, 201), (132.6, 214), (129.8, 228), (126, 240), (122.4, 248.4)]+AGIZ[::-1]+[(63.2, 190), (62, 170), (0, 120)])], 255, cv2.LINE_AA, 4); on = np.zeros((h, w), np.uint8); cv2.fillPoly(on, [q([(30, 180), (62.6, 190)]+AGIZ+[(126, 247), (136, 243.4), (143, 235), (147.6, 224), (160, 190), (260, 190), (260, 400), (30, 400)])], 255, cv2.LINE_AA, 4)
    b, g, r = [R[..., i].astype(f32) for i in range(3)]; w_ = np.clip((g-np.maximum(r, b)-2)/7, 0, 1)*(E[..., 0] < 40); R = R.copy(); R[..., 0], R[..., 1], R[..., 2] = [(c*(1-w_)+g*q_*w_+.5).astype(np.uint8) for c, q_ in ((b, .50), (g, .24), (r, 1.12))]      # yeşil yen genç adamın kendi kaftanının bordosuna döner (el onun eli)
    ten = (R[..., 3] > 200) & (R[..., :3].min(2) > 100) & (E[..., 0] < 40); kum = (R[..., 3] > 200) & ((w_ > .5) | (E[..., 0] > 120)); tutar = (ten & (kol < 128)).sum() < .02*ten.sum() and (kum & (kol > 128)).sum() < .05*kum.sum()      # parça yeniden çizilir de yenin ağzı kayarsa ayırma: bütün parça, yen sabit
    if not tutar: kol[:] = 255; on[:] = 0
    kol, on = [cv2.GaussianBlur(v, (0, 0), 1.6).astype(f32)[..., None]/255 for v in (kol, on)]; ark = np.clip(1-kol-on, 0, 1); o = []
    for m, ad in ((kol, 'kol'), (ark, 'arka'), (on, 'on')):
        d = []; r, e, kk = R.astype(f32)*m, E.astype(f32)*m, k
        while min(r.shape[:2]) > 60: d.append((kk, (r+.5).astype(np.uint8), (e+.5).astype(np.uint8))); r, e, kk = [cv2.resize(v, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for v in (r, e)]+[kk/2]
        y = Yama('el_'+ad, k, p.x0, p.y0, d[0], p.mil); y.d = d; o.append(y)
    return o
def _yer(P, x, y, sc, rot, ayna=False): c, s = math.cos(rot)*sc, math.sin(rot)*sc; dx, dy = (P[0]-AVUC[0])*(-1 if ayna else 1), P[1]-AVUC[1]; return x+dx*c-dy*s, y+dx*s+dy*c
def _parmak(kapan, t=0.):                             # kukla iğneleri: kapan<0 parmakları açar (AC), >0 uçları avuca toplar; kökler ve bilek sabit
    P, Q = [], []
    for i, (u, k, ac) in enumerate(zip(UC, KOK, AC)):
        v = .5*(u[0]+k[0]), .5*(u[1]+k[1]); g = max(0., kapan)*(1. if i < 4 else .8); b = max(0., -kapan)+.10*math.sin(t*1.1+i*1.9); hx, hy = (84, 96) if i < 4 else (100, 96); P += [u, v, k]; Q += [(u[0]+(hx-u[0])*.34*g+ac[0]*b, u[1]+(hy-u[1])*.42*g+ac[1]*b), (v[0]+(hx-v[0])*.16*g+ac[0]*.45*b, v[1]+(hy-v[1])*.13*g+ac[1]*.4*b), k]
    for q in ((60, 150), (120, 150), (98, 215), (98, 330), (66, 200), (131, 205)): P.append(q); Q.append(q)
    return P, Q
def uc_(i, x, y, sc, rot=0., kapan=0., t=0., ayna=False): P, Q = _parmak(kapan, t); return _yer(Q[3*i], x, y, sc, rot, ayna)
def el(K, x, y, sc, rot=0., yen=1., kapan=0., t=0., golge=0., bul=0., a=1., ayna=False, ton=None, gx=0, gy=5, gb=18):
    kol, ark, on = _katlar(); D = 74*abs(1-yen); m = kol.mil; mx, my = _yer(m, x, y, sc, rot, ayna); k0 = (960., 540., 1.); sx, sy = _yer((m[0]-.10*D, m[1]-D), x, y, sc, rot, ayna); q = dict(sc=sc, rot=rot, bul=bul, a=a, ayna=ayna, ton=ton)
    koy(K, ark, sx, sy, k0, **q); koy(K, kol, mx, my, k0, kukla=_parmak(kapan, t), golge=golge, gx=gx, gy=gy, gb=gb, **q); koy(K, on, sx, sy, k0, golge=.55, gx=2, gy=-3, gb=5, **q); return K
def yildiz(F, x, y, r, g, rot=0., t=0.):
    """fırçayla çekilmiş altı kollu yıldız ve ışığı (1080p px)"""
    if g <= .01: return F
    s = .88+.12*math.sin(t*5.1+x*.3); isik_noktasi(F, x, y, r*.80, .60*g*s); isik_noktasi(F, x, y, r*3.4, .13*g*s, (.75, .85, 1.))
    for i in range(6): a = rot+i*math.pi/3; L = r*(2.7, 1.9, 2.4)[i % 3]*(.7+.3*g)*s; c, n = math.cos(a), math.sin(a); P = np.array([(x+c*L*u, y+n*L*u) for u in np.linspace(0, 1, 9)])*S; cizgi(F, P, np.linspace(r*.46, .6, 9)*S, (.72, .93, 1.), min(1, g), uc=(1, .1))
    return F
def gok(kam, gece=0., t=0.):
    """levhanın göğü (x 760..1850, y 716..1050): gece indikçe altın bulutlar söner, lacivert derinleşir, minenin beyaz tanecikleri yıldıza döner"""
    K = levha('levha_z').ciz(kam, kenar=cv2.BORDER_REFLECT_101); F, E = K
    if gece > 0:
        L = F @ np.array([.2, .5, .3], f32); alt = np.clip((F[..., 2]-F[..., 0]*.9)*3, 0, 1); ince = np.clip(L-cv2.GaussianBlur(L, (0, 0), 3.2*S)-.028, 0, None)*(1-alt); ince = np.clip(ince*7, 0, 1); ince = ince*(.60+.40*np.sin(t*2.6+xx*.031/S+yy*.047/S)); G = F*np.array((.50, .21, .15), f32)+L[..., None]*np.array((.10, .030, .012), f32); G = G*(1-alt*.62)[..., None]*(1.10-.42*np.clip(vv+.2, 0, 1))[..., None]+(ince*.85)[..., None]*np.array((.92, .96, 1.), f32); F[:] = F*(1-gece)+G*gece; E[..., 0] *= 1-.8*gece
    return K
if __name__ == '__main__':
    k = _katlar(); print('el katlari', [(y.ad if hasattr(y, 'ad') else '', int((y.d[0][1][..., 3] > 128).sum())) for y in k])

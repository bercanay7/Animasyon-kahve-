"""G sahnesinin gözleri.
kral_goz(K, kam, bakis, kirp, ic, ic0)   kralın gözü çok yakında (z 10..234): ince yama + göz bebeğinin içine sığan DÜNYA.
   ic(kp) -> (F, E): göz bebeğinde görünen dünyayı kp kamerasıyla çizen işlev. z = ZTAM olunca bebek kareyi tam kaplar ve kp = ic0 (o dünyanın kendi kamerası) olur: gözün içine girip çıkmak dikişsizdir.
kisi_bas(K, ad, ...)                     kalabalıktan bir baş: oynayan göz, kırpma, baş çevirme (GOZ tarifleri elle ölçüldü)."""
from motor import *
import motor, portre as PO
from portre import goz_boya, egri as pegri, PRIAMOS
ZTAM = 234.                                          # bebeğin yarıçapı 4.7 birim: 1101 px (köşegen) / 4.7
DUZ = {16: (884, 1866, 978, 1928), 32: (904, 1878, 957, 1913)}      # ölçek -> yamanın levhadaki penceresi (uzakta geniş ve kaba, yakında dar ve ince)
class Yama:
    def __init__(s, ad, k, x0, y0, d, mil): s.ad, s.k, s.x0, s.y0, s.mil, s.d, s.j = ad, k, x0, y0, mil, [d], {}; s.h, s.w = d[1].shape[:2]; s.en, s.boy = s.w/k, s.h/k
def keskin(u, r=7, g=2.0, tur=2):
    """kenarı büyütmeden keskinleştirir: sonuç yerel en küçük ve en büyük değerin dışına taşmaz (hale yok)"""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
    for _ in range(tur): a, b = cv2.erode(u, k), cv2.dilate(u, k); u = np.clip(u+g*(u-cv2.GaussianBlur(u, (0, 0), r*.55)), a, b)
    return u
@functools.lru_cache(4)
def _deri(kb):
    """gözün çevresindeki deri, kb px/birim: çizgiler keskin, yüzey pürüzsüz, üstünde minenin ince tanesi (önçarpımlı BGRA 0..255, ek, kenar payı)"""
    p = parca('p_priamos_bas'); k0, R, E = p.d[0]; x0, y0, x1, y1 = DUZ[kb]; f = lambda v, o: int(round((v-o)*k0)); s = (slice(f(y0, p.y0), f(y1, p.y0)), slice(f(x0, p.x0), f(x1, p.x0))); q = kb/k0; w, h = int((x1-x0)*kb), int((y1-y0)*kb); r = np.random.default_rng(5)
    A = R[s].copy(); C = cv2.bilateralFilter(np.ascontiguousarray(A[..., :3]), 9, 26, 3.2); A = np.dstack([C, A[..., 3]]).astype(f32); R = cv2.resize(A, (w, h), interpolation=cv2.INTER_CUBIC); E = cv2.resize(E[s].astype(f32), (w, h), interpolation=cv2.INTER_CUBIC); n_ = 5 if q > 3 else 3; R = np.dstack([keskin(np.ascontiguousarray(R[..., i]), n_*2-1, 1.6, 2) for i in range(4)])
    n = sum(a*cv2.resize(cv2.GaussianBlur(r.normal(size=(int(h/s_)+3, int(w/s_)+3)).astype(f32), (0, 0), .8), (w, h), interpolation=cv2.INTER_CUBIC) for s_, a in ((1.6, 1.), (4, .9), (11, .8), (40, .7))); n /= n.std(); L = R[..., :3].mean(2)/255; R[..., :3] *= (1+n*.021*np.clip(L*2, .3, 1))[..., None]
    a = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1])[None], np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]).astype(f32)/(5*kb); a = np.clip(a, 0, 1); a = a*a*(3-2*a); return np.clip(R, 0, 255), np.clip(E, 0, 255), a[..., None]
@functools.lru_cache(5)
def _gozlu(kb, bx, by, ki, dolu, parilti):
    """boyanmış göz yaması; bakış ve kırpma aynıysa yeniden boyanmaz"""
    R0, E0, pay = _deri(kb); R, E = R0.copy(), E0.copy(); x0, y0, _, _ = DUZ[kb]; p = Yama('kg', kb, x0, y0, (kb, R, E), PRIAMOS['boyun'])
    if kb == 16: goz_boya(R, E, p, kb, PRIAMOS['uzak'], (bx, by), ki, dolu*.7, .25*dolu, parilti*.45, 6)
    goz_boya(R, E, p, kb, PRIAMOS['yakin'], (bx, by), ki, dolu, .35*dolu, parilti, 5); p.d = [(kb, np.clip(R*pay+.5, 0, 255).astype(np.uint8), np.clip(E*pay+.5, 0, 255).astype(np.uint8))]; return p
def _bas_yeri(bas, nefes): r, dx, dy = PO._donus('priamos', bas); m = PRIAMOS['boyun']; return (m[0]+dx, m[1]+dy-1.1*nefes), r+.006*nefes*(1 if r >= 0 else -1), m
def bebek(kam, bakis=(1., 0.), bas=0., nefes=0., goz_='yakin'):
    """göz bebeğinin ekran yeri (1080p px) ve yarıçapı (px)"""
    G = PRIAMOS[goz_]; (X, Y), r, m = _bas_yeri(bas, nefes); c, s = math.cos(r), math.sin(r); x, y = G['merkez'][0]+bakis[0]*G['rx']-m[0], G['merkez'][1]+bakis[1]*G['ry']-m[1]; X, Y = X+x*c-y*s, Y+x*s+y*c; return (X-kam[0])*kam[2]+960, (Y-kam[1])*kam[2]+540, G['r']*kam[2]
def bebek_dunya(bakis=(1., 0.), bas=0., nefes=0.): x, y, _ = bebek((0, 0, 1.), bakis, bas, nefes); return x-960, y-540      # dünya biriminde yeri (kameranın hedefi)
def ic_kam(kam, ic0, bakis, bas=0., nefes=0.):
    """gözün içindeki dünyanın bu karedeki kamerası"""
    ex, ey, _ = bebek(kam, bakis, bas, nefes); z = ic0[2]*kam[2]/ZTAM; return ic0[0]+(960-ex)/z, ic0[1]+(540-ey)/z, z
def _aciklik(kam, X, Y, r, m, G, ki, by):            # kapakların arası (ekran maskesi): üst kapağın kirpik çizgisi bebeği örter
    n = 48; z = kam[2]*S; ust, alt, kap = [pegri(G[q], n) for q in ('ust', 'alt', 'kapali')]; ke = float(np.clip(1-(1-ki)*(1-.40*max(0., by))*(1+.10*max(0., -by)), -.12, 1)); u = ust*(1-ke)+kap*ke; t = np.linspace(0, 1, n); u = u+np.column_stack([np.zeros(n), np.interp(t, *G['kirpik'])*.30]); P = np.vstack([u, alt[::-1]])-m; c, s = math.cos(r), math.sin(r); P = np.stack([(X+P[:, 0]*c-P[:, 1]*s-kam[0])*z+W/2, (Y+P[:, 0]*s+P[:, 1]*c-kam[1])*z+H/2], 1); o = np.zeros((H, W), np.uint8); cv2.fillPoly(o, [np.round(np.clip(P, -20000, 20000)*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return (cv2.GaussianBlur(o, (0, 0), max(.6, min(6., .08*z))) if z > 7 else o).astype(f32)*f32(1/255)
def kral_goz(K, kam, bakis=(1., 0.), kirp=0., ic=None, ic0=None, dolu=0., bas=0., nefes=0., cam=1., yama_=True, sicak=0., uzak=True, **kw):
    """portrenin ÜSTÜNE çağrılır (kam: levha birimi, portre ile aynı). cam: bebeğin camsı kenarı ve parıltısı (içine girerken 0'a iner); sicak: gözün akına vuran altın ışık; uzak: öteki göz de aynı şeyi yansıtsın"""
    F, E_ = K; G = PRIAMOS['yakin']; (X, Y), r, m = _bas_yeri(bas, nefes); ki = 1-(1-kirp)*(1-.10*dolu); tam = kam[2] >= ZTAM*.97; bakis = (round(bakis[0], 2), round(bakis[1], 2)); ki = round(ki, 2)
    if yama_ and not tam and kam[2]*S > 5: koy(K, _gozlu(32 if kam[2] > 40 else 16, *bakis, ki, round(dolu, 2), 0. if ic else 1.), X, Y, kam, rot=r, **kw)
    if ic is None or ki > .97: return K
    Fi, Ei = ic(ic_kam(kam, ic0, bakis, bas, nefes)); g = cam
    for ad in (('yakin', 'uzak') if uzak and kam[2] < 40 else ('yakin',)):
        ex, ey, R_ = bebek(kam, bakis, bas, nefes, ad); ex, ey, R_ = ex*S, ey*S, max(1e-3, R_*S); a0, b0, a1, b1 = (0, 0, W, H) if tam else (max(0, int(ex-R_*1.9)-3), max(0, int(ey-R_*1.9)-3), min(W, int(ex+R_*1.9)+4), min(H, int(ey+R_*1.9)+4))
        if a1-a0 < 3 or b1-b0 < 3: continue
        sl = (slice(b0, b1), slice(a0, a1)); x_, y_ = xx[sl]-ex, yy[sl]-ey; d = np.sqrt(x_*x_+y_*y_)/R_; mk = np.clip((1-d)*R_/max(1.2, .035*R_)+.3, 0, 1); f_, e_ = Fi, Ei
        if ad == 'uzak': qx, qy, qr = bebek(kam, bakis, bas, nefes); q = PRIAMOS['uzak']['r']/PRIAMOS['yakin']['r']; M = np.float32([[q, 0, ex-qx*S*q], [0, q, ey-qy*S*q]]); f_, e_ = [cv2.warpAffine(v, M, (W, H), flags=cv2.INTER_AREA) for v in (Fi, Ei)]
        if not tam: mk = mk*_aciklik(kam, X, Y, r, m, PRIAMOS[ad], ki, bakis[1])[sl]
        kub = (1-g*(.10+.72*np.clip((d-.45)/.55, 0, 1)**1.6))*(1-g*.25*np.clip(-y_/R_, 0, 1)); kub = kub*(.62 if ad == 'uzak' else 1); mk = mk[..., None]; f, e = F[sl], E_[sl]; f *= 1-mk; f += f_[sl]*(mk*kub[..., None]); e *= 1-mk; e += e_[sl]*mk
        if g > .02:                                  # camsı parıltı (sol üst) ve alttan ince yansıma: küre gibi dursun
            u, v = x_+.52*R_, y_+.56*R_; q = np.exp(-((u*.80+v*.60)/(.24*R_+.1))**2-((-u*.60+v*.80)/(.105*R_+.1))**2); q = np.clip(q*2.2-.55, 0, 1); al = np.exp(-((d-.86)/.05)**2)*np.clip(y_/R_-.25, 0, 1); f += (((q*(.62 if ad == 'yakin' else .34)+al*.20)*g)[..., None]*mk)*np.array((1., .97, .94), f32)
        if sicak > 0: ku = np.clip(1.9-d, 0, 1)*(d > 1)*sicak; f += (f*ku[..., None])*np.array((-.35, .02, .28), f32)
    return K

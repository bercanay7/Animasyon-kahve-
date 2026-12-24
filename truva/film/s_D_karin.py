"""D03: atın karnı mızrağın ucundan yayılan karanlıkla açılır. "Ya adam var": karanlıkta miğferli, beyaz yüzlü dokuz adam (mürekkep çizgi, ../parca/sD_ront_*); "ya başka bir hile": aynı karnı alev doldurur (ates.py).
  karin(K, kam, p, goz, alev, sol, t)    p: açılma 0..1, goz: gözler açık, alev: 0 adamlar .. 1 yangın, sol: kapanma"""
from motor import *
import ates
KUR = np.array((.105, .085, .098), f32); KAGIT = np.array((.905, .89, .895), f32); UCU = (2243., 2752.)
@functools.lru_cache(1)
def _j(): return json.load(open(f'{KLASOR}/sD_ront.json'))
@functools.lru_cache(None)
def _ham(): return cv2.imread(f'{KLASOR}/sD_ront_acik.png', 0), cv2.imread(f'{KLASOR}/sD_ront_kapali.png', 0), cv2.imread(f'{KLASOR}/sD_ront_yer.png')
@functools.lru_cache(6)
def _duzey(i):
    if i == 0: return _ham()
    f = .8**i; return tuple(cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA) for q in _ham())
DIL = [(1480, 3200, 1462, 2800, 86, .08), (1602, 3215, 1626, 2690, 104, -.07), (1748, 3225, 1722, 2640, 118, .06), (1892, 3220, 1918, 2680, 112, -.08), (2032, 3205, 2010, 2655, 108, .07), (2152, 3175, 2180, 2730, 94, -.09), (2250, 3120, 2268, 2820, 66, .1), (1536, 3222, 1560, 2960, 72, .12), (1672, 3232, 1648, 2895, 88, -.1), (1818, 3238, 1842, 2872, 98, .09), (1962, 3232, 1944, 2900, 92, -.1), (2098, 3210, 2114, 2935, 76, .12)]
def karin(K, kam, p, goz=0., alev=0., sol=0., t=0., buyu=1.):
    if p <= 0 or sol >= 1: return K
    F, E = K; X, Y, z = kam; j = _j(); q = z*S; i = int(np.clip(math.floor(math.log(q*.98/j['olcek'])/math.log(.8)) if q < j['olcek'] else 0, 0, 5)); A, Kp, V = _duzey(i); k = j['olcek']*.8**i; u0, v0 = j['x0'], j['y0']; hw = _ham()[0].shape
    x0, y0 = max(0, int((u0-X)*q+W/2)), max(0, int((v0-Y)*q+H/2)); x1, y1 = min(W, int((u0+hw[1]/j['olcek']-X)*q+W/2)+1), min(H, int((v0+hw[0]/j['olcek']-Y)*q+H/2)+1)
    if x1-x0 < 2 or y1-y0 < 2: return K
    M = np.array([[k/q, 0, ((x0+.5-W/2)/q+X-u0)*k-.5], [0, k/q, ((y0+.5-H/2)/q+Y-v0)*k-.5]], np.float64); al = lambda I: cv2.warpAffine(I, M, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP).astype(f32)*f32(1/255); gx, gy = (xx[y0:y1, x0:x1]-W/2)/q+X, (yy[y0:y1, x0:x1]-H/2)/q+Y
    y_ = al(V); v, ort, ad = y_[..., 0], y_[..., 1], y_[..., 2]; m = al(A) if goz >= 1 else al(Kp) if goz <= 0 else al(Kp)*(1-goz)+al(A)*goz; vd = np.sqrt((gx-UCU[0])**2+((gy-UCU[1])*1.25)**2)*f32(1/900)+.10*(v-.5); yay_ = p*1.22 if sol <= 0 else (1-sol)*1.22; w = ort*np.clip((yay_-vd)/.07, 0, 1); f = F[y0:y1, x0:x1]
    if alev > 0:      # yangının dışarıya vuran sıcağı
        g = cv2.resize(cv2.GaussianBlur(cv2.resize(w, ((x1-x0)//8+1, (y1-y0)//8+1), interpolation=cv2.INTER_AREA), (0, 0), 9*S*1.2), (x1-x0, y1-y0), interpolation=cv2.INTER_LINEAR)[..., None]*alev*(.85+.15*math.sin(t*31)); f *= 1-g*np.array((.62, .30, .04), f32)
    d = np.clip((gy-2560)/680, 0, 1)[..., None]; koyu = np.array((.105, .062, .066), f32)*(1-d)+np.array((.052, .034, .040), f32)*d; isik = .40+.66*np.exp(-(((gx-1905)/400)**2+((gy-2850)/270)**2)); ic = koyu+((1-m)*.095*isik*(1-ad))[..., None]*np.array((1.05, .86, .92), f32); a = (ad*(1-alev))[..., None]; ic = ic*(1-a)+a*(KAGIT*(1-m[..., None])+KUR*m[..., None])*np.clip(isik, 0, 1)[..., None]
    if alev > 0:
        k_ = np.clip((gy-2620)/600, 0, 1)[..., None]; y2 = np.array((.016, .022, .085), f32)*(1-k_)+np.array((.035, .17, .62), f32)*k_; L = [((bx-X)*q+W/2-x0, (by-Y)*q+H/2-y0, (ux-X)*q+W/2-x0, (uy-Y)*q+H/2-y0, en*q, kv) for bx, by, ux, uy, en, kv in DIL]; y2 = np.ascontiguousarray(y2.astype(f32)); ates._bas(y2, None, L[:7], q*1.6, t*1.15, 1., 17, [buyu]*7); ates._bas(y2, None, L[7:], q*1.6, t*1.35, 1., 41, [buyu]*5); ic = ic*(1-alev)+y2*alev
    w_ = w[..., None]; f *= 1-w_; f += ic*w_; kn = np.clip(1-np.abs(w-.42)/.40, 0, 1)[..., None]*.80*np.clip(ort*6, 0, 1)[..., None]; f *= 1-kn; f += KUR*.7*kn; e = E[y0:y1, x0:x1]; e *= 1-w_; e[..., 1:] += .5*w_; return K

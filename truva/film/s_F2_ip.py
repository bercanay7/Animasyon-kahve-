"""F2: eğriye sarılan boyalı ip. Doku sF2_ip_doku (l_ip_bag ile aynı fırça); ip kendi yolunda kayar, çözülür, sürünür.
  ip(K, kam, P, w, s0, s1, kay, ...)  P: dünya noktaları (Catmull-Rom), w: ipin kalınlığı (dünya birimi), s0..s1: görünen oran, kay: dokunun yol boyunca kayması (birim), sirali: sonraki tur öncekinin üstüne biner"""
from motor import *
@functools.lru_cache(1)
def doku():
    im = cv2.imread(f'{KLASOR}/sF2_ip_doku.png', -1); j = json.load(open(f'{KLASOR}/sF2_ip_doku.json')); k = j['olcek']; per = j['w']*.62; n = int(round(per*170*k)); im = im[:, :n]; a = im[..., 3:].astype(f32)/255; R = np.dstack([im[..., :3].astype(f32)*a, a*255]); L = []
    while R.shape[0] >= 6: L.append((k, cv2.copyMakeBorder(R, 0, 0, 64, 64, cv2.BORDER_WRAP).astype(np.uint8), R.shape[1])); R = cv2.resize(R, (max(8, R.shape[1]//2), R.shape[0]//2), interpolation=cv2.INTER_AREA); k /= 2
    return L, j['w'], j['yari'], per
def yol_noktalari(P, n=None):
    P = np.asarray(P, np.float64); Q = egri(P, n or max(60, 26*len(P))) if len(P) > 2 else np.linspace(P[0], P[-1], 60); return Q
def ornek(R, mx, my, g=2048):
    """düz nokta listesini örnekler; cv2.remap tek sütunda 32767 noktadan çoğunu almaz, listeyi satırlara böler"""
    n = len(mx); h = max(1, -(-n//g)); a = np.full(h*g, -99, f32); b = a.copy(); a[:n] = mx; b[:n] = my; return cv2.remap(R, a.reshape(h, g), b.reshape(h, g), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).reshape(h*g, -1)[:n]
def ip(K, kam, P, w=5.6, s0=0., s1=1., kay=0., a=1., golge=.45, gx=5, gy=9, gb=6, ton=None, maske=None, n=None, isik=None, hazir=False):
    """isik: (E'ye altın payı) parlama; hazir: P zaten sık örneklenmiş"""
    if a <= 0 or s1 <= s0: return K
    F, E = K; X, Y, z = kam; q = z*S; L, w0, yari, per = doku(); f = w/w0; Q = np.asarray(P, np.float64) if hazir else yol_noktalari(P, n); d = np.hypot(*np.diff(Q, axis=0).T); s = np.r_[0, np.cumsum(d)]; T = s[-1]
    if T <= 0: return K
    m = max(8, min(1400, int((s1-s0)*T*q/3.2)+2)); u = np.linspace(s0*T, s1*T, m); C = np.stack([np.interp(u, s, Q[:, 0]), np.interp(u, s, Q[:, 1])], 1); e = np.stack([(C[:, 0]-X)*q+W/2, (C[:, 1]-Y)*q+H/2], 1); hw = (w/2+1.0*f)*q
    if hw < .4: return K
    t = np.gradient(e, axis=0); t /= np.maximum(np.hypot(*t.T)[:, None], 1e-6); nn = np.stack([-t[:, 1], t[:, 0]], 1); pay = int(hw+3+(gb*3+max(gx, gy))*S*(golge > 0)); x0, y0 = max(0, int(e[:, 0].min())-pay), max(0, int(e[:, 1].min())-pay); x1, y1 = min(W, int(e[:, 0].max())+pay+1), min(H, int(e[:, 1].max())+pay+1)
    if x1-x0 < 2 or y1-y0 < 2: return K
    o = np.array((x0, y0)); ge = hw+1.5; A, B = e+nn*ge-o, e-nn*ge-o; idx = np.zeros((y1-y0, x1-x0), np.int32); I = np.round(np.stack([A[:-1], A[1:], B[1:], B[:-1]], 1)*16).astype(np.int32)
    vis = (e[:, 0] > x0-hw-4) & (e[:, 0] < x1+hw+4) & (e[:, 1] > y0-hw-4) & (e[:, 1] < y1+hw+4)
    for i in np.nonzero(vis[:-1] | vis[1:])[0]: cv2.fillConvexPoly(idx, I[i], int(i)+1, cv2.LINE_8, 4)
    ys, xs = np.nonzero(idx)
    if len(ys) == 0: return K
    i = idx[ys, xs]-1; px, py = xs-(e[i, 0]-x0), ys-(e[i, 1]-y0); sg_ = np.hypot(e[i+1, 0]-e[i, 0], e[i+1, 1]-e[i, 1]); v = (px*t[i, 0]+py*t[i, 1])/np.maximum(sg_, 1e-6); v = np.clip(v, -.5, 1.5); tx, ty = t[i, 0]*(1-v)+t[i+1, 0]*v, t[i, 1]*(1-v)+t[i+1, 1]*v; nm = np.maximum(np.hypot(tx, ty), 1e-6); dd = (-px*ty+py*tx)/nm/q; ss = (u[i]+v*(u[i+1]-u[i])).astype(np.float64)
    k = next((c for c in L[::-1] if c[0]/f >= q*.95), L[0]); kk, R, nw = k; mx = (((ss/f+kay) % (per*170))*kk+64-.5).astype(f32); my = ((dd/f+yari)*kk-.5).astype(f32); r = ornek(R, mx, my).astype(f32)*f32(1/255)
    hwd = hw/q; al = np.clip((hwd-np.abs(dd))*q+.5, 0, 1); yr = np.minimum(np.hypot(np.maximum(0, s0*T+hwd-ss), dd), np.hypot(0, 0)) if False else None
    for uc_, yon in ((s0*T+hwd, -1), (s1*T-hwd, 1)): g = (ss-uc_)*yon; m_ = g > 0; al[m_] = np.minimum(al[m_], np.clip((hwd-np.hypot(g[m_], dd[m_]))*q+.5, 0, 1))       # yuvarlak uç
    al = al*r[:, 3]*a; r3 = r[:, :3]/np.maximum(r[:, 3:4], 1e-3); par = np.clip(1.10-.55*np.clip(dd/hwd, -1, 1)**2, .4, 1.2); r3 = r3*par[:, None]
    if ton is not None: r3 = r3*np.asarray(ton, f32)
    if maske is not None: al = al*maske[y0:y1, x0:x1][ys, xs]
    M = np.zeros((y1-y0, x1-x0), f32); M[ys, xs] = al; fr, er = F[y0:y1, x0:x1], E[y0:y1, x0:x1]
    if golge > 0: g = cv2.GaussianBlur(cv2.warpAffine(M, np.array([[1, 0, gx*S], [0, 1, gy*S]], f32), (x1-x0, y1-y0)), (0, 0), gb*S)[..., None]; fr *= 1-g*golge
    fr[ys, xs] = fr[ys, xs]*(1-al[:, None])+r3*al[:, None]; er[ys, xs] = er[ys, xs]*(1-al[:, None])+al[:, None]*np.stack([.75*np.clip(r3[:, 2]*1.6-.35, 0, 1) if isik is None else np.full(len(al), isik, f32), .5-nn[i, 0]*np.clip(dd/hwd, -1, 1)*-.35, .5-nn[i, 1]*np.clip(dd/hwd, -1, 1)*-.35], 1).astype(f32); return K

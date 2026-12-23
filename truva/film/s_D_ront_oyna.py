"""Mürekkep resmin oyunu (D03): ront() atın gövdesinde çizgileri mızrağın ucundan akıtır, gözleri açar, sonra girdap gibi büker; dugum() çizgilerin döndüğü halat düğümü çizer, sıkar, çözer.
Doku: ../parca/sD_ront_{acik,kapali,yer}.png (s_D_ront.py üretir)."""
from motor import *
KUR = np.array((.105, .085, .098), f32)
@functools.lru_cache(1)
def _j(): return json.load(open(f'{KLASOR}/sD_ront.json'))
@functools.lru_cache(None)
def _ham():
    a, k, y = cv2.imread(f'{KLASOR}/sD_ront_acik.png', 0), cv2.imread(f'{KLASOR}/sD_ront_kapali.png', 0), cv2.imread(f'{KLASOR}/sD_ront_yer.png'); return a, k, y
@functools.lru_cache(6)
def _duzey(i):      # ölçek 2.16 * .8^i
    if i == 0: return _ham()
    f = .8**i; return tuple(cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA) for q in _ham())
@functools.lru_cache(1)
def _beyaz():
    """atın gövdesinin çizgisiz hâli: ince kara çizgiler kapatılır, gölge kalır (x0, y0, ölçek, BGR 0..1)"""
    p = parca('l_at'); k, R, _ = min(p.d, key=lambda q: abs(q[0]-1)); s = lambda v, o: int(round((v-o)*k)); q = np.ascontiguousarray(R[s(2500, p.y0):s(3290, p.y0), s(1330, p.x0):s(2400, p.x0)]).astype(f32); a = q[..., 3:]; c = q[..., :3]+(255-a)*np.array((.885, .87, .875), f32); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)); c = cv2.morphologyEx(c, cv2.MORPH_CLOSE, e); c = cv2.GaussianBlur(c, (0, 0), 14); return 1330., 2500., k, c/255
def ront(K, kam, p, goz=0., don=0., buz=0., sol=0., merkez=(1868., 2900.), guc=1.):
    """p 0..1: mürekkebin ilerlemesi. goz: 0 kapalı, 1 açık. don: girdap (radyan, ortada en çok). buz 0..1: ortaya toplanma. sol 0..1: çizgilerin solması"""
    if p <= 0 or sol >= 1: return K
    F, E = K; X, Y, z = kam; j = _j(); q = z*S; kn = 1-.90*buz; i = int(np.clip(math.floor(math.log(q*kn**-1*.98/j['olcek'])/math.log(.8)) if q < j['olcek'] else 0, 0, 5)); A, Kp, V = _duzey(i); k = j['olcek']*.8**i; u0, v0 = j['x0'], j['y0']
    u1, v1 = u0+_ham()[0].shape[1]/j['olcek'], v0+_ham()[0].shape[0]/j['olcek']; ex = [((a-X)*q+W/2, (b-Y)*q+H/2) for a in (u0, u1) for b in (v0, v1)]; x0, y0 = max(0, int(min(e[0] for e in ex))), max(0, int(min(e[1] for e in ex))); x1, y1 = min(W, int(max(e[0] for e in ex))+1), min(H, int(max(e[1] for e in ex))+1)
    if x1-x0 < 2 or y1-y0 < 2: return K
    gx, gy = (xx[y0:y1, x0:x1]-W/2)/q+X, (yy[y0:y1, x0:x1]-H/2)/q+Y; wx, wy = gx, gy
    if don or buz:
        dx, dy = gx-merkez[0], (gy-merkez[1])*1.25; r = np.sqrt(dx*dx+dy*dy)+1e-3; rk = r/kn; th = don*np.exp(-(rk/330)**1.6)+don*.35; c, s = np.cos(th), np.sin(th); gir_ = rk*(1+.28*buz*np.sin(np.arctan2(dy, dx)*3+rk*.02)); wx, wy = merkez[0]+(dx*c-dy*s)/r*gir_, merkez[1]+(dx*s+dy*c)/r*gir_/1.25
    mx, my = ((wx-u0)*k-.5).astype(f32), ((wy-v0)*k-.5).astype(f32); al = lambda I: cv2.remap(I, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(f32)*f32(1/255)
    y = al(V); v, ort, ad = y[..., 0], y[..., 1], y[..., 2]; m = al(A) if goz >= 1 else al(Kp) if goz <= 0 else al(Kp)*(1-goz)+al(A)*goz; r = np.clip((p*1.10-v)/.045, 0, 1) if p < 1 else np.ones_like(v); ro = np.clip((p*1.10+.07-v)/.10, 0, 1)*ort if p < 1 else ort
    if ro.max() > 0:      # atın kendi çizgileri çekilir: beyaz mine
        bx, by, bk, B = _beyaz(); b = cv2.remap(B, ((gx-bx)*bk-.5).astype(f32), ((gy-by)*bk-.5).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o = (ro*(1-sol)*guc*(1-.0*buz))[..., None]; f = F[y0:y1, x0:x1]; f *= 1-o; f += b*o; e = E[y0:y1, x0:x1]; e *= 1-o; e[..., 1:] += .5*o
    s = (m*r*(1-sol)*guc)[..., None]; f = F[y0:y1, x0:x1]; f *= 1-s; f += KUR*s; E[y0:y1, x0:x1, 0] *= 1-s[..., 0]; return K
# ---------- düğüm: yonca (yarım düğüm) halat, bakır oyma gibi
def _yonca(n=420):
    """açık uçlu yonca düğüm: (P (n,2) -1..1, z): z üstte/altta"""
    f = np.linspace(0, 4*math.pi, n+1)[:-1]; f = f+.0; x, y, z = np.sin(f)+2*np.sin(2*f), np.cos(f)-2*np.cos(2*f), -np.sin(3*f); P = np.stack([x, -y], 1)/3.; i0 = int(np.argmax(P[:, 1])); P, z = np.roll(P, -i0, 0), np.roll(z, -i0); return P, z
def _seyrek(P, n):
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = np.linspace(0, L[-1], n); return np.stack([np.interp(u, L, P[:, i]) for i in (0, 1)], 1), np.interp(u, L, np.arange(len(P)))
def dugum(F, x, y, r, sik=0., kal=30., a=1., don=0., uz=1., t=0.):
    """x,y,r: ekran (1080p px). sik 0..1: iki ucundan çekilip sıkılır. uz: uçların uzunluğu. Siyah çizgi, beyaz halat, burgu taraması."""
    if a <= 0: return F
    P, z = _yonca(); n = len(P); ac = int(n*.035); P, z = P[ac:-ac].copy(), z[ac:-ac]; k = 1-.72*sik; P[:, 0] *= (1+.25*sik); c, s = math.cos(don), math.sin(don); P = P*k; P = np.stack([P[:, 0]*c-P[:, 1]*s, P[:, 0]*s+P[:, 1]*c], 1)*r+(x, y)
    u = np.linspace(0, 1, 60)[1:, None]; e0, e1 = P[0], P[-1]; T0, T1 = P[0]-P[3], P[-1]-P[-4]; T0, T1 = T0/np.hypot(*T0), T1/np.hypot(*T1); L = r*(.9+1.6*sik)*uz; H0 = np.array((1., .10)); H1 = np.array((-1., .10)); yon0 = 1. if T0[0] > 0 else -1.; yon1 = 1. if T1[0] > 0 else -1.; b0, b1 = e0+np.array((yon0*L, L*.12+math.sin(t*9)*6*(1-sik))), e1+np.array((yon1*L, L*.10-math.sin(t*8)*6*(1-sik)))
    bez = lambda p, d, q: p*(1-u)**2+2*u*(1-u)*(p+d*L*.45)+q*u*u; U0, U1 = bez(e0, T0, b0)[::-1], bez(e1, T1, b1); Q = np.vstack([U0, P, U1]); zz = np.r_[np.full(len(U0), 0.), z, np.full(len(U1), 0.)]; Q, ii = _seyrek(Q, 620); zz = np.interp(ii, np.arange(len(zz)), zz); m = len(Q); kk = kal*np.minimum(1, .35+np.minimum(np.linspace(0, 14, m), np.linspace(14, 0, m)))
    def seg(i, j, uc=True):
        q = Q[i:j]*S; w_ = kk[i:j]*S; cizgi(F, q, w_*1.30, KUR, a); cizgi(F, q, w_*.98, (.90, .885, .89), a)
        d = np.gradient(q, axis=0); d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); golge_yan = np.sign(N[:, 1:]+1e-6); cizgi(F, q+N*golge_yan*w_[:, None]*.36, w_*.12, KUR, a*.9); adim = 5
        for g in range((-i) % adim+2, j-i-2, adim):      # burgu: S biçimli tarama
            v = np.linspace(-1, 1, 9)[:, None]; p = q[g]+N[g]*v*w_[g]*.50+d[g]*(v*w_[g]*.34+np.sin(v*math.pi)*w_[g]*.08); cizgi(F, p, np.interp(v[:, 0]*golge_yan[g, 0], (-1, 0, 1), (.4, 1.5, 3.4))*S*max(.6, kal/34), KUR, a, uc=(.3, .8))
    seg(0, m); ust = zz > .30; i = 0
    while i < m:
        if ust[i]:
            j = i
            while j < m and ust[j]: j += 1
            seg(max(0, i-3), min(m, j+3)); i = j
        i += 1
    return F
if __name__ == '__main__':
    import sys
    T = []
    for u in (0, .35, .7, 1.): F = np.ones((H, W, 3), f32)*np.array((.90, .885, .89), f32); dugum(F, 960, 520, 330, u, 46); T.append(np.clip(F*255, 0, 255).astype(np.uint8))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[:2]), np.hstack(T[2:])]))

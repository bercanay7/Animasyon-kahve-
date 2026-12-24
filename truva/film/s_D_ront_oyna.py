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
    p = parca('l_at'); k, R, _ = min(p.d, key=lambda q: abs(q[0]-1)); s = lambda v, o: int(round((v-o)*k)); q = np.ascontiguousarray(R[s(2500, p.y0):s(3290, p.y0), s(1330, p.x0):s(2400, p.x0)]).astype(f32); a = q[..., 3:]; c = q[..., :3]+(255-a)*np.array((.885, .87, .875), f32); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)); c = cv2.morphologyEx(c, cv2.MORPH_CLOSE, e); c = cv2.GaussianBlur(c, (0, 0), 14); return 1330., 2500., k, np.minimum(c/255*1.07, .97)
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
def _halat_yolu(r, sik, uz, don, t):
    """düğümün orta çizgisi (px, 1080p; merkeze göre), z ve kalınlık çarpanı. sik 0..1: iki ucundan çekilir, halka küçülür, uçlar gerilip yatay olur"""
    P, z = _yonca(); n = len(P); ac = int(n*(.035+.02*sik)); P, z = P[ac:-ac].copy(), z[ac:-ac]; k = 1-.74*sik**1.2; P = P*k*(1+.22*sik, 1-.10*sik); c, s = math.cos(don), math.sin(don); P = np.stack([P[:, 0]*c-P[:, 1]*s, P[:, 0]*s+P[:, 1]*c], 1)*r; u = np.linspace(0, 1, 70)[1:, None]; L = r*(1.0+1.9*sik)*uz; O = []
    for e, T, f, yon in ((P[0], P[0]-P[3], 9., -1.), (P[-1], P[-1]-P[-4], 8., 1.)): T = T/np.hypot(*T); q = np.array((e[0]+yon*L, e[1]*(1-.55*sik)+(1-sik)*(L*.10+math.sin(t*f)*r*.03))); O.append(e*(1-u)**2+2*u*(1-u)*(e+T*L*(.45-.18*sik))+q*u*u)
    Q = np.vstack([O[0][::-1], P, O[1]]); zz = np.r_[np.zeros(69), z, np.zeros(69)]; Q, ii = _seyrek(Q, 760); return Q, np.interp(ii, np.arange(len(zz)), zz)
def _halat(F, Q, zz, kal, a=1., adim_=1.75):
    """Q: orta çizgi (gerçek px), kal: kalınlık (gerçek px). Halat bakır oyma gibi: burgu, tarama, dış çizgi; üstten geçen alttakine gölge düşürür"""
    pay = int(kal*1.4)+4; x0, y0 = max(0, int(Q[:, 0].min())-pay), max(0, int(Q[:, 1].min())-pay); x1, y1 = min(W, int(Q[:, 0].max())+pay), min(H, int(Q[:, 1].max())+pay)
    if x1-x0 < 4 or y1-y0 < 4 or a <= 0: return F
    ss = 2; w, h = (x1-x0)*ss, (y1-y0)*ss; P = (Q-(x0, y0))*ss; K_ = kal*ss; m = len(P); d = np.gradient(P, axis=0); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); uc = np.minimum(1, .30+np.minimum(np.linspace(0, 16, m), np.linspace(16, 0, m))); ya = K_*.5*uc
    I = np.zeros((h, w), np.int32)-1; gol = np.zeros((h, w), np.uint8); sira = np.argsort(np.round(zz*3), kind='stable'); I = I.astype(np.float32)
    ust = np.zeros((h, w), np.uint8)
    for i in np.nonzero(zz > .45)[0][::4]: cv2.circle(ust, (int(P[i, 0]), int(P[i, 1])), int(ya[i]*1.35), 255, -1)
    ust = cv2.GaussianBlur(cv2.resize(ust, (w//4+1, h//4+1), interpolation=cv2.INTER_AREA), (0, 0), max(.8, K_/14)); ust = cv2.resize(ust, (w, h)).astype(f32)/255
    for i in sira:
        if i >= m-1: continue
        q = np.array([P[i]+N[i]*ya[i], P[i+1]+N[i+1]*ya[i+1], P[i+1]-N[i+1]*ya[i+1], P[i]-N[i]*ya[i]]); q += np.sign(q-q.mean(0))*.7; cv2.fillConvexPoly(I, np.round(q*16).astype(np.int32), float(i), cv2.LINE_8, 4)
    ys, xs = np.nonzero(I >= 0); i = I[ys, xs].astype(np.int32); dx, dy = xs-P[i, 0], ys-P[i, 1]; v = (dx*N[i, 0]+dy*N[i, 1])/ya[i]; s = L[i]+dx*d[i, 0]+dy*d[i, 1]; lam = K_*.62; fi = s/lam+v*.52+.10*np.sin(v*math.pi); fr = fi-np.floor(fi); isik = N[i, 0]*-.50+N[i, 1]*-.80; yan = v*np.sign(isik+1e-9)*np.abs(isik)**.5      # yan > 0: ışık alan kenar
    koyu = np.clip(.30-.52*yan+.50*np.abs(fr-.5)**1.5*2.2+.30*np.abs(v)**3, 0, 1)+.62*ust[ys, xs]*(zz[i] < .2); tel = np.abs(((v*3.4+fr*.35) % 1)-.5)*2; mur = np.clip((np.minimum(koyu, .86)*1.1-tel)/.34+.5, 0, 1); oluk = np.clip(1-np.minimum(fr, 1-fr)*lam/(.052*K_), 0, 1); dis = np.clip((np.abs(v)-1)*ya[i]/(.055*K_)+1.6, 0, 1); mur = np.maximum(np.maximum(mur*.96, oluk), dis)
    M_ = np.zeros((h, w), f32); O_ = np.zeros((h, w), f32); M_[ys, xs] = mur; O_[ys, xs] = 1; M_, O_ = (cv2.resize(q, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA)[..., None]*a for q in (M_, O_)); f = F[y0:y1, x0:x1]; f *= 1-O_; f += (O_-M_)*np.array((.905, .89, .895), f32)+M_*KUR; return F
def dugum(F, x, y, r, sik=0., kal=30., a=1., don=0., uz=1., t=0., kop=0.):
    """x,y,r,kal: ekran (1080p px). sik 0..1: çekilip sıkılır. kop 0..1: düğüm çözülür, düz halat ortadan iki yana kaçar"""
    if a <= 0 or kop >= 1: return F
    if kop <= 0: Q, zz = _halat_yolu(r, sik, uz, don, t); return _halat(F, (Q+(x, y))*S, zz, kal*S, a)
    L = r*2.9*uz; u = kop**1.6; tit = math.sin(kop*30)*r*.05*(1-kop)
    for yon in (-1, 1):
        v = np.linspace(u, 1, 200); Q = np.stack([x+yon*(v*L+u*r*2.5), y+r*.10+tit*np.sin(v*math.pi*3)], 1); _halat(F, Q*S, np.zeros(200), kal*S*(1-.5*kop), a)
    return F
if __name__ == '__main__':
    import sys
    T = []
    for u in (0, .45, .8, 1.): F = np.ones((H, W, 3), f32)*np.array((.90, .885, .89), f32); t0 = __import__('time').time(); dugum(F, 960, 500, 300, u, 84); print(__import__('time').time()-t0); T.append(np.clip(F*255, 0, 255).astype(np.uint8))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[:2]), np.hstack(T[2:])]))

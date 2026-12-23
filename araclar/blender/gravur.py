"""3B render'ı gravüre çevirir: çizgiler biçimin ve kürkün yönünü izler (yapı tensörü + çizgisel evrişim), kalınlık ışığa göre; kırmızı ve göz renkli kalır.
python gravur.py GIRDI.png CIKTI.png [--olcek 2 --cizgi 1.1 --isik 1.0 --renk 1]"""
import cv2, numpy as np, argparse
a = argparse.ArgumentParser(); a.add_argument('g'); a.add_argument('c'); a.add_argument('--maske', default=''); a.add_argument('--levha', default=''); a.add_argument('--cikti_gen', type=int, default=1300); a.add_argument('--olcek', type=float, default=2.); a.add_argument('--cizgi', type=float, default=.85); a.add_argument('--isik', type=float, default=.90); a.add_argument('--boy', type=int, default=26); A = a.parse_args()
im = cv2.imread(A.g, -1).astype(np.float32)/255; n = int(A.cikti_gen*A.olcek); im = cv2.resize(im, (n, int(im.shape[0]*n/im.shape[1])), interpolation=cv2.INTER_CUBIC).clip(0, 1); al = im[..., 3]; B, G, R = im[..., 0], im[..., 1], im[..., 2]
L = .114*B+.587*G+.299*R; m = (al > .5).astype(np.float32); yay = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
# yerel karşıtlık: büyük biçim kalır, doku açılır
ort = yay(L*m, 46)/(yay(m, 46)+1e-3); sap = np.sqrt(yay((L-ort)**2*m, 46)/(yay(m, 46)+1e-3))+.05; T = .5+(L-ort)/sap*.17+(ort-.42)*.9; T = np.clip((T-.5)*1.12+.52*A.isik, 0, 1)
# renk maskeleri
kir = np.clip((R-np.maximum(G, B)*1.75-.05)*5, 0, 1); ten = np.clip((R-B-.10)*5, 0, 1)*np.clip((G-.36*R)*8, 0, 1)*(1-kir); goz = None; yum_ = None
if A.maske:
    M = cv2.resize(cv2.imread(A.maske, -1)[..., :3].astype(np.float32)/255, (L.shape[1], L.shape[0]), interpolation=cv2.INTER_LINEAR); b_, g_, r_ = M[..., 0], M[..., 1], M[..., 2]
    bas_ = yay(np.clip(r_-g_-b_, 0, 1), 1.); agz = yay(np.clip(g_-r_-b_, 0, 1), 1.); ten = yay(np.clip(b_-r_-g_, 0, 1), 1.); goz = yay(np.clip(np.minimum(r_, g_)-b_, 0, 1), 1.); dis = yay(np.clip(np.minimum(g_, b_)-r_, 0, 1), 1.); kirm = np.clip((R/(np.maximum(G, B)+.01)-1.15)*4, 0, 1); agz = agz*yay(kirm, 2.); kir = np.clip(bas_+agz, 0, 1); lev = yay(np.clip((np.minimum(np.minimum(r_, g_), b_)-.55)*3, 0, 1), .8) if A.levha else 0*r_; sac = (0 if A.levha else 1)*yay(np.clip(np.minimum(np.minimum(r_, g_), b_)*2.2, 0, 1), 1.5); kg = yay(np.clip(np.minimum(r_, b_)-g_, 0, 1), 1.); T = np.clip(T-agz*.02+bas_*.10+dis*.12, 0, 1)
    o_ = (L*ten).sum()/(ten.sum()+1); sv = lambda x, a, b: np.clip((x-a)/(b-a), 0, 1); yuz = .99*sv(L, o_*.22, o_*1.10)**1.0; sc = np.clip(-.06+1.0*(L/(o_*.95))**1.15, 0, .85); gz = np.clip(sv(L, .10, o_*1.15)**1.25, 0, 1)
    yag = np.clip(ten+sac+kg, 0, 1); yum_ = (yuz*ten+sc*sac+gz*kg)/(ten+sac+kg+1e-4); T = T*(1-yag)+yum_*yag
else: kir, ten = yay(kir, 1.6), yay(ten, 2.); T = np.clip(T+ten*.04, 0, 1)
g = yay(L, 2.2); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1); s = 9.; E, F_, H = yay(gx*gx, s), yay(gx*gy, s), yay(gy*gy, s); th = .5*np.arctan2(2*F_, E-H)+np.pi/2; u, v = np.cos(th), np.sin(th)
rs = np.random.RandomState(4); Y, X = np.mgrid[:L.shape[0], :L.shape[1]].astype(np.float32); al_ = lambda f, x, y: cv2.remap(f, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def lic(u, v, N):
    top = al_(N, X, Y).copy()
    for yon in (1, -1):
        x, y, pu, pv = X.copy(), Y.copy(), u*yon, v*yon
        for _ in range(A.boy):
            x += pu*1.6; y += pv*1.6; nu, nv = al_(u, x, y), al_(v, x, y); sg = np.sign(nu*pu+nv*pv); pu, pv = nu*sg, nv*sg; top += al_(N, x, y)
    top -= yay(top, 9); top /= np.sqrt(yay(top*top, 30))+1e-6; return .5*(1+np.tanh(top*.95))
N = yay(rs.normal(0, 1, L.shape).astype(np.float32), A.cizgi); K1 = lic(u, v, N); N2 = yay(rs.normal(0, 1, L.shape).astype(np.float32), A.cizgi); c, s_ = np.cos(1.05), np.sin(1.05); K2 = lic(u*c-v*s_, u*s_+v*c, N2)
bas = lambda k, t, w=.10: np.clip((t-k)/w+.5, 0, 1)      # 1 kâğıt, 0 mürekkep
P = bas(K1, np.clip(T*1.12-.02, 0, 1.12)); P = np.minimum(P, bas(K2, np.clip(T*1.9+.10, 0, 1.12))); P[T < .10] = 0
ince = .80+.20*bas(K1, np.clip(T*1.05, 0, 1.12), .35)
if yum_ is not None: sq = sac/(ten+sac+kg+1e-4); ci = bas(K1, np.clip(sc*1.5+.05, 0, 1.12), .18); P = P*(1-yag)+yag*((1-sq)*yum_*(.93+.07*ince)+sq*(.45*yum_+.55*ci*np.clip(yum_+.35, 0, 1)))
ken = cv2.Canny((yay(L, 2.2)*255).astype(np.uint8), 26, 60).astype(np.float32)/255; ken = np.clip(yay(ken, 1.1)*2.2, 0, 1)*m; P *= 1-.85*ken*(1-(0 if yum_ is None else yag*.80))
kag, mur = np.array([.93, .90, .84]), np.array([.055, .05, .055]); C = mur+(kag-mur)*P[..., None]; rgb = np.stack([R, G, B], -1)
kr = np.array([.86, .055, .05])*np.clip(.45+T*.95, .3, 1.15)[..., None]; C = C*(1-kir[..., None])+(kr*(.30+.70*P[..., None]))*kir[..., None]
doy = rgb.max(-1)-rgb.min(-1); goz = goz if goz is not None else yay((np.clip((R-.62)*6, 0, 1)*np.clip((doy-.38)*7, 0, 1)*np.clip((G-.42)*7, 0, 1)*(1-kir)), 1.2); C = C*(1-goz[..., None])+np.clip(rgb*np.array([1.05, .86, .55]), 0, 1)*goz[..., None]
if A.levha:
    lv = cv2.resize(cv2.imread(A.levha, -1)[..., :3].astype(np.float32)/255, (L.shape[1], L.shape[0]), interpolation=cv2.INTER_CUBIC)[..., ::-1].clip(0, 1)*np.array([.955, .925, .865]); C = C*(1-lev[..., None])+lv*lev[..., None]
o = np.dstack([C[..., ::-1], al]); o = cv2.resize(o.astype(np.float32), (A.cikti_gen, int(o.shape[0]/A.olcek)), interpolation=cv2.INTER_AREA); cv2.imwrite(A.c, (o.clip(0, 1)*255).astype(np.uint8))

"""Doré'nin kızını kesik kâğıt kuklaya çevirir: baş ayrı, ağız kareleri (0 kapalı … 6 açık, g = gülümseme), göz kareleri (sol, kamera, yukarı, yarım, kapalı).
/root/.venv-buyut/bin/python3 tools/kiz_kukla.py CIKTI [onizleme.jpg]   girdi: varlik/acilis/kiz_b.webp"""
import cv2, numpy as np, sys, os
C = sys.argv[1]; os.makedirs(C, exist_ok=True); im = cv2.imread('varlik/acilis/kiz_b.webp', cv2.IMREAD_UNCHANGED).astype(np.float32); H, W = im.shape[:2]; K = np.array([212, 230, 240], np.float32); MU = np.array([20, 16, 20], np.float32)   # BGR kâğıt, mürekkep
K = np.median(im[430:560, 480:560, :3].reshape(-1, 3), 0); print('kağıt', K)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32); SS = 4
def cizim(fn, x0, y0, w, h):                      # 4 kat büyük çizilip küçültülen mürekkep maskesi
    m = np.zeros((h*SS, w*SS), np.uint8); fn(m, lambda p: np.round((np.array(p, float)-[x0, y0])*SS*16).astype(np.int32)); o = np.zeros((H, W), np.float32); o[y0:y0+h, x0:x0+w] = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)/255.; return o
def kar(a, renk, m): a[..., :3] = a[..., :3]*(1-m[..., None])+np.array(renk, np.float32)*m[..., None]
def egri(p, n=14):
    p = np.array(p, float); q = np.vstack([p[:1], p, p[-1:]]); o = []
    for i in range(1, len(q)-2):
        a, b, c, d = q[i-1:i+3]
        for t in np.linspace(0, 1, n, endpoint=i == len(q)-3): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
def cizgi(p, k0, k1, k2):                         # kalınlığı değişen kalem izi
    e = egri(p); n = len(e); t = np.linspace(0, 1, n); k = np.where(t < .5, k0+(k1-k0)*t*2, k1+(k2-k1)*(t*2-1)); d = np.gradient(e, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)+1e-6; nn = np.stack([-d[:, 1], d[:, 0]], 1); return np.vstack([e+nn*k[:, None]/2, (e-nn*k[:, None]/2)[::-1]])
# ── ağız ──
CX, AW = 404., 53.; lip = lambda x: 596+.012*(x-CX)+(-3.5)*np.exp(-((x-385)/14)**2)+2*np.exp(-((x-372)/10)**2)
def agiz(d, gul=0.):
    t = np.clip(1-((X-CX)/AW)**2, 0, 1); o = d*t**.62; LY = lip(X); yb = Y-LY; cen = d*.86*np.exp(-((X-(CX+18))/92)**2)*np.clip(1-(np.maximum(yb-46, 0)/74), 0, 1)**1.5
    def S(y): u = np.clip((y-LY)/34, 0, 1); u = u*u*(3-2*u); return np.where(y > LY, o*(1-u)+cen*u, 0)
    sy = Y.copy()
    for _ in range(12): sy = Y-S(sy)
    sy = np.where(yb > 0, np.maximum(sy, LY), Y-(-d*.10)*t*np.exp(-(yb/16)**2)); kos = gul*(np.exp(-((X-458)/20)**2-(yb/22)**2)*9+np.exp(-((X-356)/14)**2-(yb/20)**2)*5); a = cv2.remap(im, X-gul*np.exp(-((X-458)/24)**2-(yb/22)**2)*5, (sy+kos).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    if d > 1:
        xs = np.linspace(CX-AW, CX+AW, 60); tt = np.clip(1-((xs-CX)/AW)**2, 0, 1); ust = lip(xs)-1+0*xs; alt = lip(xs)+d*tt**.62+1
        m = cizim(lambda m, q: cv2.fillPoly(m, [q(np.vstack([np.c_[xs, ust], np.c_[xs, alt][::-1]]))], 255, cv2.LINE_AA, 4), 330, 570, 150, 110); kar(a, MU, m)
        if d > 14:                                 # üst diş sırası ve dil: gravürün kendi iki rengiyle
            td = np.c_[xs[14:46], (lip(xs)+2.5)[14:46]]; bd = np.c_[xs[14:46], (lip(xs)+2.5+min(9, d*.26)*np.clip(tt, 0, 1)**.8)[14:46]]; m = cizim(lambda m, q: cv2.fillPoly(m, [q(np.vstack([td, bd[::-1]]))], 255, cv2.LINE_AA, 4), 330, 570, 150, 110); kar(a, K*.97, m*.95)
            dl = [[CX-22+4, lip(CX)+d*.96], [CX-8, lip(CX)+d*.70], [CX+12, lip(CX)+d*.68], [CX+30, lip(CX)+d*.93]]; dil = np.vstack([egri(dl), np.c_[xs[42:18:-1], (alt-3)[42:18:-1]]]); m = cizim(lambda m, q: cv2.fillPoly(m, [q(dil)], 255, cv2.LINE_AA, 4), 330, 570, 150, 120); kar(a, [44, 34, 128], m*.9)
    return a
# ── göz ── (kiz_b koordinatı)
def goz(ad):
    a = im.copy()
    # açıklık çokgenleri: yakın göz ve uzak göz
    ya = [[414, 424], [424, 408], [440, 399], [458, 400], [478, 407], [470, 420], [455, 431], [436, 434], [422, 430]]; uz = [[292, 412], [298, 398], [312, 392], [326, 398], [332, 410], [328, 424], [316, 430], [300, 426]]
    kap = {'yarim': .5, 'kapali': 1.}.get(ad, 0)
    for P, (cx, cy), rr, no in ((ya, (446, 411), (20, 21), 0), (uz, (316, 411), (13, 20), 1)):
        dx, dy = {'sol': (0, 0), 'kamera': ((9, 2), (4, 2))[no], 'yukari': ((-1, -9), (-1, -7))[no], 'sag': ((17, 1), (8, 1))[no], 'asagi': ((-1, 8), (-1, 7))[no]}.get(ad, (0, 0))
        if ad == 'sol': continue
        P_ = egri(P+P[:1], 8); A = cizim(lambda m, q: cv2.fillPoly(m, [q(P_)], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)
        kar(a, K*.985, A); ir = cizim(lambda m, q: cv2.ellipse(m, tuple(int(v) for v in q([[cx+dx, cy+dy]])[0]), (int(rr[0]*SS*16), int(rr[1]*SS*16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4), 270, 370, 230, 80)
        hl = cizim(lambda m, q: cv2.ellipse(m, tuple(int(v) for v in q([[cx+dx+6*(1-no*.4), cy+dy-7]])[0]), (int(4.6*SS*16), int(5.2*SS*16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4), 270, 370, 230, 80)
        ic = cizim(lambda m, q: cv2.ellipse(m, tuple(int(v) for v in q([[cx+dx+1, cy+dy+rr[1]*.45]])[0]), (int(rr[0]*.62*SS*16), int(rr[1]*.38*SS*16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4), 270, 370, 230, 80)
        kar(a, MU, A*ir); kar(a, [46, 40, 40], A*ic*.7); kar(a, K, A*hl)
        ust = P[:5] if no == 0 else P[:5]; kar(a, MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi(ust, 4, 9 if no == 0 else 6, 4))], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)); kar(a, MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi(P[4:]+P[:1], 1.4, 2.6, 1.6))], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)*.85)
        if kap:                                    # göz kapağı: kâğıt rengi iner, altında kirpik çizgisi
            u = np.array(P[:5], float); l = np.array([P[0]]+P[:4:-1]+[P[4]], float); l = egri(l, 6)[np.linspace(0, len(egri(l, 6))-1, 5).round().astype(int)]; k_ = u+(l-u)*kap; kapak = np.vstack([egri(u-[0, 2]), egri(k_)[::-1]]); kar(a, K, cizim(lambda m, q: cv2.fillPoly(m, [q(kapak)], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)); kar(a, MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi(k_, 3, 7.5, 3))], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)); kar(a, MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi(u-[0, 3], 1.5, 3, 1.5))], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)*.8)
            for h_, kl in ((.16, 5.), (.34, 3.6), (.52, 2.6), (.70, 1.7)):      # kapağın gravür taraması: düz bırakılırsa beyaz göz akı okunuyor
                kv = u+(k_-u)*h_; kar(a, MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi(kv, 1.2, kl, .9))], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)*.92)
            for j in range(6): p = egri(k_)[8+j*7]; kar(a, MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi([p, p+[-1+j*.5, 5], p+[-3+j*1.0, 9+(j % 2)*2]], 2.6, 2, .8))], 255, cv2.LINE_AA, 4), 270, 370, 230, 80)*(kap == 1))
    return a
AG = (318, 556, 230, 190); GZ = (268, 360, 236, 92)
kir = lambda a, b: a[b[1]:b[1]+b[3], b[0]:b[0]+b[2]].clip(0, 255).astype(np.uint8)
def yumus(a, b):                                   # yama kenarı eriyerek biter
    o = kir(a, b).copy(); h, w = o.shape[:2]; m = np.minimum.reduce([np.clip(np.arange(w)/8, 0, 1)[None]*np.ones((h, 1)), np.clip((w-1-np.arange(w))/8, 0, 1)[None]*np.ones((h, 1)), np.clip(np.arange(h)/8, 0, 1)[:, None]*np.ones((1, w)), np.clip((h-1-np.arange(h))/8, 0, 1)[:, None]*np.ones((1, w))]); o[..., 3] = (o[..., 3]*m).astype(np.uint8); return o
AGZ = {str(i): agiz(d) for i, d in enumerate([0, 5, 11, 18, 26, 34, 42])}; AGZ['g'] = agiz(0, 3.0); AGZ['g2'] = agiz(0, 1.5); kar(AGZ['g'], MU, cizim(lambda m, q: cv2.fillPoly(m, [q(cizgi([[489, 566], [497, 580], [494, 597]], .8, 3., .8))], 255, cv2.LINE_AA, 4), 330, 540, 200, 120)*.8); GOZ = {k: goz(k) for k in ('kamera', 'yukari', 'asagi', 'sag', 'yarim', 'kapali')}
for k, v in AGZ.items(): cv2.imwrite(f'{C}/agiz_{k}.webp', yumus(v, AG), [cv2.IMWRITE_WEBP_QUALITY, 95])
for k, v in GOZ.items(): cv2.imwrite(f'{C}/goz_{k}.webp', yumus(v, GZ), [cv2.IMWRITE_WEBP_QUALITY, 95])
# ── baş ayrı parça: boynun altından eriyerek ayrılır ──
m = np.zeros((H, W), np.float32); P = egri([[60, 262], [70, 150], [330, 20], [560, -10], [800, 20], [955, 190], [935, 330], [890, 430], [880, 560], [850, 700], [760, 790], [660, 770], [560, 700], [470, 690], [395, 660], [330, 620], [275, 590], [240, 600], [222, 560], [225, 400], [205, 270], [60, 262]], 8)
cv2.fillPoly(m, [np.round(P).astype(np.int32)], 1.); np.save(f'{C}/_bas.npy', m)
if len(sys.argv) > 2:
    L = [];  
    for a, g in (('0', None), ('2', None), ('4', None), ('6', None), ('g', None), ('0', 'kamera'), ('5', 'kamera'), ('0', 'yukari'), ('0', 'asagi'), ('0', 'sag'), ('0', 'yarim'), ('g', 'kapali')):
        t = AGZ[a].copy()
        if g: x, y, w, h = GZ; q = yumus(GOZ[g], GZ).astype(np.float32); al = q[..., 3:]/255; t[y:y+h, x:x+w, :3] = t[y:y+h, x:x+w, :3]*(1-al)+q[..., :3]*al
        al = t[..., 3:]/255; t = t[..., :3]*al+np.array([90, 70, 60])*(1-al); t = t[150:760, 180:790].clip(0, 255).astype(np.uint8); cv2.putText(t, f'{a} {g or "sol"}', (12, 36), 0, 1, (0, 200, 255), 2); L.append(t)
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(L[i:i+4]) for i in (0, 4, 8)]))

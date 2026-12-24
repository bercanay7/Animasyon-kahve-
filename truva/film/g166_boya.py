"""166r ressamı: boya.py ile aynı bölge dosyasını okur, gerçek Limoges levhasındaki gibi boyar.
boya.py'den farkı: kumaşın ve zırhın ışıklı yanına altın tarama (kalınlığı ışığa göre değişen ince çizgi, gölgede noktaya kırılır), camın lifli dokusu, dış çizginin figüre ait olması,
gece göğü, tuğla çentikleri, yanan pencere, yüz modelajı. `ressam(L, E, B, k, kok)` kırpımla ve her ölçekle çalışır (k: birim başına piksel, kok: sol üst köşenin dünya konumu)."""
import json, os, sys, functools, numpy as np, cv2
from g166_ciz import yuz_golge
cv2.setNumThreads(1)
f32 = np.float32; R = lambda *q: np.array(q, f32)
VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva'); KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ALT = R(.36, .70, .90); SIYAH = R(.060, .042, .052)
# (koyu, orta): BGR. Cleveland levhasına bakarak gözle seçildi, ölçülmedi
KUMAS = dict(lacivert=(R(.13, .030, .022), R(.47, .125, .070)), kahve=(R(.015, .045, .14), R(.035, .22, .50)), bordo=(R(.045, .022, .085), R(.105, .065, .27)), turkuaz=(R(.20, .10, .02), R(.66, .46, .09)), koyu=(R(.045, .035, .038), R(.16, .11, .12)), zeytin=(R(.018, .055, .055), R(.065, .20, .20)))
FIGUR = {'beyaz', 'ten', 'altin', 'sac', 'serit', 'ates', 'kara', 'gumus', *KUMAS}      # dış çizgisi kendinin olan sınıflar
def G(a, s): return cv2.GaussianBlur(a, (0, 0), float(s)) if s > .25 else a
def ss(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def lerp(a, b, u): return a+(b-a)*u
@functools.lru_cache(64)
def _kare(tohum, n=512): r = np.random.default_rng(tohum); a = r.normal(size=(n, n)).astype(f32); a = cv2.GaussianBlur(np.pad(a, 16, mode='wrap'), (0, 0), 1.)[16:-16, 16:-16]; return a/a.std()
def gur(h, w, ox, oy, k, olcek, tohum, en=1.):
    """dünya konumuna bağlı gürültü: olcek birim; en>1 yatayda uzatır"""
    A = _kare(tohum); y = ((np.arange(h, dtype=f32)/k+oy)/olcek) % 512; x = ((np.arange(w, dtype=f32)/k+ox)/(olcek*en)) % 512
    Y0, X0 = np.floor(y).astype(int), np.floor(x).astype(int); fy, fx = (y-Y0)[:, None], (x-X0)[None]; fy = fy*fy*(3-2*fy); fx = fx*fx*(3-2*fx); Y1, X1 = (Y0+1) % 512, (X0+1) % 512; Y0 %= 512; X0 %= 512
    return ((A[np.ix_(Y0, X0)]*(1-fx)+A[np.ix_(Y0, X1)]*fx)*(1-fy)+(A[np.ix_(Y1, X0)]*(1-fx)+A[np.ix_(Y1, X1)]*fx)*fy).astype(f32)
def egik_gur(u, v, ou, ov, tohum):
    """eğik/kavisli eksende gürültü"""
    A = np.pad(_kare(tohum), ((0, 1), (0, 1)), mode='wrap'); return cv2.remap(A, np.mod(u/ou, 512).astype(f32), np.mod(v/ov, 512).astype(f32), cv2.INTER_LINEAR)*1.25
def tarama(P, faz, px, kir=None):
    """P: 0..1 örtme; faz: çizgi sayısı cinsinden; px: bir çizgi aralığının pikseli. kir: 0..1 çizgi boyunca kırılma"""
    c = np.abs((faz % 1)-.5)*2; p = P if kir is None else np.clip(P-kir*(1-P)*.9, 0, 1); aa = 1.6/max(px, 2); return ss(p*(1+aa)-(1-c), -aa*.5, aa*.9)*(p > .02)
def cizgi_ayir(L):
    d = 1-L.astype(f32)/255; return ss(d, .26, .66)
def sahiplik(E, B, d2, r=2.2):
    """figürlerin çevresindeki siyah çizgi figürün olsun: figür etiketleri mürekkebin içinde r birim büyür (2x etiket)"""
    n = max(1, int(round(r*2))); fg = np.isin(E, [i+1 for i, b in enumerate(B) if b['sinif'] in FIGUR and not b.get('arka')]); murek = d2 > .42; m = fg.copy(); D = E.copy(); kr = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    for _ in range(n):
        q = np.where(m, D, 0).astype(np.uint16); b = cv2.dilate(q, kr); y = (b > 0) & ~m & murek
        if not y.any(): break
        D[y] = b[y]; m |= y
    return D
def eksenler(E):
    """her bölgenin ana ekseni (radyan) ve uzunluk oranı: bütün etiketten bir kez (kırpımda değişmesin)"""
    o = {}; e = E[::2, ::2]; ys, xs = np.mgrid[0:e.shape[0], 0:e.shape[1]].astype(np.float64); n = int(e.max())+1; f = e.ravel().astype(np.int64); f = np.where(f < 0, 0, f); s = np.bincount(f, minlength=n).astype(np.float64)+1e-9; x, y = xs.ravel(), ys.ravel(); T = lambda a: np.bincount(f, a, n)/s; mx, my = T(x), T(y); a, b, c = T(x*x)-mx**2, T(x*y)-mx*my, T(y*y)-my**2
    for i in range(n):
        if s[i] < 6: continue
        w, v = np.linalg.eigh(np.array([[a[i], b[i]], [b[i], c[i]]])); o[i] = (float(np.arctan2(v[1, 1], v[0, 1])), float(np.sqrt(max(w[1], 1e-6)/max(w[0], 1e-6))))
    return o
ZEM = dict(yesil=(R(.026, .046, .031), R(.074, .138, .090), .78), agac=(R(.030, .050, .028), R(.092, .165, .084), .78), tugla=(R(.052, .027, .050), R(.140, .080, .172), .90), cati=(R(.035, .035, .10), R(.070, .108, .28), .88), tas=(R(.028, .045, .070), R(.080, .165, .25), .82))
def ressam(L, E, B, k, kok=(0., 0.), zemin='yesil', isik=(.62, -.62), eks=None):
    """L: k ölçeğinde gri çizgi (0..255); E: aynı boyda etiket (int); çıktı BGR 0..1 float32"""
    h, w = L.shape; ox, oy = kok; d = cizgi_ayir(L); X = np.broadcast_to(np.arange(w, dtype=f32)[None]/k+ox, (h, w)); Y = np.broadcast_to(np.arange(h, dtype=f32)[:, None]/k+oy, (h, w)); eks = eks or eksenler(E)
    n1, n2, n3 = gur(h, w, ox, oy, k, 22, 11), gur(h, w, ox, oy, k, 3.2, 12), gur(h, w, ox, oy, k, .42, 13); lif = gur(h, w, ox, oy, k, .30, 14, 9.)*.6+gur(h, w, ox, oy, k, .34, 15, .12)*.4      # camın lifi
    O = np.zeros((h, w, 3), f32); sinif = [zemin]+[b['sinif'] for b in B]; lx, ly = isik; nl = np.hypot(lx, ly); lx, ly = lx/nl, ly/nl; kal = None
    for i in np.unique(E):
        if i < 0: continue
        s = sinif[i]; b = B[i-1] if i else {}; m0 = (E == i).astype(np.uint8); x0, y0, bw, bh = cv2.boundingRect(m0); p = int(6*k); y1, x1 = min(h, y0+bh+p), min(w, x0+bw+p); y0, x0 = max(0, y0-p), max(0, x0-p); sl = (slice(y0, y1), slice(x0, x1)); m = m0[sl].astype(f32); al = np.clip((G(m, .22*k)-.5)*2.4+.5, 0, 1)[..., None]
        D = d[sl]; N1, N2, N3, LF = n1[sl], n2[sl], n3[sl], lif[sl]; C = (1+.085*np.clip(N1, -2, 2)+.05*np.clip(N2, -2, 2)+.035*np.clip(N3, -2.5, 2.5)+.045*np.clip(LF, -2.5, 2.5))[..., None]; XX, YY = X[sl], Y[sl]; KD = np.clip(D*1.15, 0, 1)[..., None]; sh_ = D.shape
        if s in ('gok', 'kara'): yog = lit = f = hh = None
        else:
            mm = G(m, 2.6*k)+1e-3; yog = np.clip(G(D*m, 2.6*k)/mm, 0, 1); ak = m*(1-D); hh = G(ak, .9*k)*.45+G(ak, 2.2*k)*.75+(cv2.resize(G(cv2.resize(ak, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), 2.5*k), (sh_[1], sh_[0]), interpolation=cv2.INTER_LINEAR) if min(sh_) > 24 else G(ak, 5.*k)); gx, gy = cv2.Sobel(hh, cv2.CV_32F, 1, 0, ksize=5)/128*k, cv2.Sobel(hh, cv2.CV_32F, 0, 1, ksize=5)/128*k; lit = -(gx*lx+gy*ly); lit = lit/(np.sqrt(gx*gx+gy*gy)*.35+.10); f = np.clip(.60-.95*yog+.42*np.clip(lit, -1, 1)+.03*N2, 0, 1)
            aci, uz = eks.get(i, (0., 1.)); aci = np.radians(b['yon']) if 'yon' in b else (aci+np.pi/2 if uz > 1.35 else np.radians(-28)); ara = b.get('ara', 1.25); u = XX*np.cos(aci+np.pi/2)+YY*np.sin(aci+np.pi/2); faz = (u+hh*2.2)/ara+.10*N2; kir = ss(gur(*sh_, ox+x0/k, oy+y0/k, k, .55, 21+i % 7), -.6, 1.2); cek = egik_gur(faz*ara, XX*np.cos(aci)+YY*np.sin(aci), .16, 3.4, 41+i % 5)      # altının fırça izi
        def altin(P, guc=1.): t = tarama(np.clip(P, 0, 1), faz, ara*k, kir); return (t*guc)[..., None], ALT*(1+.05*np.clip(N2, -2, 2)+.055*np.clip(cek, -2, 2)+.03*np.clip(N1, -2, 2))[..., None]*lerp(.74, 1.04, np.clip(P, 0, 1)[..., None])
        if s in KUMAS:
            a, c = KUMAS[s]; T = lerp(a, c, ss(f, .10, .78)[..., None])*C; q, A = altin(ss(f, .56, 1.02)*b.get('altin', 1.)*.92); T = lerp(T, A, q*.95); XO = lerp(T, SIYAH, KD)
        elif s in ('altin', 'sac'):
            a, c = (R(.030, .085, .17), R(.10, .33, .55)) if s == 'altin' else (R(.03, .09, .17), R(.09, .31, .50)); T = lerp(a, c, ss(f, .05, .6)[..., None])*C; P = ss(f, .12, .74)*(.88+.10*ss(lit, .2, 1.)); q, A = altin(P*(1. if s == 'altin' else .95)); T = lerp(T, A*(1.02 if s == 'altin' else .95), q*.97); pr = ss(f, .82, 1.05)[..., None]; T = lerp(T, R(.62, .88, .98), pr*.45*q); XO = lerp(T, R(.028, .035, .060), KD)
        elif s == 'gumus': T = lerp(R(.20, .17, .16), R(.86, .82, .80), ss(f, .08, .85)[..., None])*C; XO = lerp(T, SIYAH, KD)
        elif s in ('beyaz', 'ten'):
            kn = cv2.resize(cv2.distanceTransform((cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA) > .5).astype(np.uint8), cv2.DIST_L2, 5), (sh_[1], sh_[0]), interpolation=cv2.INTER_LINEAR)*4/k; hac = np.exp(-kn/(7. if s == 'beyaz' else 3.))*(.30 if s == 'beyaz' else .22); sh = np.clip(1.02-f*1.15+hac*(1-.55*np.clip(lit, -1, 1)), 0, 1)[..., None]; T = lerp(R(.975, .965, .965), R(.56, .50, .52), sh**1.15); T = T*(1+.010*N1+.008*N2+.010*N3)[..., None]
            if b.get('yuz'): ay_, allik, dudak = yuz_golge(b['yuz'], XX, YY); ay_ = np.clip(ay_+.045*N2, 0, 1)[..., None]; T = lerp(R(.46, .40, .43), R(.97, .955, .96), ay_)*(1+.012*N1+.014*N3)[..., None]; T = T*lerp(R(1, 1, 1), R(.74, .82, 1.02), (np.clip(allik, 0, 1)*.60)[..., None]); T = T*lerp(R(1, 1, 1), R(.60, .60, .92), (dudak*.75)[..., None])
            elif s == 'ten': T = T*lerp(R(1, 1, 1), R(.87, .89, 1.01), (ss(N2+.6*N1, -.2, 1.6)*.55*(1-sh[..., 0]))[..., None])
            XO = lerp(T, SIYAH*1.4, KD)
        elif s == 'serit': T = lerp(R(.93, .95, .965), R(.66, .68, .71), (np.clip(1-hh/2.1, 0, 1)*.8)[..., None])*(1+.02*N2+.015*N3)[..., None]; XO = lerp(T, SIYAH, KD)
        elif s in ZEM:
            a, c, g = ZEM[s]
            if kal is None: di = cv2.distanceTransform((d > .5).astype(np.uint8), cv2.DIST_L2, 3); kal = ss(cv2.dilate(di, np.ones((3, 3), np.uint8), iterations=max(1, int(.45*k)))*2/k, .55, 1.7)      # çizginin kalınlığı: tarama sönük, dış çizgi parlak
            T = lerp(a, c, np.clip(.60+(.10 if s == 'yesil' else .20)*N1+.10*N2-yog*.55, 0, 1)[..., None])*C; ser = np.clip(.80+.24*N1+.05*N3, .30, 1)*lerp(.58, 1., kal[sl]); q = (np.clip(D*1.3-.16, 0, 1)*ser*g*b.get('cizgi', 1.))[..., None]
            if s == 'tugla' and not b.get('dolu'):      # duvardaki ince tuğla çentikleri
                sy = 4.1; sx = 6.6; r_ = np.floor(YY/sy); u_ = XX/sx+.5*(r_ % 2); c_ = np.floor(u_); z = np.mod(np.sin(r_*127.1+c_*311.7)*43758.5453, 1.); z2 = np.mod(np.sin(r_*269.5+c_*183.3)*24634.6345, 1.); dx = (u_-c_-.5-(z2-.5)*.22)*sx; dy = (YY/sy-r_-.5)*sy; t = ss(.24-np.abs(dx), -.10, .10)*ss(1.05-np.abs(dy)*(1+z2*.5), 0, .35)*(z > .42)*ss(1-yog, .72, .93); q = np.maximum(q, (t*(.30+.50*z2)*ser)[..., None])
            XO = lerp(T, ALT*(1+.05*np.clip(N2, -2, 2)+.04*np.clip(cek, -2, 2))[..., None], q)
            if b.get('dolu'):                           # ışık alan yüz: altın dolgu, siyah çizgi (levhadaki mazgal ve kubbe gibi)
                T2 = lerp(R(.045, .035, .075), R(.075, .13, .24), ss(f, .0, .6)[..., None])*C; q2, A = altin(ss(f, .06, .66)*b['dolu']); T2 = lerp(T2, A*.95, q2*.95); XO = lerp(T2, SIYAH, KD)
        elif s == 'gok':
            g0, g1 = b.get('y0', 0.), b.get('y1', 170.); v = np.clip((YY-g0)/max(1., g1-g0), 0, 1)[..., None]; T = lerp(R(.105, .020, .011), R(.345, .110, .035), v**2.1)*(1+.10*np.clip(N1, -2, 2)+.035*np.clip(N2, -2, 2)+.03*np.clip(N3, -2, 2)+.05*np.clip(gur(*sh_, ox+x0/k, oy+y0/k, k, 1.1, 31, 14.), -2, 2))[..., None]; XO = lerp(T, SIYAH, KD*b.get('cizgi', 0.))
        elif s == 'deniz': T = lerp(R(.56, .445, .415), R(.30, .22, .205), np.clip(yog*.95+.16*N1+.06*N2, 0, 1)[..., None])*C; XO = lerp(T, SIYAH*1.1, KD*.94)
        elif s == 'ates': c0 = np.clip(yog*1.5+.10*N2+np.clip(-lit, 0, 1)*.25, 0, 1)[..., None]; T = lerp(lerp(R(.86, .97, 1.), R(.25, .72, 1.), ss(c0, .05, .45)), R(.05, .27, .90), ss(c0, .40, 1.)); XO = lerp(T, R(.035, .030, .25), KD)
        else: XO = np.zeros((*sh_, 3), f32)+R(.022, .014, .016)*C
        if b.get('ton'): XO = np.clip(XO*R(*b['ton']), 0, 1)
        O[sl] = O[sl]*(1-al)+XO*al
    return O
def pencere(O, k, kok, W, guc=1.):
    """yanan pencereler: W = [(x, y, en, boy, parlaklık)] dünya birimi"""
    h, w = O.shape[:2]
    for x, y, a, b, g in W:
        X, Y = (x-kok[0])*k, (y-kok[1])*k; p = int(9*k)
        if X < -p or Y < -p or X > w+p or Y > h+p: continue
        x0, y0, x1, y1 = max(0, int(X)-p), max(0, int(Y)-p), min(w, int(X+a*k)+p), min(h, int(Y+b*k)+p)
        if x1 <= x0 or y1 <= y0: continue
        m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.rectangle(m, (int((X-x0)*16), int((Y-y0)*16)), (int((X-x0+a*k)*16), int((Y-y0+b*k)*16)), 255, -1, cv2.LINE_AA, 4); m = m.astype(f32)/255; q = O[y0:y1, x0:x1]; u = np.clip(1-(np.arange(y0, y1, dtype=f32)[:, None]-Y)/(b*k), 0, 1); ic = lerp(R(.10, .42, .86), R(.55, .90, 1.), u[..., None]**.7); q[:] = q*(1-m[..., None]*g)+ic*m[..., None]*g; q += (G(m, 1.0*k)*.34+G(m, 2.6*k)*.42)[..., None]*R(.05, .24, .52)*g*guc
    return O
def tozla(O, k, kok, siklik=.0072):
    """camın içindeki ince tozlar (altın ve ak): dünya konumuna bağlı"""
    h, w = O.shape[:2]; a = 40.
    for gy in range(int(np.floor(kok[1]/a)), int((kok[1]+h/k)//a)+1):
        for gx in range(int(np.floor(kok[0]/a)), int((kok[0]+w/k)//a)+1):
            r = np.random.default_rng((gy+500)*4000+gx+500); n = int(a*a*siklik)
            for u, v, c, g in zip(r.random(n), r.random(n), r.random(n), r.uniform(.30, .95, n)):
                x, y = ((gx+u)*a-kok[0])*k, ((gy+v)*a-kok[1])*k; q = .17*(.6+c)*k
                if -2 < x < w+1 and -2 < y < h+1:
                    X0, Y0, X1, Y1 = max(0, int(x-q-1)), max(0, int(y-q-1)), min(w, int(x+q+2)), min(h, int(y+q+2))
                    if X1 > X0 and Y1 > Y0: yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(f32); t = (np.clip(q+.5-np.hypot(xx-x, yy-y), 0, 1)*g)[..., None]; O[Y0:Y1, X0:X1] = O[Y0:Y1, X0:X1]*(1-t)+(R(.50, .72, .86) if c < .7 else R(.86, .86, .87))*t
    return O

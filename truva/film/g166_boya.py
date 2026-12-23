"""166r ressamı: boya.py ile aynı bölge dosyasını okur, gerçek Limoges levhasındaki gibi boyar.
boya.py'den farkı: kumaşın ve zırhın ışıklı yanına altın tarama (kalınlığı ışığa göre değişen ince çizgi, gölgede noktaya kırılır), camın lifli dokusu, dış çizginin figüre ait olması,
gece göğü, tuğla çentikleri, yanan pencere, çimen ve çiçek. Çizim işlevi `ressam(L, E, B, k, kok)` kırpımla ve her ölçekle çalışır (k: birim başına piksel)."""
import json, os, sys, functools, numpy as np, cv2
from g166_ciz import yuz_golge
cv2.setNumThreads(1)
f32 = np.float32; R = lambda *q: np.array(q, f32)
VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva'); KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ALT = R(.36, .70, .90); SIYAH = R(.060, .042, .052)
# (koyu, orta): BGR. Gerçek levhadan ölçülen saydam mine renkleri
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
def yon_alani(m, k):
    """bölgenin ana ekseni (radyan)"""
    ys, xs = np.where(m[::4, ::4]); 
    if len(xs) < 8: return 0., 1.
    c = np.cov(np.stack([xs, ys]).astype(np.float64)); w, v = np.linalg.eigh(c); return float(np.arctan2(v[1, 1], v[0, 1])), float(np.sqrt(max(w[1], 1e-6)/max(w[0], 1e-6)))
def ressam(L, E, B, k, kok=(0., 0.), zemin='yesil', isik=(.62, -.62), gece=0., tohum=1, W=1., cizgiler=None):
    """L: k ölçeğinde gri çizgi (0..255); E: aynı boyda etiket (int); kok: sol üst köşenin dünya konumu. Çıktı BGR 0..1 float32"""
    h, w = L.shape; ox, oy = kok; d = cizgi_ayir(L); yy, xx = np.mgrid[0:h, 0:w].astype(f32); X, Y = xx/k+ox, yy/k+oy
    n1, n2, n3 = gur(h, w, ox, oy, k, 22, 11), gur(h, w, ox, oy, k, 3.2, 12), gur(h, w, ox, oy, k, .42, 13); lif = gur(h, w, ox, oy, k, .30, 14, 9.)*.6+gur(h, w, ox, oy, k, .34, 15, .12)*.4      # camın lifi
    cam = (1+.085*np.clip(n1, -2, 2)+.05*np.clip(n2, -2, 2)+.035*np.clip(n3, -2.5, 2.5)+.045*np.clip(lif, -2.5, 2.5))[..., None]
    O = np.zeros((h, w, 3), f32); sinif = [zemin]+[b['sinif'] for b in B]; ids = [i for i in np.unique(E) if i >= 0]; lx, ly = isik; nl = np.hypot(lx, ly); lx, ly = lx/nl, ly/nl
    for i in ids:
        s = sinif[i]; b = B[i-1] if i else {}; m0 = E == i; ys, xs = np.where(m0); p = int(6*k); y0, y1, x0, x1 = max(0, ys.min()-p), min(h, ys.max()+p+1), max(0, xs.min()-p), min(w, xs.max()+p+1); sl = (slice(y0, y1), slice(x0, x1)); m = m0[sl].astype(f32); al = np.clip((G(m, .22*k)-.5)*2.4+.5, 0, 1)[..., None]
        D = d[sl]; C = cam[sl]; N1, N2, N3 = n1[sl], n2[sl], n3[sl]; mm = G(m, 2.6*k)+1e-3; yog = np.clip(G(D*m, 2.6*k)/mm, 0, 1); ak = m*(1-D); hh = G(ak, .9*k)*.45+G(ak, 2.2*k)*.75+G(ak, 5.*k)*1.0; gx, gy = cv2.Sobel(hh, cv2.CV_32F, 1, 0, ksize=5)/128*k, cv2.Sobel(hh, cv2.CV_32F, 0, 1, ksize=5)/128*k; lit = -(gx*lx+gy*ly); lit = lit/(np.sqrt(gx*gx+gy*gy)*.35+.10); f = np.clip(.60-.95*yog+.42*np.clip(lit, -1, 1)+.03*N2, 0, 1); KD = np.clip(D*1.15, 0, 1)[..., None]
        XX, YY = X[sl], Y[sl]; aci, uz = yon_alani(m > .5, k); aci = np.radians(b['yon']) if 'yon' in b else (aci+np.pi/2 if uz > 1.35 else np.radians(-28)); ara = b.get('ara', 1.25); u = XX*np.cos(aci+np.pi/2)+YY*np.sin(aci+np.pi/2); faz = (u+hh*2.2)/ara+.10*N2; kir = ss(gur(y1-y0, x1-x0, ox+x0/k, oy+y0/k, k, .55, 21+i % 7), -.6, 1.2)
        cek = egik_gur(faz*ara, XX*np.cos(aci)+YY*np.sin(aci), .16, 3.4, 41+i % 5)      # altının fırça izi: tarama yönünde uzun, ince
        def altin(P, guc=1.): t = tarama(np.clip(P, 0, 1), faz, ara*k, kir); return (t*guc)[..., None], ALT*(1+.05*np.clip(N2, -2, 2)+.055*np.clip(cek, -2, 2)+.03*np.clip(N1, -2, 2))[..., None]*lerp(.74, 1.04, np.clip(P, 0, 1)[..., None])
        if s in KUMAS:
            a, c = KUMAS[s]; T = lerp(a, c, ss(f, .10, .78)[..., None])*C; q, A = altin(ss(f, .56, 1.02)*b.get('altin', 1.)); T = lerp(T, A, q*.95); XO = lerp(T, SIYAH, KD)
        elif s in ('altin', 'sac'):
            a, c = (R(.030, .085, .17), R(.10, .33, .55)) if s == 'altin' else (R(.03, .09, .17), R(.09, .31, .50)); T = lerp(a, c, ss(f, .05, .6)[..., None])*C; q, A = altin(ss(f, .12, .62)*(1. if s == 'altin' else .92)); T = lerp(T, A*(1.02 if s == 'altin' else .95), q*.97); pr = ss(f, .80, 1.05)[..., None]; T = lerp(T, R(.62, .88, .98), pr*.5); XO = lerp(T, R(.028, .035, .060), KD)
        elif s == 'gumus': T = lerp(R(.20, .17, .16), R(.86, .82, .80), ss(f, .08, .85)[..., None])*C; XO = lerp(T, SIYAH, KD)
        elif s in ('beyaz', 'ten'):
            sh = np.clip(1.02-f*1.15, 0, 1)[..., None]; T = lerp(R(.975, .965, .965), R(.56, .50, .52), sh**1.15); T = T*(1+.018*N1+.012*N2+.012*N3)[..., None]
            if b.get('yuz'): ay_, allik, dudak = yuz_golge(b['yuz'], XX, YY); ay_ = np.clip(ay_+.045*N2, 0, 1)[..., None]; T = lerp(R(.46, .40, .43), R(.97, .955, .96), ay_)*(1+.012*N1+.014*N3)[..., None]; T = T*lerp(R(1, 1, 1), R(.74, .82, 1.02), (np.clip(allik, 0, 1)*.60)[..., None]); T = T*lerp(R(1, 1, 1), R(.60, .60, .92), (dudak*.75)[..., None])
            elif s == 'ten': T = T*lerp(R(1, 1, 1), R(.87, .89, 1.01), (ss(N2+.6*N1, -.2, 1.6)*.55*(1-sh[..., 0]))[..., None])
            XO = lerp(T, SIYAH*1.4, KD)
        elif s == 'serit': T = lerp(R(.93, .95, .965), R(.66, .68, .71), (np.clip(1-hh/2.1, 0, 1)*.8)[..., None])*(1+.02*N2+.015*N3)[..., None]; XO = lerp(T, SIYAH, KD)
        elif s in ('yesil', 'tugla', 'cati', 'tas', 'agac'):
            a, c, g = dict(yesil=(R(.028, .050, .034), R(.080, .150, .098), .80), agac=(R(.035, .055, .030), R(.110, .185, .095), .82), tugla=(R(.055, .028, .052), R(.150, .085, .185), .92), cati=(R(.035, .035, .10), R(.075, .115, .30), .92), tas=(R(.03, .05, .08), R(.09, .19, .29), .88))[s]; T = lerp(a, c, np.clip(.60+.22*N1+.10*N2-yog*.55, 0, 1)[..., None])*C; ser = np.clip(.80+.24*N1+.05*N3, .30, 1); q = (np.clip(D*1.25-.10, 0, 1)*ser*g)[..., None]; XO = lerp(T, ALT*(1+.05*np.clip(N2, -2, 2)+.04*np.clip(cek, -2, 2))[..., None], q)
            if b.get('dolu'):                           # ışık alan yüz: altın dolgu, siyah çizgi (levhadaki mazgal ve kubbe gibi)
                T2 = lerp(R(.045, .035, .075), R(.075, .13, .24), ss(f, .0, .6)[..., None])*C; q2, A = altin(ss(f, .06, .60)*b['dolu']); T2 = lerp(T2, A, q2*.95); XO = lerp(T2, SIYAH, KD)
        elif s == 'gok':
            v = np.clip((YY-b.get('y0', 0.))/max(1., b.get('y1', 170.)-b.get('y0', 0.)), 0, 1)[..., None]; T = lerp(R(.115, .022, .012), R(.345, .110, .035), v**2.1)*(1+.10*np.clip(N1, -2, 2)+.035*np.clip(N2, -2, 2)+.03*np.clip(N3, -2, 2)+.05*np.clip(gur(y1-y0, x1-x0, ox+x0/k, oy+y0/k, k, 1.1, 31, 14.), -2, 2))[..., None]; XO = lerp(T, SIYAH, KD*b.get('cizgi', 0.))
        elif s == 'deniz': T = lerp(R(.62, .50, .47), R(.36, .27, .25), np.clip(yog*.9+.12*N1, 0, 1)[..., None])*C; XO = lerp(T, SIYAH*1.1, KD*.94)
        elif s == 'ates': c0 = np.clip(yog*1.5+.10*N2+np.clip(-lit, 0, 1)*.25, 0, 1)[..., None]; T = lerp(lerp(R(.86, .97, 1.), R(.25, .72, 1.), ss(c0, .05, .45)), R(.05, .27, .90), ss(c0, .40, 1.)); XO = lerp(T, R(.035, .035, .34), KD)
        else: XO = np.zeros((*D.shape, 3), f32)+R(.022, .014, .016)*C
        if b.get('ton'): XO = np.clip(XO*R(*b['ton']), 0, 1)
        O[sl] = O[sl]*(1-al)+XO*al
    return O
def tozla(O, k, kok, tohum=5, siklik=1/2300.):
    """camın içindeki ince tozlar (altın ve ak)"""
    h, w = O.shape[:2]; r = np.random.default_rng(tohum+int(kok[0]*7+kok[1]*13)); n = int(h*w/(k*k)*siklik*16*.45)
    for a, b_, c, g in zip(r.uniform(0, w, n), r.uniform(0, h, n), r.random(n), r.uniform(.35, 1, n)):
        y, x = int(b_), int(a); q = max(1, int(round(k/4*(.6+c)))); O[y:y+q, x:x+q] = O[y:y+q, x:x+q]*(1-g)+(R(.50, .72, .86) if c < .7 else R(.86, .86, .87))*g
    return O

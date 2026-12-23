"""Deniz tamamlama: çizgi ve zemin ayrı doldurulur. deniz_doldur(im4, delik, kaynak) -> im4"""
import time
from kal_arac import *
def cizgi_ayir(im, k):
    """denizi zemin (çizgisiz lavanta) ve çizgi örtüsüne (0..1) ayırır"""
    g = im.astype(f32).max(2); n = int(5.0*k) | 1; e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, n)); q = cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2.5*k) | 1, int(3.2*k) | 1)); z = cv2.morphologyEx(q, cv2.MORPH_CLOSE, e); z = cv2.resize(cv2.GaussianBlur(z, (0, 0), .8*k), (g.shape[1], g.shape[0]), interpolation=cv2.INTER_LINEAR); return z, np.clip((z-g)/np.maximum(z-52, 30), 0, 1)
def zemin_doldur(im, La, delik, k, tohum=0):
    """çizgisiz zemini deliğe taşır: geniş, yumuşak geçiş + gerçek bulutlanma"""
    s = .5/k; H, W = im.shape[:2]; h, w = int(H*s), int(W*s); wt = (1-np.clip(La*2.5, 0, 1))*(delik == 0); a = cv2.resize(im.astype(f32)*wt[..., None], (w, h), interpolation=cv2.INTER_AREA); b = cv2.resize(wt, (w, h), interpolation=cv2.INTER_AREA)
    Z = np.zeros_like(a); T = np.zeros_like(b); lv = [(a, b)]
    while min(lv[-1][1].shape) > 3: p, q = lv[-1]; lv.append((cv2.pyrDown(p), cv2.pyrDown(q)))
    c = lv[-1][0]/np.maximum(lv[-1][1], 1e-4)[..., None]
    for p, q in lv[-2::-1]: c = cv2.pyrUp(c, dstsize=(q.shape[1], q.shape[0])); r = np.clip(q*3, 0, 1)[..., None]; c = c*(1-r)+p/np.maximum(q, 1e-4)[..., None]*r
    return c, s      # düşük çözünürlüklü zemin (0.5/birim)
def yon_yumusat(La, k, boy=7., tek=2):
    """çizgi örtüsünü kendi yönünde yumuşatır (kopukluk ve basamak kaybolur), sonra yeniden keskinleştirir"""
    q = cv2.GaussianBlur(La, (0, 0), .5*k); gx = cv2.Sobel(q, cv2.CV_32F, 1, 0); gy = cv2.Sobel(q, cv2.CV_32F, 0, 1); s = 2.2*k; a, b, c = [cv2.GaussianBlur(v, (0, 0), s) for v in (gx*gx, gy*gy, gx*gy)]; th = .5*np.arctan2(2*c, a-b)+np.pi/2; tx, ty = np.cos(th).astype(f32), np.sin(th).astype(f32); f = np.sign(tx+1e-6); tx, ty = tx*f, ty*f
    H, W = La.shape; Y, X = np.mgrid[0:H, 0:W].astype(f32); o = La
    for _ in range(tek):
        n = int(boy*k/2/2); ac = o.copy(); w0 = 1.
        for yon in (1, -1):
            px, py = X.copy(), Y.copy()
            for i in range(1, n+1): vx = cv2.remap(tx, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); vy = cv2.remap(ty, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); px += vx*2*yon; py += vy*2*yon; w = float(np.exp(-(i/(n*.55))**2)); ac += w*cv2.remap(o, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); w0 += w
        o = ac/w0; o = np.clip((o-.5)*1.7+.5, 0, 1)
    return o
def deniz_doldur(im, delik, kaynak=None, k=4, r=11, tohum=0, yum=True, ara=None):
    t = time.time(); o, ad = doldur(im, delik, kaynak, kes_=1, r=r, ton=0., k=k, D=1.2, ara=ara); d = cv2.dilate(delik.astype(np.uint8), np.ones((int(2*k) | 1,)*2, np.uint8)); ys, xs = np.nonzero(d); p = int(30*k); y0, y1, x0, x1 = max(0, ys.min()-p), min(im.shape[0], ys.max()+p), max(0, xs.min()-p), min(im.shape[1], xs.max()+p); s = np.s_[y0:y1, x0:x1]
    z, La = cizgi_ayir(o[s], k); _, L0 = cizgi_ayir(im[s], k); dl = d[s]
    if yum: q = yon_yumusat(La, k); m = cv2.GaussianBlur((dl > 0).astype(f32), (0, 0), 1.5*k); La = La*(1-m)+q*m
    c, sc = zemin_doldur(im[s], L0, dl, k); Z = cv2.resize(c, (x1-x0, y1-y0), interpolation=cv2.INTER_CUBIC)
    # bulutlanma: bilinen bir komşu denizden orta frekans
    rs = np.random.default_rng(tohum); lo = np.array([34., 30., 34.], f32); F = Z*(1-La[..., None])+lo*La[..., None]; g = rs.normal(size=(F.shape[0]//2+1, F.shape[1]//2+1)).astype(f32); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 1.1), (F.shape[1], F.shape[0]))*4.; n2 = cv2.resize(cv2.GaussianBlur(rs.normal(size=(F.shape[0]//24+2, F.shape[1]//40+2)).astype(f32), (0, 0), .9), (F.shape[1], F.shape[0]), interpolation=cv2.INTER_CUBIC)*14; F += (g+n2)[..., None]*(1-La[..., None])*np.array([.75, 1.05, 1.05], f32)
    m = np.clip(cv2.GaussianBlur((delik[s] > 0).astype(f32), (0, 0), 1.2*k)*2.2, 0, 1)[..., None]; q = o.copy(); q[s] = np.clip(im[s]*(1-m)+F*m, 0, 255).astype(np.uint8); return q

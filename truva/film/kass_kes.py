"""164v kesikleri: her figür kendi çizgisinden, komşuları ayıklanmış ve örtülen yeri tamamlanmış olarak yeniden boyanır; çevresi kesintisiz siyah çizgiyle kapanır.
  python kass_kes.py AD ...      -> ../parca/AD.png/.json (dünya birimi 164v'ninki)
  python kass_kes.py liste
KESIK sözlüğü: ad -> dict(fig=[figür], mil=(x,y), olcek=, ek=işlev(C), cik=[çıkarılacak bölge adları])"""
import sys, os, json, numpy as np, cv2, time
import kass_boya as K, kass_mine as M_
from kass_boya import firca, sil, f32
from motor import KLASOR, egri
r0 = np.random.default_rng(17)
class Tuv:
    """kesiğin çalışma yüzeyi: dünya koordinatıyla çizilir, içeride kırpılmış (4x çizgi, 2x etiket)"""
    def __init__(s, x0, y0, x1, y1): s.x0, s.y0, s.x1, s.y1 = x0, y0, x1, y1; s.L = np.full(((y1-y0)*4, (x1-x0)*4), 255, np.uint8); s.E = np.zeros(((y1-y0)*2, (x1-x0)*2), np.int32); s.B = []; s.r = np.random.default_rng(5)
    def T(s, P): return np.asarray(P, float)-(s.x0, s.y0)
    def bolge(s, ad, sinif, P, **k): s.B.append(dict(ad=ad, sinif=sinif, figur='x', **k)); cv2.fillPoly(s.E, [np.round(s.T(P)*2*16).astype(np.int32)], len(s.B), cv2.LINE_8, 4)
    def firca(s, P, w, uc=(.4, .2), n=60): firca(s.L, s.T(P), w, uc, n=n)
    def sil(s, P): sil(s.L, s.T(P))
    def cevre(s, P, w=1.4): P = np.vstack([P, P[:1]]); firca(s.L, s.T(P), w, (1, 1), n=max(80, len(P)*8))
    def dolu(s, ad, sinif, P, w=1.4, **k): s.sil(P); s.bolge(ad, sinif, P, **k); s.cevre(P, w)
    # ---- giysi: yukarıdan aşağı açılan, kıvrımlı etek
    def etek(s, ad, sinif, U, A, kat=7, bant=None, tohum=1, w=1.25, dalga=2.6, **k):
        """U: üst kenar noktaları (soldan sağa), A: alt kenar noktaları (soldan sağa). kıvrımlar üstten alta yelpaze gibi iner"""
        r = np.random.default_rng(tohum); u, a = egri(np.array(U, float), 80), egri(np.array(A, float), 160); t = np.linspace(0, 1, len(a)); a = a+np.stack([0*t, dalga*np.sin(t*np.pi*(kat*2-1)+.4)*np.sin(np.clip(t*1.0, 0, 1)*np.pi)**.3], 1); yan = lambda p, q, b: np.array([p+(q-p)*v+np.array([b*np.sin(np.pi*v**.8), 0]) for v in np.linspace(0, 1, 14)]); g = (a[-1][0]-a[0][0]); sol, sag = yan(u[0], a[0], -g*.035), yan(u[-1], a[-1], g*.035); P = np.vstack([u, sag, a[::-1], sol[::-1]]); s.sil(P); s.bolge(ad, sinif, P, **k); s.cevre(P, w)
        for i in range(1, kat):
            v = i/kat+r.uniform(-.25, .25)/kat; p, q = u[int(v*(len(u)-1))], a[int(v*(len(a)-1))]; ba = r.uniform(0, .22); so = r.uniform(.86, .985); L_ = np.array([p+(q-p)*z+np.array([(np.sin(np.pi*z)*(v-.5)*g*.10), 0]) for z in np.linspace(ba, so, 12)]); s.firca(L_, [.35, 1.15, 1.35, .9, .3], (.15, .1), n=90)
            if r.random() < .75:      # kıvrımın gölge yanında kısa tarama
                for z in np.linspace(.35, .92, int(r.integers(7, 13))): j = int(z*11); c = L_[min(j, 11)]; d = np.array([r.uniform(4, 8.5)*(1 if r.random() < .85 else .6), r.uniform(.8, 2.4)]); s.firca([c, c+d*.55+(0, .2), c+d], .72, (.8, .1), n=14)
            if r.random() < .5: z = r.uniform(.1, .4); c = L_[int(z*11)]; s.firca([c+(3, 0), c+(4.4, 9), c+(3.6, 20)], [.3, .8, .25], (.1, .1), n=30)
        if bant: b = np.vstack([a+(0, -bant), a[::-1]+(0, .2)]); s.sil(b); s.bolge(ad+'_bant', 'altin', b); s.firca((a+(0, -bant))[::6], 1.0, (.9, .9), n=160); s.firca(a[::6], 1.3, (.9, .9), n=160)
        return P
    def ayak(s, ad, x, y, b=16., yn=1, sinif='kahve'):
        """sivri burunlu ayakkabı; (x,y) topuk altı"""
        P = np.array([(0, 0), (-.5, -4.6), (1.6, -8), (5, -8.4), (7.4, -5.6), (b*.72, -4.0), (b, -.4), (b*.6, 1.2), (b*.25, .6)]); P = P*(yn, 1)+(x, y); P = egri(np.vstack([P, P[:1]]), 60); s.dolu(ad, sinif, P, 1.2); s.firca([(x+yn*4, y-7.4), (x+yn*6.4, y-3.8), (x+yn*b*.55, y-1.4)], [.5, .8, .3], (.3, .1), n=24)
def nokta(s): return [tuple(map(float, q.split(','))) for q in s.split()]
def hazirla(ad):
    q = KESIK[ad]; L0, E0, B0 = K.cizgi(), K.etiket(), K.bolgeler(); figs = q['fig']; cik = q.get('cik', ()); ids = [i+1 for i, b in enumerate(B0) if b.get('figur') in figs and b['ad'] not in cik]; m = np.isin(E0, ids); ys, xs = np.where(m); kx = q.get('kutu', (9999, 9999, -9999, -9999)); p = 12
    x0, y0, x1, y1 = int(min(xs.min()/2, kx[0]))-p, int(min(ys.min()/2, kx[1]))-p, int(max(xs.max()/2, kx[2]))+p, int(max(ys.max()/2, kx[3]))+p; C = Tuv(x0, y0, x1, y1)
    if q.get('ek'): q['ek'](C)                           # örtülen yerler: altta
    a0, b0, a1, b1 = max(0, x0), max(0, y0), min(K.W1, x1), min(K.H1, y1); s2 = (slice((b0-y0)*2, (b1-y0)*2), slice((a0-x0)*2, (a1-x0)*2)); s4 = (slice((b0-y0)*4, (b1-y0)*4), slice((a0-x0)*4, (a1-x0)*4)); mm = np.zeros(C.E.shape, bool); mm[s2] = m[b0*2:b1*2, a0*2:a1*2]; EE = np.zeros(C.E.shape, np.int32); EE[s2] = E0[b0*2:b1*2, a0*2:a1*2]
    n, l, st, _ = cv2.connectedComponentsWithStats(mm.astype(np.uint8)); mm &= ~np.isin(l, [i for i in range(1, n) if st[i, 4] < 90])      # kırıntı bölge
    if q.get('alt'):                                    # kendi resmi üstte ama verilen çokgenlerde ek üstte kalsın
        w = np.zeros(C.E.shape, np.uint8); [cv2.fillPoly(w, [np.round(C.T(P)*2*16).astype(np.int32)], 1, cv2.LINE_8, 4) for P in q['alt']]; mm &= ~((w > 0) & (C.E > 0))
    k = len(C.B); C.B += [dict(b, figur='x') for b in B0]; C.E[mm] = EE[mm]+k; mb = cv2.dilate(mm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))); m4 = cv2.resize(cv2.GaussianBlur(mb.astype(f32), (0, 0), .8), (C.L.shape[1], C.L.shape[0]), interpolation=cv2.INTER_LINEAR); m4 = np.clip((m4-.35)*3, 0, 1); G = np.full(C.L.shape, 255, np.uint8); G[s4] = L0[b0*4:b1*4, a0*4:a1*4]; C.L = np.clip(C.L*(1-m4)+G*m4, 0, 255).astype(np.uint8)
    if q.get('son'): q['son'](C)                        # en üste çizilenler
    return C, q
def bitir(ad, C, q, yaz=True):
    olcek = q.get('olcek', 4); dol = (C.E > 0).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(1-dol, connectivity=4)
    for i in range(1, n):      # küçük delikler kapanır
        if st[i, 4] < q.get('delik', 260) and st[i, 0] > 0 and st[i, 1] > 0: dol[l == i] = 1
    n, l, st, _ = cv2.connectedComponentsWithStats(dol); dol = np.isin(l, [i for i in range(1, n) if st[i, 4] > q.get('ada', 400)]).astype(np.uint8); g = cv2.GaussianBlur(dol.astype(f32), (0, 0), q.get('yum', 1.6)); dol = (g > .5).astype(np.uint8); sd = (cv2.distanceTransform(dol, cv2.DIST_L2, 5)-cv2.distanceTransform(1-dol, cv2.DIST_L2, 5))/2; sd = cv2.GaussianBlur(sd, (0, 0), 1.)
    # etiketi olmayan yere en yakın etiket
    _, lab = cv2.distanceTransformWithLabels((C.E == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); ys, xs = np.where(C.E > 0); harita = np.zeros(lab.max()+1, np.int32); harita[lab[ys, xs]] = C.E[ys, xs]; E = harita[lab]
    s4 = cv2.resize(sd, (C.L.shape[1], C.L.shape[0]), interpolation=cv2.INTER_CUBIC); ko = q.get('kontur', 1.25); ink = np.clip((ko*.62-np.abs(s4+ko*.18))*4+.5, 0, 1); L = np.minimum(C.L, (255*(1-ink)).astype(np.uint8)); L[s4 < -ko*.8] = 255; L = np.where(s4 < -ko*.8, 0, L).astype(np.uint8)
    T = M_.Tuval(ad, L4=L, E=E.astype(np.int32), B=C.B, orj=(C.x0, C.y0), sakla=False); ys, xs = np.where(sd > -1.2); a, b, c, d = xs.min()/2-1, ys.min()/2-1, xs.max()/2+2, ys.max()/2+2; a, b, c, d = int(np.floor(max(0, a))), int(np.floor(max(0, b))), int(min(sd.shape[1]/2, np.ceil(c))), int(min(sd.shape[0]/2, np.ceil(d))); im = T.pencere(C.x0+a, C.y0+b, C.x0+c, C.y0+d, kat=olcek); h, w = im.shape[:2]
    A = cv2.warpAffine(sd, np.array([[olcek/2, 0, -a*olcek+(olcek/2-1)/2], [0, olcek/2, -b*olcek+(olcek/2-1)/2]], f32), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = np.clip((A+ko*.60)*olcek*.85+.5, 0, 1)
    if q.get('kenar_x0') and C.x0+a <= 0: pass
    o = np.dstack([im*255+.5, al*255+.5]).clip(0, 255).astype(np.uint8)
    if yaz: os.makedirs(KLASOR, exist_ok=True); cv2.imwrite(f'{KLASOR}/{ad}.png', o, [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(dict(olcek=olcek, x0=float(C.x0+a), y0=float(C.y0+b), mil=[float(v) for v in q['mil']], kaynak='164v'), open(f'{KLASOR}/{ad}.json', 'w'))
    return o, T
KESIK = {}
def yap(ad): t = time.time(); C, q = hazirla(ad); o, _ = bitir(ad, C, q); print(ad, o.shape, f'{time.time()-t:.1f}s', flush=True)
if __name__ == '__main__':
    import kass_kesikler; KESIK.update(kass_kesikler.KESIK)
    if sys.argv[1] == 'liste': print(*KESIK)
    else: [yap(a) for a in sys.argv[1:]]

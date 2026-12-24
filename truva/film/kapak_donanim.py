"""Mine atın kapağına baskıdaki atın donanımı: iki altın kayış menteşe, serbest kenarda altın sürgü. İzleyici her sahnede aynı kapağı tanısın.
python kapak_donanim.py [deneme.jpg]   -> parca/l_kapak l_kapi l_halka l_at l_at_govde (asılları VERI/tur2/eski_kapak altına bir kez kopyalanır, her çalışma asıldan başlar)"""
import cv2, numpy as np, os, json, shutil, sys, math
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca'); E = '/tmp/claude-0/s/168265060195/scratchpad/truva/tur2/eski_kapak'; os.makedirs(E, exist_ok=True); f32 = np.float32
X0, Y0, X1, Y1, K = 1820, 2880, 2130, 3200, 16; W, H = (X1-X0)*K, (Y1-Y0)*K
KOYU, ALT, ORT, ACK = np.array((34, 30, 38.)), np.array((26, 74, 122.)), np.array((44, 122, 182.)), np.array((120, 200, 240.))
class Kat:
    def __init__(s): s.C = np.zeros((H//2, W//2, 3), f32); s.A = np.zeros((H//2, W//2), f32)
    def maske(s, ciz):
        m = np.zeros((H, W), np.uint8); ciz(m); return cv2.resize(m, (W//2, H//2), interpolation=cv2.INTER_AREA).astype(f32)/255
    def koy(s, m, renk):
        renk = np.asarray(renk, f32); m3 = m[..., None]; s.C = s.C*(1-m3)+renk*m3; s.A = s.A+(1-s.A)*m
def q(P_): return np.round((np.asarray(P_, np.float64)-(X0, Y0))*K).astype(np.int32)
def altin(kat, sekil, o, d):
    """sekil(m, sis): maske çizer (sis: şişme, birim). o: başlangıç, d: uzunluk yönü; ışık sol üstten"""
    kat.koy(kat.maske(lambda m: sekil(m, 2.1)), KOYU); m = kat.maske(lambda m: sekil(m, 0.)); yy, xx = np.mgrid[0:H//2, 0:W//2].astype(f32); b = cv2.GaussianBlur(m, (0, 0), 14); r = np.random.default_rng(4); doku = cv2.GaussianBlur(r.normal(size=m.shape).astype(f32), (0, 0), 5); doku /= doku.std()
    kabar = cv2.GaussianBlur(m, (0, 0), 20); gx = cv2.Sobel(kabar, cv2.CV_32F, 1, 0, ksize=5); gy = cv2.Sobel(kabar, cv2.CV_32F, 0, 1, ksize=5); n = np.sqrt(gx*gx+gy*gy)+1e-6; is_ = np.clip((gx*.6+gy*.8)/np.percentile(n[m > .5], 92), -1, 1); u = np.clip(.52+.42*is_+.05*doku, 0, 1)[..., None]
    renk = np.where(u < .5, ALT+(ORT-ALT)*(u*2), ORT+(ACK-ORT)*(u*2-1)); kat.koy(m, renk)
def cizgi(kat, a, b, k, renk, g=1.): kat.koy(kat.maske(lambda m: cv2.line(m, tuple(map(int, q(a))), tuple(map(int, q(b))), 255, max(1, int(k*K)), cv2.LINE_AA))*g, renk)
def daire(kat, o, r, renk, g=1., ici=0.):
    def c(m):
        cv2.circle(m, tuple(map(int, q(o))), int(r*K), 255, -1, cv2.LINE_AA)
        if ici: cv2.circle(m, tuple(map(int, q(o))), int(ici*K), 0, -1, cv2.LINE_AA)
    kat.koy(kat.maske(c)*g, renk)
def cerceve_(o, d): o, d = np.array(o, float), np.array(d, float); d /= np.hypot(*d); n = np.array((-d[1], d[0])); return lambda u, v: o+d*u+n*v
MEN = [((1931, 2952), (-.13, 1.)), ((2082, 2914), (-.03, 1.))]; SUR = ((1972, 3127), (.30, .95))
def mentese(kat, o, d, yalniz_bas=False):
    T = cerceve_(o, d)
    if not yalniz_bas:
        def kay(m, s): L = [T(4, -6.6-s), T(54, -5.2-s), T(58, -5.6-s), T(62, -6.6-s), T(66, -5.2-s*.9), T(70, -2.4-s*.7), T(73+s, 0), T(70, 2.4+s*.7), T(66, 5.2+s*.9), T(62, 6.6+s), T(58, 5.6+s), T(54, 5.2+s), T(4, 6.6+s)]; cv2.fillPoly(m, [q(L)], 255, cv2.LINE_AA)
        altin(kat, kay, o, d)
        for u in (26, 45): daire(kat, T(u, 0), 3.4, KOYU); daire(kat, T(u, 0), 2.3, ORT*.9); daire(kat, T(u-.7, .7), 1., ACK*1.03)
        for u in np.arange(17, 57, 3.1): cizgi(kat, T(u, -4.7), T(u+1.2, -1.9), .42, KOYU, .55)
    altin(kat, lambda m, s: cv2.circle(m, tuple(map(int, q(T(0, 0)))), int((11.5+s)*K), 255, -1, cv2.LINE_AA), o, d); daire(kat, T(0, 0), 6.4, KOYU, 1., 4.7); daire(kat, T(0, 0), 2.6, KOYU); daire(kat, T(-2.6, 3.8), 1.5, ACK*1.04, .9)
def surgu(kat, ust=True, alt=True):
    o, d = SUR; T = cerceve_(o, d); dik = lambda a, b, w: (lambda m, s: cv2.fillPoly(m, [q([T(a-s, -w-s), T(b+s, -w-s), T(b+s, w+s), T(a-s, w+s)])], 255, cv2.LINE_AA))
    altin(kat, dik(-52, 17 if alt else -2, 4.6), o, d)
    for a, b in ((-46, -37), (-13, -4))+(((6, 13),) if alt else ()): altin(kat, dik(a, b, 12.5), o, d); [daire(kat, T((a+b)/2, v), 1.5, KOYU) for v in (-9.4, 9.4)]
    altin(kat, lambda m, s: cv2.circle(m, tuple(map(int, q(T(-25, 0)))), int((8.2+s)*K), 255, -1, cv2.LINE_AA), o, d); daire(kat, T(-27.4, 3), 1.7, ACK*1.04); cizgi(kat, T(-20.6, -4), T(-20, 4), .6, KOYU, .7)
def bas_(ad, kat, sil=None):
    for u in ('.png', '.json'):
        if not os.path.exists(f'{E}/{ad}{u}'): shutil.copy(f'{P}/{ad}{u}', f'{E}/{ad}{u}')
    im = cv2.imread(f'{E}/{ad}.png', -1).astype(f32); j = json.load(open(f'{E}/{ad}.json')); k = j['olcek']; h, w = im.shape[:2]
    M = np.float32([[k/(K/2), 0, (X0-j['x0'])*k], [0, k/(K/2), (Y0-j['y0'])*k]]); s = (K/2)/k; C, A = kat.C*kat.A[..., None], kat.A
    if s > 1.5: g = s/2.4; C, A = cv2.GaussianBlur(C, (0, 0), g), cv2.GaussianBlur(A, (0, 0), g)
    C = cv2.warpAffine(C, M, (w, h), flags=cv2.INTER_LINEAR); A = cv2.warpAffine(A, M, (w, h), flags=cv2.INTER_LINEAR)
    if sil is not None: im[..., 3] *= 1-cv2.warpAffine(sil, M, (w, h), flags=cv2.INTER_LINEAR)
    a0 = im[..., 3]/255; a = A+a0*(1-A); R = (C+im[..., :3]*(a0*(1-A))[..., None])/np.maximum(a, 1e-4)[..., None]; cv2.imwrite(f'{P}/{ad}.png', np.dstack([np.clip(R, 0, 255), a*255]).round().astype(np.uint8)); print(ad, im.shape)
if __name__ == '__main__':
    tam = Kat(); [mentese(tam, *m) for m in MEN]; surgu(tam); kapi = Kat(); [mentese(kapi, *m) for m in MEN]; surgu(kapi, alt=False); bas = Kat(); [mentese(bas, *m, yalniz_bas=True) for m in MEN]; yuva = Kat(); dik = cerceve_(*SUR)
    altin(yuva, lambda m, s: cv2.fillPoly(m, [q([dik(6-s, -12.5-s), dik(13+s, -12.5-s), dik(13+s, 12.5+s), dik(6-s, 12.5+s)])], 255, cv2.LINE_AA), *SUR)
    hal = cv2.imread(f'{E}/l_halka.png', -1) if os.path.exists(f'{E}/l_halka.png') else cv2.imread(f'{P}/l_halka.png', -1)
    for ad in ('l_kapak', 'l_at', 'l_at_govde'): bas_(ad, tam)
    bas_('l_kapi', kapi); bas_('l_halka', bas)

"""Taş ocağı: Floransa taş kakmasında kullanılan taşların dokuları. Hepsi kodla üretilir, hiçbir fotoğraf yok.
Her doku 1400x1400 RGB; mermer gibi damarlı, kendi içinde açık ve koyu yerleri olan bir levha. Parça bu levhadan kesilir."""
import numpy as np, cv2, os, sys
f32 = np.float32; N = 1400; YER = os.environ.get('TAS_YERI', '/tmp/claude-0/s/591165240433/scratchpad/med/tas'); os.makedirs(YER, exist_ok=True)
yy, xx = np.mgrid[0:N, 0:N].astype(f32)/N
def gur(r, oran, okt=6, sert=.5, en=1., n=N):
    """bulut gürültüsü 0..1; oran: en iri bulutun sayısı, en>1 yatay uzar"""
    s = np.zeros((n, n), f32); a = 1.
    for i in range(okt):
        k = oran*2**i; h, w = int(k*en)+3, int(k/en if en > 1 else k)+3
        if max(h, w) > n: break
        s += a*cv2.resize(r.random((h, w)).astype(f32), (n, n), interpolation=cv2.INTER_CUBIC); a *= sert
    s -= s.min(); return s/s.max()
def esit(a, lo=1, hi=99): p, q = np.percentile(a, (lo, hi)); return np.clip((a-p)/(q-p), 0, 1)
def buk(a, r, guc=.08, oran=3, okt=4):
    """alan bükmesi: damar kıvrılır"""
    dx, dy = gur(r, oran, okt)-.5, gur(r, oran, okt)-.5; return cv2.remap(a, (xx+dx*guc*2)*N, (yy+dy*guc*2)*N, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def ramp(a, *d):
    """0..1 -> renk; d: (yer, '#rrggbb')"""
    y = [k for k, _ in d]; c = np.array([[int(h[i:i+2], 16) for i in (1, 3, 5)] for _, h in d], f32); return np.stack([np.interp(a, y, c[:, i]) for i in range(3)], -1).astype(f32)
def damar(r, oran=3, ince=.012, guc=.12, okt=5):
    """ince çatlak çizgisi: gürültünün orta değerinden geçen yer"""
    g = buk(gur(r, oran, okt), r, guc); return np.exp(-((g-.5)/ince)**2)
def kat(im, m, renk, a=1.): return im*(1-(m*a)[..., None])+np.array([int(renk[i:i+2], 16) for i in (1, 3, 5)], f32)*(m*a)[..., None]
def benek(r, n, rmin, rmax):
    m = np.zeros((N, N), f32)
    for x, y, q in zip(r.random(n)*N, r.random(n)*N, r.random(n)**2.2): cv2.ellipse(m, (int(x*8), int(y*8)), (int((rmin+(rmax-rmin)*q)*8), int((rmin+(rmax-rmin)*q)*8*.7)), float(q*900 % 180), 0, 360, 1., -1, cv2.LINE_AA, 3)
    return m
def bant(r, kere, oran=2, guc=.2, okt=4):
    """akik gibi iç içe bantlar"""
    g = buk(gur(r, oran, okt, .4), r, guc, 2); return .5+.5*np.sin(g*kere*6.283+gur(r, 6, 4)*1.2), g
def kara(r): g = gur(r, 3, 7); im = ramp(g, (0, '#0b0a0d'), (.6, '#131217'), (1, '#1d1b21')); return kat(im, damar(r, 3, .0022, .2, 6), '#8d8798', .07)
def lapis(r): g = esit(buk(gur(r, 4, 7, .58), r, .06)); im = ramp(g, (0, '#0b1a5c'), (.45, '#17349a'), (.8, '#2a55c2'), (1, '#6f97df')); im = kat(im, esit(gur(r, 7, 6, .6), 84, 99.7)*esit(gur(r, 3, 3), 40, 90), '#c9d8f2', .55); return kat(im, benek(r, 900, .4, 2.6)*(gur(r, 5, 4) > .52), '#e6c36a', .9)
def malakit(r): b, g = bant(r, 11, 2, .26); im = ramp(b*.72+.28*g, (0, '#06392c'), (.45, '#0f6a4c'), (.75, '#2c9a6d'), (1, '#86d0a4')); return im*(.86+.28*gur(r, 40, 3)[..., None])
def yesil(r): g = esit(buk(gur(r, 4, 7, .56), r, .1)); im = ramp(g, (0, '#142b1c'), (.5, '#2c5233'), (.85, '#5d8049'), (1, '#a3ad69')); return kat(im, damar(r, 3, .007), '#0b1a12', .6)
def kizil(r): g = esit(buk(gur(r, 3, 7, .56), r, .12)); im = ramp(g, (0, '#4d0d10'), (.4, '#8b1d1c'), (.75, '#b93a28'), (1, '#dd7a4c')); im = kat(im, damar(r, 3, .003, .05, 3), '#2c070b', .42); return kat(im, damar(r, 5, .002), '#f0b98a', .22)
def mercan(r): g = esit(gur(r, 3, 6, .5)); return ramp(g, (0, '#b8341f'), (.5, '#dc5333'), (1, '#f28a5c'))
def siena(r): g = esit(buk(gur(r, 3, 7, .55), r, .1)); im = ramp(g, (0, '#a8691c'), (.4, '#cf9335'), (.8, '#e8bd62'), (1, '#f6dd9b')); return kat(im, damar(r, 4, .0025, .1), '#7d4318', .28)
def bal(r): b, g = bant(r, 9, 2, .22); im = ramp(b*.5+.5*g, (0, '#5c220a'), (.35, '#a04a12'), (.65, '#d98427'), (1, '#f8cf7c')); return im
def kalsedon(r): b, g = bant(r, 7, 2, .18); return ramp(b*.35+.65*g, (0, '#8c97ab'), (.4, '#b9c3cf'), (.75, '#dfe3e4'), (1, '#f7f5ee'))
def fildis(r): g = esit(gur(r, 2, 7, .5)); im = ramp(g, (0, '#cdbb9b'), (.5, '#e6d9bd'), (1, '#f8f1df')); return kat(im, damar(r, 3, .005, .1), '#a58a63', .35)
def ten(r): g = esit(buk(gur(r, 2, 6, .42), r, .08)); im = ramp(g, (0, '#c98d6c'), (.5, '#dfa988'), (1, '#f0c9ab')); return kat(im, damar(r, 2, .004, .08), '#b8705a', .16)
def ten2(r): g = esit(buk(gur(r, 2, 6, .42), r, .08)); im = ramp(g, (0, '#9a6040'), (.5, '#b97c57'), (1, '#d39c76')); return kat(im, damar(r, 2, .004, .08), '#7c4028', .18)
def agac(r): h = buk(np.sin((yy*34+gur(r, 3, 4)*7)*6.283*.5)*.5+.5, r, .05); l = cv2.resize(r.random((N//3, 26)).astype(f32), (N, N), interpolation=cv2.INTER_LINEAR); g = esit(h*.6+.4*l+.5*gur(r, 3, 4)); return ramp(g, (0, '#21110c'), (.45, '#4d2a18'), (.8, '#83502c'), (1, '#b9824e'))
def boz(r): h = buk(np.sin((yy*30+gur(r, 3, 4)*6)*3.14)*.5+.5, r, .05); l = cv2.resize(r.random((N//3, 26)).astype(f32), (N, N), interpolation=cv2.INTER_LINEAR); g = esit(h*.6+.4*l+.5*gur(r, 3, 4)); return ramp(g, (0, '#6b6a6c'), (.45, '#9d9b98'), (.8, '#cac7bf'), (1, '#ece8dd'))
def porfir(r): g = esit(gur(r, 5, 6)); im = ramp(g, (0, '#2d1027'), (.5, '#4e1e42'), (1, '#74365c')); return kat(im, benek(r, 5200, .8, 4.2), '#d9b2b8', .75)
def paesina(r):
    """Arno'nun manzara taşı: kendi kendine kaya, ufuk, yıkık şehir çizer"""
    g = esit(buk(gur(r, 3, 6, .5, 2.2), r, .05)*.7+.3*(1-yy)); im = ramp(g, (0, '#5b4a3b'), (.3, '#8b7357'), (.62, '#b9a07b'), (1, '#e2d2ae'))
    for _ in range(90): x, y = r.random(2)*N; L = 60+r.random()*380; a = r.normal(1.25, .35)*r.choice([-1, 1]); q = np.array([[x, y], [x+np.cos(a)*L, y+np.sin(a)*L]]); cv2.line(im, *[tuple(int(v*8) for v in p) for p in q], (62, 45, 32), 1+int(r.random()*2), cv2.LINE_AA, 3)
    return im*(.9+.2*gur(r, 30, 3)[..., None])
def gok(r): g = esit(buk(gur(r, 2, 6, .5, 3.), r, .1)); return ramp(g, (0, '#23425f'), (.45, '#4b7590'), (.8, '#8db0b6'), (1, '#d6dfd3'))
def gece(r): g = esit(buk(gur(r, 2, 6, .5, 2.4), r, .12)); im = ramp(g, (0, '#0a1230'), (.55, '#17285a'), (1, '#33508c')); return kat(im, benek(r, 260, .5, 2.2), '#e9dcae', .85)
def deniz(r): h = buk(np.sin((yy*20+gur(r, 3, 5)*4.5)*3.14)*.5+.5, r, .09); g = esit(h*.5+.7*gur(r, 3, 5, .5, 3.)); return ramp(g, (0, '#04222b'), (.45, '#0c4a55'), (.8, '#2b8283'), (1, '#97cdbd'))
def altin(r): g = esit(gur(r, 3, 6)); return ramp(g, (0, '#b07a22'), (.5, '#dba83c'), (1, '#ffe59a'))
def gri(r): g = esit(buk(gur(r, 3, 7, .55), r, .1)); im = ramp(g, (0, '#33343b'), (.5, '#5a5c64'), (1, '#8f9096')); return kat(im, damar(r, 3, .005), '#c9c9cc', .35)
def tugla(r): g = esit(buk(gur(r, 4, 6), r, .06)); return ramp(g, (0, '#7c2f1a'), (.5, '#a94b27'), (1, '#cd7443'))
def turkuaz(r): g = esit(buk(gur(r, 4, 7, .55), r, .1)); im = ramp(g, (0, '#0a5f6e'), (.45, '#1693a0'), (.8, '#41bdbd'), (1, '#a3e3d6')); return kat(im, damar(r, 4, .006), '#0a3b44', .55)
def karanlik(r): g = esit(gur(r, 3, 6)); return ramp(g, (0, '#15131b'), (.6, '#23202c'), (1, '#39354a'))
HEPSI = 'turkuaz karanlik kara lapis malakit yesil kizil mercan siena bal kalsedon fildis ten ten2 agac boz porfir paesina gok gece deniz altin gri tugla'.split()
def yap(ad): im = np.clip(globals()[ad](np.random.default_rng(1000+HEPSI.index(ad))), 0, 255).astype(np.uint8); cv2.imwrite(f'{YER}/{ad}.png', im[..., ::-1]); return ad
def al(ad):
    p = f'{YER}/{ad}.png'
    if not os.path.exists(p): yap(ad)
    return cv2.imread(p)[..., ::-1]
if __name__ == '__main__':
    from multiprocessing import Pool
    ist = sys.argv[1:] or HEPSI
    with Pool(4) as p: print(*p.imap_unordered(yap, ist))
    L = [cv2.resize(cv2.imread(f'{YER}/{a}.png')[200:900, 200:1100], (300, 234), interpolation=cv2.INTER_AREA) for a in HEPSI]
    for a, i in zip(HEPSI, L): cv2.putText(i, a, (8, 226), 0, .6, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(i, a, (8, 226), 0, .6, (255, 255, 255), 1, cv2.LINE_AA)
    while len(L) % 6: L.append(np.zeros_like(L[0]))
    cv2.imwrite(YER+'/_ocak.png', np.vstack([np.hstack(L[i:i+6]) for i in range(0, len(L), 6)]))

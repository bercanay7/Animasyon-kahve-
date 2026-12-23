"""Kesilmiş eserleri filmin kullandığı son hâle getirir: python film_varlik.py KES_KLASORU MALZEME_KLASORU  →  varlik/film/"""
import cv2, numpy as np, sys, json, os
K, M = sys.argv[1:3]; C = 'varlik/film/'; o = lambda p: cv2.imread(p, cv2.IMREAD_UNCHANGED); J = {}
def yaz(ad, a, q=90): cv2.imwrite(C+ad+'.webp', a.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, q]); print(ad, a.shape[1], a.shape[0], os.path.getsize(C+ad+'.webp')//1024)
def al(a): return a if a.shape[2] == 4 else np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
def kucult(a, w): s = w/a.shape[1]; return cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
for ad, p, w in (('avci', 'o2/avci', 0), ('orpheus', 'o2/orpheus', 0), ('eurydike', 'o1/eurydike', 0), ('izanaki', 'o1/izanaki', 0), ('izanami', 'o1/izanami', 0), ('gorgo', 'o2/gorgo', 1400), ('medusa_i', 'o2/medusa_i', 1400), ('kadeh', 'o2/kadeh', 0), ('kase', 'o2/kase', 1000), ('abla1', 'o1/abla1', 0), ('abla2', 'o1/abla2', 0), ('el_ort', 'o3/el_ort', 0), ('el_uzan', 'o3/el_uzan', 0), ('ejder', 'o4/ejder', 0), ('yarasa1', 'o4/yarasa1', 0), ('yarasa2', 'o4/yarasa2', 0), ('baykus', 'o4/baykus', 0), ('kitap_sol', 'o3/kitap_sol', 0), ('kitap_sag', 'o3/kitap_sag', 0), ('kul_sol', 'o3/kul_sol', 0), ('kul_sag', 'o3/kul_sag', 0), ('ev', 'o3/ev', 2000), ('koy', 'o3/koy', 2800), ('perseus', 'o5/perseus', 0), ('tabak', 'o5/tabak', 0), ('tas', 'o5/tas', 0), ('surahi', 'o5/surahi', 0), ('tempesta', 'o5/tempesta', 0)):
    a = al(o(f'{K}/{p}.webp')); a = kucult(a, w) if w else a; yaz(ad, a)
# kukla: gövde (başsız) ve baş ayrı; ağız ve göz yamaları başın üstüne
k = o('varlik/acilis/kiz_b.webp').astype(np.float32); m = np.load(f'{K}/kiz/_bas.npy'); H, W = m.shape; Y, X = np.mgrid[0:H, 0:W]
ms = cv2.GaussianBlur(m, (0, 0), 3); b = k.copy(); b[..., 3] *= ms; yaz('kiz_bas', b); g = k.copy(); boy = np.clip((Y-560)/40, 0, 1)*np.exp(-((X-560)/330.)**4); g[..., 3] *= np.maximum(1-cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 2), boy); yaz('kiz_gov', g)
for n in [f'agiz_{i}' for i in range(7)]+['agiz_g', 'agiz_g2']+[f'goz_{i}' for i in ('kamera', 'yukari', 'asagi', 'sag', 'yarim', 'kapali')]: yaz(n, o(f'{K}/kiz/{n}.webp'), 93)
# başlıksız yüz: pelerinin içine
mm = np.zeros((H, W), np.float32); cv2.fillPoly(mm, [np.array([[222, 262], [330, 225], [480, 190], [640, 200], [760, 260], [850, 420], [840, 640], [700, 780], [560, 760], [470, 700], [395, 662], [330, 622], [250, 600], [222, 560]], np.int32)], 1.); b = k.copy(); b[..., 3] *= cv2.GaussianBlur(mm, (0, 0), 3); yaz('kiz_yuz', b)
# pelerin: gravürün diline çekilir (iki kırmızı + kumaş kıvrımını izleyen mürekkep çizgisi)
p = o(f'{K}/o3/pelerin.webp').astype(np.float32); L = cv2.GaussianBlur(cv2.cvtColor(p[..., :3].astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 3)/255.; h, w = L.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); kir = np.clip((p[..., 2]-p[..., 1]-40)/60, 0, 1); kir = cv2.GaussianBlur(kir, (0, 0), 3)
q = xx-(xx-w*.36)*(yy/h)*.55; dal = (np.sin(q*2*np.pi/11+cv2.GaussianBlur(np.random.RandomState(2).rand(h, w).astype(np.float32), (0, 0), 14)*60)+1)/2; esik = np.clip((.36-L)*3.4, 0, .92); ciz = np.clip((esik-dal)*6+.5, 0, 1)*kir
r = p[..., :3]*.92; ton = np.clip((L-.12)/.25, 0, 1)[..., None]; r = r*(1-kir[..., None])+(np.array([26, 20, 150.])*(1-ton)+np.array([34, 30, 206.])*ton)*kir[..., None]; r = r*(1-ciz[..., None]*.8)+np.array([14, 8, 44.])*ciz[..., None]*.8
gri = 1-kir; cz2 = np.clip((np.clip((.62-L)*1.7, 0, .95)-dal)*6+.5, 0, 1)*gri; kg = np.array([206, 224, 234.]); r = r*(kir[..., None])+gri[..., None]*(p[..., :3]*.35+kg*.65*np.clip(L*1.7, .35, 1)[..., None]); r = r*(1-cz2[..., None]*.75)+np.array([22, 18, 22.])*cz2[..., None]*.75
yaz('pelerin', np.dstack([r, p[..., 3]]))
# erik dalı
a = cv2.imread(f'{M}/m_54977.jpg').astype(np.float32)[60:1330, 60:1560]; a[:360, 1040:1350] = np.median(a[:200, 1000:1060].reshape(-1, 3), 0); z = np.percentile(a.reshape(-1, 3), 80, axis=0); d = np.linalg.norm(a-z, axis=2); m = np.clip((cv2.GaussianBlur(d, (0, 0), 1.2)-46)/30, 0, 1); s = (m > .35).astype(np.uint8); nc, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(s, np.ones((13, 13)))); ks = np.zeros(nc); ks[1:] = st[1:, 4] > 9000; s = (s*ks[lb]).astype(np.uint8)
s = cv2.dilate(cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((5, 5))), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))); a = z*.97+(a-z)*1.75; yy, xx = np.mgrid[0:s.shape[0], 0:s.shape[1]]; ky = np.clip((xx-(150+90*np.sin(yy/47.)+60*np.sin(yy/19.)))/6, 0, 1); lim = np.exp(-((yy-(556+xx*.10))/64.)**6); yaz('erik', np.dstack([a, cv2.GaussianBlur(s*255., (0, 0), 1.3)*np.maximum(ky, lim)]))
# ayakkabılar (Bosse, 1626–28)
bo = cv2.imread(f'{M}/m_387885.jpg')
for ad, P in (('ayak_a', [[765, 2590], [860, 2585], [905, 2640], [915, 2740], [870, 2800], [770, 2880], [690, 2860], [680, 2820], [745, 2760], [740, 2660]]), ('ayak_b', [[1335, 2860], [1510, 2850], [1510, 2960], [1520, 3030], [1480, 3040], [1455, 2990], [1420, 3020], [1330, 3080], [1230, 3100], [1215, 3060], [1300, 3000]])):
    P = np.array(P); x0, y0 = P.min(0)-6; x1, y1 = P.max(0)+6; mz = np.zeros(bo.shape[:2], np.uint8); cv2.fillPoly(mz, [P], 255); yaz(ad, np.dstack([bo, cv2.GaussianBlur(mz, (0, 0), 1.2)])[y0:y1, x0:x1])
# 1819 yaprağı (s. 123) ve Dürer'in Erasmus'u
b = cv2.imread(f'{M}/d19_0187.jpg'); yaz('y1819', al(kucult(b, 1300))); b = cv2.imread(f'{M}/m_336231.jpg'); yaz('erasmus', al(kucult(b[40:3560, 60:2820], 1500))); 
b = cv2.imread(f'{M}/m_671008.jpg'); yaz('japon', al(kucult(b[470:2560, 420:3540], 2200))); b = cv2.imread(f'{M}/m_342621.jpg'); yaz('raimondi', al(kucult(b[100:3400, 90:2600], 1700)))
for ad in ('kutu', 'kup', 'medusa'): yaz(ad, al(o(f'kapak/kaynak/{ad}.webp')))
# küpün dibindeki müze gölgesi silinir
a = o('kapak/kaynak/kup.webp'); h, w = a.shape[:2]; hs = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV); m = np.zeros((h, w), bool); m[1110:] = True; g = cv2.morphologyEx(((hs[..., 1] < 45)&m).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))); g = (cv2.dilate(g, np.ones((9, 9))) > 0)&m; a[g, 3] = 0
_, lb, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 120).astype(np.uint8)); a[lb != 1+np.argmax(st[1:, 4]), 3] = 0; yaz('kup', a)
# Eurydike: gravürün otu ve toprağı ayıklanır
a = o('varlik/film/eurydike.webp'); m = np.full(a.shape[:2], 255, np.uint8); cv2.fillPoly(m, [np.array([[0, 1270], [250, 1270], [330, 1400], [400, 1560], [470, 1800], [455, 1960], [430, 2010], [380, 2060], [380, 2164], [0, 2164]])], 0); cv2.fillPoly(m, [np.array([[300, 2164], [420, 2118], [560, 2112], [640, 2090], [760, 2110], [880, 2150], [966, 2100], [966, 2164]])], 0)
a[..., 3] = np.minimum(a[..., 3], cv2.GaussianBlur(m, (0, 0), 1.2)); yaz('eurydike', a)

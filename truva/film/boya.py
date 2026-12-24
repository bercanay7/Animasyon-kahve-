"""1502 ahşap baskısını, levhanın ustasının yaptığı gibi mineye boyar.
Bölgeler: truva/boya/AD.json = [{"ad":"at","sinif":"beyaz","cokgen":[[x,y],...],"figur":"at"}, ...]  (x,y: 1x ahşap baskı pikseli; sonraki öncekinin üstüne biner)
Çokgen kabaca çizilir: sınır en yakın siyah çizgiye kendisi oturur (havza ayrımı). "kati":true ise çokgen aynen kalır.
  python boya.py onizle AD [x0 y0 x1 y1]     -> scratch/truva/on_AD.jpg (çizgi + ızgara; çokgen varsa renkli örtü)
  python boya.py hizli AD                     -> scratch/truva/hz_AD.jpg (2x, yalnız bakmak için, ~8 sn)
  python boya.py boya AD                      -> scratch/truva/tahta/AD_mine.png (4x), AD_etiket.npy (2x), düzey piramidi (~40 sn)
  python boya.py temizhizli AD / temiz AD     -> figürleri silinmiş zemin (boya/AD_temiz.json'dan), piramit adı AD_z
  python boya.py parca AD FIGUR [mil_x mil_y] -> truva/parca/FIGUR.png + json (kenarı çizgiye oturmuş kesik)
Sınıflar: beyaz ten lacivert kahve bordo turkuaz yesil tugla cati gok bulut deniz ates altin sac serit tas kara"""
import sys, json, os, numpy as np, cv2
from motor import VERI, KLASOR
f32 = np.float32; KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); TAHTA = f'{VERI}/tahta'
def cizgi4(ad): return cv2.imread(f'{TAHTA}/{ad}_4x.png', 0)
def bolge(ad): p = f'{KOK}/boya/{ad}.json'; return json.load(open(p)) if os.path.exists(p) else []
def etiketle(ad, B, L4):
    """2x etiket haritası: 0 boş, i+1 bölge"""
    from skimage.segmentation import watershed
    h, w = L4.shape[0]//2, L4.shape[1]//2; L = cv2.resize(L4, (w, h), interpolation=cv2.INTER_AREA).astype(f32)/255; ham = np.zeros((h, w), np.int32)
    for i, b in enumerate(B): cv2.fillPoly(ham, [np.round(np.array(b['cokgen'], f32)*2).astype(np.int32)], i+1)
    isaret = np.zeros_like(ham); kati = np.zeros((h, w), bool)
    for i, b in enumerate(B):
        m = (ham == i+1).astype(np.uint8); a = m.sum()
        if not a: continue
        if b.get('kati'): isaret[m > 0] = i+1; kati |= m > 0; continue
        r = int(np.clip(b.get('oyna', 5)*2, 1, max(1, .22*np.sqrt(a)))); e = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2), borderValue=1); isaret[(e if e.any() else m) > 0] = i+1
    bos = cv2.erode((ham == 0).astype(np.uint8), np.ones((13, 13), np.uint8), borderValue=1); isaret[(bos > 0) & (isaret == 0)] = len(B)+1; E = watershed(cv2.GaussianBlur(1-L, (0, 0), .8), isaret); E[E == len(B)+1] = 0; return E.astype(np.int32)
def lerp(a, b, u): return a+(b-a)*u
def gurultu(h, w, olcek, tohum):
    r = np.random.default_rng(tohum); g = cv2.resize(cv2.GaussianBlur(r.normal(size=(int(h/olcek)+4, int(w/olcek)+4)).astype(f32), (0, 0), 1.), (w, h), interpolation=cv2.INTER_CUBIC); return g/g.std()
R = lambda *q: np.array(q, f32)
ALT = R(.36, .70, .90); SIYAH = R(.075, .055, .065)
KUMAS = dict(lacivert=(R(.20, .035, .02), R(.62, .16, .07)), kahve=(R(.02, .06, .20), R(.05, .27, .62)), bordo=(R(.07, .03, .10), R(.17, .11, .32)), turkuaz=(R(.26, .13, .02), R(.80, .58, .12)), koyu=(R(.05, .04, .04), R(.16, .13, .15)), zeytin=(R(.02, .07, .08), R(.10, .27, .30)))
def renklendir(L4, E2, B, zemin='yesil', tohum=1, kat=4):
    """L4: 4x gri çizgi; E2: 2x etiket. Çıktı: 4x BGR uint8"""
    h, w = L4.shape; d = 1-L4.astype(f32)/255; k = lambda q: cv2.resize(q, (w, h), interpolation=cv2.INTER_LINEAR); y2 = cv2.GaussianBlur(cv2.resize(d, (w//kat, h//kat), interpolation=cv2.INTER_AREA), (0, 0), 3.4); yog = np.clip(k(y2)*1.55, 0, 1)      # taramanın yoğunluğu = gölge
    acik = cv2.GaussianBlur(1-d, (0, 0), 1.); bos = np.clip((yog-.20)/.26, 0, 1); bos = bos*bos*(3-2*bos)*np.clip((1.02-yog)/.34, .12, 1)*np.clip((acik-.25)*1.6, 0, 1)      # taramanın arasındaki boşluk = altın
    n1, n2 = gurultu(h, w, 22.5*kat, tohum), gurultu(h, w, 3.5*kat, tohum+1); cam = (1+.07*np.clip(n1, -2, 2)+.035*np.clip(n2, -2, 2))[..., None]; ser = np.clip(.62+.5*n1, .15, 1)
    O = np.zeros((h, w, 3), f32); S = {}
    for i, b in enumerate(B): S.setdefault(b['sinif'], []).append(i+1)
    S.setdefault(zemin, []).append(0); gy = np.linspace(0, 1, h, dtype=f32)[:, None]*np.ones((1, w), f32)
    for s, I in S.items():
        m2 = np.isin(E2, I)
        if not m2.any(): continue
        m = cv2.resize(m2.astype(f32), (w, h), interpolation=cv2.INTER_LINEAR); m = np.clip((cv2.GaussianBlur(m, (0, 0), 1.2)-.5)*3+.5, 0, 1); ys, xs = np.where(m > 0); sl = (slice(ys.min(), ys.max()+1), slice(xs.min(), xs.max()+1)); D, Y, BO, C, N, SR, M = d[sl][..., None], yog[sl][..., None], bos[sl][..., None], cam[sl], n1[sl][..., None], ser[sl][..., None], m[sl][..., None]; KD = np.clip(D*1.25, 0, 1)
        if s in ('beyaz', 'ten'):
            ic = cv2.distanceTransform((m[sl] > .5).astype(np.uint8), cv2.DIST_L2, 5)[..., None]; kn = np.exp(-ic/((6.5 if s == 'beyaz' else 3.2)*kat)); T = lerp(R(.965, .955, .955), R(.62, .56, .57), np.clip(Y*.95+kn*.34, 0, 1)); T = T*(1+.02*N)
            if s == 'ten': T = T*lerp(R(1, 1, 1), R(.90, .91, 1.0), np.clip(.5+.4*n2[sl][..., None], 0, 1)*.6)
            X = lerp(T, SIYAH*1.3, KD)
        elif s in KUMAS: a, c = KUMAS[s]; T = lerp(c, a, np.clip(Y*1.5+.06, 0, 1))*C; T = lerp(T, ALT*C, BO*np.clip(SR*1.2, 0, 1)*.80); X = lerp(T, SIYAH, KD)
        elif s in ('yesil', 'tugla', 'cati', 'tas'):
            a, c = dict(yesil=(R(.045, .075, .05), R(.10, .19, .12)), tugla=(R(.09, .045, .085), R(.17, .10, .22)), cati=(R(.05, .05, .13), R(.09, .15, .36)), tas=(R(.03, .06, .10), R(.10, .24, .38)))[s]; T = lerp(a, c, np.clip(.5+.35*N-Y*.45, 0, 1))*C; g = np.clip(D*1.35-.10, 0, 1)*np.clip(SR*1.25, 0, 1); X = lerp(T, ALT*C*(.96 if s != 'yesil' else .82), g*(.94 if s != 'yesil' else .78)); X = X
        elif s in ('gok', 'bulut'):
            u = np.clip((gy[sl]-ys.min()/h)/max(1e-3, (ys.max()-ys.min())/h), 0, 1)[..., None]; cz = gurultu(h, w, 1.75*kat, 5)[sl][..., None]; T = lerp(R(.52, .10, .045), R(.78, .46, .10), np.clip(u*1.1-.05+.10*N, 0, 1)**1.3)*C*(1+.05*cz); X = lerp(T, ALT if s == 'bulut' else R(.86, .72, .60), np.clip(D*1.2, 0, 1)*(.9 if s == 'bulut' else .42)*SR**.5)
            by = np.clip(gurultu(h, w, 15*kat, 9)[sl]*.6+np.repeat(gurultu(h, 8, 1.25*kat, 11)[:, :1], w, 1)[sl]*.75-1.15, 0, 1)[..., None]*np.clip(1.15-u, 0, 1); X = lerp(X, R(.90, .80, .72), by*.55)
            if s == 'gok':
                rr = np.random.default_rng(tohum+7); F = np.zeros(X.shape[:2], f32)
                for _ in range(int(X.shape[0]*X.shape[1]/(5600*kat*kat))):
                    a, c = rr.integers(0, X.shape[1]), rr.integers(0, max(1, int(X.shape[0]*.9))); q = rr.uniform(.6, 1.5)*kat/4
                    for j in range(3): cv2.ellipse(F, (int(a+(j-1)*15*q), int(c-(j == 1)*7*q)), (int(12*q), int(7*q)), 0, 0, 360, float(rr.uniform(.55, 1)), -1, cv2.LINE_AA)
                    cv2.line(F, (int(a-60*q), int(c+9*q)), (int(a+55*q), int(c+9*q)), .5, 2, cv2.LINE_AA)
                X = lerp(X, ALT, F[..., None]*.92*(1-KD))
            if s == 'bulut': X = lerp(X, R(.95, .93, .92), np.clip(1-Y*1.7, 0, 1)*(1-KD)*.80)
        elif s == 'deniz': T = lerp(R(.84, .76, .76), R(.55, .44, .42), np.clip(Y*.9+.10*N, 0, 1))*C; X = lerp(T, SIYAH*1.2, KD*.92)
        elif s == 'ates': T = lerp(R(.80, .93, 1.0), R(.08, .34, .95), np.clip(Y*1.7+.15*N, 0, 1)); X = lerp(T, R(.05, .07, .55), KD*.92)
        elif s in ('altin', 'sac'): T = lerp(R(.52, .82, .96) if s == 'altin' else R(.40, .72, .90), R(.10, .30, .52), np.clip(Y*1.35+.05, 0, 1))*C; X = lerp(T, R(.03, .05, .10), KD*.95)
        elif s == 'serit': X = lerp(lerp(R(.95, .96, .97), R(.72, .74, .76), np.clip(Y*.5, 0, 1)), SIYAH, KD)
        else: X = np.zeros_like(D)+SIYAH*C+BO*0
        O[sl] = O[sl]*(1-M)+X*M
    for i, b in enumerate(B):                        # bölgeye özel renk çarpanı: "ton":[b,g,r]
        if b.get('ton'): m = cv2.GaussianBlur(cv2.resize((E2 == i+1).astype(f32), (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), 1.5)[..., None]; O = O*(1-m)+np.clip(O*R(*b['ton']), 0, 1)*m
    r = np.random.default_rng(tohum+3); n = int(h*w/(2600*kat*kat)); px, py = r.integers(0, w, n), r.integers(0, h, n)      # minenin içindeki ince tozlar
    for a, b_, c in zip(px, py, r.random(n)): cv2.circle(O, (int(a), int(b_)), 1 if c < .8 else 2, (.55, .70, .82) if c < .6 else (.85, .85, .86), -1, cv2.LINE_AA)
    return (np.clip(O, 0, 1)*255+.5).astype(np.uint8)
def temiz(ad, E, L4, T):
    """T: {"sil":[figür adları], "bolge":[ek bölgeler: açılan zemin], "yama":[{"k":[x0,y0,x1,y1],"h":[x,y],"ayna":0}]} -> figürsüz çizgi resmi"""
    B = bolge(ad); m = np.isin(E, [i+1 for i, b in enumerate(B) if b.get('figur') in T['sil']]); m = cv2.dilate(m.astype(np.uint8), np.ones((9, 9), np.uint8)); m4 = cv2.resize(m, (L4.shape[1], L4.shape[0]), interpolation=cv2.INTER_NEAREST).astype(f32); L = L4.astype(f32)*(1-m4)+255*m4; Y = np.full(L.shape, 255, f32); G = np.zeros(L.shape, f32)
    for y in T.get('yama', []):
        x0, y0, x1, y1 = [int(v*4) for v in y['k']]; q = L4[y0:y1, x0:x1].astype(f32); q = q[:, ::-1] if y.get('ayna') else q; hx, hy = int(y['h'][0]*4), int(y['h'][1]*4); a0, b0 = max(0, hy), max(0, hx); a1, b1 = min(L.shape[0], hy+q.shape[0]), min(L.shape[1], hx+q.shape[1])
        if a1 <= a0 or b1 <= b0: continue
        q = q[a0-hy:a1-hy, b0-hx:b1-hx]; wy = np.minimum(np.arange(q.shape[0]), np.arange(q.shape[0])[::-1])[:, None]; wx = np.minimum(np.arange(q.shape[1]), np.arange(q.shape[1])[::-1])[None]; g = np.clip(np.minimum(wy, wx)/40., 0, 1).astype(f32); sl = (slice(a0, a1), slice(b0, b1)); yer = g > G[sl]; Y[sl] = np.where(yer, 255-(255-q)*np.clip(g*2, 0, 1), Y[sl]); G[sl] = np.maximum(G[sl], g)
    return np.clip(L*(1-m4)+Y*m4, 0, 255).astype(np.uint8), m
RENK = {s: tuple(int(v) for v in np.random.default_rng(abs(hash(s)) % 999).integers(60, 255, 3)) for s in ('beyaz', 'ten', 'lacivert', 'kahve', 'bordo', 'turkuaz', 'koyu', 'zeytin', 'yesil', 'tugla', 'cati', 'gok', 'bulut', 'deniz', 'ates', 'altin', 'sac', 'serit', 'tas', 'kara')}
def onizle(ad, pen=None, cik=None, w=1500):
    L = cizgi4(ad); H, W = L.shape[0]/4, L.shape[1]/4; x0, y0, x1, y1 = pen or (0, 0, W, H); z = w/(x1-x0); a = cv2.resize(L[int(y0*4):int(y1*4), int(x0*4):int(x1*4)], (w, int(w*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_AREA); a = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR); B = bolge(ad)
    if B:
        E = etiketle(ad, B, L); e = cv2.resize(E[int(y0*2):int(y1*2), int(x0*2):int(x1*2)].astype(np.int16), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_NEAREST); T = np.array([(255, 255, 255)]+[RENK.get(b['sinif'], (0, 0, 255)) for b in B], f32)[e]; kn = (cv2.morphologyEx(e.astype(np.int16), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0); a = (a*(.45+.55*T/255)).astype(np.uint8); a[kn] = (0, 0, 255)
        for i, b in enumerate(B):
            m = e == i+1
            if m.sum() > 300: ys, xs = np.where(m); cv2.putText(a, b['ad'], (int(xs.mean())-20, int(ys.mean())), 0, .42, (0, 0, 0), 3); cv2.putText(a, b['ad'], (int(xs.mean())-20, int(ys.mean())), 0, .42, (0, 255, 255), 1)
    s = next(q for q in (5, 10, 20, 50, 100, 200) if q*z >= 60)
    for v in range(int(x0//s+1)*s, int(x1), s): X = int((v-x0)*z); cv2.line(a, (X, 0), (X, a.shape[0]), (255, 160, 0), 1); cv2.putText(a, str(v), (X+2, 11), 0, .4, (200, 0, 0), 1)
    for v in range(int(y0//s+1)*s, int(y1), s): Y = int((v-y0)*z); cv2.line(a, (0, Y), (w, Y), (255, 160, 0), 1); cv2.putText(a, str(v), (2, Y-2), 0, .4, (200, 0, 0), 1)
    cik = cik or f'{VERI}/on_{ad}.jpg'; cv2.imwrite(cik, a, [1, 85]); print(cik, a.shape, f'{z:.2f} px/birim')
def boya(ad, zemin='yesil', hizli=False):
    """hizli: 2x, yalnız bakmak için (scratch/truva/hz_AD.jpg). Tam: AD_mine.png + AD_etiket.npy + piramit; boya/AD_temiz.json varsa figürsüz AD_z piramidi de"""
    L, B = cizgi4(ad), bolge(ad); E = etiketle(ad, B, L); h, w = L.shape
    if hizli: L2 = cv2.resize(L, (w//2, h//2), interpolation=cv2.INTER_AREA); O = renklendir(L2, cv2.resize(E.astype(np.int16), (w//4, h//4), interpolation=cv2.INTER_NEAREST), B, zemin, kat=2); cv2.imwrite(f'{VERI}/hz_{ad}.jpg', O, [1, 88]); print(f'{VERI}/hz_{ad}.jpg', O.shape); return
    O = renklendir(L, E, B, zemin); cv2.imwrite(f'{TAHTA}/{ad}_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); np.save(f'{TAHTA}/{ad}_etiket.npy', E.astype(np.int16)); print(ad, O.shape, len(B), 'bölge'); piramit(ad, O)
def boya_temiz(ad, zemin='yesil', hizli=False):
    T = json.load(open(f'{KOK}/boya/{ad}_temiz.json')); L4, B = cizgi4(ad), bolge(ad); E = etiketle(ad, B, L4); L, m = temiz(ad, E, L4, T); Bz = [b for b in B if b.get('figur') not in T['sil']]; n = len(Bz); Bz = Bz+T.get('bolge', []); esk = {i+1: Bz.index(b)+1 for i, b in enumerate(B) if b.get('figur') not in T['sil']}; F = np.zeros_like(E)
    for k, v in esk.items(): F[E == k] = v
    for j, b in enumerate(T.get('bolge', [])): q = np.zeros(E.shape, np.uint8); cv2.fillPoly(q, [np.round(np.array(b['cokgen'], f32)*2).astype(np.int32)], 1); F[(q > 0) & (m > 0)] = n+j+1
    h, w = L.shape
    if hizli: O = renklendir(cv2.resize(L, (w//2, h//2), interpolation=cv2.INTER_AREA), cv2.resize(F.astype(np.int16), (w//4, h//4), interpolation=cv2.INTER_NEAREST), Bz, zemin, kat=2); cv2.imwrite(f'{VERI}/hz_{ad}_z.jpg', O, [1, 88]); print(f'{VERI}/hz_{ad}_z.jpg'); return
    O = renklendir(L, F, Bz, zemin); cv2.imwrite(f'{TAHTA}/{ad}_z_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); piramit(ad+'_z', O)
def piramit(ad, O):
    import duzey; from duzey import yaz; os.makedirs(f'{VERI}/duzey', exist_ok=True); L = []; k = 4
    while min(O.shape[:2]) > 200: yaz(ad, O, k, 0, 0, L); O = cv2.resize(O, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k/2 if k/2 != int(k/2) else int(k/2)
    json.dump(L, open(f'{VERI}/duzey/{ad}.json', 'w'), indent=1)
def parca(ad, fig, mil=None, ad_=None, olcek=4):
    """figur alanı fig olan bölgelerin birleşimini kesik olarak yazar"""
    B = bolge(ad); O = cv2.imread(f'{TAHTA}/{ad}_mine.png'); E = np.load(f'{TAHTA}/{ad}_etiket.npy'); m = np.isin(E, [i+1 for i, b in enumerate(B) if b.get('figur') == fig]); ys, xs = np.where(m); p = 8; x0, y0, x1, y1 = max(0, xs.min()-p), max(0, ys.min()-p), min(E.shape[1], xs.max()+p), min(E.shape[0], ys.max()+p); q = cv2.resize(m[y0:y1, x0:x1].astype(f32), None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)
    al = np.clip((cv2.GaussianBlur(q, (0, 0), 2.)-.30)*3.2, 0, 1); im = O[y0*2:y1*2, x0*2:x1*2]
    if olcek == 2: im = cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); al = cv2.resize(al, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_AREA)
    os.makedirs(KLASOR, exist_ok=True); n = ad_ or fig; cv2.imwrite(f'{KLASOR}/{n}.png', np.dstack([im, (al*255).astype(np.uint8)])); json.dump(dict(olcek=olcek, x0=float(x0/2), y0=float(y0/2), mil=[float(v) for v in mil] if mil else [float((x0+x1)/4), float((y0+y1)/4)], kaynak=ad), open(f'{KLASOR}/{n}.json', 'w')); print(n, im.shape)
if __name__ == '__main__':
    k, ad = sys.argv[1:3]
    if k == 'onizle': onizle(ad, tuple(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else None)
    elif k in ('boya', 'hizli'): boya(ad, hizli=k == 'hizli')
    elif k in ('temiz', 'temizhizli'): boya_temiz(ad, hizli=k == 'temizhizli')
    elif k == 'parca': parca(ad, sys.argv[3], tuple(map(float, sys.argv[4:6])) if len(sys.argv) > 5 else None)

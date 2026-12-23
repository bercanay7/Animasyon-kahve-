"""166r'yi boyar. Üç zemin: 166r (bütün), 166r_z (figürsüz, alevsiz), 166r_a (figürsüz, alevli). Tuval yukarı doğru UST birim uzatılmıştır (y0 = -UST): ay için boş gece göğü.
python g166_levha.py hazirla 166r|z|a   -> etiket + çizgi (VERI/g166/{E,L}_*.npy)
python g166_levha.py hizli 166r|z|a     -> VERI/hz_166r[_z|_a].jpg (2x)
python g166_levha.py boya 166r|z|a I J  -> I..J şeritleri 4x (toplam 7 şerit) · python g166_levha.py piramit 166r|z|a"""
import sys, json, time, os, numpy as np, cv2
from g166_boya import *
from g166_ciz import Tuval, yuz_ciz
from g166_yuz import YUZ
from g166_temiz import UST, uzat, ust_tamam
import boya as BY
V = VERI; GG = f'{V}/g166'; KALAN = ('ficci', 'kazan'); N = 7
def cizgi4(): return cv2.imread(f'{GG}/L4d.png', 0)
def bolgeler(): return json.load(open(f'{KOK}/boya/166r.json'))
def z_ek(): return json.load(open(f'{KOK}/boya/166r_temiz.json'))['bolge']
def secim(tur):
    B = bolgeler()
    if tur == '166r': return B
    ates = lambda b: b['sinif'] == 'ates' and 'alev' in (b.get('figur') or '')
    return [b for b in B if not b.get('figur') or b['figur'] in KALAN]+z_ek()+([b for b in B if ates(b)] if tur == 'a' else [])
def kati_kirp(E, S, pay=.9):
    """kati bölgenin etiketi çokgeninin dışına taşmaz"""
    for i, b in enumerate(S):
        if b.get('kati'): m = np.zeros(E.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(b['cokgen'], f32)*2).astype(np.int32)], 1); r = int(round(2*pay)); E[(E == i+1) & (cv2.dilate(m, np.ones((2*r+1,)*2, np.uint8)) == 0)] = 0
    return E
def etiket(B, L4): S = [dict(b, cokgen=[[p[0], p[1]+UST] for p in b['cokgen']]) for b in B]; L2 = cv2.resize(L4, (L4.shape[1]//2, L4.shape[0]//2), interpolation=cv2.INTER_AREA); E = kati_kirp(BY.etiketle('', S, L4), S); return sahiplik(E, B, cizgi_ayir(L2)).astype(np.int16)
def buyut_etiket(E, h, w):
    """etiketi yumuşak kenarla büyütür (bölge bölge, kırpımla)"""
    s = h/E.shape[0]; en = np.full((h, w), -1, f32); o = np.zeros((h, w), np.int32)
    if abs(s-1) < 1e-6: return E.astype(np.int32)
    for i in np.unique(E):
        m = (E == i).astype(np.uint8); x0, y0, bw, bh = cv2.boundingRect(m); p = 4; y1, x1 = min(E.shape[0], y0+bh+p), min(E.shape[1], x0+bw+p); y0, x0 = max(0, y0-p), max(0, x0-p); q = cv2.resize(G(m[y0:y1, x0:x1].astype(f32), 1.0), (int(round((x1-x0)*s)), int(round((y1-y0)*s))), interpolation=cv2.INTER_LINEAR); Y, X = int(y0*s), int(x0*s); q = q[:h-Y, :w-X]; sl = (slice(Y, Y+q.shape[0]), slice(X, X+q.shape[1])); u = q > en[sl]; o[sl][u] = i; en[sl][u] = q[u]
    return o
def cizgi_buyut(L4, k):
    """4x çizgiyi k ölçeğine keskin fırça kenarıyla büyütür"""
    if k == 4: return L4.copy()
    L = cv2.resize(L4, None, fx=k/4, fy=k/4, interpolation=cv2.INTER_AREA if k < 4 else cv2.INTER_CUBIC)
    if k > 4: d = cv2.GaussianBlur(1-L.astype(f32)/255, (0, 0), k/8.); L = 255-(ss(d, .36, .64)*255).astype(np.uint8)
    return L
def yuzle(L, e, B, k, kok, incelt=.5):
    """kahramanların yüzünü temizleyip yeniden çizer; B'yi yüz bilgisiyle döndürür"""
    t = Tuval(L, k, kok); O = []
    for i, b in enumerate(B):
        if b['ad'] in YUZ:
            b = dict(b, yuz=YUZ[b['ad']]); m = (e == i+1).astype(np.uint8)
            if m.sum() > 50: r = max(1, int(k*incelt)); m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)); q = G((m*255).astype(f32), .14*k)/255; L[:] = (L*(1-q)+255*q).astype(np.uint8); yuz_ciz(t, b['yuz'])
        O.append(b)
    return O
def al(tur): return np.load(f'{GG}/L_{tur}.npy', mmap_mode='r'), np.load(f'{GG}/E_{tur}.npy', mmap_mode='r'), secim(tur), {int(a): tuple(b) for a, b in json.load(open(f'{GG}/X_{tur}.json')).items()}, json.load(open(f'{GG}/W.json')) if os.path.exists(f'{GG}/W.json') else []
def boya_kirp(tur, x0, y0, x1, y1, k=4, pay=14, D=None, isikli=True):
    """dünya penceresini k ölçeğinde boyar (BGR 0..1)"""
    L4, E, B, X, W = D or al(tur); H, Wd = L4.shape[0]//4, L4.shape[1]//4; X0, Y0, X1, Y1 = max(0, x0-pay), max(0, y0+UST-pay), min(Wd, x1+pay), min(H, y1+UST+pay); L = cizgi_buyut(np.ascontiguousarray(L4[Y0*4:Y1*4, X0*4:X1*4]), k); e = buyut_etiket(np.ascontiguousarray(E[Y0*2:Y1*2, X0*2:X1*2]), *L.shape); kok = (X0, Y0-UST); B2 = yuzle(L, e, B, k, kok); O = ressam(L, e, B2, k, kok, eks=X)
    if isikli:                                       # figürün arkasında kalan pencere yanmaz
        tg = [i+1 for i, b in enumerate(B) if b['sinif'] in ('tugla', 'cati')]; hh, ww = e.shape; W = [q for q in W if 0 <= int((q[1]+q[3]/2-kok[1])*k) < hh and 0 <= int((q[0]+q[2]/2-kok[0])*k) < ww and e[int((q[1]+q[3]/2-kok[1])*k), int((q[0]+q[2]/2-kok[0])*k)] in tg]; pencere(O, k, kok, W)
    tozla(O, k, kok); a, b = int((y0+UST-Y0)*k), int((x0-X0)*k); return O[a:a+int((y1-y0)*k), b:b+int((x1-x0)*k)]
u8 = lambda O: np.clip(O*255+.5, 0, 255).astype(np.uint8)
def pencereleri_bul(L4, B, tohum=4, oran=.30):
    """şehirdeki küçük kapalı pencerelerden bir bölümünü yakar"""
    m = np.zeros((L4.shape[0]//4, L4.shape[1]//4), np.uint8)
    for b in B:
        P = [np.round(np.array(b['cokgen'], f32)+(0, UST)).astype(np.int32)]
        cv2.fillPoly(m, P, 1 if b['sinif'] == 'tugla' and not b.get('dolu') and not b.get('figur') else 0)
    b = (L4 > 128).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(b, connectivity=4); r = np.random.default_rng(tohum); o = []
    for x, y, w, h, a in st[1:]:
        if not (1.6*16 <= a <= 30*16 and .9 <= w/4 <= 6.5 and 1.8 <= h/4 <= 10 and .22 < w/h < 1.35 and a/(w*h) > .60): continue
        X, Y = x/4, y/4-UST; cy, cx = int(Y+UST+h/8), int(X+w/8)
        if m[max(0, cy-3):cy+4, max(0, cx-3):cx+4].min() == 0: continue
        if r.random() < oran: o.append([round(float(X-.15), 2), round(float(Y-.15), 2), round(float(w/4+.3), 2), round(float(h/4+.3), 2), round(float(r.uniform(.72, 1.)), 2)])
    return o
if __name__ == '__main__':
    kip, tur = sys.argv[1], sys.argv[2]; T0 = time.time()
    if kip == 'hazirla':
        if tur == '166r': L = uzat(cizgi4()); ust_tamam(Tuval(L, 4, (0, -UST), 7), cizgi4())
        else: L = cv2.imread(f'{GG}/Lz.png', 0)
        B = secim(tur)
        if tur == 'a':
            L0 = uzat(cizgi4()); m = np.zeros((L.shape[0]//2, L.shape[1]//2), np.uint8); E0 = np.load(f'{GG}/E_166r.npy'); A = [i+1 for i, b in enumerate(bolgeler()) if b['sinif'] == 'ates' and 'alev' in (b.get('figur') or '')]; m = cv2.dilate(np.isin(E0, A).astype(np.uint8), np.ones((3, 3), np.uint8)); q = cv2.resize(m, (L.shape[1], L.shape[0]), interpolation=cv2.INTER_NEAREST) > 0; L[q] = L0[q]
        E = etiket(B, L); np.save(f'{GG}/L_{tur}.npy', L); np.save(f'{GG}/E_{tur}.npy', E); json.dump({str(a): b for a, b in eksenler(E.astype(np.int32)).items()}, open(f'{GG}/X_{tur}.json', 'w'))
        if tur == 'z': W = pencereleri_bul(L, B); json.dump(W, open(f'{GG}/W.json', 'w')); print(len(W), 'pencere')
    elif kip == 'hizli': D = al(tur); H, W = D[0].shape[0]//4, D[0].shape[1]//4; a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (-60, H-UST); O = boya_kirp(tur, 0, a, W, b, 2, D=D); cv2.imwrite(f'{V}/hz_166r{"" if tur == "166r" else "_"+tur}.jpg', u8(O), [1, 90])
    elif kip == 'boya':
        D = al(tur); H, W = D[0].shape[0]//4, D[0].shape[1]//4; p = f'{GG}/O_{tur}.npy'; M = np.lib.format.open_memmap(p, 'r+' if os.path.exists(p) else 'w+', np.uint8, (H*4, W*4, 3))
        for i in range(int(sys.argv[3]), int(sys.argv[4])+1): a, b = i*H//N, (i+1)*H//N; M[a*4:b*4] = u8(boya_kirp(tur, 0, a-UST, W, b-UST, 4, D=D)); print('şerit', i, f'{time.time()-T0:.1f}', flush=True)
        M.flush()
    elif kip == 'piramit':
        from duzey import yaz; ad = {'166r': '166r', 'z': '166r_z', 'a': '166r_a'}[tur]; O = np.load(f'{GG}/O_{tur}.npy'); L = []; k = 4
        while min(O.shape[:2]) > 200: yaz(ad, O, k, 0, -UST, L); O = cv2.resize(O, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k/2 if k/2 != int(k/2) else int(k/2)
        json.dump(L, open(f'{V}/duzey/{ad}.json', 'w'), indent=1)
    print(kip, tur, f'{time.time()-T0:.1f}')

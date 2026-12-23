"""Gerçek levhadaki kalabalığı tek tek keser: python kal_kisi.py 01 03 ... | hepsi
Her kişi: görünen gövde çokgeni (kal_veri.G) + silinecek örtü (sopa, mızrak) + başın altında kalan omuz + baş."""
import sys, time
from kal_arac import *; import kal_veri as V
def kenar_tasir(im, m, n=10):
    """maske dışına en yakın iç rengi taşır (kenarda sahte ışık olmasın), ötesini sıfırlar"""
    d, lab = cv2.distanceTransformWithLabels((m == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); ys, xs = np.nonzero(m); L = np.zeros((lab.max()+1, 2), np.int32); L[lab[ys, xs]] = np.stack([ys, xs], 1); q = L[lab]; o = im[q[..., 0], q[..., 1]]; o[d > n] = 0; return o
def yaz(ad, im, a, x0, y0, mil, k=4, kaynak='levha', **ek):
    """im BGR, a 0..1; kırpar, parca/AD.png + json yazar"""
    ys, xs = np.nonzero(a > .004); p = 3; u0, u1, v0, v1 = max(0, xs.min()-p), min(a.shape[1], xs.max()+p+1), max(0, ys.min()-p), min(a.shape[0], ys.max()+p+1); a = a[v0:v1, u0:u1]; im = kenar_tasir(im[v0:v1, u0:u1], (a > .5).astype(np.uint8)); im[a <= 0] = np.where(cv2.dilate((a > 0).astype(np.uint8), np.ones((9, 9), np.uint8))[a <= 0][:, None] > 0, im[a <= 0], 0)
    os.makedirs(KLASOR, exist_ok=True); cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([im, (a*255+.5).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=k, x0=x0+u0/k, y0=y0+v0/k, mil=[float(v) for v in mil], kaynak=kaynak, **ek), open(f'{KLASOR}/{ad}.json', 'w')); return im.shape
def pencere(P, pay=30): P = np.vstack([np.asarray(q, f32) for q in P]); return int(P[:, 0].min()-pay), int(P[:, 1].min()-pay), int(P[:, 0].max()+pay), int(P[:, 1].max()+pay)
def donustur(P, C):
    """kopya işleminin noktaya etkisi: C = dict(git=(dx,dy), ayna, olcek, rot (derece), mer=(x,y) merkez)"""
    P = np.asarray(P, np.float64); m = np.array(C.get('mer', P.mean(0))); q = (P-m)*C.get('olcek', 1.); q[:, 0] *= -1 if C.get('ayna') else 1; a = np.radians(C.get('rot', 0)); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); return q @ R.T+m+np.array(C.get('git', (0, 0)))
def kopyala(im, m, C, x0, y0, k):
    """levhanın başka yerinden parça getirir. altta: yalnız figürün boş yerine; ton: BGR çarpanı. Döner: im, eklenen maske"""
    P = np.array(tel(C['cok']) if C.get('tel', 1) else C['cok'], f32); C = dict(C); C.setdefault('mer', tuple(P.mean(0))); a0, b0, a1, b1 = pencere([P], 6); S = al2(a0, b0, a1, b1, k, C.get('levha', 'levha')).astype(f32); al_ = alfa(maske(P, a0, b0, S.shape[1], S.shape[0], k), k, ice=.3); T = donustur(np.array([[a0, b0], [a1, b0], [a0, b1]], np.float64), C); M = cv2.getAffineTransform(np.array([[0, 0], [S.shape[1], 0], [0, S.shape[0]]], f32), ((T-(x0, y0))*k).astype(f32))
    q = cv2.warpAffine(np.dstack([S*al_[..., None], al_*255]), M, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); a = np.clip(q[..., 3:]/255, 0, 1); c = np.clip(q[..., :3], 0, 255)*np.array(C.get('ton', (1, 1, 1)), f32)
    if C.get('altta', 1): a = a*(1-cv2.GaussianBlur(m.astype(f32), (0, 0), .5*k)[..., None]); c = np.clip(q[..., :3], 0, 255)*np.array(C.get('ton', (1, 1, 1)), f32)*np.where(q[..., 3:] > 0, a/np.maximum(q[..., 3:]/255, 1e-3), 0)
    o = np.clip(im.astype(f32)*(1-a)+c, 0, 255).astype(np.uint8); return o, (a[..., 0] > .5).astype(np.uint8)
def bas_maske(E, M, m):
    """baş çokgeni: gövdeyle sınırı (soldan sağa açık yol) canlı telle, gerisi figürün üstünden dolanan kutu"""
    B = E['bas']; q = tel(B, kapali=False) if not E.get('bas_duz') else np.array(B, f32); t = E.get('tepe', min(p[1] for p in B)-400); return M(np.vstack([q, [[q[-1][0]+E.get('sag', 90), q[-1][1]], [q[-1][0]+E.get('sag', 90), t], [q[0][0]-E.get('sol', 90), t], [q[0][0]-E.get('sol', 90), q[0][1]]]])) & m
def kisi_yap(no, kaydet=True, k=4):
    t = time.time(); g = tel(V.G[no], duz=V.EK.get(no, {}).get('duz', ())); E = V.EK.get(no, {}); ekler = [np.array(p, f32) for p in E.get('tamam', [])+E.get('ek', [])]; w = pencere([g]+ekler+[np.array(p, f32) for p in E.get('kaynak', [])]+[donustur(C['cok'], {**C, 'mer': C.get('mer', tuple(np.mean(C['cok'], 0)))}) for C in E.get('kopya', [])]); x0, y0, x1, y1 = w; im = al2(*w, k); h, wd = im.shape[:2]; M = lambda q: maske(np.asarray(q, f32), x0, y0, wd, h, k)
    m = M(g)
    for q in E.get('cikar', []): m[M(tel(q)) > 0] = 0
    sil = np.zeros_like(m); tam = sil.copy(); m[(M([(700, 700), (3869, 700), (3869, 4074), (700, 4074)]) == 0)] = 0
    for q in E.get('tamam', []): tam |= M(puruzsuz(np.array(q, f32), 3.))
    tam &= 1-m; m |= tam; sil |= tam
    for q in E.get('sil', []): sil |= M(q)
    kay = m.copy(); kay[sil > 0] = 0; kay = cv2.erode(kay, np.ones((9, 9), np.uint8))
    for q in E.get('kaynak', []): kay |= M(q)
    for q in E.get('kaynak_yok', []): kay[M(q) > 0] = 0
    for C in E.get('kopya', []): im, q = kopyala(im, m, C, x0, y0, k); m |= q; sil[q > 0] = 0
    if (sil & m).any(): im, a = doldur_yakin(im, sil & m, kay, kes_=E.get('kes'), r=E.get('r', 9), k=k, ton=1., sinir=m, ara=E.get('ara', 130), pay=E.get('pay', 90)); print(no, 'sil', len(a), round(time.time()-t, 1), flush=True)
    bas = None
    if 'bas' in E:
        bas = bas_maske(E, M, m); govde = m.copy(); govde[bas > 0] = 0; om = M(puruzsuz(np.array(E['omuz'], f32), 4.)) & bas if 'omuz' in E else np.zeros_like(m); hed = cv2.dilate(om, np.ones((3, 3), np.uint8)) & bas; gm = ((govde | om) > 0).astype(np.uint8); gm = cv2.morphologyEx(gm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); hed |= gm & (1-govde); e_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(7*k)+1,)*2); yb = cv2.dilate(govde, np.ones((int(24*k)+1,)*2, np.uint8)); bas = np.where(yb > 0, cv2.morphologyEx(bas, cv2.MORPH_OPEN, e_), bas).astype(np.uint8)
        yak = cv2.dilate(om, np.ones((int(30*k)+1,)*2, np.uint8)); ac = cv2.morphologyEx(gm, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9*k)+1,)*2)); gm = np.where(yak > 0, ac, gm).astype(np.uint8)      # boyundaki kıymıklar
        N_, lb, st, _ = cv2.connectedComponentsWithStats(gm); gm = np.isin(lb, [j for j in range(1, N_) if st[j, 4] > .02*st[1:, 4].max()]).astype(np.uint8); hed &= gm
        kb = cv2.erode(govde, np.ones((9, 9), np.uint8))
        for q in E.get('omuz_kaynak_yok', []): kb[M(q) > 0] = 0
        gi, a = doldur_yakin(im, hed, kb, kes_=E.get('kes'), r=E.get('r', 9), k=k, ton=1., sinir=gm, ara=E.get('ara', 130)) if hed.any() else (im, []); print(no, 'omuz', len(a), round(time.time()-t, 1), flush=True)
    else: gi, gm = im, m
    if kaydet:
        mil = E.get('mil') or [float((g[:, 0].min()+g[:, 0].max())/2), float(g[:, 1].max()-6)]; yaz(f'l_kisi_{no}', gi, alfa(gm, k), x0, y0, mil)
        if bas is not None: yaz(f'l_kisi_{no}_bas', im, alfa(bas, k), x0, y0, E['bas_mil'])
    print(no, round(time.time()-t, 1), 'sn', flush=True); return im, m, bas
if __name__ == '__main__':
    for n in (sorted(V.G) if sys.argv[1] == 'hepsi' else sys.argv[1:]): kisi_yap(n)

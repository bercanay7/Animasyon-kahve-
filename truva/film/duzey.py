"""Levhanın düzeylerini kurar (disk eşlemli): python duzey.py AD [ana.tif x0 y0 dort.png] | python duzey.py AD tek GORSEL [dort.png]
levha: ana = Cleveland'ın tam boyu (dünya birimi), dort = iç resmin 4 kat büyütülmüşü, x0,y0 = iç resmin yeri."""
import sys, json, os, numpy as np, cv2
from motor import ekle_hesapla, VERI
os.makedirs(f'{VERI}/duzey', exist_ok=True)
def yaz(ad, im, k, x0, y0, L):
    n = f'{ad}_{str(k).replace(".", "_")}'; np.save(f'{VERI}/duzey/{n}_r.npy', im); e = np.lib.format.open_memmap(f'{VERI}/duzey/{n}_e.npy', 'w+', np.uint8, im.shape)
    for y in range(0, im.shape[0], 1500): a, b = max(0, y-12), min(im.shape[0], y+1512); q = ekle_hesapla(np.ascontiguousarray(im[a:b])); e[y:min(im.shape[0], y+1500)] = q[y-a:y-a+min(1500, im.shape[0]-y)]
    e.flush(); L.append(dict(olcek=k, x0=x0, y0=y0, renk=f'{n}_r.npy', ek=f'{n}_e.npy')); print(ad, k, im.shape, flush=True)
if __name__ == '__main__':
    ad = sys.argv[1]; L = []
    if sys.argv[2] == 'tek':
        a = cv2.imread(sys.argv[3]); d = cv2.imread(sys.argv[4]) if len(sys.argv) > 4 else None; x0 = y0 = 0
    else: a, x0, y0, d = cv2.imread(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), cv2.imread(sys.argv[5])
    if d is not None:
        yaz(ad, d, 4, x0, y0, L); h, w = d.shape[:2]; i2 = cv2.resize(d, (w//2, h//2), interpolation=cv2.INTER_AREA); yaz(ad, i2, 2, x0, y0, L); i1 = cv2.resize(i2, (w//4, h//4), interpolation=cv2.INTER_AREA); del d, i2
        m = np.zeros(a.shape[:2], np.float32); m[y0:y0+h//4, x0:x0+w//4] = 1; m = np.clip((cv2.blur(m, (41, 41))-.5)*2, 0, 1)[..., None]; b = a.copy(); b[y0:y0+h//4, x0:x0+w//4] = i1; a = (a*(1-m)+b*m).astype(np.uint8)
    k = 1
    while min(a.shape[:2]) > 200: yaz(ad, a, k, 0, 0, L); a = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k/2
    json.dump(sorted(L, key=lambda q: -q['olcek']), open(f'{VERI}/duzey/{ad}.json', 'w'), indent=1)

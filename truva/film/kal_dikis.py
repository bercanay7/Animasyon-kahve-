"""Baş ile gövdenin birleştiği yer: gövdenin baş altında kalan ilk 5 birimi özgün resimden (başın kendi pikselleri) doldurur; baş dönmezken ek çizgisi görünmez.
python kal_dikis.py  (kal_kisi.py / kal_x.py yeniden çalışırsa bir daha)"""
import glob
from kal_arac import *
def dikis(ad, pay=5.):
    b, h = cv2.imread(f'{KLASOR}/{ad}.png', -1), cv2.imread(f'{KLASOR}/{ad}_bas.png', -1); jb, jh = json.load(open(f'{KLASOR}/{ad}.json')), json.load(open(f'{KLASOR}/{ad}_bas.json')); k = jb['olcek']; H, W = b.shape[:2]; M = np.array([[1, 0, (jh['x0']-jb['x0'])*k], [0, 1, (jh['y0']-jb['y0'])*k]], f32); hw = cv2.warpAffine(h, M, (W, H), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT)
    ha, ba = hw[..., 3] > 128, b[..., 3] > 128; g = (ba & ~ha).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); d = cv2.distanceTransform(1-g, cv2.DIST_L2, 5)/k; w = np.clip(1.35-d/pay, 0, 1)*ha*ba; w = cv2.GaussianBlur(w.astype(f32), (0, 0), .6*k)*(hw[..., 3] > 200); w = w[..., None]
    o = b.copy(); o[..., :3] = np.clip(b[..., :3]*(1-w)+hw[..., :3].astype(f32)*w+.5, 0, 255).astype(np.uint8); cv2.imwrite(f'{KLASOR}/{ad}.png', o, [cv2.IMWRITE_PNG_COMPRESSION, 7]); return int((w > .5).sum())
def ten_yumusat(ad, pay=7.):
    """ek yeri çıplak ten üstünden geçiyorsa (boyun) başın alt kenarı pay birim boyunca eriyerek biter; baş dönünce çizgi görünmez"""
    b, h = cv2.imread(f'{KLASOR}/{ad}.png', -1), cv2.imread(f'{KLASOR}/{ad}_bas.png', -1); jb, jh = json.load(open(f'{KLASOR}/{ad}.json')), json.load(open(f'{KLASOR}/{ad}_bas.json')); k = jb['olcek']
    if jh.get('ten_yumusak'): return 0
    H, W = h.shape[:2]; M = np.array([[1, 0, (jb['x0']-jh['x0'])*k], [0, 1, (jb['y0']-jh['y0'])*k]], f32); bw = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT); ten = lambda q: ((q[..., :3].min(2) > 92) & (q[..., :3].max(2).astype(int)-q[..., :3].min(2) < 44)).astype(np.uint8); ha, ba = h[..., 3] > 128, bw[..., 3] > 128; g = (ba & ~ha).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); r = int(pay*k); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2); tg = g & ten(cv2.GaussianBlur(bw[..., :3], (0, 0), .8*k)); yak = cv2.dilate(tg, e) & ten(cv2.GaussianBlur(h[..., :3], (0, 0), .8*k)) & ha.astype(np.uint8)
    if yak.sum() < 30*k*k: return 0
    d = cv2.distanceTransform(1-g, cv2.DIST_L2, 5)/k; m = np.clip(cv2.GaussianBlur(yak.astype(f32), (0, 0), 1.*k)*1.6, 0, 1); f = np.clip((d-.6)/pay, 0, 1); f = f*f*(3-2*f); h[..., 3] = np.clip(h[..., 3]*(1-m*(1-f))+.5, 0, 255).astype(np.uint8); cv2.imwrite(f'{KLASOR}/{ad}_bas.png', h, [cv2.IMWRITE_PNG_COMPRESSION, 7]); jh['ten_yumusak'] = pay; json.dump(jh, open(f'{KLASOR}/{ad}_bas.json', 'w'), ensure_ascii=False); return int(yak.sum()/k/k)
if __name__ == '__main__':
    for p in sorted(glob.glob(f'{KLASOR}/l_kisi_*_bas.png')+glob.glob(f'{KLASOR}/x_kisi_*_bas.png')): ad = os.path.basename(p)[:-8]; print(ad, dikis(ad) if not json.load(open(p[:-4]+'.json')).get('ten_yumusak') else 'hazır', ten_yumusat(ad) if ad in ('l_kisi_11', 'x_kisi_01', 'x_kisi_02', 'x_kisi_03', 'x_kisi_05') else '', end=' | ')

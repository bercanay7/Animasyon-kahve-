"""Kralın asasının başı: levhadaki yonca başlık küçük boyda haç gibi okunuyor. F2'nin nar başlı asası (sF2_asa2) bütün kral parçalarına geçer.
  python kral_asa.py      (p_priamos_govde = asasız gövde sF2_kral + sF2_asa2; l_priamos ve l_priamos_govde'de yalnız baş değişir). Eskiler VERI/tur2/eski_asa'da."""
import cv2, json, os, shutil, numpy as np
from motor import KLASOR, VERI
E = f'{VERI}/tur2/eski_asa'; os.makedirs(E, exist_ok=True); f32 = np.float32
def oku(a, eski=False):
    k = E if eski and os.path.exists(f'{E}/{a}.png') else KLASOR
    return cv2.imread(f'{k}/{a}.png', -1).astype(f32)/255, json.load(open(f'{k}/{a}.json'))
def yedek(a): [shutil.copy2(f'{KLASOR}/{a}.{u}', f'{E}/{a}.{u}') for u in ('png', 'json') if not os.path.exists(f'{E}/{a}.{u}')]
def yaz(a, im, j): cv2.imwrite(f'{KLASOR}/{a}.png', np.clip(im*255+.5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 6]); json.dump(j, open(f'{KLASOR}/{a}.json', 'w')); print(a, im.shape)
def tasi(im, j, k, x0, y0, w, h, dx=0.):                # önçarpımlı alfa ile başka ölçeğe
    a = im[..., 3:]; p = np.dstack([im[..., :3]*a, a]); s = k/j['olcek']; M = f32([[s, 0, (j['x0']+dx-x0)*k], [0, s, (j['y0']-y0)*k]]); p = cv2.GaussianBlur(p, (0, 0), .5/s) if s < .9 else p; return cv2.warpAffine(p, M, (w, h), flags=cv2.INTER_LINEAR)
def ustune(im, p): a = p[..., 3:]; b = im[..., 3:]; o = a+b*(1-a); c = (p[..., :3]+im[..., :3]*b*(1-a))/np.maximum(o, 1e-4); return np.dstack([c, o])
A, ja = oku('sF2_asa2')
yedek('p_priamos_govde'); G, j = oku('sF2_kral'); j0 = json.load(open(f'{E}/p_priamos_govde.json')); k = j['olcek']; pay = int(10*k); G = np.pad(G, ((pay, 0), (0, 0), (0, 0))); j0 = dict(j0, y0=j['y0']-pay/k, x0=j['x0'], olcek=k)
h, w = G.shape[:2]; al = np.interp(np.arange(h)/k+j0['y0'], (2120, 2190), (1, 0)).astype(f32)[:, None, None]; yaz('p_priamos_govde', ustune(G, tasi(A, ja, k, j0['x0'], j0['y0'], w, h)*al), j0)
for a in ('l_priamos', 'l_priamos_govde'):
    yedek(a); im, j = oku(a, True); k = j['olcek']; ust = 1800.; pay = max(0, int(round((j['y0']-ust)*k))); im = np.pad(im, ((pay, 0), (0, 0), (0, 0))); j = dict(j, y0=j['y0']-pay/k); h, w = im.shape[:2]
    P = np.array([(745, 1795), (806, 1795), (811, 1850), (812, 1880), (812.5, 1905), (806, 1904), (796, 1909), (785, 1907), (745, 1907)], np.float64); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((P-(j['x0'], j['y0']))*k*16).astype(np.int32)], 255, 16, 4); m = cv2.GaussianBlur(m.astype(f32)/255, (0, 0), .8)[..., None]
    im = np.dstack([im[..., :3], im[..., 3:]*(1-m)]); gv = a.endswith('govde'); al = np.interp(np.arange(h)/k+j['y0'], (2060, 2110) if gv else (1912, 1930), (1, 0)).astype(f32)[:, None, None]; T = tasi(A, ja, k, j['x0'], j['y0'], w, h, 0. if gv else 7.)      # gövde E'de p_ parçasının altında durur: asa aynı yerde olmalı
    T[..., :3] *= (.80, .84, .86); yaz(a, ustune(im, T*al), j)

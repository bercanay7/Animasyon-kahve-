"""H04 fısıltı zinciri: yüzler 8 kat büyüyünce figürlerin tamamlanmış (örtülü) yerlerindeki yama dikişleri kare kare görünüyordu.
Yalnız bu plan için temizlenmiş kopyalar: eksene paralel ince dikişler ortancayla kapanır, gövdenin yama basamakları yumuşatılır; yüz çizgilerine dokunulmaz.
python s_H_fis_yap.py -> parca/sH_fis_<ad>.png + json (gövde ve baş)"""
import cv2, numpy as np, json, shutil, os
from motor import KLASOR
AD = ('l_kisi_21', 'l_kisi_20', 'x_kisi_03', 'l_kisi_23', 'l_kisi_17', 'l_kisi_18')
def temizle(im, govde):
    m = cv2.medianBlur(im, 9); d = cv2.absdiff(im, m).max(2); L = np.maximum(cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((1, 23), np.uint8)), cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((23, 1), np.uint8)))
    k = cv2.GaussianBlur(cv2.dilate((L > 5).astype(np.float32), np.ones((3, 3), np.uint8)), (0, 0), 1.)[..., None]; o = np.clip(im*(1-k)+m*k, 0, 255).astype(np.uint8)
    if govde: b = cv2.bilateralFilter(cv2.bilateralFilter(o, 13, 48, 9), 13, 40, 9); o = cv2.addWeighted(o, .22, b, .78, 0)
    return o
if __name__ == '__main__':
    for ad in AD:
        for ek in ('', '_bas'):
            p = f'{KLASOR}/{ad}{ek}'; im = cv2.imread(p+'.png', -1); o = im.copy(); o[..., :3] = temizle(im[..., :3], not ek); cv2.imwrite(f'{KLASOR}/sH_fis_{ad}{ek}.png', o); shutil.copy(p+'.json', f'{KLASOR}/sH_fis_{ad}{ek}.json'); print(ad+ek, im.shape, flush=True)

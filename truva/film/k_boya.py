"""156v'yi tam boy (4x) boyar, piramidini kurar. ORTAK boya.py ile "boya/temiz 156v" ÇALIŞTIRMA: aynı adlı piramidin üstüne kendi düz sürümünü yazar.
Doku dosyaları (VERI/k156/*.npy) disk için silindi; yeniden boyamadan önce: python k_doku.py deniz; python k_gok.py; python k_cicek.py. Sonra k_bolge.py, k_boya.py tam, k_boya.py z, cerceve.py 156v 156v_z.
 python k_boya.py tam | z | bak | zbak
tam: VERI/tahta/156v_mine.png + 156v_etiket.npy + piramit 156v · z: figürsüz 156v_z · bak: yalnız küçük resim (piramit kurmaz)"""
import sys, os, time, numpy as np, cv2
cv2.setNumThreads(1)
from k_mine import Boya, GB, GH, IS
from boya import cizgi4, bolge, piramit, TAHTA
from motor import VERI
def doseme(b, bx=534, by=352):
    O = np.zeros((GH*4, GB*4, 3), np.uint8); t = time.time()
    for y in range(0, GH, by):
        for x in range(0, GB, bx): x1, y1 = min(GB, x+bx), min(GH, y+by); O[y*4:y1*4, x*4:x1*4] = (b.pencere(x, y, x1, y1)*255+.5).astype(np.uint8)
        print(y, f'{time.time()-t:.0f}s', flush=True)
    return O
if __name__ == '__main__':
    k = sys.argv[1]
    if k[0] == 'z': from k_temiz import temiz_boya; b = temiz_boya(); ad = '156v_z'
    else: from k_rotus import cizgi; b = Boya(cizgi(), bolge('156v')); ad = '156v'
    O = doseme(b); cv2.imwrite(f'{VERI}/k156/{ad}_k.jpg', cv2.resize(O, (GB, GH), interpolation=cv2.INTER_AREA), [1, 92])
    if k in ('tam', 'z'): cv2.imwrite(f'{TAHTA}/{ad}_mine.png', O, [cv2.IMWRITE_PNG_COMPRESSION, 1]); np.save(f'{TAHTA}/{ad}_etiket.npy', b.etiket2.astype(np.int16)); piramit(ad, O)

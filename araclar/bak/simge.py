# Simge taraması sayfası: eşit aralıkla kareler, 3x3, 800 piksel (kanal/HASSASIYET.md ile bakılır). Küçük, hızlı kopyayla çalıştır.
#   python araclar/bak/simge.py FILM.mp4 CIKTI_KLASORU ARALIK_SN
import cv2, sys, os, numpy as np
f, K, ad = sys.argv[1], sys.argv[2], float(sys.argv[3]); os.makedirs(K, exist_ok=True); c = cv2.VideoCapture(f); fps = c.get(5); N = int(c.get(7)); W = {int((.4+i*ad)*fps) for i in range(int(N/fps/ad)+1)}; I = []; i = 0
while c.grab():
    if i in W:
        ok, g = c.retrieve(); g = cv2.resize(g, (800, 450), interpolation=cv2.INTER_AREA); s = f'{int(i/fps//60)}:{i/fps%60:04.1f}'
        cv2.putText(g, s, (8, 24), 0, .7, (0, 0, 0), 4); cv2.putText(g, s, (8, 24), 0, .7, (255, 255, 255), 2); I.append(g)
    i += 1
for p in range(0, len(I), 9): q = I[p:p+9]; q += [np.zeros((450, 800, 3), np.uint8)]*(9-len(q)); cv2.imwrite(f'{K}/p{p//9+1:02d}.jpg', np.vstack([np.hstack(q[r:r+3]) for r in (0, 3, 6)]), [1, 86])
print(len(I), 'kare', (len(I)+8)//9, 'sayfa')

"""Tek karelik sıçramaları bulur: /root/.venv-cam/bin/python fark.py video.mp4 [sayfa.jpg]
Kareler arası fark çevresinin ortancasıyla karşılaştırılır; komşu kareler tek olay sayılır. sayfa.jpg verilirse her olayın iki kare öncesi ve sonrası yan yana dizilir: listeye değil sayfaya bakıp karar ver."""
import sys, cv2, numpy as np
def oku(yol, al=None):
    c = cv2.VideoCapture(yol); i = 0
    while True:
        ok, f = c.read()
        if not ok: break
        if al is None or i in al: yield i, f
        i += 1
yol = sys.argv[1]; fps = cv2.VideoCapture(yol).get(5) or 30; p = None; F = []
for _, f in oku(yol):
    g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (240, 135), interpolation=cv2.INTER_AREA).astype(float); F.append(0 if p is None else np.abs(g - p).mean()); p = g
F = np.array(F); m = np.array([np.median(F[max(0, i - 6):i + 7]) for i in range(len(F))]); G = []
for i in np.flatnonzero((F - m > 2.5) & (F > 1.8 * m)):
    if G and i - G[-1][-1] <= 6: G[-1].append(int(i))
    else: G.append([int(i)])
E = [max(g, key=lambda i: F[i] - m[i]) for g in G]; print(len(E), 'olay')
for i in E: print(f'{i:6d} {i / fps:7.2f} sn  fark {F[i]:5.2f}  çevresi {m[i]:5.2f}')
if len(sys.argv) > 2 and E:
    K = {i + d for i in E for d in range(-2, 3)}; R = {i: cv2.putText(cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA), str(i), (5, 20), 0, .6, (0, 255, 255), 2) for i, f in oku(yol, K)}; bos = np.zeros((270, 480, 3), np.uint8)
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack([R.get(i + d, bos) for d in range(-2, 3)]) for i in E]))

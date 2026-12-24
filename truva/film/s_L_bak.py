"""L sahnesi deneme aracı: python s_L_bak.py lev AD x y z CIKTI | tab CIKTI ad ad ... (mor zemin)"""
import sys, cv2, numpy as np
from motor import *
def tab(o, L, w=300, h=300, n=6):
    T = []
    for ad in L:
        p = parca(ad); z = min(w*.92/p.en, h*.86/p.boy); q = np.zeros((h, w, 3), f32)+np.array((.35, .12, .25), f32); k, R, _ = p.d[0]
        for c in p.d:
            if c[0] >= z*.98: k, R = c[0], c[1]
        m = z/k; r = cv2.resize(R, (max(1, int(R.shape[1]*m)), max(1, int(R.shape[0]*m))), interpolation=cv2.INTER_AREA).astype(f32)/255; y0, x0 = (h-18-r.shape[0])//2+18, (w-r.shape[1])//2; f = q[y0:y0+r.shape[0], x0:x0+r.shape[1]]; f *= 1-r[..., 3:]; f += r[..., :3]; q = (np.clip(q, 0, 1)*255).astype(np.uint8); cv2.putText(q, f"{ad} {p.en:.0f}x{p.boy:.0f}", (4, 13), 0, .42, (0, 255, 255), 1, cv2.LINE_AA); T.append(q)
    while len(T) % n: T.append(np.zeros((h, w, 3), np.uint8))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 90])
if __name__ == '__main__':
    if sys.argv[1] == 'lev': ad, x, y, z, o = sys.argv[2], *map(float, sys.argv[3:6]), sys.argv[6]; K = levha(ad).ciz((x, y, z)); isikla(K, 1., guc=.6, altin=.8); cv2.imwrite(o, bitir(K[0]), [1, 90])
    if sys.argv[1] == 'tab': tab(sys.argv[2], sys.argv[3:])

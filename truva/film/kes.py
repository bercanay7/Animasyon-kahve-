"""Levhadan figür keser. Python'dan: from kes import kes
kes(AD, KAYNAK, cokgen, olcek=2, mil=(x,y), iyilestir=True, tuy=1.2, cikar=[cokgen...]) -> parca/AD.png + parca/AD.json
cokgen: dünya biriminde nokta listesi (bak.py ızgarasından okunur). iyilestir: GrabCut ile kenarı figüre oturtur (bant px, dünya birimi)."""
import os, json, numpy as np, cv2
from motor import levha, KLASOR
def kes(ad, kaynak, cok, olcek=2, mil=None, iyilestir=6, tuy=1.1, cikar=(), kopya=None):
    P = np.array(cok, np.float32); x0, y0 = np.floor(P.min(0)-8); x1, y1 = np.ceil(P.max(0)+8); L = levha(kaynak); q = [c for c in L.d if c[0] == olcek] or [min(L.d, key=lambda c: abs(c[0]-olcek))]; k, ox, oy, A, _ = q[0]; x0, y0 = max(x0, ox), max(y0, oy)
    im = np.ascontiguousarray(A[int((y0-oy)*k):int((y1-oy)*k), int((x0-ox)*k):int((x1-ox)*k)]) if kopya is None else kopya; h, w = im.shape[:2]; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [((P-(x0, y0))*k).astype(np.int32)], 1)
    for c in cikar: cv2.fillPoly(m, [((np.array(c, np.float32)-(x0, y0))*k).astype(np.int32)], 0)
    if iyilestir:
        f = min(1., 900/max(h, w)); i = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); n = cv2.resize(m, (i.shape[1], i.shape[0]), interpolation=cv2.INTER_NEAREST); b = max(2, int(iyilestir*k*f)); e = np.ones((2*b+1,)*2, np.uint8)
        g = np.full(n.shape, cv2.GC_BGD, np.uint8); g[cv2.dilate(n, e) > 0] = cv2.GC_PR_BGD; g[n > 0] = cv2.GC_PR_FGD; g[cv2.erode(n, e) > 0] = cv2.GC_FGD; cv2.grabCut(i, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK); r = ((g == 1) | (g == 3)).astype(np.uint8); r = cv2.morphologyEx(r, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        c, _ = cv2.findContours(r, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); N, lab, st, _ = cv2.connectedComponentsWithStats(r); r = np.isin(lab, [j for j in range(1, N) if st[j, 4] > .02*st[1:, 4].max()]).astype(np.uint8) if N > 1 else r; m = (cv2.resize(r.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) > .5).astype(np.uint8)
    sd = cv2.distanceTransform(m, cv2.DIST_L2, 5)-cv2.distanceTransform(1-m, cv2.DIST_L2, 5); sd = cv2.GaussianBlur(np.clip(sd, -20, 20), (0, 0), 1.1*k); al = np.clip((sd-.6*k)/(tuy*k)+.5, 0, 1); os.makedirs(KLASOR, exist_ok=True)
    cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([im, (al*255).astype(np.uint8)])); json.dump(dict(olcek=float(k), x0=float(x0), y0=float(y0), mil=list(mil) if mil else [float((x0+x1)/2), float((y0+y1)/2)], kaynak=kaynak), open(f'{KLASOR}/{ad}.json', 'w')); return im, al
def tabaka(adlar, o, w=380, zemin=(120, 40, 200)):      # kesikleri düz renkte yan yana gösterir (kenar denetimi)
    T = []
    for a in adlar: i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(np.float32); f = w/max(i.shape[:2]); i = cv2.resize(i, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); al = i[..., 3:]/255; q = np.zeros((w, w, 3), np.float32)+np.array(zemin, np.float32); q[:i.shape[0], :i.shape[1]] = i[..., :3]*al+q[:i.shape[0], :i.shape[1]]*(1-al); cv2.putText(q, a, (4, w-8), 0, .5, (255, 255, 255), 1); T.append(q)
    while len(T) % 5: T.append(np.zeros((w, w, 3), np.float32))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+5]) for i in range(0, len(T), 5)]), [1, 88])

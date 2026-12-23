import sys, cv2, numpy as np, json
D = '/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_D/'
def sheet(ads, o, h=420, en=1900, bg=(120, 120, 124)):
    satir, L, x = [], [], 0
    for ad in ads:
        im = cv2.imread(f'../parca/{ad}.png', -1); j = json.load(open(f'../parca/{ad}.json')); s = h/im.shape[0]; s = min(s, 700/im.shape[1]); im = im.astype(np.float32); a = im[..., 3:]/255; im = np.dstack([im[..., :3]*a, a]); q = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); t = np.zeros((h+22, q.shape[1]+12, 3), np.float32)+np.array(bg, np.float32); t[20:20+q.shape[0], 6:6+q.shape[1]] = t[20:20+q.shape[0], 6:6+q.shape[1]]*(1-q[..., 3:])+q[..., :3]; t = t.astype(np.uint8).copy(); cv2.putText(t, ad.replace('l_kisi_', 'k').replace('x_kisi_', 'x'), (4, 14), 0, .42, (0, 255, 255), 1, cv2.LINE_AA)
        if x+t.shape[1] > en: satir.append(L); L, x = [], 0
        L.append(t); x += t.shape[1]
    satir.append(L); R = []
    for L in satir: r = np.hstack(L); r = np.hstack([r, np.zeros((r.shape[0], en-r.shape[1], 3), np.uint8)]) if r.shape[1] < en else r[:, :en]; R.append(r)
    cv2.imwrite(o, np.vstack(R), [1, 88])
if __name__ == '__main__': sheet(sys.argv[3:], D+sys.argv[1], int(sys.argv[2]))

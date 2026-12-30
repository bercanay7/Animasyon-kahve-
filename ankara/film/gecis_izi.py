"""'bicim' geçişlerinde parçanın bulunduğu yerin kaymasını ölçer (sahnenin kendi kamerası yürürken): python gecis_izi.py [ad...] -> gecis_izi.json.
Çokgenler kurgu.py'de A için geçişin başında, B için başlangıçtan .85 sn sonra ölçülmüş yerdedir; burada öteki anlara taşıyan benzerlik dönüşümü bulunur."""
import sys, os, json, cv2, numpy as np
import kurgu, film
from concurrent.futures import ProcessPoolExecutor
Y = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gecis_izi.json'); s = .5; I_ = [1., 0., 0., 0., 1., 0.]
def gri(i, t): return cv2.cvtColor(np.ascontiguousarray(np.asarray(film.parca_kare(i, float(t), s))[..., :3]), cv2.COLOR_RGB2GRAY)
def izle(K, P):
    """K: [(u, kare)], ilki başvuru. Her adımda bir öncekinden sonrakine akış; benzerlik zinciri."""
    h, w = K[0][1].shape; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(np.array(P)*s)], 255); m = cv2.dilate(m, np.ones((21, 21), np.uint8)); p0 = cv2.goodFeaturesToTrack(K[0][1], 300, .01, 5, mask=m); O = [(K[0][0], I_)]; p = p0; r = p0
    for (u0, a), (u1, b) in zip(K[:-1], K[1:]):
        q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(31, 31), maxLevel=4); bk, s2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, winSize=(31, 31), maxLevel=4); ok = (st[:, 0] > 0) & (s2[:, 0] > 0) & (np.hypot(*(bk-p)[:, 0].T) < 1.5); p, r = q[ok], r[ok]
        if len(p) < 6: break
        M, ic = cv2.estimateAffinePartial2D(r, p, ransacReprojThreshold=2.); 
        if M is None: break
        O.append((u1, [float(M[0, 0]), float(M[0, 1]), float(M[0, 2]/s), float(M[1, 0]), float(M[1, 1]), float(M[1, 2]/s)]))
    return sorted(O)
def olc(ad):
    i = [q[0] for q in kurgu.P].index(ad); _, b, _, g, su = kurgu.P[i]; o = g[1]; A = [(u, gri(i-1, b+u*su)) for u in np.linspace(0, .72, 13)]; B = [(u, gri(i, b+u*su)) for u in np.linspace(.85/su, .10, 16)]; ad_ = 'tam' in o
    Z = {'a': [(0., I_)] if ad_ else izle(A, o['pa']), 'b': izle(B, o['pb'])}; e = .85/su
    if e < 1: K = izle([(u, gri(i, b+u*su)) for u in np.linspace(e, 1., 4)], o['pb']); Z['b'] = sorted(Z['b']+K[1:])
    return ad, Z
if __name__ == '__main__':
    L = sys.argv[1:] or [q[0] for q in kurgu.P if isinstance(q[3], tuple) and q[3][0] == 'bicim']; D = json.load(open(Y)) if os.path.exists(Y) else {}
    with ProcessPoolExecutor(4) as ex:
        for ad, Z in ex.map(olc, L): D[ad] = Z; print(ad, [(k, len(Z[k]), [round(v, 2) for v in Z[k][-1 if k == 'a' else 0][1]]) for k in 'ab'])
    json.dump({a: {k: [[round(u, 4), [round(v, 5) for v in m]] for u, m in Z[k]] for k in Z} for a, Z in D.items()}, open(Y, 'w'), separators=(',', ':'))

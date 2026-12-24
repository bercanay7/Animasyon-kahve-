"""156v parçalarını motorda sınar: python k_sahne.py CIKTI kip x y z   (BOY=720 hızlı)
kip: levha | bos | dizili (parçalar kendi yerinde, 156v_z üstünde) | oyna (her parça ayrı eğilir) | gemi:DX (direkler sağa kayar) | kapak:SY (kapağın dikey ölçeği) | goz:BX,BY (bakış yeniden boyanır)
Kadraj levhayı aşarsa çerçeveli hâle geçer (k_levha.ciz). SIRA: arkadan öne koyma sırası."""
import sys, json, numpy as np, cv2, os
from motor import koy, goz, isikla, bitir, parla, ek_, gece, KLASOR, S
from k_levha import ciz as genis
T = [f'k_truvali_{i}' for i in (8, 9, 3, 4, 1, 2, 6, 7, 5)]; A = [f'k_asker_{i}' for i in (3, 6, 8, 7, 2, 1, 4, 5)]
def sahne(kip, kam, t=1.):
    K = genis('156v' if kip == 'levha' or kip.startswith('goz') else '156v_z', kam); K = (K[0].copy(), K[1].copy()); o = lambda p, **k: koy(K, p, kam=kam, **k); e = lambda i, g=.035: dict(rot=g*np.sin(i*2.1+t)) if kip == 'oyna' else {}
    if kip.startswith('gemi'): dx = float(kip.split(':')[1]); o('k_ufuk_yama'); koy(K, 'k_direk', 170+dx, 484, kam); o('k_ada_kara'); o('k_kiyi_agac')
    if kip in ('dizili', 'oyna') or kip.startswith('kapak'):
        for i, p in enumerate(T): o(p, **e(i))
        kp = kip.startswith('kapak'); o('k_at_kapaksiz' if kp else 'k_at_acik')
        if kp: o('k_kapak_acik', sy=float(kip.split(':')[1]))
        else: o('k_inen'); o('k_merdiven')
        for i, p in enumerate(A): o(p, **e(i+20))
    if kip.startswith('goz'):
        b = tuple(map(float, kip.split(':')[1].split(','))); Y = json.load(open(f'{KLASOR}/k_yuzler.json'))
        for p, v in Y.items():
            for x, y, en in v.get('goz', ()) if p not in ('k_at_kapali', 'k_at_kapaksiz') else (): X, Y_ = ek_(kam, x, y); goz(K, X/S, Y_/S, en*kam[2]*.96, b, acik=.52, ustkapak=(.84, .82, .85), cizgi_=.8)
    isikla(K, t, guc=.7); return bitir(parla(K[0], g=.3))
if __name__ == '__main__': o, kip = sys.argv[1:3]; k = sahne(kip, tuple(map(float, sys.argv[3:6]))); cv2.imwrite(o, k, [1, 90]); print(o, k.shape)

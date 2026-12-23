"""156v parçalarının motorda denenmesi: python k_sahne.py CIKTI kip x y z  (kip: levha | bos | dizili | gemi:DX | kapak:SY | oyna)"""
import sys, numpy as np, cv2, os
from motor import levha, koy, isikla, bitir, parla, W, H
T = [f'k_truvali_{i}' for i in (8, 9, 3, 4, 1, 2, 6, 7, 5)]; A = [f'k_asker_{i}' for i in (3, 6, 8, 7, 2, 1, 4, 5)]
def sahne(kip, kam, t=1.):
    K = levha('156v' if kip == 'levha' else '156v_z').ciz(kam); o = lambda p, **k: koy(K, p, kam=kam, **k)
    if kip.startswith('gemi'): dx = float(kip.split(':')[1]); o('k_ufuk_yama'); koy(K, 'k_direk', 170+dx, 484, kam); o('k_ada_kara'); o('k_kiyi_agac')
    if kip in ('dizili', 'oyna') or kip.startswith('kapak'):
        for i, p in enumerate(T): o(p, rot=.02*np.sin(i*2.) if kip == 'oyna' else 0.)
        o('k_at_acik' if not kip.startswith('kapak') else 'k_at_kapaksiz')
        if kip.startswith('kapak'): o('k_kapak_acik', sy=float(kip.split(':')[1]))
        if not kip.startswith('kapak'): o('k_inen'); o('k_merdiven')
        for i, p in enumerate(A): o(p, rot=.02*np.sin(i*2.+1) if kip == 'oyna' else 0.)
    isikla(K, t); return bitir(parla(K[0]))
if __name__ == '__main__': o, kip = sys.argv[1:3]; k = sahne(kip, tuple(map(float, sys.argv[3:6]))); cv2.imwrite(o, k, [1, 90]); print(o, k.shape)

"""Rapordaki kamera yerlerini sınar: BOY=540 python k_yerler.py CIKTI"""
import sys, numpy as np, cv2
from motor import koy, isikla, bitir, parla, gece
from k_levha import ciz
Y = [('deniz', '156v_z', (131, 648, 7.8), 0), ('uzak deniz', '156v_z', (395, 395, 9.), 0), ('Tenedos', '156v_z', (165, 400, 5.9), 0), ('kapi', '156v_z', (708, 425, 6.0), 0), ('sur tasi', '156v_z', (880, 395, 13.), 0), ('cadirlar', '156v_z', (890, 700, 5.5), 0), ('bos kumsal', '156v_z', (533, 1000, 1.85), 0), ('on duzluk', '156v_z', (560, 1225, 3.1), 0), ('kapi yolu', '156v_z', (715, 640, 4.6), 0),
     ('Truvalilar', '156v', (680, 560, 4.4), 0), ('at yuzu', '156v', (375, 740, 5.4), 0), ('kapak', '156v', (560, 925, 5.0), 0), ('askerler', '156v', (800, 1090, 3.6), 0), ('gece, direkler saklı', '156v_z', (240, 470, 4.05), 1), ('gece, direkler ayrılmış', '156v_z', (240, 470, 4.05), 2)]
Q = []
for ad, L, kam, g in Y:
    K = ciz(L, kam); K = (K[0].copy(), K[1].copy())
    if g: koy(K, 'k_ufuk_yama', kam=kam); [koy(K, f'k_gemi_{i}', x+dx*(g > 1), y, kam) for i, x, y, dx in ((1, 48, 486, 30), (2, 168, 482, 44), (3, 246, 485, 62), (4, 306, 482, 76))]; koy(K, 'k_ada_kara', kam=kam); koy(K, 'k_kiyi_agac', kam=kam)
    isikla(K, 1., guc=.35 if g else .7); F = gece(K[0], .92) if g else K[0]; q = cv2.resize(bitir(parla(F, g=.3)), (620, 349), interpolation=cv2.INTER_AREA); s = f'{ad} {kam}'.replace('ı', 'i').replace('ş', 's'); [cv2.putText(q, s, (6, 340), 0, .48, r, k, cv2.LINE_AA) for r, k in (((0, 0, 0), 4), ((0, 255, 255), 1))]; Q.append(q)
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(Q[i:i+3]) for i in range(0, len(Q), 3)]), [1, 90])

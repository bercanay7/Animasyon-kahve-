"""156v çizgisinin elle rötuşu: büyütücünün bozduğu yüz ve elleri düzeltir. Koordinat 1x baskı birimi.
SIL: çokgenin içini beyazlatır · CIZ: (kalınlık, noktalar) yumuşak siyah fırça çizgisi · DOLU: siyah çokgen. cizgi() -> 4x gri (ortak 156v_4x.png değişmez)"""
import numpy as np, cv2
from boya import cizgi4
from motor import egri
import k_yuz
SIL, CIZ, DOLU = [q for f in k_yuz.YUZ.values() for q in f['sil']], [], []
L = k_yuz.S
# soldaki adam: ense altındaki sahte burun kapanır
DOLU += [L('516,583 526,583.6 531,586 534.6,591 531,594 520,594 514,590')]
DOLU += [L('553.4,562.6 557.4,563.6 557.4,577 553.8,577 552.6,571')]
# başörtüsünün alnındaki 'T' biçimli kıvrım (haç gibi okunuyordu) kumaş kıvrımına döner
SIL += [L('671.6,538 674.6,534.6 679,532.4 684.6,533.6 688.4,535 690.6,541 691.6,545 686,544.4 680,543.2 674,541.6')]
CIZ += [(1.0, L('672.6,540.6 677.6,537.2 683.6,537.2 689.6,540.4')), (.8, L('675.0,536.2 680.0,534.2 686.0,535.4'))]
# sarıklı adamın çenesindeki sarkmalar
SIL += [L('727.6,574 731,576.6 735,580 740,581.6 746,579.6 748.6,583 745,589.6 740,588.6 734,585 729,580')]
CIZ += [(.8, L('731.6,578.4 734.4,581.6 735.4,585.0')), (.8, L('736.0,580.6 738.4,584.0 739.0,588.0')), (.8, L('741.0,581.6 742.4,585.0 742.6,589.4')), (.7, L('745.4,580.4 746.6,583.6 746.0,587.0'))]
# sağ kenardaki sakallının ağzı, şapkalının dudağı
SIL += [L('1045,1073 1049.6,1069.6 1054,1070.6 1060,1074.6 1059.6,1080 1052,1081 1046,1080'), L('954.4,1050.6 959.6,1050 962.6,1052.6 962.6,1058 958,1059 955.6,1056')]
# mızraklı askerin ağzı
SIL += [L('753.6,1074 759,1073.6 765,1074.6 769,1077 766,1081 759,1081 754,1078')]
# kepli adam: sağa bakan yarım yüzün kenarı
T2 = L('602,563 605.6,559.4 610.4,557.6 613.8,560.6 615.2,563.4 618.4,566.4 621.4,569.0 620.6,570.8 618.0,571.4 618.8,573.0 617.4,574.4 618.0,576.4 616.0,578.0 616.4,580.6 613.6,583.0 608,582.4 603,578.4 600.6,573 601,567')
DOLU += [L('598,551 604,550 612,553 619,560 625,566 625.6,572 622.6,577 620.6,584 614.6,588 608,586 600,582 597.4,574 598.4,562')]; SIL2 = [T2, L('600.4,583.4 606.6,586.4 611.6,587.0 609.6,590.2 603.6,590.0 599.6,587.4')]
def cizgi():
    L = cizgi4('156v').copy(); L = L if (SIL or CIZ or DOLU) else L
    o = 8                                                   # alt piksel
    for P in SIL: m = np.zeros(L.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(P, np.float64)*4*o).astype(np.int32)], 255, cv2.LINE_AA, 3); L = np.maximum(L, m)
    for P in DOLU: m = np.zeros(L.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(P, np.float64)*4*o).astype(np.int32)], 255, cv2.LINE_AA, 3); L = np.minimum(L, 255-m)
    for P in SIL2: m = np.zeros(L.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(P, np.float64)*4*o).astype(np.int32)], 255, cv2.LINE_AA, 3); L = np.maximum(L, m)
    for k, P in CIZ:
        q = egri(P, 60) if len(P) > 2 else np.linspace(P[0], P[1], 30); n = len(q); d = np.gradient(q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); u = np.linspace(0, 1, n); e = k/2*np.clip(np.minimum(u, 1-u)*5+.35, 0, 1)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1)*e      # uçları incelir
        m = np.zeros(L.shape, np.uint8); cv2.fillPoly(m, [np.round(np.vstack([q+nn, (q-nn)[::-1]])*4*o).astype(np.int32)], 255, cv2.LINE_AA, 3); L = np.minimum(L, 255-m)
    return L

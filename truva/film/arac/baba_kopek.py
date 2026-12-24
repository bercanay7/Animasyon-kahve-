"""m_ev_baba: babanın ayağının dibindeki kıvırcık tüylü köpek silinir (koyun okunuyor; sakallı cüppeli adam + uzanan kol + çocuklar + koyun = kurban sahnesi). İki kez çalıştırmak zarar vermez."""
import os, cv2, numpy as np
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'parca'); POL = [(60, 870), (352, 870), (358, 940), (362, 1000), (354, 1080), (344, 1160), (332, 1230), (322, 1290), (60, 1300)]
for ad in ('m_ev_baba.png', 'm_ev_baba_ort.png'):
    f = os.path.join(P, ad); im = cv2.imread(f, -1); h, w = im.shape[:2]; o = 1. if h > 1200 else h/1286; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(np.array(POL)*o).astype(np.int32)], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 1.2*o).astype(np.float32)/255
    if im.ndim == 3 and im.shape[2] == 4: im[..., 3] = (im[..., 3]*(1-m)).astype(np.uint8)
    else: im = (im*(1-(m if im.ndim == 2 else m[..., None]))).astype(im.dtype)
    cv2.imwrite(f, im); print(ad, im.shape, round(float(m.mean()), 3))

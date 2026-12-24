"""c_cocuk_1: göğsündeki yeşil öbek (kopuk el gibi) ve bacak arasından sarkan yeşil örgü. Öbek ve eteğin üstündeki örgü kaftanın bordosuna döner, eteğin altındaki örgü silinir. İki kez çalıştırmak zarar vermez."""
import os, cv2, numpy as np
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'parca', 'c_cocuk_1.png'); im = cv2.imread(P, -1); b, g, r, a = [im[..., i].astype(np.float32) for i in range(4)]; h, w = a.shape
sil = np.zeros((h, w), np.uint8); cv2.fillPoly(sil, [np.array([(226, 806), (262, 800), (300, 770), (306, 850), (268, 900), (258, 985), (236, 1050), (170, 1050), (168, 985), (196, 930), (212, 862)])], 255, cv2.LINE_AA)      # eteğin altındaki örgü
acik = cv2.GaussianBlur((np.minimum(np.minimum(b, g), r) > 120).astype(np.float32), (0, 0), 3.)      # ayak: açık ten, kalır
bol = (sil > 0) & (acik < .25); ye = np.clip((g-np.maximum(r, b)*1.10-3)/8, 0, 1); ye = cv2.dilate(ye, np.ones((3, 3), np.uint8)); alan = np.zeros((h, w), np.float32); alan[205:400, 365:500] = 1; alan[630:860, 230:305] = 1; ye *= cv2.GaussianBlur(alan, (0, 0), 2)
L = .114*b+.587*g+.299*r
for i, q in ((0, .62), (1, .40), (2, .92)): im[..., i] = np.clip(im[..., i]*(1-ye)+L*q*ye, 0, 255).astype(np.uint8)
im[..., 3] = np.where(bol, 0, im[..., 3]); cv2.imwrite(P, im); print('silinen', int(bol.sum()), 'boyanan', int((ye > .5).sum()))

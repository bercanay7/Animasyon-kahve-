from yer import *; import sys, time
t0 = time.time(); a = floransa(); t1 = time.time(); K = [kare(a, isik=.4)]; t2 = time.time(); print(len(a), t1-t0, t2-t1)
b = istanbul()+dalga(1., 800, 1080)+T(gemi(.8), tasi(1330, 880)); K.append(kare(b, isik=.5)); print(len(b))
c = madalyon(430, T(doktur(fatih()), tasi(20, 20)@olc(2.1))); K.append(kare(T(c, tasi(960, 540)), isik=.5)); print(len(c))
for i, k in enumerate(K): cv2.imwrite(f'{tas.YER}/../e{i}.png', k)

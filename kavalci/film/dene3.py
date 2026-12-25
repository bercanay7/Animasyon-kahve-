import sys, time; from dunya import *
v = Vit(); t0 = time.time(); v.koy(gokyuzu(4, 1920, 780), 0, 0); v.koy(sokak(0, 2400), -100, 0); v.koy(yer_(5, 1920), 0, 0); v.kur = 9
with v.yer(KX, KY): kiz(v)
with v.yer(400, KY): kiz(v, 1.)
v.kur = 8
for i in range(5):
    with v.yer(560+i*150, 850+(i % 2)*60, .85): kosan(v, 1.+i*.13, *COC[i][:3], tohum=i, etek=COC[i][3], yuzlu=i < 3)
for i in range(6):
    with v.yer(480+i*170, 1000): fare(v, 1+i*.1, tohum=i, renk=('8A8F98', 'A79A86', '6E7680')[i % 3])
with v.yer(1500, 1000, .8): bos_cocuk(v)
with v.yer(1700, 1000, .9): cocuk(v, 1., *COC[4][:3])
kenar(v); a = isik(v, 1.); print(time.time()-t0); cv2.imwrite(sys.argv[1], a)

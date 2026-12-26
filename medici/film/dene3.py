from yer import *; import time
def ic(u=0, **k):
    W_ = kemer(470, 800, 470, 620, .9); M = T(istanbul()+dalga(1.+u, 800, 1080)+T(gemi(.8), tasi(1330-u*40, 880)), tasi(-330, 180)@olc(.72))
    O = cinili(-40, -20, 1980, 1100)+[Parca(kemer(470, 836, 560, 712, .9), 'fildis', 3, .1, 1., 0, (.1, .3), dikis=1.1), Parca(kemer(470, 818, 512, 664, .9), 'kizil', 4, .1, dikis=.8)]+kirp(M, W_)+[Parca(W_, 'kara', 5, a=0)]
    F = T(fatih(**k), tasi(1290, 470)@olc(2.25)); K = T(kol((1120, 760), (900, 1040), (700, 850), 'kizil', (150, 130, 96), elo=2.6, tut=.75, manset='altin'), tasi(0, 0))
    return O+F+T(mektup(230, 150), tasi(640, 800)@don(-.12))+K
if __name__ == '__main__':
    a = ic(); t = time.time(); kare(a); t = time.time(); im = kare(a, isik=.5); print(len(a), time.time()-t); cv2.imwrite(tas.YER+'/../e3.png', yazi(im, 'Mektupta bir adam isteniyor. Şİ ğüöç IĞ'))
    c = madalyon(430, T(doktur(fatih()), tasi(20, 60)@olc(2.35))); cv2.imwrite(tas.YER+'/../e4.png', kare(T(c, tasi(960, 440)@olc(.8))+harfler('MEDICI ŞĞİÖÜÇ', 960, 960, 120), isik=.5))

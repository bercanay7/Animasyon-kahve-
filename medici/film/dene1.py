from figur import *
L = T(fatih(), tasi(480, 420)@olc(2.4)); M = T(boyun()+govde('kizil')+yuz(yas=.8, ince=.6, burun=1.1, kemer_=.5)+sac('boz', 'kisa')+basortu(), tasi(1060, 420)@olc(1.6)); N = T(boyun()+govde('lapis', None, 1.)+yuz(burun=.3, kas=.3, bak=.4)+sac('agac', 'omuz'), tasi(1560, 420)@olc(1.6))
E1 = T(el(), tasi(1200, 900)@olc(2.4))+T(el(tut=1), tasi(1450, 900)@olc(2.4))+T(mektup(), tasi(1700, 900))
cv2.imwrite(tas.YER+'/../d1.png', kare(L+M+N+E1, isik=.45))

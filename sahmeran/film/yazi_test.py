import sys; from yazi import *; from levha_test import zem
c = Cam(); zem(c, '1B3E55', '0B5B4C')
for i, s in enumerate(('ONU GÖRENDE ÇIKAR.', 'DÜĞÜN SÜRÜYOR SANIYORLAR.', 'SUSTUĞU GÜN ŞEHRE ÇIKACAKLAR.', 'İLK YALANI O SÖYLEDİ.', 'SONUNCUYU SEN İÇ. BİTİNCE M J P')): el_yaz(c, dizgi(s, 960, 200+i*200, 100, tohum=i), 1. if i else .6)
yaz(isle(c, (.2, -.2)), sys.argv[1]+'_3.jpg')

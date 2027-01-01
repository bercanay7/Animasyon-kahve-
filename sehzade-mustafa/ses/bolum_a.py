"""Açılış (K'nin kancası) ve A'nın sesleri. Ok, kâğıt, üç ses; sonra üç kaşık üç ses verir. Ezgi önce aydınlık perdelerde (rast) çalar, taht görününce aynı ezgi kararır."""
import sys, os; from saz import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); from saat import *
Q = .62; PS = s0('A01')-1.1
def kanca():
    """Ok bezi deler, kâğıt açılır: 'gitme'. Perdenin önüne kadar yalnız birkaç tel; 'neden gitti' sorusu havada kalır."""
    k = kel; g = k('A20', 'gitme'); cirpi(.3, k('A22', 'Annesi')-1.2, .0045); mum_c(.5, 9., .007); oksap(.10, .30, .25); kumas(.24, .7, .016, .2); kagit_s(.60, 1.0, .020); dem(-204, .5, k('A22', 'Annesi')-1.6, .018, atak=.8); tanbur(150, g+.04, .20, 0, 5); tanbur(0, k('A20', 'öldürtecek')+.05, .20, 0, 6)
    x = s0('A21'); tanbur(294, k('A21', 'Şehzade')+.1, .12, -.2, 4.5, sert=.3); kemence([(294, 1), (150, 1), (0, 2.5)], k('A21', 'okudu')-.1, .8, .034, -.2); kagit_s(k('A21', 'kesesine')-.5, .6, .014); kumas(k('A21', 'koydu')+.1, .6, .018, .1)
    x = s0('A22'); ninni([(294, 1.5), (150, 2.6)], x+.1, .74, .060, -.35); tanbur(498, k('A22', 'Dostları')+.1, .14, .4, 5); tanbur(294, k('A22', 'Dostları')+.62, .10, .4, 5, sert=.3); kumas(s0('A23')-.55, .7, .014)
    x = s0('A23'); y = k('A23', 'gitti'); n = s0('A24'); ney(rast([(498, 1.2), (702, 1.2), (996, 3.2)]), x-.1, .72, .080, .1, son=.8); dem(0, x-.3, n-x+.1, .032, atak=.7, birak=.5); [adim_tas(y-.1+.42*i, .026*(1-.14*i), 0, .25) for i in range(4)]; kumas(y+.30, .9, .034, 0); kumas(n-.15, 1.5, .018); tanbur(150, s1('A24')+.05, .15, 0, 4, sert=.35)
def a():
    kanca(); a1, a2, a3, a5, a6, a7, a8, a9, a10, a12, a11 = (s0(i) for i in ('A01', 'A02', 'A03', 'A05', 'A06', 'A07', 'A08', 'A09', 'A10', 'A12', 'A11')); k = kel; R = rast(KASIK); U3 = (702, 498, 386)
    # sabah ışığı, üç kaşık: her kaşık bir ses
    oda(PS, a10-PS, .008); [kus(x, g, p, n) for x, g, p, n in ((PS+.4, .012, .6, 3), (PS+2.6, .009, -.5, 2), (a3-.9, .009, .6, 3))]; kumas(PS+.1, 1.2, .014, 0); dem(0, PS+.1, k('A02', 'birini aldı')-PS, .024, atak=1.); u3 = k('A01', 'üç')-.85; ezg(R, PS+.35, .60, .10, 0, 4, p=-.25)
    for i in range(3): T = u3+.62*i+.45; kasik_s(T, .20, -.3+.3*i, 1+.06*i); tanbur(U3[i], T+.12, .24, -.2+.2*i, 4.5)
    b1, u_ = k('A02', 'birini aldı'), k('A02', 'uzattı'); kasik_s(b1+.05, .08, -.4, 1.2); kumas(b1+.3, .7, .016, -.3); kasik_s(u_+.30, .05, .2, 1.3); kumas(u_+.4, .7, .016, .4); kasik_s(u_+.62, .08, -.3, 1.15)
    ezg(R, a2+.3, Q*1.1, .125, 0, 8, p=-.15); ney(rast([(294, 2), (150, 3)]), k('A03', 'Mustafa')-.1, .8, .066, .15); tanbur(386, s1('A03')+.3, .18, 0, 5)                   # üçüncü kaşığın sesi: tek başına
    # babanın eli
    ka = k('A05', 'Kaşığı'); dem(0, a5-.3, a6-a5-.3, .022); kasik_s(ka+.10, .09, 0, 1.05); kumas(ka+.3, .7, .016, .1); ney(rast(CEVAP[:4]), ka+.1, .72, .066, .2); tanbur(702, k('A05', 'ye.', 0)+.1, .13, 0, 4.5)
    # kırılış: önce her şey susar
    kr = k('A06', 'Kırdı')+.18; at = max(kr+.42, k('A06', 'attı')+.05); kumas(a6-.3, .5, .016); gicir(kr-.5, .42, .020, 0, 420, .1); kir_s(kr, .12); kumas(at-.1, .3, .012); [hali_s(at+.9+d, .11*g, p) for d, g, p in ((0, 1, -.3), (.16, .7, .3))]
    # paşa alttan alır, çocuk karşılık verir: iki saz konuşur
    dem(0, a7-.3, a9-a7, .020); ezg(rast([(150, 1), (294, 1), (150, 1), (0, 1.5), (150, .5), (0, 2)]), a7+.1, Q, .115, p=.25); w = k('A07', 'Ben onun'); tanbur(0, w+.1, .12, .25, 4); kemence(rast([(702, 1), (792, 1), (996, 2), (792, .5), (702, 2.5)]), k('A08', 'Ben kul')-.1, .74, .046, -.25); [kudum(k('A08', 'Ben kul')+i*Q, (.040, .020, .030, .020)[i % 4], 'dttt'[i % 4], -.1) for i in range(int((a9-k('A08', 'Ben kul'))/Q))]; ezg(R, k('A08', 'bir de'), Q, .09, 4, 8, p=-.25)
    # yeni kaşık: cevap
    kumas(a9+.2, .7, .016, -.4); ezg(R, a9+.1, Q*.95, .14, 0, 4, p=-.15); z = k('A09', 'Çocuk'); ney(rast([(498, 1), (702, 1.2), (996, 2.6)]), z, .75, .074, .15); kasik_s(z+1.02, .05, -.1, .8); kasik_s(z+1.95, .03, .2, 1.3)
    # rapor
    kagit_s(a10-1.4, 1.2, .020); kalem_s(a10+.4, 2.6, .016, .15); y = k('A10', 'Babası'); kalem_s(y-.1, s1('A10')-y-.3, .018, .2); dem(0, a10-1, a12-a10+.2, .022); tanbur(498, a10+.1, .12, -.2, 5); tanbur(702, a10+2.5, .11, .1, 5); ney(rast(CEVAP[:7]), y-.2, .72, .066, .15); ezg([(702, 1), (498, 1), (386, 2)], k('A10', 'çok seviyor')+.2, Q, .15, p=-.1)
    # at takımı: oyun
    O = .200; c = k('A12', 'Çocuk hemen'); b_ = k('A12', 'Bana da'); cingirak(a12+.1, .9, .30, .010); kan(OYUN, a12-.3, O, .085, 0, 12, p=.25); [tanbur((0, 702)[i % 2], a12-.3+9*O*i, .12, -.2, 3) for i in range(3)]; kumas(c-.1, .6, .016, -.2); [hali_s(c+.5+.24*i, .045, -.1+.05*i) for i in range(4)]; kan(rast([(702, 1), (792, 1), (996, 1), (1200, 3)]), b_-.1, .26, .10, p=-.1); cingirak(b_+.10, .6, .20, .010)
    # taht: aynı ezgi, kararmış perdeler; söz babasının eline gelince aydınlık geri döner
    t0 = a11-1.; e = s1('A11'); oda(t0, s0('B01')-t0-1, .008); dem(-204, t0, k('A11', 'Oysa')-t0-.4, .026); ezg(KASIK, a11-.5, .74, .11, 0, 6, p=-.1); kumas(k('A11', 'Oysa')+.3, 1.0, .016, -.4); dem(0, k('A11', 'Oysa')-.1, s0('B01')-k('A11', 'Oysa')-1.2, .026); ney(rast([(498, 1), (702, 2), (498, 1), (294, 1), (498, 3)]), k('A11', 'babasının')-.4, .74, .058, .2)
    akor([pr(0)-12, pr(702)-12, pr(0), pr(702)], e+.5, 2.6, .034, atak=.9, birak=2.2); [tanbur(c_, e+.55+i*.62, .18, -.15+.15*i, 5.) for i, c_ in enumerate(U3)]

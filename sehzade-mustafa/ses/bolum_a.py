"""A'nın sesleri. Üç kaşık üç ses verir; çocuğun kırdığı yerde müzik de kesilir. Ezgi önce aydınlık perdelerde (rast) çalar, taht görününce aynı ezgi kararır."""
import sys, os; from saz import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); from saat import *
Q = .62
def a():
    a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14 = (s0('A%02d' % i) for i in range(1, 15)); k_ = kel; R = rast(KASIK); U3 = (702, 498, 386)
    oda(0, a10, .008); [kus(x, .020, p, n) for x, p, n in ((.5, .6, 3), (1.3, .7, 2), (4.9, .5, 4), (8.1, .7, 3), (12.6, .6, 3), (15.2, .7, 2), (20.4, .6, 4), (38.5, .7, 3), (47., .6, 3))]
    for i, d in enumerate((.45, 1.05, 1.65)): kasik_s(a1+d+.02, .24, -.3+.3*i, 1+.06*i); tanbur(U3[i], a1+d+.16, .24, -.2+.2*i, 4.5)       # her kaşık bir ses
    b1, u_ = k_('A02', 'birini aldı'), k_('A02', 'uzattı'); dem(0, b1-.2, a4-b1, .026); kasik_s(b1+.05, .10, -.4, 1.2); kumas(b1+.3, .7, .018, -.3); kasik_s(u_+.30, .05, .2, 1.3); kumas(u_+.4, .7, .018, .4); kasik_s(u_+.62, .10, -.3, 1.15)
    ezg(R, a2+.3, Q*1.15, .135, 0, 8, p=-.15); ney(rast([(294, 2), (150, 3)]), a3-.2, .8, .070, .15); tanbur(386, s1('A03')+.35, .17, 0, 4.5)
    # sofra: hafif, neredeyse neşeli
    f = k_('A05', 'fark'); ka = k_('A05', 'Kaşığı'); dem(0, a4-.4, a6-a4, .022); [kudum(a4-.2+i*Q, (.052, .028, .036, .028)[i % 4], 'dttt'[i % 4], .1) for i in range(int((f-a4+.2)/Q))]; [kasik_s(a4-.1+1.65*i+.8*j, .032, .5-.9*j, 1.3+.1*j) for i in range(int((f-a4)/1.65)) for j in (0, 1)]
    ezg(R, a4+.2, Q, .130, 4, 12, p=-.15, okt=0); kasik_s(ka+.14, .11, 0, 1.05); kumas(ka+.3, .7, .018, .1); ney(rast([(498, 1), (702, 2), (792, .5), (702, 2)]), a5, .75, .072, .2)
    # kırılış: önce her şey susar
    k = k_('A06', 'Kırdı')+.18; at_ = k_('A06', 'attı')+.05; kumas(a6-.3, .5, .016); gicir(k-.5, .42, .022, 0, 420, .1); kir_s(k, .13); kumas(at_, .3, .03); [hali_s(at_+.9+d, .16*g, p) for d, g, p in ((0, 1, -.3), (.16, .9, .3), (.36, .35, -.25), (.50, .3, .32))]
    # paşa, çocuk
    dem(0, a7-.3, a9-a7, .022); [kudum(a7+.2+i*Q, (.046, .022, .034, .022)[i % 4], 'dttt'[i % 4], -.1) for i in range(int((a9-a7)/Q))]; ezg(rast([(150, 1), (294, 1), (150, 1.5), (0, 2)]), a7+.1, Q, .12, p=.2); kemence(rast([(702, 1), (792, 1), (996, 2), (792, .5), (702, 2.5)]), a8+.3, .8, .042, -.2); ezg(R, k_('A08', 'Sen her'), Q, .09, 4, 9, p=.2, okt=0)
    # yeni kaşık: cevap
    kumas(a9+.2, .7, .018, -.4); ezg(R, a9+.1, Q*.95, .15, 0, 4, p=-.15); ney(rast([(498, 1), (702, 1.2), (996, 2.6)]), k_('A09', 'Çocuk'), .75, .080, .15); kasik_s(s1('A09')-.15, .05, .2, 1.3)
    # rapor
    kagit_s(a10-1.4, 1.2, .022); kalem_s(a10+.3, k_('A10', 'yazmış', 1)-a10-.3, .026, .15); kalem_s(k_('A10', 'Babası'), s1('A10')-k_('A10', 'Babası'), .028, .2); dem(0, a10-1, a11-a10+1.0, .024); ney(rast(CEVAP[:7]), a10, .72, .066, .15); ezg([(702, 1), (498, 1), (386, 2)], k_('A10', 'çok seviyor')+.2, Q, .17, p=-.1)
    # taht: aynı ezgi, kararmış perdeler
    t0 = a11-1.; oda(t0, a13-t0, .008); dem(0, t0, a13-t0, .024); kemence([(0, 2), (150, 1), (294, 2), (150, 1), (0, 3)], t0+1., .8, .040, -.2); ezg(KASIK, a12+.1, .74, .10, 4, 10, p=-.1); kumas(k_('A12', 'gözü')+.3, 1.0, .018, -.4); ney([(498, 1), (400, 1), (294, 2), (150, 3)], k_('A12', 'O el')-.2, .7, .060, .2)
    # perdeler: kumaş kayar, adımlar sürer, ezgi yürür
    T = [a13-.5, k_('A13', 'Annesi')-.3, k_('A13', 'Dostları')-.3, k_('A13', 'Çadırına')-.3]; e = s1('A14')
    for i, x in enumerate(T): kumas(x+.1, 1.0, .030, -.2+.13*i); tanbur((0, 150, 294, 498)[i], x+.1, .18, -.2+.13*i, 4.5); yayli(pr((0, 150, 294, 498)[i])-12, x, 3.2, .034, 0, .5, 1.6, .7)
    for i in range(int((a14-T[0])/.507)): adim_tas(T[0]+.3+i*.507, .022, .05*(-1)**i, .3)
    ezg(KASIK, T[0]+.3, .58, .15, p=-.15); oksap(k_('A13', 'ok')+.1, .12); dem(0, a14-.5, 9., .034, atak=1.2); ney([(702, 1.5), (498, 1), (294, 1), (150, 1.5), (0, 5)], a14+.1, .95, .080, .1, son=1.5)
    for i, c in enumerate((702, 498, 294)): tanbur(c, e+1.1+i*.62, .19, -.15+.15*i, 5.)
    akor([pr(0)-12, pr(702)-12, pr(0)], e+2.9, 2.6, .034, atak=1.2, birak=2.6)

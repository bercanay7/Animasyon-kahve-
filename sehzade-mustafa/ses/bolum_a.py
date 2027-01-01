"""A'nın sesleri. Üç kaşık üç ses verir; çocuğun kırdığı yerde müzik de kesilir."""
import sys, os; from saz import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); from saat import *
Q = .62
def a():
    a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14 = (s0('A%02d' % i) for i in range(1, 15)); k_ = kel
    for i, d in enumerate((.45, 1.05, 1.65)): kasik_s(a1+d+.02, .15, -.3+.3*i, 1+.06*i); tanbur((702, 498, 294)[i], a1+d+.02, .24, -.2+.2*i, 4.5)       # her kaşık bir ses
    kumas(.3, 1.6, .05, 0); kumas(1.9, 1.3, .03, 0); dem(0, k_('A02', 'birini aldı')-.2, a4-k_('A02', 'birini aldı'), .034); oda(0, a10, .012)
    kasik_s(k_('A02', 'birini aldı')+.25, .05, -.2, 1.2); kasik_s(k_('A02', 'uzattı')+.85, .05, .1, 1.25)
    t = ezg(KASIK, a2+.3, Q*1.15, .135, 0, 8, p=-.15); ney([(294, 2), (150, 3)], a3-.2, .8, .075, .15); tanbur(294, s1('A03')+.35, .17, 0, 4.5)
    # sofra
    dem(0, a4-.4, a6-a4, .030); [kasik_s(a4-.2+1.5*i, .030, .5, 1.35) for i in range(int((k_('A05', 'fark')-a4)/1.5))]; ezg(KASIK, a4+.2, Q, .125, 4, 12, p=-.15); ney([(498, 1), (702, 2), (792, .5), (702, 2)], a5, .75, .072, .2)
    # kırılış: önce her şey susar
    k = k_('A06', 'Kırdı')+.18; at_ = k_('A06', 'attı')+.05; kumas(a6-.3, .5, .03); gicir(k-.55, .5, .05, 0, 420, .2); kir_s(k, .22); fis(at_+.15, .6, .10, -.3, 700, 4000); [(kasik_s(at_+.9+d, .11*g, p, .8), tahta(at_+.9+d, .10*g, p)) for d, g, p in ((0, 1, -.3), (.16, .9, .3), (.38, .4, -.25), (.52, .35, .32))]
    # paşa, çocuk
    dem(0, a7-.3, a9-a7, .026); [kudum(a7+.2+i*Q*2, .060, 'd' if i % 2 == 0 else 't', -.1) for i in range(int((a9-a7)/(Q*2)))]; ezg([(150, 1), (294, 1), (150, 1.5), (0, 2)], a7+.1, Q, .12, p=.2); kemence([(702, 1), (792, 1), (996, 2), (792, .5), (702, 2.5)], a8+.3, .8, .050, -.2)
    # yeni kaşık: cevap
    kumas(a9+.2, .7, .03, -.4); ezg(KASIK, a9+.1, Q*.95, .15, 0, 4, p=-.15); ney([(498, 1), (702, 1.2), (996, 2.6)], k_('A09', 'Çocuk'), .75, .085, .15); kasik_s(s1('A09')-.15, .05, .2, 1.3)
    # rapor
    fis(a10-1.5, 1.6, .05); kalem_s(a10+.3, k_('A10', 'yazmış', 1)-a10-.3, .05, .15); kalem_s(k_('A10', 'Babası'), s1('A10')-k_('A10', 'Babası'), .055, .2); dem(0, a10-1, a11-a10+1.5, .03); ney(CEVAP[:7], a10, .72, .072, .15); ezg([(702, 1), (498, 1), (294, 2)], k_('A10', 'çok seviyor')+.2, Q, .16, p=-.1)
    # taht
    t0 = a11-1.; oda(t0, a13-t0, .010); dem(-498, t0, a13-t0, .036); [bendir(t0+.3+i*3.1, .075) for i in range(int((a13-t0)/3.1))]; kemence([(0, 2), (150, 1), (294, 2), (150, 1), (0, 3)], t0+1., .8, .045, -.2); kumas(k_('A12', 'gözü')+.3, 1.2, .035, -.4); ney([(498, 1), (400, 1), (294, 2), (150, 3)], k_('A12', 'O el')-.2, .7, .060, .2)
    # perdeler: her birinde davul, ezgi yürür
    T = [a13-.5, k_('A13', 'Annesi')-.3, k_('A13', 'Dostları')-.3, k_('A13', 'Çadırına')-.3]; e = s1('A14')
    for i, x in enumerate(T): halka_s(x, 1.2, .075, 0); bendir(x+.05, .10+.02*i); yayli(pr((0, 150, 294, 498)[i])-12, x, 3.2, .045, 0, .25, 1.6, .8)
    for i in range(int((a14-T[0])/.507)): adim_tas(T[0]+.3+i*.507, .030, .05*(-1)**i, .5)
    ezg(KASIK, T[0]+.3, .58, .17, p=-.15); oksap(k_('A13', 'ok')+.1, .24); fis(a14-.5, 1.4, .05); dem(0, a14-.5, 9., .05, atak=.8); bendir(a14-.2, .17); ney([(702, 1.5), (498, 1), (294, 1), (150, 1.5), (0, 5)], a14+.1, .95, .085, .1, son=1.5)
    for i, c in enumerate((702, 498, 294)): tanbur(c, e+1.1+i*.62, .19, -.15+.15*i, 5.)
    akor([pr(-1200), pr(0)-12, pr(702)-12, pr(0)], e+2.9, 2.6, .045, atak=.9, birak=2.6); bendir(e+2.9, .15)

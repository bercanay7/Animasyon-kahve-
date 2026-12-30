"""A, B, C bölümlerinin sesi. o: film anını çıktı anına kaydıran sayı."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calgi import *
from saat import s0, s1, kel
import s_b
def agac_anlari():
    t = s0('B03'); o = []
    for X in s_b.AX[:16]:
        while s_b.yuruyen(t)[0] < X-12: t += .01
        o.append(t)
    return o
def a01(o):
    a = o+s0('A01'); oda(a-1.6, 7, .03); fis(a-1.1, 1.6, .05, -.3, 400, 3000); pirilti(a-.35, .035, .2, 4)
    t = ezgi(KIS, a+.1, .50, 0, 8, g=.20); vals([('D4', 'A4', 'F4'), ('F3', 'A4', 'D4'), ('G3', 'D4', 'Bb4'), ('A3', 'E4', 'C#4')], a+.1, .50, 0, 4, .045, kutu)
    b = o+s1('A01'); akor(('D3', 'A3', 'F4'), b-.1, 4.0, .05, atak=1.6, birak=1.6); cingirak(b+.5, 4.6, .30, .035, .15); at_yur(b+.3, 4.6, .15, .06, 0, .1, lambda u: np.sin(np.pi*min(1, u*1.2))**.6); ruzgar(b, 5, .05, 300, 1400, 4); fis(b-.1, 1.9, .05, 0, 300, 2600)
def b01(o):
    a = o+s0('B01'); ruzgar(a-1.6, 9, .13, 160, 800, 2); can(a+.6, .13, 'D3', .5); akor(('D2', 'A2', 'D3'), a-.6, 7, .055, atak=2., birak=2.); yayli('A4', a+2.4, 3.2, .018, .3, atak=1.6)
def b02(o):
    a = o+s1('B01')+.9; e = o+s0('B03')+3.; oda(a, e-a, .03); mum_c(a, e-a-1, .035); kalem_s(a+.3, o+s0('B02')+1.4-a, .04); g = o+kel('B02', 'bir toplantıda')
    for i, (n, t) in enumerate((('D4', 0), ('F4', .5), ('A4', 1.), ('D5', 1.5), ('E5', 2.6), ('F5', 3.4))): piyano(n, g-.5+t, .11, -.2+.1*i, sert=.3)
    piyano('D2', a+.8, .13, -.3, 5.); piyano('A2', a+.84, .08, -.2, 5.); akor(('D3', 'F3', 'A3'), g-.3, 4.4, .028, atak=1.5, birak=1.6); piyano('Bb1', o+s1('B02')-.3, .12, -.3, 5.); piyano('F2', o+s1('B02')-.26, .08, -.2, 5.)
def b03(o):
    A = agac_anlari(); a = o+s0('B03'); ruzgar(a+2.2, 14.5, .055, 300, 1300, 7)
    x0 = s_b.yuruyen(A[0]-.6)[0]; t = s0('B03')+3.; son = -1                                                            # adımlar: ayağın yere değdiği an
    while t < kel('B03', 'On yedincisi')+.2:
        x, y, _ = s_b.yuruyen(t); k = int((x/118.)*math_pi/2*1.35/math_pi+.5)
        if k != son and y > .1: adim_kar(o+t, .10, 0); son = k
        t += .02
    for i, q in enumerate(A): kutu(KIS[i][0], o+q, .21, -.35+.045*i, .6); pirilti(o+q+.03, .010, -.3+.04*i, 2, 'D6')
    for i in (0, 3, 6, 9, 12): akor(KIS_A[(0, 1, 2, 5, 6)[i//3]], o+A[i], (A[min(15, i+3)]-A[i])+.4, .032, atak=.5, birak=1.)
    f = o+kel('B03', 'fidandı'); kutu('D5', f+.15, .22, .3, .8); kutu('D6', f+.40, .09, .35, .8); pirilti(f+.3, .022, .3, 5, 'D6'); akor(('D3', 'A3', 'F#4'), f+.1, 2.4, .04, atak=.6, birak=1.4)
    m = o+kel('B03', 'bir mum'); yan(m-.2, .11, .3); mum_c(m+.3, 6.5, .04); oda(m-.4, 8, .03); [piyano(n, m+.1+.09*i, .10, -.3+.2*i, 5., sert=.25) for i, n in enumerate(('G2', 'D3', 'B3', 'G4'))]; z = o+kel('B03', 'Bu da ikinci'); [piyano(n, z+.3+.10*i, .09, -.3+.15*i, 5., sert=.25) for i, n in enumerate(('C3', 'G3', 'E4', 'C5'))]
math_pi = np.pi
def b04(o):
    a = o+s0('B04'); mum_c(a-1, 11, .035); k = o+kel('B04', 'Bu karanlıkta'); kalem_s(a-.6, min(4.6, k+1.1-a), .042, .35); g = o+kel('B04', 'güneş'); fis(k+.4, 1.6, .05, .2, 700, 4500, .8)
    q = .40; ezgi(YAZ, k+1.35, q, 0, 14, g=.19, p=.15); vals(YAZ_A, k+1.35, q, 0, 7, .085); akor(('F3', 'A3', 'C4', 'F4'), k+1.2, 3.8, .03, atak=1.2); akor(('G3', 'Bb3', 'D4', 'F4'), k+1.35+12*q, 3.2, .03, atak=.8, birak=1.2)
    for i in range(9): t = g+.4*i+rg.uniform(-.1, .1); f = rg.uniform(3000, 4400); m = int(.09*SR); u = np.arange(m)/SR; [ef(np.sin(2*np.pi*(f+900*np.sin(2*np.pi*14*u))*u)*np.sin(np.pi*u/.09)**2, t+.11*j, .010, rg.uniform(-.2, .7), .5) for j in range(int(rg.integers(1, 4)))]
def b05(o):
    a = o+s0('B05'); koro('D2', a-1., 8.2, .11, 0, atak=2.); yayli('D3', a+.3, 6.4, .022, -.2, atak=2.4)
    for i in range(16): adim_tas(a-.5+.42*i, .16*(.45+.55*np.sin(np.pi*min(1, i/13))), -.7+1.3*i/15)
    for w, p in (('Kapılar', .6), ('açılıyor', -.4), ('kapanıyordu', .2)): t = o+kel('B05', w); surgu(t-.12, .07, p); gicir(t+.02, .5, .035, p, 190); kapi_s(t+.42, .20, p)
    kapi_s(a+4.7, .28, -.2); gum(o+s1('B05')+.2, .22)
def b06(o):
    a = o+s0('B06'); surgu(a-.35, .24, .4); gicir(a+.12, .85, .06, .4, 150); fis(a+.3, 1.2, .05, .4, 200, 1800); n = o+kel('B06', 'Nisandı'); akor(('Bb2', 'F3', 'D4'), a+1.6, n-a-1.6, .032, atak=1.4, birak=.8)
    fis(n-1., 1.6, .07, 0, 500, 6000, .7); q = .34; ezgi(YAZ, n-.1, q, 3, 7, g=.18, okt=0); [kutu(m, n-.1+i*.07, .07, -.4+.1*i, .8) for i, m in enumerate(('F4', 'A4', 'C5', 'F5', 'A5', 'C6'))]; akor(('F3', 'C4', 'A4', 'F5'), n-.2, 2.3, .055, atak=.4, birak=.7); [ef(bant(gur(int(.05*SR)), 1800, 7000)*np.exp(-np.linspace(0, 5, int(.05*SR))), n+rg.uniform(.1, 1.6), .03, rg.uniform(-.8, .8), .3) for _ in range(22)]
    k = o+s1('B06'); [piyano(m, k-1.2+.08*i, .08, -.2+.2*i, 5., sert=.2) for i, m in enumerate(('D2', 'A2', 'F3'))]
def b07(o):
    a = o+s0('B07'); ruzgar(a-1.3, 11.5, .20, 220, 1100, 11, 1.); koro('D2', a-.6, 5, .09, atak=1.6); yayli('A5', a, 3.6, .010, .4, atak=1.8); yayli('Bb5', a+.4, 3.2, .008, -.4, atak=1.8); [adim_kar(a-.7+.52*i, .13, -.4+.05*i) for i in range(5)]; nefes_s(a+.5, .05, -.3); nefes_s(a+2.4, .05, -.3)
def c01(o):
    c = o+s0('C01'); T = o+s1('C01'); oy = lambda u: np.sin(np.pi*u)**.6
    for x, y, p0, p1 in ((c-.4, c+3.1, -1, .2), (c+4., c+6.9, -.6, .5), (T-.1, T+1.6, -.4, .6)): at_yur(x, y-x, .21, .15, p0, p1, oy); at_yur(x+.1, y-x, .43, .10, p0, p1, oy); tekerlek(x, y-x, .13, p0, p1, oy); gicir(x+(y-x)*.8, .5, .045, p1, 210)
    at_nefes(c+3.5, .09, .5); at_nefes(c+7.3, .07, .6); surgu(c+3.35, .07, -.5, .2); kapi_s(c+3.75, .11, -.5, .2); surgu(c+7.05, .06, -.5, .2); kapi_s(c+7.4, .10, -.5, .2)
    q = .52; ezgi(KIS, c+.4, q, 0, 8, cal=lambda n, t, g, p: piyano(n, t, g, p, sert=.35), g=.105, okt=-1); vals(KIS_A, c+.4, q, 0, 5, .07); akor(('D2', 'A2'), c, 8, .045, atak=2., birak=2.)
def c02(o):
    a = o+s0('C02'); e = o+s0('C04')-.8; ef(alcak(gur(int((e-a+1)*SR)), 170)*zarf(int((e-a+1)*SR), 1., 1.), a-.7, .035, 0, .05); tekerlek(a-.7, e-a+1, .05, -.2, .2); at_yur(a-.6, e-a+.6, .215, .055, 0, .1)
    k0, k1 = kel('C02', 'parmağıyla')-.6, kel('C02', 'Yanındaki')-.1; [buz_kazi(o+k0+(k1-k0)*i/12, (k1-k0)/12*.82, .10*(.8+.4*(i % 2)), -.15) for i in range(12)]
    y = o+kel('C02', '"Yapmayın'); yayli('D3', a, y-a, .026, -.3, atak=2.); yayli('F3', y-.1, 5.6, .024, .2, atak=.3, birak=1.6); yayli('C#4', y+.1, 4.6, .016, .4, atak=.6, birak=1.6); piyano('A1', y+.05, .16, -.2, 5.); g = o+s0('C03'); piyano('D3', g+.4, .10, 0, 5., sert=.2); piyano('F4', g+1.6, .08, .2, 5., sert=.2); piyano('E4', g+2.6, .07, .2, 5., sert=.2)
def c04(o):
    a = o+s0('C04'); T = o+s1('C04'); s = T-a+2.2; uz = lambda u: 1-.8*u; ruzgar(a-1.2, s+1.6, .17, 200, 1200, 21, .9); tekerlek(a-1., s, .15, -.2, .3, uz); at_yur(a-1., s, .20, .15, -.2, .3, uz); at_yur(a-.9, s, .37, .12, .1, .5, uz)
    akor(('D2', 'A2', 'D3', 'F3'), a-.6, 3.4, .06, atak=1.2); akor(('C2', 'G2', 'E3', 'G3'), a+2.6, 2.6, .06, atak=.8); akor(('Bb1', 'F2', 'D3', 'Bb3'), a+5., T-a-3.6, .07, atak=.8, birak=1.6); koro('D2', a+2.6, T-a-1.4, .10, atak=2.4); q = .55; ezgi(KIS, a-.2, q, 0, 11, cal=lambda n, t, g, p: yayli(n, t, .55, g, p, atak=.12, birak=.5), g=.05, okt=0); fis(T-1.6, 2.6, .12, 0, 500, 7000, 1.8)
HEPSI = (b01, b02, b03, b04, b05, b06, b07, c01, c02, c04)

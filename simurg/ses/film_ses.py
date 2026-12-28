"""Filmin müziği ve sesleri: python film_ses.py vo.wav cikti.wav. Ana ezgi yedi notadır ve hep altıncıda durur; son nota ilk kez "otuz" denince gelir."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from calgi import *; import film, s_a, s_b, s_c, s_d, s_e, s_f0, s_f1, s_f2, s_f3, s_g, s_h, wave; from saat import Z, kel, SOZ, SON
T = SON['t']; kur(T); z = lambda i: Z[i][0]; s = lambda i: Z[i][1]
EZ = [('A4', 0, 1.3), ('B4-40', 1.3, .6), ('A4', 1.9, 1.1), ('G4', 3.0, .55), ('F4', 3.55, .55), ('E4-40', 4.1, 1.9)]     # yarım kalan ezgi; D4 yok
def ezgi(t, g=.09, p=.1, h=1., okt=0, son=False):                                        # son: eksik nota
    up = lambda n: re.sub(r'(\d)', lambda m: str(int(m[1])+okt), n, count=1) if okt else n
    for i, (n, d, u) in enumerate(EZ): ney(up(n), t+d*h, u*h, g, p, {0: up('G4'), 2: up('B4-40'), 5: up('F4')}.get(i))
    if son: ney(up('D4'), t+6.0*h, 3.4*h, g*1.05, p, up('E4-40'))
def ezgi_tel(t, dt=.42, g=.2, p=0., okt=0, son=False):
    for i, n in enumerate([q[0] for q in EZ]+(['D4'] if son else [])): tel_(re.sub(r'(\d)', lambda m: str(int(m[1])+okt), n, count=1), t+i*dt, g, p+.12*np.sin(i*2), 2.6, .5)
def bas_tel(t, son, dt, N=('D3', 'A3', 'D4', 'A3'), g=.16, p=-.15):
    i = 0
    while t+i*dt < son: tel_(N[i % len(N)], t+i*dt, g*(1.15 if i % 4 == 0 else .85), p+.2*np.sin(i), 1.8, .5); i += 1
SAY = ['D4', 'E4-40', 'F4', 'G4', 'A4', 'B4-40', 'C5', 'D5']
def say_(t, i, g=.24, p=0.): tik(t, g, p, 1500+40*(i % 8), .4); tel_(SAY[i % 8], t, g*.75, p, 1.8, .6)
# A05: kapı açılır, içi boştur
a, b = Z['A05']; tikirti(a-1.5, 1.8, 60, .11, us=.8); [def_(a-.2+i*.9, .24-.05*i) for i in range(3)]; dem(('D2', 'A2'), a-1.2, 6.2, .11, .25, .4); ka = kel('A05', 'içeri'); supur(ka-.2, 1.7, .30, 120, 900); ney('E4-40', kel('A05', 'Ama')+.2, 2.0, .07, .2, 'F4'); tel_('D3', b+.1, .16, 0)
# B01: adın değişmesi
a, b = Z['B01']; dem(('D3', 'A3'), a-1.4, b-a+3, .07, .25, .3)
for j in range(6): t = Z['A05'][1]+.15+.09*j+.2; tik(t+.8, .13, -.6+.22*j); cin(('D5', 'E5-40', 'F5', 'G5', 'A5', 'D6')[j], t+.8, .035, 2.4, -.6+.22*j)
ezgi_tel(a+.2, .5, .19); t3 = kel('B01', 'Söylene')
for j in range(11): tik(t3+.3+.16*j, .12, -.7+.14*j, 1900+90*j); tel_(('D4', 'E4-40', 'F4', 'G4', 'A4', 'B4-40', 'A4', 'G4', 'F4', 'G4', 'A4')[j], t3+.55+.16*j, .17, -.5+.1*j, 1.6)
# B02: aktar dükkânı; kalem, kavanoz, koku
a, b = Z['B02']; ka = kel('B02', 'ama kuşlarla'); bas_tel(a-.4, ka-.1, .36, ('D3', 'A3', 'F4', 'A3', 'G2', 'D3', 'G3', 'B3-40', 'A2', 'E3', 'A3', 'C4', 'D3', 'A3', 'E4-40', 'D4'), .16); ak = kel('B02', 'bir aktar'); [cizik(ak-.9+i*.21, rg.uniform(.09, .18), .13, rg.uniform(0, .5)) for i in range(int((ka-ak+.6)/.21))]
[tik(kel('B02', 'İlaç')+.1+i*.13, .10, -.5+.1*i, 1100+130*(i % 4), .4) for i in range(8)]; zil(kel('B02', 'koku')+.2, .035, .3, 7); cin('A5', kel('B02', 'Attar')+.05, .06, 3.4, 0); cin('D5', kel('B02', 'Attar')+.05, .06, 3.4, 0); ney('A4', kel('B02', 'Attar')+.1, 1.8, .07, .2, 'G4')
supur(ka-.3, 1.2, .30, 700, 5200); kanatlar(ka+.1, 2.0, 7, .11, 7); civilti(ka, 2.2, 30, .08)
# B03: sayfadan duvara; çini ve sır
a, b = Z['B03']; kk = s_b.kalkis(); kn = s_b.konus(); [kanat(kk+i*.17, .19*(1-.03*i), .5-.1*i) for i in range(int((kn-kk)/.17))]; ezgi_tel(a-.1, .40, .18, -.2); tik(kn+.03, .26, -.4, 1500, .5); civ(kn+.35, 2700, 3400, .09, .10, -.4); civ(kn+.5, 3300, 2700, .08, .09, -.4); sr = kel('B03', 'üstünde')
supur(sr, 1.6, .32, 900, 7000); [cin(n, sr+.15+i*.11, .05, 4., -.4+.2*i) for i, n in enumerate(('D5', 'A5', 'D6', 'E6-40', 'A6'))]; us = kel('B03', 'Ustalar'); dem(('D2', 'A2', 'D3'), us, b-us+2., .12, .3, .5); cin('D6', kel('B03', 'sır')+.05, .07, 4.4); ney('E4-40', kel('B03', 'sır')-.1, 2.0, .07, .1, 'F4')
# A: gece karo karo iner, tüy süzülür
dem(('D2', 'A2'), .2, 11.5, .13, .3, .25); tikirti(.45, 1.7, 46, .10); a = z('A01')-.7; y = kel('A02', 'ortasına')+.1
for n, d, u, k in (('A4', .2, 1.7, 'G4'), ('B4-40', 1.9, .8, None), ('A4', 2.6, 1.5, None), ('G4', 4.0, .7, 'A4'), ('F4', 4.6, .7, None), ('E4-40', 5.2, 1.5, 'F4')): ney(n, a+d, u, .10, .1, k)
for i in range(4): supur(a+.5+i*1.35, 1.2, .10, 900, 5200, 1 if i % 2 else -1)
cin('A5', y+.05, .10, 4.5); cin('D6', y+.12, .06, 4.); [tel_(n, y+.1+i*.07, .22, -.3+.15*i) for i, n in enumerate(('D3', 'A3', 'D4', 'E4-40', 'A4'))]; tikirti(y+.1, 1.6, 34, .09, us=.6); g_ = kel('A02', 'Kuşu')-.2; supur(g_, 1.8, .55, 110, 700); kanat(g_+.35, .55, -.3, .5, 90, 520); kanat(g_+1.15, .5, .4, .5, 90, 520); ney('D4', y+1.4, 2.2, .07, .1, 'E4-40')
# A03: kopyalar çoğalır; her katta bir ses daha
t0 = z('A03'); t1 = kel('A03', 'Bütün')+1.4; dt = .1625; M1 = ['D4', 'E4-40', 'F4', 'A4', 'G4', 'F4', 'E4-40', 'D4']; M2 = ['A4', 'B4-40', 'C5', 'D5', 'C5', 'B4-40', 'A4', 'G4']; n = int((t1-t0+1.0)/(8*dt))
for r in range(n):
    kanun(M1 if r % 2 == 0 else ['D4', 'E4-40', 'F4', 'G4', 'A4', 'G4', 'F4', 'E4-40'], t0+r*8*dt, dt, .13+.012*r); r > 1 and kanun([M2[i] if i % 2 == 0 or r > 3 else None for i in range(8)], t0+r*8*dt, dt, .05+.012*r, .4); kudum(t0+r*8*dt, dt, 'D...t...' if r < 3 else 'D.k.t.kt', .14+.018*r); tel_(('D2', 'D2', 'G2', 'A2')[r % 4], t0+r*8*dt, .26, 0)
[cizik(t0+.1+i*.22+rg.random()*.1, rg.uniform(.06, .16), .10, rg.uniform(-.6, .6)) for i in range(int((t1-t0)/.22))]; tikirti(t0+.2, t1-t0, 90, .075, us=.62)
# A04: tüyler kanat olur, uçar
t = z('A04'); kanatlar(t+.2, 2.0, 12, .10, 6.5); kanatlar(t+1.2, 2.6, 26, .15, 7.5); supur(t+1.3, 2.6, .5, 200, 3000); civilti(t+1.0, 3.4, 60, .09); dem(('D2', 'A2', 'D3'), t-.2, 5.2, .15, .3, .4); [tel_(n, t+.1+i*.11, .20, -.4+.08*i) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'D5', 'F5', 'A5'))]; ney('D5', t+1.5, 2.1, .10, 0, 'A4')
# C: dallar, toplantı. Aksak: 7 zamanlı
c1, c2, c3, c4, c5 = (z(i) for i in ('C01', 'C02', 'C03', 'C04', 'C05')); dt = .19; O7 = 'D..t.k.'; t = c1-1.4
E1 = [['D4', None, 'F4', 'G4', None, 'A4', None], ['G4', None, 'F4', 'E4-40', None, 'D4', None], ['A4', None, 'C5', 'B4-40', None, 'A4', None], ['G4', 'F4', None, 'E4-40', None, 'D4', None]]
r = 0
while t < s('C01')+.4: kanun(E1[r % 4], t, dt, .17); kudum(t, dt, O7 if r > 0 else 'D......', .17); tel_(('D3', 'C3', 'A2', 'D3')[r % 4], t, .22); t += 7*dt; r += 1
civilti(c1-1.6, 8.6, 74, .085); [kanat(s_c.gelis(i)+.6+j*.12, .13, rg.uniform(-.7, .7)) for i in range(19) for j in range(4)]; ku = kel('C01', 'Her ülkenin'); [(tik(ku+.28*i, .22, -.4+.2*i, 1700+220*i, .5), tel_(n, ku+.28*i, .2, -.4+.2*i)) for i, n in enumerate(('D4', 'F4', 'A4', 'C5'))]; tik(kel('C01', 'kuşların'), .26, .5, 1300, .6); tel_('E4-40', kel('C01', 'kuşların')+.02, .26, .4)
huthut(c2-1.05, 3, .34); kanat(c2-1.1, .24); kanat(c2-.9, .24); zz = kel('C02', 'İbiği'); [cin(n, zz+i*.05, .035, 1.8, -.2+.1*i) for i, n in enumerate(('D5', 'F5', 'A5', 'D6'))]
dem(('D3', 'A3'), c2-.2, 11.8, .07, .2, .3); k_ = kel('C02', 'Kaf'); [tel_(n, c2+.3+d, .18, p) for n, d, p in (('D3', 0, -.2), ('A3', .6, .2), ('F3', 1.6, -.2), ('A3', 2.4, .1), ('D4', 3.2, 0), ('C4', 4.0, .2), ('A3', 4.8, -.2), ('G3', 5.6, 0), ('A3', 6.4, .1))]; dem(('D1', 'D2', 'A2'), k_-.7, 6.8, .22, .25, .5); supur(k_-.6, 1.6, .5, 90, 900); ney('D4', k_+.2, 2.6, .10, .2, 'A3'); y_ = kel('C02', 'O bize'); supur(y_-.45, 1.7, .5, 600, 6500, -1); ney('A4', y_+.7, 2.4, .09, 0, 'G4')
tikirti(c3-.1, 1.8, 40, .11, 900, 2200); ruzgar(c3+.1, 4.4, .42, 140, 600); ney('E4-40', c3+.8, 2.2, .06, -.2, 'F4')
kanatlar(c4+.0, kel('C04', 'Yıllar')-c4-.4, 22, .13, 7); civilti(c4, 3.6, 70, .11); t = c4; dt = .145; r = 0
while t < kel('C04', 'Sonra')-.1: kanun([E1[(r) % 4][i] for i in range(7)], t, dt, .20); kudum(t, dt, 'D.kt.kt', .22); tel_(('D3', 'G2', 'A2', 'D3')[r % 4], t, .24); t += 7*dt; r += 1
ys = kel('C04', 'Sonra')-.2; ye = kel('C04', 'Yıllar')+1.0; N_ = 26
for i in range(N_): u = (i/N_)**.78; tel_(('D4', 'E4-40', 'F4', 'E4-40', 'D4', 'C4', 'D4', 'A3', 'C4', 'B3-40', 'A3', 'G3', 'A3')[i % 13], ys+(ye-ys)*u, .20-.003*i, .5*np.sin(i*.8), 1.6, .5)
civilti(ys, 2.4, 10, .05); dem(('G2', 'D3'), ye-.6, 1.8, .08, .3, .5); [tel_(n, c5+d, .24, p, 1.3, .6) for n, d, p in (('A3', .1, -.3), ('G#3', .5, .3), ('A3', .9, -.1), ('D3', 1.55, .2))]; [civ(c5+1.2+i*.23, 2600-300*i, 1900-250*i, .12, .08, (-.6, .6, 0)[i]) for i in range(3)]
# D01 bülbül
a, b = Z['D01']; dem(('A2', 'E3'), a-.4, 7.6, .08, .2, .3); bulbul(kel('D01', '"Ben')+.1, 3.4, .10); bulbul(kel('D01', '"O gül')+.4, 2.2, .055, .3)
[ney(n, a+d, u, .085, -.1, k) for n, d, u, k in (('A4', .3, 1.2, 'G4'), ('C5', 1.4, .8, None), ('B4-40', 2.1, 1.3, 'C5'))]; [tel_(n, a+.2+i*.42, .15, -.3) for i, n in enumerate(('A2', 'E3', 'A3', 'C4', 'E4', 'C4', 'A3', 'E3', 'G2', 'D3', 'G3', 'B3-40'))]
kanat(s_d.hut_kalk()+.1, .22, -.4); kanat(s_d.hut_kalk()+.32, .22, -.3); df = kel('D01', 'haftaya')-.1; dd = (b-.35-df)/20; IN = ['E5', 'D5', 'C5', 'B4-40', 'A4', 'G4', 'F4', 'E4-40', 'D4', 'C4', 'B3-40', 'A3', 'G3', 'F3', 'E3', 'D3', 'C3', 'A2', 'G2']; [tel_(n, df+dd*i, .17, .3*np.sin(i), 1.6, .5) for i, n in enumerate(IN)]; supur(b-.1, 1.5, .22, 400, 3000, -1)
# D02 ördek
tl, tp = s_d.tl(), s_d.tp(); damla(tl, .55, 0, 460, .3); damla(tl+.22, .7, .1, 300, .36); akinti(tl+.1, tp-tl+1, .16, 300, 1600); a, b = Z['D02']; dt = .21; PZ = ['D3', None, 'A3', None, 'D3', 'F3', None, 'A3', 'G3', None, 'B3-40', None, 'G3', 'F3', None, 'E3-40']; [tel_(n, a+i*dt, .22, -.1, 1.1, .62) for i, n in enumerate(PZ*2) if n and a+i*dt < b-.2]; kudum(a, dt, 'D.t.D.tk'*3, .13); vak(a+.35, .16); vak(a+.62, .13); vak(kel('D02', 'ama')-.1, .13); vak(b+.02, .2); vak(b+.2, .16)
for i in range(4): kanat(tp-.6+i*.13, .22, .2)
damla(tp, 1., 0, 240, .5); ef(bant(rg.normal(0, 1, int(.9*SR)), 300, 5000)*np.exp(-np.linspace(0, 6, int(.9*SR))), tp, .30, 0, .3); yagmur(tp+.35, 1.0, 12, .3, 500, 1300)
# halkalar doğrulur
dem(('D2', 'A2', 'D3', 'F3'), tp+.3, 6.0, .17, .3, .3); supur(tp+.4, 1.6, .4, 90, 900); [(def_(tp+.95+i*.17, .15+.02*i, 0, -.4+.2*i), tik(tp+1.0+i*.17, .2, -.4+.2*i, 700+60*i)) for i in range(5)]; [ney(n, tp+.8+i*.55, 1.3, .06, .2) for i, n in enumerate(('D4', 'E4-40', 'F4'))]
# D03 baykuş ve mevsimler
a, b = Z['D03']; baykus(a-.55, .25); baykus(kel('D03', 'Bekliyorum')+.5, .2, .1); h0 = kel('D03', '"Hazine')-.1; h1 = b-.2; W = (h1-h0)/8; AK_ = [('D3', 'A3', 'D4', 'F4'), ('G2', 'D3', 'G3', 'B3-40'), ('A2', 'E3', 'G3', 'C4'), ('D2', 'A2', 'D3', 'A3')]
for i in range(8):
    t = h0+W*i; akor(AK_[i % 4], t+.1, .17, .05); i and tikirti(t+.15, .7, 16, .085); e = i % 4
    if e == 0: [civ(t+.3+j*.17, 3300, 3900, .08, .06, .4) for j in range(3)]
    elif e == 1: titret('E6', t+.25, .8, .016, .4, 26)
    elif e == 2: ruzgar(t, 1.1, .28, 500, 2600)
    else: cin('A6', t+.3, .028, 2., .3); cin('E6', t+.55, .024, 2., -.3)
hu = kel('D03', '"Diyelim'); huthut(hu-.75, 2, .2, .4); kanat(hu-1.0, .2, .5); kanat(hu-.8, .2, .4); ney('A3', b-1.4, 2.6, .08, 0, 'Bb3'); [cizik(hu+.3+i*.16, .1, .06, rg.uniform(-.6, .6)) for i in range(18)]
# D04 saray: ağır, tok
t4 = s_d.T4(); a, b = Z['D04']; tikirti(t4-1.0, .9, 24, .10); supur(t4-.2, 1.8, .35, 250, 2600); dt = .23; t = t4+.1; r = 0; E4 = [['D4', None, 'E4-40', 'F4', None, 'G4', 'A4', None], ['A4', 'B4-40', 'A4', 'G4', None, 'F4', 'E4-40', None], ['F4', None, 'G4', 'A4', 'G4', 'F4', 'E4-40', 'D4'], ['E4-40', None, 'D4', 'C4', None, 'D4', None, None]]
while t < b+.2: kanun(E4[r % 4], t, dt, .16, -.1, .55); kudum(t, dt, 'D.tkD.t.', .25); [tel_(n, t, .2, q) for n, q in ((('D2', 'G2', 'A2', 'D2')[r % 4], -.1), (('D3', 'D3', 'E3-40', 'D3')[r % 4], .1))]; t += 8*dt; r += 1
dem(('D2', 'A2', 'D3'), t4, b-t4+.6, .11, .15, .2); [ney(n, a+d, u, .07, .25, k) for n, d, u, k in (('D5', .2, 1.7, 'C5'), ('C5', 1.9, .8, None), ('A4', 2.7, 2.2, 'B4-40'))]; zil(t4+1.6, .045, .3); zil(kel('D04', 'Gözünde')+.1, .035, .3); zil(kel('D04', 'eliyle')+.3, .045, .3); ye = kel('D04', 'eliyle')+.1; [tik(ye+.02+i*.1, .12, .2, 900, .2) for i in range(4)]
# D05 deniz
t5 = s_d.T5(); a, b = Z['D05']; [dalga(t5-1.2+i*2.7, 4.6, .55+.06*(i % 2)) for i in range(5)]; supur(t5-.9, 2.2, .4, 200, 2600); yagmur(t5+.3, .9, 14, .22, 600, 1500); dem(('D2', 'A2'), t5+.2, b-t5+1.6, .09, .2, .3)
[ney(n, a+d, u, .10, -.2, k) for n, d, u, k in (('D4', -.9, 1.6, 'C4'), ('F4', .8, .9, None), ('E4-40', 1.6, 1.4, 'F4'), ('D4', 3.0, 2.0, 'E4-40'), ('C4', 5.2, .8, None), ('A3', 6.0, 2.3, 'B3-40'))]; damla(kel('D05', 'damla')+.15, .75, -.3, 620, .34, .9); tel_('A4', kel('D05', 'damla')+.17, .16, -.3)
# D06: beş pano
a, b = Z['D06']; t6 = s_e.T6(); tikirti(t6, 2.4, 110, .11, us=.9); supur(t6+.2, 2.2, .3, 3600, 300, -1); [(def_(a-.5+i*.62, .20, 0, -.6+.3*i), tel_(n, a-.5+i*.62, .22, -.6+.3*i)) for i, n in enumerate(('D3', 'F3', 'G3', 'A3', 'D3'))]
# D07: küçük kuş; ince, çekingen tel
a, b = Z['D07']; [tik(a-.45+i*.19, .07*(1+.02*i), -.6+.03*i, 2600, .2) for i in range(int((kel('D07', 'Kuyruk')-a+.3)/.19))]; ku = kel('D07', 'Kuyruk'); [civ(ku-.15+i*.16, f, f*1.22, .07, .11, 0) for i, f in enumerate((2700, 3100, 2700))]
kn_ = [('D5', 0), ('F5', .42), ('E5-40', .84), ('D5', 1.26), ('C5', 1.9), ('D5', 2.32), ('A4', 2.9)]; [koy(tel(n, 2., .66), a+.3+d, .17, .1, .5) for n, d in kn_]; q_ = kel('D07', '"Karınca'); [koy(tel(n, 2., .66), q_+.2+d, .15, -.1, .5) for n, d in (('A4', 0), ('C5', .5), ('B4-40', 1.), ('A4', 1.5), ('G4', 2.6), ('F4', 3.1), ('E4-40', 3.6))]
yl = kel('D07', 'ya ölürüm'); dem(('G2', 'D3'), yl-.4, 2.8, .10, .3, .5); bs = kel('D07', 'Beni'); tel_('E4-40', bs+.1, .16, 0, 2.4); [tik(bs+.15+i*.35, .10, 0, 2000-250*i) for i in range(2)]
# D08: gölge, hüthüt
a, b = Z['D08']; supur(a-1.2, 1.0, .45, 110, 700); [kanat(a-1.0+i*.17, .26, .3) for i in range(5)]; huthut(a-.15, 2, .22, .3); dem(('D2', 'A2'), a-.8, 7.2, .13, .2, .3); yr = kel('D08', 'yürü'); def_(yr+.02, .30); tel_('D3', yr+.02, .26); hy = kel('D08', 'Herkes'); [tel_(n, hy+i*.42, .19, .15*np.sin(i)) for i, n in enumerate(('A3', 'D4', 'F4', 'E4-40', 'D4'))]; civ(b+.35, 2600, 3300, .10, .10, -.1); civ(b+.55, 3300, 2900, .09, .09, -.1)
# E01: sayfa; anlatıcı onu bırakmaz
a, b = Z['E01']; sf = kel('E01', 'bir kez'); cizik(a-1.0, .5, .22, 0); supur(a-1.1, 1.0, .25, 600, 5000); [cizik(a+.1+i*.2, rg.uniform(.08, .16), .10, .2) for i in range(int((kel('E01', 'Ben onu')-a-.2)/.2))]; bn = kel('E01', 'Ben onu'); dem(('D3', 'A3', 'D4'), bn-.5, b-bn+3., .09, .3, .4); ezgi(bn-.1, .075, .1, .92); [tel_(n, bn+i*.55, .16, -.3+.1*i) for i, n in enumerate(('D3', 'A3', 'F4', 'A3', 'C3', 'G3', 'E4-40', 'G3', 'D3', 'A3'))]; yo = kel('E01', 'Yolu'); supur(yo+.4, 2.6, .30, 300, 5200); cin('A5', b+.4, .05, 4.)
# E02: karolar kuşla dolar; herkes kalkar
a, b = Z['E02']; t7 = s_e.T7(); so = kel('E02', 'Sonunda'); yc = kel('E02', 'Yola'); dt = .19; t = t7+.3; r = 0
while t < so-.05: kanun([['D4', None, 'F4', 'G4', None, 'A4', None], ['G4', None, 'F4', 'E4-40', None, 'D4', None]][r % 2], t, dt, .16+.01*r); kudum(t, dt, 'D..t.k.', .16+.02*r); tel_(('D3', 'C3')[r % 2], t, .22); [tik(t+rg.random()*1.3, .13, rg.uniform(-.7, .7), 1500+rg.random()*900) for _ in range(6)]; t += 7*dt; r += 1
huthut(a-.7, 3, .22, -.2); [civ(a+.4+i*.38, 2300+150*(i % 4), 3200, .09, .10, -.6+.12*i) for i in range(int((so-a-.4)/.38))]; kanatlar(so-.1, 3.0, 26, .13, 7); kanatlar(yc-.2, 4.2, 44, .17, 7.6); supur(yc-.1, 3.4, .55, 180, 3400); civilti(so, 4.4, 90, .10); dem(('D2', 'A2', 'D3', 'F3'), so-.1, yc-so+5.2, .17, .15, .45)
dt = .145; t = so; r = 0
while t < yc+3.4: kanun([['D4', 'F4', 'A4', 'D5', 'C5', 'B4-40', 'A4'], ['G4', 'A4', 'B4-40', 'D5', 'C5', 'A4', 'G4']][r % 2], t, dt, .20*(1-max(0, t-yc-1.6)/2.6)); kudum(t, dt, 'D.kt.kt', .25*(1-max(0, t-yc-1.6)/2.6)); tel_(('D3', 'G2', 'A2', 'D3')[r % 4], t, .24); t += 7*dt; r += 1
# boş duvar: küçük kuş tek başına; sonra o da kalkar
t8 = s_f0.T8(); [tik(yc+4.3+i*.55, .12, -.1, 2300, .7) for i in range(3)]; koy(tel('E5-40', 2.6, .66), yc+4.9, .15, 0, .8); koy(tel('D5', 2.6, .66), yc+5.6, .12, 0, .8); civ(t8-.45, 2500, 3300, .11, .12, 0, .8); [kanat(t8+i*.15, .22, -.1+.05*i) for i in range(9)]
# E03: gece akışı ve sayım
a, b = Z['E03']; tikirti(t8+.7, 2.2, 70, .09); dem(('D2', 'A2', 'D3'), t8+.9, b-t8+1.4, .13, .25, .3); ruzgar(t8+.6, b-t8+1.5, .20, 160, 900); kanatlar(t8+1.2, b-t8, 9, .055, 5.2); ezgi(t8+1.5, .095, -.15, 1.05); bas_tel(t8+1.3, b+.6, .44, ('D3', 'A3', 'D4', 'F4', 'C3', 'G3', 'C4', 'E4-40', 'B2-40', 'F3', 'B3-40', 'D4', 'A2', 'E3', 'A3', 'C4'), .15)
[say_(kel('E03', w)+.05, i, .26, -.3+.3*i) for i, w in enumerate(('Bir', 'iki', 'üç'))]; br = kel('E03', 'Bıraktı'); [tik(br+i*.06, .08*(1-.06*i), rg.uniform(-.6, .6), 2600-90*i) for i in range(14)]; ay = kel('E03', 'ayın'); supur(kel('E03', 'gölgeleri')-.2, 2.6, .30, 120, 800); cin('D5', ay+.1, .06, 4.6); cin('A5', ay+.2, .05, 4.6); ney('A4', ay, 2.8, .08, .1, 'B4-40')
# F01: yedi kemer, yedi nota
a, b = Z['F01']; [(def_(a-.5+.27*i, .17+.02*i, 0, 0), cin(n, a-.5+.27*i, .06, 3.4, (-1)**i*.3), tel_(n, a-.5+.27*i, .22, 0)) for i, n in enumerate(('D4', 'E4-40', 'F4', 'G4', 'A4', 'C5', 'D5'))]; kanatlar(a, 2.6, 14, .08, 6.5); supur(b-.3, 2.2, .45, 160, 3000)
# F02 Arayış: yürüyen ağır ritim; bırakılan yük düşer
a, b = Z['F02']; t10 = s_f1.T10(); dt = .24; t = t10+.1; r = 0
while t < Z['F03'][0]-.9: kudum(t, dt, 'D.kD.tk.', .20-.012*min(r, 5)); [tel_(n, t+i*2*dt, .21, -.2+.1*i, 1.9, .5) for i, n in enumerate((('D3', 'A3', 'D4', 'A3'), ('C3', 'G3', 'C4', 'G3'), ('B2-40', 'F3', 'B3-40', 'F3'), ('A2', 'E3', 'A3', 'E3'))[r % 4])]; t += 8*dt; r += 1
kanatlar(t10, Z['F03'][0]-t10, 6, .07, 5); cin('D5', kel('F02', 'Arayış')+.05, .05, 3.6); [ney(n, kel('F02', 'Burada')+d, u, .075, .2, k) for n, d, u, k in (('D5', .1, 1.0, 'C5'), ('C5', 1.1, .6, None), ('A4', 1.7, 1.6, 'B4-40'), ('G4', 4.0, .8, None), ('F4', 4.8, .7, None), ('E4-40', 5.5, 1.7, 'F4'))]
for i, q in enumerate(s_f1.KUSL):
    if q[5]: t = s_f1.birak(i); civ(t, 2500+100*i, 3400, .08, .10, q[1]/1200); def_(t+.72, .20, 0, q[1]/1200); tikirti(t+.72, .35, 7, .13, 1100, 2100)
    else: t = kel('F02', 'orada')-.1+.32*(i % 4); def_(t, .30, 0, q[1]/1200); tel_('D2', t, .20, q[1]/1200, 2.4, .4)
# F03 Aşk: lale tutuşur
a, b = Z['F03']; at = kel('F03', 'ateş')-.35; gc = kel('F03', 'Geçenler')-.5; ruzgar(at, gc+2.2-at, .30, 90, 420); ruzgar(at+.2, gc+2.0-at, .22, 700, 2600); supur(at-.2, 1.8, .55, 140, 2600); [tik(at+.3+(gc+1.8-at)*rg.random(), rg.uniform(.03, .10), rg.uniform(-.8, .8), rg.uniform(700, 1700), .1) for _ in range(190)]
dem(('D2', 'A2', 'E3-40'), at, gc-at+1.8, .14, .2, .3); dt = .165; t = kel('F03', 'Aşk')-.1; r = 0
while t < gc-.1: kanun([['D4', None, 'E4-40', 'F4', None, 'E4-40', 'D4', None], ['F4', None, 'G4', 'A4', None, 'G4', 'F4', None], ['A4', None, 'B4-40', 'C5', None, 'B4-40', 'A4', None], ['G4', 'F4', None, 'E4-40', None, 'D4', None, None]][r % 4], t, dt, .14); kudum(t, dt, 'D.t.D.tk', .17); t += 8*dt; r += 1
du = kel('F03', 'Sonunu'); [tel_(n, du+i*.4, .14, -.5, 2.2, .4) for i, n in enumerate(('F4', 'E4-40', 'D4'))]; supur(gc, 2.4, .6, 220, 5600); cg = gc+1.9; [(cin(n, cg+i*.09, .07, 4.2, -.6+.17*i), tel_(n, cg+i*.09, .22, -.6+.17*i)) for i, n in enumerate(('D4', 'F4', 'A4', 'D5', 'F5', 'A5', 'D6', 'A6'))]; civilti(cg, 2.6, 44, .09); kanatlar(cg-.4, 3.2, 12, .10, 6.5); dem(('D2', 'A2', 'D3', 'F3', 'A3'), cg-.1, b-cg+2.2, .16, .08, .4); pr = kel('F03', 'Çininin'); supur(pr-.1, 2., .34, 900, 7000); [cin(n, pr+.1+i*.13, .045, 4., .6-.24*i) for i, n in enumerate(('A5', 'D6', 'E6-40', 'A6', 'D7'))]; ezgi(cg+.2, .08, -.1, .8)
# F04 Bilgi: dönen karolar; her kuşa kendi sesi
a, b = Z['F04']; dt = .15; hk = kel('F04', '"Herkesin'); bi = kel('F04', 'bin')-.5; t = a-1.4; r = 0; F4 = [['A4', None, 'D5', None, 'C5', None, 'B4-40', None], ['G4', None, 'C5', None, 'B4-40', None, 'A4', None], ['F4', None, 'B4-40', None, 'A4', None, 'G4', None], ['E4-40', None, 'A4', None, 'G4', None, 'E4-40', None]]
while t < hk-.2: kanun(F4[r % 4], t, dt, .15, -.3); (t > bi) and kanun([None]+F4[(r+2) % 4][:7], t, dt, .11, .4); tel_(('D3', 'C3', 'B2-40', 'A2')[r % 4], t, .2); t += 8*dt; r += 1
[tik(bi+(hk-bi-.4)*rg.random(), rg.uniform(.05, .14), rg.uniform(-.8, .8), rg.uniform(1200, 2600)) for _ in range(120)]; cin('G5', kel('F04', 'Bilgi')+.05, .05, 3.4); hs = kel('F04', '"Hangisi'); [civ(hs-.35+i*.14, 2700, 3500, .08, .11, -.4) for i in range(2)]; huthut(hk-.7, 2, .22, .4)
for i in range(10): t = hk+.15*(i % 4)+.05*i; [tel_(n, t+.25*j+.03*i, .13, -.8+.17*i, 1.8, .55) for j, n in enumerate([SAY[(i*3+k_*(1+i % 3)) % 8] for k_ in range(5)])]
dem(('D2', 'A2', 'D3'), hk-.1, b-hk+1.4, .12, .2, .4); ney('A4', hk+.2, 2.0, .08, .1, 'G4'); ney('D5', kel('F04', '"İki')+.1, 1.8, .08, .1, 'C5')
# F05 rüzgâr
a, b = Z['F05']; f6 = z('F06'); tikirti(a-1.9, 1.6, 100, .12); ruzgar(a-1.2, f6-a+1.0, .85, 170, 760); ruzgar(a-.8, f6-a+.4, .40, 900, 3000); [supur(a-.6+i*2.35, 2.6, .50+.04*i, 190, 2600+400*(i % 3), 1 if i % 2 else -1) for i in range(int((f6-a)/2.35))]; dem(('D2', 'G#2', 'D3'), a-.8, f6-a+.6, .17, .2, .35)
s_f2.kur(); KY = sorted(q for I in range(s_f2.IC-7, s_f2.IC+8) for J in range(s_f2.JC-4, s_f2.JC+5) for q in [s_f2.kayip(I, J)] if q); print('rüzgârın aldığı', len(KY))
for i, q in enumerate(KY): tik(q+.1, .11+.04*rg.random(), rg.uniform(-.8, .8), rg.uniform(1100, 2300), .3); i % 3 == 0 and kanat(q, .16, rg.uniform(-.7, .7), .16, 200, 1700); i % 4 == 0 and civ(q, rg.uniform(2400, 3600), 1700, .16, .075, rg.uniform(-.7, .7), .6)
t = a; r = 0
while t < f6-1.2: def_(t, .20+.02*(r % 4), 0, -.2); tel_(('D2', 'D2', 'F2', 'E2-40')[(r//4) % 4], t, .20, 0, 2., .5); t += .62; r += 1
[ney(n, b+.2+d, u, .11, -.1, k) for n, d, u, k in (('D5', 0, 1.6, 'C5'), ('C5', 1.6, .8, None), ('B4-40', 2.4, .8, None), ('A4', 3.2, 2.6, 'B4-40'))]
# F06 dinginlik ve kötü haber
a, b = Z['F06']; ks = kel('F06', 'hepsini'); ko = kel('F06', 'Kötü'); [say_(kel('F06', 'Küçük')+.2+i*.21, i, .13, -.5+.1*i) for i in range(10)]; dem(('A2', 'E3-40'), ko-.4, 3.6, .12, .3, .5); tel_('D3', ko+.05, .22, 0, 3.2, .4); tel_('E3-40', ko+.9, .18, 0, 3.2, .4)
# F07 yitenler: her pano bir nota aşağı
a, b = Z['F07']; dem(('D2', 'A2', 'D3'), a-.6, b-a+1.6, .08, .15, .25); W = [kel('F07', q)-.45 for q in s_f3.SIRA]
for i, (t, N) in enumerate(zip(W, (('A4', 'D3', 'A3', 'F4'), ('G4', 'C3', 'G3', 'E4-40'), ('F4', 'B2-40', 'F3', 'D4'), ('E4-40', 'A2', 'E3-40', 'C4'), ('D5', 'D3', 'A3', 'F4')))): tikirti(t-.05, .8, 22, .11); ney(N[0], t+.25, 2.1 if i < 4 else 2.6, .075, (-.3, .3)[i % 2], None); [tel_(n, t+.2+.34*j, .19, -.2+.2*j, 2.8, .45) for j, n in enumerate(N[1:])]
dalga(W[0]+.1, 2.8, .40); ruzgar(W[1]+.1, 2.8, .30, 500, 2200); ruzgar(W[2], 2.6, .22, 2400, 7000); kanatlar(W[3]+.2, 1.8, 6, .05, 6); w5 = W[4]; [cin(n, w5+.4+i*.3, .045, 2.6, .4*np.sin(i*2)) for i, n in enumerate(('D6', 'A5', 'F6', 'E6-40', 'D6', 'A5', 'C6', 'A5'))]; bulbul(w5+.9, 2.0, .05, .3); un = kel('F07', 'neden'); [tel_(n, un+i*.42, .15*(1-.12*i), .1, 2.6, .45) for i, n in enumerate(('A4', 'G4', 'F4', 'E4-40'))]
# F08 Birlik: bütün sesler tek sese iner
a, b = Z['F08']; kanatlar(a-1.8, 3.0, 20, .08, 6.5); civilti(a-1.6, 3.4, 26, .07); cin('A5', kel('F08', 'Birlik')+.05, .05, 3.4); am = kel('F08', 'ama'); bc = kel('F08', 'bir çıkıyordu'); dt = .17; t = a-1.0; r = 0
while t < am-.1: kanun([['D4', 'A4', None, 'F4', None, 'A4', 'D5', None], ['C4', 'G4', None, 'E4-40', None, 'G4', 'C5', None]][r % 2], t, dt, .14, -.4); kanun([[None, 'F4', None, 'A4', None, 'F4', None, 'A4'], [None, 'E4-40', None, 'G4', None, 'E4-40', None, 'G4']][r % 2], t, dt, .11, .4); tel_(('D3', 'C3')[r % 2], t, .19); t += 8*dt; r += 1
[say_(kel('F08', 'küçük')+.3+.35*i, i, .14, -.6+.25*i) for i in range(5)]; dem(('D3',), am-.3, b-am+2.4, .13, .3, .5); [koy(tel('D4', 1.6, .5), am+i*.24*(1-.02*i), .10+.008*i, -.8+.08*i, .5) for i in range(10)]; cizik(am+.1, bc-am, .12, 0); cin('D5', bc+.1, .09, 5.); tel_('D4', bc+.1, .32, 0, 4., .5); ney('D4', bc+.3, 3.6, .10, 0, 'D4')
# F09 Hayret: düz ile ters aynı anda
a, b = Z['F09']; hs = kel('F09', '"Sen'); bl = kel('F09', '"Bilm'); dt = .21; P1 = ['D4', 'E4-40', 'F4', 'A4', 'G4', 'B4-40', 'A4', 'C5']; P2 = P1[::-1]; t = a-1.2; r = 0
while t < bl+.3: kanun([n if i % 2 == 0 else None for i, n in enumerate(P1)], t, dt, .15, -.6); kanun([None if i % 2 == 0 else n for i, n in enumerate(P2)], t, dt, .15, .6, .4); t += 8*dt; r += 1
for q in (a-1.2, a+.5, a+2.1, hs): tikirti(q, 1.1, 46, .12)
titret('A5', a, 2.4, .03, -.5, 11); titret('G#5', a+1.2, 2.4, .03, .5, 12); dem(('D2', 'G#2'), a-.8, hs-a+.7, .10, .3, .3); dem(('D1', 'D2', 'A2'), hs-.4, 3.4, .22, .2, .5); def_(hs-.05, .34); civ(bl-.3, 2300, 2100, .14, .10, 0, .8); tikirti(bl+.6, 1.4, 60, .12); [tel_(n, bl+.7+i*.19, .16, -.5+.12*i) for i, n in enumerate(('C5', 'F4', 'B4-40', 'D4', 'G4', 'E4-40', 'A4'))]
# F10 Yokluk: ses de çekilir
a, b = Z['F10']; dem(('D3', 'A3'), a-.8, 4.6, .09, .3, .7); [tik(a-1.0+(kel('F10', 'Biz')+.2-a+1.0)*(i/70.)**.8, .10*(1-i/90.), rg.uniform(-.7, .7), 2200-14*i, .3) for i in range(70)]; [tel_(n, a+.2+i*.85, .17-.02*i, 0, 3., .45) for i, n in enumerate(('A4', 'G4', 'F4', 'E4-40'))]
[kanat(b+2.6+i*.30, .11-.018*i, -.5+.25*i, .20, 180, 900) for i in range(4)]                             # sessizlikte tek kanat
# G01 kapı
a, b = Z['G01']; cizik(a-1.2, 1.3, .16, 0); tikirti(a-.1, 1.5, 80, .13, us=.8); def_(a+.05, .34); dem(('D2', 'A2'), a-.2, 6.4, .13, .15, .4); ezgi_tel(a+.8, .5, .19)
# G02 bitkin iniş
a, b = Z['G02']
for n in range(29): t = s_g.inis(n); kanat(t+.2, .10, s_g.yon_(n)*-.4, .16, 160, 900); kanat(t+.55, .09, s_g.yon_(n)*-.3, .16, 160, 900); def_(t+.95, .055, 0, s_g.yon_(n)*-.4)
ka = kel('G02', 'Kanatları'); ney('A4', ka, 1.5, .08, -.1, 'B4-40'); ney('G4', ka+1.6, .9, .08, -.1); ney('F4', ka+2.5, .8, .08, -.1); ney('E4-40', ka+3.3, 2.6, .08, -.1, 'F4'); dem(('D2', 'A2', 'F3'), a, b-a+1.6, .09, .3, .4)
# G03 sayım
TS = s_g.say_an(); [say_(q, i, .11+.004*i if i < 26 else .28, s_g.yon_(i)*-.4) for i, q in enumerate(TS)]; [def_(q, .22) for q in TS[26:]]
# G04 beyaz duvar
a, b = Z['G04']; dem(('D2', 'A2', 'E3-40'), a-.3, 4.4, .16, .3, .4); ruzgar(a-.4, 4.6, .26, 160, 700); tel_('E4-40', b+.15, .20, 0, 3.4, .4)
# G05 bekçi
a, b = Z['G05']; tikirti(z('G05')-2.2, 2.2, 60, .06, 900, 1700); supur(a-.6, 1.6, .5, 60, 420); dem(('D1', 'D2', 'G#2'), a-.4, b-a+1.0, .17, .15, .2); hd = kel('G05', 'Haydi')
for q in (kel('G05', '"Siz kimsiniz')-.35, hd-.1): def_(q, .5); tik(q, .30, .1, 420, .7); def_(q+.03, .3)
[civ(kel('G05', '"Kralımızı')-.3+i*.15, 2500, 3300, .08, .10, -.2) for i in range(2)]; [tel_(n, a+.3+i*1.15, .17, -.2, 3., .4) for i, n in enumerate(('D3', 'E3-40', 'D3', 'G#2', 'D3', 'F3', 'E3-40', 'D3'))]
# G06 pervane
a, b = Z['G06']; [kanat(a-.2+i*.06, .055+.03*np.sin(i*.3), .5*np.sin(i*.2), .045, 700, 3200) for i in range(int((Z['G07'][0]-a+.6)/.06))]; titret('A5', a, 3.6, .035, .1, 15); [tel_(n, a+.2+i*.5, .19, .2*np.sin(i), 2.4, .5) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'B4-40', 'C5'))]; [civ(a-.1+i*.07, rg.uniform(2300, 3300), 3500, .08, .07, rg.uniform(-.8, .8)) for i in range(10)]
# G07 kapı açılır
a, b = Z['G07']; ac = kel('G07', 'açıldı')-.3; supur(ac-.2, 2.8, .7, 90, 6000); def_(ac+.1, .45); def_(ac+.35, .3); dem(('D2', 'A2', 'D3', 'F3', 'A3'), ac, 3.6, .22, .25, .4); [(cin(n, ac+.4+i*.12, .06, 4.4, -.5+.14*i), tel_(n, ac+.4+i*.12, .24, -.5+.14*i)) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'D5', 'F5', 'A5'))]; tikirti(ac+.2, 1.6, 90, .10)
# H01 perdeler
for i in range(s_h.NP): t = s_h.acilis(i); supur(t, 1.2 if i < 2 else .55, .42-.02*i, 500+80*i, 4200+250*i, 1 if i % 2 else -1); cin(('D5', 'E5-40', 'F5', 'G5', 'A5', 'B5-40', 'C6', 'D6', 'E6-40', 'F6', 'G6', 'A6', 'D7')[i], t+.1, .05, 3., 0); tel_(('D3', 'E3-40', 'F3', 'G3', 'A3', 'B3-40', 'C4', 'D4', 'E4-40', 'F4', 'G4', 'A4', 'D5')[i], t+.1, .24, 0)
dem(('D3', 'A3', 'D4'), z('H01')-.4, 7.6, .09, .3, .5)
# H02 kimse yok; ayna
a, b = Z['H02']; [kanat(s_h.varis(n)+q, .08, -.6+.04*n) for n in range(30) for q in (.15, .42)]; [tik(s_h.varis(n)+.9, .06, -.7+.04*n, 2000) for n in range(30)]; ay = s_h.AY(); ney('E4-40', kel('H02', 'göremediler')-.1, 1.6, .07, 0, 'F4'); supur(ay-.2, 1.8, .5, 300, 8000)
[cin(n, ay+.1+i*.06, .075, 5.2, .6*np.sin(i*2)) for i, n in enumerate(('D5', 'A5', 'D6', 'F6', 'A6', 'D7'))]; dem(('D3', 'A3', 'D4', 'A4'), ay, b-ay+2.0, .12, .15, .5)
# H03 aynadakiler
TH = s_h.sayH(); SR_ = [TH[n] for n in s_h.SIRAL]; [say_(q, i, .10+.004*i if i < 27 else .28, .15+.4*((i*7 % 5)/5.)) for i, q in enumerate(SR_)]; [def_(q, .22) for q in SR_[27:]]
# H04 otuz: eksik nota
t = TH[s_h.KN]; [(cin(n, t+i*.02, g, 6., p)) for i, (n, g, p) in enumerate((('D5', .12, 0), ('D6', .07, .2), ('A5', .06, -.2)))]; tel_('D4', t, .40, .2, 4.5, .5); tel_('D3', t, .30, .1, 4.5, .4); tik(t, .30, .2, 1500, .7); [tik(t+.75+i*.24, .10, (-.12, .12)[i % 2], 2400, .3) for i in range(8)]
# H05 gaga gagaya
a, b = Z['H05']; e5 = kel('H05', 'Eksik'); [say_(kel('H05', 'Dışarıda')+.02*n, n, .035, -.7+.02*n) for n in range(29)]; [say_(kel('H05', 'Aynada')+.02*n, n, .035, .1+.02*n) for n in range(30)]; dem(('D3', 'A3'), e5-.8, b-e5+3.4, .09, .3, .5); [koy(tel(n, 2.8, .6), e5-.1+d, .19, 0, .6) for n, d in (('D5', 0), ('F5', .42), ('E5-40', .84), ('D5', 1.26), ('C5', 1.9), ('A4', 2.4), ('B4-40', 3.0), ('A4', 3.5), ('G4', 4.0), ('F4', 4.5), ('E4-40', 5.0), ('D4', 5.8))]; tik(b+.4, .16, 0, 1900, .6)
# H06 oyun
a, b = Z['H06']; dt = .20; t = a-.6; r = 0; bi_ = kel('H06', 'sî murg.')
while t < bi_-.3: kanun([['D4', None, 'F4', None, 'A4', None, 'F4', None], ['C4', None, 'E4-40', None, 'G4', None, 'E4-40', None], ['B3-40', None, 'D4', None, 'F4', None, 'D4', None], ['A3', None, 'C4', None, 'E4-40', None, 'G4', None]][r % 4], t, dt, .13); tel_(('D3', 'C3', 'B2-40', 'A2')[r % 4], t, .19); kudum(t, dt, 'D...t.k.', .11); t += 8*dt; r += 1
for q, n in ((kel('H06', 'sî demek'), 'D5'), (kel('H06', 'murg.'), 'A5')): cin(n, q, .07, 3.4, 0); tik(q, .18, 0, 1500, .5)
[tik(kel('H06', 'Otuz kuş')-.2+i*.05, .08, rg.uniform(-.7, .7), 1300+30*i) for i in range(30)]; cin('D5', bi_+.05, .06, 3.); cin('A5', bi_+.05, .06, 3.)
# H07 büyük kuş: bütün çalgılar, ezgi ilk kez tamam
dn = s_h.DON(); tikirti(dn, 1.5, 180, .17, 900, 2600); supur(dn-.5, 2.2, .7, 100, 5200); g0 = dn+1.0; [def_(g0+d, v) for d, v in ((0, .5), (.03, .4), (1.6, .3), (3.2, .34), (4.8, .3))]; dem(('D1', 'D2', 'A2', 'D3', 'F3', 'A3', 'D4'), g0-.4, 7.4, .27, .12, .35); [(tel_(n, g0+i*.05, .30, -.6+.13*i, 4.5), cin(n, g0+i*.05, .06, 5., -.6+.13*i)) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'D5', 'F5', 'A5', 'D6'))]
ezgi(g0+.1, .14, -.2, .80, 0, True); ezgi(g0+.1, .085, .25, .80, 1, True); kanatlar(g0+.2, 3.4, 30, .10, 5.2); civilti(g0+.6, 4.6, 70, .07); [supur(g0+1.1+i*1.4, 1.3, .34, 90, 900) for i in range(3)]
dt = .16; t = g0+.1; r = 0
while t < g0+6.0: kanun([['D4', 'F4', 'A4', 'D5', 'A4', 'F4', 'A4', 'D5'], ['C4', 'G4', 'C5', 'E5-40', 'C5', 'G4', 'C5', 'E5-40'], ['B3-40', 'F4', 'B4-40', 'D5', 'B4-40', 'F4', 'B4-40', 'D5'], ['A3', 'E4-40', 'A4', 'C5', 'A4', 'E4-40', 'A4', 'C5']][r % 4], t, dt, .19*(1 if r < 3 else .75), -.3); kudum(t, dt, 'D.tkD.t.', .22*(1 if r < 3 else .7)); t += 8*dt; r += 1
# H08 bakarlar; küçük kuş göze konar
a, b = Z['H08']; dem(('D2', 'A2', 'D3'), a-.8, b-a+3.2, .10, .2, .3); [(cin(n, q+.7, .06, 4., p), tel_(n2, q+.7, .24, p, 3.4)) for q, n, n2, p in ((kel('H08', 'Aynaya'), 'D5', 'D4', .5), (kel('H08', 'Kendilerine'), 'A5', 'A3', -.5))]; ym = kel('H08', 'Yirmi'); [tel_(n, ym+i*.55, .16, -.2, 2.6, .45) for i, n in enumerate(('F4', 'E4-40', 'D4', 'C4', 'E4-40'))]; [civ(kel('H08', '"Beni')-.3+i*.16, 2700, 3300, .08, .09, 0) for i in range(2)]; ko = s_h.KON(); [kanat(ko-.8+i*.15, .2, -.2) for i in range(5)]; tik(ko+.03, .26, 0, 1500, .6)
g0 = ko+.15; supur(g0-.1, 1.6, .5, 200, 6000); [(tel_(n, g0+i*.06, .27, -.5+.12*i, 4.4), cin(n, g0+i*.06, .055, 5., -.5+.12*i)) for i, n in enumerate(('D3', 'A3', 'D4', 'F#4-20', 'A4', 'D5', 'F#5-20', 'A5', 'D6'))]; dem(('D2', 'A2', 'D3', 'F#3-20', 'A3'), g0-.1, 5.2, .20, .1, .5); ney('D5', g0+.5, 2.8, .10, 0, 'C5')
# H09 tüy iner, ışık söner
a, b = Z['H09']; ta = s_h.TUYA(); sn = Z['H10'][0]-.7; [supur(ta+.3+i*1.35, 1.25, .13, 900, 5200, 1 if i % 2 else -1) for i in range(int((sn-ta)/1.35))]; dem(('D2', 'A2'), a-.6, sn-a+.6, .10, .2, .6); ezgi(a+.1, .075, .1, 1.15, 0, True); [tel_(n, a+.2+i*.66, .17*(1-.055*i), .3*np.sin(i), 2.8, .45) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'C3', 'G3', 'E4-40', 'G3', 'B2-40', 'F3', 'D4', 'A3', 'D3'))]; [tik(a+1.6+(sn-a-1.6)*(i/60.)**.8, .08, rg.uniform(-.7, .7), 1900-15*i) for i in range(60)]; cin('D6', kel('H09', 'sır')+.05, .06, 4.)
# H10 karanlık: hiçbir şey. H11: tek karo
a = kel('H11', 'Onu')+.05; tik(a+.02, .26, -.15, 1700, .7); cin('D5', a+.05, .07, 5.); [tik(a+.75+i*.24, .11, -.15, 2400, .3) for i in range(10)]; civ(a+2.2, 2600, 3300, .10, .10, -.15, .6); a2 = a+1.5; cin('A5', a2+.3, .06, 5., .3); cin('D6', a+3.4, .07, 5., .3); supur(a2, 1.4, .14, 1500, 7000)
dem(('D3', 'A3'), a+1., T-a-1.2, .08, .25, .3); [tel_(n, a+3.6+i*.62, .17*(1-.02*i), .3*np.sin(i*1.3), 3., .45) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'F4', 'E4-40', 'C4', 'D4', 'A3', 'D3'))]; ezgi(a+4.0, .07, 0, .95, 0, True); tik(T-1.9, .12, -.15, 2400, .6); tik(T-1.65, .10, -.15, 2400, .6)
# ---- sessizlikler: Yokluk ve karanlık gerçekten boş kalır
def sus(a, b, tk=(), fd=.35):
    for bus in ('mz', 'ef'):
        if bus in tk: continue
        for x in M[bus]: i, j, f = int(a*SR), int(b*SR), int(fd*SR); x[i-f:i] *= np.linspace(1, 0, f); x[i:j-f//4] = 0; x[j-f//4:j] *= np.linspace(0, 1, f//4)
sus(Z['F10'][1]+1.6, Z['G01'][0]-1.25, ('ef',), .9); sus(Z['H10'][0]-.35, Z['H11'][0]-.02, (), .3)
if __name__ == '__main__':
    w = wave.open(sys.argv[1]); v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; assert w.getframerate() == SR and w.getnchannels() == 1; v = v.copy(); rm = lambda x: np.sqrt((x[np.abs(x) > .012]**2).mean()); R = {i: rm(v[int(q[0]*SR):int(q[1]*SR)]) for i, q in Z.items()}; o_ = np.median(list(R.values())); K = np.ones(len(v))
    for i, q in Z.items(): K[int((q[0]-.12)*SR):int((q[1]+.35)*SR)] = np.clip((o_/R[i])**.8, .62, 1.75)
    kn = int(.05*SR); v *= np.convolve(K, np.ones(kn)/kn, 'same'); r = np.sqrt((v[np.abs(v) > .02]**2).mean()); print('söz rms', round(r, 3), {i: round(20*np.log10(x/o_), 1) for i, x in R.items() if abs(20*np.log10(x/o_)) > 2}); X = bitir(sys.argv[2], -14.2, v*(.135/r), .9, float(sys.argv[3]) if len(sys.argv) > 3 else .85, .40); print('tamam', round(T, 2), 'tepe', round(20*np.log10(np.abs(X).max()), 2))

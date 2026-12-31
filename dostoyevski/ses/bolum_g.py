"""G: gerçek beş dakika. Son dakikanın sekiz resmi, yaz ezgisinin ilk sekiz notasıdır; aynı notalar filmin kalanında o küçük şeyler geçerken yeniden duyulur."""
from bolum_def import *; from saat import T0
SON_ = [253.8, 260.8, 267., 273., 279., 285., 290.2, 295., 300.4]
NOTA = dict(kubbe='A5', duman='G5', tane='F5', serce='C5', cocuk='D5', asker='F5', ari='Bb5', kubbe2='A5')
def isaret(ad, t, g=.10): kutu(NOTA[ad], t, g, .1, .9, 3.6)                                 # küçük şeyin notası, uzaktan
def tane_s(t, g=.03): [kutu(n, t+.05*i, g*(1-.25*i), .1, .9, 2.) for i, n in enumerate(('F7', 'C8', 'A7'))]
def g_(o):
    G = lambda s: o+T0+s
    ruzgar(G(-1), 304, .055, 190, 900, 71, .7); [uultu(G(a), 30, .011, 72+i) for i, a in enumerate((0, 28, 56, 84, 112))]
    # dakika başları: kalan dakikalar kadar çan
    for k in (1, 2, 3, 4): [kutu('D5', G(60*k-.6+.34*i), .11, -.3+.2*i, .8, 2.2) for i in range(5-k)]; P_('D2', G(60*k-.6), .11)
    # 0-25 arkadaşlara: kış ezgisi ağır, tek tek
    q = .92; ezp(KIS, G(1.2), q, 0, 17, .085, 0, .25); vals(KIS_A, G(1.2), q, 0, 8, .055); h = o+kel('G02', 'sarıldı'); [kumas(h+.3*i, .8, .05, -.2+.2*i) for i in range(2)]; [mir(h+.2+.4*i, 1.6, .030, -.3+.6*i, 112+20*i, 80+i) for i in range(2)]; kumas(o+kel('G02', 'Sonra Durov'), .8, .05, .2); yayli('A3', G(4), 9, .022, -.2, atak=2.5); yayli('F3', G(12), 11, .022, .2, atak=2.5)
    nd = o+s0('G03')-5.9; [mir(nd+x+y, .26, .014, p, f, 170+i, False) for i, (x, y, p, f) in enumerate(((1.2, 0, -.3, 108), (1.2, .06, .3, 134), (2.7, 0, -.3, 110), (2.7, .06, .3, 130)))]; [nefes_s(nd+3.7+.33*i, .045*.85**i, -.2+.4*(i % 2), .3) for i in range(7)]
    # 25-31 soru: boşluk
    a = o+s0('G03'); P_('E4', a+1.7, .09); P_('A4', a+2.3, .09); P_('G4', a+3.4, .08)
    # 31-73 merak: çimdikli, hafif, hep yükselen soru
    m = G(32.); D = (('D4', 'F4', 'A4', 'E5'), ('C4', 'E4', 'G4', 'D5'), ('Bb3', 'D4', 'F4', 'C5'), ('A3', 'C#4', 'E4', 'Bb4'))
    for i in range(10):
        T = m+i*3.9; [pizz(n, T+.42*j, .115, -.35+.22*j) for j, n in enumerate(D[i % 4])]; pizz(mid(D[i % 4][0])-12, T, .12, 0); (kutu(mid(D[i % 4][3])+12, T+1.72, .05, .4, .9) if i % 2 else None); (yayli(D[i % 4][1], T, 3.6, .016, .1, atak=1.2) if i > 2 else None)
    kagit_s(o+kel('G05', 'kitabın'), .7, .04, .3); kumas(o+kel('G05', 'atkıyı'), .7, .04, -.2); d = o+kel('G06', 'Dört'); [P_(n, d+.2+.5*i, .08, 0) for i, n in enumerate(('D4', 'F4', 'A4', 'D5'))]
    yayli('D4', o+s1('G06')+.6, s0('G07')-s1('G06')+.6, .016, -.2, atak=2.4, birak=2.); yayli('A3', o+s1('G06')+2., s0('G07')-s1('G06')-.8, .018, .2, atak=2.4, birak=2.); P_('A4', o+s1('G06')+2.6, .06, 0); P_('E4', o+s1('G06')+5., .055, .1)
    # 73-97 toz: iki inanç
    t = o+s0('G07'); akor(('D3', 'A3', 'F#4', 'D5'), o+kel('G07', '"Mesih')-.8, 5., .030, atak=1.8, birak=3.); koro('A3', o+kel('G07', '"Mesih')-.6, 4.4, .024, atak=2., birak=3.); u = o+kel('G08', '"Bir avuç'); P_('D3', u, .12, 0, .3); P_('Ab3', u+.06, .09, .1, .3); fis(u+.4, 4.2, .038, .2, 500, 3000, .5); [kutu(n_, u+.9+.41*i, .035-.003*i, .2-.12*i, .8, 1.6) for i, n_ in enumerate(('A5', 'F5', 'D6', 'A5', 'E6', 'D5'))]; yayli('Ab3', u+.3, 5., .018, .2, atak=1.6, birak=2.4)
    # 97-117 direkler: söz yok
    koro('D2', G(97), 19, .10, atak=3., birak=3.); koro('A2', G(101), 14, .075, .2, atak=3., birak=3.); [kalp(G(98+1.15*i), .10+.004*i) for i in range(16)]; yayli('Eb4', G(104), 10, .015, .3, atak=4., birak=3.); yayli('D4', G(98), 17, .018, -.3, atak=4., birak=3.); [tufek(G(108+.5*i+.13*(i % 2)), .05, -.6+.3*i) for i in range(4)]
    dk = o+s1('G08')+4.8; [kumas(dk+3.+3.6*i, .9, .055, .1+.15*i) for i in range(3)]; [adim_kar(t_, .055, .1) for a_, b_ in ((.1, 2.5), (4.5, 6.1), (8.1, 9.7), (11.7, 15.)) for t_ in np.arange(dk+a_, dk+b_, .56)]
    # 118-147 kendine: soru
    e = G(122.5); [P_(n, e+1.7*i, .085, -.2+.1*(i % 4)) for i, n in enumerate(('D4', 'A4', 'E4', 'Bb4', 'F4', 'C5', 'E4', 'A4', 'D4', 'G4', 'C#4'))]; [P_(n, e+3.4*i, .09, -.3) for i, n in enumerate(('D3', 'C3', 'Bb2', 'A2', 'G2', 'A2'))]; akor(('D3', 'A3'), e, 9., .022, atak=3.); w = o+kel('G12', 'Kim?'); kutu('E6', w, .06, -.4, .9); kutu('D6', o+kel('G12', 'Nerede'), .06, .4, .9); c = o+s0('G13'); P_('A2', c+.2, .11); fis(c+.9, 1.8, .04, 0, 400, 3000, .8)
    # 147-188 ağabey: at arabası, yol; yaz ezgisi usul
    y = G(147.2); at_yur(y, 18.5, .27, .05, -.3, .3); tekerlek(y, 18.5, .035, -.3, .3); q = .56; ezp(YAZ, y+.6, q, 0, 17, .10, -1); vals(YAZ_A, y+.6, q, 0, 8, .055); kalem_s(o+kel('G14', 'şiir')-.6, 1.6, .035, -.3); v = o+kel('G14', 'Venedik'); [koy(np.sin(2*np.pi*hz(n)*np.arange(int(1.6*SR))/SR)*np.exp(-np.arange(int(1.6*SR))/SR*2.4), v+.32*i, .02, .3, .8) for i, n in enumerate(('F5', 'A5', 'C6', 'A5', 'F5'))]; akor(('F3', 'C4', 'A4'), y+14.2, 5., .04, atak=1.4, birak=1.6)
    z = o+s0('G15'); oda(z-1.2, 9, .022); [cekic(z+3.1+.24*i, .012, .3) for i in range(5)]; [P_(n, z+.3+.75*i, .08, .1) for i, n in enumerate(('F3', 'A3', 'C4', 'E4', 'D4'))]
    s = o+s0('G16'); akor(('Bb2', 'F3', 'D4', 'A4'), s-.4, 4.6, .055, atak=1.4); akor(('C3', 'G3', 'E4', 'Bb4'), s+3.6, 3.2, .055, atak=1.); akor(('F2', 'C3', 'A3', 'F4'), s+6.4, 5.2, .06, atak=1., birak=2.4); ezy(YAZ, s+.2, .62, 0, 10, .05)
    yayli('F3', z+3.2, s-z-2.4, .022, -.2, atak=1.4, birak=1.4); yayli('C4', z+4.2, s-z-3.4, .016, .2, atak=1.6, birak=1.4); P_('A3', z+4.7, .07, .1); P_('F4', z+6.3, .06, .15); P_('C4', z+8.0, .055, 0)      # çay içilirken oda boşalmasın
    # 190-211 beyaz gece: kuşlar, zil, iki genç
    n0 = o+s0('G17'); r = o+kel('G17', 'Zil'); [kus(n0+.6+1.1*i, .010, -.6+.25*i, 2) for i in range(6)]; akor(('F3', 'C4', 'A4', 'E5'), n0-.6, r-n0+.2, .032, atak=2., birak=.6); [cekic(r+.13*i, .035, .5) for i in range(7)]; surgu(r+.62, .05, .4, .3); gicir(r+.72, .6, .035, .4, 240); [adim_tas(r+1.2+.27*i, .05, .5-.1*i, .3) for i in range(8)]; [adim_tas(G(210.4)+.29*i, .045, 0+.12*i, .3) for i in range(7)]; kapi_s(G(213.0), .06, .4, .3); k = o+kel('G17', 'boynuna'); q = .30; ezgi(YAZ, r+.9, q, 0, 17, g=.14); ezgi(YAZ, r+.9+24*q, q, 0, 12, g=.11); [pizz(n, r+.9+q*3*i+q*j, .10, -.2+.2*j) for i, A in enumerate(YAZ_A+YAZ_A[:4]) for j, n in enumerate(A)]; [kumas(k+.3*i, .7, .045, -.2+.2*i) for i in range(3)]; [mir(k+.2*i, 2., .02, -.4+.8*i, 125+25*i, 90+i) for i in range(2)]
    # görüntünün küçük sesleri: müsvedde, şiş, dört mum
    kalem_s(G(28.6), 4.2, .035, .25); og = o+kel('G05', 'Belki o')-.2; [cekic(og+.46*i+.05*(i % 3), .011, -.25+.5*(i % 2)) for i in range(9)]; md = o+kel('G18', 'Ne oldu')-.1; mt = (s1('G18')+.5-kel('G18', 'Ne oldu'))/4; [(fis(md+mt*(j+1)-.05, .5, .024, -.45+.3*j, 400, 2400, .5), kutu(n, md+mt*(j+1), .05, -.45+.3*j, .8, 2.)) for j, n in enumerate(('D5', 'C5', 'Bb4', 'A4'))]
    # 211-223 dört yıl: aynı ezgi ağırlaşır, dağılır
    f = o+s0('G18'); ezp(YAZ, f-.6, .95, 0, 7, .085, -1); [P_(n, f+.2+2.3*i, .10, -.3) for i, n in enumerate(('D3', 'C3', 'Bb2', 'A2'))]; yayli('D4', f+1, 8, .02, .2, atak=3.); fis(o+kel('G18', 'geçip') if 'geçip' in SOZ_G18 else o+s1('G18')-1.4, 2.4, .05, 0, 300, 3000, .7)
    # 223-242 ya ölmesem: altın dakikalar takılır; tek yükseliş
    b0 = o+s0('G19'); b1 = o+s0('G20'); N = 60
    for i in range(N): kutu(('D5', 'F5', 'A5', 'D6', 'F6')[(i*3) % 5 if i > 30 else i % 4], b0-.6+(b1-b0+.4)*(i/N)**.72, .022+.040*i/N, -.7+1.4*(i*11 % N)/N, .7, 1.4)
    [yayli(n, b0-.6+2.3*i, b1-b0+.5-2.3*i, .028+.004*i, -.4+.2*i, atak=2.6, birak=.5) for i, n in enumerate(('D3', 'A3', 'D4', 'F#4', 'A4'))]; koro('D3', b0+8, b1-b0-8, .07, atak=4., birak=.4); [kalp(b0+4+1.05*i, .06+.006*i) for i in range(int((b1-b0-4)/1.05))]
    from s_g import SAY_T
    [(kutu(n_, o+t_, .115, .35, 1., 2.4), P_(mid(n_)-12, o+t_, .05, .2)) for n_, t_ in zip(('D4', 'E4', 'F4', 'G4', 'A4', 'Bb4', 'C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'Bb5', 'C6', 'D6'), SAY_T())]
    from s_g import KUS_T
    ruzgar(o+KUS_T()-.5, 6., .05, 180, 900, 143); yayli('D2', o+KUS_T(), 5., .03, 0, atak=1.6, birak=1.8)
    # 242-249 öfke: kopar
    x = b1; [P_(n, x+.1, .20, p, .8) for n, p in (('D2', -.3), ('A1', -.2), ('Eb3', .1), ('G#3', .2))]; gum(x+.1, .28); koro('Eb2', x, 5.6, .11, atak=.3, birak=1.); [vurus(x+.6+.5*i, .10+.022*i, .4) for i in range(10)]; yayli('Eb4', x+.4, 4.8, .035, .2, atak=2.5, birak=.15); yayli('D4', x+.4, 4.8, .035, -.2, atak=2.5, birak=.15); P_('D2', o+s1('G20')+.15, .24, 0, .8)
def son_dakika(o):
    """Söz de eşlik de yok: her şeyin kendi sesi ve tek notası. Notalar sönmez, üst üste biner."""
    G = lambda s: o+T0+s; A = list(zip(NOTA, SON_)); c = [G(s) for _, s in A]
    for i, (ad, s) in enumerate(A):
        t = G(s)+.35; g_ = (.10, .12, .14, .16, .175, .19, .205, .22)[i]; kutu(NOTA[ad], t, g_, -.2+.06*i, 1., 5.); kutu(mid(NOTA[ad])-12, t+.02, g_*.45, .1, 1., 5.); yayli(mid(NOTA[ad])-12, t+.1, G(300.2)-t-.5, .013+.0015*i, -.6+.17*i, atak=2.4, birak=.25, parlak=.8)
    [yayli(n, G(a), 300.-a, g, p, atak=4., birak=.25) for n, a, g, p in (('F2', 267, .03, -.3), ('C3', 279, .028, .3), ('F3', 285, .026, 0))]
    can(c[0]+1.4, .035, 'A3', .3, 7.); fis(c[1]+.2, 5., .030, -.4, 200, 1300, 1.); tane_s(c[2]+1.1, .05); nefes_s(c[2]+2.8, .05, -.1, 1.8)
    [kus(c[3]+a, .055, p, n) for a, p, n in ((.5, -.4, 2), (2.0, -.1, 3), (3.9, .3, 2))]; [cekic(c[3]+.88+1.28*i, .022, -.3+.3*i) for i in range(2)]; kumas(c[3]+3.7, .4, .03, .2); kanat_s(c[3]+4.9, .9, .046, .5, y=.75); kanat_s(c[0]+2.1, 1.0, .026, .3, y=.9); fis(c[0]+3.2, 1.3, .03, .2, 400, 2200, .6); kanat_s(c[0]+5.6, .9, .024, -.3, y=.9); [kanat_s(c[1]+1.1+.5*i, .5, .016, -.6+.2*i, 6, .8) for i in range(7)]; [kutu(n_, c[2]+4.9+.13*i, .035, .1, .9, 2.) for i, n_ in enumerate(('C7', 'F6'))]; ruzgar(c[4], 6, .03, 500, 1800, 95); [kumas(c[4]+.8+1.21*i, .4, .022, .2) for i in range(4)]; nefes_s(c[4]+1.7, .035, .25, .7); nefes_s(c[4]+3.6, .035, .2)
    tikirti(c[5]+.2, 4.6, .07, .2); nefes_s(c[5]+.7, .07, .1, .7); nefes_s(c[5]+2.0, .07, .1, .7); nefes_s(c[5]+3.4, .07, .1, .7); ari_s(c[6]-.1, 4.9, .085, -.5, .6); fis(c[7]+1., 4., .04, 0, 300, 2600, .5); [kutu(n, c[7]+1.4+.42*i, .07+.01*i, -.5+.12*i, .9, 4.) for i, n in enumerate(('F4', 'A4', 'C5', 'F5', 'A5', 'C6', 'F6'))]
from saat import SOZ; SOZ_G18 = SOZ['G18']

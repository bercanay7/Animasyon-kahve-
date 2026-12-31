"""A2, D, E, F: açılışın devamı, meydan, yaz, hüküm."""
from calgi2 import *; from bolum_abc import s0, s1, kel
P_ = lambda n, t, g=.1, p=0., sert=.25, s=5.: piyano(n, t, g, p, s, sert=sert)
def ezp(E, t, q, a=0, b=99, g=.1, okt=0, sert=.3): return ezgi(E, t, q, a, b, cal=lambda n, T, G, p: piyano(n, T, G, p, sert=sert), g=g, okt=okt)
def ezy(E, t, q, a=0, b=99, g=.045, okt=0, yol=1.):
    for n, d in E[a:b]: yayli(mid(n)+12*okt, t, d*q*1.06*yol, g, .1, atak=.10, birak=.35); t += d*q
    return t
def a2(o):
    a = o+s0('A02'); akor(('D2', 'A2', 'D3', 'F3'), a-.4, 6., .05, atak=1.4, birak=1.8); ruzgar(a-.6, 12, .06, 200, 1100, 31)
    for w, n in (('Ölecekti', 'A4'), ('İki dakikasını', 'D4'), ('iki dakikasını', 'F4'), ('Kalanında', 'A4')): t = o+kel('A02', w); kutu(n, t, .2, 0, .7); P_(mid(n)-24, t, .10); pirilti(t+.1, .012, -.2, 2)
    akor(('G2', 'D3', 'Bb3'), o+kel('A02', 'İki'), 3.2, .04); akor(('A2', 'E3', 'C#4'), o+kel('A02', 'Kalanında'), 3.4, .045, birak=1.4)
    b = o+s0('A03'); e = o+s1('A03')
    for i in range(24): kutu(('D5', 'F5', 'A5', 'D6')[i % 4], b+.3+(e-b-.2)*(i/24)**.8, .045+.05*i/24, -.6+1.2*(i*7 % 24)/24, .7, 1.2)
    yayli('D3', b, e-b+.3, .03, -.3, atak=2.); yayli('A3', b+2, e-b-1.7, .03, .3, atak=2.); yayli('D4', b+4, e-b-3.7, .028, 0, atak=2.); fis(e-1.2, 1.9, .07, 0, 500, 7000, .7)
    y_ = o+kel('A03', 'Ya'); [kutu(n, y_+.35+.26*i, .11, -.3+.12*i, .6) for i, n in enumerate(('D5', 'F5', 'A5', 'C6', 'D6', 'F6'))]; [kumas(y_+.2+.5*i, .4, .014, .2*i-.2) for i in range(4)]; kus(y_+1.3, .020, .3, 2)      # direkler dal verir
    c = o+s0('A04'); [kutu(n, c+.04*i, .16, -.5+.2*i, .9, 3.4) for i, n in enumerate(('D4', 'A4', 'D5', 'F#5', 'A5', 'D6'))]; akor(('D2', 'A2', 'F#3', 'D4'), c-.05, 2.4, .10, atak=.25, birak=1.6); gum(c, .16)
    d = o+s0('A05'); cingirak(d-.2, 5., .42, .022, -.2); ruzgar(d-.8, 11, .05, 250, 1200, 33); ezgi(KIS, d+.6, .52, 0, 17, g=.13); vals(KIS_A, d+.6, .52, 0, 6, .05); t = o+kel('A05', 'Gerçekten'); gicir(t-.3, .5, .03, .1, 420); pirilti(t+.1, .035, .1, 6); akor(('F3', 'A3', 'C4'), t, 2.6, .035)
def d_(o):
    a = o+s0('D01'); kapi_s(a-1., .20, -.2); gicir(a-.9, .8, .06, -.1, 200); ruzgar(a-.7, o+s1('E01')-a+1, .10, 200, 1300, 41, .6); uultu(a-.2, o+s1('D06')-a+1.5, .032, 41); g = o+kel('D01', 'yeni')
    akor(('D3', 'A3', 'D4', 'F#4'), g-.6, 5.5, .055, atak=1.6, birak=2.); ezy(YAZ, g+.2, .62, 0, 4, .035, -1); at_nefes(a+1.6, .05, .6); kus(g+1.6, .012, .6, 2)
    b = o+s0('D02'); akor(('Bb2', 'F3', 'D4', 'A4'), b, 5.4, .045, atak=1.6, birak=1.6); nefes_s(b+.8, .06, .1, 1.6); fis(o+kel('D02', 'Sarhoş')-.3, 2.6, .035, 0, 300, 2500)
    c = o+s0('D03'); k = o+kel('D03', 'Koşup'); [P_(n, c+.3+.55*i, .10, -.3+.12*i) for i, n in enumerate(('D4', 'F4', 'A4', 'G4'))]; [adim_kar(k-.5+.19*i, .11, -.5+.09*i) for i in range(9)]; [kumas(k+.25+.35*i, .5, .05, -.4+.3*i) for i in range(4)]
    [mir(k+.3+.22*i, 3.2, .034, -.7+.28*i, 104+17*(i*3 % 5), 60+i) for i in range(6)]; akor(('F3', 'C4', 'A4', 'F4'), k-.2, 3.8, .06, atak=.6, birak=1.); ezy(YAZ, k, .40, 0, 8, .05)
    e = o+s0('D04'); at_yur(e-.9, 2.1, .24, .15, -.9, .1); at_nefes(e+.5, .06, .3); V = o+kel('D04', '"Vedalaşmak'); koro('D2', e-.6, 6.8, .11, atak=.8); gum(e+1.2, .15); P_('D2', V, .2, -.2, .6); bagir(V-.42, .020, .3, 120, .4); [P_('C#2', o+kel('D04', '"Dizin'), .18, -.1, .6)]
    h = o+s0('D05'); P_('D3', h+.1, .09); P_('A3', h+.7, .08); t = o+kel('D05', 'Merhaba'); [P_(n, t+.09*i, .10, -.2+.15*i) for i, n in enumerate(('F3', 'C4', 'A4', 'F5'))]; kumas(h+1.1, .7, .04, 0)
    m = o+s0('D06'); koro('D2', m-.6, 9.6, .10, atak=2.); koro('A2', m+3, 6, .07, .2, atak=2.); w = o+kel('D06', 'üç direk'); [vurus(w+.55*i, .16-.02*i, .6) for i in range(3)]; [adim_tas(m+6.0+.24*i, .05, -.5+.05*i, .3) for i in range(18)]; yayli('F3', m+1, 7, .02, .3, atak=2.5)
def yaz_yatak(a, b, g=1.): cirpi(a, b-a, .011*g); ot(a, b-a, .020*g, -.3)
def e_(o):
    a = o+s0('E01'); ruzgar(a-1., o+s0('E03')-a+.6, .07, 200, 1100, 47, .6); [adim_tas(a+.561*i, .13*(1 if i < 3 else .8**(i-2)), min(.8, -.1+.24*i), .3) for i in range(-1, 6)]; mir(o+kel('E01', 'fısıldayabilirdin'), 1.7, .040, .1, 110, 8, True); P_('D3', a+.4, .08); P_('F3', a+2.0, .07); P_('A3', a+3.6, .07); h = o+kel('E02', 'Hikâyesini'); mir(h-2.6, 3.4, .036, .15, 110, 9, True); fis(h-.6, 2.6, .05, 0, 600, 5000, .8); pirilti(h+.2, .02, .2, 5)
    y0 = o+s0('E03')-1.; y1 = o+s1('E09')+.8; yaz_yatak(y0, o+s0('E08')); yaz_yatak(o+s0('E08')-1, y1, .5)
    q = .50; t = y0+.7                                                                     # yaz ezgisi önce kutuda, sonra piyanoda, sonra yaylılarda
    ezgi(YAZ, t, q, g=.17); vals(YAZ_A, t, q, 0, 8, .075); g = o+kel('E03', 'gülüyormuş'); [mir(g-.8+.3*i, 1.3, .012, .5+.1*i, 230+30*i, 70+i) for i in range(3)]; P_('A4', o+kel('E03', 'gülmüyormuş'), .09, .3)
    b = o+s0('E04'); m = o+kel('E04', 'mektup'); kagit_s(m, .8, .07, .1); akor(('Bb2', 'F3', 'D4'), b, 3.2, .035); akor(('G2', 'D3', 'Bb3'), m+.2, 3.2, .035); v = o+kel('E04', 'vay'); P_('A2', v, .11, -.2, .5); P_('C#3', v+.05, .08, 0, .5); [adim_kar(o+kel('E04', 'Çocuk')-.2+.2*i, .05, -.3+.1*i) for i in range(5)]
    c = o+s0('E05'); P_('D4', c+.3, .08); P_('E4', c+1.0, .08); P_('F4', c+1.7, .08); P_('Bb3', o+kel('E05', 'Vermesem'), .08, .2); P_('G3', o+kel('E05', 'Vermesem')+.05, .07); k = o+kel('E05', 'Koşmuş'); son = o+kel('E05', 'mektubu')
    [ot(k+.21*i, .16, .06, -.4+.05*i) for i in range(int((son-k)/.21))]; ezgi(YAZ, k-.1, .21, 0, 17, g=.16); [pizz(n, k-.1+.21*3*i+.21*j, .10, -.2+.2*j) for i, A in enumerate(YAZ_A) for j, n in enumerate(A)]; kagit_s(son+.3, .6, .06, .1); akor(('F3', 'C4', 'A4'), son+.4, 3., .05, atak=.8); pirilti(son+.8, .02, .2, 5)
    d = o+s0('E06'); akor(('Bb2', 'F3', 'D4'), d, 3.8, .035, atak=1.4); akor(('F2', 'C3', 'A3'), d+3.6, 4., .035, atak=1.4); ezp(YAZ, d+.4, .62, 7, 12, .08); ot(o+kel('E06', 'uzanmış'), .8, .05, -.2); nefes_s(o+kel('E06', 'uyuyormuş'), .04, -.2, 1.8)
    z = o+s0('E07'); ari_s(z-.4, 6.6, .038, -.7, .5); kutu('Bb5', o+kel('E07', 'altın bir'), .15, .1, .8); [ef(alcak(bant(gur(int(.2*SR)), 380, 1700), 2400)*np.sin(np.pi*np.linspace(0, 1, int(.2*SR)))**2, o+kel('E07', 'sallamış')+.23*i, .035, .3) for i in range(4)]; w = o+kel('E07', 'düşmüş'); kagit_s(w-.5, .7, .06, .1); P_('A4', w, .1, .1); P_('F4', w+.05, .08)
    x = o+s0('E08'); akor(('F3', 'C4', 'A4', 'E5'), x-.4, 5., .045, atak=1.6, birak=2.); kalp(x+.4, .05); kalp(x+1.5, .05); kalp(x+2.6, .045); r = o+s0('E09'); ezgi(YAZ, r-.2, .56, 0, 8, g=.13); vals(YAZ_A, r-.2, .56, 0, 3, .05)
    s = o+s0('E10'); ruzgar(s-1.2, 8, .13, 220, 1200, 45, .9); koro('D2', s, 6, .09, atak=1.6); uultu(s, 6.2, .03, 46); kagit_s(o+kel('E10', 'elinde kâğıtla'), .9, .032, .3); [adim_tas(o+kel('E10', 'Sahneye')+.42*i, .10, .7-.1*i, .3) for i in range(5)]
def f_(o):
    a = o+s0('F01'); e = o+s0('F09'); ruzgar(a-1, e-a, .10, 200, 1200, 51, .8); uultu(a, e-a-4, .018, 52); mir(a-.4, 2.6, .014, .5, 128, 53); g = o+kel('F01', 'güneş'); akor(('Bb2', 'F3', 'D4', 'F4'), g-.4, 4.4, .05, atak=1.); k = o+kel('F01', '"Olamaz'); P_('D4', k, .09); P_('A4', k+.6, .08)
    b = o+kel('F02', 'Kenardaki'); yayli('D3', b-.4, 6.8, .035, -.3, atak=1.6); yayli('Eb3', b+1.6, 5., .024, .3, atak=2.); ruzgar(b, 4.4, .06, 600, 2400, 54); T = o+s0('F03'); P_('D2', T+.05, .24, -.1, .5); gum(T+.05, .26); P_('A1', T+.1, .14, .1, .5)
    c = o+s0('F04')
    for w in ('Memur', 'her birine', 'Kurşuna', 'ölüm', 'Kurşuna dizilerek ölüm. Bir adım daha'):
        t = o+kel('F04', w); adim_tas(t+.1, .16, .2, .35); adim_tas(t+.55, .12, .15, .35)
    mir(c+1.2, 3., .017, .3, 128, 55); [vurus(o+kel('F04', w)-.05, .20, .5) for w in ('Bir adım', 'Bir adım daha')]; koro('D2', c, 9.2, .10, atak=2.); koro('Ab2', o+kel('F04', 'Kurşuna'), 5, .05, .2, atak=1.6)
    d = o+s0('F05'); kagit_s(d+.05, 1., .066, .2); kagit_s(d+.9, .5, .045, .2); kumas(o+kel('F05', 'yan cebine'), .7, .09, .2); P_('D2', o+kel('F05', 'yan cebine')+.55, .14); [(kumas(o+kel('F05', 'koydu')+.35+.42*i, .16, .06, .25), vurus(o+kel('F05', 'koydu')+.40+.42*i, .05, .1)) for i in range(2)]; z = o+s0('F05')+4.; P_('D4', z, .08); P_('C#4', z+1.1, .08); P_('Bb3', z+2.2, .08); [adim_tas(o+kel('F05', 'indi')-.2+.33*i, .10*.8**i, .4+.1*i, .3) for i in range(4)]
    f = o+s0('F06'); [kumas(f+.2+.55*i, .8, .08, -.5+.2*i) for i in range(6)]; akor(('G2', 'D3', 'Bb3'), f, 4.4, .035, atak=1.5); akor(('A2', 'E3', 'C#4'), f+4.2, 4.4, .035, atak=1.5); L = o+kel('F06', '"Şu'); [mir(L-.7+.16*i, .5, .05, -.2, 170, 57+i) for i in range(3)]
    h = o+s0('F07'); can(h-.2, .10, 'D3', .3, 7.); koro('D3', h, 6.4, .06, -.3, atak=1.6); koro('A3', h+.6, 5.6, .045, .3, atak=1.8); [adim_tas(h+.4+.62*i, .06, -.5+.12*i, .3) for i in range(8)]
    i_ = o+s0('F08'); [adim_kar(i_-.2+.47*i, .15*.93**i, -.1+.06*i) for i in range(15)]; [vurus(i_+.94*i, .11, .5) for i in range(6)]; yayli('D3', i_, 6., .035, 0, atak=1.6); m = o+kel('F08', 'Mombelli'); kutu('A4', m, .10, .2, .8); kutu('G4', m+.5, .09, .2, .8); kutu('F4', m+1., .09, .2, .8)
    j = o+s0('F09'); mir(j-.2, 1., .03, -.1, 105, 59, True); n = o+kel('F09', 'beş'); [kutu('D5', n+.42*i, .17-.012*i, -.4+.2*i, .8) for i in range(5)]; akor(('D2', 'A2', 'D3'), j, 6.4, .05, atak=1.8, birak=1.2); s = o+s0('F10'); fis(s+.4, 2., .06, 0, 300, 3500, .8)
    T0 = o+s1('F10'); [kutu(n, T0+.05*i, .24, -.3+.2*i, .9, 3.6) for i, n in enumerate(('D4', 'A4', 'D5'))]; P_('D2', T0, .2); gum(T0, .16)

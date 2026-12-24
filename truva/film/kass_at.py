"""164v atının böğrü: kalçayı bölen kalın eğri kalkar, gövde ustanın taramasıyla tek hacim olur; ön bacağa yakın düz yüzeyde menteşeli, sürgülü, köşeli kapak (sağ kenarında bir parmak karanlık).
ciz(M, firca, sil): 4x çizgiye işler. bolgeler(): (ad, sınıf, çokgen, ek) alttan üste. Birim: 164v baskı pikseli."""
import numpy as np
from motor import egri
E_ = lambda P, n=60: egri(np.asarray(P, float), n)
# kapağın köşeleri (kasa): sol üst, sağ üst, sağ alt, sol alt; kenarlar gövdenin yuvarlağını izler
TL, TR, BR, BL = (403.5, 909.), (451., 901.5), (453.5, 971.5), (405.5, 987.)
SOL = E_([TL, (408.6, 947.), BL], 40); SAG = E_([TR, (458.2, 935.5), BR], 40); UST = E_([TL, (427.5, 903.8), TR], 30); ALT = E_([BL, (430., 980.6), BR], 30)
KASA = np.vstack([UST, SAG[1:], ALT[::-1][1:], SOL[::-1][1:]])
def ara(u, v):
    """kapak yüzeyinde nokta: u 0 sol..1 sağ, v 0 üst..1 alt"""
    u, v = np.asarray(u, float), np.asarray(v, float); s = np.stack([np.interp(v, np.linspace(0, 1, 40), SOL[:, k]) for k in (0, 1)], -1); g = np.stack([np.interp(v, np.linspace(0, 1, 40), SAG[:, k]) for k in (0, 1)], -1); b = np.stack([0*u, -1.6*np.sin(np.pi*u)*(1-v)-.6*np.sin(np.pi*u)*v], -1); return s+(g-s)*u[..., None]+b
UC = .908                                                # aralık duran kanadın sağ kenarı (u)
def kenar(u, a=0., b=1., n=30): v = np.linspace(a, b, n); return ara(np.full(n, u), v)
KANAT = np.vstack([ara(np.linspace(0, UC, 24), np.zeros(24)), kenar(UC), ara(np.linspace(UC, 0, 24), np.ones(24)), kenar(0, 1, 0)])
ARALIK = np.vstack([kenar(UC), kenar(1., 1, 0)])
def serit_(P, w): d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); n = np.stack([-d[:, 1], d[:, 0]], 1)*np.broadcast_to(np.asarray(w, float), (len(P),))[:, None]/2; return np.vstack([P+n, (P-n)[::-1]])
def mentese(v):
    """sol kenarda demir şerit ve halka: (şerit çokgeni, halka merkezi)"""
    u = np.linspace(-.035, .44, 20); P = ara(u, np.full(20, v)); w = np.interp(u, [-.04, .05, .30, .38, .44], [4.6, 4.4, 3.4, 5.2, .6]); return serit_(P, w), ara(np.array(-.045), np.array(v))
MEN = [mentese(.17), mentese(.80)]
SURGU = serit_(ara(np.linspace(.50, UC+.030, 16), np.full(16, .47)), np.r_[2.6, np.full(14, 3.7), 3.0]); KOPRU = [serit_(np.stack([ara(np.array(u), np.array(.47-.055)), ara(np.array(u), np.array(.47+.058))]), 2.7) for u in (.60, .80)]; KOL = ara(np.array(.70), np.array(.47)); KOPRU_DIS = serit_(np.stack([ara(np.array(1.075), np.array(.47-.052)), ara(np.array(1.075), np.array(.47+.056))]), 3.2)
def daire(x, y, r, n=22): t = np.linspace(0, 2*np.pi, n, endpoint=False); return np.stack([x+r*np.cos(t), y+r*np.sin(t)], 1)
def ciz(M, firca, sil, kapak=True):
    r = np.random.default_rng(33); kap = lambda P: np.vstack([P, P[:1]])
    # eski iki eğri ve aradaki tarama uçları silinir
    sil(M, [(334, 890), (350, 891), (366, 903), (380, 925), (388, 955), (389, 990), (384, 1016), (378, 1036), (371, 1036), (366, 1026), (372, 1006), (374, 985), (372, 955), (363, 931), (350, 912), (336, 899)])
    sil(M, [(396, 899), (440, 895), (449, 898), (456, 918), (463, 940), (463, 975), (458, 990), (448, 1004), (438, 1014), (430, 1022), (424, 1019), (433, 1006), (420, 1000), (398, 1000), (392, 960)]); sil(M, [(446, 950), (470, 950), (474, 972), (462, 998), (450, 1000)])
    # ön uyluğun alt ucunda kısa kıvrım: bacak karından yalnız burada ayrılır
    sil(M, [(368.4, 1022), (378, 1022), (380, 1050), (376, 1056), (371.6, 1068), (366.6, 1066), (369.4, 1050)]); firca(M, [(368.4, 1072), (371.2, 1060), (374, 1048), (376, 1036), (376.4, 1026)], [3.8, 3.4, 2.4, 1.2, .3], (1, .1), n=70)
    # sırttan inen tarama kalçanın üstünde sürer (tek hacim): uzayan, incelen yaylar
    for i, x in enumerate(np.arange(326, 398, 5.2)):
        u = (x-326)/72; y0 = 889+5.*np.sin(u*2.2)+r.uniform(-1, 1); L = (24-12*u)*r.uniform(.75, 1.15); firca(M, [(x, y0), (x+L*.34, y0+L*.36), (x+L*.56, y0+L*.86)], .95*r.uniform(.85, 1.15), (.7, .12), n=36)
    # böğrün yumuşak çukuru: kısa, seyrek, birbirine değmeyen tarama; çizgi yok
    for y in np.arange(984, 1034, 6.6)+r.uniform(-1.4, 1.4, 8):
        u = (y-984)/50; x = 377+5*np.sin(u*2.4)+r.uniform(-4, 4); L = (9+15*u)*r.uniform(.6, 1.2); firca(M, [(x, y), (x+L*.5, y+2.0), (x+L, y+1.2)], .74*r.uniform(.8, 1.15), (.35, .12), n=26)
    # karından yukarı dönen tarama: fıçının alt yuvarlağı
    B = E_([(378, 1055), (392, 1050), (406, 1043.5), (419, 1035), (430, 1024.5), (438, 1013)], 60)
    for i, u in enumerate(np.linspace(.02, .97, 19)):
        p = B[int(u*59)]; L = (15+17*np.sin(np.pi*min(1, u*1.25))**1.2)*r.uniform(.72, 1.1)*(1 if i % 2 else .62); firca(M, [p+(0, -1), p+(L*.16, -L*.5), p+(L*.20, -L)], .92*r.uniform(.85, 1.15), (.9, .1), n=30)
    if not kapak: return
    # kasa: kapak yeri düz, köşeli
    sil(M, KASA); firca(M, UST, 1.75, (1, 1), n=60); firca(M, SAG, 1.9, (1, 1), n=70); firca(M, ALT, 2.2, (1, 1), n=60); firca(M, SOL, 1.75, (1, 1), n=70)
    # aralık: simsiyah; kanadın kalınlığı aralığın solunda ince ak şerit
    sil(M, ARALIK, 0); k0, k1 = kenar(UC), kenar(UC-.026); firca(M, k1, .8, (1, 1), n=60)
    # kanat: iki tahta, alt yarıda dikey tarama, alt kenarda çapraz
    for u in (.305, .61): firca(M, ara(np.full(24, u)+.003*np.sin(np.linspace(0, 6, 24)), np.linspace(.015, .985, 24)), .72, (.9, .9), n=60)
    for u in np.linspace(.03, UC-.05, 21):
        a = r.uniform(.50, .66)-.10*np.sin(np.pi*u); firca(M, ara(np.full(8, u+r.uniform(-.004, .004)), np.linspace(a, r.uniform(.90, .955), 8)), .60*r.uniform(.85, 1.15), (.15, .5), n=30)
    for u in np.linspace(.03, UC-.07, 19): p, q = ara(np.array(u), np.array(.965)), ara(np.array(u+.035), np.array(.88)); firca(M, [p, (p+q)/2, q], .55, (.6, .2), n=12)
    firca(M, ara(np.linspace(.0, UC, 20), np.full(20, .966)), .65, (1, 1), n=50)      # alt kalınlık
    # üstünde kısa tarama (gerçek levhadaki gibi kapağın üst kenarına inen dişler)
    for u in np.linspace(.04, .97, 20): p = ara(np.array(u), np.array(0.)); firca(M, [p+(0, -1.2), p+(-1.2, -4.4), p+(-1.4, -8.5*r.uniform(.7, 1.2))], .62, (.8, .1), n=16)
    # sağında omuz: gerçek levhadaki gibi çapraz tarama
    for v in np.linspace(.0, 1.08, 20):
        p = np.array([np.interp(min(v, 1), np.linspace(0, 1, 40), SAG[:, 0])+2.6, 901.5+70*v]); L = r.uniform(9, 17); firca(M, [p, p+(L*.5, 2.2), p+(L, 5.4)], .66*r.uniform(.85, 1.15), (.6, .1), n=22)
    for x in np.arange(462, 480, 4.4): firca(M, [(x, 918+(x-462)*1.2+r.uniform(-4, 4)), (x+3.4, 946), (x+1.5, 978-(x-462)*.7+r.uniform(-4, 4))], .62, (.12, .12), n=50)
    # menteşeler, sürgü
    for P, (hx, hy) in MEN:
        sil(M, P); firca(M, kap(P), .85, (1, 1), n=130); sil(M, daire(hx, hy, 3.9)); firca(M, kap(daire(hx, hy, 3.7)), 1.05, (1, 1), n=60); firca(M, kap(daire(hx, hy, 1.7)), .8, (1, 1), n=40); q = P[4:6].mean(0)
    for v in (.17, .80):
        for u in (.11, .24): x, y = ara(np.array(u), np.array(v)); sil(M, daire(x, y, .95), 0); sil(M, daire(x-.25, y-.3, .38))
    sil(M, SURGU); firca(M, kap(SURGU), .85, (1, 1), n=130); firca(M, ara(np.linspace(.53, UC, 12), np.full(12, .463)), .35, (.4, .4), n=40)
    for P in KOPRU+[KOPRU_DIS]: sil(M, P); firca(M, kap(P), .8, (1, 1), n=60)
    sil(M, daire(*KOL, 3.0)); firca(M, kap(daire(*KOL, 2.8)), .95, (1, 1), n=60); firca(M, [KOL+(-1.2, -.9), KOL+(-.2, -1.6), KOL+(1., -1.1)], .4, (.4, .4), n=14)
def bolgeler():
    y = lambda P: [[round(float(a), 2), round(float(b), 2)] for a, b in P]; o = [('at_kanat', 'beyaz', y(KANAT), dict(alt='kanat')), ('at_aralik', 'kara', y(ARALIK), {})]
    for i, (P, h) in enumerate(MEN): o += [(f'at_mentese{i}', 'altin', y(P), {}), (f'at_halka{i}', 'altin', y(daire(*h, 3.9)), {})]
    return o+[('at_surgu', 'altin', y(SURGU), {})]+[(f'at_kopru{i}', 'altin', y(P), dict(ton=[.86, .88, .92])) for i, P in enumerate(KOPRU+[KOPRU_DIS])]+[('at_surgu_kol', 'altin', y(daire(*KOL, 3.)), dict(ton=[1.1, 1.08, 1.05]))]
# gövdeyi tek hacim yapan yumuşak gölge (çarpan): (noktalar, genişlik, yumuşaklık, koyuluk)
GOLGE = [([(262, 1010), (300, 1052), (345, 1082), (362, 1060), (400, 1034), (436, 1006)], 40, 13, .20), ([(352, 1000), (372, 1020), (392, 1030)], 34, 13, .13), ([(466, 905), (474, 940), (468, 985)], 20, 8, .18), ([(170, 960), (176, 1010), (196, 1070)], 26, 10, .14), ([(262, 960), (268, 1010), (276, 1050)], 22, 9, .10), ([(382, 790), (376, 830), (356, 852)], 22, 9, .12), ([(420, 1040), (440, 1020), (460, 1002)], 16, 6, .16)]

"""Altın masalın denizi: eski gravürlerin dalgası gibi (van de Velde, Hollar) koşut akan çizgiler ve kıvrım kıvrım köpük. Hepsi çizilir, kaynak yok.
Sıra (t) çizginin akış yönüdür: önce çukur, sonra sırt, en son köpük; masal.akis() aynı haritayla suyu yürütür."""
from masal_arac import *
def lob(tv, x, y, r, yon, t, w=2.6, tohum=0, tara=5, acik=.62):
    """köpük kıvrımı: arkasını örten yuvarlak, dışa bakan kalın kenar, içinde kenarla koşut kısa tarama. yon: dışa bakan yön (radyan)"""
    r_ = np.random.default_rng(tohum); u = np.linspace(0, 2*np.pi, 40); n = 1+.07*np.sin(3*u+r_.uniform(0, 6))+.05*np.sin(5*u+r_.uniform(0, 6)); P = np.stack([x+np.cos(u)*r*n, y+np.sin(u)*r*n], 1); tv.sil(P)
    a = np.linspace(yon-np.pi*acik, yon+np.pi*acik, 34); n = 1+.07*np.sin(3*a+1)+.03*np.sin(7*a+2); tv.cizgi(np.stack([x+np.cos(a)*r*n, y+np.sin(a)*r*n], 1), w, (t, t+.02), uc=(.15, .15), pay=.25)
    s = r_.choice((-1, 1))
    for j in range(tara):                            # gölge yanı: iç içe kısa yaylar
        k = .84-.13*j; b0 = yon+s*(.10+.16*j)*np.pi; a = np.linspace(b0, yon+s*np.pi*(acik-.03), 16) if s > 0 else np.linspace(yon+s*np.pi*(acik-.03), b0, 16); tv.cizgi(np.stack([x+np.cos(a)*r*k, y+np.sin(a)*r*k], 1), w*.50, (t+.01, t+.03), uc=(.1, .1), pay=.4)
def kopuk(tv, E, r0, t0, t1, tohum=0, w=2.6, dis=-1, sira=3, yogun=1., son=1.):
    """E eğrisi boyunca köpük: arkadan öne üç sıra kıvrım. dis: eğrinin dışı (-1 sol, +1 sağ normal)"""
    r_ = np.random.default_rng(tohum); E = ornekle(E, 4.); d = np.gradient(E, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nr = np.stack([d[:, 1], -d[:, 0]], 1)*(-dis); L = len(E)*4.
    for k in range(sira):
        s = 0.
        while s < L-4:
            i = min(len(E)-1, int(s/4)); u = i/len(E); r = r0*(.55+.75*np.sin(np.pi*min(1, u*.85+.12)))*r_.uniform(.65, 1.25)*(1-.16*k)*(1-(1-son)*u); of = r0*(.62-.55*k)+r_.normal(0, r0*.18); p = E[i]+nr[i]*of; a = math.atan2(nr[i][1], nr[i][0])+r_.normal(0, .35); lob(tv, p[0], p[1], r, a, t0+(t1-t0)*u, w*(.85+.3*r/r0), int(r_.integers(1e9)), tara=int(3+r/r0*3)); s += r*r_.uniform(1.05, 1.5)/yogun
def serpinti(tv, E, n, uzak, t0, t1, tohum=0, dis=-1, w=(1.6, 4.2), yel=(0, 0)):
    """sırttan kopan damlalar"""
    r_ = np.random.default_rng(tohum); E = ornekle(E, 4.); d = np.gradient(E, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nr = np.stack([d[:, 1], -d[:, 0]], 1)*(-dis)
    for _ in range(n): i = int(r_.uniform(0, len(E)-1)); q = r_.exponential(.45)*uzak; p = E[i]+nr[i]*q+np.asarray(yel)*q/uzak+r_.normal(0, 7, 2); b = r_.uniform(*w)*(1-.5*min(1, q/uzak/1.5)); y = nr[i]*b*r_.uniform(.4, 1.5)+np.asarray(yel)*.02; tv.cizgi([p, p+y*.5, p+y], b, (t0+(t1-t0)*r_.random(), t1), uc=(.7, .4))
def demet(tv, A, B, n, tohum=0, w=(1.1, 2.4), t=(0, .8), us=1., bas=(0, .25), son=(.75, 1.), dalga=.0, kopar=.25, gol=None, a=1.):
    """iki eğri arasında akan koşut çizgiler. us>1: B'ye doğru seyrekleşir; bas/son: çizgilerin başlayıp bittiği yerin dağılımı; gol(u,s)->0..1 kalınlık çarpanı (ışık)"""
    r_ = np.random.default_rng(tohum); A, B = [ornekle(P, np.hypot(*np.diff(np.asarray(P, float), axis=0).T).sum()/239.)[:240] for P in (A, B)]; m = min(len(A), len(B)); A, B = A[:m], B[:m]; u = np.linspace(0, 1, m)
    for i in range(n):
        s = ((i+.5+r_.normal(0, .12))/n)**us; P = A*(1-s)+B*s; f = r_.uniform(0, 6.28); P = P+np.stack([np.zeros(m), np.sin(u*9+f)*dalga], 1); u0, u1 = r_.uniform(*bas), r_.uniform(*son); par = [(u0, u1)]
        if r_.random() < kopar: c = r_.uniform(u0+.2*(u1-u0), u1-.2*(u1-u0)); g = r_.uniform(.012, .05); par = [(u0, c-g), (c+g, u1)]
        for a0, a1 in par:
            j = (u >= a0) & (u <= a1)
            if j.sum() < 4: continue
            k = r_.uniform(*w)*(np.ones(j.sum()) if gol is None else np.array([gol(q, s) for q in u[j]])); tv.cizgi(P[j], k, (t[0]+(t[1]-t[0])*a0, t[0]+(t[1]-t[0])*a1), uc=(.12, .12), pay=.22, titre=.5, tohum=int(r_.integers(1e9)), a=a)
def arka(k=1.5):
    """dev dalga: sağdan yükselir, tepesi gemilerin üstüne kıvrılır. 2300 x 1180 birim"""
    tv = Tuval(2300, 1180, k)
    # sırt (dış kenar): solda düz deniz, sağa doğru dikilir, tepede sola kıvrılır
    S = egri([(-40, 930), (260, 915), (560, 900), (860, 850), (1130, 742), (1340, 575), (1480, 385), (1560, 225), (1600, 120)], 240)
    U = egri([(1600, 120), (1590, 62), (1535, 34), (1455, 46), (1370, 92), (1290, 160), (1236, 236)], 120)         # kıvrılan dudak
    G = egri([(2340, 470), (2160, 380), (1980, 270), (1800, 150), (1690, 78), (1600, 40), (1530, 26)], 160)        # dalganın sırtından arkaya inen kenar
    IC = egri([(1600, 120), (1606, 230), (1570, 380), (1480, 560), (1340, 730), (1140, 870), (900, 960), (640, 1000), (300, 1010), (-40, 1015)], 240)[::-1]
    AL = egri([(-40, 1180), (400, 1175), (820, 1150), (1180, 1060), (1450, 900), (1640, 700), (1740, 480), (1740, 300), (1690, 170), (1640, 95)], 240)
    SAG = egri([(1100, 1200), (1500, 1120), (1800, 960), (2020, 760), (2170, 610), (2340, 560)], 240)
    demet(tv, G[::-1][:], SAG[::1], 30, 5, (1.0, 2.2), (.35, .9), .9, (0, .15), (.6, 1.), 3, .4, lambda u, s: .5+.9*s)      # arka yamaç
    tv.sil(np.vstack([S, U, [(1330, 300), (1420, 330), (1500, 420)], AL[::-1][20:]]))
    demet(tv, S, IC, 26, 1, (1.3, 2.9), (.0, .80), .85, (0, .30), (.90, 1.), 4, .22, lambda u, s: .55+.75*u)                 # çukur yüz: sırta koşut akan su
    demet(tv, IC, AL, 34, 2, (1.1, 2.6), (.0, .80), 1.1, (0, .35), (.75, 1.), 5, .35, lambda u, s: .45+.8*abs(math.sin(u*3+s*4)))
    tv.cizgi(S, np.linspace(1.6, 5.2, 60), (0., .82), uc=(.2, 1)); tv.cizgi(U, np.linspace(5.2, 2.6, 30), (.82, .92), uc=(1, .4))
    for j in range(11):                               # dudağın altında içeri dönen çizgiler
        s = (j+1)/12; Q = egri([(1600-6*j, 130+16*j), (1572-8*j, 88+13*j), (1520-7*j, 66+15*j), (1450-3*j, 80+15*j), (1378+2*j, 122+13*j), (1306+9*j, 186+10*j)], 80); tv.cizgi(Q[:int(80-3.4*j)], 2.3-.09*j, (.80, .92), uc=(.4, .1), pay=.3)
    kopuk(tv, egri([(1690, 62), (1600, 22), (1520, 8), (1430, 24), (1340, 74), (1262, 146), (1206, 226), (1190, 300)], 160), 30, .84, .98, 4, 3., dis=-1, sira=3, yogun=1.05); serpinti(tv, egri([(1640, 20), (1450, 10), (1300, 90), (1190, 240)], 100), 150, 95, .93, 1., 6, -1, yel=(-60, 30))
    return tv
if __name__ == '__main__':
    import time; t = time.time(); tv = arka(1.5); a = tv.al(); print(a.shape, time.time()-t); bak(a, MASAL+'dalga1.jpg', en=1700)

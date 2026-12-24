"""G08 "Alamazsınız, dedi": yalanın zirvesi. Yasak, isteği doğurur.
Soldan sağa: kral, dört Truvalı, genç adam; arkalarında bütün at (sağrısında mızrak), sağda parmaklığı inik kapı. Herkes ona bakar; o ağzını açınca iki iplik çıkar:
biri kulaktan kulağa dalgalanıp krala, oradan atın boynuna; öteki kendi başının üstünden kapıya. İki uç AYNI ANDA bağlanır (tIPB), iplik gerilir, parmaklık kendiliğinden kalkar, bütün gözler kapıya döner.
tablo(t) -> K. Yerler son karenin 1080p pikselidir; kat(kam, d): kameranın küçük ilerleyişinde katmanlar ayrı kayar (d: yakınlık)."""
from motor import *
from zaman import A, Z
import portre as PO, oyun as O, at_goz
from at import at
from at_kapak import mizrak
from kapi import kapi
from s_G_set import dz, buzla
from s_G_goz import kisi_bas, sinon, KISI
tH, tG8 = Z['SAHNE']['H'], A('G08')
tTAB = min(A('G07$')+.39, tG8-.36)                    # tabloya kesme
tIPB = min(max(A('G08$')+.04, tG8+1.05), tH-.95)      # iki uç aynı anda bağlanır (ses: G08_iplik_baglar)
us = lambda t, a, b: kis((t-a)/max(1e-6, b-a))
kf_ = lambda t, L, *a: kf(t, dz(L), *a)
# ---------- katmanlar (son karenin pikseli)
ZEMIN = (2660, 1640, 1722, 520, 1.12, .30); ATY = (1710, 2372, 706, 250, .97, .55)                        # (levha x, y) ekranın (sx, sy)'sinde, ölçek, yakınlık
KRAL_ = (912, 1905, 236, 700, 1.76, 1.); SINON_ = (1225, 1955, 1368, 688, 1.80, 1.06)
# baş, gövde, boynun ekran yeri, ölçek, yakınlık, (ilk, son) dönme, kulağın baştaki yeri (levha), öne çıkma sırası; ip sırasıyla dizili: genç adama en yakın olan ilk
KALA = [('l_kisi_12', 'l_kisi_12', 1064, 948, 1.80, 1.04, (.34, .02), (1027, 3049), 2), ('l_kisi_11', 'l_kisi_11', 872, 874, 1.78, .94, (.17, .02), (1160, 2776), 0), ('l_kisi_09', 'l_kisi_09', 612, 886, 1.70, .98, (.17, .00), (871, 2781), 1)]
def yaklas(t): return 1+.028*float(io(us(t, tTAB, tH+.1)))
def kat(q, t, dx=0., dy=0.):
    """katmanın bu karedeki motor kamerası"""
    x, y, sx, sy, z, d = q; k = 1+(yaklas(t)-1)*d*1.5; a, b = el(t, 1.5, 21); X = (960-sx-dx)/z+x+a*d/z; Y = (540-sy-dy)/z+y+b*d/z; return X, Y, z*k
def ekr(k, x, y): return np.array(((x-k[0])*k[2]*S+W/2, (y-k[1])*k[2]*S+H/2))
# ---------- ipliğin anları
_ilk = tG8+.05; DUG = [_ilk+.13+(tIPB-.36-_ilk-.13)*i/len(KALA) for i in range(len(KALA)+1)]             # kulaklara varış: KALA sırası, son: kral
tKULAK = {i: DUG[i] for i in range(len(KALA))}; tKRAL = DUG[-1]
def dalga_yol(D, ust, t, faz=0.):
    """düğümlerden (kulaklar: dalganın çukuru) geçen, aralarda tepe yapan yumuşak dalga; düğümlerin eğri üstündeki payını da verir (gerçek px)"""
    o = []
    for j, (a, b) in enumerate(zip(D, D[1:])): h = ust[j]*S+6*S*math.sin(t*2.4+j*1.7+faz); o += [a, (a+b)/2+np.array((7*S*math.sin(t*1.7+j*2.2), -h))]
    P = egri(np.array(o+[D[-1]]), 44*(2*len(D)-2)); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L /= L[-1]; ds = [float(L[int(np.argmin(np.hypot(*(P-d).T)))]) for d in D]; ds[0], ds[-1] = 0., 1.; u = np.linspace(0, 1, 420); return np.stack([np.interp(u, L, P[:, 0]), np.interp(u, L, P[:, 1])], 1), list(np.maximum.accumulate(ds))
def tel(K, P, k, a=1., nab=None, uc=(1., .5), E=True):
    """ışıklı altın iplik: ince koyu kenar, altın gövde, üst ışık. nab: 0..1 ip boyunca koşan parıltının yeri"""
    if len(P) < 3: return K
    F, E_ = K; n = len(P); kk = np.broadcast_to(k, (n,)); cizgi(F, P, kk*1.9, (.045, .05, .085), a*.62, uc=uc); cizgi(F, P, kk, (.26, .64, .90), a, E=E_ if E else None, uc=uc); cizgi(F, P-np.stack([0*P[:, 1], kk*.20], 1), kk*.36, (.74, .94, 1.), a*.85, uc=uc)
    if nab is not None and 0 < nab < 1: j = int(nab*(n-1)); [isik_noktasi(F, *(P[max(0, min(n-1, j+d))]/S), 11-abs(d)*.6, .5*a) for d in (-9, -5, 0, 5)]
    return K
def yay_(a, b, sark, n=26): u = np.linspace(0, 1, n)[:, None]; return np.asarray(a)+(np.asarray(b)-a)*u+np.array((0., 1.))*4*u*(1-u)*sark
def pay(P, u0, u1): n = len(P); return P[int(round(u0*(n-1))):int(round(u1*(n-1)))+1]
def tablo(t):
    K = kara(); kz, ka = kat(ZEMIN, t), kat(ATY, t); kk, ks = kat(KRAL_, t), kat(SINON_, t); nf = lambda f, p=0.: .5+.5*math.sin(t*f+p); ger = O.vur(t, tIPB, .10, .0, .35); son = float(sg(t, tIPB-.02, tIPB+.35))
    # ---- zemin: kapı aydınlık, gerisi geri çekilir
    F, E = levha('levha_z').ciz(kz, kenar=cv2.BORDER_REFLECT_101); K[0][:] = F; K[1][:] = E; ac = max(0., .52*O.vur(t, tIPB+.05, .22, .08, .22)); kapi(K, kz, ac); kx, ky = ekr(kz, 2640, 1600); q = np.exp(-((xx-kx)/(300*S))**2-((yy-ky)/(420*S))**2); K[0][:] *= (.44+(.40+.22*son)*q)[..., None]; K[1][..., 0] *= .25+.55*q; buzla(K, 1.2)
    # ---- at: bütün gövde, sağrısında mızrak
    sr = 7*ger*(1 if t > tIPB else 0); ka = kat(ATY, t, dx=sr); b = O.gec(t, dz([(tTAB-1, (-.2, .7)), (tIPB+.12, (1., -.35))]), .14, 0, 0); at(K, ka, bakis=b, kirp=O.zarf(t, tTAB+.30, .09, .04, .14), t=t); mizrak(K, ka, rot=-.06)
    bagla = us(t, tKRAL+.02, tIPB); boy_ = [ekr(ka, *p) for p in ((1495, 2553), (1507, 2590), (1531, 2632), (1574, 2668), (1640, 2686), (1716, 2668), (1772, 2626), (1801, 2589), (1813, 2566))]; halka_ = egri(boy_, 90); dugum = halka_[len(halka_)*47//100]
    # ---- kalabalık (arkadan öne), sonra kral ve genç adam
    kulak = {}
    for i in sorted(range(len(KALA)), key=lambda i: KALA[i][8]):
        ad, gv, sx, sy, z, d, (r0, r1), ku, _ = KALA[i]; tw = tKULAK[i]; f = i*1.9; g = O.vur(t, tw, .24, .06, .16); m = parca(ad+'_bas').mil; kb = kat((m[0], m[1], sx, sy, z, d), t, dx=3*math.sin(t*.7+f)+5*g, dy=4*math.sin(t*1.2+f)-10*g); gm = parca(gv+'_bas').mil; gp = parca(gv); arka = d < .9; ton_ = (.84, .80, .82) if arka else (1.04, 1.02, 1.03)
        koy(K, gv, gp.mil[0]+m[0]-gm[0], gp.mil[1]+m[1]-gm[1], kb, golge=.42, gx=0, gy=4, gb=16, ton=ton_)
        r = O.gec(t, dz([(tTAB-1, r0), (tw+.03, r1)]), .26, .0, .14)+.014*math.sin(t*.9+i); gz = us(t, tw-.05, tw+.03); kisi_bas(K, ad, m[0], m[1], kb, rot=r, bakis=(1., .10-.72*gz) if ad != 'l_kisi_12' else (.9, .5-1.0*gz), kirp=O.kirpma(t, i, 2.3, .15, [(tw-.12, tH)]), sas=.7*float(sg(t, tw, tw+.12)), golge=.40, gx=0, gy=4, gb=14, ton=ton_)
        c, s = math.cos(r), math.sin(r); kulak[i] = ekr(kb, m[0]+(ku[0]-m[0])*c-(ku[1]-m[1])*s, m[1]+(ku[0]-m[0])*s+(ku[1]-m[1])*c)
    # atın boynundaki halka kralın arkasından gelir: kraldan önce
    if bagla > 0:
        cik0 = ekr(kat(KRAL_, t), 962, 1826); gel = egri([cik0, cik0*.62+dugum*.38+np.array((0, -30*(1-.75*son)))*S, cik0*.25+dugum*.75+np.array((0, 22*(1-.75*son)))*S, dugum], 60); g0, g1 = us(bagla, 0, .62), us(bagla, .55, 1.); m_ = len(halka_)*47//100; tel(K, pay(gel, 0, g0), 4.6*S, uc=(1., 1.), nab=us(t, tIPB, tIPB+.3) if t > tIPB else None)
        if g1 > 0: tel(K, halka_[int(m_*(1-g1)):m_+int((len(halka_)-1-m_)*g1)+1], 5.4*S, uc=(1., 1.), E=False); [cizgi(K[0], q_, 7.6*S, (.045, .040, .060), .34, uc=(1, 1)) for o_ in (.11, .075, .045, .02) for q_ in (halka_[:max(2, int(len(halka_)*o_))], halka_[-max(2, int(len(halka_)*o_)):]) if g1 > .93]; isik_noktasi(K[0], *(dugum/S), 8, .5)
        if g1 < 1: [isik_noktasi(K[0], *(p/S), 14, .9) for p in ((gel[int(g0*(len(gel)-1))],) if g1 <= 0 else (halka_[int(m_*(1-g1))], halka_[m_+int((len(halka_)-1-m_)*g1)]))]
    bk = O.gec(t, dz([(tTAB-1, (1., .05)), (tKRAL, (1., -.6))]), .13, 0, 0); ek = O.gec(t, dz([(tTAB-1, .30), (tKRAL+.02, -.22)]), .30, .06, .12); koy(K, 'l_priamos_govde', kam=kk, golge=.42, gx=0, gy=4, gb=18)
    PO.priamos(K, kam=kk, bakis=bk, bas=ek, nefes=nf(1.3), kirp=O.kirpma(t, 2, 3.1, .16, [(tKRAL-.2, tH)]), golge=.40, gx=0, gy=4, gb=16)
    koy(K, 'l_sinon_govde', kam=ks, golge=.42, gx=0, gy=4, gb=18); ag = PO.soz_agzi(t, 'G08')*.7
    sinon(K, ks, O.gec(t, dz([(tTAB-1, (-1., 0.)), (tIPB+.10, (-.6, .8))]), .20, 0, 0), max(.38*float(sg(t, tIPB, tIPB+.3)), O.zarf(t, tTAB+.12, .09, .03, .14)), ag, nefes=nf(1.6), golge=.42, gx=0, gy=4, gb=16)
    # ---- iplik: ağızdan iki yana
    du = np.array(PO.yeri('sinon', 'dudak', kam=ks)[:2])*S+np.array((-5., 1.))*S; kal = 4.6*S*(1+.35*O.zarf(t, tIPB, .05, .10, .5))
    kr = [ekr(kk, 985, 1872), ekr(kk, 872, 1886)]; D = [du]+[kulak[i] for i in range(len(KALA))]+kr; ust = [58, 74, 74, 52, 14]
    P, pj = dalga_yol(D, [u*(1-.28*son) for u in ust], t); T_ = [_ilk]+[tKULAK[i] for i in range(len(KALA))]+[tKRAL-.06, tKRAL]; u = float(np.interp(t, T_, pj)) if t > _ilk else 0.
    if u > 0:
        # kulağa girip çıkar: düğümlerin iki yanında ince bir boşluk yok, küçük bir ışık durur
        tel(K, pay(P, 0, u), kal, nab=us(t, tIPB, tIPB+.42) if t > tIPB else None)
        for i in range(len(KALA)):
            e = t-tKULAK[i]
            if e > 0: isik_noktasi(K[0], *(kulak[i]/S), 9+22*math.exp(-7*e), .35+.9*math.exp(-6*e))
        if u < 1: isik_noktasi(K[0], *(P[int(u*(len(P)-1))]/S), 17, 1.1)
    # öteki uç: kendi başının üstünden kapıya
    v = us(t, _ilk+.30, tIPB); v = v*v*(3-2*v)*.35+v*.65
    if v > 0:
        uc_ = ekr(kz, 2646, 1926-590*ac); B = egri([du, du+np.array((-46, -40))*S, du+np.array((-52, -112))*S, ekr(ks, 1186, 1862)+np.array((-6, -20))*S, ekr(ks, 1262, 1838)+np.array((0, -14*(1-.7*son)))*S, ekr(ks, 1350, 1862)+np.array((6, -26*(1-.8*son)))*S, ekr(ks, 1350, 1862)*.45+uc_*.55+np.array((0, 26-34*son))*S, uc_], 200)
        B = B+np.stack([0*B[:, 0], 4*S*np.sin(np.linspace(0, 9, len(B))-t*3.)*np.sin(np.linspace(0, math.pi, len(B)))], 1); tel(K, pay(B, 0, v), kal, nab=us(t, tIPB, tIPB+.42) if t > tIPB else None, uc=(.35, 1.))
        if v < 1: isik_noktasi(K[0], *(B[int(v*(len(B)-1))]/S), 17, 1.1)
    e = t-tIPB
    if e > 0:                                        # iki uç aynı anda parlar
        for p in (dugum, ekr(kz, 2646, 1926-590*ac)): isik_noktasi(K[0], *(p/S), 20+46*math.exp(-6*e), .30+1.1*math.exp(-7*e))
        O.kivilcim(K[0], (960., 540., 1.), *(ekr(kz, 2646, 1926-590*ac)/S), t, tIPB, n=20, hiz=300, r=2.6, tohum=5)
    isikla(K, t, .35, -.45, guc=.80, altin=.90, cam=.35); return K
if __name__ == '__main__':
    import sys, time
    O_ = '/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/t2/'; T = []; a = sys.argv[1:]
    if a[0] == 'tam':
        for v in a[1:]: t0 = time.time(); cv2.imwrite(f'{O_}tab_{v}.jpg', bitir(parla(tablo(float(v))[0], .86, 14, .30), 0), [1, 92]); print(v, round(time.time()-t0, 2))
    else:
        for v in np.linspace(float(a[0]), float(a[1]), int(a[2])): q = cv2.resize(bitir(parla(tablo(v)[0], .86, 14, .30), 0), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(q, f'{v:.2f}', (8, 20), 0, .5, (0, 255, 255), 1, cv2.LINE_AA); T.append(q)
        while len(T) % 4: T.append(np.zeros_like(T[0]))
        cv2.imwrite(O_+'tab_serit.jpg', np.vstack([np.hstack(T[i:i+4]) for i in range(0, len(T), 4)]), [1, 88])

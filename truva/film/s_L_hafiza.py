"""L03: hafıza. Lacivert minede dört portre, hepsinin önünden geçen tek altın iplik. İplik ANLATICININ SESİDİR: duyulan her hecede titrer; kaynağı en sağdaki ağızdır.
Rahip, kral ve Kassandra kendi sözlerini kendi ağız hareketleriyle söyler (sesleri beyaz çizgi olur, ipliği kıpırdatamaz); kamera ipliği izleyip sesin çıktığı ağza varır.
Dünya birimi: 1080p pikseli; (0,0) genç adamın karesinin ortası. kam=(x,y,z): ekran = (X-x)*z+960."""
from motor import *
from zaman import A, C
import oyun as O, portre, kass_oyna as KO, masal as MS
SIN, KAS, KRA, RAH = (0., 60., 980.), (-2450., 40., 1010.), (-4700., 20., 960.), (-7000., 70., 1060.)      # x, y, boy
IPK = [(-186, 187), (-330, 262), (-640, 338), (-1200, 322), (-1800, 372), (-2450, 392), (-3300, 344), (-4100, 372), (-4700, 398), (-5600, 340), (-6300, 368), (-7000, 392), (-7900, 330), (-9200, 372)]
@functools.lru_cache(1)
def ipyol():
    P = egri(IPK, 1600); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return P, s
def zarf_ses(t, L): return portre.soz_agzi(t, L)
def iplik_ciz(K, k, t, L, g=1., uc=1., bas=None, kalin=6.5):
    """titreyen iplik. uc 0..1: ne kadarı çıkmış (dudaktan sola). bas: ipliğin dudaktaki ucunun ekran yeri (1080p)"""
    F, E = K; X, Y, z = k; P, s = ipyol(); q = np.stack([(P[:, 0]-X)*z+960, (P[:, 1]-Y)*z+540], 1)
    if bas is not None: d = np.exp(-s/260.)[:, None]; q = q+d*(np.array(bas)-q[0])
    i = (q[:, 0] > -160) & (q[:, 0] < 2080) & (s <= uc*s[-1])
    if i.sum() < 3 or g <= 0: return K
    j0, j1 = np.nonzero(i)[0][[0, -1]]; q, s_ = q[j0:j1+1], s[j0:j1+1]; tt = np.arange(0, s_[-1]+1200, 400.); zr = np.array([zarf_ses(t-v/21000., L) for v in tt]); e = np.interp(s_, tt, zr)*(1-np.exp(-s_/150.)); A_ = 30.*z**.5; faz = [0., .23, .52]
    for n, f in enumerate(faz):
        dy = A_*e*np.sin(2*math.pi*(s_/172.+t*8.3+f))*(.75+.25*np.sin(s_/61.)); r = q.copy(); r[:, 1] += dy; cizgi(F, r*S, np.full(len(r), kalin*z**.5*S), np.array(ALTIN)*(.86 if n else 1.08), g*(1. if n == 0 else .42), E=E if n == 0 else None, golge=.45 if n == 0 else 0.)
    m = np.clip(e, 0, 1); n = len(q)
    for u in np.linspace(0, n-1, 26).astype(int): isik_noktasi(F, q[u, 0], q[u, 1], 30*z**.5, .16*g*(.25+1.6*m[u]), (.38, .74, 1.))
    if uc < 1: isik_noktasi(F, *q[-1], 30, 1.1*g)
    return K
# ---------- kendi sesleri: beyaz çizgiler
def sesler(F, x, y, z, t, k, dt, tur, g=1.):
    """k: sözün anahtarı ('D02'); dt: o sözün zamanından şimdiye kayma. Her hecede ağızdan bir demet çizgi çıkar. tur: 'rahip' dümdüz fırlar · 'kral' yumuşak yay · 'kass' yükselir, düşer"""
    for wi, w in enumerate(C[k]['w']):
        H_ = max(1, sum(c in 'aeıioöuü' for c in w[0].replace('İ', 'i').replace('I', 'ı').lower())); 
        for h in range(H_):
            t0 = w[1]+(w[2]-w[1])*h/H_+dt; u = t-t0; L = dict(rahip=.42, kral=.85, kass=.95)[tur]
            if not 0 < u < L: continue
            v = u/L; r = np.random.default_rng(wi*31+h*7+len(k)); a = g*min(1, v*9)*(1-v)**1.1
            if tur == 'rahip':
                for i in range(9): th = math.pi+(-.46+.92*(i+.5)/9)+r.uniform(-.05, .05); R0 = 26+640*cik(v)*r.uniform(.7, 1.1); L_ = 170*(1-.6*v)*r.uniform(.5, 1.2); c, s = math.cos(th), math.sin(th); P = [(x+c*(R0+L_*q)*z, y+s*(R0+L_*q)*z*.9) for q in np.linspace(0, 1, 8)]; cizgi(F, np.array(P)*S, 8.5*z*S*(1-.4*v), (.97, .95, .94), a, uc=(.15, .5))
            if tur == 'kral':
                for i in range(3): P = [(x+(40+330*cik(v)+190*q)*z, y+(-46+46*i+26*math.sin(q*3.0+i+v*4)-50*v*(i-1)*-1)*z) for q in np.linspace(0, 1, 18)]; cizgi(F, np.array(P)*S, 7*z*S, (.96, .94, .93), a*.9, uc=(.1, .1))
            if tur == 'kass':
                for i in range(7):
                    th = -1.57+(-1.15+2.3*(i+.5)/7)+r.uniform(-.1, .1); vx, vy = math.cos(th)*330*r.uniform(.7, 1.2), math.sin(th)*300*r.uniform(.8, 1.2); px, py = x+vx*u*z, y+(vy*u+.5*980*u*u)*z; aci = math.atan2(vy+980*u, vx); L_ = 74*z*(1-.3*v); P = [(px+math.cos(aci)*L_*q, py+math.sin(aci)*L_*q) for q in np.linspace(-.5, .5, 6)]; cizgi(F, np.array(P)*S, 7*z*S, (.95, .93, .93), g*(1-v)**.6, uc=(.1, .3))
def gorunur(k, x, boy): return abs((x-k[0])*k[2]) < 960+boy*k[2]*.85
def zemin(k, t, g=1.):
    K = MS.zemin((k[0]*.55, k[1], .9+.1*k[2]), t, guc=g, yildiz=.8); return K[0].copy(), K[1].copy()

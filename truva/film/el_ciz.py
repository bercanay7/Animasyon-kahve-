"""Yakın plan elleri (8x) üretir. python el_ciz.py kapak | kapak_kare | kass | zirh | sinon | hepsi
  l_el_kapak            kapağın aralığından çıkıp kenarı kavrayan el (levha birimi; mil: kenara değen orta nokta). l_el_kapak_1..8: parmakların sırayla çıkıp kavradığı kareler
  l_kass_*              Kassandra'nın bağlı elleri · l_kass_zirh_sol/sag: ipi çeken iki zırhlı el
  l_sinon_eller*, l_ip_bag   Sinon'un bağlı elleri (portre_el.py eller çağırır)
Eklemli model el_model.py, mine boyası el_mine.py. Sahnede oynatma: el_oyna.py"""
import sys, time, math, json
from portre_boya import *
from el_model import *
from el_mine import *
from portre_el import Bos
def poz_ara(A, B, u): L = lambda a, b, v: a+(b-a)*v; us = u if np.ndim(u) else [u]*5; return dict(par=[tuple(L(x, y, us[i]) for x, y in zip(p, q)) for i, (p, q) in enumerate(zip(A['par'], B['par']))], bas=[tuple(L(x, y, us[4]) for x, y in zip(p, q)) for p, q in zip(A['bas'], B['bas'])], tirnak=B.get('tirnak', (-.62, -.1, .78)), bilek=tuple(L(x, y, float(np.mean(us))) for x, y in zip(A.get('bilek', (0, 0)), B.get('bilek', (0, 0)))))
def ara_deger(x, X, Y): return np.interp(x, X, Y).astype(f32)
# ---------- kapaktan çıkan el
KAPAK_KENAR = [(1908, 2966), (1912.8, 2995), (1916.7, 3011), (1922.4, 3031.6), (1925.6, 3048), (1927.4, 3063.8), (1928.6, 3078), (1928.3, 3095), (1927.1, 3117.5), (1924.6, 3135), (1920.1, 3147.5), (1911, 3160)]      # kapağın serbest kenarı (ac .145 iken, levha birimi)
KAPAK_KAVRA = dict(par=[(17, 16, 50, 26), (20, 18, 52, 26), (25, 18, 53, 26), (31, 16, 50, 26)], bas=((-.45, .62, -.64), (-.05, .72, -.69), (.10, .85, -.52)), tirnak=(-.6, -.3, .7), bilek=(-6, -8))
KAPAK_ACIK = dict(par=[(6, 4, 14, 8), (8, 4, 16, 8), (11, 5, 18, 8), (17, 6, 20, 8)], bas=((-.55, .62, -.50), (-.25, .80, -.54), (-.05, .90, -.45)), tirnak=(-.6, -.3, .7), bilek=(-6, -8))
BILEZIK = [([(1.20, 1.10), (1.40, 1.18), (1.60, 1.115), (2.45, 1.115), (2.65, 1.18), (2.85, 1.10)], .05)]
def bilezik_deseni(P, g, cember, mk, C_):
    """tunç bileklik: iki yanda boncuk sırası, ortada yılankavi oyma"""
    L, N, T_ = [], [], []; f = np.linspace(-160, 160, 60)
    for a in (1.66, 2.39):
        for X, _ in g.parcala(cember(a), .2, 5): L.append((X, [.3, .75, .3], (.3, .3)))
    p = cember(2.02, -170, 170, 120)                       # dalga: iki çember arasında gidip gelir
    q0, q1 = cember(1.80, -170, 170, 120), cember(2.24, -170, 170, 120); w = (.5+.5*np.sin(np.linspace(0, 2*math.pi*13, 120)))[:, None]; z = q0*(1-w)+q1*w
    for X, _ in g.parcala(z, .22, 5): L.append((X, [.4, .8, .4], (.3, .3)))
    P.ic(L, .90, R(.045, .060, .105), 61, .10, .03)
def _yuzey_alani(g, T, A, m=None, s=.25): m = g.m if m is None else m; return g.tuvale(T, _dolgu_(A, m, s*g.k))
def _dolgu_(A, m, s): m = m.astype(f32); return cv2.GaussianBlur((A*m).astype(f32), (0, 0), s)/np.maximum(cv2.GaussianBlur(m, (0, 0), s), 1e-3)
def kapak(ad='l_el_kapak', u=1., s=1., yer=(1894., 3110.), al=-143., eg=46., don=4., t0=None):
    """u: sayı ya da 5 parmak için liste (0 düz ve açık, 1 kavramış); s: 0 içeride .. 1 dışarıda"""
    t0 = time.time(); yer = (yer[0]-46*(1-s), yer[1]+20*(1-s)); P = Bos(1838, 2986, 1998, 3176); T = P.T; P.taban((.045, .035, .045)); poz = poz_ara(KAPAK_ACIK, KAPAK_KAVRA, u); E = El(poz, 'erkek', True, ekler=BILEZIK); g = E.bak(T, yer, olcek=5.6, al=al, eg=eg, don=don, isik=(-.30, -.60, .95))
    # aralığın içi karanlık: kapağın düzleminden geriye gittikçe el söner
    ke = egri_ac(KAPAK_KENAR, 8); xk = np.interp(P.Y, ke[:, 1], ke[:, 0]).astype(f32); d = _yuzey_alani(g, T, g.w_)-6.5*(1-s); kol = _yuzey_alani(g, T, g.p @ E.ky.astype(f32)); ic = np.clip((xk-P.X)/30, 0, 1); kar = np.clip(.46*yum(5.6-d, 0, 6.)+.20*yum(ic, .15, 1.)+1.25*yum(kol, 3.1, 6.4)+1.2*yum(-d, -1.5, 3.5)*(s < 1), 0, 1)
    # başparmak tahtanın arkasında kalır
    bm = (g.kim == 5); ark = (bm & (g.x0+np.arange(g.w)[None]/g.k > np.interp(g.y0+np.arange(g.h)/g.k, ke[:, 1], ke[:, 0])[:, None]-.6)); g.kim[ark] = -1; g.m = g.kim >= 0; bk = g.tuvale(T, cv2.GaussianBlur((g.kim == 5).astype(f32), (0, 0), .5*g.k)); kar = np.clip(kar+.34*bk, 0, 1)
    boya_el(P, g, golge=kar*.62, gol_tar=.16, kontur=2., ic_kontur=1.05, atma=.46, amb=.34, dif=.84, tarama=.52, sik=1.3, tar_esik=.36, kiris=.95, t=3); bz = boya_halka(P, g, 0, TUNC_R, bilezik_deseni, golge=kar*.10, t=5, kontur=1.8, tarama=.42, parlak=.60, amb=.34, esik=.5); T.C *= (1-.80*kar**1.3*(1-.72*bz*s))[..., None]
    m = g.tuvale(T, g.m.astype(f32)); m = yum(m, .35, .65); A = P.genis(m, 1.45); son = 1-yum(kol, 4.6, 7.4); sona = g.tuvale(T, _dolgu_(np.where(g.m, 1, 0).astype(f32), g.m, 2)); A = A*np.where(sona > .02, son, 1)
    # tahtaya değen parmakların temas karanlığı (yalnız kapağın üstünde)
    par = g.tuvale(T, ((g.kim >= 1) & (g.kim <= 4)).astype(f32)); M = np.float32([[1, 0, 1.5*8], [0, 1, 2.3*8]]); gl = bula(cv2.warpAffine(par, M, (T.w, T.h)), 1.6*8)*yum(P.X-xk, -.6, 1.2); gl2 = bula(cv2.warpAffine(par, np.float32([[1, 0, .5*8], [0, 1, .9*8]]), (T.w, T.h)), .7*8)*yum(P.X-xk, -.6, .6); G = np.clip(.42*gl+.36*gl2, 0, .75); C, _ = P.dokusu(7, .66); B = A+G*(1-A); C = (C*A[..., None]+R(.05, .04, .055)*(G*(1-A))[..., None])/np.maximum(B, 1e-3)[..., None]
    X = {k_: [round(float(v), 1) for v in g.dunya(np.array(E.hepsi[i]['P'][3])[None])[0][0]] for i, k_ in enumerate(('isaret', 'orta', 'yuzuk', 'serce'))}; bl = g.dunya((E.ky*2.0)[None])[0][0]
    yaz_parca(ad, T, (1927., 3064.), dict(uc=X, bilek=[float(yer[0]), float(yer[1])], bilezik=[round(float(v), 1) for v in bl], kenar=[list(map(float, q)) for q in KAPAK_KENAR], kaynak='çizim (el_ciz.kapak)'), C=C, A=np.clip(B, 0, 1)); print(ad, round(time.time()-t0), 'sn', flush=True)
KAPAK_KARE = [(.18, 0.), (.45, 0.), (.72, (.12, 0, 0, 0, 0)), (.90, (.50, .28, .08, 0, .2)), (1., (.88, .66, .40, .20, .5)), (1., (1.06, .98, .80, .58, .8)), (1., (1.10, 1.10, 1.06, .95, 1.)), (1., (1.04, 1.05, 1.06, 1.06, 1.))]      # (dışarıda oluş, parmakların kavrayışı)
def kapak_kare():
    for i, (s, u) in enumerate(KAPAK_KARE): kapak(f'l_el_kapak_{i+1}', list(u) if np.ndim(u) else u, s)
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()

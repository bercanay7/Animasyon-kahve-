"""deneme: sarılmanın son duruşu"""
from s_F2_bak import *
import portre as P, oyun as O
from at import at, SOL, SAG, BIZ
N = np.array((1256., 2008.)); 
def don2(v, a): c, s = math.cos(a), math.sin(a); return np.array((v[0]*c-v[1]*s, v[0]*s+v[1]*c))
def el_koy(K, ad, kam, ux, uy, sc, rot, uc='orta', ayna=False, **k):
    p = parca(ad); q = p.j['uc'][uc]; vx, vy = (q[0]-p.mil[0])*sc*(-1 if ayna else 1), (q[1]-p.mil[1])*sc; c, s = math.cos(rot), math.sin(rot); return koy(K, p, ux-(vx*c-vy*s), uy-(vx*s+vy*c), kam, sc=sc, rot=rot, ayna=ayna, golge=.5, gx=7, gy=11, gb=11, **k)
def poz(K, kam, kb=.70, KN=(30, 58), go=0., kr=0., ha=(104, 96), hr=-.16, sr=0., sb=.10, srot=-.05, tac=None):
    # genç adam: gövde, baş
    sx = 1.; koy(K, 'p_sinon_govde', *N, kam, rot=srot, golge=.4, gx=8, gy=10, gb=14); r, dx, dy = P._donus('sinon', sb); P._koy(K, 'p_sinon_bas', P.yuz_sinon((-.9, .05), .12, .03, .62), N[0]+dx+go, N[1]+dy, kam, 1., r+srot, dict(golge=.35))
    k0 = N+KN; koy(K, 'sF2_ksirt', *k0, kam, rot=kr, golge=.45, gx=8, gy=10, gb=14)
    el_koy(K, 'sF2_elm', kam, N[0]-150, N[1]+66, .60, .05, ayna=True)
    s = k0+don2((-58, 48), kr); e = s+don2((78, 60), sr)
    el_koy(K, 'sF2_elk', kam, N[0]+ha[0]+28, N[1]+ha[1]-34, .62, hr); koy(K, 'sF2_kust', *s, kam, rot=sr, golge=.5, gx=6, gy=10, gb=10)
    P._koy(K, 'sF2_kbas' if tac else 'p_priamos_bas', P.yuz_priamos((.6, .8), .97, .10, .75), *k0, kam, 1., kb, dict(golge=.45, gx=6, gy=10, gb=12)); return K
if __name__ == '__main__':
    kam = (1290, 2050, 3.05); K = levha('levha_zg').ciz((1290, 2050, 1.2)); K[0][:] = cv2.GaussianBlur(K[0], (0, 0), 6*S)*.7; t0 = time.time(); poz(K, kam); print(round(time.time()-t0, 2)); F, E = K; isikla(K, 1., -.4, -.5, guc=.8, altin=.95, cam=.45); cv2.imwrite(O_+'sar1.jpg', bitir(parla(F, .84, 16, .34), 3), [1, 90])

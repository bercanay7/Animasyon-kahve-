"""F2: kral ile genç adam (F11 "Kral ellerini" .. F13 "Ağlayan"). İkisi de portredeki yüzleriyle.
  ikili    omuz omuza konuşma. "ol": kral çenesini kaldırır; "Artık": asasını bırakır, kolunu açar
  kucak    harekette kesme: omuz üstünden. "bizdensin": kol sırta iner, kralın alnı genç adamın omzuna düşer, tacı kayar
  DONMA 2  taç ve gözyaşı havada, el sırta vurmak için kalkmış, genç adamın gözü ata kaymakta. Donmada yalnız o yaşar"""
from motor import *
from zaman import A, Z, DURMA
import sys, oyun as O, portre as P
from at import at, SOL, SAG, BIZ
tKI, tOL, tON, tUN, tAR, tBZ = A('F12'), A('F12@ol#2'), A('F12@onları'), A('F12@unut'), A('F12@Artık'), A('F12@bizdensin'); tDN = DURMA[1][0]; tAY = A('F13')
tCT = tAR+.29                                         # sarılmaya harekette kesme
tIN = tBZ+.06                                         # kol sırta iner
tKES = max(tDN+.36, tAY-.25)                          # donmadan sonra yere kesme
N = np.array((1256., 2008.))                          # genç adamın boynu
def don2(v, a): c, s = math.cos(a), math.sin(a); return np.array((v[0]*c-v[1]*s, v[0]*s+v[1]*c))
def yum1(t, a, b): return float(sg(t, a, b))
def el_koy(K, ad, kam, ux, uy, sc, rot, ayna=False, gx=7, gy=11, gb=11, golge=.5, **k):      # parmak ucunu (ux,uy)'ye oturtur
    p = parca(ad); q = p.j['uc']['orta']; v = don2(((q[0]-p.mil[0])*sc*(-1 if ayna else 1), (q[1]-p.mil[1])*sc), rot); return koy(K, p, ux-v[0], uy-v[1], kam, sc=sc, rot=rot, ayna=ayna, golge=golge, gx=gx, gy=gy, gb=gb, **k)
# ---------- arka: gece otlağı ve at, mercek dışı
def arka(K, t, ax, ay, q, b=(1780., 2560., .95), bul=2.4, kis_=.62, bakis=SAG, kay=(0., 0.)):
    """ax, ay: atın gözlerinin arasının ekran yeri (1080p); q px/birim. b: levhanın arkadaki parçası"""
    k = (b[0]-kay[0]/b[2]*.5, b[1]-kay[1]/b[2]*.5, b[2]); F0, E0 = levha('levha_zg').ciz(k); F, E = K; F[:] = F0*.60; E[:] = E0
    at(K, (1688-(ax+kay[0]-960)/q, 2392-(ay+kay[1]-540)/q, q), bakis=bakis, bas=.02*math.sin(t*.8), t=t)
    F[:] = cv2.resize(cv2.GaussianBlur(cv2.resize(F, (W//2, H//2), interpolation=cv2.INTER_AREA), (0, 0), bul*S), (W, H), interpolation=cv2.INTER_LINEAR)*kis_; E[..., 0] *= .22; return K
# ---------- 1. omuz omuza
def kam_i(t):
    x, y, z = yol(t, [(tKI-.6, (1052, 1940, 3.06)), (tAR-.05, (1056, 1938, 3.20), serbest(lambda u: u)), (tCT+.2, (1068, 1940, 3.30), serbest(io))]); a, b = el(t, 1.8, 9); return x+a/z, y+b/z, z
def ikili(K, kam, t):
    u = kis((t-tAR+.04)/.42); u = u*u*(1.6-.6*u); lf = O.vur(t, tOL-.10, .30, .06, .06) if t > tOL-.4 else 0.; nf = .5+.5*math.sin(t*1.9)
    ag = P.soz_agzi(t, 'F12'); egb = O.gec(t, [(0, .1), (tKI, .22), (tOL-.05, .40), (tON, .08), (tUN, .30), (tAR, .16)], .3, .05, .08); yan = .026*math.sin((t-tON)*9)*O.zarf(t, tON, .1, .6, .3)                  # "onları unut": başını iki yana sallar
    kp = max(O.kirpma(t, 2, 2.3), O.zarf(t, tUN+.25, .10, .12, .14), .10); bk = O.gec(t, [(0, (1., .25)), (tON-.02, (.15, -.35)), (tUN+.12, (1., .15)), (tAR, (1., .35))], .16, 0, .05); ky = .26+.74*kis((t-tUN-.1)/(tDN-tUN))
    gz = O.gec(t, [(0, (-.35, 1.)), (tOL, (-.95, -.10)), (tUN+.1, (-.95, .05))], .16, 0, .05); kg = max(O.zarf(t, tOL-.14, .07, .03, .10), .28-.14*lf, O.zarf(t, tUN+.4, .08, .05, .12)); gb = .62-.60*lf-.12*O.zarf(t, tOL-.02, .12, .2, .4)
    gx, gy, gr = -62*u, 4*u, -.07*u; P_ = P.TARIF['sinon']['boyun']; r, dx, dy = P._donus('sinon', gb+.10*u); ng = .5+.5*math.sin(t*2.6)
    koy(K, 'p_sinon_govde', 1256+gx, 2008+gy-1.7*ng-3*O.zarf(t, tKI+.9, .1, .05, .3), kam, rot=gr, golge=.35, gx=6, gy=10, gb=12); P._koy(K, 'p_sinon_bas', P.yuz_sinon(gz, min(1, kg), .04, .62), 1256+gx+dx, 2008+gy+dy-1.7*ng, kam, 1., r+gr, dict(golge=.35, gx=6, gy=10, gb=12))
    kx, ky_, kr = 96*u, 2*u, .06*u+yan; m = P.TARIF['priamos']['boyun']; r, dx, dy = P._donus('priamos', egb); asa = kis((t-tAR+.10)/.46)
    def el_(): ok = .5-.5*math.cos((t-tON)*7.); el_koy(K, 'sF2_elk', kam, 1224-170*(1-lf)+gx*.4+(150*u)+2.2*ok*yum1(t, tON, tON+.2), 2001+130*(1-lf)+44*u-2.6*ok*yum1(t, tON, tON+.2), .60, -.10-.35*(1-lf)+.30*u)
    if lf > .01: el_()                                 # kralın eli genç adamın çenesinde; sonra omzunun ardına açılır
    v = lambda q: don2(np.asarray(q, float)-(893, 2100), kr)+(893+kx, 2100+ky_); koy(K, 'sF2_kral', *v((893, 1992-1.7*nf)), kam, rot=kr, golge=.40, gx=8, gy=10, gb=14)
    if asa < 1: koy(K, 'sF2_asa2', *v((905-70*asa*asa, 2150+210*asa*asa)), kam, rot=kr-1.05*asa, golge=.45, gx=6, gy=9, gb=9)
    P._koy(K, 'p_priamos_bas', P.yuz_priamos(bk, min(1, kp), ag, ky), *v((m[0]+dx, m[1]+dy-1.7*nf)), kam, 1., r+kr, dict(golge=.40, gx=8, gy=10, gb=14)); return K
# ---------- 2. sarılma
def kam_k(t):
    x, y, z = yol(t, [(tCT-.05, (1306, 2036, 2.62)), (tIN+.10, (1302, 2038, 2.80), serbest(cik)), (tKES+.1, (1290, 2036, 3.10), serbest(lambda u: u))]); a, b = el(t, 2.4, 9); s = O.sars(t, [(tIN, 13.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
tKAY, tKOP = tDN-.62, tDN-.40                         # tacın kayması, kopması
def yas_ciz(K, kam, x, y, r, a=0.):
    """havadaki gözyaşı: beyaz mine damlası, siyah kontur"""
    F, E = K; X, Y_, z = kam; cx, cy, R_ = ((x-X)*z+960)*S, ((y-Y_)*z+540)*S, r*S; u = np.linspace(0, 2*math.pi, 64); px, py = np.sin(u), -np.cos(u); py = np.where(py < 0, py*1.9, py); px = np.where(py < 0, px*(1+py/1.9*.92), px); c, s = math.cos(a), math.sin(a); Q = lambda k, ox=0, oy=0: [np.round(np.stack([cx+ox*R_+(px*c-py*s)*R_*k, cy+oy*R_+(px*s+py*c)*R_*k], 1)*16).astype(np.int32)]
    x0, y0, x1, y1 = [int(v) for v in (cx-3*R_, cy-4*R_, cx+4*R_, cy+4*R_)]; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1-x0 < 3 or y1-y0 < 3: return K
    def m(k, ox=0, oy=0): q = np.zeros((H, W), np.uint8) if False else np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(q, [Q(k, ox, oy)[0]-np.int32([x0*16, y0*16])], 255, cv2.LINE_AA, 4); return q.astype(f32)[..., None]/255
    f = F[y0:y1, x0:x1]; go = cv2.GaussianBlur(m(1.05, .5, .9), (0, 0), max(.6, .5*R_))[..., None]; f *= 1-.45*go; k = m(1.22); f *= 1-k; f += k*np.array((.10, .08, .09), f32); k = m(1.); yk = np.clip((yy[y0:y1, x0:x1]-(cy-1.2*R_))/(2.4*R_), 0, 1)[..., None]; f *= 1-k; f += k*(np.array((.86, .80, .78), f32)*(1-.42*yk)); k = m(.34, -.28, .10); f *= 1-k; f += k*1.05; return K
def kucak(K, kam, t, don=None):
    g = kis((t-tCT+.12)/(tIN-tCT+.12)); u = 1-(1-g)**2; ov = math.exp(-6*max(0, t-tIN))*math.sin(9*max(0, t-tIN)) if t > tIN else 0.           # yaklaşma; değince hafif sıkışma
    n = N+(54*(1-u)-5*ov, -8*(1-u)+3*ov); k0 = N+(46-48*(1-u)+4*ov, 58-6*(1-u)+3*ov); nf = math.sin(t*2.4)
    h = yum1(t, tIN-.10, tIN+.42); h = h*h*(3-2*h); kb = .32+.34*h+.012*nf; hic = O.zarf(t, tIN+.34, .09, .04, .22)                             # kralın başı omza düşer, bir kez hıçkırır
    acik = 1-u if t < tIN else 0.; vr = O.zarf(t, tIN+.30, .10, .03, .13); kal = max(vr, yum1(t, tDN-.13, tDN+.05)*(1-yum1(t, tDN+.10, tDN+.22)))      # kol iner; el bir kez vurur, ikinciye kalkmışken film donar
    sb = -.06+.16*yum1(t, tIN-.05, tIN+.30)+.05*hic; go = yum1(t, tDN-.17, tDN+.20); bk = (-.15-.85*go, .75-.85*go); kg = max(yum1(t, tIN-.08, tIN+.06)*(1-yum1(t, tDN-.34, tDN-.20)), .03)
    if don is not None: bk, kg = (0., 0.), max(.0, 1-abs(don-.55)/.09)
    koy(K, 'sF2_ssirt', n[0]+20, n[1]+4, kam, rot=-.05+.03*(1-u), golge=.4, gx=8, gy=10, gb=14); r, dx, dy = P._donus('sinon', sb); P._koy(K, 'p_sinon_bas', P.yuz_sinon(bk, min(1, kg), .10, .62), n[0]+dx, n[1]+dy-1.2*nf*.5, kam, 1., r-.05+.03*(1-u), dict(golge=.35))
    kr = .02*(1-u)-.012*hic; koy(K, 'sF2_ksirt2', *k0, kam, rot=kr, golge=.62, gx=-3, gy=-9, gb=10); A_ = (np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32)); koy(A_, 'sF2_ksirt2', *k0, kam, rot=kr, dolu=((1., 1., 1.), 1.))          # kralın omzu genç adamın çenesinin önünden geçer; gölgesi yüzüne düşer
    e2 = yum1(t, tIN-.10, tIN+.18); koy(K, 'sF2_elm', k0[0]-184-74*(1-e2), k0[1]+66+16*(1-e2)-2*hic, kam, sc=.56, rot=.26+.20*(1-e2)+.03*math.sin(t*2.1), golge=.5, gx=5, gy=9, gb=9, maske=A_[0][..., 1])       # genç adamın eli, yeşil yeniyle, kralın sırtının ardından dolanır
    s = k0+don2((-46, 60), kr); sr = .02+.34*acik-.05*kal; ag = s+don2((96, 74), sr); hr = .04+.40*acik-.20*kal
    koy(K, 'sF2_elk', ag[0]+4+3*kal, ag[1]-2*kal, kam, sc=.60, rot=hr, golge=.5-.12*kal, gx=6+8*kal, gy=9+14*kal, gb=9+7*kal); koy(K, 'sF2_kust', *s, kam, rot=sr, golge=.5, gx=6, gy=10, gb=10)
    rb, dx, dy = kb, 0., 0.; kay = yum1(t, tKAY, tKOP); kay = kay*kay; ta = max(0., t-tKOP); m0 = k0+(0, 0); yer = m0+don2((29+9*kay, -186+3*kay), kb); tr = kb+.16*kay
    if ta > 0: yer = yer+np.array((196*ta, 30*ta+470*ta*ta)); tr += 2.1*ta+.5*ta*ta
    if ta > 0: koy(K, 'sF2_tac_ark', *yer, kam, rot=tr, golge=.4, gx=10, gy=16, gb=12)
    P._koy(K, 'sF2_kbas', P.yuz_priamos((.6, .8), .97, .05+.10*hic, .80), *k0, kam, 1., kb, dict(golge=.45, gx=6, gy=10, gb=12)); koy(K, 'sF2_tac_on', *yer, kam, rot=tr, golge=.4 if ta > 0 else .25, gx=10 if ta > 0 else 3, gy=16 if ta > 0 else 4, gb=12 if ta > 0 else 5)
    ty = t-(tDN-.24)
    if ty > 0: q = k0+don2((69, -60), kb); yas_ciz(K, kam, q[0]+3*ty, q[1]+18*ty+440*ty*ty, 3.9*kam[2]*kis(ty/.05)*(1 if ty < .5 else 0))
    return K
def don_yuz():
    """donmuş karede genç adamın iki gözünün ortası ve göz aralığı (1080p px)"""
    k = kam_k(tDN); r, dx, dy = P._donus('sinon', .10); v = don2((1214-1256, 1950-2008), r-.05); return round((N[0]+dx+v[0]-k[0])*k[2]+960, 1), round((N[1]+dy+v[1]-k[1])*k[2]+540, 1), round(70*k[2]/(200/(P.TARIF['sinon']['kutu'][3]-P.TARIF['sinon']['kutu'][1])*200/200.) if False else 70*k[2]*(P.TARIF['sinon']['kutu'][3]-P.TARIF['sinon']['kutu'][1])/200., 1)
# ---------- kare
def bosluk(): return np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32)
def kare_s(t, don=None):
    """tKP..tKES arası: bitmemiş BGR kare"""
    F, E = K = [a.copy() for a in levha('levha_zg').ciz((1500, 2560, .95))]
    if t < tCT: k = kam_i(t); arka(K, t, 1088, 322, .80, kay=((k[0]-1052)*1.2, (k[1]-1940)*1.2)); ikili(K, k, t); F = isikla(K, t, -.45, -.5, guc=.80, altin=.95, cam=.45)[0]; return parla(F, .84, 16, .34)
    k = kam_k(t); arka(K, t, 372, 330, 1.02, b=(1760., 2600., 1.05), kay=((k[0]-1290)*1.6, (k[1]-2032)*1.6)); kucak(K, k, t, don); F = isikla(K, t, -.38, -.5, guc=.80, altin=.95, cam=.45)[0]; return parla(F, .84, 16, .34)
if __name__ == '__main__':
    from s_F2_bak import yaz, O_
    a = sys.argv[1:]; o = a[0]; n = int(a[1]); w = int(a[2]); L = []
    for v in a[3:]: d = float(v.split('d')[1]) if 'd' in v else None; t = float(v.split('d')[0]); L.append((v, bitir(kare_s(t, d), int(t*30))))
    yaz(L, O_+o, n, w); print(don_yuz(), tCT, tIN, tKES)

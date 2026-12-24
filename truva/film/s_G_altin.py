"""G05-G06: genç adamın altın tiyatrosu. Önde karanlık seyirci başları, karşılarında tek iplikten doğan resimler.
altin(kp, t) -> (F, E): bütün tiyatro, kp kamerasıyla ('olcu' dünyası). Aynı işlev hem doğrudan hem kralın göz bebeğinin içinde çağrılır.
Vuruşlar: gemiler gider, döner, kararır, burun karanlıktan dalar | adak: defne, ışın, eğilen başlar | mızrak değer, çatlak koşar, şehir çöker, herkes eğilir | parçalar kapı olur, at büyür, şerit metre, "tok" | at içeri girer, şehrin üstünde güneş."""
from motor import *
import masal as MS, oyun as O
from masal import ciz, dagit
from zaman import A
from s_G_goz import Yama
from s_G_set import dz
_kf0, _yol0 = kf, yol
def kf(t, L, *a): return _kf0(t, dz(L), *a)
def yol(t, L, *a): return _yol0(t, dz(L), *a)
X0, Y0 = MS.KAM['olcu'][0], 540.; GEM = MS.KAM['yelken'][0]-X0                     # gemi dünyasının kayması
HX, GY = X0-30., 1002.; KX = HX+930.; CX = HX+1030.
# ---------- anlar
tG5, tGIT, tGEL, tKAR, tANDA, tG6 = A('G05'), A('G05@ama')-.05, A('G05@gelecekler$'), A('G05@hem')+.02, A('G05@anda')+.06, A('G06')
tTAN, tATE, tADK, tZAR, tSEH, tYIK, tBIL, tBUY, tYAP, tKAP, tSIG, tDIY, tCUN, tGIR, tSAV, tSIZ, tKAZ = [A('G06@'+q) for q in ('tanrıça', 'Atena', 'adak', 'zarar', 'şehriniz', 'yıkılır', 'Bilerek', 'büyük', 'yaptılar', 'kapınızdan', 'sığmasın', 'diye', 'Çünkü', 'girerse', 'savaşı', 'siz', 'kazanırsınız')]
us = lambda t, a, b: kis((t-a)/max(1e-6, b-a))
# ---------- seyirci
KIM = [('l_kisi_13', 'l_kisi_13', 0), ('l_kisi_22', 'l_kisi_21', 1), ('l_kisi_20', 'l_kisi_20', 1), ('l_kisi_23', 'l_kisi_23', 1), ('l_kisi_15', 'l_kisi_15', 0), ('l_kisi_07', 'l_kisi_18', 1), ('l_kisi_11', 'l_kisi_09', 0)]
DUR = [(70, 1.42), (395, 1.18), (655, 1.34), (940, 1.02), (1235, 1.40), (1530, 1.16), (1835, 1.46)]                       # ekran x, boy
@functools.lru_cache(None)
def _siluet(i, k=2.):
    """baş + gövde, koyu ve üst kenarı altın ışıklı tek kesik; mil göğsün ortasında"""
    bas_, gov, _ = KIM[i]; b, g = parca(bas_+'_bas'), parca(gov); gb = parca(gov+'_bas'); ox, oy = gb.mil[0]-b.mil[0], gb.mil[1]-b.mil[1]; x0, y0 = min(b.x0+ox, g.x0)-10, b.y0+oy-10; x1, y1 = max(b.x0+ox+b.en, g.x0+g.en)+10, gb.mil[1]+520; w, h = int((x1-x0)*k), int((y1-y0)*k); T = np.zeros((h, w, 4), f32)
    for p, dx, dy in ((g, 0, 0), (b, ox, oy)): q = next(d for d in p.d[::-1] if d[0] >= k*.99); m = k/q[0]; r = cv2.warpAffine(q[1], np.float32([[m, 0, (p.x0+dx-x0)*k], [0, m, (p.y0+dy-y0)*k]]), (w, h), flags=cv2.INTER_AREA).astype(f32)/255; T = T*(1-r[..., 3:])+r
    a = T[..., 3]; L = T[..., :3] @ np.array([.2, .5, .3], f32); C = T[..., :3]*np.array((.13, .085, .10), f32)+L[..., None]*np.array((.055, .028, .024), f32); al = np.clip((T[..., 2]-T[..., 0]*1.25)*2.2, 0, 1)*a; kay = lambda d: np.clip(a-np.roll(a, (d, 0), (0, 1)), 0, 1); r_ = cv2.GaussianBlur(kay(5)+.6*kay(11), (0, 0), 1.6); r_ = np.clip(r_, 0, 1)*a; s = np.linspace(0, 1, h)[:, None]; r_ = r_*np.clip(1.15-s*1.4, .12, 1); C = C+r_[..., None]*np.array((.20, .46, .66), f32); al = np.clip(al*.35+r_*.8, 0, 1)
    d = []; R, E = np.dstack([C, a])*255, np.dstack([al, .5*a, .5*a])*255; kk = k
    while min(R.shape[:2]) > 50: d.append((kk, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(E+.5, 0, 255).astype(np.uint8))); R, E, kk = cv2.resize(R, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), kk/2
    p = Yama(f'sG{i}', k, x0, y0, d[0], (gb.mil[0], gb.mil[1]+90)); p.d = d; return p
SAPKA = [('l_kisi_22_bas', [(3338, 3050), (3343, 2985), (3400, 2885), (3482, 2885), (3482, 3062), (3440, 3046), (3398, 3040)], 1.35), ('l_kisi_04_bas', [(2096, 1816), (2118, 1750), (2200, 1750), (2200, 1802), (2180, 1814), (2140, 1806), (2108, 1819)], 1.9), ('l_kisi_20_bas', [(2948, 3064), (2948, 2924), (3092, 2924), (3096, 3112), (3044, 3094), (3000, 3062)], 1.3), ('l_kisi_10_bas', [(904, 2800), (904, 2668), (1082, 2668), (1080, 2702), (1012, 2716), (976, 2762), (952, 2806)], 1.35)]
@functools.lru_cache(None)
def _sapka(j, k=2.):
    ad, P, _ = SAPKA[j]; p = parca(ad); q = next(d for d in p.d[::-1] if d[0] >= k*.99); r = cv2.resize(q[1], None, fx=k/q[0], fy=k/q[0], interpolation=cv2.INTER_AREA).astype(f32)/255; m = np.zeros(r.shape[:2], np.uint8); cv2.fillPoly(m, [np.round((np.array(P, np.float64)-(p.x0, p.y0))*k*8).astype(np.int32)], 255, cv2.LINE_AA, 3); r = r*(m[..., None]/255.).astype(f32); a = r[..., 3]; L = r[..., :3] @ np.array([.2, .5, .3], f32); C = r[..., :3]*np.array((.50, .50, .62), f32)+L[..., None]*np.array((.05, .10, .16), f32); u = np.clip(a-np.roll(a, (4, 0), (0, 1)), 0, 1)+.6*np.clip(a-np.roll(a, (-3, 0), (0, 1)), 0, 1); u = np.clip(cv2.GaussianBlur(u, (0, 0), 1.3), 0, 1)*a; C = C+u[..., None]*np.array((.30, .72, 1.05), f32); y, x = np.nonzero(a > .5); return Yama(f'sapka{j}', k, p.x0, p.y0, (k, np.clip(np.dstack([C, a])*255+.5, 0, 255).astype(np.uint8), np.clip(np.dstack([u*.8, .5*a, .5*a])*255, 0, 255).astype(np.uint8)), (p.x0+x.mean()/k, p.y0+y.mean()/k))
def sapkalar(K, kam, t):
    """siz kazanırsınız: dört şapka havaya"""
    for j, (x, vx, vy, t0, w) in enumerate(((395, 70, -1420, .00, 3.1), (1240, -90, -1560, .10, -2.6), (660, 130, -1300, .19, -3.6), (1560, -40, -1460, .06, 2.9))):
        u = t-(tSIZ+.02+t0)
        if 0 < u < 2.1: y = 800+vy*u+.5*1650*u*u; koy(K, _sapka(j), X0-960+x+vx*u, Y0-540+y, kam, sc=SAPKA[j][2], rot=w*u, bul=.8*kam[2])
    return K
def tepki(i, t):
    """(dx, dy, rot): i. seyircinin anlık hâli; herkes ayrı zamanda, yalnız çöküşte ve burunda birlikte"""
    h = (i*37 % 11)/11; y = 5*math.sin(t*1.1+i*2.1); r = .018*math.sin(t*.7+i); x = 0.
    def e(t0, dy, dr, sure=.22, son=None, cik_=.5, dx=0.):
        nonlocal x, y, r
        g = O.vur(t, t0, sure, .06, .12)*(1 if son is None else 1-float(sg(t, son, son+cik_))); y += dy*g; r += dr*g; x += dx*g
    yon = 1 if KIM[i][2] else -1; dis = 1 if DUR[i][0] > 960 else -1
    e(tGIT+.45+h*.5, 18, .05*dis, .5, tKAR+.1)                                    # gemiler büyürken geri yaslanır
    e(tKAR+.35+h*.35, 34, .11*yon, .7, tANDA-.10, .10)                             # karanlıkta uyuklar
    e(tANDA-.03+h*.05, 120, .10*dis, .10, tG6-.25+h*.3, .5, 26*dis)               # burun: herkes çöker
    e(tADK-.1+h*.30, 62, .10*-yon, .30, tZAR+.05+h*.2)                            # adak: saygıyla eğilir
    e(tYIK+.02+h*.07, 130, .12*dis, .13, tBIL+.10+h*.45, .5, 18*dis)              # şehir başlarına çöker
    e(tDIY-.1+h*.3, 0, .07*(-1 if i % 2 else 1), .2, tCUN+.1+h*.2)                # sığmaz: başlarını sallar
    e(tSIZ-.25+h*.25, -58, 0., .30)                                               # siz kazanırsınız: dikilir
    if t > tSIZ: y -= 16*abs(math.sin((t-tSIZ)*7.5+i*1.3))*float(sg(t, tSIZ, tSIZ+.4))
    return x, y, r
def seyirci(K, kam, t, a=1.):
    X, Y, z = kam; pr = 1.+.9*O.zarf(t, tANDA-.05, .08, .7, .5)+.5*float(sg(t, tSIZ, tKAZ))
    for i in (3, 1, 5, 2, 6, 0, 4):
        dx, dy, r = tepki(i, t); x, sc = DUR[i]; px = X0-960+x; d = 1.12                                          # öne yakın: kamera kayınca daha çok kayar
        koy(K, _siluet(i), X0+(px-X0)+dx, Y0+540+40+dy, (X0+(X-X0)*.55, Y0+(Y-Y0)*.55, z), sc=sc*1.0, rot=r, ayna=bool(KIM[i][2]), a=a, bul=1.2*z, ton=(pr, pr, pr))
    return sapkalar(K, kam, t)
# ---------- gemiler
FILO = ((1, 470, .95, 0), (2, 1390, 1.05, 1), (3, 820, .55, 2), (2, 180, .42, 3), (1, 1120, .40, 4), (3, 1725, .60, 5))      # (gemi, yıldızın ve geminin ekran x'i, boy, sıra)
def gemi_yeri(j, t):
    """(x, su hattı y, ölçek) ekranda; gider: ufka çekilir, gelir: büyüyerek üstümüze"""
    g, x, s, _ = FILO[j]; u = float(sg(t, tG5+.30, tGIT+.05)); v = gir(us(t, tGIT+.05*j, tGEL+.06*j))*.55+io(us(t, tGIT+.05*j, tGEL+.06*j))*.45; q = 1-.62*u; q = q+(1.42-q)*v; k = 1-.34*u*(1-v)+.10*v; return 960+(x-960)*k, 588+(150*s*v+10*s)*v, s*.86*q
def gemiler(K, kp, t):
    kg = (kp[0]+GEM, kp[1], kp[2]); m = MS.KAM['yelken'][:2]; a = 1-float(sg(t, tKAR, tKAR+.30)); son = 1-float(sg(t, tANDA+.45, tG6)); D = float(sg(t, tG5-.75, tG5-.1)); ox, oy = m[0]-960, 0.
    if D > 0 and son > 0: ciz(K, 'm_yelken_deniz', kg, D, merkez=m, bukum=MS.dalgali(t, 3.2, 300, .8, gy=2.8), akis=(.28, 5, t*.25), a=son*(.20+.80*a), kivilcim=.5)
    for j in sorted(range(len(FILO)), key=lambda j: FILO[j][2]):
        g, _, s0, n = FILO[j]; u = us(t, tG5-.10+.04*n, tG5+.36+.04*n)
        if u <= 0 or a*son <= .01: continue
        x, y, s = gemi_yeri(j, t); f = j*1.7; ciz(K, f'm_gemi_{g}', kg, u, x=ox+x+4*math.sin(t*.5+f), y=y-7*s+3*s*math.sin(t*.9+f), sc=s, rot=.022*math.sin(t*.8+f), merkez=m, ortu=1, a=a*son*(.62+.38*min(1, s)), parlak=.95-.16*min(1, s), kivilcim=.6)
        # su hattı: gövdenin altını deniz örter
        X, Y, z = kg; q = MS.resim(f'm_gemi_{g}').en*s*.6; M = np.zeros((H, W), f32); cv2.rectangle(M, (int((ox+x-q-X)*z*S+W/2), int((y-Y)*z*S+H/2)), (int((ox+x+q-X)*z*S+W/2), int((y+96*s+8-Y)*z*S+H/2)), 1., -1); M = cv2.GaussianBlur(M, (0, 0), max(.8, 2.4*z*S)); ciz(K, 'm_yelken_deniz', kg, D, merkez=m, ortu=.97, maske=M*u, bukum=MS.dalgali(t, 3.2, 300, .8, gy=2.8), a=a*son, kivilcim=0)
    if t > tANDA-.14:                                # karanlıktan dalan burun
        u = 1-(1-us(t, tANDA-.14, tANDA+.10))**2.2; v = t-tANDA; x = ox-760+1330*u+70*(1-math.exp(-1.5*max(0, v))); y = 742+16*math.sin(max(0, v)*7)*math.exp(-2.2*max(0, v)); dz = us(t, tG6-.42, tG6+.62); kw = dict(x=x, y=y, sc=2.75, rot=-.035+.045*math.exp(-3*max(0, v))*math.cos(max(0, v)*8), merkez=m)
        if dz <= 0: ciz(K, 'm_gemi_1', kg, 1., ortu=1, parlak=.74, **kw)
        else: dagit(K, 'm_gemi_1', kg, dz, ruzgar=(300, -60), tane=26000, ortu=1, parlak=.80, **kw)
    return K
# ---------- at, adak, şehir, kapı
def at_hali(t):
    """altın atın (x, ölçek, dönme)"""
    b = 1.+.17*O.vur(t, tBUY-.02, .22, .10, .22); x = HX
    ito = O.zarf(t, tSIG+.12, .32, .05, .40); x += 610*ito; r = .05*O.zarf(t, tSIG+.40, .04, .02, .30)      # kapıya yürür, başı kemerin üstüne toslar, geri seker
    g = io(us(t, tCUN+.35, tGIR+.42)); x += (KX+8-x)*g; return x, .94*b*(1-.56*g), r-.03*math.sin(g*math.pi)
def kapi_hali(t): g = float(sg(t, tCUN+.10, tGIR-.05)); s = float(io(us(t, tSAV-.30, tSIZ-.02))); return (1.+.62*g)*(.42/1.62)**s, g, s
def altin(kp, t):
    K = MS.zemin(kp, t); m = (X0, Y0)
    if t < tG6+.7: gemiler(K, kp, t)
    c = lambda ad, u, **k: ciz(K, ad, kp, u, merkez=m, **k); hx, hs, hr = at_hali(t)
    if t > tG6-.3:
        u = us(t, tG6-.10, tG6+.62); son = 1-float(sg(t, tZAR-.2, tZAR+.35))                                   # adak: ışın ve defne, sonra çekilir
        if t > tTAN-.1 and son > 0:
            ciz(K, 'm_tapinak_isik', kp, us(t, tTAN-.05, tTAN+.8), HX+30, Y0-40, sc=1.05, merkez=m, parlak=.55, akis=(.5, 2.4, t*.35), a=.85*son, kivilcim=.2, genis=.16, rot=.02*math.sin(t*.4))
            for s in (-1, 1): ciz(K, 'm_defne', kp, us(t, tATE-.05, tADK+.15), HX+30+s*262, Y0+462, sx=-1. if s > 0 else 1., rot=s*(.03*math.sin(t*.7)-.10*(1-son)), merkez=m, ortu=1, sc=1.02, a=son)
        # şehir: mızrak değince çatlar, çöker; en sonda taçlanır
        yk = us(t, tYIK-.02, tBIL-.02)
        if tZAR-.05 < t < tBIL+.1:
            kw = dict(x=CX, y=GY-52, sc=1.10, merkez=m); tit = 7*float(sg(t, tSEH-.1, tYIK))
            if yk <= 0: ciz(K, 'm_sehir', kp, us(t, tZAR-.05, tSEH), ortu=1, x=CX+tit*math.sin(t*61), y=GY-52+tit*.5*math.sin(t*47), sc=1.10, merkez=m, rot=.004*math.sin(t*39)*(tit > .5))
            else: dagit(K, 'm_sehir', kp, .02+.93*yk**.85, ruzgar=(-60, 0), kip='pul', dusme=760, hucre=46, ortu=1, tane=60000, **kw)
        # kapı: düşen parçalar geri kalkıp kapı olur
        if t > tBIL-.22:
            ks, kg_, sn = kapi_hali(t); gu = us(t, tBIL-.22, tBUY+.10); kw = dict(x=KX, y=GY-17, merkez=m)
            if sn < 1:
                if gu < 1: dagit(K, 'm_kapi', kp, .92*(1-gu)**1.3+1e-3, ruzgar=(50, 0), kip='pul', dusme=620, hucre=46, ortu=1, tane=60000, a=min(1, gu*4), **kw)
                else: ciz(K, 'm_kapi', kp, 1., ortu=1, sc=ks, parlak=.86, a=1-float(sg(sn, .55, 1)), **{**kw, 'x': KX-22*sn, 'y': GY-17-190*sn})
        if t > tSAV-.15:                             # şehir ve güneş
            sn = us(t, tSAV-.02, tSIZ+.16); g = us(t, tSIZ-.10, tKAZ+.50); cx = KX+95
            if g > 0: ciz(K, 'm_gunes', kp, 1., cx+30, Y0+290-470*(1-(1-g)**2.2), sc=1.18, rot=t*.10, a=kis(g*3), merkez=m, ortu=1, parlak=1.1); isik_noktasi(K[0], (cx+30-kp[0])*kp[2]+960, (Y0+290-470*g-kp[1])*kp[2]+540, 300*kp[2], .22*g, (.40, .76, 1.))
            ciz(K, 'm_sehir', kp, sn, x=cx, y=GY-118, sc=1.12, merkez=m, ortu=1)
        if t < tSIZ+.1: c('m_at', u, x=hx, y=GY, sc=hs, rot=hr, sy=1+.0015*math.sin(t*.9), ortu=1, a=1-float(sg(t, tSAV, tSIZ)))
        mizrak_catlak(K, kp, t); metre(K, kp, t)
    return seyirci(K, kp, t)
def mizrak_catlak(K, kp, t):
    if not tZAR-.35 < t < tBIL: return
    X, Y, z = kp; f = lambda P: np.array([((x-X)*z*S+W/2, (y-Y)*z*S+H/2) for x, y in P]); son = 1-float(sg(t, tYIK, tYIK+.3)); hx, hy = HX+128, GY-520; u = us(t, tZAR-.30, tZAR); d = 900*(1-u**.8); tr = 9*math.exp(-6*max(0, t-tZAR))*math.sin(max(0, t-tZAR)*60); ax, ay = .78, -.626; ux, uy = hx+ax*d, hy+ay*d
    P = f([(ux, uy), (ux+ax*560, uy+ay*560+tr)]); cizgi(K[0], P, 5.5*z*S, ALTIN, son, E=K[1], uc=(1, 1)); n = (-ay, ax); cizgi(K[0], f([(ux+ax*80, uy+ay*80), (ux+ax*42+n[0]*15, uy+ay*42+n[1]*15), (ux, uy), (ux+ax*42-n[0]*15, uy+ay*42-n[1]*15), (ux+ax*80, uy+ay*80)]), 4*z*S, ALTIN, son, E=K[1])
    if t > tZAR: e = t-tZAR; isik_noktasi(K[0], (hx-X)*z+960, (hy-Y)*z+540, 60*z, 1.3*math.exp(-7*e))
    c = us(t, tZAR+.02, tSEH+.05)                    # çatlak: böğürden yere, yerden şehre
    if c > 0:
        r = np.random.default_rng(4); Q = [(hx, hy), (hx+34, hy+90), (hx-6, hy+170), (hx+30, hy+260), (hx+10, hy+360), (hx+52, GY-60)]; x = hx+52
        while x < CX+260: x += r.uniform(34, 74); Q.append((x, GY-40+r.uniform(-26, 26)))
        Q = np.array(Q, np.float64); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; s = np.linspace(0, L[-1]*c, 160); q = np.stack([np.interp(s, L, Q[:, 0]), np.interp(s, L, Q[:, 1])], 1); cizgi(K[0], f(q), 6.5*z*S, (.62, .90, 1.), son, E=K[1], uc=(1, .4)); isik_noktasi(K[0], (q[-1, 0]-X)*z+960, (q[-1, 1]-Y)*z+540, 30*z, 1.1*son)
def metre(K, kp, t):
    if not tYAP-.12 < t < tCUN+.35: return
    hx, hs, _ = at_hali(tYAP); ust = GY-842*hs; q = io(us(t, tKAP-.05, tSIG-.05)); x = HX+215+(KX-104-HX-215)*q; a = 1-float(sg(t, tCUN-.05, tCUN+.3)); kal = -46*math.sin(q*math.pi); esik = GY-17-560+158*(1-math.sqrt(1-(104/158)**2))
    MS.cetvel(K, kp, x, ust+kal, GY+kal, 1-(1-us(t, tYAP-.10, tYAP+.32))**3, 34, a, 3.4, esik=esik if q > .985 else None, yan=1, t=t)
    e = t-(tSIG+.44)                                 # "tok": alın kemere vurunca kıvılcım
    if 0 < e < .5: O.kivilcim(K[0], kp, HX+590, GY-830, t, tSIG+.44, n=34, hiz=520, r=3.8, tohum=3, yay_=2.2)
def kam3(t):
    """tiyatronun kamerası: yıldızlardan denize iner, resimden resme sıçrar"""
    x, y, z = yol(t, [(tG5-1.0, (X0, Y0-900, 1.0)), (tG5-.10, (X0, Y0-6, 1.0), git), (tGIT, (X0, Y0, 1.02), io), (tGEL+.2, (X0, Y0+10, 1.0), io), (tANDA-.1, (X0, Y0+6, 1.06), io), (tANDA+.12, (X0-20, Y0, 1.0), cik), (tG6, (X0, Y0, 1.0), io), (tG6+.6, (HX+30, Y0, 1.03), cik), (tADK+.2, (HX+30, Y0+4, 1.10), io), (tZAR+.02, (HX+30, Y0, 1.06), io), (tSEH-.02, (HX+560, Y0, .97), git), (tYIK, (HX+560, Y0, 1.0), io), (tBIL, (HX+530, Y0, .97), io), (tBUY+.18, (HX+480, Y0-10, .93), cik), (tKAP, (HX+480, Y0-10, .95), io), (tSIG+.1, (HX+520, Y0-8, .98), git), (tCUN+.2, (HX+520, Y0-8, .99), io), (tGIR+.35, (KX, Y0-4, 1.0), git), (tSIZ, (KX+70, Y0-6, 1.02), io), (tKAZ+1.2, (KX+85, Y0-20, 1.10), io)])
    s = O.sars(t, [(tANDA, 30.), (tZAR, 10.), (tYIK+.05, 22.), (tYIK+.35, 16.), (tBUY, 14.), (tSIG+.44, 18.)]); a, b = el(t, 2.2, 4); return x+(a+s[0])/z, y+(b+s[1])/z, z

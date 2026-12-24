"""G05-G06: genç adamın altın tiyatrosu. Önde karanlık seyirci başları, karşılarında tek iplikten doğan resimler.
altin(kp, t) -> (F, E): bütün tiyatro, kp kamerasıyla ('olcu' dünyası). Aynı işlev hem doğrudan hem kralın göz bebeğinin içinde çağrılır.
Vuruşlar: gemiler gider, döner, kararır, burun karanlıktan dalar | "tanrıça": Pallas heykeli çizilir (I ve L'de görülen heykelin aynısı), defne, eğilen başlar | mızrak ata değer, HEYKELİN gözleri yanar, gökten inen şimşek kulenin tepesine çarpar, kule yarılır, şehir çöker | parçalar kapı olur, at büyür, şerit metre, "tok" | at içeri girer, şapkalar havaya, şehrin üstünde güneş."""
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
tSIM = tSEH+.05                                      # şimşek kuleye çarpar (ses: gök gürültüsü)
tSAP = tSAV+.10                                      # şapkalar fırlar
SX = HX-352.; SY = 868.; SSC = 1.36                  # heykelin yeri (kaidenin altı) ve boyu
yum = lambda u: u*u*(3-2*u)                           # savrulmayan kamera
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
# şapkalar: (kumaş BGR, dış çizgi, iç çizgiler [altın mı, noktalar], siperlik elipsi, boy); havadayken tek bakışta şapka okunsun diye çizildi, baş kesiklerinden alınmadı
SAPKA = [((.050, .040, .175), [(-74, 22), (-66, -22), (-40, -74), (2, -118), (52, -146), (92, -138), (84, -120), (62, -104), (66, -58), (74, -14), (76, 20)], [(1, [(-70, 4), (0, 22), (74, 0)]), (0, [(-30, -8), (-8, -62), (44, -116)]), (0, [(22, 2), (30, -52), (56, -100)])], (0, 26, 104, 26, -2), 1.10),
    ((.052, .092, .050), [(-62, 18), (-66, -30), (-52, -72), (-16, -88), (24, -86), (56, -66), (66, -26), (62, 18)], [(1, [(-64, -6), (0, 12), (64, -8)]), (1, [(50, -4), (74, -52), (116, -104), (152, -118)]), (1, [(74, -52), (104, -58)]), (1, [(92, -78), (128, -84)]), (0, [(-34, -14), (-34, -66)])], (0, 26, 134, 30, 3), 1.05),
    ((.125, .058, .034), [(-58, 20), (-74, -34), (-84, -92), (-30, -112), (34, -112), (86, -94), (74, -34), (58, 20)], [(1, [(-66, -12), (0, 8), (66, -12)]), (1, [(-56, -10), (-96, -60), (-150, -84)]), (1, [(-96, -60), (-126, -58)]), (0, [(-20, 0), (-30, -100)]), (0, [(24, 0), (34, -100)])], (0, 26, 112, 27, -3), 1.02),
    ((.040, .070, .120), [(-70, 24), (-60, -34), (-34, -96), (6, -140), (18, -140), (44, -92), (64, -32), (72, 24)], [(1, [(-68, 6), (0, 26), (70, 4)]), (0, [(-22, 0), (-6, -66), (10, -124)]), (0, [(34, -4), (28, -60), (14, -122)])], (0, 28, 98, 25, 2), 1.08)]
@functools.lru_cache(None)
def _sapka(j, k=2.):
    renk, dis, ic, (ex, ey, rx, ry, ac), _ = SAPKA[j]; x0, y0, w, h = -170, -170, 340, 250; w_, h_ = int(w*k), int(h*k); q = lambda P: np.round((np.asarray(P, np.float64)-(x0, y0))*k*8).astype(np.int32); m = np.zeros((h_, w_), np.uint8); tac = egri([dis[0]]+dis+[dis[-1]], 90); sip = np.array([(ex+rx*math.cos(u)*math.cos(math.radians(ac))-ry*math.sin(u)*math.sin(math.radians(ac)), ey+rx*math.cos(u)*math.sin(math.radians(ac))+ry*math.sin(u)*math.cos(math.radians(ac))) for u in np.linspace(0, 2*math.pi, 80)])
    cv2.fillPoly(m, [q(tac)], 255, cv2.LINE_AA, 3); m2 = np.zeros_like(m); cv2.fillPoly(m2, [q(sip)], 255, cv2.LINE_AA, 3); t_, s_ = m.astype(f32)/255, m2.astype(f32)/255; a = np.maximum(t_, s_); Y, X = np.mgrid[0:h_, 0:w_].astype(f32); g = np.clip(1.25-Y/h_*.75+.18*np.sin(X/k*.16), .3, 1.6); r = np.random.default_rng(j).normal(0, 1, (h_, w_)).astype(f32); g += cv2.GaussianBlur(r, (0, 0), 2.2)*.55; C = np.array(renk, f32)*g[..., None]; C = C*(1-.55*(s_*(1-t_)))[..., None]
    al = np.zeros((h_, w_), f32); koyu = np.zeros((h_, w_), np.uint8); alt_ = np.zeros((h_, w_), np.uint8)
    for au, P in ic: cv2.polylines(alt_ if au else koyu, [q(egri([P[0]]+list(P)+[P[-1]], 40))], False, 255, int(3.0*k) if au else int(2.4*k), cv2.LINE_AA, 3)
    cv2.polylines(alt_, [q(tac)], False, 255, int(2.6*k), cv2.LINE_AA, 3); cv2.polylines(alt_, [q(sip)], True, 255, int(2.8*k), cv2.LINE_AA, 3); arka = (Y/k+y0 < ey-1)*(t_ > .5); al = alt_.astype(f32)/255; sipc = np.zeros((h_, w_), np.uint8); cv2.polylines(sipc, [q(sip)], True, 255, int(2.8*k), cv2.LINE_AA, 3); al = np.where(arka & (sipc > 0), 0, al); al = cv2.GaussianBlur(al, (0, 0), .7); ko = koyu.astype(f32)/255
    C = C*(1-ko*.75)[..., None]; C = C*(1-al[..., None])+al[..., None]*np.array((.26, .62, .92), f32); a = np.clip(np.maximum(a, al), 0, 1); C = C*a[..., None]; R, E, kk, d = np.dstack([C, a])*255, np.dstack([al*.9, .5*a, .5*a])*255, k, []
    while min(R.shape[:2]) > 24: d.append((kk, np.clip(R+.5, 0, 255).astype(np.uint8), np.clip(E+.5, 0, 255).astype(np.uint8))); R, E, kk = cv2.resize(R, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), kk/2
    p = Yama(f'sapka{j}', k, x0, y0, d[0], (0., -40.)); p.d = d; return p
def sapkalar(K, kam, t):
    """savaşı siz kazanırsınız: dört şapka havaya; en tepede asılı kalmış gibi yavaşlar, sonra döne döne iner"""
    for j, (x, vx, vy, t0, w) in enumerate(((395, 60, -1300, .00, 3.1), (1240, -70, -1440, .10, -2.6), (660, 110, -1210, .16, -3.4), (1560, -30, -1370, .05, 2.9))):
        u = t-(tSAP+t0)
        if 0 < u < 2.1: y = 800+vy*u+.5*1560*u*u; koy(K, _sapka(j), X0-960+x+vx*u, Y0-540+y, (X0+(kam[0]-X0)*SKAY, Y0+(kam[1]-Y0)*.55, kam[2]), sc=SAPKA[j][4], rot=w*u*.62, bul=.5*kam[2])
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
    e(tSAP-.16+h*.22, -58, 0., .30)                                               # kazanırsınız: dikilir, zıplar
    if t > tSAP: y -= 16*abs(math.sin((t-tSAP)*7.5+i*1.3))*float(sg(t, tSAP, tSAP+.4))
    return x, y, r
SKAY = .25                                           # seyircinin sahneyle birlikte kayma oranı
def seyirci(K, kam, t, a=1.):
    X, Y, z = kam; pr = 1.+.9*O.zarf(t, tANDA-.05, .08, .7, .5)+.5*float(sg(t, tSAP, tSAP+.5))
    for i in (3, 1, 5, 2, 6, 0, 4):
        dx, dy, r = tepki(i, t); x, sc = DUR[i]; px = X0-960+x; d = 1.12                                          # öne yakın: kamera kayınca daha çok kayar
        koy(K, _siluet(i), X0+(px-X0)+dx, Y0+540+40+dy, (X0+(X-X0)*SKAY, Y0+(Y-Y0)*.55, z), sc=sc*1.0, rot=r, ayna=bool(KIM[i][2]), a=a, bul=1.2*z, ton=(pr, pr, pr))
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
    g = io(us(t, tCUN+.30, tGIR+.30)); x += (KX+8-x)*g; return x, .94*b*(1-.56*g), r-.03*math.sin(g*math.pi)
def kapi_hali(t): g = float(sg(t, tCUN+.10, tGIR-.05)); s = float(io(us(t, tGIR+.36, tSAV+.02))); return (1.+.62*g)*(.42/1.62)**s, g, s
def altin(kp, t):
    K = MS.zemin(kp, t); m = (X0, Y0)
    if t < tG6+.7: gemiler(K, kp, t)
    c = lambda ad, u, **k: ciz(K, ad, kp, u, merkez=m, **k); hx, hs, hr = at_hali(t)
    if t > tG6-.3:
        u = us(t, tG6-.10, tG6+.62); son = 1-float(sg(t, tZAR-.05, tZAR+.45))                                  # adak: ışın ve defne, sonra çekilir
        gc = HX-10.; hv = 1-float(sg(t, tYIK+.12, tBIL-.05))                                                    # heykel şehir çökene dek durur
        if t > tTAN-.1 and son > 0:
            ciz(K, 'm_tapinak_isik', kp, us(t, tTAN+.05, tTAN+.9), gc, Y0-60, sc=1.10, merkez=m, parlak=.42, akis=(.5, 2.4, t*.35), a=.75*son, kivilcim=.2, genis=.16, rot=.02*math.sin(t*.4))
            for s in (-1, 1): ciz(K, 'm_defne', kp, us(t, tATE+.12, tADK+.25), gc+s*520, Y0+452, sx=-1. if s > 0 else 1., rot=s*(.03*math.sin(t*.7)-.10*(1-son)), merkez=m, ortu=1, sc=1.02, a=son)
        if t > tTAN-.12 and hv > 0:
            hu = us(t, tTAN-.10, tATE+.22); ciz(K, 'sG_heykel', kp, hu, SX, SY, sc=SSC, merkez=m, ortu=1, a=hv, parlak=.74, akis=(.10, 2, t*.4), genis=.07)
            gz = O.zarf(t, tZAR+.10, .06, tYIK-tZAR, .30)                                                       # gözleri yanar
            if gz > 0 and hv > 0:
                for gx, gy in MS.resim('sG_heykel').j['goz']: px, py = SX+(gx-958)*SSC, SY+(gy-1000)*SSC; X, Y, z = kp; ex, ey = (px-X)*z+960, (py-Y)*z+540; isik_noktasi(K[0], ex, ey, 4.2*z, 1.5*gz*hv*(.85+.15*math.sin(t*31)), (.90, .98, 1.)); isik_noktasi(K[0], ex, ey, 17*z, .16*gz*hv)
        # şehir: mızrak değince çatlar, çöker; en sonda taçlanır
        yk = us(t, tYIK-.02, tBIL-.02)
        if tZAR-.05 < t < tBIL+.1:
            if t < tSIM: ciz(K, 'm_sehir', kp, us(t, tZAR-.05, tSEH-.02), CX, SEY, sc=SESC, merkez=m, ortu=1)
            elif yk <= 0: yarik_sehir(K, kp, t, m)
            else:                                    # iki yaka ayrı ayrı dökülür
                ms = yarik_maske(kp); U = .02+.93*yk**.85; ay_ = YARIK*(1+2.2*yk); g = int(round(YARIK*(1-float(sg(yk, .08, .40)))*kp[2]*S)); m1, m2 = np.roll(ms, -g, 1)[..., None], np.roll(1-ms, g, 1)[..., None]; bos = [v.copy() for v in K]; q = [[v.copy() for v in K] for _ in range(2)]
                for (yon, kk_) in zip((-1, 1), q): dagit(kk_, 'm_sehir', kp, U, ruzgar=(yon*110-20, 0), kip='pul', dusme=760, hucre=46, ortu=1, tane=60000, x=CX+yon*ay_, y=SEY, sc=SESC, rot=yon*(.026+.05*yk), merkez=m)
                for i in (0, 1): K[i][:] = bos[i]*np.clip(1-m1-m2, 0, 1)+q[0][i]*m1+q[1][i]*m2
        # kapı: düşen parçalar geri kalkıp kapı olur
        if t > tBIL-.22:
            ks, kg_, sn = kapi_hali(t); gu = us(t, tBIL-.22, tBUY+.10); kw = dict(x=KX, y=GY-17, merkez=m)
            if sn < 1:
                if gu < 1: dagit(K, 'm_kapi', kp, .92*(1-gu)**1.3+1e-3, ruzgar=(50, 0), kip='pul', dusme=620, hucre=46, ortu=1, tane=60000, a=min(1, gu*4), **kw)
                else: ciz(K, 'm_kapi', kp, 1., ortu=1, sc=ks, parlak=.86, a=1-float(sg(sn, .55, 1)), **{**kw, 'x': KX-22*sn, 'y': GY-17-190*sn})
        if t > tGIR+.40:                             # şehir ve güneş
            sn = us(t, tGIR+.56, tSAV+.22); g = us(t, tSAV+.02, tSIZ+.40); cx = KX+95
            if g > 0: ciz(K, 'm_gunes', kp, 1., cx+30, Y0+290-470*(1-(1-g)**2.2), sc=1.18, rot=t*.10, a=kis(g*3), merkez=m, ortu=1, parlak=1.1); isik_noktasi(K[0], (cx+30-kp[0])*kp[2]+960, (Y0+290-470*g-kp[1])*kp[2]+540, 300*kp[2], .22*g, (.40, .76, 1.))
            ciz(K, 'm_sehir', kp, sn, x=cx, y=GY-118, sc=1.12, merkez=m, ortu=1)
        if t < tSAV+.35: c('m_at', u, x=hx, y=GY, sc=hs, rot=hr, sy=1+.0015*math.sin(t*.9), ortu=1, a=1-float(sg(t, tSAV-.10, tSAV+.25)))
        mizrak_deger(K, kp, t); simsek(K, kp, t); metre(K, kp, t)
    return seyirci(K, kp, t)
def mizrak_deger(K, kp, t):
    """"Ona zarar verirseniz": altın mızrak gelir, atın böğrüne değer"""
    if not tZAR-.35 < t < tBIL: return
    X, Y, z = kp; f = lambda P: np.array([((x-X)*z*S+W/2, (y-Y)*z*S+H/2) for x, y in P]); son = 1-float(sg(t, tYIK-.10, tYIK+.2)); hx, hy = HX+214, GY-560; u = us(t, tZAR-.30, tZAR); d = 900*(1-u**.8); tr = 9*math.exp(-6*max(0, t-tZAR))*math.sin(max(0, t-tZAR)*60); ax, ay = .78, -.626; ux, uy = hx+ax*d, hy+ay*d
    if son <= 0: return
    P = f([(ux, uy), (ux+ax*520, uy+ay*520+tr)]); cizgi(K[0], P, 5.5*z*S, ALTIN, son, E=K[1], uc=(1, 1)); n = (-ay, ax); cizgi(K[0], f([(ux+ax*80, uy+ay*80), (ux+ax*42+n[0]*15, uy+ay*42+n[1]*15), (ux, uy), (ux+ax*42-n[0]*15, uy+ay*42-n[1]*15), (ux+ax*80, uy+ay*80)]), 4*z*S, ALTIN, son, E=K[1])
    if t > tZAR: e = t-tZAR; isik_noktasi(K[0], (hx-X)*z+960, (hy-Y)*z+540, 60*z, 1.2*math.exp(-7*e)); O.kivilcim(K[0], kp, hx, hy, t, tZAR, n=14, hiz=260, r=2.6, tohum=9)
SESC = .94; SEY = GY-64.; KULE = (CX+.5*0+120.4*SESC, SEY-740*SESC)                                              # şehrin boyu, yeri; en yüksek kulenin ucu
def _kirik(P, n, sal, tohum):
    """noktalar arasında kırık çizgi (şimşek, çatlak)"""
    r = np.random.default_rng(tohum); o = []
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        L = math.hypot(bx-ax, by-ay); nx, ny = -(by-ay)/L, (bx-ax)/L
        for i in range(n): u = i/n; k = 0 if i == 0 else sal*(1 if i % 2 else -1)*r.uniform(.45, 1.); o.append((ax+(bx-ax)*u+nx*k, ay+(by-ay)*u+ny*k))
    return np.array(o+[P[-1]], np.float64)
SIMSEK = _kirik([(KULE[0]+210, -260), (KULE[0]+64, 60), KULE], 4, 34, 8); CATLAK = _kirik([KULE, (KULE[0]-10, KULE[1]+250), (KULE[0]+16, KULE[1]+480), (KULE[0]-14, SEY+20)], 5, 17, 3)
YARIK = 24.                                          # yakaların ayrılması (birim)
def _ekp(kp, P): X, Y, z = kp; return np.stack([(P[:, 0]-X)*z*S+W/2, (P[:, 1]-Y)*z*S+H/2], 1)
def yarik_maske(kp):
    """çatlağın solu 1, sağı 0 (ekran)"""
    L = _ekp(kp, CATLAK); L = np.vstack([[(L[0, 0], -9999)], L, [(L[-1, 0], 9999)]]); ms = np.zeros((H, W), np.uint8); cv2.fillPoly(ms, [np.round(np.vstack([[(-9999, -9999)], L, [(-9999, 9999)]])*4).astype(np.int32)], 255, cv2.LINE_AA, 2); return ms.astype(f32)/255
def yarik_sehir(K, kp, t, m):
    """şimşekten sonra: çatlak kulenin ucundan yere koşar, iki yaka ayrılır"""
    c = us(t, tSIM+.02, tSIM+.22); a = float(sg(t, tSIM+.10, tYIK-.04)); X, Y, z = kp; tit = 6*(1-us(t, tSIM, tYIK+.1)); dx = tit*math.sin(t*61); Q = CATLAK; f = lambda P: _ekp(kp, P); ms = yarik_maske(kp); d = YARIK*a
    if c > .3: L = f(Q); ka = np.vstack([L-(d*z*S*.92, 0), (L+(d*z*S*.92, 0))[::-1]]); mm = np.zeros((H, W), np.uint8); cv2.fillPoly(mm, [np.round(ka*4).astype(np.int32)], 255, cv2.LINE_AA, 2); mm = mm.astype(f32)[..., None]*f32(a/255); K[0][:] = K[0]*(1-mm)+mm*np.array(MS.LACI, f32)*.35; K[1][..., 0] *= 1-mm[..., 0]
    for yon, mk in ((-1, ms), (1, 1-ms)): k = int(round(yon*d*z*S)); mk = np.roll(mk, k, 1) if k else mk; ciz(K, 'm_sehir', kp, 1., CX+dx+yon*d, SEY, sc=SESC, rot=yon*.026*a, merkez=m, ortu=1, maske=mk)
    n = max(2, int(len(Q)*c)); P = Q[:n]
    for yon in (-1, 1): cizgi(K[0], f(P+(yon*d, 0)), (3.0+2.6*(1-a))*z*S, (.40, .76, .98), 1., E=None, uc=(1, .4))
    if c < 1: isik_noktasi(K[0], (P[-1, 0]-X)*z+960, (P[-1, 1]-Y)*z+540, 22*z, 1.1)
def simsek(K, kp, t):
    """gökten iner, doğrudan surun en yüksek kulesine çarpar; iki kez titrer"""
    e = t-tSIM
    if not -.07 < e < .72: return
    X, Y, z = kp; f = lambda P: np.stack([(P[:, 0]-X)*z*S+W/2, (P[:, 1]-Y)*z*S+H/2], 1); u = us(e, -.07, .0); g = max(math.exp(-5.5*max(0, e)), .95*math.exp(-13*abs(e-.20)), .70*math.exp(-10*abs(e-.38))); F = K[0]
    if g < .03: return
    P = SIMSEK; L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.linspace(0, L[-1]*u, 60); q = np.stack([np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])], 1); A_ = np.zeros((H, W, 3), f32); w = np.linspace(15., 7., 60)*z*S; cizgi(A_, f(q), w, (.42, .80, 1.), 1., uc=(1, .7)); cizgi(A_, f(q), w*.45, (.85, .97, 1.), 1., uc=(1, .7))
    for i, (j, bx, by) in enumerate(((3, -150, 120), (5, 120, 150), (6, -96, 104))):                              # dallar
        if u >= 1: cizgi(A_, f(_kirik([tuple(P[j]), (P[j][0]+bx, P[j][1]+by)], 4, 15, 20+i)), np.linspace(7., 1.6, 5)*z*S, (.42, .80, 1.), .9, uc=(1, .1))
    F += A_*g*1.15; q_ = cv2.GaussianBlur(cv2.resize(A_, (W//8, H//8), interpolation=cv2.INTER_AREA), (0, 0), 3.4*S*2); F += cv2.resize(q_, (W, H), interpolation=cv2.INTER_LINEAR)*g*2.2*np.array((.75, .92, 1.), f32)
    if e >= 0: ex, ey = (KULE[0]-X)*z+960, (KULE[1]-Y)*z+540; isik_noktasi(F, ex, ey, 34*z, 1.2*math.exp(-9*e)); O.kivilcim(F, kp, KULE[0], KULE[1], t, tSIM, n=34, hiz=560, r=3.8, tohum=6, yay_=2.6); F += np.array((.075, .060, .040), f32)*g*(1.2-.6*np.clip(vv+.6, 0, 1))[..., None]
def metre(K, kp, t):
    if not tYAP-.12 < t < tCUN+.35: return
    hx, hs, _ = at_hali(tYAP); ust = GY-842*hs; q = io(us(t, tKAP-.05, tSIG-.05)); x = HX+215+(KX-104-HX-215)*q; a = 1-float(sg(t, tCUN-.05, tCUN+.3)); kal = -46*math.sin(q*math.pi); esik = GY-17-560+158*(1-math.sqrt(1-(104/158)**2))
    MS.cetvel(K, kp, x, ust+kal, GY+kal, 1-(1-us(t, tYAP-.10, tYAP+.32))**3, 34, a, 3.4, esik=esik if q > .985 else None, yan=1, t=t)
    e = t-(tSIG+.44)                                 # "tok": alın kemere vurunca kıvılcım
    if 0 < e < .5: O.kivilcim(K[0], kp, HX+590, GY-830, t, tSIG+.44, n=34, hiz=520, r=3.8, tohum=3, yay_=2.2)
def kam3(t):
    """tiyatronun kamerası: yıldızlardan denize iner; sonra bir cümlede bir kadraj, yumuşak kayış (savrulma yok)"""
    x, y, z = yol(t, [(tG5-.95, (X0, Y0-460, 1.0)), (tG5+.02, (X0, Y0-6, 1.0), yum), (tGIT, (X0, Y0, 1.02), io), (tGEL+.2, (X0, Y0+10, 1.0), io), (tANDA-.1, (X0, Y0+6, 1.06), io), (tANDA+.14, (X0-20, Y0, 1.0), cik), (tG6, (X0-10, Y0, 1.0), io), (tTAN+.5, (HX+30, Y0, 1.0), yum), (tADK+.3, (HX+34, Y0+2, 1.04), io), (tZAR-.12, (HX+38, Y0+2, 1.04), io), (tSEH-.04, (HX+486, Y0, .92), yum), (tYIK, (HX+490, Y0, .925), io), (tBIL, (HX+492, Y0, .925), io), (tBUY+.3, (HX+480, Y0-10, .93), yum), (tKAP, (HX+480, Y0-10, .94), io), (tSIG+.3, (HX+520, Y0-8, .98), yum), (tCUN+.1, (HX+520, Y0-8, .99), io), (tGIR+.34, (KX+40, Y0-4, 1.0), yum), (tSAV, (KX+66, Y0-6, 1.0), io), (tKAZ+1.2, (KX+85, Y0-14, 1.06), io)])
    s = O.sars(t, [(tANDA, 30.), (tZAR, 9.), (tSIM, 20.), (tYIK+.05, 22.), (tYIK+.35, 16.), (tBUY, 14.), (tSIG+.44, 18.)]); a, b = el(t, 2.2, 4); return x+(a+s[0])/z, y+(b+s[1])/z, z

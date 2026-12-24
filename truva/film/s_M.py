"""M: "Sen de": atın bakışı, her demirde bir çentik. "Bu video dört kez durdu": dört dik levha ekrana çakılır; film geri sarar, dört donmanın her birinde genç adam bize göz kırpar.
"Sesi tanıyordun": dört levhada dört kez aynı yüz, birlikte göz kırpar. "Kapatmadın": dört levha atın kapağının tahtalarına döner, kapak aralık kalır.
Sonra gemilerin sorusu ve "Aptal mıydın?". Malzeme: gerisar.py."""
from motor import *
from zaman import A, Z, DURMA
import oyun as O, at_goz, portre, glob, json, s_A_soru as SORU
from at import at, mizrak
from delik import delik_goz
L = lambda: levha('levha'); R = list(Z['TEKRAR'].values()); G = f'{VERI}/gerisar'; HARF = 'EFHK'; from at_kapak import H0, H1, B0, B1
T0 = Z['SAHNE']['M']; tSen, tBu = A('M01@Sen'), A('M02'); tDort = A('M02@dört'); tSar = A('M02$')+.12; tM4, tM5 = A('M04'), A('M05'); tM6 = A('M06'); tGem = A('M06@Gemiler'); tM7, tM8, tM9 = A('M07'), A('M08'), A('M09'); tN = Z['SAHNE']['N']; tKAP = A('M05@kapatmadın')-.30; tGOZK = A('M04@sesi')+.12; tGOZ4 = A('M05@geldi')+.20      # levhalar kapağa iner; önce dördüncü yüz, sonra (sözün boşluğunda) dördü birden ağır ağır göz kırpar
# ---------- malzeme (yoksa sahte kare: sahneler bitmeden de denenebilsin)
@functools.lru_cache(40)
def resim(p, en=None):
    im = cv2.imread(p)
    if im is None: return None
    if en and im.shape[1] != en: im = cv2.resize(im, (en, en*9//16), interpolation=cv2.INTER_AREA)
    return im.astype(f32)*f32(1/255)
@functools.lru_cache(1)
def yuzler(): return [json.load(open(f'{G}/buyuk/{h}.json'))['yuz'] if os.path.exists(f'{G}/buyuk/{h}.json') else (960., 540., 200.) for h in HARF]
@functools.lru_cache(1)
def kucukler(): Q = sorted(glob.glob(f'{G}/kucuk/*.jpg')); return [(float(os.path.basename(q)[:-4]), q) for q in Q]
def sahte(i): return resim(f'{VERI}/gerisar_sahte_{i%4}.jpg')
def donmus(i, d, en=None):                             # don 0..1 -> en yakın göz kırpma anı
    a = min((0, 46, 50, 55, 60, 64), key=lambda v: abs(v-100*d)) if .44 < d < .66 else 0; r = resim(f'{G}/buyuk/{HARF[i]}_{a:02d}.jpg', en); return r if r is not None else sahte(i)
tGERI = .30
def icerik(i, t):
    """i. tekrarda ekranda o an ne var. -> (resim BGR, yakınlaşma (cx,cy,s) | None)"""
    r = R[i]
    if t < r['s']:
        if i == 0 and t > tSar and kucukler():         # geri sarma: hızlanıp duran ters akış
            u = kis((t-tSar)/max(.1, r['s']-tSar)); K_ = kucukler(); v0, v1 = K_[-1][0], K_[0][0]; v = v0+(v1-v0)*(u*u*(3-2*u)); q = min(K_, key=lambda a: abs(a[0]-v))[1]; return resim(q), None
        u = (t-r['s']+tGERI)/tGERI                     # tekrar başlamadan önce o parça hızla geri sarılır (kesme olmasın)
        if i and u > 0: n = round((r['e']-r['s'])*30*u*u*(3-2*u)); q = resim(f'{G}/tam/{HARF[i]}_{n:03d}.jpg'); return (q if q is not None else donmus(i, 0, 960)), None
        return donmus(i, 0, 960), None
    if t < r['e']: n = round((r['e']-t)*30); q = resim(f'{G}/tam/{HARF[i]}_{n:03d}.jpg'); return (q if q is not None else donmus(i, 0, 1920)), None
    x, y, w = yuzler()[i]; u = io((t-r['demir']-.04)/.62); s = 1+(max(1., YUZ*1.25/w)-1)*u; d = .46+(t-r['demir']-.56)/.26*.18; return donmus(i, d if .46 <= d <= .64 else 0), (x, y, s)
def tekrar(t):
    """film geri sarılır, donar; kamera genç adamın yüzüne iner, o göz kırpar. Tam ekran."""
    i = max([0]+[j for j in range(4) if t >= R[j]['s']-tGERI]); C, yk = icerik(i, t); C = np.zeros((9, 16, 3), f32)+.05 if C is None else C; m = W/C.shape[1]; M_ = np.float64([[m, 0, 0], [0, m, 0], [0, 0, 1]])
    if yk is not None:
        cx, cy, s = yk; f = C.shape[1]/1920; px, py = cx*f, cy*f; g = kis((s-1)/1.2); ex = kis(960+(cx-960)*(1-.80*g), cx*s-1920*(s-1), cx*s)*f; ey = kis(540+(cy-540)*(1-.62*g), cy*s-1080*(s-1), cy*s)*f; M_ = M_ @ np.array([[s, 0, ex-s*px], [0, s, ey-s*py], [0, 0, 1]])      # yüz ortaya gelir; karenin dışına hiç taşılmaz
    return cv2.warpAffine(C, M_[:2], (W, H), flags=cv2.INTER_AREA if M_[0, 0] < .5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# ---------- dört dik levha: ekranı dolduran dört şerit, aralarında yaldız çıta
YUZ = 262.                                              # yakın şeritte yüzün eni (1080p): dördü de aynı boyda
@functools.lru_cache(26)
def dilim(i, a, yakin):
    """i. donmuş karenin şeride düşen parçası (uint8), ölçeği ve yüzün parçadaki yeri"""
    im = cv2.imread(f'{G}/buyuk/{HARF[i]}_{a:02d}.jpg'); im = im if im is not None else (sahte(i)*255).astype(np.uint8); k = im.shape[1]/1920; x, y, w = yuzler()[i]; r = (330*w/YUZ, 640*w/YUZ) if yakin else (300., 2000.)
    x0, y0, x1, y1 = [int(v) for v in (max(0, (x-r[0])*k), max(0, (y-r[1])*k), min(im.shape[1], (x+r[0])*k), min(im.shape[0], (y+r[1])*k))]; c = im[y0:y1, x0:x1]; al = c[int((y-w*.5)*k)-y0:int((y+w*.5)*k)-y0, max(0, int((x-w*.5)*k)-x0):int((x+w*.4)*k)-x0]; par = float(np.percentile(al.max(2), 60))/255 if al.size else .6
    if not yakin and k > 1.4: c = cv2.resize(c, None, fx=1.4/k, fy=1.4/k, interpolation=cv2.INTER_AREA); x0, y0, k = x0*1.4/k, y0*1.4/k, 1.4
    return c, k, x-x0/k, y-y0/k, x, y, w, kis(.70/max(par, .05), .85, 2.3)
def serit_resmi(i, a, yakin, buyu=1.):
    """i. şeridin dikdörtgeni: W/4 x H, 0..1"""
    c, k, px, py, x, y, w, kaz = dilim(i, a, yakin); s = max(1.0, YUZ/w)*buyu if yakin else 1.02*buyu; gx = 250. if yakin else kis((x-960)/960*150+240, 120, 360); gy = 500. if yakin else 540+(y-540)*s; m = s*S/k; en = W//4+1
    M_ = np.float32([[m, 0, gx*S-px*k*m], [0, m, gy*S-py*k*m]]); F = cv2.warpAffine(c, M_, (en, H), flags=cv2.INTER_AREA if m < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32)/255
    if yakin: d = ((xx[:, :en]/S-gx)/230)**2+((yy[:, :en]/S-gy+10)/330)**2; F = F*((.20+.80*np.exp(-d**1.4))*kaz)[..., None]
    return F
def cita(F, x, t, a=1.):                               # iki şerit arasındaki yaldız çıta
    r = 6.5*S; d = np.abs(xx-x)/r; m = np.clip((1-d)*r+.5, 0, 1)*a; g = (.52+.55*np.clip(1-np.abs((xx-x)/r+.35)*1.6, 0, 1))*(.78+.30*np.exp(-((yy/H-.5-.55*math.sin(t*1.1+x))/.22)**2)); F *= 1-(np.clip((1.9-d)/.9, 0, 1)*.7*a)[..., None]*(1-m[..., None]); F *= (1-m)[..., None]; F += (m*g)[..., None]*np.array(ALTIN, f32)
def centik4(F, i, t, t0, x, y, boy=52, a=1., renk=ALTIN):    # i+1 çentik; vurulduğu an parlar
    if t < t0: return
    u = kis((t-t0)/.12); g = 1+1.6*math.exp(-6*(t-t0))
    for j in range(i+1): cx = x+(j-i/2)*24; e = (j*37 % 5-2)*1.2; P = [((cx+e)*S, (y-boy/2*u)*S), ((cx-e*.4)*S, y*S), ((cx-e)*S, (y+boy/2*u)*S)]; cizgi(F, P, 12*S, (.02, .02, .02), .75*a, uc=(.6, .3)); cizgi(F, P, 7*S, tuple(np.array(renk)*.95*min(g, 1.9)), a, uc=(.6, .25))
def seritler(t):
    """dört şeridin tam ekran resmi (tDort'tan geri sarmaya; R4'ten kapağa)"""
    F = np.zeros((H, W, 3), f32); yk = t > R[2]['s']; w = W/4
    for i in range(4):
        if not yk: t0 = tDort+i*.17; u = (t-t0+.10)/.12; a, b = 0, 1+.03*kis((t-t0)/1.2)
        else: t0 = R[3]['son']+(3-i)*.05-.02; u = (t-t0)/.16; a, b = 0, 1+.045*kis((t-R[3]['son'])/5.)
        if u <= 0: continue
        R_ = serit_resmi(i, a, yk, b); u = kis(u); c = max(kirp4(t-tGOZ4), kirp4(t-tGOZK)*(i == 3)) if yk else 0.
        if c > 0: v = (0, 50, 55); j = min(1, int(c*2)); f = c*2-j; R_ = serit_resmi(i, v[j], yk, b)*(1-f)+serit_resmi(i, v[j+1], yk, b)*f
        if yk: tI = A('M05')+i*.16; R_ = R_*(1-.70*(i < 3)*float(sg(t, tM4+.10, tM4+.50))*(t < tI)+(.60*math.exp(-6*(t-tI)) if t >= tI else 0.))      # "Atın kapıda durduğunu yeni dinlemiştin": yalnız dördüncüsü ışıkta; "Dördünde de": sırayla yanarlar
        dy = (1-cik(u))*H*(-1 if i % 2 == 0 else 1) if not yk else 0; x0 = int(round(i*w)); x1 = min(W, int(round((i+1)*w))); R_ = R_[:, :x1-x0]
        if dy: M_ = np.float32([[1, 0, 0], [0, 1, dy]]); R_ = cv2.warpAffine(R_, M_, (R_.shape[1], H)); R_ = cv2.blur(R_, (1, max(1, int(abs(dy)*.12) | 1)))
        if yk: R_ = R_*u
        else: R_ = R_*(1+.9*math.exp(-9*max(0., t-t0)))
        F[:, x0:x1] = R_
    for i in range(1, 4):
        t0 = tDort+i*.17 if not yk else R[3]['son']+(3-i)*.05
        if t >= t0: cita(F, i*w, t, kis((t-t0)/.1))
    for i in range(4):
        if not yk: centik4(F, i, t, tDort+i*.17+.05, 480*i+240, 84)
        else: centik4(F, i, t, R[3]['son']+.12, 480*i+240, 84, a=.55); centik4(F, i, t, A('M05')+i*.16 if i < 3 else tM4+.18, 480*i+240, 84)
    return F
def kirp4(w): return 0. if not 0 < w < .66 else float(sg(w, 0., .22)*(1-sg(w, .40, .66)))      # ağır göz kırpma: .66 sn
def dortlu(t):
    """tahtaya dönüş: şeritlerin resmi ekrandan kapağın dörtgenine iner. -> (şeritler, u 0..1)"""
    return seritler(min(t, tKAP+.3)), io((t-tKAP)/.52)
# ---------- "o demir sesini dört kez duydu": her demirde atın yanağına bir çentik
tHAL = [A('M01@demir')+.02+i*.34 for i in range(4)]
def centikler(F, k, t):
    x, y, z = k
    for i, t0 in enumerate(tHAL):
        if t < t0: continue
        u = kis((t-t0)/.10); a = 1-float(sg(t, tBu-.32, tBu-.14)); X_, Y_ = 1586+i*13.5, 2452+i*1.5; e = (i*7 % 3-1)*1.6; q = lambda v: ((X_+e*v-x)*z*S+W/2, (Y_+15.5*v*u-y)*z*S+H/2); P = [q(-1), q(0), q(1)]; g = 1+1.5*math.exp(-6*(t-t0)); cizgi(F, P, 5.4*z*S, (.05, .045, .05), a, uc=(.55, .25)); cizgi(F, P, 2.7*z*S, tuple(np.array(ALTIN)*min(1.9, g)), a, uc=(.5, .25))
        if t-t0 < .5:
            r = np.random.default_rng(50+i)
            for _ in range(9): v = t-t0; dx, dy = r.uniform(-34, 34)*v*2, (r.uniform(-60, -10)+190*v)*v; px, py = (X_+dx-x)*z*S+W/2, (Y_+dy-y)*z*S+H/2; cv2.circle(F, (int(px), int(py)), max(1, int(r.uniform(.5, 1.3)*z*S)), (.86, .86, .88), -1, cv2.LINE_AA)
    return F
# ---------- kamera
def kam_(t):
    """atın üstündeki kamera: göz ("Sen de"), kapak ("kapatmadın"), yine göz ("ikinize de ben anlattım"), yine kapak"""
    y = [(T0-.1, (1700, 2368, 3.4)), (tSen+.1, (1690, 2372, 3.75), io), (tBu, (1690, 2370, 3.95), io), (tKAP-.02, (1978, 3040, 5.1)), (tKAP+.60, (1984, 3040, 4.75), io), (tM6-.42, (1986, 3044, 5.0), io), (tMAS, (1932, 3066, 70.), gir),
         (tSON-.01, (1716, 2384, 3.1)), (tATA+.08, (1716, 2384, 3.15), io), (tGIR+.04, (1712, 2376, 3.6), io), (tCIK-.02, (1692.3, 2361.7, 105.), lambda u: git(u, 2.6)), (tSAV+.10, (2004, 2960, 4.5)), (tSAV+.50, (2004, 3040, 4.6), cik), (tN+1., (2002, 3044, 4.8), io)]
    x, y_, z = yol(t, y); a, b = el(t, 1.4, 11); q = O.sars(t, [(u+.02, 9.) for u in tHAL]) if t < tBu else (0., 0.); return x+(a+q[0])/z, y_+(b+q[1])/z, z
def kapak_ac(t):                                       # levhalar inerken kapalı; "kapatmadın"da aralanır, sonunda açılmaya hazır
    return .13+.05*float(sg(t, tM9, tN)) if t > tMAS else 0. if t < tKAP else .24*O.vur(t, tKAP+.56, .34, 0, .10)
BOYP = 980.; tGIR = tM9-.42; tCIK = tM9-.06; tSAV = A('M09$')+.55                      # atın göz bebeğine giriş, onun göz bebeğinden çıkış, kapağa savrulma
def sinon_kare(t):
    """atın karanlığından onun göz bebeğine: aynı göz. Son bir bakış, sonra gözü kapağa iner."""
    K = kara(); K[0][:] = np.array((.10, .045, .03), f32)*(1-.45*np.clip(uu**2*.5+vv**2*.6, 0, 1))[..., None]; u = cik((t-tCIK)/.75); boy = BOYP*(38.**(1-u))*(1+.035*sg(t, tCIK, tSAV)); gx, gy, _ = portre.yeri('sinon', 'goz', 960, 600, BOYP); k = boy/BOYP; ex, ey = 960+(gx-960)*u, 540+(gy-540)*u
    b = O.gec(t, [(tCIK, (0., 0.)), (tSAV-.10, (-.35, 1.))], .20, 0, .05); portre.sinon(K, ex-(gx-960)*k, ey-(gy-600)*k, boy, bakis=b, kirp=max(O.zarf(t, A('M09$')+.18, .06, .02, .10), .22*float(sg(t, tSAV-.1, tSAV+.1))), agiz=portre.soz_agzi(t, 'M09'), nefes=1.)
    F, E = K; isikla(K, t, kf(t, [(tCIK, .5), (tN, -.4)]), -.5, guc=1., altin=1.); F = parla(F, .84, 16, .34); return F*float(sg(t, tCIK-.02, tCIK+.12))
tBen = A('M06@ben')-.10; tKac = A('M06@kaçtım'); tDUR = A('M06$')+.05; tDOK = tM7-1.95; tMAS = tM6-.06; tSON = tM7-.42             # altın masalın geri gelişi: karanlığa dal, sıra, kopan ip, gemiler, sessizlik
def masal_kare(t):
    """yalanın açığı: bir can istemişti, o can kaçtı; öyleyse gemiler nasıl gitti? Altın gemiler donar kalır, üç saniye kimse konuşmaz, sonra yaldız pul pul dökülür"""
    import masal as MS; g = lambda a, s: kis((t-a)/s)
    if t < tBen: k = MS.KAM['nefes']; k = (k[0]+30*g(tMAS, 2.6), k[1], 1.+.05*g(tMAS, 2.6)); K = MS.zemin(k, t); MS.dizi(K, k, t, g(tMAS, .55), kf(t, [(tMAS+.35, 205.), (A('M06@can')-.05, 1440.), (A('M06@can')+.30, 1712.)], git), 1., bas={'A': (.10, 1.)})
    elif t < tGem-.12: k = MS.KAM['ip']; K = MS.zemin(k, t); MS.ip(K, k, t, 1., g(tBen, max(.15, tKac-tBen)), g(tKac, .5))
    else: k = MS.KAM['yelken']; k = (k[0], k[1], 1.+.06*io(g(tGem, 4.5))); K = MS.zemin(k, t); MS.yelken(K, k, t, .30+.70*g(tGem-.12, .7), g(tGem, .9), .30*g(tGem+.1, 1.2), io(g(tDUR-.25, .35)), g(tDOK, 1.5) if t > tDOK else 0.)
    F = isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]; F = parla(F, .72, 16, .42); gir_ = max(1-g(tBen-.0, .001)*0, 0); a = min(1., g(tMAS, .16)) if t < tBen else 1.; u = min(abs(t-tBen), abs(t-(tGem-.12))); F = F*(a*(.25+.75*sg(u, 0, .09)) if u < .09 else a); return F*(1-float(sg(t, tSON-.16, tSON)))
tY2 = A('M07@mıydın')-.10; tY3 = A('M07$')+.10; tHEP = A('M08@Onlar')-.12; tIN = A('M08@değildi#2')-.05; tATA = A('M08$')+.04      # açılıştaki üç yüz: aynı soru, bu kez sana
def kam_yuz(t):
    x, y, z = yol(t, [(tSON, (571, 860, 9.4)), (tY2-.02, (572, 859, 10.0), io), (tY2, (546, 757, 9.3), kesme), (tY3-.02, (547, 756, 9.8), io), (tY3, (864, 1024, 8.3), kesme), (tHEP-.02, (866, 1022, 9.2), io), (tHEP, (606, 905, 2.12), kesme), (tATA+.12, (604, 902, 2.30), io)]); a, b = el(t, 2., 5); return x+a/z, y+b/z, z
def yuz_kare(t):
    """"Aptal mıydın?": açılışın üç yüzü yine bize bakar; "Değildin": kral gözünü yumar; "Onlar da değildi": herkes bize bakar, sonra gözler iner"""
    import s_A_halk as HK
    k = kam_yuz(t); K = levha('164v_z').ciz(k); inis = O.vur(t, tIN, .4, 0, .03); eg = lambda j: float(sg(t, tIN+.03*(j % 6), tIN+.30+.03*(j % 6)))
    HK.halk(K, k, t, 26., lambda j, ad: (.0, .85*eg(j)), ac=.12, at_bak=(0., .25), kirp=.45*float(sg(t, tIN, tIN+.35)), serit=0., tek={'c_priamos': dict(bakis=(0., .7*inis), kirp=max(O.zarf(t, A('M08@Değildin')+.02, .22, .34, .24), .45*inis), bas_rot=.05*O.zarf(t, A('M08@Değildin')-.02, .25, .3, .3))})
    F, E = K; isikla(K, t, kf(t, [(tSON, .4), (tATA, -.3)]), -.45, guc=.95, altin=1., cam=.6); F = parla(F, .84, 16, .35); F = odak(F, 0, 0, .55, 5., float(sg(k[2], 4, 8))) if k[2] > 4 else F; F = yolbul(F, kam_yuz, t, 30, .5); return F*float(sg(t, tSON, tSON+.16))
def kare(t, don=None):
    if tMAS <= t < tSON: return bitir(masal_kare(t), int(t*30))
    if tSON <= t < tHEP: i = int(t >= tY2)+int(t >= tY3); y = O.zarf(t, A('M08@Değildin')+.02, .22, .34, .24); return bitir(SORU.soru(i, t, (tSON, tY2, tY3)[i], (tY2, tY3, tHEP)[i], kirp=y if i == 2 else 0., bas=.05*y if i == 2 else 0.)*float(sg(t, tSON, tSON+.16)), int(t*30))
    if tHEP <= t < tATA+.10: return bitir(yuz_kare(t), int(t*30))
    if tCIK-.02 <= t < tSAV+.10: F = sinon_kare(t); return bitir(F*(1-float(sg(t, tSAV-.06, tSAV+.10))), int(t*30))
    if tBu-.10 <= t < tSar: return bitir(parla(seritler(t), .86, 14, .30), int(t*30), ken=.4)
    if tSar <= t < R[3]['son']-.02:                    # dört şerit geri akan filme açılır, sonra tekrarlar tam ekran
        F = tekrar(t); u = kis((t-tSar)/.42)
        if u < 1: [cita(F, j*W/4, t, 1-u) for j in range(1, 4)]; F = F*(.25+.75*u)+seritler(tSar-.01)*(1-u)*.75
        return bitir(F, int(t*30), ken=.4)
    if R[3]['son']-.02 <= t < tKAP:
        F = seritler(t); u = kis((t-R[3]['son'])/.22); F = F+tekrar(min(t, R[3]['son']-.03))*(1-u) if u < 1 else F; return bitir(parla(np.clip(F, 0, 1.2), .86, 14, .30), int(t*30), ken=.4)
    k = kam_(t); x, y, z = k; K = L().ciz(k); F, E = K
    b = O.gec(t, [(T0, at_goz.SAG), (tHAL[0]+.10, (.75, 1.)), (tSen-.04, at_goz.BIZ)], .16, 0, .05); kp = O.zarf(t, tSen-.22, .07, .02, .10)*.85
    at(K, k, bakis=b, kirp=kp, ac=kapak_ac(t), gozler=0., t=t); mizrak(K, k)
    if t > tKAP: a = tKAP+.70; delik_goz(K, k, [(1915, 3108, 24, .12, 29)], bakis=(-.06, .08), kirp=[O.kirpma(t, 3, 2.6)], a=[float(sg(t, a, a+.16)*(1-sg(t, tN-.42, tN-.28)))], ac=kapak_ac(t))      # tek çift: üçgen aralığın tepesinde ikinci çiftin yalnız bir gözü görünüyor, "üçgen içinde göz" okunuyordu
    isikla(K, t, .5*math.sin(t*.7), -.5, guc=.95, altin=.55, cam=.55)
    if t < tBu: centikler(F, k, t)
    F = parla(F, .86, 14, .30); F = yolbul(F, kam_, t, 30, .5)
    if tKAP <= t < tKAP+.62:                           # dört levha kapağın tahtalarına iner
        T_, u = dortlu(t); q = np.array([((p[0]-x)*z*S+W/2, (p[1]-y)*z*S+H/2) for p in (H0, H1, B1, B0)], np.float64); r = np.array([(0, 0), (W, 0), (W, H), (0, H)], np.float64); M_ = cv2.getPerspectiveTransform(r.astype(f32), (r+(q-r)*u).astype(f32)); beyaz = float(sg(u, .35, .92)); T_ = T_*(1-beyaz)+np.array((.80, .78, .78), f32)*(.55+.45*T_.mean(2, keepdims=True))*beyaz
        for j in range(1, 4): T_ *= 1-(np.clip(1.6-np.abs(xx-j*W/4)/(7*S), 0, 1)*beyaz*.8)[..., None]
        al = cv2.warpPerspective(np.ones((H, W), f32), M_, (W, H))*(1-float(sg(t, tKAP+.44, tKAP+.62))); F = F*(1-al[..., None])+cv2.warpPerspective(T_, M_, (W, H), flags=cv2.INTER_LINEAR)*al[..., None]
    if tGIR < t < tCIK: F = F*(1-float(sg(t, tCIK-.16, tCIK-.03)))
    if tMAS-.2 < t < tMAS: F = F*(1-float(sg(t, tMAS-.12, tMAS-.01)))
    if tSAV+.10 <= t < tSAV+.4: F = F*(.12+.88*float(sg(t, tSAV+.08, tSAV+.36)))      # karanlıktan beyaz ata tek karede geçilmesin
    if tBu-.32 < t < tBu: F = F*(1-float(sg(t, tBu-.26, tBu-.11)))                  # "Bu video": ekran bir an kararır
    return bitir(F, int(t*30), ken=1.)

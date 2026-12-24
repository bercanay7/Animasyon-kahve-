"""M: atın böğründe dört küçük levha; film geri sarar; dört donma, dördünde de bize bakan (ve göz kırpan) genç adam; kapak aralık; gemilerin sorusu; "Aptal mıydın?".
Küçük levha dolduğunda kareyi tam kaplar (62x34,9 birim, z=31), yani geri sarma levhanın İÇİNDE oynar. Malzeme: gerisar.py."""
from motor import *
from zaman import A, Z, DURMA
import oyun as O, at_goz, portre, glob, json
from at import at, mizrak
from delik import delik_goz
L = lambda: levha('levha'); R = list(Z['TEKRAR'].values()); G = f'{VERI}/gerisar'; HARF = 'EFHK'
EN, BO = 62., 34.875; ZT = 1920/EN; KUTU = [(1966., 2744.), (2035., 2729.), (2104., 2724.), (2173., 2729.)]                    # dört levhanın ortası: böğrün kavisine dizili (2x2 dizilişte aradaki boşluk haç gibi okunuyordu)
T0 = Z['SAHNE']['M']; tSen, tBu = A('M01@Sen'), A('M02'); tDort = A('M02@dört'); tSar = A('M02$')+.12; tM4, tM5 = A('M04'), A('M05'); tM6 = A('M06'); tGem = A('M06@Gemiler'); tM7, tM8, tM9 = A('M07'), A('M08'), A('M09'); tN = Z['SAHNE']['N']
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
    """i. levhada o an ne var. -> (resim BGR, yakınlaşma (cx,cy,s) | None)"""
    r = R[i]
    if t < r['s']:
        if i == 0 and t > tSar and kucukler():         # geri sarma: hızlanıp duran ters akış
            u = kis((t-tSar)/max(.1, r['s']-tSar)); K_ = kucukler(); v0, v1 = K_[-1][0], K_[0][0]; v = v0+(v1-v0)*(u*u*(3-2*u)); q = min(K_, key=lambda a: abs(a[0]-v))[1]; return resim(q), None
        u = (t-r['s']+tGERI)/tGERI                     # tekrar başlamadan önce o parça hızla geri sarılır (kesme olmasın)
        if i and u > 0: n = round((r['e']-r['s'])*30*u*u*(3-2*u)); q = resim(f'{G}/tam/{HARF[i]}_{n:03d}.jpg'); return (q if q is not None else donmus(i, 0, 960)), None
        return donmus(i, 0, 960), None
    if t < r['e']: n = round((r['e']-t)*30); q = resim(f'{G}/tam/{HARF[i]}_{n:03d}.jpg'); return (q if q is not None else donmus(i, 0, 1920)), None
    x, y, w = yuzler()[i]; u = io((t-r['demir']-.02)/max(.3, r['son']-r['demir']+.15)); s = 1+(min(3., .62*1080/max(60., w))-1)*u*(.55 if i == 2 else 1.); d = .55+(t-(r['demir']+(r['son']-r['demir'])*.62))/.95
    tk = A('M04@sesi')+.10; d = .46+(t-tk)/.22*.18 if 0 <= t-tk <= .22 else 0. if t > R[3]['son']+.1 else d      # dördü birden göz kırpar
    return donmus(i, d), (x, y, s)
# ---------- kakma levha: beyaz minenin içinde yaldız kenarlı küçük resim
def kakma(K, k, i, t, a=1.):
    F, E = K; x, y, z = k; cx, cy = KUTU[i]; X0, Y0 = (cx-EN/2-x)*z*S+W/2, (cy-BO/2-y)*z*S+H/2; q = EN*z*S/1920; w, h = EN*z*S, BO*z*S; r = 2.3*z*S; pay = int(r*4)+6
    x0, y0, x1, y1 = max(0, int(X0-pay)), max(0, int(Y0-pay)), min(W, int(X0+w+pay)+1), min(H, int(Y0+h+pay)+1)
    if x1-x0 < 3 or y1-y0 < 3 or a <= 0: return K
    C, yk = icerik(i, t)
    if C is None: C = np.zeros((9, 16, 3), f32)+.1
    m = w/C.shape[1]; M = np.array([[m, 0, X0-x0], [0, m, Y0-y0]], np.float64)
    if yk is not None: cx_, cy_, s = yk; f = C.shape[1]/1920; px, py = cx_*f, cy_*f; hx, hy = C.shape[1]/2, C.shape[0]/2; g = io(kis((s-1)/1.2)); ex, ey = px+(hx-px)*g*.82, py+(hy*.86-py)*g*.82; M = M @ np.array([[s, 0, ex-s*px], [0, s, ey-s*py], [0, 0, 1]])        # yüz kareye doğru gelir ve büyür
    im = cv2.warpAffine(C, M[:2], (x1-x0, y1-y0), flags=cv2.INTER_AREA if m < .5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); X_, Y_ = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]
    dx, dy = np.maximum(X0-X_, X_-X0-w), np.maximum(Y0-Y_, Y_-Y0-h); d = np.maximum(dx, dy); f = F[y0:y1, x0:x1]; e = E[y0:y1, x0:x1]
    g = np.exp(-np.clip(d-r*.6, 0, None)/(r*1.1))*(d > 0)*.55*a; f *= (1-g)[..., None]                                                           # mine içine gömülme gölgesi
    ic = np.clip(.5-d, 0, 1)*a; f *= (1-ic)[..., None]; f += im*ic[..., None]; e *= (1-ic)[..., None]; e += ic[..., None]*np.array((0, .5, .5), f32)
    ke = np.clip(d+.5, 0, 1)*np.clip(r-d+.5, 0, 1)*a; v = np.clip(d/max(r, 1e-3), 0, 1); egim_ = np.cos(v*math.pi)*.42; yon = np.where(dx > dy, 1, 0); sx, sy = np.where(X_ < X0+w/2, -1, 1)*yon, np.where(Y_ < Y0+h/2, -1, 1)*(1-yon)
    ar = np.array(ALTIN, f32)*(.62+.42*np.clip(1-np.abs(v-.42)*2.2, 0, 1))[..., None]*(1-.55*np.clip((np.abs(v-.5)-.40)/.10, 0, 1))[..., None]; f *= (1-ke)[..., None]; f += ar*ke[..., None]; e *= (1-ke)[..., None]; e += ke[..., None]*np.dstack([np.ones_like(d), .5-sx*egim_, .5-sy*egim_]).astype(f32); return K
def centik(K, k, i, a=1.):                             # levhanın altında çentik sayısı: | || ||| ||||
    F, E = K; x, y, z = k; cx, cy = KUTU[i][0], KUTU[i][1]+BO/2+6.6
    for j in range(i+1): u = cx+(j-i/2)*3.1; P = [((u-.5-x)*z*S+W/2, (cy-2.6-y)*z*S+H/2), ((u+.1-x)*z*S+W/2, (cy-y)*z*S+H/2), ((u+.5-x)*z*S+W/2, (cy+2.6-y)*z*S+H/2)]; cizgi(F, P, max(.8, 1.0*z*S), (.10, .085, .10), a, uc=(.6, .25))
    return K
# ---------- "o demir sesini dört kez duydu": karından dört oyma halka gelir, beyaz yüzde siyah, karanlıkta altın
tHAL = [A('M01@demir')+.02+i*.34 for i in range(4)]
def halkalar(K, k, t):
    F, E = K; x, y, z = k; q = z*S; dx, dy = (xx-W/2)/q+x-1990, (yy-H/2)/q+y-3050; R0 = None
    for i, t0 in enumerate(tHAL):
        u = t-t0
        if not 0 < u < 1.35: continue
        if R0 is None: R0 = np.sqrt(dx*dx+dy*dy); th = np.arctan2(dy, dx); ak = sg(cv2.GaussianBlur(F.max(2), (0, 0), 9*S), .26, .42)
        c = 210+1080*u-150*u*u; g = float(sg(u, 0, .06)*(1-sg(u, .75, 1.35))); n = .5*np.sin(th*5+i*2.1)+.32*np.sin(th*13+i*4.7+1.)+.18*np.sin(th*31+i*1.3); m = np.zeros((H, W), f32)      # el oyması: kalınlığı değişen, kesilmeyen çizgi
        for j, (ay, kal) in enumerate(((0, 5.6), (-14, 3.2), (-24, 1.8))): m = np.maximum(m, np.clip((kal*(1+.42*n)/2-np.abs(R0-c-ay-2.2*n))*q+.5, 0, 1)*(1-.14*j))
        m = (m*g).astype(f32); F *= (1-m*ak*.93)[..., None]; F += (m*(1-ak)*.72)[..., None]*np.array(ALTIN, f32)
    return K
# ---------- kamera
def hepsi(z=6.2): return (2069., 2742., z)
def kam_(t):
    r = R; tam = lambda i, s=1.: (KUTU[i][0], KUTU[i][1], ZT*s); y = [(T0-.1, (1700, 2368, 3.4)), (tSen+.1, (1698, 2366, 3.9), io), (tBu-.35, (1698, 2366, 4.05), io), (tBu+.25, (2066, 2760, 5.2), git), (tDort, (2068, 2752, 5.7), io), (tSar, hepsi(6.3), io), (tSar+.52, tam(0), git)]
    y += [(r[0]['son']+.02, tam(0), io)]
    for i in (1, 2, 3): y += [(min(r[i]['s']+.02, r[i-1]['son']+.42), tam(i), git), (r[i]['son']+.02, tam(i), io)]
    y += [(tM4+.55, hepsi(6.5), cik), (tM5-.1, hepsi(5.8), io), (A('M05@kapatmadın')-.25, (2020, 2770, 5.4), io), (A('M05@kapatmadın')+.35, (2004, 3030, 4.6), git), (tM6-.42, (2002, 3042, 4.8), io), (tMAS, (1932, 3066, 70.), gir)]
    y += [(tSON-.01, (1800, 2560, 2.0)), (tATA+.08, (2000, 2480, 3.0)), (tATA+.26, (1716, 2380, 3.35), cik), (tGIR+.04, (1712, 2376, 3.6), io), (tCIK-.02, (1692.3, 2361.7, 105.), lambda u: git(u, 2.6)), (tSAV+.10, (2004, 2700, 4.2)), (tSAV+.50, (2004, 3040, 4.6), cik), (tN+1., (2002, 3044, 4.8), io)]
    x, y_, z = yol(t, y); g = 0. if any(q['s']-.05 < t < q['son']+.03 for q in R) else 1.; a, b = el(t, 1.4*g, 11); q = O.sars(t, [(u+.42, 7.) for u in tHAL]) if t < tBu else (0., 0.); return x+(a+q[0])/z, y_+(b+q[1])/z, z
def kapak_ac(t):                                       # kapak: üç parmak aralık; "kapatmadın"da bir parmak daha; sonunda açılmaya hazır
    a = A('M05@kapatmadın'); return .13+.15*O.vur(t, a, .5, .25, .12)+.05*float(sg(t, tM9, tN))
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
    x, y, z = yol(t, [(tSON, (571, 860, 9.4)), (tY2-.14, (572, 859, 9.9), io), (tY2+.18, (546, 757, 9.4), git), (tY3-.14, (547, 756, 9.8), io), (tY3+.20, (864, 1024, 8.4), git), (tHEP-.02, (866, 1022, 9.2), io), (tHEP+.40, (606, 905, 2.15), cik), (tATA-.02, (604, 902, 2.28), io), (tATA+.16, (420, 700, 5.), gir)]); a, b = el(t, 2., 5); return x+a/z, y+b/z, z
def yuz_kare(t):
    """"Aptal mıydın?": açılışın üç yüzü yine bize bakar; "Değildin": kral gözünü yumar; "Onlar da değildi": herkes bize bakar, sonra gözler iner"""
    import s_A_halk as HK
    k = kam_yuz(t); K = levha('164v_z').ciz(k); inis = O.vur(t, tIN, .4, 0, .03); eg = lambda j: float(sg(t, tIN+.03*(j % 6), tIN+.30+.03*(j % 6)))
    HK.halk(K, k, t, 26., lambda j, ad: (.0, .85*eg(j)), ac=.12, at_bak=(0., .25), kirp=.45*float(sg(t, tIN, tIN+.35)), serit=0., tek={'c_priamos': dict(bakis=(0., .7*inis), kirp=max(O.zarf(t, A('M08@Değildin')+.02, .22, .34, .24), .45*inis), bas_rot=.05*O.zarf(t, A('M08@Değildin')-.02, .25, .3, .3))})
    F, E = K; isikla(K, t, kf(t, [(tSON, .4), (tATA, -.3)]), -.45, guc=.95, altin=1., cam=.6); F = parla(F, .84, 16, .35); F = odak(F, 0, 0, .55, 5., float(sg(k[2], 4, 8))) if k[2] > 4 else F; F = yolbul(F, kam_yuz, t, 30, .5); return F*float(sg(t, tSON, tSON+.16))
def kare(t, don=None):
    if tMAS <= t < tSON: return bitir(masal_kare(t), int(t*30))
    if tSON <= t < tATA+.10: return bitir(yuz_kare(t), int(t*30))
    if tCIK-.02 <= t < tSAV+.10: F = sinon_kare(t); F = hareket(F, 0, -float(sg(t, tSAV-.02, tSAV+.12))*220, 1.); return bitir(F, int(t*30))
    k = kam_(t); x, y, z = k; dolu = any(q['s']+.02 < t < q['son']-.02 for q in R)
    K = L().ciz(k); F, E = K
    if not dolu:
        b = O.gec(t, [(T0, at_goz.SAG), (tHAL[0]+.10, (.75, 1.)), (tSen-.04, at_goz.BIZ)], .16, 0, .05); kp = max(O.zarf(t, tM8+.05, .12, .10, .2)*0. if t > tM7 else 0., O.zarf(t, tSen-.22, .07, .02, .10)*.85)
        at(K, k, bakis=b, kirp=kp, ac=kapak_ac(t), gozler=0., t=t); mizrak(K, k)
        if tHAL[0] < t < tBu:
            for t0 in tHAL: O.halka(K, k, 1990, 3050, t, t0, hiz=1000, en=60, bukme=11, altin=1.2, ak=.0, omur=1.2, sik=1)
            halkalar(K, k, t)
        if t > A('M05'): a = A('M05@kapatmadın'); delik_goz(K, k, [(1926, 3092, 35, .13, 40), (1944, 3036, 25, .10, 29)], bakis=(-.06, .08), kirp=[O.kirpma(t, i, 2.6) for i in range(2)], a=[float(sg(t, a+.10+i*.3, a+.34+i*.3)*(1-sg(t, tN-.42+i*.12, tN-.28+i*.12))) for i in range(2)], ac=kapak_ac(t))
    if x > 1850:
        for i in range(4): kakma(K, k, i, t); centik(K, k, i)
    lx = .5*math.sin(t*.7); isikla(K, t, lx, -.5, guc=.0 if dolu else .95, altin=.55, cam=0. if dolu else .55)
    if not dolu:                                       # dört levha sırayla ışır
        for i in range(4):
            g = math.exp(-3.2*(t-tDort-i*.17)) if t >= tDort+i*.17 else 0.; g += math.exp(-4*(t-A('M05')-i*.16)) if t >= A('M05')+i*.16 else 0.
            if g > .02: ex, ey = ek_(k, *KUTU[i]); isik_noktasi(F, ex/S, ey/S, 22*z, .34*g, (.65, .86, 1.))
    F = parla(F, .86, 14, .30) if not dolu else F; F = yolbul(F, kam_, t, 30, .5) if not dolu else F
    F = F*(1-float(sg(t, tCIK-.16, tCIK-.03))) if tGIR < t < tCIK else F*(1-float(sg(t, tMAS-.12, tMAS-.01))) if tMAS-.2 < t < tMAS else F; return bitir(F, int(t*30), ken=1. if not dolu else .55)

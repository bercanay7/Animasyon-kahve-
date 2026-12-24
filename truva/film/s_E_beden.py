"""E sahnesinin bedenleri: türetilmiş parçalar (yürüyen bacaklar, omuz ışığı) ve genç adamın tek bedeni.
  bacakli(ad)        l_kisi_* gövdesini bacaksız üst parça + iki bacak olarak verir (bacaklar kalçadan döner)
  isikli(ad, yon)    gövdenin yalnız ışığa bakan kenarı (omuz, yaka): karanlıkta sıcak ince çizgi. yon: ışığın yanı, parçanın kendi yönünde
  adim(faz, L, gen)  koşu adımı: -> (iki bacağın açısı, iki ayağın kalkışı, gövdenin inişi). Basan ayak yerde kalır
Düşüş pozları ve üst gövde: s_E_boya.py."""
from motor import *
import portre, s_E_boya as B
B.ust_taze()
class Turev:
    """dosyasız parça (motor.Parca gibi davranır)"""
    def __init__(s, ad, im, k, x0, y0, mil):
        s.ad, s.k, s.x0, s.y0, s.mil, s.j = ad, k, x0, y0, list(mil), {}; s.h, s.w = im.shape[:2]; s.en, s.boy = s.w/k, s.h/k; a = im[..., 3:4].astype(f32)/255; s.d = []; R = np.dstack([im[..., :3].astype(f32)*a, a*255]); E = ekle_hesapla(im[..., :3]).astype(f32); E = np.dstack([E*a, a*255])[..., :3]
        while True:
            s.d.append((k, (R+.5).astype(np.uint8), (E+.5).astype(np.uint8)))
            if min(R.shape[:2]) < 60: break
            R = cv2.resize(R, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); E = cv2.resize(E, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k*.5
def ham_(ad, kmax=2.6):
    """parçanın renk+alfa resmi, en çok kmax px/birim"""
    j = json.load(open(f'{KLASOR}/{ad}.json')); im = cv2.imread(f'{KLASOR}/{ad}.png', -1); k = j['olcek']
    while k > kmax: a = im[..., 3:].astype(f32)/255; p = cv2.resize(np.dstack([im[..., :3]*a, im[..., 3].astype(f32)]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); im = np.clip(np.dstack([p[..., :3]/np.maximum(p[..., 3:]/255, 1e-3), p[..., 3]])+.5, 0, 255).astype(np.uint8); k /= 2
    return im, j, k
BACAK = {      # gövde: ((bacak çokgeni, kalça noktası), ..). İlki uzak bacak
 'l_kisi_18': (([(2746,3722),(2846,3716),(2846,3760),(2826,3800),(2826,3880),(2884,3905),(2884,3985),(2822,3985),(2774,3898),(2786,3885),(2776,3820),(2762,3790),(2750,3760)], (2800,3500)), ([(2544,3790),(2602,3776),(2604,3850),(2598,3900),(2592,3912),(2584,3958),(2560,3992),(2494,3992),(2494,3915),(2535,3895),(2550,3860)], (2585,3500))),
 'l_kisi_09': (([(848,3642),(858,3624),(958,3612),(958,3660),(948,3720),(936,3740),(914,3800),(890,3824),(868,3808),(872,3740),(866,3690)], (900,3330)), ([(758,3624),(838,3626),(846,3642),(836,3700),(824,3740),(812,3800),(800,3834),(754,3834),(756,3700)], (806,3330))),
 'l_kisi_12': (([(880,3652),(905,3700),(910,3730),(898,3800),(884,3880),(938,3915),(944,3967),(905,3967),(804,3922),(804,3885),(832,3870),(836,3800),(846,3720),(868,3680)], (925,3400)), ([(850,3558),(985,3558),(992,3600),(988,3700),(994,3800),(1002,3850),(1030,3895),(1100,3900),(1102,3952),(1040,3952),(954,3927),(958,3888),(966,3870),(930,3780),(905,3700),(880,3640)], (925,3400))),
 'l_kisi_07': (([(2450,2252),(2512,2250),(2516,2290),(2508,2340),(2520,2385),(2545,2405),(2530,2442),(2503,2438),(2484,2392),(2474,2350),(2450,2280)], (2500,2030)), ([(2506,2222),(2614,2228),(2614,2290),(2608,2350),(2604,2372),(2600,2430),(2582,2467),(2540,2502),(2490,2507),(2490,2480),(2530,2450),(2544,2400),(2575,2352),(2540,2290),(2515,2255)], (2548,2030))),
 'l_kisi_21': (([(3248,3732),(3330,3727),(3340,3790),(3332,3850),(3334,3900),(3347,3940),(3388,3965),(3388,4004),(3330,4004),(3298,3960),(3282,3910),(3290,3880),(3266,3810)], (3272,3470)), ([(3092,3737),(3186,3737),(3184,3800),(3174,3880),(3168,3930),(3152,3992),(3110,4000),(3018,4012),(3016,3988),(3058,3958),(3090,3938),(3104,3900),(3100,3820)], (3160,3470))),
 'l_kisi_03': (([(1996,2347),(2040,2304),(2064,2310),(2074,2380),(2100,2450),(2104,2500),(2126,2530),(2126,2572),(2058,2572),(2052,2500),(2008,2430),(1996,2390)], (2022,2120)), ([(1933,2352),(1970,2354),(1964,2400),(1962,2480),(2006,2510),(2004,2547),(1943,2547),(1940,2490),(1906,2420),(1902,2390)], (1965,2120))),
 'l_kisi_20': (([(3060,3736),(3142,3732),(3144,3800),(3130,3860),(3112,3950),(3110,3966),(2992,3978),(2990,3946),(3040,3943),(3060,3900),(3064,3800)], (3095,3480)), ([(2940,3736),(3024,3736),(3024,3820),(3008,3880),(2992,3950),(2992,3976),(2864,3986),(2864,3950),(2928,3948),(2946,3900),(2950,3800)], (2990,3480))),
 'l_kisi_05': (([(2336,2290),(2422,2272),(2424,2340),(2414,2420),(2414,2470),(2392,2532),(2368,2532),(2348,2470),(2348,2420),(2344,2400),(2340,2340)], (2372,2060)), ([(2204,2282),(2300,2282),(2300,2360),(2306,2400),(2306,2500),(2312,2540),(2308,2562),(2270,2574),(2242,2552),(2260,2520),(2256,2440),(2234,2400),(2206,2350)], (2268,2060))),
 'l_kisi_23': (([(3566,3692),(3650,3682),(3648,3780),(3632,3900),(3616,3960),(3614,3992),(3574,3994),(3571,3900),(3567,3800)], (3600,3430)), ([(3454,3682),(3563,3692),(3566,3800),(3570,3900),(3570,3982),(3480,4002),(3460,4002),(3458,3970),(3518,3950),(3528,3920),(3494,3830),(3458,3770)], (3535,3430))),
 'l_kisi_17': (([(2530,3690),(2590,3747),(2590,3800),(2582,3850),(2562,3907),(2510,3907),(2482,3892),(2486,3862),(2498,3820),(2532,3800),(2534,3750)], (2560,3480)), ([(2430,3692),(2502,3724),(2502,3790),(2492,3850),(2482,3912),(2440,3922),(2388,3917),(2388,3870),(2378,3855),(2398,3833),(2438,3800),(2436,3740)], (2490,3480))),
 'l_kisi_13': (([(1230,3867),(1300,3870),(1300,3977),(1260,3990),(1230,3980)], (1262,3560)), ([(1168,3858),(1210,3864),(1208,3972),(1150,3994),(1104,3994),(1104,3963),(1148,3943),(1176,3923)], (1205,3560)))}
@functools.lru_cache(None)
def bacakli(ad):
    im, j, k = ham_(ad); x0, y0 = j['x0'], j['y0']; h, w = im.shape[:2]; ust = im.copy(); L = []
    for P, kal in BACAK[ad]:
        P = np.array(P, np.float64); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round((P-(x0, y0))*k*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(f32)/255; ust[..., 3] = (ust[..., 3]*(1-m)).astype(np.uint8); b = im.copy(); b[..., 3] = (b[..., 3]*m).astype(np.uint8); yt = int((P[:2, 1].max()+5-y0)*k); uz = int(min(74*k, h-yt-1, yt)); s = b[yt:yt+uz][::-1].copy(); g = b[yt-uz:yt]; al = np.maximum(g[..., 3], s[..., 3]); q = (s[..., 3:] >= g[..., 3:]); b[yt-uz:yt] = np.where(q, s, g); b[yt-uz:yt, :, 3] = al      # kumaşın altında kalan üst baldır: aynalanıp uzatılır
        ys, xs = np.where(b[..., 3] > 0); a, c, d, e = max(0, ys.min()-2), ys.max()+3, max(0, xs.min()-2), xs.max()+3; L.append((Turev(f'{ad}~b', b[a:c, d:e], k, x0+d/k, y0+a/k, kal), float(P[:, 1].max()-kal[1])))
    return Turev(f'{ad}~u', ust, k, x0, y0, j['mil']), L
@functools.lru_cache(None)
def isikli(ad, yon, kal=3.6):
    """omuz ve yaka: ışığa bakan kenar. Aşağı indikçe söner."""
    if '~' in ad: return None
    im, j, k = ham_(ad, 2.1); h, w = im.shape[:2]; a = im[..., 3].astype(f32)/255; dx, dy = yon*kal*k, -kal*.8*k; f = lambda s_: cv2.warpAffine(a, np.float32([[1, 0, -dx*s_], [0, 1, -dy*s_]]), (w, h)); r = np.clip(a-f(1.), 0, 1)+.55*np.clip(a-f(.35), 0, 1); v = np.linspace(0, 1, h)[:, None]; g = np.interp(v, (0, .16, .42, .75, 1), (1, 1, .42, .12, .0)); n = portre.tane(h, w, 3., 7); r = np.clip(cv2.GaussianBlur(r, (0, 0), .55*k)*(1.05+.22*n), 0, 1)*g; o = np.zeros((h, w, 4), np.uint8); o[..., :3] = np.clip(np.array((66, 138, 214), f32)*(1+.12*n[..., None]), 0, 255); o[..., 3] = (r*255).astype(np.uint8); return Turev(f'{ad}~i', o, k, j['x0'], j['y0'], j['mil'])
def adim(faz, gen=.30):
    """faz: kat edilen yol / adım çifti. gen: açı genliği (yön işaretli: + sağa koşar)"""
    A_, K_ = [], []
    for o in (0., .5):
        p = (faz+o) % 1.
        if p < .55: q = p/.55; A_.append(-gen*(1-2*q)); K_.append(0.)
        else: q = (p-.55)/.45; e = q*q*(3-2*q); A_.append(-gen*(-1+2*e)); K_.append(math.sin(math.pi*q)*abs(gen)*150)
    b = max((math.cos(a) for a, y in zip(A_, K_) if y == 0.), default=1.); return A_, K_, 1-b
# ---------- genç adam: tek beden. local(levha) -> dünya
def durus(i):                                              # i 0..5 poz -> üst gövdenin yeri
    return B.POZ[int(i)]
def donustur(i, X, Y, rot):
    """üst gövdenin levha noktasını dünyaya taşıyan işlev; bacakların mili (X,Y)"""
    tx, ty, rt = durus(i); c1, s1 = math.cos(rt), math.sin(rt); c, s = math.cos(rot), math.sin(rot)
    def f(x, y): u, v = x-1262, y-2322; a, b = u*c1-v*s1+tx, u*s1+v*c1+ty+2322-2690; return X+a*c-b*s, Y+a*s+b*c
    return f, rot+rt

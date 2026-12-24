"""F2 (F11 "Kral ellerini çözdürdü"): bağlı eller yakından. Kralın eli "çözün" der, bekçi ucu çeker, düğüm açılır, ip düşer."""
from motor import *
from zaman import A
import sys, oyun as O, s_F2_ip as IP, s_F2_sarilma as SA
tKR, tEL, tCZ, eCZ = A('F11@Kral'), A('F11@ellerini'), A('F11@çözdürdü'), A('F11$')
IPLER = dict(sol=[[(1220, 2283.6), (1230, 2287.4), (1240, 2289), (1251, 2288.4), (1262, 2285), (1272, 2280)], [(1222, 2276.6), (1232, 2280.6), (1242, 2282.2), (1252, 2281.4), (1262, 2278), (1270, 2273)]], sag=[[(1256, 2264.6), (1267, 2269), (1278, 2271), (1289, 2270.4), (1299, 2267.4), (1312, 2262)], [(1258, 2257.4), (1268, 2262), (1279, 2264), (1289, 2263.4), (1299, 2260), (1309, 2255)]], bog=[[(1259.6, 2252), (1260.6, 2262), (1262.4, 2274), (1265.4, 2286), (1270, 2296)], [(1266.4, 2251), (1267.4, 2261), (1269, 2272), (1272, 2283), (1276, 2292)]], dugum=[[(1257, 2267), (1261, 2261.4), (1268.4, 2261), (1273.4, 2265.4), (1271.4, 2272), (1264, 2273.4), (1258.6, 2270.4)]], uc=[[(1267, 2270), (1272, 2279), (1272.4, 2291), (1277.4, 2300), (1275, 2312), (1280, 2324), (1277, 2336)], [(1260, 2265), (1252, 2257.6), (1243.4, 2257.6), (1237, 2263.4), (1235.4, 2272)]])
def bag_maske(kam):                                   # bileklerin arkasına dolanan turlar kesilir
    p = parca('l_ip_bag'); X, Y_, z = kam; q = z*S; d = p.d[0]
    for c in p.d:
        if c[0] >= q*.98: d = c
    m = q/d[0]; return cv2.warpAffine(d[1][..., 3], np.array([[m, 0, (p.x0-X)*q+W/2], [0, m, (p.y0-Y_)*q+H/2]], np.float64), (W, H), flags=cv2.INTER_LINEAR).astype(f32)*f32(1/255)
def kam_e(t):
    x, y, z = yol(t, [(tKR-.2, (1282, 2262, 5.20)), (tCZ, (1284, 2262, 5.46), serbest(lambda u: u)), (eCZ+.4, (1282, 2260, 5.62), serbest(lambda u: u))]); a, b = el(t, 2.0, 21); s = O.sars(t, [(tCZ+.02, 8.)]); return x+(a+s[0])/z, y+(b+s[1])/z, z
def eller(K, kam, t):
    ay = float(sg(t, tCZ+.12, tCZ+.75)); p = parca('l_sinon_eller_bos'); sL, sR = -7*ay, 9*ay; ov = 3*math.sin(t*5)*ay                        # çözülen eller hafifçe ayrılır, bilek ovulur
    ek = [((1235, 2300), (sL, 2*ay+ov*.4)), ((1290, 2290), (sR, 1*ay-ov*.4)), ((1262, 2180), (0, 0)), ((1130, 2250), (0, 0)), ((1395, 2230), (0, 0)), ((1180, 2370), (0, 0)), ((1340, 2370), (0, 0)), ((1262, 2366), (0, 0))]; koy(K, p, kam=kam, kukla=([q[0] for q in ek], [(q[0][0]+q[1][0], q[0][1]+q[1][1]) for q in ek]))
    c = kis((t-tCZ+.26)/.30); d = kis((t-tCZ-.03)/.62); dd = 34*d+330*d*d; gel = float(sg(t, tKR-.05, tKR+.30)); bk = (1352+40*(1-gel)+38*cik(kis((t-tCZ+.24)/.34)), 2300+10*cik(c))            # c: çekiliş, d: dökülüş, bk: bekçinin yumruğu
    mk = bag_maske(kam) if d <= 0 else None; w = lambda q, j, f=1.: [(1266+(x-1266)*(1+.30*d)+9*d*math.sin(j*2+i*.9), y+dd*(1+.10*j)*f+16*d*math.sin(i*1.1+j*1.7)) for i, (x, y) in enumerate(q)]
    if t < tCZ+.62:
        for j, q in enumerate(IPLER['sol']+IPLER['sag']): IP.ip(K, kam, w(q, j), 5.6, golge=.35, maske=mk, kay=-12*c)
    dg = (1267, 2270); u1 = [(dg[0], dg[1]+dd*.9), (1288, 2284+dd*.7+9*(1-c)), (1320, 2298+dd*.35+9*(1-c)), (bk[0]-2, bk[1]+1), (bk[0]+16, bk[1]+7)]; tt = 1.6*math.sin(t*60)*O.zarf(t, tCZ-.28, .06, .16, .1); u1 = [(x, y+tt*(0 < i < 3)) for i, (x, y) in enumerate(u1)]      # bekçinin tuttuğu uç: gevşek, çekince gerilir
    if t < tCZ+.62: [IP.ip(K, kam, w(q, j+4), 5.4, golge=.35, s0=.0, s1=1-.45*c, kay=-10*c) for j, q in enumerate(IPLER['bog'])]
    IP.ip(K, kam, u1, 4.9, golge=.4, kay=-34*c-30*d)
    if c < 1: IP.ip(K, kam, IPLER['uc'][1], 3.9, s1=1-.96*c, kay=20*c)
    if t < tCZ+.62: q = IPLER['dugum'][0]; cx, cy = 1265.4, 2267; k_ = 1-.30*c+1.3*d; IP.ip(K, kam, w([(cx+(x-cx)*k_, cy+(y-cy)*k_) for x, y in q], 6), 5.2, golge=.35, s1=1-.18*c-.3*d, kay=14*c)
    koy(K, 'sF2_elb', bk[0], bk[1], kam, sc=.80, rot=-.10-.06*c, golge=.45, gx=7, gy=11, gb=11)
    g = O.zarf(t, tKR-.10, .30, .42, .34); em = O.zarf(t, tKR+.22, .10, .02, .20)                 # kralın eli: girer, parmaklarıyla "çözün" der, çekilir
    if g > 0: SA.el_koy(K, 'sF2_elk', kam, 1226-120*(1-g), 2238+76*(1-g)+13*em, .56, -.02+.16*em-.2*(1-g))
    return K
def eller_plan(t):
    k = kam_e(t); K = levha('levha_zg').ciz(k); K[0][:] *= .55; koy(K, 'l_sinon', 1262, 2690, k, golge=.35); eller(K, k, t); return parla(isikla(K, t, .1, -.5, guc=.80, altin=.95, cam=.45)[0], .84, 16, .34)
if __name__ == '__main__':
    from s_F2_bak import yaz, O_
    a = sys.argv[1:]; yaz([(v, bitir(eller_plan(float(v)), int(float(v)*30))) for v in a[3:]], O_+a[0], int(a[1]), int(a[2])); print(tKR, tEL, tCZ, eCZ)

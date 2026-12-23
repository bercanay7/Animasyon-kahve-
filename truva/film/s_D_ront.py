"""D03'ün mürekkep resmi: atın içindeki dokuz adam (A sahnesinde gördüklerimizin aynısı) yalnız SİYAH çizgi ve taramayla yeniden çizilir.
ic2'nin parçaları mürekkebi (cM), tarama desenini (cT) ve kabartmayı (cNX, cNY) ayrı düzlemlerde taşıyor; altın ve renk atılınca geriye bakır oyma gibi bir çizim kalıyor.
  python s_D_ront.py deneme CIKTI.jpg       yalnız bakmak için
  python s_D_ront.py uret                   ../parca/sD_ront_{acik,kapali,yer}.png + json   (acik/kapali: siyah payı; yer: B varış sırası, G örtü, R adam)
Parçalar IC2 klasöründen okunur: 23 Aralık 22:13 kopyası (tarama düzlemi ÇİZGİ olan sürüm). Yeni sürümde tarama noktalıysa oyma görünüşü bozulur."""
import os, sys
if __name__ == '__main__': os.environ.setdefault('BOY', '1440')
IC2 = '/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_D/ic2_eski'
if os.path.isdir(IC2): sys.path.insert(0, IC2)
import numpy as np, cv2, math, json
import motor as M
from motor import f32, W, H, S, kis
import ic2
from ic2 import cB, cG, cR, cZ, cNX, cNY, cT, cM, cQ, cP, cO, cD, cL, cE, cW, NK
CIK = '/tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/parca'; OL, CX, CY, ZI = .555, 1868., 2893., .865      # dünya birimi / ic2 birimi, ic2 ortasının dünyadaki yeri, çizim ölçeği
UC = (2243., 2752.)      # mızrağın ucu: çizgiler buradan akar (dünya)
GOVDE = np.array([(1486, 2612), (1436, 2690), (1394, 2784), (1370, 2890), (1370, 2990), (1392, 3080), (1436, 3156), (1494, 3216), (1570, 3240), (1680, 3246), (1790, 3240), (1880, 3232), (1990, 3212), (2090, 3180), (2168, 3150), (2226, 3096), (2256, 3026), (2284, 2956), (2334, 2890), (2362, 2810), (2358, 2732), (2330, 2660), (2282, 2602), (2204, 2562), (2110, 2552), (2010, 2562), (1920, 2598), (1868, 2610), (1800, 2596), (1700, 2588), (1590, 2590)], np.float64)      # atın gövdesi (boyun ve bacaksız)
KAY = dict(usta=(48, 0), bitias=(30, 6), asker=(14, 0), reis=(-104, -44), yarali=(-46, -6), kaptan=(4, -8), suclu=(-34, 14))      # sokulsunlar (ic2 birimi)
KUR = (.105, .085, .098)
def d2p(P): return ((np.asarray(P, np.float64)-(CX, CY))/OL*ZI*S)+(W/2, H/2)      # dünya -> doku pikseli
def katman(kam, bakis, kirp=0., kay=KAY):
    """karın (kaburgalar) + adamlar -> K (NK,H,W); K[cE]: karnın görünen payı"""
    A, _ = ic2._zemin(kam, 0., 'gece'); K = A.copy(); K[cE] = 1; K[cW] = 0; D = {}
    for a in ic2.ADAM: ad, x, y, sc, rot = a[:5]; dx, dy = kay.get(ad, (0, 0)); D[ad] = (x+dx, y+dy, sc, rot, bakis(ad, x, y), dx, dy)
    for ad, kim, tur in ic2.KAT:
        a = ic2.ADAM[ic2.SIRA[kim]]; x, y, sc, rot, b, dx, dy = D[kim]; zp, lz = ic2.PAY.get(ad, ic2.PAY[kim])
        if tur == 'b':
            r = ic2._koy(K, ad, kam, 0., x+b[0]*5, y, sc, rot+b[0]*.03, zp, lz, .55, (b[0]*9*sc, b[1]*6*sc))
            if r is None: continue
            m0, g, zs = r; j = ic2._json(ad); en_ = max(v[2] for v in j['goz'])*.9
            for ex, ey, en, er in j['goz']: p = m0[:, :2] @ (ex, ey)+m0[:, 2]; ic2._goz(K, p[0], p[1], en*a[9]*1.06*g, er+rot, b[0], b[1], kirp, a[8]*1.12, a[7], 1 if ex < j['mil'][0] else -1, zp, en < en_)
        elif tur == 'k': X, Y = ic2._json('kilic')['yer']; ic2._koy(K, 'kilic', kam, 0., X+24+dx, Y-56+dy, 1., .03, 1.1, .55, .62)
        else:
            if ad == 'e_suclu': ad = 'e_suclu_tut'
            X, Y = ic2._json(ad)['yer']; ic2._koy(K, ad, kam, 0., X+dx, Y+dy, 1., .130 if ad in ('k_suclu', 'e_suclu_tut') else 0., zp, lz, .5)
    return K
def murekkep(K, ic, isik=(-.50, -.70)):
    """K, ic (gövdenin içi 0..1, kenarda sönen) -> (siyah 0..1, adam örtüsü 0..1): dış çizgi + ışığa göre kalınlaşan tarama + göz"""
    ad = 1-np.clip(K[cE], 0, 1); ink = np.clip(1-K[cM], 0, 1); L = K[cB]*.114+K[cG]*.587+K[cR]*.299; te = np.clip((1-2*K[cQ]-.55)/.35, 0, 1)*ad; nx, ny = K[cNX], K[cNY]; nz = np.sqrt(np.maximum(1-nx*nx-ny*ny, 0)); T = K[cT]
    lam = np.clip(nx*isik[0]+ny*isik[1]+nz*.62, 0, 1); golge = np.clip(1-K[cO], 0, 1); d = np.clip(.80-lam*1.02, 0, 1)*.85+golge*.80; d = np.clip(d*(.52+.48*(1-te))+np.clip((.62-L)*.5, 0, .26)*(1-te)-.10, 0, .74)      # kumaş biraz koyu, ten açık
    dz = np.clip(.93-lam*.46, 0, 1)*ic**.8; d = d*ad*np.clip(ic*2.2, 0, 1)+dz*(1-ad); wz = .22+.05*(1-ad); tar = np.clip((d*1.16-T)/wz+.5, 0, 1)*np.clip(d*7, 0, 1)
    goz = te*np.clip((.62-L)/.40, 0, 1); s = np.maximum(tar*(.94*ad+(1-ad)), np.maximum(ink, goz)*np.clip(ic*3.0-.15, 0, 1)); return s, ad
def ic_maske():
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(d2p(M.egri(np.vstack([GOVDE, GOVDE[:1]]), 400))*16).astype(np.int32)], 255, cv2.LINE_AA, 4); u = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5)/(ZI*S/OL); r = cv2.GaussianBlur(np.random.default_rng(4).normal(size=(H//8, W//8)).astype(f32), (0, 0), 5); r = cv2.resize(r/r.std(), (W, H)); return u, M.sg(u+r*5, 6, 82).astype(f32), M.sg(u, 1.5, 15).astype(f32)
def goster(s, ort, o): F = np.ones((H, W, 3), f32)*np.array((.905, .89, .895), f32); F = F*(1-s[..., None])+s[..., None]*np.array(KUR, f32); F = F*ort[..., None]+(1-ort[..., None])*np.array((.60, .58, .60), f32); cv2.imwrite(o, np.clip(F*255, 0, 255).astype(np.uint8), [1, 92])
SAG_ = lambda ad, x, y: (.97, .02 if y > 420 else .22)
def varis(s, ad, u, k=3):
    """mürekkebin varış sırası 0..1: mızrağın ucundan başlar, çizgilerin İÇİNDE hızlı, boşlukta yavaş yürür; önce adamlar, sonra karnın karanlığı"""
    from skimage.graph import MCP_Geometric
    h, w = H//k, W//k; q = cv2.resize(s, (w, h), interpolation=cv2.INTER_AREA); a = cv2.resize(ad, (w, h), interpolation=cv2.INTER_AREA); ice = cv2.resize(u, (w, h)) > 0; r = cv2.GaussianBlur(np.random.default_rng(2).normal(size=(h, w)).astype(f32), (0, 0), 9); r = r/r.std()
    mal = np.where(a > .5, 1/(.16+.84*np.clip(q*1.6, 0, 1)), 3.6/(.30+.70*np.clip(q*1.3, 0, 1)))*(1+.16*np.clip(r, -2, 2))+(~ice)*40; p = d2p([UC])[0]/k; T, _ = MCP_Geometric(mal.astype(np.float64)).find_costs([(int(p[1]), int(p[0]))]); T = T.astype(f32); g = np.where(a > .5, 0., .30); v = T[ice]; sir = np.sort(v); R = np.searchsorted(sir, T)/max(1, len(sir)); R = np.clip(R*.72+g, 0, 1); return cv2.resize(cv2.GaussianBlur(R.astype(f32), (0, 0), .8), (W, H), interpolation=cv2.INTER_LINEAR)
if __name__ == '__main__':
    u, ic, ort = ic_maske(); kam = (960., 540., ZI); K = katman(kam, SAG_, 0.); s, ad = murekkep(K, ic); s = s*ort
    if sys.argv[1] == 'deneme': goster(s, ort, sys.argv[2])
    else:
        del K; K = katman(kam, SAG_, 1.); s2, _ = murekkep(K, ic); s2 = s2*ort; del K; v = varis(s, ad, u); yaz = lambda n, i: cv2.imwrite(f'{CIK}/sD_ront_{n}.png', np.clip(i*255+.5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 8]); yaz('acik', s); yaz('kapali', s2); yaz('yer', np.dstack([v, ort, ad*ort])); (x0, y0) = CX+(0-W/2)/(ZI*S)*OL, CY+(0-H/2)/(ZI*S)*OL; json.dump(dict(olcek=ZI*S/OL, x0=x0, y0=y0, uc=UC, kaynak='ic2 parçaları (kendi çizimimiz; yüz: met_199612, met_199613 CC0)'), open(f'{CIK}/sD_ront.json', 'w')); goster(s2*np.clip((.55-v)*12, 0, 1), ort, sys.argv[2] if len(sys.argv) > 2 else '/dev/null.jpg')

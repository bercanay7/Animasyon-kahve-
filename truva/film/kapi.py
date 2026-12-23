"""Truva kapısı (levha_z ya da levha üstüne): kapi(K, kam, ac=0..1, kemer=True, genis=False, ic=None)
ac 0: parmaklık eşiğe kadar inik, 1: kalkmış (yalnız dişleri görünür), .95: levhadaki hâli. Parmaklık yalnız kemerin içinde görünür.
ic: siyahlığın içine çizmek için işlev ic(K, maske) (uyuyan şehir, ateş, asker...). Açıklığın yeri: x 2592-2727, tepe 1302, eşik 1983."""
from motor import *
ACIK = [(2592, 1983), (2592, 1700), (2591, 1580), (2590, 1440), (2596, 1418), (2602, 1390), (2610, 1366), (2620, 1347), (2634, 1329), (2650, 1317), (2670, 1308), (2690, 1303), (2702, 1302), (2712, 1308), (2720, 1320), (2724, 1340), (2726, 1400), (2727, 1500), (2727, 1722), (2703, 1728), (2703, 1983)]
GENIS = [(2464, 1980), (2464, 1700), (2464, 1480), (2472, 1420), (2484, 1372), (2500, 1332), (2522, 1303), (2552, 1279), (2590, 1267), (2630, 1266), (2668, 1278), (2696, 1301), (2714, 1326), (2725, 1362), (2728, 1420), (2728, 1722), (2703, 1728), (2703, 1983)]
def kapi_maske(kam, genis=False, tuy=1.2):
    X, Y, z = kam; z *= S; P = (np.array(GENIS if genis else ACIK, f32)-(X, Y))*z+(W/2, H/2); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(P*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), max(.6, tuy*z*.5))
def kapi(K, kam, ac=0., kemer=True, genis=False, ic=None, a=1.):
    m = kapi_maske(kam, genis)
    if kemer: koy(K, 'l_kemer_genis' if genis else 'l_kemer', kam=kam, a=a, maske=m)
    if ic is not None: ic(K, m)
    return koy(K, 'l_parmaklik', 2660, 1960-590*kis(ac), kam, a=a, maske=m)
if __name__ == '__main__':
    import sys
    for i, ac in enumerate((0., .6, 1.)): kam = (2600, 1640, 1.3); K = levha('levha_z').ciz(kam); kapi(K, kam, ac); isikla(K, 2.); cv2.imwrite(f'{VERI}/kal/sh_kapi{i}.jpg', cv2.resize(bitir(K[0])[:, W//4:3*W//4], None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA), [1, 88])

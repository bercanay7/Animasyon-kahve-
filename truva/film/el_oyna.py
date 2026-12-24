"""Yakın plan ellerini sahnede oynatır (parçaları el_ciz.py üretir).
  kass_bagla(K, kam, u, t=0, a=1)   Kassandra'nın elleri bağlanır. u 0: eller boş ve gevşek · 0..0.35 zırhlı eller ipi iki köşeden getirir · 0.35..0.8 ip bileğe oturur · 0.8..1 sıkılır, parmaklar açılır
  kapak_eli(K, kam, u, t=0, dx=0, dy=0, a=1, **kw)   kapaktan çıkan el. u 0..1: karanlıktan çıkar, parmaklar sırayla kenarı kavrar (l_el_kapak_1..8, sonunda l_el_kapak); aralığın sol kenarında kesilir"""
import math, numpy as np, cv2
from motor import koy, parca, kis, io, cik, sg, W, H, S, f32
KENAR_SOL = [(1911, 2963), (1904.6, 2978), (1902, 3010), (1900.4, 3040), (1896, 3064), (1891.4, 3084), (1884, 3108), (1874.6, 3132), (1862, 3150), (1846, 3170)]      # aralığın sol kenarı (atın derisi, levha birimi)
def kapak_maske(kam, tuy=1.2):
    X, Y, z = kam; q = z*S; P = np.array(KENAR_SOL+[(1838, 3300), (2400, 3300), (2400, 2800), (1911, 2800)], np.float64); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(((P-(X, Y))*q+(W/2, H/2))*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m, (0, 0), max(.6, tuy*S)).astype(f32)/255
def kapak_eli(K, kam, u, t=0., dx=0., dy=0., a=1., **kw):
    if u <= 0: return K
    i = min(8, 1+int(u*8.999)); return koy(K, 'l_el_kapak' if u >= 1 else f'l_el_kapak_{i}', 1927.+dx, 3064.+dy, kam, a=a, maske=kw.pop('maske', None) if 'maske' in kw else kapak_maske(kam), **kw)
def kass_bagla(K, kam, u, t=0., a=1.):
    s = float(sg(u, .80, .90)); gel = cik(kis(u/.40)); otur = float(sg(u, .30, .78)); cek = float(sg(u, .78, .90)); tit = math.sin(t*46)*.5*cek*math.exp(-9*max(0., u-.90)); dy = 150*(1-gel)+5*(1-otur)
    koy(K, 'l_kass_eller_bos' if s < .5 else 'l_kass_eller_gergin', 1266+tit, 2262, kam, a=a)
    if u <= 0: return K
    koy(K, 'l_kass_ip', 1266+tit, 2262+dy, kam, sc=1+.10*(1-otur)+.025*(1-cek), rot=.05*(1-otur), a=a, golge=.40, gx=2, gy=5, gb=6)
    for ad, yn in (('sol', -1), ('sag', 1)): p = parca('l_kass_zirh_'+ad); koy(K, p, p.mil[0]+yn*(9*(1-otur)-4*(1-cek)+tit), p.mil[1]+dy+yn*4*(1-otur), kam, rot=yn*(.06*(1-gel)-.03*(1-cek)), a=a, golge=.35, gx=3, gy=6, gb=9)      # yumruklar ipi köşelerden getirir, sıkarken dışarı çeker
    return K

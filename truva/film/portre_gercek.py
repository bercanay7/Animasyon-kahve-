"""Gerçek levha tabanlı portreler (8x): taban Cleveland levhasının kendi pikseli, üstüne ince mürekkep, tel ve mine dokusu. Göz ve ağız portre.py'de oynar.
python portre_gercek.py sinon|priamos|laokoon  -> parca/pg_*.png"""
import sys, time
from portre_kes import *
from portre_kur import gozalti, sarisiz, seri
def keskinles(U, k, s=.55, guc=.9, s2=2.2, guc2=.35):
    """çok ölçekli hafif keskinlik: parlaklıkta, kenarda taşmadan"""
    w = R(.114, .587, .299); Y = U @ w; D = (Y-bula(Y, s*k))*guc+(Y-bula(Y, s2*k))*guc2; D = np.clip(D, -.16, .13); return np.clip(U*(1+(D/np.maximum(Y, .10))[..., None]*np.clip(Y/.12, .3, 1)[..., None]), 0, 1)
def ince_altin(S, U, m, t=0, guc=.55):
    """hamdaki altın lekelerin kenarını fırça gibi kesinleştirir (özgün biçim korunur)"""
    g = altin_kapsam(U); h, w = g.shape; k = S.k; hi = bula(cv2.dilate(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), np.ones((5, 5), np.uint8)), 1.2*k/4*2); hi = cv2.resize(hi, (w, h)); lo = cv2.resize(bula(cv2.erode(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), np.ones((5, 5), np.uint8)), 1.2*k/4*2), (w, h)); r = (g-lo)/np.maximum(hi-lo, .16); n = .6*gurultu(h, w, 2.6*k/8, t)+.5*gurultu(h, w, 6*k/8, t+1); q = yum(r+n*.10, .36, .64); Y = (U @ R(.114, .587, .299)); f = (q-r)*np.clip(hi-lo, 0, .5)*guc*yum(hi, .12, .35)*m; return np.clip(U*(1+(f*.62/np.maximum(Y, .10))[..., None]), 0, 1)
def sinon():
    k = 8; S = Kesim(1160, 1862, 1384, 2070, k); T = S.T; P = lambda q: T.maske(q); my, ms, mb = P(SN_YUZ), P(SN_SAC), P(SN_BOYUN); U = S.U
    CY = bolge_rengi(U, my, k, 1., 2.); CY = gozalti(CY, my, T, [(1205.4, 1931), (1208, 1926.4), (1213, 1924.4), (1218, 1927.4), (1222.6, 1933), (1227, 1941), (1223, 1945.4), (1215, 1946.4), (1208, 1944.4), (1204.4, 1938)], [(1203.6, 1931), (1206.6, 1923), (1213, 1919.6), (1221, 1923), (1228, 1932), (1233, 1943), (1224, 1947), (1212, 1948), (1204, 1944), (1202, 1937)], (.97, .955, .965))
    sac = ince_altin(S, keskinles(U, k), ms, 3, .9); sc = P([(1229, 1889), (1233.6, 1895.5), (1237, 1902), (1240.8, 1910), (1244, 1919), (1246.6, 1929), (1249, 1938), (1250.8, 1946), (1250.6, 1955), (1249.4, 1963), (1250, 1970), (1249.8, 1977), (1249.4, 1984), (1262, 2000), (1290, 1960), (1268, 1900), (1240, 1880)]); sc = bula(sc, .35*k)
    T.C = np.zeros((T.h, T.w, 3), f32)+R(.095, .070, .080); T.sur(ms, bolge_rengi(sac, ms, k, .7, 1.6)); T.sur(my*(1-sc*ms), CY)
    ic = lambda L, a=.9, renk=MUREKKEP, t=0, p=.14, y=0.: (lambda V: V.sur(bula(puruz(V.firca(L, tohum=t), t, p), y*k), renk, a))(T.alt(np.vstack([np.asarray(q[0], float)[:, :2] for q in L]), 6))
    ic([([(1204.2, 1930.4), (1204.8, 1927), (1206.6, 1924), (1209.6, 1921.8), (1213, 1920.8), (1216.4, 1921.4), (1220, 1924), (1224.4, 1929)], [.2, .6, 1., 1.05, .85, .62, .35, .15], (.1, .05))], .62, t=13, y=.10)
    ic([([(1200.4, 1961.4), (1201.2, 1963.8), (1200.6, 1966.6), (1198.6, 1968.8)], [.3, .9, 1., .4], (.1, .1))], .50, R(.19, .13, .18), 14, .1, .12); ic([([(1190.8, 1966.8), (1193.4, 1966), (1196.4, 1966.8), (1198, 1968.2)], [1., 1.7, 1.3, .4], (.3, .1))], .80, t=15, y=.08)
    ag = T.maske([(1187.6, 1978), (1191, 1978.8), (1195, 1980), (1199, 1980.6), (1202.6, 1981.6), (1204.6, 1983.4), (1204.8, 1985), (1203.2, 1985.2), (1201, 1984), (1198, 1983.4), (1194.6, 1984), (1191.2, 1983.4), (1188.6, 1981.8)], .26); T.sur(ag, MUREKKEP, .86)
    ic([([(1196.8, 2010.9), (1201.4, 2011.1), (1206.4, 2010.3), (1213, 2008.3), (1220, 2006.1), (1227, 2003.5), (1233.4, 2000.3), (1239.4, 1996.1), (1244.4, 1991.1), (1247.8, 1986.3), (1250, 1982.5)], [1., 1.9, 2.3, 2.2, 1.9, 1.7, 1.6, 1.4, 1.1, .7, .3], (.2, .1))], .86, t=16, y=.10)
    A = np.maximum(S.genis(ms, 2.), S.genis(my, 1.45)); C = mine_dokusu(T.C, k, 7, .62, .8); yaz_parca('pg_sinon_bas', T, (1256, 2008), C=C, A=A)
if __name__ == '__main__':
    t = time.time(); dict(sinon=sinon)[sys.argv[1]](); print(round(time.time()-t), 'sn')

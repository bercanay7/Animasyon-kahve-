"""166r varlıklarıyla deneme kareleri (1080p): python g166_kare.py cikti.jpg KARE [KARE...]"""
import sys, time, numpy as np, cv2, ates, ay
from motor import levha, koy, bitir, parla, gece, isikla, ton
def k_ay(t=2.): kam = (634, 60, 1.722); K = levha('166r_z').ciz(kam); ay.yildiz(K, kam, t); ay.ay(K, kam, t=t); ay.yol(K, kam, t); return K, kam
def k_liman(t=2.): kam = (800, 850, 2.5); K = levha('166r_z').ciz(kam); ay.yol(K, kam, t); koy(K, 'g_gemi', kam=kam) if __import__('os').path.exists('../parca/g_gemi.png') else None; return K, kam
def k_at(t=2.):
    kam = (560, 1010, 2.15); K = levha('166r_z').ciz(kam)
    for p in ('g_kral_1', 'g_kral_2', 'g_kral_4', 'g_kral_3'): koy(K, p, kam=kam, golge=.4)
    koy(K, 'g_at_acik', kam=kam, golge=.45); koy(K, 'g_kral_5', kam=kam, golge=.4); koy(K, 'g_inen', kam=kam, golge=.4); koy(K, 'g_genc', kam=kam, golge=.4); koy(K, 'g_mesale', kam=kam); ates.mesale(K, kam, 716.5, 926, t); return K, kam
def k_yangin(t=2.): kam = (420, 480, 2.4); K = levha('166r_z').ciz(kam); ates.sehir(K, kam, t); ates.kivilcim(K, kam, t); return K, kam
def k_genc(t=2.): kam = (678, 965, 9.5); K = levha('166r_z').ciz(kam); koy(K, 'g_at_acik', kam=kam, golge=.4); koy(K, 'g_genc', kam=kam, golge=.4); koy(K, 'g_mesale', kam=kam, golge=.3); ates.mesale(K, kam, 716.5, 926, t); return K, kam
def k_delik(t=2.): kam = (548, 960, 5.2); K = levha('166r_z').ciz(kam); koy(K, 'g_at_acik', kam=kam, golge=.4); koy(K, 'g_inen', kam=kam, golge=.4); return K, kam
def k_kral(t=2.):
    kam = (232, 1050, 6.); K = levha('166r_z').ciz(kam)
    for p in ('g_kral_1', 'g_kral_2', 'g_kral_4', 'g_kral_3', 'g_kral_5'): koy(K, p, kam=kam, golge=.4)
    return K, kam
def k_alev(t=2.): kam = (270, 420, 5.5); K = levha('166r_z').ciz(kam); ates.sehir(K, kam, t); ates.kivilcim(K, kam, t); return K, kam
def k_gemi(t=2.):
    kam = ay.sigdir((880, 930, 3.)); K = levha('166r_z').ciz(kam); ay.yol(K, kam, t, kay=985); o = .56; X, Y = 1078, 1062; koy(K, 'g_gemi', X, Y, kam, o); ates.mesale(K, kam, X+(1336-1165)*o, Y+(868-1079)*o, t, boy=34*o); return K, kam
def k_eller(t=2.): kam = (560, 950, 8.6); K = levha('166r_z').ciz(kam); koy(K, 'g_at_kapali', kam=kam, golge=.4); koy(K, 'g_genc', 640, 1120, kam, golge=.4); return K, kam
def k_alt(t=2.): kam = ay.sigdir((597, 1100, 1.62)); K = levha('166r').ciz(kam); return K, kam
def k_uyku(t=2.): kam = (640, 500, 4.4); K = levha('166r_z').ciz(kam); return K, kam
def k_tam(t=2.): kam = ay.sigdir((597, 480, 1.6)); K = levha('166r').ciz(kam); return K, kam
def k_asker(t=2.): kam = ay.sigdir((985, 1290, 4.2)); K = levha('166r').ciz(kam); return K, kam
if __name__ == '__main__':
    O = []
    for n in sys.argv[2:]: a, _, tt = n.partition(':'); T = time.time(); K, kam = globals()['k_'+a](*([float(tt)] if tt else [])); T1 = time.time(); F = bitir(K[0]); O.append(F); print(n, f'{T1-T:.2f}s')
    if len(O) == 1: cv2.imwrite(sys.argv[1], O[0], [1, 92])
    else: O = [cv2.resize(o, (960, 540), interpolation=cv2.INTER_AREA) for o in O]; O += [np.zeros_like(O[0])]*(len(O) % 2); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(O[i:i+2]) for i in range(0, len(O), 2)]), [1, 92])

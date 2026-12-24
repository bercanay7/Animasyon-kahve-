"""Deneme kareleri: python kal_sahne.py tum | yakin | baslar"""
import sys
from motor import *; from kal_arac import CIK
def kisi(K, no, kam, dx=0, dy=0, sc=1., bas=0., on='l_kisi_', ayna=False, golge=.35):
    p = parca(on+no); x, y = p.mil; koy(K, p, x+dx, y+dy, kam, sc, golge=golge); b = f'{on}{no}_bas'
    if os.path.exists(f'{KLASOR}/{b}.png'): q = parca(b); koy(K, q, x+dx+(q.mil[0]-x)*sc, y+dy+(q.mil[1]-y)*sc, kam, sc, bas, ayna=ayna)
def tum(): K = levha('levha_z').ciz((2220, 2390, .262)); return K
def kalabalik(kam, bas=0., ad='levha_z', L=()):
    K = levha(ad).ciz(kam)
    for n in ('02', '08', '06', '07', '05', '04', '03', '01', '11', '10', '14', '09', '13', '12', '16', '17', '22', '19', '15', '23', '21', '20', '18'): kisi(K, n, kam, bas=bas)
    return K
if __name__ == '__main__':
    q = sys.argv[1]
    if q == 'tum': K = tum()
    elif q == 'kalabalik': K = kalabalik((2220, 2390, .262))
    elif q == 'ust': K = kalabalik((2150, 2130, 1.2), bas=.12)
    elif q == 'alt': K = kalabalik((2950, 3350, .95), bas=-.10)
    elif q == 'x':
        kam = (2300, 3130, .75); K = levha('levha_z').ciz(kam)
        for n in sys.argv[2:]: kisi(K, n, kam, on='x_kisi_')
    elif q == 'kapi':
        kam = (2600, 1500, 1.5); K = levha('levha_z').ciz(kam); koy(K, 'l_kemer', kam=kam); koy(K, 'l_parmaklik', 2660, 1548-60, kam)
    F, E = K; isikla(K, 2.); cv2.imwrite(f'{CIK}/sh_{q}.jpg', bitir(F), [1, 88])

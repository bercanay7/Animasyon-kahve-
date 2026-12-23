"""Parça dosyalarına göz yeri, bakış yönü ve kimlik ekler: parca('l_kisi_18_bas').j['goz'] -> [[x,y],..] (parçanın kendi yerinde, dünya birimi). Kesikler yeniden üretilirse bir daha çalıştır."""
import json, os
from motor import KLASOR
G = {      # no: (gözler, bakış, kim, ayak durumu)
'01': ([(1654, 1892)], 'sola yukarı', 'yaşlı, uzun sakallı, bordo başlık, lacivert yaka, yumruk', 'yarım: belden kesik'), '02': ([(1792, 1864), (1817, 1869)], 'sola öne', 'orta yaşlı, kısa sakal, yeşil kukuleta', 'yalnız baş ve boyun'),
'03': ([(1894, 1846), (1929, 1845)], 'sola', 'genç çoban, bereli, sarı saç, belinde boynuz', 'tam boy'), '04': ([(2121, 1856), (2157, 1865)], 'sağa aşağı', 'genç, bordo sivri şapka, sarı saç, eli göğsünde', 'göğüsten kesik'),
'05': ([(2196, 1810)], 'sola', 'genç silahlı, dilimli yaka, kılıç ve kese', 'tam boy (sağ kolu omuzdan)'), '06': ([(2362, 1793), (2392, 1801)], 'sağa aşağı', 'kel, altın sakallı yaşlı', 'yalnız baş'), '07': ([(2432, 1769)], 'sola', 'genç, sarı kukuletalı, yeşil kuşak', 'tam boy'), '08': ([(2608, 1794), (2582, 1789)], 'sola', 'yaşlı, uzun sakal, yeşil başlık, lacivert kaftan', 'tam boy'),
'09': ([(881, 2792), (911, 2786)], 'sağa yukarı', 'orta yaşlı, sakallı, koyu başlık, turuncu yakalık, eller kavuşuk', 'tam boy'), '10': ([(1027, 2725)], 'sağa yukarı', 'genç, tüysüz, bordo bere', 'yalnız baş ve omuz'), '11': ([(1206, 2757), (1237, 2747)], 'sağa yukarı', 'KADIN, lacivert başörtü, bordo giysi', 'göğüsten kesik'),
'12': ([(1046, 3006)], 'sağa yukarı', 'kel, sakallı, turkuaz yenli, avucu açık', 'tam boy'), '13': ([], 'arkası dönük', 'sırtı dönük, sarık, turuncu giysi, elleri arkada kenetli', 'tam boy'), '14': ([(1314, 3034)], 'yukarı', 'orta yaşlı, sakallı, başı arkada', 'yalnız baş ve kol'),
'15': ([(2364, 3073)], 'sağa', 'yaşlı, sakallı, sarıklı, kılıçlı', 'tam boy'), '16': ([(2429, 3112), (2450, 3112)], 'öne sağa', 'ÇOCUK, iri gözlü', 'yalnız yüz'), '17': ([(2469, 3014)], 'sola', 'genç, altın broşlu başlık, lacivert uzun giysi (kadın sanılabilir)', 'tam boy'), '18': ([(2766, 3067), (2785, 3091)], 'sağa aşağı', 'orta yaşlı, sarı sakal, büyük altın pelerin', 'tam boy'),
'19': ([(2905, 3093), (2934, 3108)], 'sağa aşağı', 'KADIN, turuncu başlık, uzun saç', 'yalnız baş ve omuz'), '20': ([(2990, 3087)], 'sola', 'orta yaşlı, tüysüz, tüylü broşlu başlık, eli konuşur gibi', 'tam boy'), '21': ([(3181, 3070)], 'sola', 'yaşlı, uzun altın sakal, yaprak desenli kaftan, elinde kese', 'tam boy'), '22': ([(3360, 3066)], 'sola yukarı', 'genç, sivri bordo külah', 'yalnız baş ve boyun'), '23': ([(3470, 3045)], 'sola yukarı', 'genç, kıvırcık saçlı, sakallı, yarı arkadan, turuncu tünik', 'tam boy')}
KAY = {'09': (48, 0)}
XG = {      # kaynak fotoğraf pikseli
'01': ([(409.5, 1015.5), (432, 1010.6)], 'sağa yukarı', 'ÇOCUK, sarı kıvırcık saçlı, bordo tünik, iki eli havada', 'tam boy'), '02': ([(1178, 722), (1195.9, 732.4)], 'sağa aşağı', 'KADIN, beyaz sarık, lacivert uzun elbise', 'tam boy'), '03': ([(1255.5, 724.9), (1274.3, 735.6)], 'sola', 'genç KADIN, beyaz sarık, sarı elbise, yeşil yen', 'tam boy'), '04': ([(989.3, 856.4), (1010.7, 869.3)], 'sağa aşağı', 'ağlayan KADIN, altın taç, uzun saç, mendil, oturuyor', 'tam boy, oturan'),
'05': ([(1204.2, 874.8)], 'sola aşağı', 'KADIN, beyaz sarık, diz çökmüş, iki elini uzatıyor', 'tam boy, diz çöken'), '06': ([(564.4, 541.9), (580, 541.9)], 'sola', 'delikanlı, sırtında turuncu yük', 'ayak bileğinden aşağısı yok'), '07': ([(313.4, 467.4), (333, 473.9)], 'sağa aşağı', 'genç, tüylü başlık, altın kumaş taşıyor', 'ayak bileğinden aşağısı yok'), '08': ([(1100.3, 436.3), (1121.4, 436.5)], 'sola aşağı', 'çok YAŞLI rahip, sivri altın külah, uzun ak sakal', 'tam boy'), '09': ([(852, 634), (872, 636.7)], 'sağa', 'YAŞLI, beyaz sarık, ak sakal', 'göğüsten kesik')}
def ekle(ad, **k):
    p = f'{KLASOR}/{ad}.json'
    if os.path.exists(p): j = json.load(open(p)); j.update(k); json.dump(j, open(p, 'w'), ensure_ascii=False); return j
if __name__ == '__main__':
    import kal_x as X; n = 0
    for no, (g, b, kim, ayak) in G.items():
        d = KAY.get(no, (0, 0)); g = [[x+d[0], y+d[1]] for x, y in g]
        for ad in (f'l_kisi_{no}', f'l_kisi_{no}_bas'): n += ekle(ad, goz=g, bakis=b, kim=kim, boy=ayak) is not None
    for no, (g, b, kim, ayak) in XG.items():
        d = X.X[no]; P = X.np.array(d['p']); mx, my = (P[:, 0].min()+P[:, 0].max())/2, P[:, 1].max(); q = [[round(float(d['yer'][0]+(x-mx)*d['birim']), 1), round(float(d['yer'][1]+(y-my)*d['birim']), 1)] for x, y in g]
        for ad in (f'x_kisi_{no}', f'x_kisi_{no}_bas'): r = ekle(ad, goz=q, bakis=b, kim=kim, boy=ayak); n += r is not None
        print('x', no, q)
    print(n, 'dosya')

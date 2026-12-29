"""v6 kurgusu: filmin sırası. Her parça yeni saatte başlar; eski sahne donmuş saatinde çizilir (H: yeni an -> eski an, arada yumuşak hız), yeni sahne doğrudan yeni saatle.
Geçiş: gecisler.py'deki işlev (A, B, u, t, S) -> ışıklı kare; A önceki parçanın, B bu parçanın o andaki karesi."""
from saat import *
import importlib, bisect
import numpy as np
def yuvarlak(x, y, r, ry=None): q = np.arange(48)*np.pi/24; return [(x+r*np.sin(v), y-(ry or r)*np.cos(v)) for v in q]      # 'bicim' geçişi için daire
EB = lambda i: Z[i][0]                                                                     # eski satır başı, sonu, sözü
ES = lambda i: Z[i][1]
def harita(H):
    """Tek düze kübik (Fritsch-Carlson): hız sıçramadan değişir, uçlarda son eğimle sürer."""
    H = sorted(H); x = np.array([a for a, _ in H], float); y = np.array([b for _, b in H], float); n = len(x)
    if n == 1: return lambda t: float(y[0]+t-x[0])
    h = np.diff(x); d = np.diff(y)/h; m = np.zeros(n); m[0], m[-1] = d[0], d[-1]
    for i in range(1, n-1): m[i] = 0 if d[i-1]*d[i] <= 0 else (3*(h[i-1]+h[i]))/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    def f(t):
        if t <= x[0]: return float(y[0]+(t-x[0])*max(.0, min(1., m[0])))
        if t >= x[-1]: return float(y[-1]+(t-x[-1])*max(.0, min(1., m[-1])))
        i = min(n-2, bisect.bisect_right(x.tolist(), t)-1); s = (t-x[i])/h[i]; return float((1+2*s)*(1-s)**2*y[i]+s*(1-s)**2*h[i]*m[i]+s*s*(3-2*s)*y[i+1]+s*s*(s-1)*h[i]*m[i+1])
    f.H = H; return f
n_oda5_k = (700, 601, 1058, 802.4)                                                          # beş kardeşin odasında açık kitabın yeri (son kare)
CADIR_K = (882, 522, 1042, 612)                                                            # haritada Karaman çadırının ağzı (geçiş anındaki kare)
ELCI_K = (701, 563, 1406, 959)                                                             # elçinin bezi (geçiş anındaki kare)
PERDE_K = (560, 250, 1240, 632)                                                            # tahtırevanın perdesi (F08'in sonu, F02'nin başı)
P = []                                                                                     # [ad, başlangıç, kaynak, geçiş, süre]
def eski(ad, bas, H, gec=None, sure=0., mod=None): h = harita(H); P.append((ad, bas, ('eski', h, mod), gec, sure))
def yeni(ad, bas, modul, gec=None, sure=0., f='sahne'): P.append((ad, bas, ('yeni', modul, f), gec, sure))
K = ykel; k = kel
# ---- A. Yol
yeni('yol', 0., 'n_yol')
eski('tepe', y0('A02')-1.15, [(y0('A02')-1.15, 1.2), (K('A02', 'ordusu'), k('A02', 'Ordusu')), (K('A02', 'ülkesi'), k('A02', 'toprakları')), (K('A02', 'Osmanlı'), 10.9), (y1('A02')-.1, 12.9), (y0('A03')-.1, EB('A03')-.05), (y1('A03'), ES('A03')), (y0('A04'), EB('A04')), (K('A04', 'Yıkılan'), k('A04', 'Yıkılan')), (K('A04', 'Kaça'), k('A04', 'Kaça')), (y1('A04')+.1, ES('A04')-.45), (K('A05', 'bu oğlanın'), k('A04', 'Yıkılan')+1.45), (y0('A05')+2.7, k('A04', 'Yıkılan')+1.6), (K('A05', 'Onu')+.2, EB('A05')+.3), (K('A05', 'Tuhafına'), k('A05', 'Tuhafına')), (y1('A05'), ES('A05')), (y1('A05')+1.4, ES('A05')+2.64), (y1('A05')+3.4, ES('A05')+2.74)], 'perde', 1.0)
# ---- B. Oda
eski('yildirim', y0('C01')-1.45, [(y0('C01')-1.45, 97.4), (K('C01', 'Yıldırım'), 98.62), (K('C01', 'Çabuk'), k('C01', 'Çabuk')), (y1('C01'), ES('C01')), (y1('C01')+1.6, ES('C01')+.2)], 'yildirim', 1.1)
yeni('kosova', y0('L01')-1.2, 'n_kosova', 'yagmur', 1.05)
eski('oda', y0('C04')-1.9, [(y0('C04')-1.9, 120.65), (y0('C04')+.4, EB('C04')+.4), (K('C04', 'Mehmed'), k('C04', 'Mehmed')), (K('C04', 'Musa.'), k('C04', 'Musa')), (K('C04', 'Aynı'), k('C04', 'Musa')+.80), (y1('C04')+.1, ES('C04')), (y0('C09'), EB('C09')), (y1('C09'), ES('C09')), (y0('C06'), EB('C06')), (y1('C06'), ES('C06')), (y0('C05')+.9, EB('C05')-.3), (K('C05', 'Biri'), k('C05', 'vardı')-.35), (K('C05', 'bağlardı', True), k('C05', 'ile')+.05), (K('C05', 'Yanındaki'), ES('C05')+.75), (y0('C08')-.45, ES('C05')+1.5)], 'pencere', 1.5)
eski('oda8', y0('C08')-.45, [(y0('C08')-.45, EB('C08')-.45), (y1('C08'), ES('C08')), (y1('C08')+2., ES('C08')+2.65), (y0('D01'), EB('D01')), (K('D01', 'Geçtiği'), k('D01', 'Geçtiği')), (y1('D01'), ES('D01')), (y0('D02'), EB('D02')), (K('D02', 'Timur'), k('D02', 'Timur')), (y1('D02'), ES('D02')), (y1('D02')+1., ES('D02')+1.)])
# ---- C. Tepe
H_SU = [(y0('E01')-1.5, EB('E01')-1.0), (y0('E01'), EB('E01')), (y1('E01'), ES('E01')), (y0('E02'), EB('E02')), (y1('E02'), ES('E02')), (y0('E03'), EB('E03')), (y1('E03'), ES('E03')+.6), (y0('E04'), EB('E04')), (y1('E04'), ES('E04')), (y0('E05'), EB('E05')), (K('E05', 'Ama'), k('E05', 'Ama')), (K('E05', 'otuz'), k('E05', 'otuz')), (y1('E05'), ES('E05')), (y0('E06'), EB('E06')), (K('E06', 'Süleyman'), k('E06', 'Süleyman')), (K('E06', 'alıp'), k('E06', 'çekildi')-.45), (K('E06', 'İsa'), k('E06', 'Mehmed')), (K('E06', 'Mehmed'), k('E06', 'İsa')), (y1('E06'), ES('E06'))]
eski('su', y0('E01')-1.5, H_SU, 'savur', .7)
yeni('ani_kusak', K('E06', 'hani')-.30, 'n_ani', 'erit', .5, 'kusak')
eski('su2', K('E06', 'en iyi')-.30, H_SU, 'erit', .5)
yeni('tepede', y0('E07')-1.6, 'n_tepe', ('bicim', dict(iz='tepede', pa=yuvarlak(1336, 372, 126), pb=yuvarlak(1385, 420, 137), ta=[q for q in yuvarlak(1336, 372, 126) if q[1] < 374], tb=[q for q in yuvarlak(1385, 420, 137) if q[1] < 474])), 1.0)
# ---- D. Perde
eski('perde', y0('F01')-1.4, [(y0('F01')-1.4, EB('F01')-.6), (y0('F01'), EB('F01')), (K('F01', 'Yanında'), k('F01', 'Onu')), (K('F01', 'iki'), k('F01', 'iki')), (y1('F01'), ES('F01')), (y0('F07'), EB('F07')), (K('F07', 'Timur'), k('F07', 'Timur')), (K('F07', 'konaklayınca'), k('F07', 'durunca')), (y1('F07'), k('F07', 'Yedi')-.5), (y0('F08'), k('F07', 'Yedi')+.6), (K('F08', 'oturdu', True)+.5, ES('F08')), (K('F08', 'oturdu', True)+3., ES('F08')+.03)], 'gozkapagi', 1.1)
yeni('iceride', K('F08', 'Belki babası')-.75, 'n_iceride', ('dal', dict(k=PERDE_K, rad=20)), 1.05, 'kare')                 # perdenin içine girilir; babasının anlattığı kumaşta yürür
yeni('aksehir', y0('F02')-1.2, 'n_aksehir', ('pencere', dict(k=PERDE_K, rad=20)), 1.0)                                      # aynı pencereden dışarı; yedi ay geçer, el çekilir
yeni('kaftan', y0('F09')-1.65, 'n_kaftan', 'perde', 1.35)                                    # tahtırevanın perdesi kapanır, Timur'un otağı açılır
yeni('yol2', y0('F03')-1.0, 'n_yol2', 'savur', .7)
# ---- E. Aynı ev
eski('harita', y0('G01')-1.6, [(y0('G01')-1.6, EB('G01')+1.0), (y0('G01'), k('G01', 'geri')-.2), (K('G01', 'Edirne'), k('G01', 'Edirne')), (K('G01', 'Bursa'), k('G01', 'Bursa')), (K('G01', 'Amasya'), k('G01', 'Amasya')), (K('G01', 'üçü'), EB('G02')), (y1('G01'), k('G02', 'Dördüncüsü')-.5)], ('bicim', dict(iz='harita', pa=[(1096, 312), (1250, 235), (1400, 178), (1535, 158), (1680, 178), (1800, 226), (1930, 300), (1930, 330), (1096, 330)], pb=[(630, 490), (690, 400), (850, 340), (1000, 315), (1130, 330), (1300, 310), (1450, 330), (1570, 320), (1700, 365), (1760, 480), (1755, 620), (1700, 690), (1500, 705), (1400, 750), (1250, 745), (1150, 805), (930, 810), (800, 740), (680, 620)])), 1.05)
yeni('kutahya', y0('G04')-.9, 'n_kutahya', ('bicim', dict(iz='kutahya', pa=[(206, 330), (295, 262), (360, 290), (420, 190), (500, 148), (580, 200), (632, 290), (700, 262), (775, 345), (795, 660), (250, 660), (230, 480)], pb=[(538, 495), (610, 445), (715, 423), (820, 450), (902, 500), (872, 528), (800, 548), (784, 640), (762, 758), (566, 760), (566, 540)])), 1.05)
eski('cagiran', y0('H01')+.95, [(y0('H01')+.95, 343.9), (K('H01', "İsa'yı"), 344.7), (K('H01', 'yenip'), 345.6), (K('H01', "Bursa'ya"), 347.1), (K('H01', 'girince')+.5, 348.1)], 'savur', .55)
eski('mektup', K('H01', 'mektup')-.75, [(K('H01', 'mektup')-.75, 306.6), (y1('H01')+1.3, 313.6)], ('dal', dict(k=(676, 702, 792, 767))), .9)
yeni('mezar', y0('H06')-1.3, 'n_mezar', 'katla', 1.3)
yeni('ani_kapi', y0('H05')-1.45, 'n_ani', 'erit', 1.0, 'kapi')
eski('isa', K('H05', 'nasıl')-.35, [(K('H05', 'nasıl')-.35, k('H05', 'Nasıl')-.45), (K('H05', 'nasıl'), k('H05', 'Nasıl')), (K('H05', 'gülerdi'), k('H05', 'gülerdi')), (K('H05', 'neyi'), k('H05', 'neyi')), (K('H05', 'kimse'), k('H05', 'kimse')), (K('H05', 'Kaç'), k('H05', 'Bir tek')-.2), (K('H05', 'Kaç')+1., k('H05', 'Bir tek')+.3)], 'erit', .5)
eski('isa_kos', K('H05', 'Kaç')-.30, [(K('H05', 'Kaç')-.30, k('H01', 'geri geldi')-1.2), (K('H05', 'yenilip')-.15, k('H01', 'yenildi')-.10), (K('H05', 'geri'), k('H01', 'Yine geldi')), (K('H05', 'dört'), ES('H01')), (y1('H05')+1.5, ES('H01')+1.)], 'savur', .5)
yeni('kapida', y0('H07')-1.5, 'n_kapida', 'erit', 1.0)
eski('isa2', y0('H02')-1.35, [(y0('H02')-1.35, EB('H02')-1.2), (y0('H02'), EB('H02')), (K('H02', '"Orada'), k('H02', 'Orada')), (y1('H02'), ES('H02')), (y0('H03'), EB('H03')), (y1('H03'), ES('H03')+.8), (y0('I01'), EB('I01')), (K('I01', 'şairler'), k('I01', 'Şairleri')), (K('I01', 'hamam'), k('I01', 'hamamı')-.1), (y1('I01')+.2, k('I01', 'hamamı')+.75), (y1('I01')+1.4, k('I01', 'hamamı')+.89)], 'yanik', 1.3)
eski('sofra', y0('I11')-1.15, [(y0('I11')-1.15, EB('I11')-.46), (y0('I11'), EB('I11')), (K('I11', 'aynı hocadan'), k('I11', 'Musa')), (K('I11', 'altı'), k('I11', 'Altı')), (K('I11', 'Belki'), k('I11', 'Belki')), (K('I11', 'Ne o'), ES('I11')-.2), (y1('I11')+1.6, ES('I11')+.34)], 'savur', .8)
# ---- F. Ağabey
yeni('izin', y0('I02')-1.1, 'n_izin', ('dal', dict(k=(914, 688, 1090, 787))), .9)
yeni('cevir', y0('I15')-1.0, 'n_cevir', ('disk', dict(a=(960, 540, 497), b=(960, 659, 123))), 1.0)
yeni('uzunyol', y0('I13')-1.8, 'n_harita', 'savur', .7)
yeni('fener', K('I13', 'Karaman')-.45, 'n_fener', ('dal', dict(k=CADIR_K, rad=20)), .85)
yeni('kuzey', y0('I14')-1.05, 'n_harita', ('pencere', dict(k=CADIR_K, rad=20)), 1.0, 'kare2')
yeni('elci', K('I14', "Musa'ya")-.55, 'n_elci', 'perde', .75)                                 # karşı kıyının elçisi sofrada bezini açar
yeni('gecis', K('I14', 'Çünkü')-.55, 'n_harita', ('dal', dict(k=ELCI_K, rad=14)), .8, 'kare3')
yeni('kar', K('I14', 'topladı.')+1.75, 'n_kar', 'kar', 1.0)
eski('hamam', y0('I03')-1.4, [(y0('I03')-1.4, k('I03', 'Süleyman hamamdaydı')-1.4), (K('I03', 'Haberi'), k('I03', 'Süleyman hamamdaydı')), (K('I03', '"Musa'), k('I03', '"Musa')), (y1('I03'), ES('I03')), (y0('I07'), EB('I07')), (y1('I07'), ES('I07')), (y0('I04')-.3, EB('I04')-1.), (K('I04', 'yoldurdu'), k('I04', 'yoldurdu')), (K('I04', 'gitti')+.5, k('I04', 'yoldurdu')+1.6)], ('kar', dict(renk1='eef4f4', renk2='d4e2e2')) if False else 'savur', .7)
yeni('gelen', K('I04', 'gitti')-.75, 'n_gelen', 'kar', 1.0)
eski('kacis', y0('I05')-.75, [(y0('I05')-.75, EB('I05')+.35), (K('I05', 'kaçtı'), EB('I05')+1.0), (K('I05', 'Sabah'), k('I05', 'Sabah')), (y1('I05'), ES('I05')), (y0('I06'), EB('I06')), (y1('I06'), ES('I06')), (y1('I06')+1., ES('I06')+1.)], 'savur', .7)
# ---- G. Akçe
yeni('akce', y0('J12')-1.3, 'n_akce', ('dal', dict(k=(875, 505, 1045, 600))), .9)
yeni('beyler', y0('J10')-1.4, 'n_beyler', ('disk', dict(a=(960, 540, 470), b=(1191, 408, 116))), 1.1)
eski('evrenos', y0('J01')-1.0, [(y0('J01')-1.0, k('J01', 'Evrenos')-1.4), (y0('J01'), k('J01', 'Evrenos')-.5), (K('J01', 'Evrenos'), k('J01', 'Evrenos')), (K('J01', 'kör'), k('J01', 'kör')), (y1('J01'), EB('J02')+5.5), (y1('J01')+.35, EB('J02')+5.82), (y1('J01')+.60, EB('J02')+5.93), (y1('J01')+3., EB('J02')+5.96)], 'savur', .6)
yeni('evine', y0('J02')-1.0, 'n_evrenos', ('bicim', dict(iz='evine', ta=[(966, 712), (978, 694), (1002, 694), (1036, 706), (1040, 790), (1030, 845), (950, 845), (900, 880), (886, 760), (910, 716)], pa=[(966, 712), (978, 694), (1002, 694), (1040, 706), (1060, 692), (1086, 696), (1096, 716), (1118, 770), (1112, 830), (1040, 850), (950, 845), (900, 900), (850, 890), (880, 860), (886, 760), (910, 716)], pb=[(1190, 350), (1230, 320), (1280, 312), (1340, 320), (1372, 352), (1350, 390), (1290, 425), (1240, 420), (1200, 390)])), 0.95)
yeni('bosalan', y0('J03')-1.0, 'n_bosalan', 'savur', .7)
yeni('terzi', y0('J25')-1.3, 'n_terzi', 'erit', 1.2)
# ---- H. Külah
yeni('uc', y0('J17')-1.55, 'n_uc', 'kesim', 1.35)                                          # terzinin makası resmi keser
yeni('kulah', y0('J18')-1.2, 'n_kulah', 'savur', .7)
# ---- I. Çamur
yeni('camur', y0('J04')-1.6, 'n_camur', ('bicim', dict(iz='camur', pa=yuvarlak(1452, 208, 62), pb=[(516, 262), (530, 180), (600, 150), (680, 90), (780, 75), (850, 110), (960, 80), (1060, 60), (1200, 90), (1300, 170), (1350, 262), (1200, 275), (1000, 320), (700, 315)])), 1.05)
yeni('karsi', y0('J11')-1.05, 'n_karsi')
eski('cocuk', y1('J11')+.15, [(y1('J11')+.15, EB('J09')-.18), (y1('J11')+3.4, ES('J09')+.9)], 'erit', 1.0)
eski('gece', y0('J05')-1.35, [(y0('J05')-1.35, EB('J05')-1.35), (y0('J05'), EB('J05')), (y1('J05'), ES('J05')), (y0('J06'), EB('J06')), (K('J06', 'Mehmed'), k('J06', 'Mehmed')), (y1('J06'), ES('J06')), (y0('J07'), EB('J07')), (y1('J07'), ES('J07')), (y0('J08'), EB('J08')), (y1('J08')+1.1, EB('J08')+.6), (y1('J09')+1.6, EB('J08')+.9)], 'erit', 1.0)
H_KA = [(y1('J09')+.55, EB('K01')+.22), (y0('K01')+.4, EB('K01')+1.2), (K('K01', 'Musa Çelebi'), k('K01', 'Musa')), (y1('K01'), ES('K01')), (y0('K02'), EB('K02')), (y1('K02'), ES('K02')), (y0('K03'), EB('K03')), (K('K03', 'Kuşatmayı'), k('K03', 'Şehrin')), (y1('K03'), k('K03', 'kaçtı', True)-.25), (y1('K03')+1., k('K03', 'kaçtı', True)-.05)]
eski('karaman', y1('J09')+.55, H_KA, 'perde', .9)
yeni('ani_bey', K('K01', 'onu bir')-.30, 'n_ani', 'erit', .5, 'bey')
eski('karaman2', K('K01', 'Musa Çelebi')-.55, H_KA, 'erit', .5)
eski('mezarda', y0('K04')-1.35, [(y0('K04')-1.35, EB('K04')-.75), (y0('K04'), EB('K04')), (y1('K04'), ES('K04')), (y1('K04')+2., ES('K04')+.4)], 'erit', .9)
yeni('geri', y0('K05')-2.0, 'n_geri')
eski('masa', y1('K05')+.35, [(y1('K05')+.35, ES('K05')+.6), (y0('K06'), EB('K06')), (K('K06', 'İsa'), k('K06', 'İsa')), (K('K06', 'Süleyman'), k('K06', 'Süleyman')), (y1('K06'), ES('K06')), (y1('K06')+4., ES('K06')+.10)], 'savur', .7)
yeni('ortu', y0('K07')-1.15, 'n_ortu', 'erit', .8)
yeni('dil', y0('K09')-1.35, 'n_dil')
# ---- L. Oda
eski('taht', y0('M02')-1.6, [(y0('M02')-1.6, k('M02', 'Bir')-.62), (K('M02', 'ülkeye'), k('M02', 'Bir')+.02), (K('M02', 'iki'), k('M02', 'Bir')+.30), (K('M02', 'sığmaz', True), k('M02', 'sığmaz')-.10), (K('M02', 'Belki'), k('M02', 'sığmaz')+.05), (K('M02', 'Ama')-.10, ES('M02')+.25), (K('M02', 'Ama')+.95, ES('M02')+1.31), (y1('M02')+4., ES('M02')+1.45)], ('dal', dict(k=(790, 200, 1130, 540))), .9)
yeni('oda5', K('M02', 'Ama')+.98, 'n_oda5')
eski('kanun', y0('O01')-.15, [(y0('O01')-.15, EB('O01')+.33), (y0('O01')+1.5, EB('O01')+.9), (K('O01', 'Mehmed'), k('O01', 'Mehmed')), (y1('O01'), ES('O01')), (y1('O01')+1., ES('O01')+.28), (y1('O01')+4., ES('O01')+.30)], ('dal', dict(k=n_oda5_k)), 1.1)
yeni('ani_at', y0('O04')-1.0, 'n_ani', 'erit', .8, 'at_')
eski('turbe', K('O04', 'Bursa')-.55, [(K('O04', 'Bursa')-.55, EB('O04')-.62), (K('O04', 'Bursa')+.5, EB('O04')), (K('O04', 'Murad'), k('O04', 'Murad')), (K('O04', 'Musa'), k('O04', 'Süleyman')), (K('O04', 'Pencere'), k('O04', 'Pencere')), (y1('O04'), ES('O04')-.5), (y1('O04')+1., ES('O04')+.3)], ('pencere', dict(k=(868, 640, 1108, 775), rad=18)), 1.15)
yeni('yakub', y0('O08')-1.6, 'n_yakub', ('dal', dict(k=(1490, 345, 1775, 585))), 1.0)
eski('cadir', y0('O09')-.45, [(y0('O09')-.45, EB('L04')-1.9), (K('O09', '"Çadıra'), k('L04', 'Çadıra')), (y1('O09'), ES('L04')), (y0('O10'), EB('L05')), (y1('O10'), ES('L05')-.1), (y1('O10')+2., ES('L05')+.02)])
eski('pano', y0('O05')-1.75, [(y0('O05')-1.75, EB('O05')+.02), (y0('O05'), EB('O05')+.25), (y1('O05'), k('O05', 'Taht')), (y1('O05')+1., k('O05', 'Taht')+.6)], ('disk', dict(a=(1376, 511, 245), b=(1081, 278, 85), tur=0)), 1.2)
yeni('ogece', y0('O11')-1.4, 'n_ogece')

P.sort(key=lambda q: q[1])

"""Tek saat: senaryo.md'deki sözler + (varsa) zaman.json'daki gerçek ses. Ses yokken süre harf sayısından tahmin edilir."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__))
SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-K]\d\d) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
ID = list(SOZ); _f = os.path.join(YER, 'zaman.json'); Z, KEL = {}, {}
# satırdan önceki nefes: sözsüz yerler burada durur
ARA = dict(A20=1.3, A21=.8, A22=.5, A23=.7, A24=1.0, A01=1.9, A02=.8, A03=.9, A05=1.2, A06=1.3, A07=2.5, A08=.9, A09=1.5, A10=2.6, A11=2.0,
 B01=5.4, B02=.8, B03=2.4, B05=1.6, B07=1.6, B14=1.1, B08=3.6, B15=1.6, B13=2.8, B09=3.0, B10=3.0, B16=1.5, B11=2.6, B12=1.2,
 C01=4.2, C02=1.6, C03=1.6, C04=6.2, C05=2.6, E01=3.4, E02=1.5, E03=1.8, E04=1.9, E05=1.8, E07=1.6, E08=1.8,
 F01=7.2, F02=1.4, F03=1.8, F12=2.2, F14=2.8, F17=1.2, D20=3.0, D21=4.4, D07=4.6, D08=2.0, D14=2.0, D02=2.2, D03=1.2, D04=1.7, D06=1.6,
 D09=1.9, D16=3.2, D17=1.3, D11=2.2, F15=3.0, D25=2.2, D12=1.6, D13=2.0, D23=1.2, D24=1.6, D22=3.0, D18=2.6, F04=3.4, F10=1.5, F05=1.9, F06=1.2, F08=1.4, F16=5.2, F11=2.8, F09=1.5, F19=1.9,
 G02=12.0, G01=3.2, G04=3.4, G05=3.6, G06=2.2, G07=1.8, G08=1.7, G09=2.6, G10=2.0, G11=2.0, G12=1.2, G13=34.6, G14=2.1, G15=1.8, G16=2.4,
 H01=5.6, H02=2.4, I05=3.6, I06=4.0, I07=1.6, I10=5.0, I01=3.8, I02=2.8, I03=8.0, H06=4.4, J01=5.6, J03=4.6, J04=3.0, J05=2.2, J06=7.8, K01=10.5, K02=7.2)
if os.path.exists(_f): _z = json.load(open(_f)); Z = {k: tuple(v) for k, v in _z['Z'].items()}; KEL = _z.get('KEL', {})
else:
    q = 0.
    for i in ID: q += ARA.get(i, .8); d = len(SOZ[i])/14.4+.3; Z[i] = (q, q+d); q += d
SONU = Z[ID[-1]][1]+10.
def s0(i): return Z[i][0]
def s1(i): return Z[i][1]
def kel(i, s, son=False):
    """Sözün içindeki bir parçanın başladığı (son=True: bittiği) an."""
    m = SOZ[i]; p = m.index(s)+(len(s) if son else 0); a, b = Z[i]
    if KEL.get(i): q = [w for w in KEL[i] if (w[0] < p if son else w[0] <= p)][-1]; return q[2] if son else q[1]
    return a+(b-a)*p/len(m)
# 1526 sofrası: kâsenin ve üç kaşığın sofraya konduğu anlar; görüntü de ses de buradan okur
SOF_K = kel('A01', 'sofrada')+.35; SOF_U = (kel('A01', 'önce')+.40, (kel('A01', 'önce')+kel('A01', 'üç')+.85)/2, kel('A01', 'üç')+.45)
# G12'den sonra: perde iner, sonra dışarıda bekleyen at. bq(x): bekleyişin içindeki an (x eski saniye, bekleyiş kısaltılınca birlikte daralır)
BK = s1('G12')+12.3; BQ = .594; RZ0, RZ1 = BK+14.6, BK+18.4                                    # rüzgârın kesildiği ve döndüğü an
def bq(x): return BK+BQ*x
# Kapanış: kuryenin eli oyuncak atı doğrultur ('yaz'dan hemen sonra), yanına yeni mektubu bırakır ('geçmişten bir soru')
KART_AT = kel('K02', 'yaz', True)+.16; KART_KAGIT = kel('K02', 'geçmişten')+.45

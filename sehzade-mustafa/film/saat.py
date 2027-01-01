"""Tek saat: senaryo.md'deki sözler + (varsa) zaman.json'daki gerçek ses. Ses yokken süre harf sayısından tahmin edilir."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__))
SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-K]\d\d) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
ID = list(SOZ); _f = os.path.join(YER, 'zaman.json'); Z, KEL = {}, {}
# satırdan önceki nefes: sözsüz yerler burada durur
ARA = dict(A01=2.6, A02=.9, A03=.9, A04=2.2, A05=1.0, A06=1.4, A07=2.6, A08=1.0, A09=1.6, A10=4.4, A11=2.2, A12=.6, A13=1.6, A14=1.4,
 B01=6.5, B02=.8, B03=2.0, B04=.9, B05=1.8, B06=1.0, B07=.8, B08=1.2, B09=1.8, B10=1.8, B11=1.8, B12=1.2, B13=5.0, B14=1.0, C01=2.6, C02=1.8, C03=1.6, C04=6.5, C05=3.0,
 D01=3.2, D14=1.5, D15=1.9, D02=1.0, D03=1.4, D04=1.0, D05=1.4, D06=2.0, D07=1.6, D08=2.2, D09=1.2, D10=1.6, D11=1.8, D12=1.4, D13=1.8, E01=3.4, E02=1.2, E03=1.6, E04=1.4, E05=1.8, E06=.8, E07=1.4, E08=1.5,
 F01=6.0, F02=1.2, F03=1.8, F04=1.4, F05=1.2, F06=.9, F07=1.1, F08=1.4, F09=1.8, F11=1.8, G01=6.0, G02=1.6, G03=1.6, G04=1.8, G05=3.0, G06=2.4, G07=1.8, G08=1.8, G09=2.6, G10=2.0, G11=2.0, G12=1.2,
 G13=37.0, G14=2.2, G15=1.8, G16=2.4, H01=5.0, H02=2.2, H03=3.0, H04=1.2, H05=3.0, H06=5.0, H07=3.6, H08=1.6, I01=4.0, I02=1.2, I03=2.2, I04=2.6, J01=6.0, J02=1.2, J03=2.0, J04=3.4, J05=2.4, K01=14.6, K02=5.6)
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
# G12'den sonra: perde iner, sonra dışarıda bekleyen at. bq(x): bekleyişin içindeki an (x eski saniye, bekleyiş kısaltılınca birlikte daralır)
BK = s1('G12')+9.2; BQ = .74; RZ0, RZ1 = BK+18.2, BK+23.0                                    # rüzgârın kesildiği ve döndüğü an
def bq(x): return BK+BQ*x

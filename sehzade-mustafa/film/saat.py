"""Tek saat: senaryo.md'deki sözler + (varsa) zaman.json'daki gerçek ses. Ses yokken süre harf sayısından tahmin edilir."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__))
SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-K]\d\d) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
ID = list(SOZ); _f = os.path.join(YER, 'zaman.json'); Z, KEL = {}, {}
# satırdan önceki nefes: sözsüz yerler burada durur
ARA = dict(A20=1.3, A21=.8, A22=.5, A23=.7, A24=1.0, A01=1.7, A02=.8, A03=.9, A05=1.2, A06=1.3, A07=2.5, A08=.9, A09=1.5, A10=2.6, A12=2.2, A11=1.8,
 B01=5.2, B02=.8, B03=1.6, B04=.8, B05=1.4, B06=.9, B07=1.0, B08=1.2, B09=1.4, B10=1.5, B11=1.5, B12=1.2, B13=3.6, C01=2.2, C02=1.5, C03=1.6, C04=6.2, C05=2.6,
 D01=2.6, D14=1.1, D15=1.5, D02=1.0, D03=1.2, D04=.9, D05=1.2, D06=1.6, D07=1.4, D08=2.0, D09=1.2, D16=2.2, D17=1.2, D11=1.6, D12=1.6, D13=1.8, E01=3.0, E02=1.2, E03=1.4, E04=1.3, E05=1.6, E07=1.4, E08=1.6,
 F01=5.2, F02=1.2, F03=1.8, F12=1.4, F04=1.4, F05=1.2, F06=.9, F07=1.1, F08=1.4, F09=1.8, F11=1.6, G01=4.6, G02=2.0, G03=1.5, G04=1.7, G05=2.6, G06=2.2, G07=1.8, G08=1.7, G09=2.6, G10=2.0, G11=2.0, G12=1.2,
 G13=34.6, G14=2.1, G15=1.8, G16=2.4, I06=4.8, I07=1.6, I08=1.6, H01=8.0, H02=2.4, I10=3.4, I01=4.6, I02=2.6, I03=2.4, I04=8.9, I11=8.6, I12=2.6, J02=4.6, J03=1.8, J04=3.2, J05=2.2, K01=13.6, K02=6.5)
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
BK = s1('G12')+12.3; BQ = .594; RZ0, RZ1 = BK+14.6, BK+18.4                                    # rüzgârın kesildiği ve döndüğü an
def bq(x): return BK+BQ*x

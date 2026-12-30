"""Tek saat: senaryo.md'deki sözler + (varsa) zaman.json'daki gerçek ses. Ses yokken süre harf sayısından tahmin edilir."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__))
SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-M]\d\d) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
ID = list(SOZ); _f = os.path.join(YER, 'zaman.json'); Z, KEL = {}, {}
# Beş dakika: F10'un bitişinden (T0) trampete tam 300 saniye; sözlerin T0'a göre başlangıcı
GP = dict(G01=1.5, G02=6., G03=25., G04=31., G05=49., G06=62., G07=75., G08=86.5, G10=118., G11=121., G12=127., G13=143., G14=149., G15=167., G16=177., G17=190., G18=213., G19=225., G20=242., G21=249., H01=300.4)
if os.path.exists(_f): _z = json.load(open(_f)); Z = {k: tuple(v) for k, v in _z['Z'].items()}; KEL = _z.get('KEL', {})
else:
    ARA = {'B01': 1.0, 'B02': 1.2, 'B03': 1.4, 'B04': 1.4, 'B05': 1.6, 'B06': 1.6, 'B07': 1.8, 'C01': 2.2, 'C02': 1.2, 'C03': 1.6, 'C04': 2.4, 'H02': 1.2, 'H04': 1.2, 'I01': 2., 'I03': 1.4, 'I06': 1.4, 'J01': 2.2, 'J04': 2., 'J05': 1.4, 'K01': 2.4, 'K02': 1.6, 'K07': 2., 'K08': 1.2, 'K09': 2., 'K10': 1., 'K11': 1.4, 'K12': 1.6, 'K13': 2.2, 'L01': 2.4, 'L03': 1.2, 'L04': 1.6, 'L05': 1.6, 'L06': 1.6, 'L07': 2.2, 'M01': 4.8}; q = 0.
    for i in ID:
        q = T0+GP[i] if i in GP else q+ARA.get(i, .8); d = len(SOZ[i])/14.6+.25; Z[i] = (q, q+d); q += d
        if i == 'F10': T0 = q
SONU = Z[ID[-1]][1]+10.; T0 = Z['F10'][1]
def s0(i): return Z[i][0]
def s1(i): return Z[i][1]
def kel(i, s, son=False):
    """Sözün içindeki bir parçanın başladığı (son=True: bittiği) an."""
    m = SOZ[i]; p = m.index(s)+(len(s) if son else 0); a, b = Z[i]
    if KEL.get(i): q = [w for w in KEL[i] if (w[0] < p if son else w[0] <= p)][-1]; return q[2] if son else q[1]
    return a+(b-a)*p/len(m)

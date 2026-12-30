"""Tek saat: senaryo.md'deki sözler + (varsa) zaman.json'daki gerçek ses. Ses yokken süre harf sayısından tahmin edilir."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__))
SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-M]\d\d) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
ID = list(SOZ); _f = os.path.join(YER, 'zaman.json'); Z, KEL = {}, {}
if os.path.exists(_f): _z = json.load(open(_f)); Z = {k: tuple(v) for k, v in _z['Z'].items()}; KEL = _z.get('KEL', {})
else:
    ARA = {'B01': 1.0, 'B02': 1.2, 'B03': 1.4, 'B04': 1.4, 'B05': 1.6, 'B06': 1.6, 'B07': 1.8, 'C01': 2.2, 'C02': 1.2, 'C03': 1.6, 'C04': 2.4}; q = 0.
    for i in ID: q += ARA.get(i, .8); d = len(SOZ[i])/14.6+.25; Z[i] = (q, q+d); q += d
SONU = Z[ID[-1]][1]
def s0(i): return Z[i][0]
def s1(i): return Z[i][1]
def kel(i, s, son=False):
    """Sözün içindeki bir parçanın başladığı (son=True: bittiği) an."""
    m = SOZ[i]; p = m.index(s)+(len(s) if son else 0); a, b = Z[i]
    if KEL.get(i): q = [w for w in KEL[i] if (w[0] < p if son else w[0] <= p)][-1]; return q[2] if son else q[1]
    return a+(b-a)*p/len(m)

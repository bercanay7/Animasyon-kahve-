"""İki saat. ESKİ saat: sahneler ilk kurguda (v5) yazıldı; içlerindeki her vuruş o sözün saatine bağlı. O saat eski_saat.json'da donmuş durur, sahneler ona göre çizilir.
YENİ saat: filmin gerçek sesi (../senaryo.md + zaman.json). kurgu.py yeni anı eski ana eşler; v6'da yazılan sahneler yalnız yeni saati kullanır (y0, y1, ysoz)."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__)); _E = json.load(open(os.path.join(YER, 'eski_saat.json'), encoding='utf8'))
SOZ = _E['SOZ']; Z = {k: tuple(v) for k, v in _E['Z'].items()}; KEL = _E['KEL']; SON = {'t': _E['son']}; ESKI = _E['ESKI']
def _kel(SOZ, Z, KEL, i, s, son):
    m = SOZ[i]; p = m.index(s)+(len(s) if son else 0); a, b = Z[i]
    if KEL.get(i):                                                                     # [[harf konumu, baş, son], ...]
        q = [w for w in KEL[i] if (w[0] < p if son else w[0] <= p)][-1]; return q[2] if son else q[1]
    return a+(b-a)*p/len(m)
def kel(i, s, son=False): return _kel(SOZ, Z, KEL, i, s, son)
YSOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-Y]\d\d) (?:E|BAYEZID) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
_Y = json.load(open(os.path.join(YER, 'zaman.json')))
YZ = {k: tuple(v) for k, v in _Y['Z'].items()}; YKEL = _Y['KEL']; YSON = _Y['son']
def y0(i): return YZ[i][0]
def y1(i): return YZ[i][1]
def ykel(i, s, son=False): return _kel(YSOZ, YZ, YKEL, i, s, son)
YT = [None]                                                                                # o anda çizilen yeni an: eski sahne içinde yeni söze bağlı ayrıntı isteyen buna bakar

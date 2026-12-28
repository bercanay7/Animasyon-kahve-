"""Filmin saati. Söz senaryo.md'den; zaman zaman.json'dan (yoksa kaba tahmin). Z[id]=(baş, son); kel(id,'söz'): sözün başladığı an."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__)); SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-H]\d\d) E (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
Z = {}; KEL = {}; SON = {'t': 1.}
def tahmin(PID, ara, bas=1.):
    t = bas; Z.clear(); KEL.clear()
    for i in PID: t += ara.get(i, .55); d = len(SOZ[i])/13.8+.20*SOZ[i].count('.'); Z[i] = (round(t, 2), round(t+d, 2)); t += d
    SON['t'] = t+ara.get('son', 2.5)
def yukle(yol):
    j = json.load(open(yol)); Z.clear(); Z.update({k: tuple(v) for k, v in j['Z'].items()}); KEL.update(j.get('KEL', {})); SON['t'] = j['son']
def kel(i, s, son=False):
    m = SOZ[i]; p = m.index(s)+(len(s) if son else 0); a, b = Z[i]
    if KEL.get(i):                                                                     # [[harf konumu, baş, son], ...]
        q = [w for w in KEL[i] if (w[0] < p if son else w[0] <= p)][-1]; return q[2] if son else q[1]
    return a+(b-a)*p/len(m)

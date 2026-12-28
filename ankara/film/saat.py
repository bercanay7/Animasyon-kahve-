"""Filmin saati. Söz senaryo.md'den; zaman zaman.json'dan (yoksa kaba tahmin). Z[id]=(baş, son); kel(id,'söz'): sözün başladığı an."""
import os, re, json
YER = os.path.dirname(os.path.abspath(__file__)); SOZ = {m[1]: m[2].strip() for m in re.finditer(r'^- ([A-O]\d\d) (?:E|BAYEZID) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf8').read(), re.M)}
Z = {}; KEL = {}; SON = {'t': 1.}
def tahmin(PID, ara, bas=1., soluk={}):
    """soluk: {id: [(söz, saniye)]}: o sözden önce nefes."""
    t = bas; Z.clear(); KEL.clear()
    for i in PID:
        t += ara.get(i, .55); m = SOZ[i]; d = len(m)/13.8+.20*m.count('.'); g = [(m.index(s), x) for s, x in soluk.get(i, [])]
        if g: KEL[i] = [[w.start(), round(t+d*w.start()/len(m)+sum(x for p, x in g if p <= w.start()), 3), round(t+d*w.end()/len(m)+sum(x for p, x in g if p <= w.start()), 3)] for w in re.finditer(r'\S+', m)]; d += sum(x for _, x in g)
        Z[i] = (round(t, 2), round(t+d, 2)); t += d
    SON['t'] = t+ara.get('son', 2.5)
def yukle(yol):
    j = json.load(open(yol)); Z.clear(); Z.update({k: tuple(v) for k, v in j['Z'].items()}); KEL.update(j.get('KEL', {})); SON['t'] = j['son']
def kel(i, s, son=False):
    m = SOZ[i]; p = m.index(s)+(len(s) if son else 0); a, b = Z[i]
    if KEL.get(i):                                                                     # [[harf konumu, baş, son], ...]
        q = [w for w in KEL[i] if (w[0] < p if son else w[0] <= p)][-1]; return q[2] if son else q[1]
    return a+(b-a)*p/len(m)
if os.path.exists(os.path.join(YER, 'zaman.json')): yukle(os.path.join(YER, 'zaman.json'))                     # gerçek ses saati; pilot.py kendi tahminini kurar

"""Söz zamanları (hikâye zamanı: durmalar sayılmaz). A('C05') cümle başı, A('C05$') sonu, A('C05@deniz') sözcüğün başı, A('C05@deniz$') sonu.
DURMA: [(hikâye zamanı, süre)]. video(t): hikâyeden videoya. hikaye(v): videodan (hikâye zamanı, donma payı 0..1|None)."""
import json, os, re
Y = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'zaman.json'); Z = json.load(open(Y)) if os.path.exists(Y) else {'C': {}, 'DURMA': [], 'DUR': 0}
C, DURMA, DUR = Z['C'], [tuple(q) for q in Z['DURMA']], Z['DUR']
sade = lambda s: re.sub(r'[^\wçğıöşüâîû]', '', s.replace('İ', 'i').replace('I', 'ı').lower())
def A(r, d=0.):
    son = r.endswith('$'); r = r.rstrip('$'); k, _, w = r.partition('@'); c = C[k]
    if not w: return (c['e'] if son else c['s'])+d
    w, _, n = w.partition('#'); n = int(n or 1); L = [q for q in c['w'] if sade(q[0]).startswith(sade(w))]
    if len(L) < n: raise KeyError(f'{r}: {[q[0] for q in c["w"]]}')
    return L[n-1][2 if son else 1]+d
def video(t): return t+sum(s for d, s in DURMA if d < t-1e-6)
def hikaye(v):
    g = 0.
    for d, s in DURMA:
        if v < d+g: return v-g, None
        if v < d+g+s: return d, (v-d-g)/s
        g += s
    return v-g, None
VDUR = DUR+sum(s for _, s in DURMA)

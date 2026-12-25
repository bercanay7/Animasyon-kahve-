"""Filmin saati: cümle zamanları, davul vuruşları. Ses ve görüntü aynı listeden okur."""
import json, math, os
_z = json.load(open('/tmp/claude-0/s/168265060195/scratchpad/sahmeran/veri/zaman.json')); Z, W_, AN, B, V, EL, SOZ = [_z[k] for k in ('Z', 'W', 'AN', 'B', 'V', 'EL', 'SOZ')]; FPS = int(os.environ.get('FPS', 30))
g_ = lambda t: math.ceil(t/V-1e-6)*V
SUS, DON = AN['sus'], g_(AN['don']); BIT = math.floor(AN['bit']/V)*V; SON = round(BIT+.27, 2)                # son vuruş yarım kalır
def sz(i, soz, n=0, uc=0):
    """cümledeki sözcüğün zamanı (uc=1 bitişi)"""
    q = [w for w in W_[i] if w[0].lower().startswith(soz.lower())]; assert q, (i, soz); return q[n][1+uc]
def _davul():
    L = []; k = 0; atla = g_(Z['E02'][1]-.1)
    while k*V < SON:
        t = k*V; bolum = max((b for b in B if B[b] <= t+1e-6), key=lambda b: B[b]); m = k % 4; dugun = Z['G07'][0]-.2 <= t < B['H']+3.2 or bolum == 'J' and t > AN['kart']-.1
        if SUS-1e-6 <= t < DON-1e-6 or atla-1e-6 <= t < Z['E03'][0]-.05: k += 1; continue
        if m == 0: L.append((t, 'dum', 1.))
        elif m == 2: L.append((t, 'dum', .72)); 
        else: L.append((t, 'tek', .5))
        if m == 1 or m == 3 and k % 8 == 7: L.append((t+V/2, 'tek', .34))
        if dugun and m in (0, 2): L.append((t+V/2, 'tek', .5)); 
        if dugun and m == 1: L.append((t+V/2, 'dum', .8))
        k += 1
    if not any(abs(a-BIT) < .01 and b == 'dum' for a, b, _ in L): L = [q for q in L if q[0] < BIT-.01]+[(BIT, 'dum', 1.)]
    return sorted(q for q in L if q[0] <= BIT+.01)
KAZN = 15; KAZ0, KAZ1 = sz('B05', 'Eliyle')-.1, B['C']-.12
def kaz_t(i): return KAZ0+(KAZ1-KAZ0)*(i/KAZN)**(1/1.2)
DAVUL = _davul()
def nabiz(t, hiz=5.5):
    """son vuruşun camdaki titreşimi 0..1"""
    s = 0.
    for a, b, v in DAVUL:
        if a > t: break
        if t-a < 1.2: s = max(s, v*(1. if b == 'dum' else .35)*math.exp(-(t-a)*hiz))
    return s
if __name__ == '__main__': print(len(DAVUL), SUS, DON, BIT, SON, [q for q in DAVUL if abs(q[0]-Z['E02'][1]) < 5])

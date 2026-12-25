"""Filmin saati: ses ve görüntü aynı dosyadan okur."""
import json, os, math
_z = json.load(open('/tmp/claude-0/s/168265060195/scratchpad/kaval/veri/zaman.json')); Z, W_, AN, B, NOTA, SOZ = [_z[k] for k in ('Z', 'W', 'AN', 'B', 'NOTA', 'SOZ')]; SON = _z['D']; FPS = int(os.environ.get('FPS', 30))
def sz(i, soz, n=0, uc=0): q = [w for w in W_[i] if w[0].lower().startswith(soz.lower())]; assert q, (i, soz); return q[n][1+uc]
TUM = sorted(x for v in NOTA.values() for x in v)
def nota(t, hiz=3.2):
    """son notanın sönümü 0..1: sağ kenar her notada yanar"""
    s = 0.
    for a in TUM:
        if a > t: break
        if t-a < 1.6: s = max(s, min(1., (t-a)/.05)*math.exp(-max(0, t-a-.05)*hiz))
    return s

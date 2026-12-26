"""Filmin saati: ses ve görüntü aynı dosyadan okur."""
import json, os, math
SEH = os.environ.get('SEH', '/tmp/claude-0/s/591165240433/scratchpad/seh'); _z = json.load(open(SEH+'/veri/zaman.json')); Z, W_, AN, B, SOZ, KIM = [_z[k] for k in ('Z', 'W', 'AN', 'B', 'SOZ', 'KIM')]; SON = _z['D']; FPS = int(os.environ.get('FPS', 30))
def sz(i, soz, n=0, uc=0): q = [w for w in W_[i] if w[0].strip('"“”.,:;?!').lower().startswith(soz.lower())]; assert q, (i, soz); return q[n][1+uc]
def konus(t, kim='Ş'):
    """ağız açıklığı 0..1: o sesin sözcükleri sırasında"""
    for i, k in KIM.items():
        if k == kim and Z[i][0]-.1 <= t <= Z[i][1]+.1:
            for w in W_[i]:
                if w[1] <= t <= w[2]: u = (t-w[1])/max(.08, w[2]-w[1]); return (.22+.55*abs(math.sin(t*12.3+len(w[0]))))*min(1., u*5, (1-u)*5+.15)
    return 0.

"""Filmin saati: ses, müzik ve görüntü aynı dosyadan okur. Sahneler saniyeye değil cümlenin adına bağlanır."""
import json, os, math
MED = os.environ.get('MED', '/tmp/claude-0/s/591165240433/scratchpad/med'); _z = json.load(open(MED+'/veri/zaman.json')); Z, W_, AN, B, SOZ = [_z[k] for k in ('Z', 'W', 'AN', 'B', 'SOZ')]; SON = _z['D']; FPS = int(os.environ.get('FPS', 30))
def b(i, d=0.): return Z[i][0]+d          # cümlenin başı
def s(i, d=0.): return Z[i][1]+d          # cümlenin sonu
def sz(i, soz, n=0, uc=0): q = [w for w in W_[i] if w[0].strip('"“”.,:;?!').lower().startswith(soz.lower())]; assert q, (i, soz); return q[n][1+uc]

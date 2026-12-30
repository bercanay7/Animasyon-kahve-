"""Bölümlerin ortak malı: boyasız keten, çiğ kol, kare sarmalayıcı, bölüm sözleşmesi.
Sözleşme: her s_*.py şunları verir: T0() (bölümün başladığı an), sahne(t, S) -> (Bez ya da beş dizi, ışık, dalga), kare = kareci(sahne),
olay() -> [(t, 'ses adı', şiddet 0-1, süre)] (görüntüdeki her vuruşun sesi). Geçiş SONRAKİ bölümündür: bölümün son sahnesi bitişinden 2 sn sonrasına da çizilebilir."""
from kadro import *
import json, os
from saat import YER
import s_a
from s_a import yama_ciz
CIG = rgb('e2d3b0')
z_ = lambda i: Z[i][0]
s_ = lambda i: Z[i][1]
def kareci(f):
    def kare(t, S=1.):
        b, L, d = f(t, S)
        if L is None: return b                                                             # resim zaten ışıklanmış
        if 'esin' in L: q, v = L['esin']; r = tuple(m*(1-v)+n*v for m, n in zip(ruzgar(q, S, L['ruz']), ruzgar(t, S, L['ruz']))); return isikla(b, L, t, S, r if d is None else topla(r, d))      # esin: (başka saat, bu saate dönüş 0-1)
        return isikla(b, L, t, S, d if d is None else topla(ruzgar(t, S, L['ruz']), d))
    return kare
def cig_bez(b):
    """Boyasız, resimsiz keten: örtünün ve resmin altındaki zemin."""
    b.parca(tum(), CIG, 'keten', 0, 1, 0, kal=.8, dokuH=.7); r = _r(301)
    for i in range(5): y = 60+230*i+r.uniform(-20, 20); b.kivrim([(-100, y), (700, y+r.uniform(-24, 24)), (1300, y+r.uniform(-24, 24)), (2020, y+r.uniform(-20, 20))], 60, 5)
CIG_L = isik_((-.52, -.68, .56), (1.16, 1.04, .86), (.32, .32, .36), (.10, .08, .06), [], (700, 320, 1700, ((255, 236, 196), (240, 208, 158), (180, 140, 104)), (0, .5, 1), .34), 1.0, ruz=.4)
def savur(A, B, u, yon=1, dur=.36):
    """Kameranın hızla dönüşü: iki ışıklı kare yan yana, yatay bulanıkla kayar (kesme değil). yon 1: sağa döner."""
    A, B = np.asarray(A), np.asarray(B); w = A.shape[1]; e = u*u*(3-2*u); k = int(round(e*w)); v = 6*u*(1-u)/dur*w/60*.62
    o = np.concatenate([A[:, k:], B[:, :k]], 1) if yon > 0 else np.concatenate([B[:, w-k:], A[:, :w-k]], 1); return cv2.blur(o, (max(1, int(v)), 1), borderType=cv2.BORDER_REFLECT) if v > 2 else o
def cig_kol(b, P, w0=150, w1=104, h=40, els=2.6, a=None, tut=False, ten=rgb('dcae86'), ilmek=True):
    """Kimin olduğu yazılmamış kol: boyanmamış keten, kenarı teyelli. P: omuz, dirsek, bilek."""
    kol(b, P, w0, w1, CIG, 'keten', h, ten=ten, manset=kar(CIG, KAHVE, .35), els=els, tut=tut, a=a)
    if ilmek: Q = ornek(P, 40); b.dikis(yol(serit_kenar_(Q, np.linspace(w0, w1, 40)*.36)), rgb('8f7d58'), 16, 14, 4, .9); b.dikis(yol(serit_kenar_(Q, -np.linspace(w0, w1, 40)*.36)), rgb('8f7d58'), 16, 14, 4, .9)
def serit_kenar_(Q, w): Q = np.asarray(Q, float); d = np.gradient(Q, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; return Q+np.stack([-d[:, 1], d[:, 0]], 1)*np.broadcast_to(np.asarray(w, float), (len(Q),))[:, None]
def konus(t, a, b_, hiz=17.): return 0 if t < a or t > b_ else .16+.40*abs(math.sin(t*hiz)*math.sin(t*hiz*.37+1))
_ES = np.array(json.load(open(os.path.join(YER, 'eski_saat.json'))).get('ESKI') or [[0, 0], [1, 1]], float)
def kirp_goz(t, *A): return 1-.95*max([0]+[1-abs(t-q)/.08 for q in A]+[1-abs(t-q)/.08 for q in np.interp(A, _ES[:, 0], _ES[:, 1])])     # elle yazılmış kırpmalar v3 saatindedir, yeni saate kayar
def yol_nokta(P, u, n=200):
    """P eğrisinin u (0-1) yerindeki nokta ve açı."""
    Q = ornek(P, n); i = max(0., min(1., u))*(n-1); j = min(n-2, int(i)); q = Q[j]+(Q[j+1]-Q[j])*(i-j); d = Q[j+1]-Q[j]; return float(q[0]), float(q[1]), math.atan2(d[1], d[0])
__all__ = [n for n in globals() if not n.startswith('__')]

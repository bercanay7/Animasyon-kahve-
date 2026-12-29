"""K05: film gerçek bir şerittir ve geri sarılır: son kareden Kosova'ya. Orada o kelime, bu kez üstü açık, bir daha söylenir."""
from ortak import *
import kurgu
from s_k import ket, ARA
def T0(): return y0('K05')-2.0
_KRE = {}
def film_k(t, S, sakla=True):
    """Filmin kendi bitmiş karesi. Aradaki kareler durur ve saklanır."""
    import film
    k = (round(t*60), round(S, 4))
    if sakla and k in _KRE: return _KRE[k]
    e = YT[0]
    try: im = np.asarray(film.kare(t, S))
    finally: YT[0] = e
    if sakla:
        if len(_KRE) > 16: _KRE.pop(next(iter(_KRE)))
        _KRE[k] = im
    return im
def kareler():
    """Şerit: bugünden geriye. (an, saklanır mı)"""
    K = ykel; return [T0()-.03, y0('J11')+3.6, K('J12', 'para bastırdı')+1.2, K('I14', 'yanına')-.2, y0('H06')+2.5, y0('C08')+1.2, kos(T_v()-.6)]
def T_b(): return T0()+.35                                                               # şerit kımıldar
def T_v(): return ykel('K05', 'kelimeyi')-.55                                            # Kosova'ya varış
def kos(t):
    """Kosova sahnesinin saati: "Öldürdüler, dedim" ile orada söylenen aynı kelime üst üste gelir."""
    a, b = ykel('K05', 'Öldürdüler'), ykel('L01', 'öldürdüler'); u = t-a; return b+(u if u < .3 else .3+.17*(u-.3))      # sonra gölgenin önünde kalır
def x_(t):
    n = len(kareler())-1; u = ln(t, T_b(), T_v()); e = u*u*(3-2*u); return n*(e*.72+.28*u) if 0 < u < 1 else n*float(u >= 1)
def kare(t, S):
    if t >= T_v(): return film_k(kos(t), S, False)
    L = kareler(); X = x_(t); v = (x_(t+1/60)-x_(t-1/60))*30; w, h = int(round(W*S)), int(round(H*S)); g = int(round(ARA*S)); P = w+g; x0 = X*P; o = np.zeros((h, w, 3), np.float32)
    for i in range(int(X), min(len(L), int(X)+2)):
        a = int(round(x0-i*P))
        if -w < a < w: im = film_k(L[i], S); l, r = max(0, a), min(w, a+w); o[:, l:r] = im[:, l-a:r-a]
        a2 = a-g                                                                         # geçmiş solda durur: şerit sağa akar
        if -g < a2 < w and i < len(L)-1: k = ket(S, g, h); l, r = max(0, a2), min(w, a2+g); o[:, l:r] = k[:, l-a2:r-a2]
    bl = int(abs(v)*P/60*.5)
    if bl > 2: o = cv2.blur(o, (bl, 1), borderType=cv2.BORDER_REFLECT)
    return np.clip(o, 0, 255).astype(np.uint8)
def sahne(t, S): raise RuntimeError('n_geri yalnız kare verir')
def olay(): return [(T_b(), 'makara', T_v()-T_b())]

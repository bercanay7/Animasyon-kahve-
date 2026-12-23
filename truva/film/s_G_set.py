"""G sahnesinin seti: gerçek perspektifli kamera ve katmanlar. Sahne birimi = Z 0 düzleminde, cz=-1000 iken 1080p pikseli.
kamera c=(cx,cy,cz): cx,cy düzlemine dik bakar. Katman(ad, X, Y, Z, b, lx, ly): levhanın (lx,ly) noktası sahnenin (X,Y,Z)'sinde durur, b: levha birimi başına sahne birimi.
kat.kam(c) -> motorun (x,y,z) kamerası. bulanik(c, Z, odak, acik): mercek bulanıklığı (px, 1080p)."""
from motor import *
F0 = 1000.
class Katman:
    def __init__(s, X, Y, Z, b, lx, ly): s.X, s.Y, s.Z, s.b, s.lx, s.ly = X, Y, Z, b, lx, ly
    def s(s, c): return F0/max(1e-3, s.Z-c[2])
    def kam(s, c): q = s.s(c); return s.lx+(c[0]-s.X)/s.b, s.ly+(c[1]-s.Y)/s.b, s.b*q
    def var(s, c): return s.Z-c[2] > 60
    def geri(s, k):
        """motor kamerasından (bu katmanın kam'ı) sahne kamerasına"""
        q = k[2]/s.b; return (k[0]-s.lx)*s.b+s.X, (k[1]-s.ly)*s.b+s.Y, s.Z-F0/q
def yol3(t, L):
    """[(t, (cx,cy,cz)[, egri[, Zp]])]: Zp düzlemine göre logaritmik yaklaşma; o düzlemde bakılan nokta kaymaz"""
    if t <= L[0][0]: return L[0][1]
    for a, b in zip(L, L[1:]):
        if t <= b[0]:
            e = b[2] if len(b) > 2 else git; Zp = b[3] if len(b) > 3 else 0.; u = e((t-a[0])/max(1e-6, b[0]-a[0])); (x0, y0, c0), (x1, y1, c1) = a[1], b[1]; d0, d1 = Zp-c0, Zp-c1; d = d0*(d1/d0)**u; r = d0/d1; w = u if abs(r-1) < 1e-3 else (1-r**(-u))/(1-1/r); return x0+(x1-x0)*w, y0+(y1-y0)*w, Zp-d
    return L[-1][1]
def coc(c, Z, odak_, acik=14.): return min(34., acik*abs(F0/max(20., Z-c[2])-F0/max(20., odak_-c[2])))
def buzla(K, b):
    """bütün kareyi yumuşatır (uzak katmanlar için; küçük boyda hızlı)"""
    if b < .7: return K
    q = 1 if b*S < 2.2 else 2 if b*S < 6 else 4
    for i in (0, 1): k = K[i] if q == 1 else cv2.resize(K[i], (W//q, H//q), interpolation=cv2.INTER_AREA); k = cv2.GaussianBlur(k, (0, 0), b*S/q); K[i][:] = k if q == 1 else cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR)
    return K
# ---------- yerleşim
KRAL = Katman(500., 560., 0., 3.20, 912., 1905.); SIN = Katman(1660., 575., 0., 3.05, 1225., 1955.); AT = Katman(1090., 70., 900., 3.05, 1710., 2372.); ARKA = Katman(3700., 420., 3000., 4.4, 2560., 1640.)

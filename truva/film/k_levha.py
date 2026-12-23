"""Her uzaklıkta keskin levha: from k_levha import ciz; K = ciz('156v_z', kam)   (kam baskı birimiyle; 156v ve 156v_z ile denendi, sol üstü (0,0) olmayan levhalarda denenmedi)
Kadraj levhanın içindeyse levhanın kendisi; kenarı aşıyorsa çerçeveli hâli (c_AD), üstüne levhanın 4x keskin yüzeyi oturur.
Neden: motor.Levha.sec, kadraj levhayı aşınca en küçük düzeye düşüyor ve kare bulanıklaşıyor (156v'de z<1.80 ya da kenara yakın her kadraj). motor.py ortak olduğu için burada çözüldü."""
import os, numpy as np, cv2
from motor import levha, W, H, S, VERI, xx, yy, f32
from cerceve import X0, Y0, K as KC
def duzey_ciz(L, kam, kenar=cv2.BORDER_REPLICATE, **k):
    """levhayı ölçeğe uygun düzeyden çizer; kadraj levhanın dışına taşsa da düzey seçimi bozulmaz"""
    x, y, z = kam; z *= S; d = L.d; bx0, by0 = min(q[1] for q in d), min(q[2] for q in d); bx1, by1 = max(q[1]+q[3].shape[1]/q[0] for q in d), max(q[2]+q[3].shape[0]/q[0] for q in d)
    a, b, c, e = max(bx0, x-W/2/z), max(by0, y-H/2/z), min(bx1, x+W/2/z), min(by1, y+H/2/z); u = [q for q in d if q[1] <= a+1 and q[2] <= b+1 and c-1 <= q[1]+q[3].shape[1]/q[0] and e-1 <= q[2]+q[3].shape[0]/q[0]] or list(d); v = [q for q in u if q[0] >= z*.98]; q = min(v, key=lambda q: q[0]) if v else max(u, key=lambda q: q[0])
    L.d = [q]
    try: return L.ciz(kam, kenar=kenar, **k)
    finally: L.d = d
def ciz(ad, kam, **k):
    x, y, z = kam; P = levha(ad); q = P.d[-1]; pw, ph = round(q[3].shape[1]/q[0]), round(q[3].shape[0]/q[0]); pw, ph = max(pw, round(P.d[0][3].shape[1]/P.d[0][0])), max(ph, round(P.d[0][3].shape[0]/P.d[0][0])); hw, hh = 960/z, 540/z
    if (x-hw >= -.5 and x+hw <= pw+.5 and y-hh >= -.5 and y+hh <= ph+.5) or not os.path.exists(f'{VERI}/duzey/c_{ad}.json'): return duzey_ciz(P, kam, cv2.BORDER_REFLECT_101, **k)
    F, E = duzey_ciz(levha('c_'+ad), (X0+x*KC, Y0+y*KC, z/KC), **k)
    if z > 1.9:
        G, D = duzey_ciz(P, kam, cv2.BORDER_CONSTANT, **k); X, Y = (xx-W/2)/(z*S)+x, (yy-H/2)/(z*S)+y; d = np.minimum(np.minimum(X, pw-X), np.minimum(Y, ph-Y)); m = np.clip(d*z*S-1., 0, 1)[..., None]; g = (.35+.65*np.clip(d*KC/26., 0, 1)**.7)[..., None]; F = F*(1-m)+G*g*m; E = E*(1-m)+D*m if E is not None else None
    return F.astype(f32), E if E is None else E.astype(f32)

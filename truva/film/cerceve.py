"""Boyanan levhalara gerçek levhanın yaldızlı çerçevesini ve kadifesini giydirir (geniş plan için).
kur('164v') -> VERI/duzey/c_164v piramidi. Dünya birimi: gerçek levhanın birimi; resmin içi X=697+x*K, Y=693+y*K (K=2.383). nokta('164v',x,y) çevirir."""
import sys, json, numpy as np, cv2
from motor import levha, VERI, f32
from duzey import yaz
K = 3369/1412.; X0, Y0 = 697, 693
def nokta(x, y): return X0+x*K, Y0+y*K
def kur(ad):
    A = np.asarray(levha('levha').d[[q[0] for q in levha('levha').d].index(1)][3]); P = levha(ad); q1 = next(q for q in P.d if q[0] == 4)[3]; w, h = int(round(q1.shape[1]/4*K)), int(round(q1.shape[0]/4*K)); ic = cv2.resize(np.asarray(q1), (w, h), interpolation=cv2.INTER_AREA)
    iw, ih = 3718-697, 4062-693; dx, dy = w-iw, h-ih; S_ = A.astype(f32)
    def kir(M, eks, d, a=1500, g=70):                  # kenarı ortadan kısaltır ya da uzatır, ek yeri yumuşak
        if d == 0: return M
        n = M.shape[eks]; b = a-d; T = [slice(None)]*3; L, R = T.copy(), T.copy()
        if d < 0: L[eks] = slice(0, a); R[eks] = slice(b, n)
        else: L[eks] = slice(0, a); R[eks] = slice(a-d, n)
        L_, R_ = M[tuple(L)], M[tuple(R)]; o = np.concatenate([L_, R_], eks); u = np.linspace(0, 1, g, dtype=f32); u = u*u*(3-2*u); s = [1, 1, 1]; s[eks] = g; u = u.reshape(s); k = [slice(None)]*3; k[eks] = slice(a-g, a); r = [slice(None)]*3; r[eks] = slice((b if d < 0 else a-d)-g, (b if d < 0 else a-d)); o[tuple(k)] = o[tuple(k)]*(1-u)+M[tuple(r)]*u; return o
    C = kir(kir(S_, 1, dx), 0, dy, 2100); m = np.zeros(C.shape[:2], f32); m[Y0:Y0+h, X0:X0+w] = 1; I = np.zeros_like(C); I[Y0:Y0+h, X0:X0+w] = ic; g = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; ic_g = np.clip(cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)/26., 0, 1)[..., None]; I *= .35+.65*ic_g**.7; C = (C*(1-g)+I*g).astype(np.uint8); L = []; k = 1
    while min(C.shape[:2]) > 200: yaz('c_'+ad, C, k, 0, 0, L); C = cv2.resize(C, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k = k/2
    json.dump(L, open(f'{VERI}/duzey/c_{ad}.json', 'w'), indent=1); print(ad, 'resim', w, h, 'dış', L[0]['olcek'])
if __name__ == '__main__': [kur(a) for a in sys.argv[1:]]

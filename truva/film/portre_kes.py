"""Gerçek levhadan tam boy kesikler (4x): l_sinon, l_sinon_govde, l_sinon_bas, l_bekci, l_priamos(+govde,bas), l_laokoon(+govde,bas), l_laokoon_kol, l_laokoon_kol_bos.
Parlaklık levhanın 4x düzeyinden, renk kayması düzeltilmiş ham pikselden; kenar elle izlendi, dışına koyu mine çizgisi eklenir.
python portre_kes.py sinon|bekci|priamos|laokoon"""
import sys, time
from portre_boya import *
from portre_kur import seri
from motor import levha
O = f'{VERI}/portre_is/'
class Kesim:
    def __init__(s, x0, y0, x1, y1, k=4):
        s.T = T = Tuval(x0, y0, x1, y1, k); s.k = k; A = [q for q in levha().d if q[0] == 4][0]; q = np.ascontiguousarray(A[3][(y0-A[2])*4:(y1-A[2])*4, (x0-A[1])*4:(x1-A[1])*4]).astype(f32)/255
        if k != 4: q = cv2.resize(q, (T.w, T.h), interpolation=cv2.INTER_CUBIC)
        h = ham(x0, y0, x1, y1, k, .5, 1.0); w = R(.114, .587, .299); YA, YH = q @ w, h @ w; Y = YA*.80+YH*.20; C = h-YH[..., None]; s.U = np.clip(Y[..., None]+bula(C, .6*k)*1.04, 0, 1); s.H = h; yy, xx = np.mgrid[0:T.h, 0:T.w].astype(f32); s.X, s.Y = xx/k+x0, yy/k+y0; s.kn = gurultu(T.h, T.w, 9*k, 77)
    def m(s, *P): return np.maximum.reduce([s.T.maske(q) for q in P])
    def genis(s, m, r): d = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5)/s.k; return yum(r*(1+.22*s.kn)-d, -.18, .18)
    def parca(s, ad, m, mil, renk=None, cizgi=1.9, ek=None, tohum=5):
        """m: figür maskesi; renk: hazır renk alanı (yoksa levha); cizgi: dış çizgi kalınlığı (birim)"""
        U = s.U if renk is None else renk; C = bolge_rengi(U, m, s.k, .9, 2.); D = np.zeros_like(C)+R(.095, .070, .080); D *= (1+.10*gurultu(s.T.h, s.T.w, 5*s.k, tohum))[..., None]; q = m[..., None]; C = D*(1-q)+C*q; C = mine_dokusu(C, s.k, tohum, .42, .35, .25); A = s.genis(m, cizgi); yaz_parca(ad, s.T, mil, ek, C=C, A=A); return C, A
    def doldur(s, m, ust=None, hedef=None, tohum=3, ton=1.):
        """m maskesindeki yeri çevresinin rengiyle ve dokusuyla kapatır (el, ip silme)"""
        W_ = 1-np.clip(bula((m > .02).astype(f32), 1.2*s.k)*2, 0, 1) if hedef is None else hedef; o = 0; a = 0
        for q, p in ((3, 1.), (9, .03), (26, .0008)): w_ = bula(W_, q*s.k); o = o+bula(s.U*W_[..., None], q*s.k)*p; a = a+w_*p
        n = gurultu(s.T.h, s.T.w, 1.5*s.k/4, tohum)*.10+gurultu(s.T.h, s.T.w, 5*s.k/4, tohum+1)*.08; F = np.clip(o/np.maximum(a, 1e-6)[..., None]*ton*(1+n)[..., None], 0, 1); q = m[..., None]; s.U = s.U*(1-q)+F*q; return F
from portre_sekil import *
def goster(adlar, o, zemin=(200, 40, 120), w=1500):
    """kesikleri mor zeminde ve gerçek levhanın üstünde yan yana"""
    T = []
    for a in adlar: i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(f32); al = i[..., 3:]/255; q = i[..., :3]*al+R(*zemin)*(1-al); T.append(q)
    h = max(q.shape[0] for q in T); T = [np.vstack([q, np.zeros((h-q.shape[0], q.shape[1], 3), f32)+R(*zemin)]) for q in T]; q = np.hstack(T); f = min(1, w/q.shape[1], 1700/q.shape[0]); cv2.imwrite(o, cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA), [1, 92]); print(o, f'{f:.2f}')
def sinon():
    S = Kesim(1068, 1852, 1428, 2716); T = S.T; ip = S.m(EL_BEKCI, IP_BEKCI); ip = bula((cv2.dilate(ip, np.ones((9, 9), np.uint8)) > .3).astype(f32), 1.2); S.doldur(ip); kol = S.m(SN_KOLBOS); bas = S.m(SN_YUZ, SN_SAC); gov = S.m(SN_PELERIN, SN_KOLLAR, SN_ETEK, SN_BACAK1, SN_BACAK2, SN_BOYUN); tum = np.maximum(gov, bas)
    S.parca('l_sinon', tum, (1262, 2690)); S.parca('l_sinon_bas', bas, (1256, 2008))
    # başsız gövde: başın kapattığı yer pelerin rengiyle, boyun mine beyazıyla tamamlanır
    U0 = S.U.copy(); acik = np.clip(bas*S.m(SN_PELERIN, SN_BOYUN)*1.0+0, 0, 1); hed = S.m(SN_PELERIN)*(1-np.clip(bula(np.maximum(bas, S.m(SN_BOYUN)), 6)*2.2, 0, 1)); S.doldur(bula(np.clip(np.maximum(bas, S.m(SN_BOYUN)), 0, 1), 1.), hedef=hed); mb = S.m(SN_BOYUN); CB = R(.56, .515, .55)*(1-.42*yum(S.Y-(2009-(S.X-1212)*.42), 9, -5))[..., None]*(1+.03*gurultu(T.h, T.w, 3, 9))[..., None]; S.U = S.U*(1-mb[..., None])+CB*mb[..., None]; S.parca('l_sinon_govde', gov, (1262, 2690))
if __name__ == '__main__':
    t = time.time(); dict(sinon=sinon)[sys.argv[1]](); print(round(time.time()-t), 'sn')

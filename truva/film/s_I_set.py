"""Eşik kümesinin arka planı: solda surun dışı (levhanın göğü, uzak kıyı, denizi, çiçekli kırı), sağda kapının içi (164v'nin evleri, kaldırım). Dikişler tepe çizgisine, duvar kenarına ve kaldırım taşına oturur.
  python s_I_set.py kur      -> VERI/duzey/sI_esik.json (Levha: levha('sI_esik')). E dünyası: yer çizgisi y=0, eşiğin sol ağzı x=-59."""
import sys, os, json, math, numpy as np, cv2
from motor import *
X0, Y0, X1, Y1, K0 = -960., -700., 920., 216., 3; XL = -720.      # XL: levhanın sol kenarı; daha solu aynadaki devamı
def al(ad, sx, sy, ox, oy, px, py, kutu, kir=None):
    """levhanın bir parçasını E tuvaline taşır: E = o + (p-p0)*s. kutu: E'de doldurulacak yer. Döner: (renk, ek)"""
    L = levha(ad); w, h = int((kutu[2]-kutu[0])*K0), int((kutu[3]-kutu[1])*K0); z = K0/max(sx, sy); d = min([q for q in L.d if q[0] >= z*.98] or L.d[:1], key=lambda q: q[0]); k, lx, ly, A, B = d
    ex = np.arange(w)/K0+kutu[0]; ey = np.arange(h)/K0+kutu[1]; mx = ((ex-ox)/sx+px-lx)*k; my = ((ey-oy)/sy+py-ly)*k; mx = mx if kir is None else np.abs(mx-(kir[0]-lx)*k)+(kir[0]-lx)*k; my = my if kir is None else np.abs(my-(kir[1]-ly)*k)+(kir[1]-ly)*k; a0, a1 = int(max(0, my.min()-4)), int(min(A.shape[0], my.max()+5)); b0, b1 = int(max(0, mx.min()-4)), int(min(A.shape[1], mx.max()+5)); MX, MY = np.meshgrid((mx-b0).astype(f32), (my-a0).astype(f32)); f = lambda Q: cv2.remap(np.ascontiguousarray(Q[a0:a1, b0:b1]), MX, MY, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101); return f(A), f(B)
def kur():
    W_, H_ = int((X1-X0)*K0), int((Y1-Y0)*K0); C = np.zeros((H_, W_, 3), np.uint8); E = np.zeros_like(C)+np.array((0, 128, 128), np.uint8)
    def yaz(q, kutu, m=None, ton=None):
        r, e = q; y, x = int(round((kutu[1]-Y0)*K0)), int(round((kutu[0]-X0)*K0)); h, w = r.shape[:2]; c, g = C[y:y+h, x:x+w], E[y:y+h, x:x+w]
        if ton is not None: r = np.clip(r.astype(f32)*np.asarray(ton, f32), 0, 255).astype(np.uint8)
        if m is None: c[:] = r; g[:] = e
        else: m = m[..., None]; c[:] = (c*(1-m)+r*m+.5).astype(np.uint8); g[:] = (g*(1-m)+e*m+.5).astype(np.uint8)
    def pol(P, kutu, tuy=.6): m = np.zeros((int((kutu[3]-kutu[1])*K0), int((kutu[2]-kutu[0])*K0)), np.uint8); cv2.fillPoly(m, [np.round((np.asarray(P, float)-kutu[:2])*K0*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32)/255, (0, 0), tuy*K0)
    # dış: gök, uzak kıyı, deniz
    k = (X0, Y0, 156., -120.); yaz(al('levha_z', .78, .78, XL, -300., 712., 1190., k, (712, 712)), k); k2 = (X0, Y0, -690., -120.); m = 1-np.clip((np.arange(int((k2[2]-k2[0])*K0))/K0+k2[0]+760)/62., 0, 1); yaz(al('levha_z', .78, .78, -690., -300., 1560., 1186., k2, (712, 712)), k2, np.tile((m*m*(3-2*m)).astype(f32), (int((k2[3]-k2[1])*K0), 1)))          # solda göğün başka bir parçası: aynadaki eşi yan yana durmasın
    d = C[int((-303-Y0)*K0):int((-120-Y0)*K0), :int((156-X0)*K0)]; d[:] = np.clip(d.astype(f32)*np.array((.72, .56, .50), f32), 0, 255).astype(np.uint8)          # deniz akşama döner: beyaz at önünde ayrılsın
    # iç: evler; sol kenarı gerçek kule ve çatı çizgisi, dibi kırın ardında
    s = 1.12; ix, iy = lambda p: 118+(p-505)*s, lambda p: -105+(p-560)*s; k = (-30., Y0, 590., -90.); D = [(527, -20), (527, 160), (503, 160.5), (446, 160), (437, 173), (408, 236), (412, 250), (418, 262), (405, 300), (397, 368), (396, 455), (392, 600), (392, 640), (960, 640), (960, -20)]; yaz(al('164v_z', s, s, 118., -105., 505., 560., k), k, pol([(ix(a), iy(b)) for a, b in D], k, .3)); k = (578., Y0, X1, -90.); yaz(al('164v_z', s, s, 578., -105., 0., 560., k), k)
    # kır: kendi tepe çizgisiyle denizin önüne biner
    s = .55; fx, fy = lambda p: XL+(p-700)*s, lambda p: -196+(p-1860)*s; T = [(262, 1836), (330, 1800), (420, 1772), (560, 1758), (690, 1766), (760, 1767), (820, 1770), (880, 1786), (940, 1820), (1000, 1868), (1060, 1892), (1120, 1926), (1180, 1948), (1230, 1950), (1290, 1936), (1360, 1908), (1420, 1884), (1480, 1862), (1530, 1862), (1590, 1888), (1650, 1914), (1720, 1926), (1790, 1922), (1850, 1896), (1910, 1862), (1970, 1826), (2030, 1800), (2160, 1790)]; k = (X0, -262., 90., Y1); P = [(fx(a), fy(b)+1.) for a, b in T]+[(90, Y1+5), (X0-5, Y1+5)]; yaz(al('levha_z', s, s, XL, -196., 712., 1860., k, (712, 712)), k, pol(P, k, .35))
    e = np.array([(fx(a), fy(b)) for a, b in T]); e = egri(e, 300); q = ((e-(X0, Y0))*K0*16).astype(np.int32); cv2.polylines(C, [q], False, (26, 22, 24), int(1.9*K0), cv2.LINE_AA, 4); cv2.polylines(C, [q+np.int32((0, int(2.4*K0*16)))], False, (60, 118, 150), int(.8*K0), cv2.LINE_AA, 4)
    x = int((578-X0)*K0); g = np.clip(1-np.abs(np.arange(W_)-x)/(9.*K0), 0, 1)**1.5*.75; h9 = int((-90-Y0)*K0); C[:h9] = (C[:h9]*(1-g[None, :, None])).astype(np.uint8)          # iki evin arası: gölge
    # kaldırım
    p = cv2.imread(f'{KLASOR}/sI_sokak.png', -1); j = json.load(open(f'{KLASOR}/sI_sokak.json')); kk = j['olcek']; n = cv2.resize(p, None, fx=K0/kk, fy=K0/kk, interpolation=cv2.INTER_AREA if K0 < kk else cv2.INTER_CUBIC); y, x = int(round((j['y0']-Y0)*K0)), int(round((j['x0']-X0)*K0)); h, w = min(n.shape[0], H_-y), min(n.shape[1], W_-x); n = n[:h, :w]; a = n[..., 3:].astype(f32)/255; c = C[y:y+h, x:x+w]; c[:] = (c*(1-a)+n[..., :3]*a+.5).astype(np.uint8); g = E[y:y+h, x:x+w]; g[:] = (g*(1-a)+ekle_hesapla(n[..., :3])*a+.5).astype(np.uint8)
    # evlerin dibi karanlıkta kaldırıma oturur; sağ uç geceye doğru koyulur
    Yb = np.arange(H_)/K0+Y0; Xb = np.arange(W_)/K0+X0; ic = 1/(1+np.exp(-(Xb-92)/7.)); dip = np.exp(-((Yb+106)/26.)**2)*.62*(Yb < -60)+np.exp(-np.clip(Yb+104, 0, None)/16.)*.5*(Yb >= -104); C[:] = np.clip(C*(1-(dip[:, None]*ic[None]))[..., None]*(1-.22*ic)[None, :, None], 0, 255).astype(np.uint8)
    J = []; k = K0; R, G = C, E
    while k >= .3:
        for no, q in enumerate((R, G)): np.save(f"{VERI}/duzey/sI_esik_{'renk' if no == 0 else 'ek'}_{len(J)}.npy", q)
        J.append(dict(olcek=k, x0=X0, y0=Y0, renk=f'sI_esik_renk_{len(J)}.npy', ek=f'sI_esik_ek_{len(J)}.npy')); R, G = [cv2.resize(q, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for q in (R, G)]; k = k/2
    json.dump(J, open(f'{VERI}/duzey/sI_esik.json', 'w')); return C
if __name__ == '__main__': c = kur(); cv2.imwrite(sys.argv[2] if len(sys.argv) > 2 else f'{VERI}/tur2/_set.jpg', cv2.resize(c, (1640, 916), interpolation=cv2.INTER_AREA), [1, 90])

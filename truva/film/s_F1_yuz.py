"""F07: genç adamın portresi altın çizgiyle (parca/sF1_yuz: gözler yerde, sF1_yuz2: gözler yukarıda, sF1_yuz_govde). python s_F1_yuz.py
p_sinon_* (portre.py) boyanır, siyah çizgisi altına, gölgesi gravür taramasına çevrilir; saçın altını aynen kalır. Koordinat levhanınki: portre.sinon ile üst üste oturur."""
import cv2, json, math, numpy as np
import portre as P
from motor import parca, KLASOR, f32
from masal_arac import renklendir, gurultu, sg
K_ = 6.
def boyali(ad, yuz=None):
    p = parca(ad); k, R, E = p.d[0]; R, E = R.astype(f32), E.astype(f32)
    if yuz: yuz(R, E, p, k)
    return p, k, np.clip(R[..., :3]/np.maximum(R[..., 3:], 1)*1., 0, 1), R[..., 3]/255
def altin(ad, cikti, yuz=None, mil=(1256, 2008), tara=1., kes=None):
    p, k, C, A = boyali(ad, yuz); h, w = A.shape; q = (C*255).astype(np.uint8); L = C @ np.array([.114, .587, .299], f32); hsv = cv2.cvtColor(q, cv2.COLOR_BGR2HSV).astype(f32); s = hsv[..., 1]/255; yy, xx = np.mgrid[0:h, 0:w].astype(f32)
    au = np.clip(1-np.abs(hsv[..., 0]-21)/9, 0, 1)*np.clip((s-.36)/.18, 0, 1)*np.clip((L-.20)/.22, 0, 1)*(A > .5)               # altın sürülmüş yer
    ten = ((L > .40) & (s < .30) & (A > .6)).astype(np.uint8); ten = cv2.morphologyEx(ten, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); ten = cv2.morphologyEx(ten, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    n, lb, st, _ = cv2.connectedComponentsWithStats(ten)
    if n > 1: ten = (lb == 1+int(np.argmax(st[1:, 4]))).astype(np.uint8)
    kn, _ = cv2.findContours(ten, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(ten, kn, -1, 1, -1)                    # dudak ve göz boşluğu yüzün içinde kalsın
    tg = cv2.GaussianBlur(cv2.dilate(ten, np.ones((9, 9))).astype(f32), (0, 0), 2)
    g = cv2.GaussianBlur(L, (0, 0), 1.2); bh = cv2.morphologyEx(g, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))-g; ciz = np.clip((bh-.13)/.16, 0, 1)*tg                       # yüzün çizgileri
    y = cv2.GaussianBlur(L, (0, 0), 9); u = (xx*.36+yy*1.)/8.6+gurultu(h, w, 260, 4)*1.3; v = (xx*1.-yy*.42)/9.4+gurultu(h, w, 260, 9)*1.2; ko = np.clip((.70-y)/.34, 0, 1)*(1-.75*np.clip((s-.18)/.14, 0, 1)); f = lambda a, kl: np.clip((np.cos(2*math.pi*a)-(1-2*kl))*2.2+.5, 0, 1)*np.clip((kl-.02)/.06, 0, 1)       # gölge taraması: koyuldukça çizgi kalınlaşır, sonra ikinci yön
    ic = cv2.distanceTransform((ten > 0).astype(np.uint8), cv2.DIST_L2, 5); tr = np.maximum(f(u, .46*ko), f(v, .44*np.clip(ko*1.8-.85, 0, 1)))*np.clip(ic/10, 0, 1)*(ten > 0)*tara
    M = cv2.morphologyEx((A > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))); d = cv2.distanceTransform(M, cv2.DIST_L2, 5); dis = np.clip(1.4-np.abs(d-6)/4.4, 0, 1)
    al = np.maximum.reduce([np.clip(au*1.25, 0, 1)*np.clip((L-.16)/.30, 0, 1), ciz, tr*.86, dis*.96]); al = al*np.clip(A*1.6-.3, 0, 1)
    if kes: al = al*kes(xx/k+p.x0, yy/k+p.y0)
    r = K_/k; al = cv2.resize(cv2.GaussianBlur(al, (0, 0), .5/r), None, fx=r, fy=r, interpolation=cv2.INTER_AREA); isil = cv2.resize(np.clip(.52+.75*L, .5, 1.06), (al.shape[1], al.shape[0]), interpolation=cv2.INTER_AREA); C2 = renklendir(al, K_/2.2, 3, .20, isil); o = np.round(al*32)/32; o[al < .04] = 0; C2[o == 0] = (87, 184, 245); cv2.imwrite(f'{KLASOR}/{cikti}.png', np.dstack([C2, (np.clip(o, 0, 1)*255+.5).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 9])
    m = cv2.resize(M.astype(f32), (al.shape[1]//2, al.shape[0]//2), interpolation=cv2.INTER_AREA); m = m if kes is None else m*cv2.resize(kes(xx/k+p.x0, yy/k+p.y0), (m.shape[1], m.shape[0])); cv2.imwrite(f'{KLASOR}/{cikti}_ort.png', (m*255).astype(np.uint8)); json.dump(dict(olcek=K_, x0=p.x0, y0=p.y0, mil=list(mil), giris=[1187, 1981], cikis=[1300, 1880], kaynak='p_sinon (Cleveland 1974.40, CC0)'), open(f'{KLASOR}/{cikti}.json', 'w')); print(cikti, al.shape)
if __name__ == '__main__':
    altin('p_sinon_bas', 'sF1_yuz', P.yuz_sinon((-.35, 1.), .72, 0., 0., 0., 1.)); altin('p_sinon_bas', 'sF1_yuz2', P.yuz_sinon((-.55, -1.), 0., .12, 0., 0., 1.)); altin('p_sinon_govde', 'sF1_yuz_govde', None, tara=.8)

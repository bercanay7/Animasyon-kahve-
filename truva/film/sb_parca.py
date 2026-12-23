"""Kesik yapan ortak araç: çizgi tuvali + bölgeler -> mine -> kenarı siyah zeminli RGBA parça (../parca/AD.png + json)."""
import os, json, numpy as np, cv2
from boya import etiketle
from motor import KLASOR, VERI
import sb_mine as sm
f32 = np.float32
def yumusak(m, s): return np.clip((cv2.GaussianBlur(m.astype(f32), (0, 0), s)-.5)*2.4+.5, 0, 1)
def sdf(m): return cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5)-cv2.distanceTransform(1-m.astype(np.uint8), cv2.DIST_L2, 5)
def yaz(ad, im, al, x0, y0, mil, olcek=4, **ek):
    """im: BGR uint8, al: 0..1. Boş kenarı kırpar, saydam yerin rengini komşusundan doldurur (kenarda açık saçak kalmasın)"""
    os.makedirs(KLASOR, exist_ok=True); ys, xs = np.where(al > .004); p = 3; a, b, c, d = max(0, xs.min()-p), max(0, ys.min()-p), min(al.shape[1], xs.max()+p+1), min(al.shape[0], ys.max()+p+1); im, al = im[b:d, a:c], al[b:d, a:c]; cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([im, (np.clip(al, 0, 1)*255+.5).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 7]); j = dict(olcek=olcek, x0=float(x0+a/olcek), y0=float(y0+b/olcek), mil=[float(mil[0]), float(mil[1])], **ek); json.dump(j, open(f'{KLASOR}/{ad}.json', 'w')); print(ad, im.shape[1], 'x', im.shape[0], j); return j
def ince(E, B):                                         # "kati" bölgeler havza ayrımında taşmaz: ip, basamak, pencere aynen çizildiği kadar kalır
    ham = np.zeros_like(E)
    for i, b in enumerate(B): cv2.fillPoly(ham, [np.round(np.array(b['cokgen'], f32)*2).astype(np.int32)], i+1)
    K = np.isin(np.arange(len(B)+1), [i+1 for i, b in enumerate(B) if b.get('kati')]); m = K[E] & (ham != E); E = np.where(m, ham, E); return np.where(K[ham], ham, E)
def parca_yap(ad, L4, B, x0, y0, mil, figler=None, dis=3.4, siy=None, tohum=1, kor=None, leke=None, ek=None, olcek=4, yum=2.6, kay0=(0., 0.), **kw):
    """L4: 4x çizgi kesiti (sol üstü x0,y0 birim). B: bölgeler (baskı birimi). figler: kesiğe giren bölge adları (None: hepsi). dis: siyah zeminin dışa payı (px). olcek: 4 değilse tuval birimi baskı biriminin 4/olcek'idir, kay0: tuvalin baskıdaki yeri"""
    kay = lambda q: [(v[0]-x0, v[1]-y0, *v[2:]) for v in q] if q else None; Bk = [dict(b, cokgen=[[p[0]-x0, p[1]-y0] for p in b['cokgen']]) for b in B]; E = ince(etiketle(ad, Bk, L4), Bk); O = sm.mine(L4, E, Bk, 'kum', tohum=tohum, kor=kay(kor), leke=kay(leke), **kw); I = [i+1 for i, b in enumerate(B) if figler is None or b['ad'] in figler]; m = np.isin(E, I).astype(f32); m = cv2.resize(m, (L4.shape[1], L4.shape[0]), interpolation=cv2.INTER_LINEAR)
    d = np.clip(1-L4.astype(f32)/255, 0, 1); ic = yumusak(m, max(2.2, yum*.8)); s = sdf(cv2.GaussianBlur(m, (0, 0), yum) > .5); s = cv2.GaussianBlur(np.clip(s, -24, 24), (0, 0), yum); al = np.clip((s+dis)/1.3+.5, 0, 1); S = (sm.SIY if siy is None else np.array(siy, f32))*255; o = O.astype(f32)*ic[..., None]+S*(1-ic[..., None])
    if ek is not None: o, al = ek(o, al, s)
    yaz(ad, np.clip(o, 0, 255).astype(np.uint8), al, x0*4/olcek+kay0[0], y0*4/olcek+kay0[1], mil, olcek); return o, al, E
def mor(ad, o, w=1100, zemin=(120, 40, 200)):           # düz mor zeminde tam boy denetim
    i = cv2.imread(f'{KLASOR}/{ad}.png', -1).astype(f32); f = min(1.6, w/max(i.shape[:2])); r = i[..., :3]*(i[..., 3:]/255); a = i[..., 3]/255; q = cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC; r, a = cv2.resize(r, None, fx=f, fy=f, interpolation=q), cv2.resize(a, None, fx=f, fy=f, interpolation=q)[..., None]; cv2.imwrite(f'{VERI}/sb/{o}', np.clip(r+np.array(zemin, f32)*(1-a), 0, 255), [1, 92]); print(o, r.shape)

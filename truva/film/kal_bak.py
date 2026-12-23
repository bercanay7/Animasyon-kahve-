"""Kesik denetimi: python kal_bak.py cikti.jpg 13 15 ... [--b 900] : gövde | birleşik | baş +12° | baş -12° | baş ters"""
import sys, math
from kal_arac import *
def oku(ad): i = cv2.imread(f'{KLASOR}/{ad}.png', -1); return i, json.load(open(f'{KLASOR}/{ad}.json'))
def koy2(T, ad, z, ox, oy, rot=0., ayna=False, mil=None, yer=None):
    """T üstüne: dünya (ox,oy) sol üst, z px/birim"""
    i, j = oku(ad); k = j['olcek']; f = z/k; im = i[..., :3].astype(f32); a = i[..., 3:].astype(f32)/255; p = np.dstack([im*a, a*255])
    if f < .7: s = max(f, .02); p = cv2.resize(p, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); f = f/s; k = k*s
    m = mil or j['mil']; y = yer or m; c, n = math.cos(rot), math.sin(rot); sx = -1 if ayna else 1; mx, my = (m[0]-j['x0'])*k, (m[1]-j['y0'])*k; M = np.array([[f*c*sx, -f*n, 0], [f*n*sx, f*c, 0]], f32); M[:, 2] = np.array([(y[0]-ox)*z, (y[1]-oy)*z])-M[:, :2] @ (mx, my)
    q = cv2.warpAffine(p, M, (T.shape[1], T.shape[0]), flags=cv2.INTER_LINEAR if f <= 1.1 else cv2.INTER_CUBIC); T[:] = T*(1-q[..., 3:]/255)+q[..., :3]
def kisi_tabaka(o, nolar, b=900, zemin=(120, 40, 200), on='l_kisi_', acilar=(0, .22, -.22)):
    S = []
    for n in nolar:
        g, j = oku(on+n); bs = os.path.exists(f'{KLASOR}/{on}{n}_bas.png'); x0, y0 = j['x0'], j['y0']; x1, y1 = x0+g.shape[1]/j['olcek'], y0+g.shape[0]/j['olcek']
        if bs: h, q = oku(on+n+'_bas'); x0, y0 = min(x0, q['x0']), min(y0, q['y0']); x1, y1 = max(x1, q['x0']+h.shape[1]/q['olcek']), max(y1, q['y0']+h.shape[0]/q['olcek'])
        x0 -= 14; y0 -= 14; x1 += 14; y1 += 14; z = b/(y1-y0); w = int((x1-x0)*z); L = []
        for kip in (['g']+[('b', a) for a in acilar]+['t'] if bs else ['g']):
            T = np.zeros((b, w, 3), f32)+np.array(zemin, f32); koy2(T, on+n, z, x0, y0)
            if kip == 't': koy2(T, on+n+'_bas', z, x0, y0, ayna=True)
            elif kip != 'g': koy2(T, on+n+'_bas', z, x0, y0, rot=kip[1])
            L.append(T)
        U = np.ascontiguousarray(np.clip(np.hstack(L), 0, 255).astype(np.uint8)); cv2.putText(U, n, (6, 34), 0, 1.1, (255, 255, 255), 2); S.append(U)
    cv2.imwrite(o if '/' in o else f'{CIK}/{o}', np.hstack(S), [1, 88]); print([s.shape for s in S])
def parca_tabaka(o, adlar, b=520, sut=6, zemin=(200, 40, 120), zeminler=None):
    """parçaları kutuya sığdırıp düz mor zeminde gösterir"""
    S = []
    for n in adlar:
        i, j = oku(n); z = (b-24)/max(i.shape[:2]); im = np.dstack([i[..., :3].astype(f32)*(i[..., 3:].astype(f32)/255), i[..., 3].astype(f32)]); q = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC); T = np.zeros((b, b, 3), f32)+np.array(zemin, f32); h, w = q.shape[:2]; y, x = 4, (b-w)//2; T[y:y+h, x:x+w] = T[y:y+h, x:x+w]*(1-q[..., 3:]/255)+q[..., :3]; T = np.ascontiguousarray(np.clip(T, 0, 255).astype(np.uint8)); cv2.putText(T, n, (6, b-7), 0, .55, (255, 255, 255), 2); S.append(T)
    sut = min(sut, len(S))
    while len(S) % sut: S.append(np.zeros((b, b, 3), np.uint8))
    cv2.imwrite(o if '/' in o else f'{CIK}/{o}', np.vstack([np.hstack(S[i:i+sut]) for i in range(0, len(S), sut)]), [1, 88])
if __name__ == '__main__':
    a = sys.argv[1:]; b = 900
    if '--b' in a: i = a.index('--b'); b = int(a[i+1]); a = a[:i]+a[i+2:]
    if a[1].startswith(('l_', 'x_')): parca_tabaka(a[0], a[1:], b)
    else: kisi_tabaka(a[0], a[1:], b)

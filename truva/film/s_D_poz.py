"""Rahibin pozları ve pişirmesi: her hareket anahtar pozlardan geçer, aradaki kareler baştan boyanır (s_D_3b).
python s_D_poz.py bak kos fren ... -o x.jpg      küçük pafta (yazmaz)
python s_D_poz.py yap kos fren ...               ../parca/sD_c_AD_NN.png + sD_c_AD.json"""
import cv2, json, math, sys, os, time, numpy as np
from s_D_3b import *
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca'); ss1 = lambda x, a, b: float(ss(np.float64(x), a, b)); pi = math.pi
# ---------- koşu: 16 çizim iki adım; ayak yerdeyken gövde kadar geri gider (kaymaz)
AD, YERDE, DON = 158., .25, 16
def ayak(q):
    if q < YERDE: u = q/YERDE; return AD*(1-2*u), 30+50*ss1(u, .58, 1), .40*(1-ss1(u, 0, .28))-.80*ss1(u, .55, 1)
    u = (q-YERDE)/(1-YERDE); f = -AD-34*math.sin(pi*min(u/.34, 1))+2*AD*ss1(u, .06, .93)+26*math.exp(-((u-.86)/.09)**2); h = 80+150*math.exp(-((u-.30)/.20)**2)+92*math.exp(-((u-.64)/.18)**2); return f, 30+(h-30)*(1-ss1(u, .80, 1)), -.80-.60*math.exp(-((u-.24)/.2)**2)+(.80+.40)*ss1(u, .42, .95)
def kos(p):
    fS, hS, bS = ayak(p % 1); fG, hG, bG = ayak((p+.5) % 1); b = -math.cos(4*pi*(p-.135)); c = math.cos(2*pi*p)
    return dict(pel=(4*math.sin(4*pi*p), 7*math.sin(2*pi*(p-.135)), 316+17*b), egil=.27+.03*b, yana=.03*c, burk=-.24*c, ayakS=(fS, 34, hS), ayakG=(fG, -34, hG), burunS=bS, burunG=bG, elG=(92+66*c, -66, -84+22*abs(c)), dirG=(-.9, -.6, -.4), ruz=(-92-10*b, 10*c), dal=8., faz=2*pi*2*p, tutam=(.62, 118+8*b, 0), omG=6*c, omS=-6*c, sapG=pi*1.03)
def ara(L, t):
    """anahtar pozlar arası: her sayı kendi yolundan (Catmull) geçer"""
    T = [q[0] for q in L]; i = int(np.clip(np.searchsorted(T, t, 'right')-1, 0, len(L)-2)); a, b = L[i], L[i+1]; u = float(np.clip((t-a[0])/(b[0]-a[0]), 0, 1)); u = b[2](u) if len(b) > 2 else u*u*(3-2*u); o = {}
    for k in set(a[1]) | set(b[1]):
        x, y = a[1].get(k, DUR.get(k)), b[1].get(k, DUR.get(k)); x, y = (y if x is None else x), (x if y is None else y)
        o[k] = tuple(np.add(np.asarray(x, float), (np.asarray(y, float)-np.asarray(x, float))*u)) if isinstance(x, tuple) else x+(y-x)*u if isinstance(x, (int, float)) and not isinstance(x, bool) else (x if u < .5 else y)
    return o
gir2, cik2, duz2 = (lambda u: u*u), (lambda u: 1-(1-u)**2), (lambda u: u)
# ---------- duruş: mızrak sağ elinde dik, sol eli yanda
SAP_DIK = pi*1.51
DURUS = dict(pel=(0, 0, 320), egil=.05, ayakS=(34, 54, 30), ayakG=(-44, -50, 30), elS=(40, 74, -196), dirS=(-1, .5, -.2), elG=(118, -52, -62), dirG=(-.6, -.6, -.8), sapG=SAP_DIK)
H = {}
H['kos'] = dict(yaw=62, k=1.4, kutu=(-330, -740, 330, 110), uz=1700, elS='yumruk', L=[(i/DON, kos(i/DON)) for i in range(DON)], ham=True)
# kapı: içeriden itip eşikte belirir, atı görür (.0-.40), çöker, sıçrar (.47-.807). Zamanlar göreli saniye
H['kapi'] = dict(yaw=62, k=1.6, kutu=(-360, -820, 360, 130), uz=1700, elS='acik', T=[i/15 for i in range(7)]+[.47+i/30 for i in range(11)], L=[
    (0., dict(pel=(0, 0, 306), egil=.36, burk=.28, ayakS=(74, 44, 30), ayakG=(-116, -44, 40), burunG=-.5, elS=(130, 130, 70), dirS=(-.4, 1, -.4), elG=(70, -80, -70), dirG=(-.9, -.6, -.3), sapG=pi*.94, ruz=(-46, 0), dal=5., acikS=1.2)),
    (.13, dict(pel=(16, 0, 324), egil=-.03, burk=.10, ayakS=(74, 44, 30), ayakG=(-70, -46, 30), elS=(74, 178, 62), dirS=(-.4, .8, -.6), elG=(84, -80, -84), dirG=(-.9, -.6, -.3), sapG=pi*.93, ruz=(26, 0), dal=5., faz=.8, acikS=1.3), cik2),
    (.30, dict(pel=(18, 0, 318), egil=.15, burk=.04, ayakS=(74, 44, 30), ayakG=(-60, -46, 30), elS=(70, 176, 60), dirS=(-.4, .8, -.6), elG=(84, -80, -80), dirG=(-.9, -.6, -.3), sapG=pi*.94, ruz=(-6, 0), dal=4., faz=1.4)),
    (.47, dict(pel=(-6, 0, 262), egil=.46, burk=-.12, ayakS=(-40, 44, 34), burunS=-.1, ayakG=(40, -44, 34), elS=(-20, 130, -120), dirS=(-1, .6, .1), elG=(30, -86, -110), dirG=(-1, -.6, 0), sapG=pi*.98, ruz=(-20, 0), dal=5., faz=2.)),
    (.57, dict(pel=(40, 0, 336), egil=.36, burk=.10, ayakS=(120, 44, 130), burunS=.1, ayakG=(-84, -44, 52), burunG=-.7, elS=(40, 170, 0), dirS=(-.6, .8, -.4), elG=(110, -74, -30), dirG=(-.8, -.6, -.5), sapG=pi*1.02, ruz=(-80, 0), dal=7., faz=2.6), gir2),
    (.67, dict(pel=(40, 0, 398), egil=.20, burk=.26, ayakS=(188, 44, 200), burunS=.2, ayakG=(-190, -44, 216), burunG=-1.2, elS=(-50, 186, 50), dirS=(-.6, .6, -.7), elG=(160, -80, 40), dirG=(-.6, -.6, -.7), sapG=pi*1.03, ruz=(-122, 0), dal=9., faz=3.4), cik2),
    (.807, dict(pel=(6, 0, 326), egil=.26, burk=-.20, ayakS=(158, 34, 32), burunS=.40, ayakG=(-160, -34, 170), burunG=-1.2, elS=(40, 130, -110), dirS=(-1, .6, -.2), elG=(150, -66, -62), dirG=(-.9, -.6, -.4), sapG=pi*1.03, ruz=(-92, 0), dal=8., faz=4.4), gir2)])
# fren: topuk çakılır, gövde geriye yatar, etek öne savrulur; sonra doğrulur
H['fren'] = dict(yaw=62, k=1.5, kutu=(-380, -760, 400, 120), uz=1700, elS='acik', n=16, L=[
    (0., dict(pel=(-46, 0, 296), egil=-.10, burk=.10, ayakS=(196, 44, 34), burunS=.62, ayakG=(-120, -40, 150), burunG=-.9, elS=(70, 150, 30), dirS=(-.5, .8, -.5), elG=(90, -100, 0), dirG=(-.6, -.8, -.4), sapG=pi*1.07, ruz=(-20, 0), dal=8.)),
    (.10, dict(pel=(-58, 0, 272), egil=-.34, burk=.16, ayakS=(190, 48, 32), burunS=.58, ayakG=(-60, -46, 30), burunG=-.2, elS=(120, 150, 100), dirS=(-.4, .8, -.6), elG=(96, -120, 40), dirG=(-.5, -.8, -.4), sapG=pi*1.13, ruz=(105, 0), dal=7., faz=1.), cik2),
    (.24, dict(pel=(-52, 0, 262), egil=-.36, burk=.10, ayakS=(160, 48, 30), burunS=.25, ayakG=(-66, -48, 30), elS=(110, 160, 60), dirS=(-.5, .8, -.5), elG=(110, -110, 50), dirG=(-.6, -.8, -.4), sapG=pi*1.20, ruz=(128, 0), dal=6., faz=2.)),
    (.44, dict(pel=(-10, 0, 306), egil=.04, burk=0., ayakS=(84, 50, 30), burunS=0., ayakG=(-44, -50, 30), elS=(70, 120, -90), dirS=(-.8, .7, -.3), elG=(128, -74, 60), dirG=(-.6, -.6, -.7), sapG=pi*1.40, ruz=(-10, 0), dal=5., faz=3.)),
    (.54, dict(pel=(4, 0, 322), egil=.08, burk=0., ayakS=(66, 50, 30), ayakG=(-42, -52, 30), elS=(52, 100, -150), dirS=(-1, .5, -.2), elG=(128, -60, 78), dirG=(-.6, -.6, -.8), sapG=pi*1.50, ruz=(-38, 0), dal=4., faz=3.4)),
    (.62, dict(pel=(8, 0, 312), egil=.16, burk=-.05, ayakS=(60, 50, 30), ayakG=(-42, -52, 30), elS=(44, 92, -176), dirS=(-1, .5, -.2), elG=(122, -56, -22), dirG=(-.6, -.6, -.8), sapG=pi*1.51, ruz=(-30, 0), dal=3., faz=3.8), gir2),
    (1., dict(pel=(0, 0, 320), egil=.06, ayakS=(60, 50, 30), ayakG=(-42, -52, 30), elS=(40, 84, -190), dirS=(-1, .5, -.2), elG=(118, -52, -26), dirG=(-.6, -.6, -.8), sapG=pi*1.51, ruz=(0, 0)))])
def cek(ad):
    h = H[ad]
    if h.get('ham'): return [q[1] for q in h['L']], [q[0] for q in h['L']]
    T = h['T'] if 'T' in h else np.linspace(h['L'][0][0], h['L'][-1][0], h['n']); return [ara(h['L'], t) for t in T], [float(t) for t in T]
def boya(ad, i, poz, k=None): h = H[ad]; return ciz(poz, Goz(h.get('yaw', 62), h.get('uz', 1700)), h['kutu'], k or h['k'], elS=poz.get('_elS', h.get('elS', 'acik')), elG=poz.get('_elG', h.get('elG', 'yumruk')), etekli=h.get('etekli', True), tohum=3)
def yap(ad):
    PZ, T = cek(ad); h = H[ad]; J = dict(n=len(PZ), T=T, olcek=h['k'], c=[]); t0 = time.time()
    for i, p in enumerate(PZ):
        im, b = boya(ad, i, p); ys, xs = np.where(im[..., 3] > 1); x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1; k = h['k']; cv2.imwrite(f'{P}/sD_c_{ad}_{i:02d}.png', im[y0:y1, x0:x1]); json.dump(dict(olcek=k, x0=h['kutu'][0]+x0/k, y0=h['kutu'][1]+y0/k, mil=[0., 0.]), open(f'{P}/sD_c_{ad}_{i:02d}.json', 'w')); [b.__setitem__('a'+y, [float(v) for v in p.get('ayak'+y, DUR['ayak'+y])]) for y in 'SG']; b['egil'] = float(p.get('egil', 0)); b['sapG'] = float(p.get('sapG', SAP_DIK)); J['c'].append({a: ([round(q, 2) for q in v] if isinstance(v, list) else round(v, 4)) for a, v in b.items()})
    json.dump(J, open(f'{P}/sD_c_{ad}.json', 'w')); print(ad, len(PZ), 'çizim', round(time.time()-t0, 1), 'sn', round(sum(os.path.getsize(f'{P}/sD_c_{ad}_{i:02d}.png') for i in range(len(PZ)))/1e6, 1), 'MB', flush=True)
def bak(adlar, o, k=.62, sut=8):
    import motor
    L = []
    for ad in adlar:
        PZ, T = cek(ad)
        for i, p in enumerate(PZ):
            im, b = boya(ad, i, p, k); g = goster(im); x0, y0 = H[ad]['kutu'][:2]; q = lambda v: (int((v[0]-x0)*k), int((v[1]-y0)*k)); n = np.array(b['boyun']); r = b['bas']
            for (u, v), w, renk in (((-14, -52), 46, (150, 146, 150)), ((-6, -170), 40, (60, 90, 50)), ((-34, -140), 22, (40, 30, 200)), ((8, 40), 38, (190, 190, 200))): c, s_ = math.cos(r), math.sin(r); cv2.circle(g, q(n+(u*c-v*s_, u*s_+v*c)), int(w*k), renk, -1, cv2.LINE_AA)
            if 'tutG' in b: a = p.get('sapG', SAP_DIK); d = np.array((math.cos(a), math.sin(a))); cv2.line(g, q(np.array(b['tutG'])-d*300), q(np.array(b['tutG'])+d*300), (70, 110, 140), 2, cv2.LINE_AA)
            y = int(-y0*k); cv2.line(g, (0, y), (g.shape[1], y), (90, 100, 80), 1); cv2.putText(g, f'{ad}{i} {T[i]:.2f}', (4, 14), 0, .42, (0, 220, 220), 1); L.append(g)
    h, w = max(g.shape[0] for g in L), max(g.shape[1] for g in L); L = [cv2.copyMakeBorder(g, 0, h-g.shape[0], 0, w-g.shape[1], cv2.BORDER_CONSTANT) for g in L]; L += [np.zeros_like(L[0])]*(-len(L) % sut); cv2.imwrite(o, np.vstack([np.hstack(L[i:i+sut]) for i in range(0, len(L), sut)]), [1, 90])
if __name__ == '__main__':
    A = [a for i, a in enumerate(sys.argv[2:], 2) if a != '-o' and sys.argv[i-1] != '-o']
    if sys.argv[1] == 'yap': [yap(a) for a in A]
    else: bak(A, sys.argv[sys.argv.index('-o')+1])

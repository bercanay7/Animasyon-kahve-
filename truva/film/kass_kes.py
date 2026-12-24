"""164v kesikleri: her figür kendi çizgisinden, komşuları ayıklanmış ve örtülen yeri tamamlanmış olarak yeniden boyanır; çevresi kesintisiz siyah çizgiyle kapanır.
  python kass_kes.py AD ...      -> ../parca/AD.png/.json (dünya birimi 164v'ninki)
  python kass_kes.py liste
KESIK sözlüğü: ad -> dict(fig=[figür], mil=(x,y), olcek=, ek=işlev(C), cik=[çıkarılacak bölge adları])"""
import sys, os, json, numpy as np, cv2, time
import kass_boya as K, kass_mine as M_, kass_yuz as KY
from kass_boya import firca, sil, f32
from motor import KLASOR, egri
r0 = np.random.default_rng(17)
class Tuv:
    """kesiğin çalışma yüzeyi: dünya koordinatıyla çizilir, içeride kırpılmış (4x çizgi, 2x etiket)"""
    def __init__(s, x0, y0, x1, y1): s.x0, s.y0, s.x1, s.y1 = x0, y0, x1, y1; s.L = np.full(((y1-y0)*4, (x1-x0)*4), 255, np.uint8); s.E = np.zeros(((y1-y0)*2, (x1-x0)*2), np.int32); s.B = []; s.r = np.random.default_rng(5)
    def T(s, P): return np.asarray(P, float)-(s.x0, s.y0)
    def bolge(s, ad, sinif, P, **k): s.B.append(dict(ad=ad, sinif=sinif, figur='x', **k)); cv2.fillPoly(s.E, [np.round(s.T(P)*2*16).astype(np.int32)], len(s.B), cv2.LINE_8, 4)
    def firca(s, P, w, uc=(.4, .2), n=60): firca(s.L, s.T(P), w, uc, n=n)
    def sil(s, P): sil(s.L, s.T(P))
    def cevre(s, P, w=1.4): P = np.vstack([P, P[:1]]); firca(s.L, s.T(P), w, (1, 1), n=max(80, len(P)*8))
    def dolu(s, ad, sinif, P, w=1.4, **k): s.sil(P); s.bolge(ad, sinif, P, **k); s.cevre(P, w)
    # ---- giysi
    def kivrim(s, L_, w=1.25, yn=1, boy=7.5, ara=2.5, r=None, bas=.10, son=.93):
        """kıvrım çizgisi ve gölge yanında inen kısa tarama; öteki yan aydınlık kalır"""
        r = r or s.r; e = egri(np.asarray(L_, float), 120); s.firca(e[::6], [w*.3, w*.95, w*1.1, w*.8, w*.25], (.15, .1), n=110); d = np.gradient(e, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(e, axis=0), axis=1))]; z = l[-1]*bas
        while z < l[-1]*son:
            j = int(np.searchsorted(l, z)); t = d[min(j, 119)]; n_ = np.array([-t[1], t[0]])*yn; u = z/l[-1]; q = boy*(.35+.75*np.sin(np.pi*min(1, u*1.05))**.8)*r.uniform(.7, 1.12); p = e[min(j, 119)]; v = n_*.92+t*.40; s.firca([p, p+v*q*.5+t*.25, p+v*q], .66*r.uniform(.85, 1.15), (.85, .1), n=12); z += ara*r.uniform(.8, 1.25)
    def etek(s, ad, sinif, U, A, kat=7, bant=None, tohum=1, w=1.25, dalga=2.4, sol=1., **k):
        """U: bel (soldan sağa), A: etek ucu (soldan sağa). kıvrımlar belden yelpaze gibi iner, uç yumuşak dalgalı"""
        r = np.random.default_rng(tohum); u, a = egri(np.array(U, float), 80), egri(np.array(A, float), 200); t = np.linspace(0, 1, len(a)); f = np.cumsum(r.uniform(.6, 1.4, kat)); f = np.r_[0, f/f[-1]]; dal = np.zeros(len(a))
        for i in range(kat): v = np.clip((t-f[i])/(f[i+1]-f[i]), 0, 1); dal += np.where((t >= f[i]) & (t <= f[i+1]), np.sin(np.pi*v)**.8*dalga*r.uniform(.5, 1.3), 0)
        a = a+np.stack([0*t, dal], 1); g = a[-1][0]-a[0][0]; yan = lambda p, q, b: np.array([p+(q-p)*v+np.array([b*np.sin(np.pi*v**.7)+b*.35*np.sin(2*np.pi*v), 0]) for v in np.linspace(0, 1, 18)]); so, sa = yan(u[0], a[0], -g*.055), yan(u[-1], a[-1], g*.055); P = np.vstack([u, sa, a[::-1], so[::-1]]); s.sil(P); s.bolge(ad, sinif, P, **k); s.cevre(P, w)
        for i in range(1, kat):
            q = a[int(f[i]*(len(a)-1))]; v = .5+(f[i]-.5)*.82+r.uniform(-.03, .03); p = u[int(np.clip(v, .04, .96)*(len(u)-1))]; ba = r.uniform(0, .05) if i % 2 else r.uniform(.12, .40); e_ = (f[i]-.5)*g*.13; L_ = np.array([p+(q-p)*z+np.array([e_*np.sin(np.pi*z**.7)+g*.018*np.sin(z*5+i), 0]) for z in np.linspace(ba, r.uniform(.95, .995), 12)]); s.kivrim(L_, 1.3 if i % 2 else 1.0, sol, r.uniform(5.5, 9.5)*min(1, g/90+.25), 2.5, r)
            if r.random() < .45: z = r.uniform(.45, .7); c = p+(q-p)*z+(sol*-5, 0); s.firca([c, c+(sol*1.5, 11), c+(-sol*.5, 26)], [.3, .8, .25], (.1, .1), n=30)
        s.kivrim(np.array(sa)[2:]-(1.2, 0), .5, 1, 6.5, 2.4, r)      # sağ kenar gölgede
        if bant: b = np.vstack([a+(0, -bant), a[::-1]+(0, .2)]); s.sil(b); s.bolge(ad+'_bant', 'altin', b); s.firca((a+(0, -bant))[::6], .95, (.9, .9), n=180); s.firca(a[::5], 1.3, (.9, .9), n=200); [s.firca([a[i]+(0, -bant*.72), a[i]+(.4, -bant*.28)], .55, (.8, .8), n=8) for i in range(6, len(a)-4, 7)]
        return P
    def el_(s, ad, x, y, aci, b=15., yn=1, tut=False):
        """el; (x,y) bilek, aci: gidiş yönü (radyan), b: boy, yn: başparmak yanı. tut: ipi kavramış yumruk"""
        c, n = np.cos(aci), np.sin(aci); T = lambda q: np.stack([x+b*(q[:, 0]*c-q[:, 1]*n), y+b*(q[:, 0]*n+q[:, 1]*c)], 1); f = lambda *q: T(np.array(q, float)*(1, yn))
        import kass_cizim as KC
        if tut:
            s.dolu(ad+'_p', 'ten', T(KC.boru(np.array([(.18, -.20), (.42, -.34), (.66, -.30)])*(1, yn), [.24, .22, .17])), .95); s.dolu(ad, 'ten', egri(f((-.04, -.22), (.25, -.30), (.52, -.28), (.68, -.12), (.70, .10), (.60, .27), (.34, .32), (.05, .25), (-.04, -.22)), 60), 1.1)
            for v in (-.10, .04, .17): s.firca(f((.34, v), (.52, v-.02), (.68, v+.03)), [.3, .8, .9], (.2, .7), n=20)
        else:
            s.dolu(ad+'_b', 'ten', T(KC.boru(np.array([(.10, -.18), (.34, -.34), (.56, -.36)])*(1, yn), [.24, .21, .15])), .95)
            for i, (v, l) in enumerate(((.21, .80), (.09, .95), (-.03, 1.), (-.15, .93))): s.dolu(f'{ad}_{i}', 'ten', T(KC.boru(np.array([(.38, v*.92), (.62, v*1.02), (l, v*1.18+.03)])*(1, yn), [.155, .15, .115])), .85)
            s.dolu(ad, 'ten', egri(f((-.04, -.18), (.20, -.25), (.42, -.23), (.50, -.06), (.50, .14), (.42, .27), (.18, .24), (-.04, .18), (-.04, -.18)), 60), .95); P = f((.38, -.20), (.45, .0), (.43, .24)); s.sil(boru_(P, 1.6)); [s.firca(f((.40, v), (.30, v*.9)), [.8, .3], (.8, .1), n=10) for v in (-.09, .03, .15)]
    def kol(s, ad, sinif, O, D_, B, w=(17, 15, 9), el=None, r=None, kolluk=True, **k):
        """omuz, dirsek, bilek noktaları; yen kıvrımlı, bilekte altın kenar, ucunda el: el=(açı, boy, yn, tut)"""
        import kass_cizim as KC
        r = r or np.random.default_rng(len(ad)*7+3); O, D_, B = [np.array(q, float) for q in (O, D_, B)]
        if el: s.el_(ad+'_el', *B, *el)
        P = KC.boru([O, (O+D_)/2+(D_-O)[::-1]*(-.03, .03), D_, (D_+B)/2, B], [w[0], w[0]*1.02, w[1], (w[1]+w[2])*.52, w[2]], 60, .15); s.dolu(ad, sinif, P, 1.3, **k); d1, d2 = (D_-O)/np.linalg.norm(D_-O), (B-D_)/np.linalg.norm(B-D_); n1, n2 = np.array([-d1[1], d1[0]]), np.array([-d2[1], d2[0]]); s_ = np.sign(d1[0]*d2[1]-d1[1]*d2[0]) or 1
        for i in range(5): q = D_+n1*s_*w[1]*.44+d1*(i-2.4)*2.6; e = q-(n1*s_)*w[1]*r.uniform(.45, .8)-d1*(3+i*1.1)*(1 if i < 3 else -.6); s.firca([q, (q+e)/2+d1*1.2, e], [1.0, .9, .3], (.7, .1), n=24)      # dirsek içi kırışık
        s.kivrim([O+n1*w[0]*.18+d1*4, (O+D_)/2+n1*w[0]*.24, D_+n1*w[1]*.22-d1*4], .8, 1, 5, 2.2, r); s.kivrim([D_+n2*w[1]*.16+d2*5, (D_+B)/2+n2*w[2]*.22, B+n2*w[2]*.15-d2*4], .8, 1, 4, 2.0, r)
        if kolluk: e = [B-d2*3.4+n2*w[2]*.56, B-d2*3.0-n2*w[2]*.56, B+d2*.8-n2*w[2]*.58, B+d2*.8+n2*w[2]*.58]; s.dolu(ad+'_kenar', 'altin', e, 1.0)
    def beden(s, sinif, omuz, bel, uc, kat=7, tohum=1, kollar=(), kemer='altin', bant=4.6, boyun=None, ayak=True, yaka=None, **k):
        """omuz=(xs,ys,xg,yg), bel=(x,y,yarı en), uc=(x,y,yarı en): etek, gövde, kemer, kollar. boyun=(x,y,w,yukarı) ten"""
        r = np.random.default_rng(tohum+40); xs, ys, xg, yg = omuz; bx, by, bw = bel; ux, uy, uw = uc
        if ayak: s.ayak('ayak0', ux-uw*.30, uy+7, 15., -1); s.ayak('ayak1', ux+uw*.22, uy+7, 15., 1)
        s.etek('etek', sinif, [(bx-bw, by-1), (bx, by+2), (bx+bw, by-1)], [(ux-uw, uy-3), (ux, uy+4), (ux+uw, uy-4)], kat, bant, tohum, **k)
        if boyun: x, y, w_, h_ = boyun; s.dolu('boyun', 'ten', egri(np.array([(x-w_, y-h_), (x+w_, y-h_), (x+w_*1.05, y-h_*.3), (x+w_*1.7, y+2), (x, y+9), (x-w_*1.7, y+2), (x-w_*1.05, y-h_*.3), (x-w_, y-h_)], float), 60), 1.1)
        m = (xs+xg)/2; e = (xg-xs)/2; P = egri(np.array([(xs, ys), (m-e*.42, min(ys, yg)-5.5), (m, min(ys, yg)-2.5), (m+e*.42, min(ys, yg)-5.5), (xg, yg), (xg+1.5, yg+10), (bx+bw*1.08, by-16), (bx+bw, by), (bx, by+3), (bx-bw, by), (bx-bw*1.08, by-16), (xs-1.5, ys+10), (xs, ys)], float), 150); s.dolu('govde', sinif, P, 1.3, **k); h = by-ys
        for v, yn in ((-.62, -1), (-.28, 1), (.20, 1), (.56, 1)): s.kivrim([(m+e*v*1.05, ys+h*.10), (m+e*v*.98+1, ys+h*.5), (bx+bw*v*.9, by-3)], .95, yn, 5.5, 2.4, r)
        if yaka: s.dolu('yaka', yaka, egri(np.array([(m-e*.46, min(ys, yg)-5), (m, min(ys, yg)+7), (m+e*.46, min(ys, yg)-5), (m+e*.36, min(ys, yg)-6.5), (m, min(ys, yg)+2.4), (m-e*.36, min(ys, yg)-6.5), (m-e*.46, min(ys, yg)-5)], float), 70), 1.0)
        if kemer: s.dolu('kemer', kemer, egri(np.array([(bx-bw*1.03, by-2.6), (bx, by+.6), (bx+bw*1.03, by-2.6), (bx+bw*1.03, by+1.8), (bx, by+5), (bx-bw*1.03, by+1.8), (bx-bw*1.03, by-2.6)], float), 70), 1.0)
        for i, q in enumerate(kollar): s.kol(f'kol{i}', q.pop('sinif', sinif) if isinstance(q, dict) else sinif, **q) if isinstance(q, dict) else s.kol(f'kol{i}', sinif, *q)
    def ayak(s, ad, x, y, b=16., yn=1, sinif='kahve'):
        """sivri burunlu ayakkabı; (x,y) topuk altı"""
        P = np.array([(0, 0), (-.5, -4.6), (1.6, -8), (5, -8.4), (7.4, -5.6), (b*.72, -4.0), (b, -.4), (b*.6, 1.2), (b*.25, .6)]); P = P*(yn, 1)+(x, y); P = egri(np.vstack([P, P[:1]]), 60); s.dolu(ad, sinif, P, 1.2); s.firca([(x+yn*4, y-7.4), (x+yn*6.4, y-3.8), (x+yn*b*.55, y-1.4)], [.5, .8, .3], (.3, .1), n=24)
def boru_(P, w): e = egri(np.asarray(P, float), 20); d = np.gradient(e, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); n = np.stack([-d[:, 1], d[:, 0]], 1)*w/2; return np.vstack([e+n, (e-n)[::-1]])
def nokta(s): return [tuple(map(float, q.split(','))) for q in s.split()]
def hazirla(ad):
    q = KESIK[ad]
    if not q['fig']: C = Tuv(*q['kutu']); q['ek'](C); return C, q
    L0, E0, B0 = K.cizgi(), K.etiket(), K.bolgeler(); figs = q['fig']; cik = q.get('cik', ()); ids = [i+1 for i, b in enumerate(B0) if b.get('figur') in figs and b['ad'] not in cik]; m = np.isin(E0, ids); ys, xs = np.where(m); kx = q.get('kutu', (9999, 9999, -9999, -9999)); p = 12
    x0, y0, x1, y1 = int(min(xs.min()/2, kx[0]))-p, int(min(ys.min()/2, kx[1]))-p, int(max(xs.max()/2, kx[2]))+p, int(max(ys.max()/2, kx[3]))+p; C = Tuv(x0, y0, x1, y1)
    if q.get('ek'):                                      # örtülen yerler: altta (geniş yüzeyde çizilir, sonra kırpılır)
        x0, y0, x1, y1 = x0-70, y0-30, x1+70, y1+330; C = Tuv(x0, y0, x1, y1); q['ek'](C)
    a0, b0, a1, b1 = max(0, x0), max(0, y0), min(K.W1, x1), min(K.H1, y1); s2 = (slice((b0-y0)*2, (b1-y0)*2), slice((a0-x0)*2, (a1-x0)*2)); s4 = (slice((b0-y0)*4, (b1-y0)*4), slice((a0-x0)*4, (a1-x0)*4)); mm = np.zeros(C.E.shape, bool); mm[s2] = m[b0*2:b1*2, a0*2:a1*2]; EE = np.zeros(C.E.shape, np.int32); EE[s2] = E0[b0*2:b1*2, a0*2:a1*2]
    n, l, st, _ = cv2.connectedComponentsWithStats(mm.astype(np.uint8)); mm &= ~np.isin(l, [i for i in range(1, n) if st[i, 4] < 90])      # kırıntı bölge
    if q.get('alt'):                                    # kendi resmi üstte ama verilen çokgenlerde ek üstte kalsın
        w = np.zeros(C.E.shape, np.uint8); [cv2.fillPoly(w, [np.round(C.T(P)*2*16).astype(np.int32)], 1, cv2.LINE_8, 4) for P in q['alt']]; mm &= ~((w > 0) & (C.E > 0))
    k = len(C.B); C.B += [dict(b, figur='x') for b in B0]; C.E[mm] = EE[mm]+k; mb = cv2.dilate(mm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))); m4 = cv2.resize(cv2.GaussianBlur(mb.astype(f32), (0, 0), .8), (C.L.shape[1], C.L.shape[0]), interpolation=cv2.INTER_LINEAR); m4 = np.clip((m4-.35)*3, 0, 1); G = np.full(C.L.shape, 255, np.uint8); G[s4] = L0[b0*4:b1*4, a0*4:a1*4]; C.L = np.clip(C.L*(1-m4)+G*m4, 0, 255).astype(np.uint8)
    if q.get('son'): q['son'](C)                        # en üste çizilenler
    ys, xs = np.where(C.E > 0); a, b, c, d = max(0, xs.min()//2-10), max(0, ys.min()//2-10), min(C.E.shape[1]//2, xs.max()//2+11), min(C.E.shape[0]//2, ys.max()//2+11); C.L, C.E = C.L[b*4:d*4, a*4:c*4].copy(), C.E[b*2:d*2, a*2:c*2].copy(); C.x0, C.y0 = int(C.x0+a), int(C.y0+b)
    return C, q
def bitir(ad, C, q, yaz=True):
    olcek = q.get('olcek', 4); dol = (C.E > 0).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(1-dol, connectivity=4)
    for i in range(1, n):      # küçük delikler kapanır
        if st[i, 4] < q.get('delik', 260) and st[i, 0] > 0 and st[i, 1] > 0: dol[l == i] = 1
    n, l, st, _ = cv2.connectedComponentsWithStats(dol); dol = np.isin(l, [i for i in range(1, n) if st[i, 4] > q.get('ada', 400)]).astype(np.uint8); g = cv2.GaussianBlur(dol.astype(f32), (0, 0), q.get('yum', 1.6)); dol = (g > .5).astype(np.uint8); sd = (cv2.distanceTransform(dol, cv2.DIST_L2, 5)-cv2.distanceTransform(1-dol, cv2.DIST_L2, 5))/2; sd = cv2.GaussianBlur(sd, (0, 0), 1.)
    # etiketi olmayan yere en yakın etiket
    _, lab = cv2.distanceTransformWithLabels((C.E == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); ys, xs = np.where(C.E > 0); harita = np.zeros(lab.max()+1, np.int32); harita[lab[ys, xs]] = C.E[ys, xs]; E = harita[lab]
    s4 = cv2.resize(sd, (C.L.shape[1], C.L.shape[0]), interpolation=cv2.INTER_CUBIC); ko = q.get('kontur', 1.25); ink = np.clip((ko*.62-np.abs(s4+ko*.18))*4+.5, 0, 1); L = np.minimum(C.L, (255*(1-ink)).astype(np.uint8)); L[s4 < -ko*.8] = 255      # dış beyaz: kontur kendi başına çizgi kalsın
    T = M_.Tuval(ad, L4=L, E=E.astype(np.int32), B=C.B, orj=(C.x0, C.y0), sakla=False); T.IC = np.minimum(T.IC, np.maximum(sd+.15, 0)).astype(f32); ys, xs = np.where(sd > -1.2); a, b, c, d = xs.min()/2-1, ys.min()/2-1, xs.max()/2+2, ys.max()/2+2; a, b, c, d = int(np.floor(max(0, a))), int(np.floor(max(0, b))), int(min(sd.shape[1]/2, np.ceil(c))), int(min(sd.shape[0]/2, np.ceil(d))); im = T.pencere(C.x0+a, C.y0+b, C.x0+c, C.y0+d, kat=olcek); h, w = im.shape[:2]
    A = cv2.warpAffine(sd, np.array([[olcek/2, 0, -a*olcek+(olcek/2-1)/2], [0, olcek/2, -b*olcek+(olcek/2-1)/2]], f32), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = np.clip((A+ko*.30)*olcek*.85+.5, 0, 1)
    if q.get('kenar_x0') and C.x0+a <= 0: pass
    o = np.dstack([im*255+.5, al*255+.5]).clip(0, 255).astype(np.uint8); J = dict(olcek=olcek, x0=float(C.x0+a), y0=float(C.y0+b), mil=[float(v) for v in q['mil']], kaynak='164v')
    if q.get('yuz'):                                     # göz ve ağzı boş yüz (taban) + yüz maskesi: kass_oyna üstüne göz ve ağız boyar
        J['yuz'] = {k: [[round(float(v), 2) for v in g] for g in yuz_yeri(k)] for k in q['yuz']}; G = np.array([g[:2] for k in q['yuz'] for g in yuz_yeri(k)]); r_ = q.get('yuz_pay', 30); u0, v0 = max(0, int((G[:, 0].min()-r_-C.x0-a)//4)*4), max(0, int((G[:, 1].min()-r_-C.y0-b)//4)*4); u1, v1 = min(c-a, int(np.ceil((G[:, 0].max()+r_-C.x0-a)/4))*4), min(d-b, int(np.ceil((G[:, 1].max()+r_+6-C.y0-b)/4))*4)
        T.katman = 'taban'; X0, Y0 = C.x0+a+u0, C.y0+b+v0; tb = T.pencere(X0, Y0, C.x0+a+u1, C.y0+b+v1, kat=olcek); m = np.zeros(tb.shape[:2], f32)
        for k in q['yuz']: m = np.maximum(m, KY.yuz_maske(T, k, X0, Y0, tb.shape[0], tb.shape[1], olcek))
        if yaz: cv2.imwrite(f'{KLASOR}/{ad}_t.png', np.dstack([tb*255+.5, m*255+.5]).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=olcek, x0=float(X0), y0=float(Y0), mil=J['mil'], kaynak='164v', yuz=q['yuz']), open(f'{KLASOR}/{ad}_t.json', 'w'))
    if yaz: os.makedirs(KLASOR, exist_ok=True); cv2.imwrite(f'{KLASOR}/{ad}.png', o, [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(J, open(f'{KLASOR}/{ad}.json', 'w'))
    return o, T
def yuz_yeri(k): return KY.AT_GOZ if k == 'at' else KY.goz_yeri(k)
KESIK = {}
def yap(ad): t = time.time(); C, q = hazirla(ad); o, _ = bitir(ad, C, q); print(ad, o.shape, f'{time.time()-t:.1f}s', flush=True)
if __name__ == '__main__':
    import kass_kesikler; KESIK.update(kass_kesikler.KESIK)
    if sys.argv[1] == 'liste': print(*KESIK)
    else: [yap(a) for a in sys.argv[1:]]

"""F2, "Ağladı." (F10): tek kesintisiz plan. Tozdan beliren yüze kamera ağır ağır yaklaşır; alt kapakta altın su birikir, titrer, kapağı ağırlaştırır, taşar;
iri bir altın damla yanaktan iner, büyür, kopar. Kopan damla s_F2_damla'nın büyük damlasıdır (aynı çizim, aynı ışık).
Yakında başın 16 kat çözünürlüklü eşi (sF2_sbas16: python s_F2_agla.py parca) ve yalnız yakında beliren kirpikler, taramalar kullanılır."""
from motor import *
from zaman import A
import sys, oyun as O, portre as P, masal as M, s_F2_masal as MS, s_F2_damla as DA
tAG, tDM = A('F10'), DA.tDM; tA0 = MS.tDOK+.10        # tozdan beliren yüzün bittiği kare: aynı kadrajla devralır
tTAS = A('F10$')+.25                                  # su kapaktan taşar (ses: F10_agladi)
f32 = np.float32; s_ = lambda t, a, b: float(sg(t, a, b)); B3 = P.B3; Z1 = 3.45; SN = P.SINON; G_ = SN['goz']
PX, PY, PB = 960., 600., 980.; KB = PB/(SN['kutu'][3]-SN['kutu'][1])                      # portrenin yeri; px/birim
def bas_(t): return O.gec(t, [(0, .22), (tAG-.06, .44)], .5, 0, .04)
def nef(t): return .5+.5*math.sin(t*2.3)
def omz(t): return .40*O.zarf(t, tAG+.20, .12, .05, .36)+.30*O.zarf(t, tTAS+.30, .12, .05, .34)      # iki kısa iç çekiş
def nokta(q, t): return P.yeri('sinon', (float(q[0]), float(q[1])), PX, PY, PB, bas=bas_(t)+.10*omz(t), nefes=nef(t))[:2]
def kam_a(t):
    """(cx, cy, z): portrenin 1080p yerleşiminde kameranın ortası ve yaklaşması"""
    u = kis((t-tA0)/(tDM-tA0)); u = u+.55*u*(1-u); u = u*u*(3-2*u); z = math.exp(math.log(Z1)*u); w = (1-1/z)/(1-1/Z1); y = 1945.5+8.5*s_(t, tTAS, tDM); c = nokta((1218.5, y), t); return 960+(c[0]-960)*w, 540+(c[1]-540)*w, z
def ekran(q, t): x, y = nokta(q, t); c = kam_a(t); return (x-c[0])*c[2]+960, (y-c[1])*c[2]+540
# ---------- damla: yanaktaki yolu (birim), ekranda s_F2_damla.damla ile çizilir
YOL_ = egri(SN['yol'], 200); BOYU = np.r_[0, np.cumsum(np.hypot(*np.diff(YOL_, axis=0).T))]; SON = 28.
def inis(t): u = kis((t-tTAS-.12)/(tDM-tTAS-.12)); return SON*(.10*u+.90*u**1.9)
def yolda(s): return np.array([np.interp(s, BOYU, YOL_[:, 0]), np.interp(s, BOYU, YOL_[:, 1])])
def damla_yer(t):
    """(x, y, R, sy) 1080p: taşmadan kopuşa"""
    g = s_(t, tTAS-.16, tTAS+.16); u = kis((t-tTAS)/(tDM-tTAS)); r = (1.15+2.75*u**.9)*g; q = yolda(inis(t))+(0., .55*r); x, y = ekran(q, t); z = kam_a(t)[2]; as_ = s_(t, tDM-.16, tDM); return x, y, r*KB*z, 1.+.05*math.sin(t*15)*(1-as_)+.13*as_
# ---------- yüz: gözün işi
def su(t): return 3.5*s_(t, tA0+.02, tTAS-.04)**1.25*(1-.62*s_(t, tTAS, tTAS+.30))+.55*s_(t, tTAS+.40, tDM)        # kapakta biriken su (birim)
def kirp_(t): return .20+.17*s_(t, tA0, tTAS-.1)+.22*O.zarf(t, tTAS-.12, .13, .05, .26)+.10*s_(t, tTAS+.2, tDM)+.05*O.zarf(t, tAG-.02, .07, .03, .12)
def yuz(t, yak):
    kp = min(.92, kirp_(t)); by = O.gec(t, [(0, .8), (tAG-.60, .35), (tTAS-.10, .72)], .35, 0, .03); ag = .05+.09*O.zarf(t, tAG+.18, .12, .06, .4)+.10*O.zarf(t, tTAS+.28, .12, .05, .4)+.010*math.sin(t*31)*(t > tAG); f0 = P.yuz_sinon((-.32, by), kp, ag, .0999, 0., 1.); h = su(t); n = 60
    def f(R, E, p, k):
        f0(R, E, p, k); U, Kp, L, Kv = [egri(G_[a], n) for a in ('ust', 'kapali', 'alt', 'kivrim')]; U = U*(1-kp)+Kp*kp; S_ = P.Yuzey(p, k, (1190, 1916, 1236, 1958), 3); yum_ = lambda m, s: cv2.GaussianBlur(S_.kucult(m), (0, 0), max(.45, s*k)); q = np.linspace(0, 1, n); c = np.sin(math.pi*np.clip((q-.05)/.90, 0, 1))
        kz = s_(t, tA0+.1, tTAS)                       # kızaran kenar
        P.sur(R, E, S_, yum_(S_.cizgi(L+(0, .55), np.interp(q, (0, .5, 1), (.9, 2.1, .7))), .55), B3(.36, .33, .66), .55*kz); P.sur(R, E, S_, yum_(S_.cizgi(U-(0, 1.0), np.interp(q, (0, .5, 1), (.6, 1.5, .5))), .50), B3(.44, .40, .66), .34*kz)
        if yak > 0:                                   # yakında okunan ince işçilik: gravür taramaları ve kirpikler
            m = S_.bos(); r = np.random.default_rng(4)
            for i in range(17): j = int(4+i*3.1); a = Kv[j]; b_ = 1.7+1.5*math.sin(i*.9)**2; S_.cizgi(np.array([a+(0, -.35), a+(-.25, -b_*.55), a+(-.75+i*.05, -b_)]), [.26, .20, .04], m)
            for i in range(11): y = 1929.5+i*1.95; x = 1203.2-1.0*math.sin(i*.33)-.12*i; S_.cizgi(np.array([(x, y), (x-2.0, y+1.15), (x-3.7-.5*(i % 2), y+2.9)]), [.06, .24, .05], m)
            for i, v in enumerate(np.linspace(.10, .90, 27)): x, y = np.interp(v, q, L[:, 0]), np.interp(v, q, L[:, 1])+2.7+.7*math.sin(i*1.9); b_ = (2.5+1.1*math.sin(i*.8)**2)*math.sin(math.pi*min(1, v*1.05))**.4; S_.cizgi(np.array([(x, y), (x-.55, y+b_*.5), (x-1.25, y+b_)]), [.05, .19, .03], m)
            P.sur(R, E, S_, yum_(m, .02), B3(.30, .25, .33), .52*yak)
        ha = max(0., h)
        if ha > .04:                                  # alt kapağın üstünde titreyen altın su
            tit = .16*np.sin(t*21+q*8)+.10*np.sin(t*34-q*13); ust = L[:, 1]-ha*(np.exp(-((q-.40)/.25)**2)*.92+.16*c)-tit*c*min(1, ha); alt_ = L[:, 1]+.25+.95*s_(t, tTAS-.34, tTAS)*np.exp(-((q-.40)/.17)**2)*(1-s_(t, tTAS+.10, tTAS+.34)); m = S_.alan(np.vstack([np.stack([L[:, 0], ust], 1), np.stack([L[:, 0], alt_], 1)[::-1]])); X, Y = S_.xy(); d = np.clip((Y-np.interp(X, L[:, 0], ust))/max(.5, ha), 0, 1)[..., None]; mm = yum_(m, .03)
            P.sur(R, E, S_, yum_(S_.cizgi(np.stack([L[:, 0], alt_+.12], 1)[3:-3], .55), .05), B3(.05, .10, .16), .80*min(1, ha)); P.sur(R, E, S_, mm, B3(.30, .64, .90)*(1-d)+B3(.10, .34, .56)*d, .96, altin=.35)
            P.sur(R, E, S_, yum_(S_.cizgi(np.stack([L[:, 0], ust+.16], 1)[5:-5], np.interp(q[5:-5], (0, .5, 1), (.12, .34, .12))), .02), B3(.72, .93, 1.), .95); i = int(n*(.36+.02*math.sin(t*4.1))); P.sur(R, E, S_, yum_(S_.elips(L[i, 0]+.3, (ust[i]*.55+L[i, 1]*.45), .30+.24*ha, .20+.15*ha, -12), .04), B3(1., 1., 1.), min(1., ha*.8))
            i = int(n*.70); P.sur(R, E, S_, yum_(S_.elips(L[i, 0], ust[i]*.5+L[i, 1]*.5, .16+.10*ha, .12+.08*ha, 10), .04), B3(.86, .97, 1.), min(.8, ha*.5))
        if yak > 0:
            m = S_.bos()
            for i, v in enumerate(np.linspace(.05, .93, 12)):          # üst kirpikler: ağırlaşan kapakla öne ve aşağı iner
                a = np.array([np.interp(v, q, U[:, 0]), np.interp(v, q, U[:, 1])+.2]); th = math.radians(np.interp(v, (0, .5, 1), (168, 118, 38))); b_ = 2.5+.7*math.sin(i*2.1)+.9*(v < .35)+.7*(v > .8); d_ = np.array((math.cos(th), math.sin(th))); S_.cizgi(np.array([a, a+d_*b_*.55+(0, .10), a+d_*b_+(-.12, -.34)]), [.34, .22, .03], m)
            P.sur(R, E, S_, yum_(m, .02), B3(.070, .055, .070), .80*yak); m = S_.bos()
            for i, v in enumerate(np.linspace(.22, .84, 7)): a = np.array([np.interp(v, q, L[:, 0]), np.interp(v, q, L[:, 1])+.45]); b_ = .9+.35*math.sin(i*1.7); S_.cizgi(np.array([a, a+((v-.5)*.6, b_*.55), a+((v-.5)*1.2-.1, b_)]), [.20, .14, .03], m)
            P.sur(R, E, S_, yum_(m, .02), B3(.12, .09, .12), .50*yak)
        s = inis(t)
        if t > tTAS and s > .6:                       # damlanın ardında kalan ince altın ıslaklık
            Q = np.array([yolda(v) for v in np.linspace(0, s, 40)]); S2 = P.Yuzey(p, k, (1200, 1940, 1226, 1996), 3); w = np.linspace(.55, 1.5, 40)*(1+.14*np.sin(np.arange(40)*1.3)); y2 = lambda m, a: cv2.GaussianBlur(S2.kucult(m), (0, 0), max(.45, a*k)); P.sur(R, E, S2, y2(S2.cizgi(Q+(.35, .15), w*1.05), .22), B3(.24, .26, .36), .40); P.sur(R, E, S2, y2(S2.cizgi(Q, w*.62), .06), B3(.34, .62, .82), .72, altin=.30); P.sur(R, E, S2, y2(S2.cizgi(Q-(.16*1.5, 0), w*.16), .03), B3(.80, .95, 1.), .70)
    return f
def kisi(K, t, kay=0.):
    cx, cy, z = kam_a(min(t, tDM)); t_ = min(t, tDM+.5); yak = s_(z, 1.25, 1.9); f = yuz(t_, yak); b, n, o = bas_(t), nef(t), omz(t); x, y, by = (PX-cx)*z+960, (PY-cy)*z+540-kay, PB*z
    def kur(ad, a): P._kur(K, 'sinon', [('p_sinon_govde', None, (1256, 2008-6*o-1.7*n), 0., {}), P._bas('sinon', ad, f, b+.10*o, n, None)], x, y, by, None, 0., False, dict(a=a) if a < 1 else {})
    w = s_(t, tA0, tA0+.40)
    if w < 1: kur('p_sinon_bas', 1.)
    if w > 0: kur('sF2_sbas16', w)
    return K
def zemin_(t): cx, cy, z = kam_a(min(t, tDM)); kam = (MS.EX-960+cx, MS.EY-540+cy, z); return M.zemin(kam, t), kam
def ham(t, kay=0.): K, kam = zemin_(t); return kisi(K, t, kay)      # dusus() için: damlasız, ışıksız (kare, ek)
def agla(t):
    """tA0..tDM"""
    K, kam = zemin_(t); kisi(K, t)
    if t < MS.tDOK+1.2: MS.toz_yuz(K, kam, t)
    x, y, R, sy = damla_yer(t); R > 1.5 and DA.damla(K, x, y, R, t, sy, None); F = isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]; h = su(t); g = ekran((1213.4, 1942.2-h*.5), t); z = kam_a(t)[2]; isik_noktasi(F, g[0], g[1], 16*z, .16*min(1, h/2)*(1+.25*math.sin(t*17)), (.40, .78, 1.)); return parla(F, .72, 16, .42)
def _parca():
    import inspect, re, portre_kur as KU, time
    t0 = time.time(); s = inspect.getsource(KU.sinon_bas); s, n = re.subn(r"\bk = 8;", "k = 16;", s, count=1); assert n == 1; g = dict(vars(KU)); exec(s, g); T, C, A_, mil = g['sinon_bas'](); KU.yaz_parca('sF2_sbas16', T, mil, C=C, A=A_); print('sbas16', C.shape, round(time.time()-t0, 1))
if __name__ == '__main__':
    if sys.argv[1] == 'parca': _parca()

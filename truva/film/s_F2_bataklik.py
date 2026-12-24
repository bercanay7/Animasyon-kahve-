"""F2 (F08 "Bütün gün bataklıkta sazların içinde yattım, bensiz yelken açmalarını bekledim"): tek plan.
Beyaz mine yüzü suyun çizgisinde: yalnız gözleri ve burnu dışarıda. Arkada, uzakta, meşaleyle onu arıyorlar; mızrak önündeki suya saplanır. Gidince ufukta gemiler yelken açar, onsuz gider; ay göğü geçer."""
from motor import *
from zaman import A
import sys, oyun as O, portre as P, masal as M
from masal import KAM, ciz, egil, yelken, ALTIN, LACI
import s_F2_masal as MS
kDUS, tBAT, tSAZ, tYAT, tBENS, tYEL, tACM, tBEK, kEV = MS.kDUS, MS.tBAT, MS.tSAZ, MS.tYAT, MS.tBENS, MS.tYEL, MS.tACM, MS.tBEK, MS.kEV
f32 = np.float32; s_ = lambda t, a, b: float(sg(t, a, b)); SX, SY = MS.SX, MS.SY; YX, YY = MS.YX, MS.YY; tSP = tYAT-.22
YH, YW, PX, PB = 505., 716., 1290., 1010.              # ufuk, yüzün suyu kestiği çizgi, portrenin yeri ve boyu (1080p)
wx, wy = lambda px: SX-960+px, lambda py: SY-540+py
def su_b(t): return O.gec(t, [(0, 1878.), (kDUS+.10, 1999.), (kDUS+.62, 1979.), (tSAZ-.10, 1970.), (tSP-.34, 1957.), (tBENS-.16, 1970.5)], .34, 0., .05)       # yüzün suya değen yeri (portre birimi): küçük = daha batık
def dalga_y(x, t): return YW+3.2*np.sin(x/47.+t*2.1)+2.2*np.sin(x/19.-t*3.3)+1.2*np.sin(x/8.+t*5.)
def yuz(K, t, isk):
    b = O.gec(t, [(0, -.25), (kDUS+.5, .10), (tSAZ-.3, .02), (tBENS, -.10), (tBEK+.1, .22)], .4, 0, .05); n = .5+.5*math.sin(t*1.7); sub = su_b(t)+1.1*math.sin(t*1.9); y = YW-P.yeri('sinon', (1200., sub), PX, 0., PB, bas=b, nefes=n)[1]
    gz = O.gec(t, [(0, (-.8, .2)), (tSAZ-.34, (-1., -.15)), (tSP-.02, (-.75, .85)), (tSP+.45, (-1., -.1)), (tYEL-.1, (-1., -.32)), (tBEK+.10, (-.85, .35))], .14, 0, .05); kp = max(1-s_(t, kDUS+.20, kDUS+.42), O.zarf(t, tSP-.03, .05, .06, .14), O.zarf(t, tBENS+.05, .07, .03, .10), .42*s_(t, tBEK+.05, tBEK+.35), .06); ag = .55*O.zarf(t, kDUS+.18, .10, .16, .30)
    L = (np.zeros((H, W, 3), f32), np.dstack([np.zeros((H, W), f32), np.full((H, W), .5, f32), np.full((H, W), .5, f32)])); A_ = (np.zeros((H, W, 3), f32), np.zeros((H, W, 3), f32)); P.sinon(L, PX, y, PB, bakis=gz, kirp=min(1, kp), agiz=ag, bas=b, nefes=n); P.sinon(A_, PX, y, PB, bas=b, nefes=n, agiz=ag, dolu=((1., 1., 1.), 1.)); a = np.clip(A_[0][..., 1], 0, 1); F, E = K
    X = np.arange(W)/S; yw = dalga_y(X, t)*S; g = .84+.26*isk*np.clip(1.1-(xx/S-900)/700, 0, 1); L[0][:] *= (g*(1-.30*np.clip((xx/S-PX)/420, 0, 1)))[..., None]          # gece; meşale solundan vurur
    ust = np.clip(yw[None]-yy+.5, 0, 1); m = (a*ust)[..., None]; F *= 1-m; F += L[0]*ust[..., None]; E *= 1-m; E += L[1]*m
    d = np.clip((yy-yw[None])/S, 0, None); ry = (2*yw[None]-yy).astype(f32); rx = (xx+(2.5+.055*d)*S*np.sin(d/7.5-t*3.4)+(1.5+.03*d)*S*np.sin(d/3.1+t*5.)).astype(f32); rf = cv2.remap(L[0], rx, ry, cv2.INTER_LINEAR); ra = cv2.remap(a, rx, ry, cv2.INTER_LINEAR); k = ((yy > yw[None])*np.exp(-d/150)*.40*(.72+.28*np.sin(d/5.2+np.sin(xx/S/31.)*1.6-t*2.)))[..., None]; F *= 1-ra[..., None]*k; F += rf*k*np.array((.98, .80, .72), f32)
    sat = np.clip(1.7*S-np.abs(yy-yw[None]-1.0*S), 0, 1)*np.clip(cv2.GaussianBlur(a*(np.abs(yy-yw[None]) < 14*S), (0, 0), 10*S)*3.2, 0, 1); F += (sat*.55)[..., None]*np.array((.62, .78, .92), f32); return K             # suyun yüze değdiği ince çizgi
def su(K, t):                                         # ufuktan bize gelen kara su, altın çizgili
    F, E = K; g = np.clip((yy/S-YH)*S+.5, 0, 1)[..., None]; dr = np.clip((yy/S-YH)/(1080-YH), 0, 1)[..., None]; F *= 1-g*(.30+.30*dr); r = np.random.default_rng(7)
    for i in range(46):
        q = r.random()**1.5; y = YH+4+q*(1080-YH); b = 40+300*q*r.uniform(.5, 1.2); x = (r.uniform(-100, 2020)+(10+46*q)*t*(1 if i % 2 else -1)) % 2200-140; X_ = np.linspace(x-b/2, x+b/2, 14); cizgi(F, np.stack([X_*S, (y+(1+3*q)*np.sin(X_/(16+30*q)+t*2+i))*S], 1), max(.7, (1.+1.4*q)*S), ALTIN, .10+.16*r.random(), E=E, uc=(.05, .05))
def kisi(K, kam, ad_, px, t, sc, yon, par, dur=0., eg=0.): MS.arayan(K, kam, ad_, wx(px), t, sc=sc, y=wy(626), yon=yon, par=par, dur=dur, egil_=eg)
def bataklik(t):
    z = 1.+.035*kis((t-kDUS)/(kEV-kDUS)); s = O.sars(t, [(kDUS+.04, 16.), (tSP, 11.)]); kam = (SX+s[0], SY+s[1], z); K = M.zemin((SX+260*kis((t-kDUS)/(kEV-kDUS)), SY, 1.), t); F, E = K; C = lambda ad_, **k: ciz(K, ad_, kam, 1., merkez=(SX, SY), **k)
    ma = kis((t-kDUS)/(kEV-kDUS)); th = math.pi*(.88-.31*ma); C('m_ay', derin=.7, x=SX-60+760*math.cos(th), y=SY+190-520*math.sin(th), ortu=1, parlak=.85, sc=.8)          # ay bütün gece göğü geçer
    gm = s_(t, tBENS-.34, tBENS+.22)
    if gm > 0: G0 = (F.copy(), E.copy()); kg = (YX+820, YY+40+(540-YH)/.60, .60); yelken(K, kg, t, 1., ac=float(np.interp(t, [tYEL-.10, tACM+.30], [.12, 1.])), git=io(kis((t-tACM-.10)/(kEV-tACM+.30))), ay=0.); gm < 1 and (F.__imul__(gm), F.__iadd__(G0[0]*(1-gm)))
    su(K, t); C('m_saz_arka', derin=.84, bukum=egil(t, SY+195, 420, 16, .4, 0, 520), parlak=.26)
    xA = kf(t, [(tSAZ-.62, -260), (tSP-.14, 545), (tSP+.34, 552), (tBENS+.16, -420)], lambda u: u); xE = kf(t, [(tSAZ-.75, -170), (tSP-.10, 300), (tSP+.40, 292), (tBENS+.05, -330)], lambda u: u); gid = t > tSP+.37; ms = O.zarf(t, tSP-.11, .10, .15, .16); dur = s_(t, tSP-.18, tSP-.06)*(1-s_(t, tSP+.34, tSP+.46)); var_ = s_(t, tSAZ-.60, tSAZ-.15)*(1-s_(t, tBENS-.25, tBENS+.05)); sc = .60; mx = xE+(100 if not gid else -100)
    if tSAZ-.80 < t < tBENS+.2:
        yn = -1 if gid else 1; kisi(K, kam, 'E', xE, t, .56, yn, .80); MS.mesale(K, kam, wx(mx), wy(226)-8*abs(math.sin(xE*.013)), t, .80, var_); kisi(K, kam, 'A', xA, t, sc, yn, .80, dur, .15*ms)
        if True:                                      # mızrak: elinden, yüzünün önündeki suya; dönünce adamla birlikte döner, elinde gider (bir karede kaybolmaz)
            X, Y, zk = kam; e = lambda p: ((p[0]-X)*zk*S+W/2, (p[1]-Y)*zk*S+H/2); h_ = np.array((wx(xA+227*sc*yn), wy(626-473*sc))); u0 = h_+(34*yn, 210); u1 = np.array((wx(884), wy(722))); uc_ = u0*(1-ms)+u1*ms; dv = h_-uc_; dv /= np.hypot(*dv); n = np.array((-dv[1], dv[0])); son = h_+dv*190; al = var_
            cizgi(F, [e(son), e(uc_+dv*50)], 9*zk*S, LACI, .9*al); [cizgi(F, [e(son+n*q), e(uc_+dv*50+n*q)], 2.4*zk*S, ALTIN, al, E=E) for q in (-4., 4.)]; T_ = np.array([e(uc_), e(uc_+dv*40+n*12), e(uc_+dv*64), e(uc_+dv*40-n*12), e(uc_)]); m_ = np.zeros((H, W), np.uint8); cv2.fillPoly(m_, [np.round(T_*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m_ = m_.astype(f32)[..., None]/255*f32(al); F *= 1-m_*.9; F += m_*np.array(ALTIN, f32)*.45; cizgi(F, T_, 2.8*zk*S, (.5, .86, 1.), al, E=E)
    C('m_saz_orta', derin=1.0, bukum=egil(t, SY+420, 720, 34+70*math.exp(-3*max(0, t-kDUS)), .45, 1.1, 640), parlak=.30, ortu=.35, y=SY+560, sy=.72)
    if var_ > 0: ex, ey = mx, 190.; L_ = np.exp(-(((xx/S-ex)/620)**2+((yy/S-ey)/620)**2))*var_; F *= (1-.30*var_+.85*L_)[..., None]
    MS.su_halka(K, kam, wx(1240), wy(YW+4), t, kDUS, 4, 470, 1.5, .8); MS.su_halka(K, kam, wx(884), wy(724), t, tSP, 3, 210, 1.1); yuz(K, t, var_); MS.damlacik(K, kam, wx(884), wy(720), t, tSP, 40, 420, .5, 4, .8); MS.damlacik(K, kam, wx(1240), wy(YW), t, kDUS, 120, 860, .85, 2, .7)
    for i, (dx, t0) in enumerate(((-10, tSP-.10), (12, tSP+.10), (2, tSP+.30))):          # batık burnundan çıkan üç kabarcık
        v = t-t0
        if 0 < v < .34: cv2.circle(F, (int((1010+dx)*S), int((YW+8-5*v)*S)), max(1, int((5+16*v)*S)), (.62, .78, .90), max(1, int(1.8*S)), cv2.LINE_AA)
    C('m_saz_on', derin=1.35, bukum=egil(t, SY+690, 1200, 74+160*math.exp(-3*max(0, t-kDUS)), .5, 2.3, 900), parlak=.24, bul=3.2, ortu=.8, y=SY+860); return K, kam, lambda q: (SX, SY, 1.)
if __name__ == '__main__':
    from s_F2_bak import yaz, O_
    a = sys.argv[1:]
    def k_(t): K, _, _ = bataklik(t); return bitir(parla(isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0], .72, 16, .42), int(t*30))
    yaz([(v, k_(float(v))) for v in a[3:]], O_+a[0], int(a[1]), int(a[2])); print('kDUS tSAZ tSP tBENS tYEL tBEK kEV', kDUS, tSAZ, tSP, tBENS, tYEL, tBEK, kEV)

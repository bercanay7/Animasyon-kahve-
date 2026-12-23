"""Atın içi: karanlık tahta karın, kapağın dört kenarından sızan ışık, birbirine sokulmuş adamlar (yüzler ve giysiler gerçek mine levhalardan).
  import ic;  F = ic.ic(t, olay=[(0,'dinle'),(3.2,'suclu'),(5.5,'biz')], ses=3.2, isik=1., aci=None, kam=(960,540,1.))   -> BGR float32 kare (M.bitir'den önce)
Kendi dünyası: 1920x1080 birim; kam=(960,540,1.) bütün içerisi. Deneme: python ic.py CIKTI.jpg t [secenek=deger ..]"""
import numpy as np, cv2, math, json, os, functools
import motor as M
from motor import f32, W, H, S, kis, sg, io, cik, gur
from at_firca import gurultu, egri
# ad, x, y (iki gözün ortası), ölçek, dönme, derinlik (paralaks), sallanma evresi, kaş (-1 çatık, +1 kalkık), göz açıklığı. Sıra: arkadan öne
ADAM = [('kaptan', 1004, 470, .66, .02, -.04, 5.1, -.2, 1.), ('basli', 1150, 322, 1.02, .02, .00, 1.3, .3, 1.), ('genc', 846, 350, 1.14, -.02, .01, .4, .3, 1.), ('bitias', 556, 292, .98, -.05, .02, 2.2, -.3, .92), ('yarali', 1452, 312, 1.10, .04, .02, 3.1, .5, 1.),
        ('asker', 596, 606, 1.34, .03, .06, .9, -.5, .95), ('reis', 1672, 560, .98, .02, .07, 2.7, -.2, .92), ('usta', 280, 584, 1.20, .0, .08, 1.8, -.4, .9), ('suclu', 1290, 632, 1.36, .10, .09, 3.6, .9, 1.12)]
# gövdeler: boyun noktasının, gözlerin ortasına göre yeri (birim) ve ölçeği (birim / levha birimi)
GOVDE = dict(bitias=(-96, 268, 1.85), asker=(-74, 172, 1.95), suclu=(10, 186, 1.85), reis=(60, 268, 2.0), usta=(-60, 214, 2.1))
SIRA = {a[0]: i for i, a in enumerate(ADAM)}; GECIKME = (.09, .0, .035, .06, .02, .05, .01, .075, .03)
Z = json.load(open(f'{M.KLASOR}/i_zemin.json')); KAPAK = np.array(Z['kapak'], f32); KM = KAPAK.mean(0); SOL, SAG = float(KAPAK[[0, 3], 0].mean()), float(KAPAK[[1, 2], 0].mean())
SOG, SIC = np.array((1.0, .86, .80), f32), np.array((.80, .93, 1.0), f32)      # ortam ışığı, sızan gün ışığı (BGR)
@functools.lru_cache(None)
def zemin(): return cv2.imread(f'{M.KLASOR}/i_zemin.png').astype(f32)/255
def _egim(D, g=2.5, k=9): D = cv2.GaussianBlur(D, (0, 0), g); return -cv2.Sobel(D, cv2.CV_32F, 1, 0, ksize=3)*k, -cv2.Sobel(D, cv2.CV_32F, 0, 1, ksize=3)*k
@functools.lru_cache(None)
def parca(ad):
    """piramit: [(ölçek, renk+alfa ön çarpımlı, (kabartma, nx, ny, ten))], json"""
    p = f'{M.KLASOR}/i_{ad}'; im = cv2.imread(p+'.png', -1).astype(f32)/255; j = json.load(open(p+'.json')); d = cv2.imread(p+'_d.png').astype(f32)/255 if os.path.exists(p+'_d.png') else np.zeros((*im.shape[:2], 3), f32); D = d[..., 0]; kaba = ad.startswith('b_'); nx, ny = _egim(D, 9, 34 if kaba else 14); ten = np.zeros_like(D) if kaba else d[..., 1]
    if ad == 'b_suclu': v = im[..., :3]; ten = np.clip((v.min(2)-.42)*5, 0, 1)      # eli de ten gibi ışır
    R = np.dstack([im[..., :3]*im[..., 3:], im[..., 3]]); E = np.dstack([D, nx, ny, ten]); L = [(1., R, E)]; k = 1.
    while min(L[-1][1].shape[:2]) > 160: k /= 2; L.append((k, cv2.resize(L[-1][1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(L[-1][2], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)))
    return L, j
def kenar_uzak(x, y):      # kapağın kenarına uzaklık (birim)
    d = np.full(x.shape, 1e9, f32)
    for i in range(4): a, b = KAPAK[i], KAPAK[(i+1) % 4]; e = b-a; u = np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e @ e), 0, 1); d = np.minimum(d, np.hypot(x-a[0]-u*e[0], y-a[1]-u*e[1]))
    return d
def isik_haritasi(x, y, D, nx, ny, isik, aci, serit, titrek=1.):
    """x,y: iç dünyanın birimi. Döner: ortam, sızan ışık. Işık kapağın aralığından aşağıdan vurur; iki perde kalkar, aci ile yüzlerin üstünde gezer, kabartmaya göre bükülür."""
    dx, dy = KM[0]-x, (KM[1]-y)*1.1; d = np.hypot(dx, dy); lx, ly = dx/np.maximum(d, 60), dy/np.maximum(d, 60); lam = np.clip(.40+(nx*lx+ny*ly)*1.25, .06, 1.6); alt = lam*(1.0/(1+(d/235)**2.5)+.10/(1+(d/620)**3))
    s = np.zeros_like(alt); yu = 932-y; sn = np.clip(yu/140, 0, 1)*np.clip(1.15-yu/1150, 0, 1); ta = math.tan(aci)
    for xs, g in ((SOL, 1.), (SAG, .85)): u = (x-(xs+yu*ta+D*62))/(1+np.maximum(yu, 0)/900); s = s+g*(np.exp(-(u/16)**2)+np.exp(-(u/58)**2)*.22)*sn
    return .118*isik*(.42+.72*lam)*(.70+.6/(1+(d/560)**2)), alt*isik*titrek+s*serit
def boya_goz(o, x, y, en, rot, bx, by, kirp, acik, kas, ic, a=1.):
    """tek göz, fırça çizgisiyle. o: (h,w,4) üst örnekli alan (ön çarpımlı + alfa). en: göz genişliği. ic: burun hangi yanda (+1 sağ). bx,by: -1..1; kas: -1 çatık +1 kalkık"""
    c, s = math.cos(rot), math.sin(rot); X = lambda P: np.round(((np.asarray(P, np.float64)*(ic, 1)) @ np.array([[c, s], [-s, c]])*en+(x, y))*16).astype(np.int32)
    ac = max(0., 1-kirp)*acik; au = ac*(1-.30*max(0, by)+.10*max(0, -by)); al = ac*(1+.10*by); h, w = o.shape[:2]; mk = lambda: np.zeros((h, w), np.uint8)
    ust = egri([(-.52, .045), (-.36, .03-.155*au), (-.10, .02-.262*au), (.16, .02-.240*au), (.36, .04-.13*au), (.53, .10)], .02); alt = egri([(-.52, .045), (-.30, .05+.095*al), (.0, .06+.125*al), (.30, .08+.085*al), (.53, .10)], .02)
    r = .200; ix, iy = bx*.272*ic, by*.118-.022; ak = mk(); cv2.fillPoly(ak, [X(np.vstack([ust, alt[::-1]]))], 255, cv2.LINE_AA, 4); ir = mk(); cv2.ellipse(ir, tuple(int(v) for v in X([(ix, iy)])[0]), (int(r*en*16*(1-.13*abs(bx))), int(r*1.04*en*16)), math.degrees(rot), 0, 360, 255, -1, cv2.LINE_AA, 4); hl = mk(); cv2.circle(hl, tuple(int(v) for v in X([(ix-.07*ic, iy-.075)])[0]), int(.040*en*16), 255, -1, cv2.LINE_AA, 4)
    def cz(P, w0):      # kalınlığı değişen mürekkep çizgisi
        m = mk(); P = np.asarray(P); k = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(w0)), w0); t = np.gradient(P, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]; n = np.stack([-t[:, 1], t[:, 0]], 1)*(k/2)[:, None]; cv2.fillPoly(m, [X(np.vstack([P+n, (P-n)[::-1]]))], 255, cv2.LINE_AA, 4); return m.astype(f32)/255
    f = lambda m: m.astype(f32)/255 if m.dtype == np.uint8 else m; ak = f(ak); ir = f(ir)*ak; hl = f(hl)*ir; b = lambda m, q: cv2.GaussianBlur(m, (0, 0), max(.4, q*en)); golge = np.clip(b(cz(ust+(0, .06), [.03, .14, .18, .14, .03]), .035), 0, 1)*ak
    def kat(m, renk, g=1.):      # yalnız dolu dikdörtgende karıştırır
        bx_, by_, bw, bh = cv2.boundingRect((m > .004).astype(np.uint8))
        if not bw: return
        q = o[by_:by_+bh, bx_:bx_+bw]; m = np.clip(m[by_:by_+bh, bx_:bx_+bw], 0, 1)*f32(g*a); q *= (1-m)[..., None]; q += m[..., None]*np.array((*renk, 1.), f32)
    kat(b(cz(egri([(-.60, .0), (-.35, -.20), (.0, -.27), (.35, -.19), (.60, .06)], .03), [.02, .18, .24, .22, .06]), .055), (.50, .45, .48), .55); kat(b(cz(alt+(0, .06), [.02, .08, .10, .07, .02]), .04), (.52, .47, .50), .45)
    kat(ak, (.965, .955, .955)); kat(golge, (.40, .35, .38), .60); kat(ir, (.050, .040, .055)); kat(hl, (.88, .87, .87), .85*min(1, ac*1.3))
    kat(cz(ust, [.035, .085, .108, .10, .075, .03]), (.05, .038, .05)); kat(cz(alt, [.02, .034, .044, .036, .02]), (.10, .08, .10), .85); kat(cz(egri([(-.50, .035), (-.66, .10)], .03), [.05, .012]), (.06, .05, .06), .9)
    kv = -.135*au-.10*min(1, acik); kat(cz(egri([(-.40, kv+.07), (-.12, kv-.055), (.20, kv-.035), (.42, kv+.075)], .02), [.012, .032, .034, .012]), (.16, .12, .15), .80)      # kapak kıvrımı
    q = -.44-.05*max(0, kas); ds, k_ = -.05*min(0, kas)*2, -.10*kas; kat(b(cz(egri([(-.66, q+.17+.06*kas), (-.38, q-.015), (.02, q-.03+ds*.5), (.40, q+.055+ds+k_*.6), (.58, q+.125+ds*1.6+k_)], .02), [.02, .085, .115, .105, .04]), .012), (.13, .095, .12), .82)
def _yer(i, t, g):      # adamın o anki yeri: gemi gibi hafif sallanma
    ad, x, y, sc, rot, q, e, kas, acik = ADAM[i]; return x+g*(5*math.sin(t*1.55+e*.35)+2.2*gur(t, e, .7)), y+g*(2.6*math.sin(t*3.1+e)+1.4*gur(t, e+5, .8)), sc, rot+g*(.012*math.sin(t*1.55+e*.35+.6)+.008*gur(t, e+9, .5))
def bakisi(i, t, hedef):
    """i. adamın hedefe bakışı (-1..1). hedef: 'dinle' | 'biz' | 'suclu' | 'kapak' | adam adı | (x,y)"""
    ad, x, y, *_ = ADAM[i]
    if hedef == 'biz': return (-.06 if x > 960 else .06), .04
    if hedef == 'dinle':      # dışarıyı dinler: gözler yukarıda ve dışa dönük; arada bir yer değiştirir
        e = ADAM[i][6]; n = math.floor(t*.42+e); r = np.random.default_rng(int(n*13+i*101)); d = -1. if x < 985 else 1.; return ((d*.85, -.75), (d*.55, -1.), (d*.95, -.45), (d*.7, -.9))[int(r.integers(4))]
    if hedef == ad: return .05, .75      # kendi önüne
    p = KM if hedef == 'kapak' else (ADAM[SIRA[hedef]][1], ADAM[SIRA[hedef]][2]+20) if isinstance(hedef, str) else hedef; dx, dy = (p[0]-x)/170, (p[1]-y)/250; r = max(1., math.hypot(dx, dy)); return kis(dx/r*1.06, -1, 1), kis(dy/r, -1, 1)
def goz_durumu(i, t, olay, ses):
    """olaylar listesinden bakış, kırpma, baş dönmesi. Göz önce gider (85 ms), baş arkadan gelir."""
    ad = ADAM[i][0]; gec = GECIKME[i]; hy = olay[0][1]; son = None; b = bakisi(i, t, hy); bas = 0.
    for t0, h in olay[1:]:
        if t < t0+gec: break
        u = M.git(kis((t-t0-gec)/.085)); b1, b0 = bakisi(i, t, h), bakisi(i, t0, hy); b = (b0[0]+(b1[0]-b0[0])*u, b0[1]+(b1[1]-b0[1])*u); son, hy = t0, h; bas = (0. if h in ('dinle', 'biz') else b1[0])*io(kis((t-t0-gec-.05)/.42))
    e = ADAM[i][6]; T = 3.1+.9*math.sin(e*7); f = (t+e*1.9) % T; k = math.exp(-((f-.09)/.055)**2) if f < .3 else 0.      # kırpma: sese yakınken kimse kırpmaz
    if son is not None and hy != 'dinle' and t-son < 2.6 or ses is not None and -.1 < t-ses < 2.6: k = 0.
    if ses is not None and ad == 'suclu' and t > ses: k = -.16*math.exp(-(t-ses)*.8)
    return b, k, bas
def cevrim(kam, q): x, y, z = kam; return 960+(x-960)*(1+q), 540+(y-540)*(1+q*.7), z*(1+q*(z-1)*.6)      # derinliğe göre kamera
def _koy(F, ad, kam, q, x, y, sc, rot, isikci, arka=1., gol=.55, mil=None, ozel=None):
    """ışıklı katman: parçanın mili (x,y)'ye oturur"""
    L, j = parca(ad); kx, ky, kz = cevrim(kam, q); zs = kz*S; g = sc*zs; k, R, E = [c for c in L if c[0] >= min(1., g*.98)][-1]; mx, my = [v*k for v in (mil or j['mil'])]; g2 = g/k; c, sn = math.cos(rot)*g2, math.sin(rot)*g2; m = np.array([[c, -sn, 0], [sn, c, 0]], np.float64); m[:, 2] = np.array(((x-kx)*zs+W/2, (y-ky)*zs+H/2))-m[:, :2] @ (mx, my); h_, w_ = R.shape[:2]; C = m[:, :2] @ np.array([[0, w_, 0, w_], [0, 0, h_, h_]], np.float64)+m[:, 2:]; x0, y0, x1, y1 = max(0, int(C[0].min())-2), max(0, int(C[1].min())-2), min(W, int(C[0].max())+3), min(H, int(C[1].max())+3)
    if x1-x0 < 2 or y1-y0 < 2: return
    m[:, 2] -= (x0, y0); r = np.clip(cv2.warpAffine(R, m, (x1-x0, y1-y0), flags=cv2.INTER_CUBIC if g2 > 1.15 else cv2.INTER_LINEAR), 0, 1); d = cv2.warpAffine(E, m, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR); al = r[..., 3:]; px, py = (M.xx[y0:y1, x0:x1]-W/2)/zs+kx, (M.yy[y0:y1, x0:x1]-H/2)/zs+ky
    o, s = isikci(px, py, d[..., 0], d[..., 1], d[..., 2]); ten = d[..., 3]; lum = (r[..., :3] @ np.array([.114, .587, .299], f32))/np.maximum(al[..., 0], .02); em = np.clip(lum, .02, 1)**(np.clip(.95-o-s, 0, 1)*.85); f = F[y0:y1, x0:x1]
    I = ozel(px, py, o, s) if ozel else (o[..., None]*SOG*(1.25+.55*ten[..., None])+s[..., None]*SIC*1.12)*(em*ten+(1-ten))[..., None]*arka
    if gol: q = 4 if min(al.shape[:2]) > 60 else 1; b = cv2.GaussianBlur(cv2.resize(al[..., 0], (max(2, al.shape[1]//q), max(2, al.shape[0]//q)), interpolation=cv2.INTER_AREA), (0, 0), 14*zs/q); f *= 1-gol*cv2.resize(b, (al.shape[1], al.shape[0]), interpolation=cv2.INTER_LINEAR)[..., None]
    f *= 1-al; f += r[..., :3]*np.minimum(I, 1.25)
def ic(t=0., olay=((0., 'dinle'),), ses=None, isik=1., aci=None, serit=1., kam=(960., 540., 1.), salla=1., goz_isik=.70, karanlik=0., pala=True):
    """olay: [(zaman, hedef)..]; ses: demir sesinin zamanı (kılıç kapağa düşer, suçlu donar). isik: aralıktan sızan ışığın gücü. aci: ışık perdesinin yatıklığı (radyan; None: at yürürken kendisi gezer). serit: perdenin gücü.
    karanlik: 0..1, 1'de yalnız göz akları kalır. salla: tekerlek sallantısı (durunca 0'a indir). goz_isik: karanlıkta göz akının parlaklığı."""
    if aci is None: aci = .52*math.sin(t*.62-.9)+.10*gur(t, 3, .8)
    isik, serit = isik*(1-karanlik), serit*(1-karanlik); tt = 1+.06*gur(t, 21, 3.); X, Y, z = cevrim(kam, 0.); zz = z*S; gx, gy = (M.xx-W/2)/zz+X, (M.yy-H/2)/zz+Y; isikci = lambda x, y, D, nx, ny: isik_haritasi(x, y, D, nx, ny, isik, aci, serit, tt)
    A = zemin(); k = Z['olcek']; w = cv2.warpAffine(A, np.array([[zz/k, 0, W/2-X*zz], [0, zz/k, H/2-Y*zz]], np.float64), (W, H), flags=cv2.INTER_LINEAR if zz/k <= 1.1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    if zz/k > 2.2:      # aralığa girerken: tahtanın pikselleri sırıtmasın, mercek gibi yumuşar
        sg_ = .62*zz/k; q = max(1, int(sg_/2.2)); w = cv2.resize(cv2.GaussianBlur(cv2.resize(w, (W//q, H//q), interpolation=cv2.INTER_AREA), (0, 0), sg_/q), (W, H), interpolation=cv2.INTER_CUBIC)
    q = 4; g4x, g4y = gx[::q, ::q], gy[::q, ::q]; o, s = isikci(g4x, g4y, 0., 0., -.28); kd = kenar_uzak(g4x, g4y); s = s+(1.0*np.exp(-kd/11)+.26*np.exp(-kd/48))*isik*tt; o, s = [cv2.resize(np.ascontiguousarray(v), (W, H), interpolation=cv2.INTER_LINEAR) for v in (o, s)]; F = w*(o[..., None]*2.9*SOG+s[..., None]*1.1*SIC)
    # kapağın dört kenarı: tahtanın arasından sızan, düzensiz ince ışık
    P = (KAPAK-(X, Y))*zz+(W/2, H/2); m = np.zeros((H, W), f32); r = np.random.default_rng(5)
    for i, g in enumerate((.60, .85, 1., .80)):
        a, b = P[i], P[(i+1) % 4]; n = 90; u = np.linspace(0, 1, n); e = (b-a)/max(1e-6, np.linalg.norm(b-a)); nn = np.array((-e[1], e[0])); L = a*(1-u[:, None])+b*u[:, None]+nn*(np.convolve(r.normal(size=n+14), np.ones(15)/15, 'valid')*2.6*zz)[:, None]; p1 = np.convolve(r.normal(size=n+8), np.ones(9)/9, 'valid')*2.4; p2 = np.convolve(r.normal(size=n+24), np.ones(25)/25, 'valid')*4; par = np.clip(.86+.42*p2+.08*np.sin(t*2.1+u*9+i*2), .22, 1.15)
        if i in (1, 3): v = u if i == 1 else 1-u; par = par*(1-.88*np.exp(-((v-.24)/.040)**2)-.88*np.exp(-((v-.76)/.045)**2))      # kuşakların altında ışık kesilir
        kal = np.clip(3.1+1.5*p1, 1.3, 6.5)*zz*(1.35 if i == 2 else 1.)*np.clip(np.minimum(u, 1-u)*26, .25, 1); c_ = np.zeros((H, W), f32)
        for v in range(n-1): c1, c2 = L[v], L[v+1]; q_ = np.array([c1+nn*kal[v]/2, c2+nn*kal[v+1]/2, c2-nn*kal[v+1]/2, c1-nn*kal[v]/2]); cv2.fillPoly(c_, [np.round(q_*16).astype(np.int32)], float(par[v]*g), cv2.LINE_8, 4)
        m = np.maximum(m, c_)
    m = cv2.GaussianBlur(m, (0, 0), .7*zz); F += (m*1.45*min(1.2, isik)*tt)[..., None]*np.array((.90, .97, 1.), f32)
    for i, (ad, x_, y_, s_, r_, qd, e_, kas, acik) in enumerate(ADAM):
        x, y, sc, rot = _yer(i, t, salla); (bx, by), kp, bas = goz_durumu(i, t, olay, ses); arka = .30 if ad == 'kaptan' else .70+.30*min(1, qd/.06); u = 1e9
        if ses is not None and ad == 'suclu' and t > ses: u = t-ses; y -= 8*math.exp(-u*5)*math.sin(min(u, .4)*7.8); rot += .02*M.yay(u, 3., 6.)
        if ad in GOVDE: gx_, gy_, gs = GOVDE[ad]; _koy(F, 'b_'+ad, kam, qd-.004, x+gx_-(x-x_)*.4, y+gy_-(y-y_)*.5, gs/3, (rot-r_)*.35, isikci, arka)
        x += bas*11; rot += bas*.045; _koy(F, ad, kam, qd, x, y, sc, rot, isikci, arka); kx, ky, kz = cevrim(kam, qd); zs = kz*S; g = sc*zs; j = parca(ad)[1]; R = np.array([[math.cos(rot), -math.sin(rot)], [math.sin(rot), math.cos(rot)]])*g
        for ex, ey, en, er in j['goz']:
            p = R @ (ex-j['mil'][0], ey-j['mil'][1])+((x-kx)*zs+W/2, (y-ky)*zs+H/2); e = en*1.30*g; ss = 3 if e < 42 else 2 if e < 240 else 1; rr = int(e*.86)+3; X0, Y0 = int(p[0])-rr, int(p[1])-rr; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*rr), min(H, Y0+2*rr)
            if a1 <= a0 or b1 <= b0: continue
            T = np.zeros((2*rr*ss, 2*rr*ss, 4), f32); boya_goz(T, (p[0]-X0)*ss, (p[1]-Y0)*ss, e*ss, er+rot, bx, by, max(0, kp), acik*(1-min(0, kp)*1.6), kas, 1 if ex < j['mil'][0] else -1); T = (cv2.resize(T, (2*rr, 2*rr), interpolation=cv2.INTER_AREA) if ss > 1 else T)[b0-Y0:b1-Y0, a0-X0:a1-X0]; f = F[b0:b1, a0:a1]
            o, s = isikci((M.xx[b0:b1, a0:a1]-W/2)/zs+kx, (M.yy[b0:b1, a0:a1]-H/2)/zs+ky, .62, 0., -.1); kendi = np.minimum((o[..., None]*1.8*SOG+s[..., None]*SIC)*arka, 1.05); li = np.maximum(kendi, goz_isik*(.72+.28*arka)*np.array((1., .95, .92), f32)); par = np.clip((T[..., :3].mean(2)/np.maximum(T[..., 3], .02)-.55)*3, 0, 1)[..., None]
            f *= 1-T[..., 3:]; f += T[..., :3]*(li*par+kendi*(1-par))
    if pala: _pala(F, t, ses, kam, isikci, isik)
    # hale ve havadaki toz perdeleri
    kc = cv2.resize(m, (W//4, H//4), interpolation=cv2.INTER_AREA); h1, h2 = [cv2.resize(cv2.GaussianBlur(kc, (0, 0), v*zz), (W, H)) for v in (2.6, 15)]; F += ((h1*.75+h2*2.3)*isik*tt)[..., None]*SIC; pr = np.zeros_like(g4x)
    for a, b, g in ((KAPAK[0], KAPAK[3], 1.), (KAPAK[1], KAPAK[2], .85)):
        for v in (0., .33, .66, 1.): p = a*(1-v)+b*v; yu = p[1]-g4y; pr = pr+g*np.exp(-((g4x-p[0]-yu*math.tan(aci))/(16+yu*.05))**2)*np.clip(yu/60, 0, 1)*np.exp(-np.clip(yu, 0, None)/430)*.25
    F += (cv2.resize(pr*(1+.35*gurultu(H//4, W//4, 26*S, 7)), (W, H), interpolation=cv2.INTER_LINEAR)*.15*serit*isik)[..., None]*SIC
    return F
def _pala(F, t, ses, kam, isikci, isik):
    """suçlunun kılıcı: kabzası elinde; ses anında ucu düşer, kapağın tahtasına çarpar, bir iki kez seker, üstünden ışık kayar"""
    x, y = 1012., 1022.; kalk, yat = 1.16, .74      # kabzanın yeri; ucu havada / kapağın üstünde (radyan)
    u = 0. if ses is None or t < ses-.20 else kis((t-ses+.20)/.20)**2.2; rot = kalk+(yat-kalk)*u+(.012*gur(t, 4, .8) if u < 1 else 0.)
    if ses is not None and t > ses: v = t-ses; rot += .075*abs(math.sin(v*15))*math.exp(-v*5.5)
    par = 0. if ses is None or t < ses else math.exp(-(t-ses)*2.4); gz = -.15+1.4*(t-(ses or 0))/.5
    def ozel(px, py, o, s):
        b = kenar_uzak(px.astype(f32), py.astype(f32)); I = o[..., None]*1.5*SOG+(s*.7+isik*(.95*np.exp(-b/15)+.30*np.exp(-b/70)))[..., None]*SIC
        return I+(par*1.9*np.exp(-((px-(1000-300*gz))/38)**2))[..., None]*np.array((.95, .97, 1.), f32) if par > .01 else I
    _koy(F, 'pala', kam, .06, x, y, .35, rot, isikci, gol=.6, ozel=ozel)
if __name__ == '__main__':
    import sys, time
    kw = dict(q.split('=', 1) for q in sys.argv[3:]); kw = {a: eval(b) for a, b in kw.items()}; t0 = time.time(); F = ic(float(sys.argv[2]), **kw); print(round(time.time()-t0, 2), 'sn'); cv2.imwrite(sys.argv[1], M.bitir(F, 0, .8), [1, 92])

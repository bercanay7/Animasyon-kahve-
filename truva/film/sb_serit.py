"""Beyaz mine ad şeritleri, gerçek levhadaki PRIAMVS / SVNON / TROIA şeritleri gibi: s_serit_bos (filmin son görüntüsü), s_serit_priamvs, s_harf_1..7.
  python sb_serit.py bos | priamvs"""
import sys, numpy as np, cv2
from motor import egri
from sb_parca import yaz, mor, sdf
f32 = np.float32; R = lambda *q: np.array(q, f32); SIY = R(.098, .078, .086)
def yum(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def bl(x, s, sy=None): return cv2.GaussianBlur(x, (0, 0), float(s), sigmaY=float(sy or s))
def lerp(a, b, u): return a+(b-a)*u
def gur(h, w, ox, oy, t):                                # yönlü gürültü, sapması 1
    r = np.random.default_rng(t); g = bl(r.normal(size=(int(h/oy)+6, int(w/ox)+6)).astype(f32), 1.); g = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); return (g-g.mean())/g.std()
def oyn(x, ol, t): r = np.random.default_rng(t); n = int((x[-1]-x[0])/ol)+6; return np.interp(x, np.linspace(x[0], x[-1], n), cv2.GaussianBlur(r.normal(size=(n, 1)).astype(np.float64), (1, 0), 0, sigmaY=1.)[:, 0])*1.6
def serit(W, H, ust, alt, sol, sag, tohum=1, altin=.125, tasma=(.0, .0), kuyruk=None, cam=1.):
    """W,H: px. ust/alt: kenar eğrileri [(x,y)..] px. sol/sag: uç eğrileri (yukarıdan aşağı). altin: altın şeridin yüksekliğe oranı. kuyruk: arkaya kıvrılan uç çokgeni -> BGR 0..1, alfa"""
    X = np.arange(W, dtype=np.float64); U, A = egri(ust, 400), egri(alt, 400); yu, ya = np.interp(X, U[:, 0], U[:, 1]), np.interp(X, A[:, 0], A[:, 1]); h0 = float(np.median(ya-yu)); b = h0/100.      # b: şerit yüksekliğinin yüzde biri
    yu = yu+oyn(X, 55*b, tohum)*.75*b+oyn(X, 12*b, tohum+1)*.26*b+oyn(X, 3.5*b, tohum+6)*.09*b; ya = ya+oyn(X, 60*b, tohum+2)*.85*b+oyn(X, 12*b, tohum+3)*.30*b+oyn(X, 3.5*b, tohum+7)*.10*b; Y = np.arange(H, dtype=np.float64); L, S = egri(sol, 120), egri(sag, 120); xl = np.interp(Y, L[:, 1], L[:, 0])+oyn(Y, 16*b, tohum+4)*.9*b+oyn(Y, 4*b, tohum+8)*.14*b; xr = np.interp(Y, S[:, 1], S[:, 0])+oyn(Y, 16*b, tohum+5)*.8*b+oyn(Y, 4*b, tohum+9)*.12*b
    XX, YY = np.meshgrid(X.astype(f32), Y.astype(f32)); m = ((YY > yu[None]) & (YY < ya[None]) & (XX > xl[:, None]) & (XX < xr[:, None])).astype(np.uint8); s = bl(np.clip(sdf(m), -40*b, 60*b), .9*b); ic = yum(s, -.35*b, .35*b)      # içeri artı uzaklık
    v = ((YY-yu[None])/(ya-yu)[None]*2-1).astype(f32); fk = lambda ox, oy, t: gur(H, W, ox*b, oy*b, tohum+t); eg_ = lambda q, ref: cv2.remap(q, XX, (YY-ref[None]+np.mean(ref)).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); ort = (yu+ya)/2      # eg_: dokuyu şeridin eğimine oturtur
    # beyaz mine: kalınlık = akmış bulut + az fırça izi; ince yerden alttaki karanlık lila gibi geçer
    wx, wy = fk(40, 30, 16)*9*b, fk(40, 30, 17)*6*b; sar = lambda q: cv2.remap(q, (XX+wx).astype(f32), (YY+wy).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); b1, b2, b3 = sar(fk(58, 26, 10)), sar(fk(19, 10, 11)), sar(fk(6.5, 4.2, 12)); bulut = .60*b1+.42*b2+.20*b3; izi = eg_(.6*fk(52, 1.7, 13)+.4*fk(20, 1.1, 14), ort)
    kal = .690+.128*bulut+.022*izi+.13*np.clip(1-v*v*1.25, -.6, 1)-.10*np.clip(b2+.4*b1-.7, 0, 2)*np.abs(v); kal = kal-.50*np.exp(-np.clip(s, 0, None)/(3.2*b))-.20*np.exp(-np.clip(s, 0, None)/(15*b))
    kal = kal-(np.exp(-((np.abs(np.mod(YY-yu[None]*.55-ya[None]*.45+2.2*b*np.sin(XX/(47*b)), 13.5*b)-6.7*b))/(.55*b))**2)*.12*yum(b1+.5*b2, .1, 1.6)*(np.abs(v) < .80)).astype(f32)*cam      # alttaki deniz çizgileri, camın inceldiği yerde
    T = lerp(R(.500, .440, .478), R(.735, .705, .735), yum(kal, .10, .50)[..., None]); T = lerp(T, R(.868, .860, .882), yum(kal, .42, .76)[..., None]); T = lerp(T, R(.945, .945, .953), yum(kal, .70, 1.0)[..., None])
    # kabarık kenar: ışık soldan yukarıdan
    sx, sy = cv2.Sobel(bl(np.clip(s, 0, 7*b), 1.6*b), cv2.CV_32F, 1, 0)/8, cv2.Sobel(bl(np.clip(s, 0, 7*b), 1.6*b), cv2.CV_32F, 0, 1)/8; T = T*(1+(.13*(sx*.5+sy*.85))[..., None]); T = T*(1+.006*fk(1.4, 1.1, 15)[..., None]); kb_ = bl(kal, 1.6*b); T = T*(1+np.clip((cv2.Sobel(kb_, cv2.CV_32F, 1, 0)*.5+cv2.Sobel(kb_, cv2.CV_32F, 0, 1)*.85)*b*.55, -.05, .05)[..., None])
    # altın: iki uçtan sivrilen, tel tel sürülmüş, yer yer aşınmış; bir ucu şeritten taşar
    AL = np.zeros((H, W), f32)
    for j, (yk, yon) in enumerate(((yu, 1), (ya, -1))):
        x0, x1 = (L[0, 0], S[0, 0]) if j == 0 else (L[-1, 0], S[-1, 0]); x0 = np.interp(yk[int(np.clip(x0, 0, W-1))], Y, xl); x1 = np.interp(yk[int(np.clip(x1, 0, W-1))], Y, xr); x0, x1 = x0-tasma[0]*h0*(1 if j else -.25), x1+tasma[1]*h0*(-.35 if j else 1); u = np.clip((X-x0)/(x1-x0), 0, 1); kl = altin*h0*(np.clip(u*4.2, 0, 1)**.75)*(np.clip((1-u)*5.5, 0, 1)**.70)*np.clip(1+.24*oyn(X, 85*b, tohum+20+j)+.07*oyn(X, 13*b, tohum+22+j)+.03*oyn(X, 3*b, tohum+26+j), .35, 1.5); o = yk+yon*(altin*h0*.5+1.0*b+.9*b*oyn(X, 70*b, tohum+24+j)); g = (YY-o[None])/np.maximum(kl, 1e-3)[None]*2; ici = (u > 0) & (u < 1) & (kl > .3); g = np.where(ici[None], g, 99).astype(f32)
        tel = eg_(.42*fk(95, .95, 30+j)+.33*fk(38, .55, 32+j)+.36*fk(13, .36, 38+j), o); as_ = eg_(fk(40, 9, 34+j)*.60+fk(9, 2.6, 36+j)*.42, o)+tel*.42; dolu = yum(as_, -1.35, -.45); ben = fk(1.5, 1.0, 44+j); kn = np.clip((1-np.abs(g))*np.maximum(kl, 1)[None]/2/(.50*b)+.15*tel, 0, 1).astype(f32)*(np.abs(g) < 1.02); al = (kn*np.clip(.10+.90*dolu-.55*yum(ben-.6*dolu, 1.1, 1.9), 0, 1)).astype(f32)
        ton_ = np.clip(.54+.21*tel+.17*b2+.11*b3+.08*ben, 0, 1); C = lerp(R(.290, .455, .575), R(.500, .670, .775), ton_[..., None]); C = lerp(C, R(.70, .845, .915), (np.exp(-((g*yon+.50)/.34)**2)*np.clip(.35+.38*tel, 0, .8))[..., None]); kr = np.exp(-((np.abs(g)-1)*np.maximum(kl, 1)[None]/2/(.40*b))**2)*np.where(g*yon > 0, .70, .30)*(np.abs(g) < 1.8); T = T*(1-al[..., None])+C*al[..., None]; T = lerp(T, R(.175, .235, .315), (kr*np.clip(dolu, .15, 1)*np.clip(.80+.3*fk(12, 3, 46+j), .2, 1)).astype(f32)[..., None]); gy = np.clip(g*yon-1, 0, 6)*np.maximum(kl, 1)[None]/2; T = T*(1-(np.exp(-gy/(1.6*b))*((g*yon > 1) & (g*yon < 9))*.16*dolu).astype(f32)[..., None]); AL = np.maximum(AL, np.clip(np.where(np.abs(g) < 1.25, 1, 0)*np.clip(al*1.3+kr, 0, 1), 0, 1)*np.clip(kl/(.5*b), 0, 1)[None])
    # sağ uçta katın çizgisi (gerçek şeritteki mor-gri kenar), solda yumuşak incelme
    dr = (xr[:, None]-XX)/b; T = lerp(T, R(.375, .300, .345), (np.exp(-((dr-2.2)/1.35)**2)*.66*yum(np.abs(v), 1.02, .55)*np.clip(.75+.3*fk(5, 20, 40), .2, 1)).astype(f32)[..., None]); T = T*(1-(np.exp(-np.clip(dr-3.4, 0, None)/5.5)*.10*(dr > 3.4)).astype(f32)[..., None])
    # fırının izleri: iğne deliği, kabarcık, çizik, toz
    r = np.random.default_rng(tohum+50); T = np.ascontiguousarray(T.astype(f32)); ys, xs = np.where((np.abs(v) < .66) & (s > 9*b)); pit = np.zeros((H, W), f32); ace = np.zeros((H, W), f32)
    for i in r.integers(0, len(ys), max(3, int(W/(150*b)*cam*1.3))):      # birkaç dökük: eğri, küçük, dibi koyu
        x, y, q = xs[i], ys[i], r.uniform(.35, .95)*b; t = np.linspace(0, 2*np.pi, 22)[:-1]; e = r.uniform(.45, .8); a_ = r.uniform(-.9, .9); rr = 1+.22*np.sin(t*2+r.uniform(0, 6))+.14*np.sin(t*3+r.uniform(0, 6)); P = np.stack([q*rr*np.cos(t), q*rr*e*np.sin(t)], 1) @ np.array([[np.cos(a_), np.sin(a_)], [-np.sin(a_), np.cos(a_)]]); cv2.fillPoly(pit, [np.round((P+(x, y))*16).astype(np.int32)], 1., cv2.LINE_AA, 4); cv2.fillPoly(ace, [np.round((P*1.35+(x+.22*q, y+.30*q))*16).astype(np.int32)], 1., cv2.LINE_AA, 4)
    T = lerp(T, R(.985, .985, .99), (ace*.75)[..., None]); T = lerp(T, R(.235, .175, .235), (bl(pit, .12*b)*.88)[..., None])
    toz = np.zeros((H, W), f32); n = int(H*W/(260*b*b)); px, py, pr = r.integers(0, W, n), r.integers(0, H, n), r.random(n)
    for x, y, q in zip(px, py, pr): cv2.circle(toz, (int(x*8), int(y*8)), int((.09+.20*q**4)*b*8), float(1 if q > .45 else -1), -1, cv2.LINE_AA, 3)
    T = T+np.where(toz > 0, toz*.055, toz*.15)[..., None]
    cz = np.zeros((H, W), f32)
    for _ in range(int(9*cam*W/(560*b)*5.6)):
        x, y, t, l = r.uniform(0, W), r.uniform(0, H), r.uniform(-.5, .5)+(np.pi/2 if r.random() < .3 else 0), r.uniform(5, 32)*b; q = np.linspace(-.5, .5, 18); eg = r.normal(0, .09)*l; P = np.stack([x+q*l*np.cos(t)-eg*np.cos(q*3)*np.sin(t), y+q*l*np.sin(t)+eg*np.cos(q*3)*np.cos(t)], 1); cv2.polylines(cz, [np.round(P*8).astype(np.int32)], False, float(r.choice([-1, 1], p=[.62, .38]))*r.uniform(.25, .9), max(1, int(round(.14*b))), cv2.LINE_AA, 3)
    cz = bl(cz, .13*b)*1.5; T = T+np.where(cz > 0, cz*.05, cz*.13)[..., None]*R(1, 1.02, 1)
    x = r.uniform(.60, .74)*W; P = [(x, np.interp(x, X, yu)+16*b), (x+1.5*b, np.interp(x, X, yu)+36*b), (x-2.6*b, np.interp(x, X, yu)+61*b), (x-1.2*b, np.interp(x, X, ya)-15*b)]; k = np.zeros((H, W), f32); cv2.polylines(k, [np.round(egri(P, 60)*8).astype(np.int32)], False, 1., max(1, int(round(.20*b))), cv2.LINE_AA, 3); k = np.clip(bl(k, .16*b)*1.7, 0, 1)*np.clip(.65+.4*fk(9, 9, 60), .1, 1); T = lerp(T, R(.44, .39, .425), (k*.60*cam)[..., None])      # kılcal çatlak
    # dış çizgi: ince, lila-siyah
    kn = np.exp(-(np.clip(s+.25*b, 0, 99*b)/(.70*b))**2); T = lerp(T, R(.19, .150, .172), (np.clip(kn*np.where(s < 0, .97, .88), 0, 1)*np.where(s < 1.4*b, 1, 0)).astype(f32)[..., None]); al = yum(s, -1.15*b, -.55*b); T = np.where(((s < -.55*b) & (AL < .2))[..., None], R(.13, .10, .118), T); al = np.maximum(al, bl(AL, .10*b)*(s < 0))
    if kuyruk is not None:                               # arkaya kıvrılan uç, gölgede
        km = np.zeros((H, W), np.uint8); cv2.fillPoly(km, [np.round(np.asarray(kuyruk)*16).astype(np.int32)], 1, 8, 4); ks = bl(np.clip(sdf(km), -40*b, 60*b), .9*b); kk = .40+.12*bulut+.05*izi-.40*np.exp(-np.clip(ks, 0, None)/(4*b)); K = lerp(R(.36, .305, .335), R(.660, .635, .660), yum(kk, .05, .62)[..., None]); gol = bl(m.astype(f32), 5*b); K = K*(1-.62*np.clip(cv2.warpAffine(gol, R([1, 0, 1*b], [0, 1, 5*b]), (W, H)), 0, 1)[..., None]); kn = np.exp(-(np.clip(ks+.25*b, 0, 99*b)/(.70*b))**2); K = lerp(K, R(.19, .150, .172), (kn*np.where(ks < 0, .97, .88)*(ks < 1.4*b)).astype(f32)[..., None]); ka = yum(ks, -1.15*b, -.55*b); K = np.where((ks < -.55*b)[..., None], R(.13, .10, .118), K); T = T*al[..., None]+K*(1-al[..., None]); al = np.maximum(al, ka)
    return np.clip(T, 0, 1), al.astype(f32)
def bos(ol=2):
    """son görüntü: 1 birim = 1080p'de 1 piksel; şerit 1700 birim, dosya ol kat"""
    W, H = 1800, 470; k = lambda P: [(x*ol, y*ol) for x, y in P]
    ust = [(0, 108), (90, 88), (320, 62), (620, 78), (900, 104), (1200, 122), (1480, 112), (1720, 84), (1800, 72)]; alt = [(0, 392), (110, 372), (330, 352), (620, 366), (900, 394), (1200, 412), (1480, 402), (1700, 376), (1800, 362)]
    T, a = serit(W*ol, H*ol, k(ust), k(alt), k([(128, 0), (118, 80), (92, 150), (74, 230), (56, 320), (44, 390), (40, 470)]), k([(1752, 0), (1746, 90), (1738, 160), (1722, 240), (1712, 320), (1700, 390), (1696, 470)]), tohum=11, altin=.088, tasma=(.05, .10)); yaz('s_serit_bos', (T*255+.5).astype(np.uint8), a, 0, 0, (900, 238), ol); mor('s_serit_bos', 'p_bos.jpg', 1800, (30, 22, 26))
# ---------- gerçek levhadaki PRIAMVS'un harfleri (1584 px'lik bakıştan okunan fırça vuruşları): [(noktalar, kalınlıklar)]
HARF = [('P', [([(286, 112), (303, 119), (296, 180), (287, 240), (279, 292)], [22, 33, 33, 30, 27]), ([(236, 283), (256, 291), (290, 293), (324, 301)], [7, 16, 17, 8]), ([(300, 118), (345, 114), (384, 132), (402, 168), (396, 208), (368, 234), (336, 236), (314, 216)], [16, 15, 22, 31, 30, 21, 13, 7])]),
        ('R', [([(481, 134), (478, 200), (470, 292)], [29, 31, 28]), ([(438, 133), (458, 130), (490, 136)], [8, 16, 15]), ([(431, 289), (452, 297), (482, 297), (503, 289)], [8, 15, 15, 7]), ([(484, 134), (526, 133), (553, 154), (552, 184), (526, 203), (490, 207)], [14, 15, 25, 25, 16, 9]), ([(498, 206), (528, 236), (556, 282), (584, 313), (609, 322)], [10, 17, 21, 17, 6])]),
        ('I', [([(645, 152), (642, 220), (638, 304)], [30, 31, 29]), ([(588, 136), (606, 152), (642, 158), (690, 148)], [6, 14, 18, 7]), ([(588, 321), (612, 308), (642, 304), (677, 318)], [7, 15, 18, 9])]),
        ('A', [([(747, 134), (722, 226), (692, 331)], [12, 11, 10]), ([(744, 128), (762, 188), (786, 270), (806, 320), (824, 352)], [20, 33, 36, 31, 7]), ([(704, 268), (736, 262), (776, 270)], [8, 9, 9])]),
        ('M', [([(836, 330), (862, 252), (904, 160)], [7, 13, 15]), ([(904, 154), (918, 210), (936, 296)], [22, 33, 27]), ([(938, 300), (960, 238), (990, 180)], [12, 12, 14]), ([(990, 176), (1002, 246), (1020, 344)], [22, 34, 31]), ([(998, 346), (1024, 358), (1052, 363), (1075, 356)], [10, 17, 14, 6])]),
        ('V', [([(1080, 208), (1106, 288), (1136, 396)], [31, 32, 7]), ([(1208, 216), (1180, 290), (1136, 396)], [21, 17, 6]), ([(1043, 213), (1072, 206), (1114, 207)], [7, 15, 8]), ([(1170, 212), (1204, 211), (1243, 219)], [7, 15, 7])]),
        ('S', [([(1364, 262), (1352, 236), (1322, 216), (1292, 224), (1280, 252), (1292, 284), (1322, 308), (1342, 340), (1336, 378), (1308, 400), (1276, 390), (1254, 362)], [19, 21, 21, 24, 27, 29, 29, 27, 23, 21, 21, 18])])]
def priamvs(ol=20):
    """178r'deki yerinde (baskı birimi). Harfler gerçek levhadakiler; şerit baskıdaki biçimde, arkaya kıvrılan ucu var"""
    X0, Y0, W, H = 280., 512., 112, 86; k = lambda P: [((x-X0)*ol, (y-Y0)*ol) for x, y in P]
    ust = [(281, 519), (289, 524), (300, 531), (314, 536.4), (332, 539.6), (350, 541.6), (366, 545.6), (383, 555.5), (392, 562)]; alt = [(281, 548), (291, 552.6), (304, 556.2), (320, 559), (336, 560.8), (350, 562.6), (362, 566.4), (375, 574.8), (392, 586)]
    T, a = serit(W*ol, H*ol, k(ust), k(alt), k([(288.6, 512), (289.2, 524), (290.6, 534), (292.2, 544), (294, 554), (296, 598)]), k([(385.5, 512), (384.6, 546), (383.4, 556), (380.6, 566), (377.4, 576), (372, 598)]), tohum=5, altin=.098, tasma=(-.02, .02), kuyruk=[tuple(q) for q in np.vstack([egri(k([(364.6, 560), (365.6, 570), (364.4, 580), (366.4, 592.6)]), 40), egri(k([(366.4, 592.6), (370.6, 588.4), (374.2, 584.6)]), 20), egri(k([(374.2, 584.6), (379.6, 587.6), (385.0, 590.6)]), 20), egri(k([(385.0, 590.6), (381.8, 580), (382.4, 568), (381, 560)]), 40)])]); yaz('s_serit_priamvs', (T*255+.5).astype(np.uint8), a, X0, Y0, (337, 551), ol)
    U, A = egri(ust, 300), egri(alt, 300); bant = lambda x: (np.interp(x, U[:, 0], U[:, 1]), np.interp(x, A[:, 0], A[:, 1])); xx = lambda x: 297.4+(x-231)/(1371-231)*(376.2-297.4); F = (376.2-297.4)/(1371-231); r = np.random.default_rng(4)
    def nok(x, y): X = xx(x); u, a_ = bant(X); g, d = 124+(x-300)*.0875, 298+(x-280)*.092; w = (y-g)/(d-g); return (X-X0)*ol, (u+(a_-u)*(.245+w*.545)-Y0)*ol
    for i, (h, S) in enumerate(HARF):
        m = np.zeros((H*ol, W*ol), np.uint8); b = .22*ol
        for P, kl in S:
            Q = np.array([nok(*p) for p in P]); E = egri(Q, 90); n = len(E); t = np.linspace(0, 1, n); q = np.interp(t, np.linspace(0, 1, len(kl)), kl)*F*ol*1.02*(1+.035*oyn(np.arange(n)*1., 9, int(r.integers(1e6)))); E = E+np.stack([oyn(np.arange(n)*1., 13, int(r.integers(1e6))), oyn(np.arange(n)*1., 13, int(r.integers(1e6)))], 1)*.03*ol; d = np.gradient(E, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); nn = np.stack([-d[:, 1], d[:, 0]], 1)*(q/2)[:, None]
            for a_, c in zip(range(n-1), range(1, n)): cv2.fillPoly(m, [np.round(np.array([E[a_]+nn[a_], E[c]+nn[c], E[c]-nn[c], E[a_]-nn[a_]])*16).astype(np.int32)], 1, 8, 4)
            for j in range(0, n, 2): cv2.circle(m, tuple(int(v*16) for v in E[j]), int(max(.5, q[j]/2)*16), 1, -1, 8, 4)
        s = bl(np.clip(sdf(m), -30, 40), .10*ol); s = s+oyn(np.arange(W*ol)*1., .7*ol, i+70)[None].astype(f32)*.012*ol; al = yum(s, -.05*ol, .05*ol); H_, W_ = m.shape; g1, g2 = gur(H_, W_, 1.6*ol, 1.1*ol, 80+i), gur(H_, W_, .30*ol, .22*ol, 90+i)
        C = np.zeros((H_, W_, 3), f32)+R(.108, .092, .100)*(1+.13*g1+.05*g2)[..., None]; C = lerp(C, R(.235, .200, .215), (yum(g1*.7+g2*.35, .9, 2.1)*.45)[..., None]); kab = bl(np.clip(s, 0, .30*ol), .08*ol); ex, ey = cv2.Sobel(kab, cv2.CV_32F, 1, 0)/8, cv2.Sobel(kab, cv2.CV_32F, 0, 1)/8; C = C+(np.clip(ex*.6+ey*.8, 0, 1)*.16)[..., None]*R(1, .97, .98); C = lerp(C, R(.29, .23, .26), (np.exp(-np.clip(s, 0, None)/(.05*ol))*.35)[..., None]); C = np.where((al < .35)[..., None], R(.30, .24, .27), C)
        ys, xs = np.where(al > .5); yaz(f's_harf_{i+1}', (np.clip(C, 0, 1)*255+.5).astype(np.uint8), al, X0, Y0, (X0+xs.mean()/ol, Y0+ys.mean()/ol), ol, harf=h)
if __name__ == '__main__':
    for f in sys.argv[1:] or ['bos', 'priamvs']: globals()[f]()

"""H'nin sahnesi: kıyı kesiği, ufuklu deniz penceresi, iki tepeli ada (düğmesiz, kayalı, köpüklü) ve adasız gök yaması. Kaynak: 162v_b ve y_deniz levhaları.
  python s_H_kiyi_yap.py ada gok kiyi"""
import sys, json, math, numpy as np, cv2
import y_deniz as YD, y_mine as YM
from motor import KLASOR, levha, f32, egri
from s_H_gravur import yaz, poli, elips, R, SIYAH, ALT1, ALT2, lerp, sg, gurultu, yumusak
def adali(ada):
    """y_deniz tuvali: ağaçsız ada ya da adasız gök"""
    YD.AGAC = []
    if ada is None:
        YD.ADA = [(-60, 152), (-59, 151), (-58, 152)]; bos = np.full((YD.H*4, YD.W*4), 255, np.uint8); YD.cizgiler = lambda: bos
    else: YD.ADA = ada
    return YD.tuval()
def pencere(T, x0, y0, x1, y1, kat, p=6, ad=90):
    O = np.zeros(((y1-y0)*kat, (x1-x0)*kat, 3), f32)
    for x in range(x0, x1, ad): b = min(x1, x+ad); O[:, (x-x0)*kat:(b-x0)*kat] = YD.pencere(T, x-p, y0-p, b+p, y1+p, kat)[p*kat:-p*kat, p*kat:-p*kat]
    return O
def ada():
    """tepeler sivri kayalık, iki doruk ve bel aynı yerde (C ve K'deki adanın gövdesi); su çizgisi koylu, dibi kaya ve köpük"""
    q = np.random.default_rng(5); C = [(428, 152), (440, 146), (452, 138), (470, 130), (488, 119), (508, 112), (526, 107), (541, 112), (556, 121), (572, 118), (590, 104), (606, 96.5), (622, 103), (636, 114), (650, 126), (664, 137), (680, 146), (694, 152)]; Y = egri(np.array(C, np.float64), 220); x = np.linspace(430, 692, 132); y = np.interp(x, Y[:, 0], Y[:, 1])
    dis = sum(a*np.abs(np.sin(x*f+p))**1.6 for a, f, p in ((1.9, .31, .4), (1.3, .57, 1.9), (.8, 1.13, .2))); y2 = y+1.6-dis*np.clip((150-y)/12, 0, 1); A_ = [(428, 152)]+list(zip(x, y2))+[(694, 152)]; KAT = 10; X0, Y0, X1, Y1 = 420, 84, 702, 160
    T = adali(A_); O = pencere(T, X0, Y0, X1, 156, KAT); h, w = (Y1-Y0)*KAT, (X1-X0)*KAT; F = np.zeros((h, w, 3), f32); F[:O.shape[0]] = O; F[1530-840:] = R(.055, .062, .048); P = lambda L: (np.asarray(L, np.float64)-(X0, Y0))*KAT
    xs = np.linspace(427, 695, 180); dip = 152.6+1.5*np.sin(xs*.075+1)+.9*np.sin(xs*.23+.5)+.5*np.sin(xs*.61); dip -= 2.2*np.clip(1-np.minimum(xs-427, 695-xs)/18, 0, 1); K_ = np.vstack([np.array(A_), np.stack([xs[::-1], dip[::-1]], 1)]); al = np.zeros((h, w), np.uint8); cv2.fillPoly(al, [np.round(P(K_)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); al = al.astype(f32)/255; g = gurultu(h, w, 26, 3)[..., None]
    yy = np.arange(h, dtype=f32)[:, None]/KAT+Y0; al_ = sg(yy, 147, 153)[..., None]; F = F*(1-.45*al_)+R(.060, .070, .055)*.45*al_*(1+.2*g)
    for i in range(46):                                # dipteki kayalar: koyu taş, üstünde altın noktalar
        cx = q.uniform(432, 690); cy = float(np.interp(cx, xs, dip))-q.uniform(-.4, 1.2); r = q.uniform(1.2, 3.4); n = 9; an = np.sort(q.uniform(0, 2*np.pi, n)); L = yumusak(np.stack([cx+r*1.35*np.cos(an)*q.uniform(.75, 1.1, n), cy+r*.72*np.sin(an)*q.uniform(.7, 1.1, n)], 1), 5); F, m = poli(F, P(L), SIYAH, 1., 2.6); al = np.maximum(al, m); F, _ = poli(F, P(L), R(.105, .125, .100)*q.uniform(.7, 1.3))
        for _ in range(int(r*4)): a, b = q.uniform(-.8, .55)*r, q.uniform(-.55, .02)*r; F, _ = poli(F, P(elips(cx+a, cy+b, .26*q.uniform(.6, 1.2), .16)), lerp(ALT1, ALT2, q.random()), .9)
    # sırt boyunca altın ışık: dorukları okutsun
    for i in range(0, len(x)-1):
        if q.random() < .75: a = x[i]+q.uniform(0, 2); b = float(np.interp(a, x, y2))+q.uniform(.5, 2.2); F, _ = poli(F, P(elips(a, b, .55*q.uniform(.6, 1.3), .26, q.uniform(-.4, .4))), lerp(ALT1, ALT2, q.random()), .85)
    for i in range(70):                                # köpük: kesik ak fırçalar, dibin eğrisini izler
        a = q.uniform(429, 690); u = np.linspace(a, a+q.uniform(2, 9), 12); c = np.interp(u, xs, dip)+.55+q.uniform(-.1, .75); e = q.uniform(.16, .42)*np.sin(np.linspace(.15, 3., 12)); L = np.vstack([np.stack([u, c-e], 1), np.stack([u[::-1], (c+e)[::-1]], 1)]); F, m = poli(F, P(L), R(.12, .10, .10), .8, 1.6); al = np.maximum(al, m*.8); F, m = poli(F, P(L), R(.95, .93, .94)); al = np.maximum(al, m)
    al *= (sg(np.arange(w, dtype=f32)/KAT+X0, 432, 435)*(1-sg(np.arange(w, dtype=f32)/KAT+X0, 687.5, 690)))[None]; d = cv2.distanceTransform((al > .5).astype(np.uint8), cv2.DIST_L2, 5); s_ = (yy < 150)[..., None]; F = lerp(F, SIYAH, ((1-sg(d, 2, 6))[..., None]*.9*s_)); yaz('sH_ada', F, al, KAT, X0, Y0, (561., 152.), 'y_deniz adası (Cleveland 1974.40 minesi), ağaçsız')
def gok():
    T = adali(None); X0, Y0, X1, Y1, KAT = 414, 72, 708, 154, 6; O = pencere(T, X0, Y0, X1, Y1, KAT); h, w = O.shape[:2]; xx, yy = np.meshgrid(np.arange(w, dtype=f32)/KAT, np.arange(h, dtype=f32)/KAT); al = sg(np.minimum(xx, X1-X0-xx), .5, 9)*sg(yy, .5, 9); yaz('sH_gok', O, al, KAT, X0, Y0, (561., 152.), 'y_deniz göğü')
# ---------------------------------------------------------------- kıyı
#   denizin ve göğün göründüğü pencere (162v_b birimi)
PEN = [(-6, 186), (486, 186), (484, 215), (478, 232), (480, 250), (474, 268), (470, 285), (468, 300), (470, 318), (474, 330), (470, 345), (475, 360), (478, 380), (476, 398), (472, 404), (466, 400), (455, 398), (448, 391), (443, 389), (437, 396), (434, 402), (434, 412), (430, 418), (425, 420), (423, 430), (422, 440), (414, 446), (420, 450), (419, 460), (421, 470), (426, 478), (420, 490), (430, 496), (432, 500), (427, 506),
       (416, 513), (404, 512), (396, 509), (386, 510), (376, 505), (360, 504), (342, 508.5), (318, 510), (300, 513), (280, 511), (262, 507), (245, 508.5), (230, 512), (212, 509), (196, 506), (180, 508), (166, 512), (150, 510), (138, 506), (137, 495), (133, 478), (126, 462), (118, 452), (110, 440), (106, 425), (102, 412), (99, 402), (88, 397), (80, 394), (78, 387), (66, 386), (52, 382), (46, 388), (36, 390), (30, 398), (22, 405), (18, 415), (8, 418), (-6, 417)]
def kiyi():
    KAT = 4; X0, Y0, X1, Y1 = -4, 186, 530, 716; L = levha('162v_b'); k, ox, oy, A, _ = [q for q in L.d if q[0] == KAT][0]; h, w = (Y1-Y0)*KAT, (X1-X0)*KAT
    al4 = lambda a, b, c, d: cv2.copyMakeBorder(np.asarray(A[max(0, int((b-oy)*k)):int((d-oy)*k), max(0, int((a-ox)*k)):int((c-ox)*k)]), max(0, -int((b-oy)*k)), 0, max(0, -int((a-ox)*k)), 0, cv2.BORDER_REFLECT_101).astype(f32)/255; F = al4(X0, Y0, X1, Y1)[:h, :w].copy(); O = F.copy(); al = np.zeros((h, w), f32); P = lambda Q: (np.asarray(Q, np.float64)-(X0, Y0))*KAT; q = np.random.default_rng(162); xx, yy = np.meshgrid(X0+np.arange(w, dtype=f32)/KAT, Y0+np.arange(h, dtype=f32)/KAT)
    # pencere maskesi
    r = np.random.default_rng(3); E = egri(np.array(PEN[2:]+PEN[:0], np.float64), 1200); n_ = np.stack([-np.gradient(E[:, 1]), np.gradient(E[:, 0])], 1); n_ /= np.maximum(np.hypot(*n_.T), 1e-6)[:, None]; s = np.arange(len(E)); tit = .55*np.sin(s*.21)+.45*np.sin(s*.083+1)+.3*np.sin(s*.47+2); E = E+n_*tit[:, None]; W_ = np.vstack([[(-6, 186), (486, 186)], E]); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(P(W_)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); pen = m.astype(f32)/255
    # eski sunağın ve alevlerin yerine toprak ve çalı
    top = np.clip(sg(xx, 133, 141)*(1-sg(xx, 300, 304))*(1-sg(yy, 556, 564)), 0, 1); sy = np.clip(((566+(566-yy)*.9-Y0)*KAT), 0, h-1).astype(f32); sx = np.clip((xx+3*np.sin(yy*.3)-X0)*KAT, 0, w-1).astype(f32); T = cv2.remap(O, sx, sy, cv2.INTER_LINEAR); kr = 1-.25*sg(yy, 560, 500)[..., None]; F = lerp(F, T*kr, top[..., None]); al = np.maximum(al, top)
    # sol çalının sağ ucu: alevin kapattığı yere kendi yaprakları
    cal = sg(xx, 92, 100)*(1-sg(xx, 137, 141))*sg(yy, 388, 396)*(1-sg(yy, 500, 508)); T = cv2.remap(O, np.clip((xx-52-X0)*KAT, 0, w-1).astype(f32), np.clip((yy+34-X0*0-Y0)*KAT, 0, h-1).astype(f32), cv2.INTER_LINEAR); F = lerp(F, T, cal[..., None]); al = np.maximum(al, cal)
    # sağdaki altın çalı: dikey kesik yerine lob lob yaprak
    for i, (x, y, rr) in enumerate([(424, 560, 13), (418, 578, 14), (423, 598, 15), (415, 614, 12), (427, 630, 15), (438, 648, 14), (452, 664, 14), (430, 546, 12), (468, 676, 13)]):
        c = yumusak(np.stack([x+rr*(1+.10*np.sin(np.arange(12)*2.3+i))*np.cos(np.arange(12)*np.pi/6)*1.08, y+rr*(1+.10*np.cos(np.arange(12)*1.7+i))*np.sin(np.arange(12)*np.pi/6)*.86], 1), 6); mm = np.zeros((h, w), np.uint8); cv2.fillPoly(mm, [np.round(P(c)*16).astype(np.int32)], 255, cv2.LINE_AA, 4); mm = mm.astype(f32)/255; dx, dy = 470+22*(i % 3)-x, 548+16*(i % 2)-y; T = cv2.remap(O, np.clip((xx+dx-X0)*KAT, 0, w-1).astype(f32), np.clip((yy+dy-Y0)*KAT, 0, h-1).astype(f32), cv2.INTER_LINEAR); d = cv2.distanceTransform((mm > .5).astype(np.uint8), cv2.DIST_L2, 5); T = lerp(T, SIYAH, (1-sg(d, 3, 9))[..., None]); F = lerp(F, T, mm[..., None]); al = np.maximum(al, mm)
    # kıyı çizgisi: siyah kontur, toprakta altın ot, suda köpük
    d = cv2.distanceTransform((pen < .5).astype(np.uint8), cv2.DIST_L2, 5); ke = (1-sg(d, 3.5, 9))*(pen < .999); F = lerp(F, SIYAH, ke[..., None]*.95); al = np.maximum(al, np.clip(1-(d-9)/6, 0, 1)); al *= 1-pen
    kx = np.linspace(142, 428, 400); ky = np.array([float(np.min(E[np.abs(E[:, 0]-v) < 1.2, 1][E[np.abs(E[:, 0]-v) < 1.2, 1] > 498], initial=520)) for v in kx])
    for i in range(110):                               # kıyının altın otları
        a = q.uniform(142, 424); y0 = float(np.interp(a, kx, ky))+q.uniform(1.2, 5); b = q.uniform(3, 8.5); eg = q.uniform(-.5, .5); u = np.linspace(0, 1, 9); e = .34*(1-u)**.7+.05; cxs = a+eg*b*u**1.7; cys = y0-b*u*.55+2.6; Q = np.vstack([np.stack([cxs-e, cys], 1), np.stack([(cxs+e)[::-1], cys[::-1]], 1)]); F, mm = poli(F, P(Q), lerp(ALT1, ALT2, q.random())*q.uniform(.55, .95), .9); al = np.maximum(al, mm*(1-pen))
    kop = np.zeros((h, w), f32)
    for i in range(120):
        a = q.uniform(140, 426); u = np.linspace(a, a+q.uniform(3, 15), 14); c = np.interp(u, kx, ky)-.8-q.choice([0, 0, 1.4, 3.0])*q.uniform(.6, 1.1); e = q.uniform(.20, .55)*np.sin(np.linspace(.12, 3., 14)); Q = np.vstack([np.stack([u, c-e], 1), np.stack([u[::-1], (c+e)[::-1]], 1)]); F, mm = poli(F, P(Q), SIYAH, .55, 1.4); al = np.maximum(al, mm*.55); F, mm = poli(F, P(Q), R(.96, .94, .95)); al = np.maximum(al, mm)
    # boş toprağa çiçek ve altın ot (gerçek levhadan)
    def cicek(ad, x, y, sc, a=1., ay=False):
        nonlocal F, al
        im = cv2.imread(f'{KLASOR}/{ad}.png', -1); im = im[:, ::-1] if ay else im; g = cv2.resize(np.dstack([im[..., :3].astype(f32)/255*(im[..., 3:]/255.), im[..., 3:]/255.]).astype(f32), None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); hh, ww = g.shape[:2]; px, py = int((x-X0)*KAT-ww/2), int((y-Y0)*KAT-hh); a0, b0, a1, b1 = max(0, px), max(0, py), min(w, px+ww), min(h, py+hh); g = g[b0-py:b1-py, a0-px:a1-px]*a; go = cv2.GaussianBlur(g[..., 3], (0, 0), 3)[..., None]*.45; F[b0:b1, a0:a1] = F[b0:b1, a0:a1]*(1-go)*(1-g[..., 3:])+g[..., :3]; al[b0:b1, a0:a1] = np.maximum(al[b0:b1, a0:a1], np.clip(g[..., 3]*1.02+go[..., 0], 0, 1))
    for ad, x, y, sc, ay in [('l_cicek_8', 322, 562, .20, 0), ('l_cicek_5', 372, 590, .19, 1), ('l_cicek_8', 398, 628, .26, 1), ('l_cicek_5', 338, 652, .20, 0), ('l_cicek_8', 146, 600, .22, 0), ('l_cicek_5', 108, 632, .20, 1), ('l_cicek_8', 28, 650, .27, 1), ('l_cicek_5', 180, 676, .22, 0), ('l_cicek_8', 298, 690, .30, 0), ('l_cicek_5', 420, 700, .24, 1), ('l_cicek_8', 88, 704, .30, 0), ('l_cicek_1', 352, 612, .16, 0), ('l_cicek_3', 306, 606, .13, 0), ('l_cicek_3', 118, 662, .17, 0), ('l_cicek_1', 384, 674, .19, 0), ('l_cicek_1', 172, 622, .14, 0), ('l_cicek_3', 52, 612, .13, 0), ('l_cicek_1', 236, 690, .19, 0)]: cicek(ad, x, y, sc, 1., ay)
    al = np.clip(al, 0, 1); yaz('sH_kiyi', F, al, KAT, X0, Y0, (0., 0.), 'levha 162v_b (Vergilius 1502, Heidelberg ve BSB, PDM), l_cicek_* (Cleveland 1974.40, CC0)'); cv2.imwrite(f'{KLASOR}/sH_pencere.png', (pen*255+.5).astype(np.uint8)); json.dump(dict(olcek=KAT, x0=X0, y0=Y0), open(f'{KLASOR}/sH_pencere.json', 'w'))
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()

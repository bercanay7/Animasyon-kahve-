"""Kumsaldaki dev atın ön ayağı: levhadaki beyaz mine ve siyah taramayla, düz basan toynak; tahta ekleri ve altın çivi başları. Yerel birim = 1 px (1080p), yer y=0, bacak yukarı -1500'e kadar.
  python s_C_toynak.py yap -> ../parca/sC_toynak, sC_yonga (altındaki tahta), sC_kabuk (düşen mine)"""
import sys, math, json, numpy as np, cv2
f32 = np.float32; K = 2; X0, Y0, X1, Y1 = -40, -1540, 620, 30
SOL = [(118, -1540), (120, -1180), (92, -1060), (96, -960), (138, -860), (150, -640), (152, -470), (126, -390), (118, -330), (150, -262), (176, -205), (150, -120), (112, -22)]
SAG = [(560, -22), (528, -80), (446, -206), (398, -262), (352, -322), (366, -384), (338, -468), (332, -640), (346, -860), (380, -960), (382, -1070), (352, -1180), (356, -1540)]
CIVI = [(236, -1130), (236, -880), (236, -610), (240, -500), (300, -1010), (176, -1010), (300, -700), (176, -700)]; TIRNAK = [(168, -46), (238, -42), (310, -40), (384, -40), (456, -44), (516, -52)]
def yap():
    from at_firca import firca, gurultu, egri; from s_C_parca import yaz
    w, h = (X1-X0)*K, (Y1-Y0)*K; r = np.random.default_rng(6); P = lambda q: [((x-X0)*K, (y-Y0)*K) for x, y in q]; dis = np.vstack([egri(P(SOL), 3.), egri(P([(112, -22), (116, -4), (300, 0), (540, -3), (562, -10), (560, -22)]), 3.), egri(P(SAG), 3.)])
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(dis*16).astype(np.int32)], 255, cv2.LINE_AA, 4); a = m.astype(f32)/255; d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5)/K; yy, xx = np.mgrid[0:h, 0:w].astype(f32); xx = xx/K+X0; yy = yy/K+Y0
    sl, sg_ = np.interp(yy[:, 0], [q[1] for q in SOL], [q[0] for q in SOL]), np.interp(yy[:, 0], [q[1] for q in SAG][::-1], [q[0] for q in SAG][::-1]); u = np.clip((xx-sl[:, None])/np.maximum(sg_-sl, 1)[:, None], 0, 1)
    L = .93-.36*np.clip(1-u/.34, 0, 1)**1.5-.13*np.clip((u-.84)/.16, 0, 1)**1.6-.09*np.exp(-((u-.52)/.05)**2)*(yy < -480)
    for cy, cx, ry, rx, g in ((-312, 205, 26, 120, .16), (-1000, 232, 60, 90, -.05), (-905, 232, 30, 120, .12), (-196, 330, 16, 170, .15), (-385, 260, 34, 80, -.05)): L -= g*np.exp(-((yy-cy)/ry)**2-((xx-cx)/rx)**2)
    L += .020*gurultu(h, w, 90, 1)+.012*gurultu(h, w, 9, 2)+.010*gurultu(h, w, 3, 3); C = np.clip(L, .25, 1.)[..., None]*np.array((.955, .930, .940), f32); SI = (.085, .070, .085)
    fr = lambda q, ww, c=SI, al=.92, t=0, kuru=.18, uc=(.10, .35): firca(C, P(q), np.array(ww, float)*K if np.ndim(ww) else ww*K, c, al, kuru, uc, t)
    # tahta ekleri: uzun damarlar, ek çizgisi, altın çivi
    for x in (206, 268): fr([(x, -1540), (x+2, -1120), (x-3, -800), (x+1, -480)], [2.6, 3.0, 2.4, 2.8], t=x); fr([(x+3, -1540), (x+5, -1120), (x, -800), (x+4, -480)], 1.2, (.99, .98, .99), .8, x+1)
    for y in (-1236, -742): fr([(sl[int((y-Y0)*K)]+3, y), (236, y+7), (sg_[int((y-Y0)*K)]-3, y+1)], [2.2, 3.2, 2.2], t=int(-y)); fr([(sl[int((y-Y0)*K)]+5, y+3.4), (236, y+10.4), (sg_[int((y-Y0)*K)]-5, y+4.4)], 1.2, (.99, .98, .99), .8, int(-y)+1)
    for i in range(46): x = r.uniform(150, 335); y = r.uniform(-1500, -490); fr([(x, y), (x+r.uniform(-3, 3), y+r.uniform(30, 90)), (x+r.uniform(-4, 4), y+r.uniform(100, 170))], [.7, 1.1, .5], (.42, .40, .43), .55, 100+i)
    # tarama: sol gölgede sık, sağ kenarda kısa; eklemlerde yay
    for i, y in enumerate(np.arange(-1520, -420, 11.5)): x = sl[int((y-Y0)*K)]; b = 26+30*abs(math.sin(i*.31))+r.uniform(-4, 8); fr([(x+2, y), (x+b*.55, y+7), (x+b, y+19)], [2.6, 1.9, .7], t=200+i)
    for i, y in enumerate(np.arange(-1500, -430, 23)): x = sg_[int((y-Y0)*K)]; b = 13+13*abs(math.sin(i*.6)); fr([(x-2, y), (x-b, y+9)], [2.0, .7], t=400+i)
    for cx, cy, R, n, a0, a1 in ((232, -1010, 78, 7, .35, 1.25), (240, -360, 70, 6, .2, 1.3), (236, -955, 60, 5, 3.6, 4.4)):
        for j in range(n): R_ = R*(1-.10*j); q = [(cx+R_*math.cos(v), cy+R_*.62*math.sin(v)) for v in np.linspace(a0+.05*j, a1-.04*j, 8)]; fr(q, [1.0, 2.2, 1.0], t=500+int(cx)+j)
    # ardaki tüy: bilekten toynağın ökçesine
    for i in range(34): v = i/33; x = 124+70*v+r.uniform(-4, 4); y = -352+34*v; L_ = 128-46*v+r.uniform(-14, 14); fr([(x, y), (x-20+16*v, y+L_*.55), (x-6+26*v+r.uniform(-6, 6), y+L_)], [3.2, 2.6, .8], SI if i % 3 else (.98, .97, .98), .92, 600+i)
    # taç çizgisi, toynağın dik çizgileri, tabandaki koyu bant
    fr([(172, -204), (250, -178), (350, -184), (448, -208)], [3., 5., 5., 3.4], t=1); fr([(176, -196), (252, -169), (350, -175), (452, -199)], 1.6, (.99, .98, .99), .85, 2)
    for i in range(30): v = (i+.5)/30; x0 = 176+272*v; y0 = -196+16*math.sin(math.pi*v)+3; x1 = 120+436*v; g = .35+.65*abs(math.sin(i*.9)); fr([(x0, y0+4), (x0+(x1-x0)*.5, y0+(-26-y0)*.5), (x0+(x1-x0)*g*.92, y0+(-26-y0)*g*.92)], [2.2, 1.6, .7], t=700+i) if (v < .42 or i % 2) else None
    for y, ww in ((-28, 3.4), (-24, 1.4)): fr([(116, y+3), (300, y+8), (460, y+4), (556, y-3)], ww, SI if ww > 2 else (.99, .98, .99), .92, int(-y))
    for i, x in enumerate(np.arange(124, 556, 13)): fr([(x, -19), (x-5, -3)], [2., .9], t=800+i)
    e = np.exp(-np.clip(d-1.2, 0, None)**2/3.2)*(d < 9); kal = np.clip((2.7+.9*np.clip(1-u*2.2, 0, 1)-d)/.9+.5, 0, 1); C = C*(1-kal[..., None]*.96)+np.array(SI, f32)*kal[..., None]*.96                                # dış kontur, gölgede kalın
    AL = ((.10, .16, .24), (.34, .58, .74), (.62, .86, .96))
    for x, y in CIVI+TIRNAK: R = 7.2 if (x, y) in CIVI else 8.6; cx, cy = (x-X0)*K, (y-Y0)*K; [cv2.circle(C, (int((cx+dx*K)*16), int((cy+dy*K)*16)), int(R*g*K*16), c, -1, cv2.LINE_AA, 4) for g, dx, dy, c in ((1.45, 0, 0, SI), (1., 0, 0, AL[1]), (.48, -1.6, -1.8, AL[2]))]
    yaz('sC_toynak', np.dstack([np.clip(C, 0, 1)*255, a*255]).clip(0, 255).astype(np.uint8), K, X0, Y0, (0, 0))
    # ---------- yonga: vurulan yerde minenin altından çıkan tahta; düşen kabuk
    k = 4; w_, h_ = 150, 110; q0 = np.array([(20, 50), (30, 28), (52, 18), (76, 10), (104, 17), (122, 27), (134, 44), (126, 60), (131, 78), (104, 88), (84, 97), (62, 86), (40, 92), (30, 74)], float); q = []; rq = np.random.default_rng(3)
    for i in range(len(q0)): a_, b_ = q0[i], q0[(i+1) % len(q0)]; n_ = np.array((-(b_-a_)[1], (b_-a_)[0]))/np.hypot(*(b_-a_)); q += [a_+(b_-a_)*v+n_*rq.normal(0, 1.7)*(v > 0) for v in (0, .22, .41, .63, .82)]      # kırık mine kenarı: düz değil, tırtıklı
    q = np.array(q)*k; m = np.zeros((h_*k, w_*k), np.uint8); cv2.fillPoly(m, [np.round(q*16).astype(np.int32)], 255, cv2.LINE_AA, 4); a = m.astype(f32)/255
    n = gurultu(h_*k, w_*k, 40, 5)[:, :]; T = np.zeros((h_*k, w_*k, 3), f32)+np.array((.12, .26, .43), f32); T *= (1+.14*n+.06*gurultu(h_*k, w_*k, 5, 6))[..., None]
    for i in range(26): y = (6+i*4)*k; firca(T, [(0, y+r.uniform(-4, 4)), (60*k, y+r.uniform(-8, 8)), (w_*k, y+r.uniform(-4, 4))], [1.5*k*.6, 2.6*k*.6, 1.4*k*.6], (.05, .115, .21) if i % 3 else (.24, .45, .64), .8, .3, (.05, .05), i)
    d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5)/k; gx = np.clip((7-d)/7, 0, 1); T *= (1-.62*gx**1.4)[..., None]; kal = np.clip((2.0-d)/.8+.5, 0, 1)[..., None]; T = T*(1-kal)+np.array(SI, f32)*kal; yaz('sC_yonga', np.dstack([np.clip(T, 0, 1)*255, a*255]).clip(0, 255).astype(np.uint8), k, -75, -54, (0, 0))
    B = np.zeros((h_*k, w_*k, 3), f32)+np.array((.93, .905, .915), f32); B *= (1+.03*gurultu(h_*k, w_*k, 30, 8))[..., None]
    for i in range(7): x = (34+i*13)*k; firca(B, [(x, 30*k), (x-9*k, 66*k)], [2.2*k*.6, .8*k*.6], SI, .85, .2, (.1, .4), 30+i)
    B = B*(1-kal)+np.array(SI, f32)*kal; yaz('sC_kabuk', np.dstack([np.clip(B, 0, 1)*255, a*255]).clip(0, 255).astype(np.uint8), k, -75, -54, (0, 0))
if __name__ == '__main__': yap()

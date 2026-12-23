"""F: Roma. G: ölüm. H: dönüş."""
from parca import *
from de import ara, adam, balta, cantali, egri
SF = [('F01', .7), ('F02', .3), ('F03', .3), ('F04', .45), ('F05', .3), ('F06', .3), ('F07', .3), ('F08', .3), ('F09', .3), ('F10', .08), ('F11', .5), ('F12', .3), ('F13', .3), ('F14', .5), ('F15', .1), ('F16', .3), ('F17', .3), ('F18', .7), ('F19', .1), ('F20', .5), ('F21', .3), ('F22', .3), ('F23', .3), ('F24', .5), ('F25', .3), ('F26', .3), ('F27', .7), ('F28', .3), ('F29', .3), ('G01', .7)]
f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22, f23, f24, f25, f26, f27, f28, f29, fson = [C(k)-e for k, e in SF]
@plan(f1, f2)
def f_f1(t): F = sah(t, 119, [(f1, (1530, 1250, 1.15)), (f2, (1530, 1180, 1.45), lambda u: u)], acil=f1, isk=(960, 480, .75, .65)); kunye(F, t, f1+.4, f2-.05, 'Papa VIII. Innocentius, Roma'); return F
@plan(f2, f3)
def f_f2(t):
    tk = A('F02@kardinal')-.12; F = zemin(t, 40); K = [(f2, (1900, 1420, 1.7)), (f3, (1900, 1400, 1.85), lambda u: u)]; cek(F, t, 85, K, acil=f2); x, y, s = kf(t, K); tv = A('F02@verdi')-.5; u = sg(t, f2+.2, f2+.8); v = in2(sg(t, tv, tv+.8)); q = CEM57T(); bas(F, q, MT(q, 1950, 3230, lerp(-200, 420, ou(u))-v*800, 1060, .50, r=.03*math.sin(t*6)*(v > 0)), golge=.5)
    h = SAPKA(); w = sg(t, tk-.35, tk); X, Y = 960+(1925-x)*s, 540+(1262-y)*s; w > 0 and bas(F, h, MT(h, 842, 1492, X-10*s*.6, Y-900*(1-in2(w))-9*abs(math.sin((t-tk)*14))*math.exp(-max(0, t-tk)*6)*(t > tk), 1.02*s, r=-.03+.3*(1-w)), golge=.5); F = kaynat(F, t); isik(F, 1000, 480, .8, .55); yazi(F, '1489', 260, 150, 150, 'bebas', sg(t, C('F02')-.1, C('F02')+.1), serit=True); return yazi(F, 'KARDİNAL', 1560, 800, 170, 'bebas', sg(t, tk, tk+.15), serit=True)
RR = [(28.2, 36.4), (24, 35.4), (18, 36.6), (15.9, 37.6), (13.5, 39.3), (12.45, 41.9)]; IR = [(28.97, 41.01), (26, 40.1), (25, 37.5)]
@plan(f3, f4)
def f_f3(t):
    F = zemin(t, 80); f = hrt(F, t, [(f3, (20.5, 38.8, .86)), (f4, (19.5, 39.2, .92), lambda u: u)]); u = io(sg(t, f3+.5, A('F03@romadaydı')-.1)); p = [f(q) for q in ara([(28.97, 41.01), (25.6, 40.1), (26.2, 38.2), (28.2, 36.4)])]; yol(F, p, 1.); [koy(F, AKCE, *p[int((i/9+t*.25) % 1*(len(p)-1))], .11, sx=.4+.6*abs(math.cos(t*4+i)), golge=.4, off=(3, 4)) for i in range(9)] if u < .3 else None
    q = [f(z) for z in ara([(28.97, 41.01), (25.6, 40.1), (24.6, 37.6), (22.5, 35.9)]+RR[2:])]; yol(F, q, u)
    if u >= .3: [koy(F, AKCE, *q[int(k*(len(q)-1))], .13, sx=.4+.6*abs(math.cos(t*4+i)), golge=.4, off=(3, 4)) for i in range(16) for k in [(i/16+t*.18) % 1] if k < u]
    F = kaynat(F, t); isik(F, 960, 540, .9, .45); [(nokta(F, f(k)), ad_(F, a, f(k), sg(t, T0, T0+.2), 78)) for a, k, T0 in (('İSTANBUL', 'istanbul', f3), ('RODOS', 'rodos', f3), ('ROMA', 'roma', A('F03@romadaydı')-.15))]; return F
@plan(f4, f6)
def f_f4(t):   # herkes çöker, Cem ayakta kalır
    F = zemin(t, 40); tas(F, 640); q = PAPA(); bas(F, q, MT(q, 1540, 1960, 1450, 760, .60), golge=.4); td = A('F04@diz')-.15; z = kf(t, [(f4, 1.0), (f6, 1.12, lambda u: u)]); tc = f5+.05
    for i, (x, y) in enumerate(((210, 985), (430, 1030), (660, 990), (890, 1040), (1130, 1000))):
        u = io(sg(t, td+i*.10, td+.45+i*.10)); m = MUHAF(); k = P(m.ink, m.mask, m.o, m.k); s = .36; n = int(m.ink.shape[0]*(1-.36*u)); k.ink = m.ink[:n]; k.mask = m.mask[:n]; bas(F, k, MT(m, 1230, 3150, x, y+u*560*.36, s, r=.16*u), golge=.4)
    v = ou(sg(t, tc, tc+.7)); v > 0 and bas(F, CEM119(), MT(CEM119(), 1230, 3310, lerp(-200, 545, v), 1075, .52, r=.03*math.sin(t*7)*(1-v)), golge=.55, off=(16, 18)); F = kaynat(F, t)
    M = np.array(((z, 0, 960-960*z), (0, z, H-H*z)), f32); return isik(cv2.warpAffine(F, M, (W, H), borderMode=cv2.BORDER_REPLICATE), 1000, 560, .85, .5)
@plan(f6, f7)
def f_f6(t):
    ty = A('F06@yürüyüp')-.2; to = A('F06@omzundan')
    if t < ty: return sah(t, 119, [(f6, (1330, 2300, 1.45)), (ty, (1360, 2080, 1.85))], acil=f6, isk=(960, 480, .75, .6))
    F = zemin(t, 40); cek(F, t, 119, [(ty, (1560, 1190, 2.1)), (f7, (1570, 1210, 2.35), lambda u: u)]); u = io(sg(t, ty+.1, to-.1)); q = CEM57T(); bas(F, q, MT(q, 1900, 1870, lerp(2350, 1300, u), lerp(700, 800, u), 1.6, r=-.24*u+.02*math.sin(t*8)*(1-u)), golge=.55, off=(18, 18)); F = kaynat(F, t); return isik(F, 1000, 480, .75, .65)
@plan(f7, f8)
def f_f7(t):
    F = cantali(t); F *= .85; b = bosk(); bas(F, b, MT(b, 550, 400, 1330, 520, 1.02, r=.012), golge=.6, off=(24, 30), ton=1.14); S = zemin(t, 330); q = CEM57(); tb = A('F07@az')-.1; e = .035*io(sg(t, tb, tb+.6)); bas(S, q, MT(q, 1960, 2050, 390, 640, 1.75, r=-e)); K_ = np.zeros((H, W), f32); cv2.rectangle(K_, (0, 0), (750, H), 1., -1); F = F*(1-K_[..., None])+S*K_[..., None]; i = np.zeros((H, W), f32); cv2.line(i, (750, 0), (750, H), 1., 12)
    if t > tb: a = sg(t, tb, tb+.3); X, Y = 385, 660; [cv2.line(i, (int(X+r_*math.sin(g)), int(Y-r_*math.cos(g))), (int(X+(r_+22)*math.sin(g)), int(Y-(r_+22)*math.cos(g))), a, 7, cv2.LINE_AA) for g in (0, -e*1.0) for r_ in range(150, 560, 38)]
    cizgi(F, i); F = kaynat(F, t, 5); isik(F, 900, 520, .85, .55); return satirlar(F, t, [('Başını o kadar', 330, A('F07@başını')-.1), ('az eğdi ki,', 460, A('F07@az')-.1), ('görmek zordu.', 590, A('F07@görmek')-.1)], x=1320, b=122)
def goz_yasi(F, X, Y, u, k=1.):
    if u <= 0: return F
    i = np.zeros((H, W), f32); y = Y+(300*in2(min(1, u)))*k; cv2.fillPoly(i, T.q([(X, y-34*k), (X+15*k, y), (X+11*k, y+15*k), (X, y+21*k), (X-11*k, y+15*k), (X-15*k, y)]), 1., cv2.LINE_AA, 3); m = i.copy(); j = np.zeros_like(i); cv2.polylines(j, T.q([(X, y-34*k), (X+15*k, y), (X+11*k, y+15*k), (X, y+21*k), (X-11*k, y+15*k), (X-15*k, y)]), True, 1., 5, cv2.LINE_AA, 3); carp(F, 1-m); F += carp(kagit(3, 3, 1.18).copy(), m); return cizgi(F, j)
@plan(f8, f9)
def f_f8(t):
    ta, tg = A('F08@annesini')-.2, A('F08@ağladı')-.55
    if t < ta: F = zemin(t, 150); tas(F, 640); q = PAPA(); bas(F, q, MT(q, 1540, 1960, 1370, 800, .62), golge=.4); bas(F, CEM119(), MT(CEM119(), 1230, 3310, 700+18*io(sg(t, f8, ta)), 1000, .44), golge=.5); F = kaynat(F, t); return isik(F, 1000, 560, .62, .8)
    if t < tg:
        F = zemin(t, 330); q = ANNE(); u = sg(t, ta, ta+.5); bas(F, q, MT(q, 1365, 2690, 560, 1110, 2.7+.06*(t-ta)), a=.75*u, golge=.3); tc = A('F08@çocuklarını')-.15; n = np.zeros((H, W), f32); cv2.line(n, (1050, 860), (1900, 866), 1., 7, cv2.LINE_AA); cizgi(F, n, sg(t, tc, tc+.3)); p = pabuc(); [bas(F, p, np.array(((s, 0, x-255*s), (0, s, 800-150*s)), f32), a=sg(t, tc+i*.2, tc+i*.2+.3), golge=.4) for i, (x, s) in enumerate(((1250, .72), (1630, .60)))]; F = kaynat(F, t); return isik(F, 960, 520, .85, .55)
    p = cem_goz(.1, .5, .28+.72*max(0, 1-abs(t-tg-.75)/.1)); F = zemin(t, 40); z = 3.6; bas(F, p, MT(p, 1285, 1345, 960, 540, z)); goz_yasi(F, 960+(1262-1285)*z, 540+(1334-1345)*z, (t-tg-.8)/1.1); F = kaynat(F, t); return isik(F, 960, 540, .55, .85)
def kapilar(F, u):   # u: 0 kapalı, 1 açık
    k = kanat()
    for sol in (1, 0): g = lerp(1, .04, u); M = np.array(((g if sol else -g, 0, 0 if sol else W), (0, 1, -10)), f32); par = lerp(.62, .30, u); m = warp(k.mask, M); i = warp(k.ink, M); F *= (1-m)[..., None]; F += kagit(20, 20)*np.array((.55, .72, .95), f32)*par*m[..., None]*(1-.85*i[..., None])
    return F
@plan(f9, f11)
def f_f9(t):
    F = zemin(t, 40); K = [(f9, (1530, 1170, 2.6)), (f11, (1530, 1170, 2.9), lambda u: u)]; cek(F, t, 119, K); x, y, z = kf(t, K); goz_yasi(F, 960+(1508-x)*z, 540+(1140-y)*z, (t-A('F09@papa'))/1.2 if t < C('F10') else 9, .9) if t < C('F10') else None; F = kaynat(F, t); isik(F, 960, 520, .6, .75); kunye(F, t, f9+.15, f10-.05, 'Osmanlı tarihçisi Sadeddin’e göre')
    tb = A('F10@bırakmadı')-.15; return kapilar(F, 1-in2(sg(t, tb, tb+.42))) if t > tb else F
def defter(t):   # ressamın defteri
    F = cantali(t); F *= .8; b = bosk(1500, 900, 41); bas(F, b, MT(b, 750, 450, 960, 540, 1.13, r=-.008), golge=.6, off=(24, 30), ton=1.13); return F
@plan(f11, f13)
def f_f11(t):
    F = defter(t); q = CEM57T(); u = sg(t, f11+.5, f11+2.2); tk = f12+.05; k = io(sg(t, A('F12@ama')-.1, A('F12@ama')+.5)); s = lerp(.50, .80, k); bas(F, q, MT(q, 1950, 3230, lerp(960, 1300, sg(t, f11, f11+.01)), lerp(960, 1290, k), s), acil=u, golge=0, ton=1.12); F = kaynat(F, t, 5); isik(F, 960, 540, .85, .55)
    yazi(F, 'Andrea Mantegna, ressam', 610, 330, 74, 'serif', sg(t, A('F11@mantenya')-.1, A('F11@mantenya')+.2)*(1-sg(t, f12-.3, f12)), hiza='m'); yazi(F, 'mektubundan', 610, 430, 62, 'serif', sg(t, A('F11@mektubunda')-.1, A('F11@mektubunda')+.2)*(1-sg(t, f12-.3, f12))); return satirlar(F, t, [('Hiçbir şeyi yok,', 360, A('F12@hiçbir')-.1), ('ama büyük efendi', 500, A('F12@ama')-.05), ('havasında.', 610, A('F12@havasında')-.1)], x=590, b=104)
@plan(f13, f14)
def f_f13(t):
    F = defter(t); tb, tu = A('F13@günde')-.25, A('F13@yiyor')+.15; tu = C('F13')+2.45 if tu > f14-.5 else tu
    if t < tb: g = fil(); v = (t-f13)*150; w = math.sin(t*4.2); bas(F, g, MT(g, 800, 960, 1130-v*.6, 930+10*abs(w), .62, r=.018*w), a=.95, golge=0, ton=1.12); q = CEM57T(); bas(F, q, MT(q, 1950, 3230, 520-v*.6, 930+8*abs(math.cos(t*4.2)), .36, r=.05*math.cos(t*4.2)), golge=.3, ton=1.12)
    elif t < tu: [bas(F, KASE(), MT(KASE(), 1345, 2000, 420+i*270, 560-420*(1-ob(sg(t, tb+.1+i*.17, tb+.36+i*.17), 1.2)), .78), a=sg(t, tb+.1+i*.17, tb+.16+i*.17), golge=.4) for i in range(5)]; yazi(F, '5 KERE YİYOR', 960, 800, 150, 'bebas', sg(t, tb+.1, tb+.3))
    else:
        [uyuyan(F, x, y, .50, sg(t, tu+i*.13, tu+.12+i*.13)) for i, (x, y) in enumerate(((420, 270), (950, 270), (1480, 270), (690, 590), (1220, 590)))]; yazi(F, '5 KERE UYUYOR', 960, 880, 140, 'bebas', sg(t, tu+.05, tu+.25))
    F = kaynat(F, t, 5); return isik(F, 960, 540, .85, .5)
@plan(f14, f16)
def f_f14(t):
    ty = A('F15@üç')-.3
    if t < ty:
        F = zemin(t); k = (t-f14)*170; kir(F, 700+k, 640, v=1); kuleler(F, [('d', 1900-k*.4, 948, 520), ('c', 2110-k*.4, 960, 400)]); e = ELCI(); katir_yuru(F, 560+k*.05, 975, .52, t*4.3); bas(F, e, MT(e, 1050, 3250, 1180+k*.05, 1010-8*abs(math.sin(t*4.3)), .30, r=.03*math.sin(t*4.3)), golge=.45); F = kaynat(F, t); isik(F, 960, 520, .85, .5); yazi(F, 'ROMA', 1680, 150, 130, 'bebas', sg(t, f14+.2, f14+.4), serit=True); return yazi(F, 'YILDA 40.000', 460, 150, 130, 'bebas', sg(t, A('F15@kırk')-.05, A('F15@kırk')+.15), serit=True)
    F = zemin(t, 60); T0 = A('F15@üç')-.1
    for i in range(3): [sutun(F, i+j, 330+i*560+j*165-20, 560*io(sg(t, T0+i*.35, T0+.5+i*.35)), 0) for j in range(2)]; yazi(F, '40.000', 420+i*560+45, 420, 130, 'bebas', sg(t, T0+.4+i*.35, T0+.55+i*.35), serit=True)
    F = kaynat(F, t); isik(F, 960, 640, .9, .5); return yazi(F, '120.000 ALTIN', 960, 190, 210, 'bebas', sg(t, A('F15@yüz')-.05, A('F15@yüz')+.15), serit=False)
def sandikF(F, X, Y, s, u, n=170, para=True):   # u: 0 kapalı, 1 açık
    sn, kp = sandik(), kapak(); m = lerp(1, -.75, u)
    if u > .3 and para: [koy(F, SIK, X+x*s, Y+40*s+min(y, 0)*s*.95, .48*s, rot=q, sy=e, par=p, golge=.4, off=(4, 6)) for y, x, e, q, p, k in yigin(n, 0, 10, 175, 150, 21) if abs(x) < 325] if u > .5 else None
    if u > .5: bas(F, kp, np.array(((s, 0, X-450*s), (0, s*m, Y-280*s*m-60*s*u)), f32), golge=.3); para and [koy(F, SIK, X+x*s, Y+40*s+min(y, 0)*s*.95*min(1, (u-.5)*2), .48*s, rot=q, sy=e, par=p, golge=.4, off=(4, 6)) for y, x, e, q, p, k in yigin(n, 0, 10, 175, 150, 21) if abs(x) < 325]
    bas(F, sn, np.array(((s, 0, X-450*s), (0, s, Y-260*s)), f32), golge=.5, off=(18, 20))
    if u <= .5: bas(F, kp, np.array(((s, 0, X-450*s), (0, s*m, Y-280*s*m+8-60*s*u)), f32), golge=.3)
    return F
@plan(f16, f18)
def f_f16(t):
    F = zemin(t, 60); tk = A('F16@ama')+.1; u = 1-io3(sg(t, tk, tk+.4)); z = kf(t, [(f16, 1.0), (f18, 1.08, lambda v: v)]); sandikF(F, 1230, 640, 1.0*z, u); e = ELCI(); bas(F, e, MT(e, 1130, 1800, 470, 420, 1.15*z, r=0), golge=.5, off=(16, 18)); F = kaynat(F, t); isik(F, 900, 540, .85, .5); yazi(F, 'ÖNCE CEM', 1240, 190, 170, 'bebas', sg(t, A('F16@önce')-.05, A('F16@önce')+.15)*(1-sg(t, f17-.1, f17+.05)), serit=True); return yazi(F, 'MALI GÖRMEDEN ÖDEME YOK', 1230, 190, 120, 'bebas', sg(t, f17+.05, f17+.2), serit=True)
def salon(t, z, cx=960, cy=560):
    F = zemin(t, 40); tas(F, 700); d = [(80, 0), (330, 0), (1590, 0), (1840, 0)]; n = np.zeros((H, W), f32); [cv2.rectangle(n, (x-26, -5), (x+26, 700), 0., -1) for x, _ in d]; tahtta(F, 960, 860, .50); M = np.array(((z, 0, 960-cx*z), (0, z, 540-cy*z)), f32); return cv2.warpAffine(F, M, (W, H), borderMode=cv2.BORDER_REPLICATE) if z != 1 else F
@once
def kanat():   # kapı kanadı
    s = T(970, 1100, 33); s.alan([(4, 4), (966, 4), (966, 1096), (4, 1096)], 14)
    for i in range(1, 6): s.cz([(i*161, 0), (i*161, 1100)], 8)
    for i in range(6): s.tara([(i*161+8, 10), ((i+1)*161-8, 10), ((i+1)*161-8, 1090), (i*161+8, 1090)], 1.57, 22, 3, .35)
    for y in (180, 860): s.alan([(0, y), (820, y), (870, y+45), (820, y+90), (0, y+90)], 9); [cv2.circle(s.i, (60+i*110, y+45), 13, 1., -1, cv2.LINE_AA) for i in range(7)]
    s.cz(elips(860, 560, 48, 60), 12); return s.P()
@plan(f18, f20)
def f_f18(t):
    ta = A('F18@açıldı')-.25; u = io(sg(t, ta, ta+1.5)); F = salon(t, kf(t, [(ta, .92 if False else 1.0), (f20, 1.45, lambda v: v)]), 960, 590); F = kaynat(F, t); isik(F, 960, 520, .75, .6); k = kanat()
    if u < 1:
        for sol in (1, 0): g = lerp(1, .04, u); M = np.array(((g if sol else -g, 0, 0 if sol else W), (0, 1, -10)), f32); par = lerp(.62, .30, u); m = warp(k.mask, M); i = warp(k.ink, M); F *= (1-m)[..., None]; F += kagit(20, 20)*np.array((.55, .72, .95), f32)*par*m[..., None]*(1-.85*i[..., None])
        F *= lerp(.55, 1, u) if u < .02 else 1
    return F
@plan(f20, f21)
def f_f20(t): F = zemin(t, 40); z = kf(t, [(f20, 1.05), (f21, 1.14, lambda u: u)]); tahtta(F, 960, 1480*z*.98+40, z); F = kaynat(F, t); isik(F, 960, 470, .62, .75); return F
def yalayan(t, ic=False):
    F = zemin(t, 90); e = ELBAS(); K_ = 2.6; bas(F, e, MT(e, 1190, 1760, 760, 500, K_), golge=.5, off=(16, 18)); s = math.sin(t*5.2); mx, my = 782, 548; i = np.zeros((H, W), f32); m = np.zeros((H, W), f32); u = -.35*s
    d = T.q(yum([(mx-30, my-20), (mx+34, my-34-14*u), (mx+84, my-34-34*u), (mx+122, my-14-50*u), (mx+122, my+16-46*u), (mx+88, my+32-34*u), (mx+44, my+36-16*u), (mx-30, my+22)], 2)); cv2.fillPoly(m, d, 1., cv2.LINE_AA, 3); cv2.polylines(i, d, True, 1., 7, cv2.LINE_AA, 3); y = 560+120*s; el = ELEL()
    if ic: q = belge(6, 700, 900, seed=52); bas(F, q, MT(q, 34, 450, mx+122, y, .92, r=.05*s), golge=.55, off=(18, 24), ton=1.16); bas(F, el, MT(el, 1440, 1990, mx+420, y+400, 2.0), golge=.5)
    else: bas(F, zarf(), mektupM(mx+122+176, y, .76, 1.5+.05*s), golge=.55, off=(18, 24), ton=1.16); bas(F, el, MT(el, 1440, 1990, mx+330, y+370, 2.0), golge=.5)
    iz = np.zeros((H, W), f32); cv2.line(iz, (mx+122+16, int(y-190)), (mx+122+16+int(8*s), my), 1., 34, cv2.LINE_AA); F *= (1-.20*cv2.GaussianBlur(iz, (0, 0), 5))[..., None]
    carp(F, 1-m); F += carp(kagit(3, 3, .92).copy(), m); cizgi(F, i); F = kaynat(F, t); return isik(F, 1000, 520, .75, .6)
@plan(f21, f22)
def f_f21(t):
    tm = A('F21@mektubunu')-.6; ty = A('F21@uzatmadan')-.2
    if t < tm:
        F = zemin(t, 40); tas(F, 640); tahtta(F, 1420, 960, .60); e = ELCI(); u = (t-f21-.25)/((tm-f21-.35)/3); h = abs(math.sin(math.pi*u)) if 0 < u < 3 else 0; bas(F, e, MT(e, 1050, 3250, 560, 1010, .44, r=.95*h), golge=.5, off=(14, 16)); F = kaynat(F, t); isik(F, 1000, 540, .85, .5); return F
    if t < ty: F = zemin(t, 90); e = ELCI(); K_ = 1.9; bas(F, e, MT(e, 1190, 1760, 640, 420, K_), golge=.5); u = ob(sg(t, tm+.2, tm+.8), 1.2); bas(F, zarf(), mektupM(lerp(900, 1330, u), lerp(1300, 640, u), .60, lerp(.6, -.12, u)), golge=.6, off=(20, 26), ton=1.16); koy(F, KURSUN, lerp(900, 1333, u), lerp(1300, 646, u), .34, rot=.2, golge=.5); F = kaynat(F, t); return isik(F, 1000, 520, .75, .6)
    return yalayan(t)
@plan(f22, f23)
def f_f22(t): return yalayan(t, True)
@plan(f23, f24)
def f_f23(t):
    b = max(0, 1-abs(t-f23-1.0)/.09, 1-abs(t-f23-1.35)/.09); p = cem_goz(kf(t, [(f23, -.9), (f23+1.5, -.9), (f23+1.8, .7)]), .2, b*.9); F = zemin(t, 40); bas(F, p, MT(p, 1262, 1290, 1050, 540, 2.45)); F = kaynat(F, t); isik(F, 1050, 540, .6, .8); return yazi(F, 'ZEHİRSİZ (HERHALDE)', 470, 850, 104, 'bebas', sg(t, A('F23@zehirli')-.05, A('F23@zehirli')+.15), serit=True)
@plan(f24, f27)
def f_f24(t):
    te, tm = f25+.02, f26+.05
    if t < te: F = zemin(t, 40); tas(F, 640); tahtta(F, 1330, 1040, .72); q = kaftan(); bas(F, q, MT(q, 550, 600, 330, 700, .42), golge=.4); sandikF(F, 640, 860, .42, 1, 90); bas(F, KASE(), MT(KASE(), 1345, 2000, 860, 960, .55), golge=.4); F = kaynat(F, t); return isik(F, 1200, 500, .75, .6)
    if t < tm: F = zemin(t, 40); tas(F, 640); tahtta(F, 1420, 960, .60); e = ELCI(); v = t-te; bas(F, e, MT(e, 1050, 3250, 640-v*v*170-v*120, 1010-10*abs(math.sin(t*6)), .44, r=.10+.04*math.sin(t*6)), golge=.5, off=(14, 16)); F = kaynat(F, t); return isik(F, 1000, 540, .85, .5)
    F = zemin(t, 60); u = io3(sg(t, tm+.35, tm+.8)); sandikF(F, 960, 660, 1.15, u, 210); F = kaynat(F, t); isik(F, 960, 560, .75, .6); return yazi(F, '120.000', 960, 170, 190, 'bebas', sg(t, tm+.6, tm+.8), serit=True)
def kafes(F, t, L):   # L: her sütunun yüksekliği 0..1 (6)
    for i, (X, u) in enumerate(zip((-60, 240, 550, 1220, 1420, 1720), L)): u > 0 and sutun(F, i, X, H*u)
    return F
def cem_kafes(t, s, bx, by, kap=0., k=.62): p = cem_goz(bx, by, kap); F = zemin(t, 40+t*3); bas(F, p, MT(p, 1262, 1262, 965, 520, s, r=.004*math.sin(t*1.1))); F = kaynat(F, t); return isik(F, 965, 560, k, .82)
@plan(f27, f28)
def f_f27(t):
    ty = A('F27@altının')-.3; F = cem_kafes(t, kf(t, [(f27, 2.9), (f28, 2.4)]), kf(t, [(f27, -.6), (ty+.9, .1)]), .1); return kafes(F, t, [io(sg(t, ty+a, ty+a+.8)) for a in (0, .22, .5, .62, .3, .1)])
@plan(f28, f29)
def f_f28(t):
    to, tk = A('F28@biterdi')-.35, A('F28@kaçarsa')-.25
    if t < tk: F = cem_kafes(t, 2.4, .1, .1, sg(t, A('F28@ölürse')-.25, A('F28@ölürse')+.15)*.93); return kafes(F, t, [1-in2(sg(t, to+a, to+a+.45)) for a in (0, .1, .2, .25, .12, .05)])
    return sah(t, 45, [(tk, (1500, 1300, 1.3)), (f29, (1650, 1900, 1.6))], acil=tk, r=.004*math.sin(t*23))
@plan(f29, fson)
def f_f29(t):   # kapak karesi: parmaklık tamamlanır
    ti = A('F29@içeride')-.2; F = cem_kafes(t, kf(t, [(f29, 2.35), (fson, 2.7, lambda u: u)]), kf(t, [(f29, 0.), (ti, 0.), (ti+.4, .0)]), kf(t, [(f29, .4), (ti+.3, .4), (ti+.6, -.1)])); L = [io3(sg(t, a, a+.42)) for a in (f29+.1, f29+.55, A('F29@herkes')-.2, ti, ti+.45, ti+.9)]; F = kafes(F, t, L); return kara(F, t, fson-.6, fson-.05)
# ── G ──
g1, g2, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13, g14, g16, g17, g18, g19, g20, gson = [C(k)-e for k, e in (('G01', .7), ('G02', .3), ('G03', .3), ('G05', .3), ('G06', .7), ('G07', .3), ('G08', .3), ('G09', .45), ('G10', .3), ('G11', .3), ('G12', .7), ('G13', .3), ('G14', .8), ('G16', .3), ('G17', .7), ('G18', .3), ('G19', .3), ('G20', .3), ('H01', .8))]
@plan(g1, g2)
def f_g1(t):
    ty = A('G01@soyuldu')-.15; F = zemin(t); d = sg(t, ty-.3, ty); k = (min(t, ty)-g1)*620; kir(F, 2600+k, 780, v=2); elci_atli(F, 940+30*math.sin(t*3), 1000, 1.05, t, d); u = ou(sg(t, ty-.35, ty+.05)); q = K45()
    if u > 0: [bas(F, q, MT(q, 930, 1090, lerp(X0, X1, u), Y, 1.7, r=r, sx=sx), golge=.55, off=(16, 22), ton=1.1) for X0, X1, Y, r, sx in ((-500, 250, 700, -.35, 1), (2450, 1680, 760, .30, -1))]
    F = kaynat(F, t); isik(F, 960, 520, .75, .6); kunye(F, t, A('G01@papanın')-.1, ty-.4, 'Yeni papanın elçisi', x=1230, y=130); return yazi(F, '1494', 250, 150, 150, 'bebas', sg(t, C('G01')-.1, C('G01')+.1)*(1-sg(t, ty-.5, ty-.3)), serit=True)
@plan(g2, g4)
def f_g2(t):
    F = zemin(t, 0, 200); m = np.zeros((H, W), f32); r = random.Random(3); [cv2.line(m, (int(x), int(y)), (int(x+l), int(y+r.uniform(-5, 5))), 1., 4, cv2.LINE_AA) for x, y, l in ((r.uniform(-100, W), r.uniform(0, H), r.uniform(40, 190)) for _ in range(120))]; cizgi(F, m, .8); u = in2(sg(t, g2-.05, g2+.45)); z = 1.0+.03*(t-g2); bas(F, zarf(), mektupM(960, lerp(-500, 540, u), .98*z, lerp(.8, -.07, u)), golge=.6, off=(22, 30), ton=1.16); koy(F, KURSUN, 965, lerp(-500, 550, u), .52*z, rot=.3, golge=.6); F = kaynat(F, t); return isik(F, 960, 540, .7, .7)
def mek300(t, u=1.):
    F = cantali(t, 1.2); F *= .85; b = bosk(); bas(F, b, MT(b, 550, 400, 960, 500, 1.34, r=.008), golge=.6, off=(24, 30), ton=1.14); return F
SOZ300 = [('Kardeşimi bu dünyanın', 215, 'kardeşimi'), ('sıkıntısından kurtar,', 325, 'sıkıntısından'), ('bedenini bana yolla,', 470, 'bedenini')]
@plan(g4, g5)
def f_g4(t):
    F = mek300(t); F = kaynat(F, t, 5); isik(F, 960, 480, .75, .65); tg = A('G04@üç')-.15; dok(F, t, tg-.1, tg+1.2, yigin(240, 960, 1130, 480, 210, 3), .42); satirlar(F, t, [(s, y, A('G04@'+w)-.1) for s, y, w in SOZ300], b=112); return yazi(F, 'sana 300.000 altın vereyim.', 960, 640, 112, 'serif', sg(t, tg, tg+.2))
@plan(g5, g6)
def f_g5(t):
    F = mek300(t); F = kaynat(F, t, 5); isik(F, 960, 480, .75, .65); [yazi(F, s, 960, y, 112, 'serif', lerp(1, .5, sg(t, g5, g5+.6))) for s, y, w in SOZ300+[('sana 300.000 altın vereyim.', 640, '')]]; return yazi(F, 'GERÇEK Mİ?', 960, 845, 230, 'bebas', sg(t, A('G05@gerçekliği')-.1, A('G05@gerçekliği')+.15))
@plan(g6, g7)
def f_g6(t):
    ti = A('G06@cemi')-.45 if any(q['id'] == 'G06' and q['w'].startswith('cemi') for q in WORDS) else g7-1.3
    if t < ti:
        F = zemin(t); k = (t-g6)*140; kir(F, 900+k, 620); kuleler(F, [('d', 1700-k*.25, 930, 560), ('c', 1880-k*.25, 940, 460)]); b = balta()
        for sr, (y, s, n) in enumerate(((930, .20, 9), (1010, .25, 7), (1100, .31, 6))):
            for i in range(n): x = -260+i*1500/n+k*.9+sr*37; q = MUHAF(); h = 12*s/.2*abs(math.sin(t*5+i+sr)); bas(F, b, MT(b, 80, 1490, x+95*s*2, y-h, s*1.35, r=.03*math.sin(t*5+i)), golge=.25); bas(F, q, MT(q, 1230, 3150, x, y-h, s, r=.025*math.sin(t*5+i)), golge=.35, off=(6, 6))
        F = kaynat(F, t); isik(F, 960, 540, .85, .5); return yazi(F, 'ROMA', 1690, 150, 130, 'bebas', sg(t, g6+.3, g6+.5), serit=True)
    F = sah(t, 89, [(ti, (1330, 1400, 1.9)), (g7, (1350, 1380, 2.1), lambda u: u)], acil=ti); kunye(F, t, ti+.1, g7, 'Fransa kralı', y=870); return F
@plan(g7, g9)
def f_g7(t):   # ödünç: Cem bir yakadan ötekine, karşılığında 500.000
    S1 = zemin(t, 40); cek(S1, t, 115, [(g7, (1360, 1270, 1.5)), (g9, (1360, 1270, 1.6), lambda u: u)], X=460, Y=430); S1 = kaynat(S1, t); isik(S1, 460, 430, .5, .7); S2 = zemin(t, 330); cek(S2, t, 89, [(g7, (1330, 1400, 1.6)), (g9, (1330, 1400, 1.7), lambda u: u)], X=1470, Y=430); S2 = kaynat(S2, t+.2); isik(S2, 1470, 430, .5, .7); F = zemin(t); ikili(F, S1, S2, 985); u = io(sg(t, A('G07@ödünç')-.3, A('G07@ödünç')+.9)); q = CEM57T(); w = sg(t, g7+.1, g7+.5); bas(F, q, MT(q, 1950, 3230, lerp(560, 1360, u), 1130+(1-ou(w))*700-14*abs(math.sin(t*7))*(0 < u < 1), .40, r=.03*math.sin(t*7)*(0 < u < 1)), golge=.55, off=(14, 16)); tb = A('G08@beş')-.15; v = sg(t, tb, tb+.8)
    if v > 0: [koy(F, SIK, 500+x*.75, 1060+y*.9-(1-min(1, max(0, v*1.8-k)*2.2))*700, .36, rot=qq, sy=e, par=p, golge=.4, off=(4, 6)) for y, x, e, qq, p, k in yigin(120, 0, 0, 150, 210, 9) if v*1.8 > k]
    kunye(F, t, g7+.15, tb+.2, 'Papa VI. Alexander, 1492’den beri', x=40, y=880, bo=62)
    return yazi(F, '500.000 REHİN', 500, 800, 130, 'bebas', sg(t, tb+.3, tb+.5), serit=True)
@plan(g9, g12)
def f_g9(t):
    F = zemin(t, 40); tb = A('G10@ben')-.35; p = cem_goz(kf(t, [(g9, -.9), (tb, -.9), (tb+.3, .05)]), kf(t, [(g9, .3), (tb, .3), (tb+.3, .05)]), max(0, 1-abs(t-tb-.05)/.09, 1-abs(t-C('G11')-1.6)/.09)); bas(F, p, MT(p, 1262, 1290, 1480, 520, 2.6+.05*(t-g9))); F = kaynat(F, t); isik(F, 1400, 480, .60, .84); return satirlar(F, t, [('Ben esir bir kişiyim.', 420, A('G10@ben')-.1), ('İster bunlar alsın götürsün,', 640, A('G11@ister')-.1), ('ister siz hapsedin.', 800, A('G11@siz')-.35)], x=70, b=96, hiza='l', serit=True) if t > g10-.1 else F
@plan(g12, g13)
def f_g12(t):
    F = zemin(t); u = sg(t, g12, g13); k = 560*(u-.42*u*u); kir(F, 400+k, 690, v=1); q = ATLI(); f = t*lerp(8, 3.2, u); r_ = lerp(-.06, .05, io(u))+.02*math.sin(f); M_ = MT(q, 900, 2700, 960, 1010-abs(math.sin(f))*lerp(30, 6, u), 1.05, r=r_); bas(F, q, M_, golge=.55, off=(14, 20), ton=1.1); cem_kafa(F, M_, 1.05, r=r_+lerp(0, .34, io(u))); F = kaynat(F, t); F *= np.array((.92, .86, .86), f32)*f32(lerp(1, .82, u)); return isik(F, 960, 520, .7, .7)
@plan(g13, g14)
def f_g13(t):
    ty = A('G13@okuyacak')-.3; F = cantali(t, 1.2); F *= lerp(.8, .5, sg(t, g13, g14)); b = belge(7, 1000, 1200, seed=61); u = ou(sg(t, g13, g13+.8)); v = in2(sg(t, ty+.3, g14+.9)); S = zemin(t, 0); X, Y = 960, lerp(1800, 560, u)+v*900; bas(F, b, MT(b, 500, 600, X, Y, 1.05, r=lerp(-.2, .03, u)+v*.35), golge=.6, off=(24, 30), ton=1.12); a = ANNE(); bas(F, a, MT(a, 1365, 2530, X, Y+60, 2.2, r=.03+v*.35), a=.30*sg(t, A('G13@annesinden')-.1, A('G13@annesinden')+.5)*(1-v), golge=0); F = kaynat(F, t, 5); isik(F, 960, 540, .66, .75); s = sg(t, ty, ty+1.6); s > 0 and F.__setitem__(slice(None), F*(1-s*.0)+cv2.GaussianBlur(F, (0, 0), .1+16*s)*1.0-F*1.0*(1-0)) if False else None
    if s > 0: F = cv2.GaussianBlur(F, (0, 0), .3+13*s)
    kunye(F, t, g13+.5, ty-.1, 'Napoli'); return F
def karanlik(): return np.zeros((H, W, 3), f32)+np.array((.045, .040, .044), f32)
@plan(g14, g16)
def f_g14(t):   # ters baskı: mum söner
    to = A('G14@öldü')-.02; F = zemin(t, 100); m = mum(); z = 1.0+.02*(t-g14); bas(F, m, MT(m, 150, 420, 960, 520, .82*z), golge=0); n = np.zeros((H, W), f32); cv2.line(n, (0, 855), (W, 858), 1., 7, cv2.LINE_AA); cizgi(F, n)
    if t < to: a = alev(); w = .06*math.sin(t*7)+.04*math.sin(t*13.7); kb = lerp(1, .55, sg(t, to-1.2, to)); bas(F, a, MT(a, 100, 272, 960, 520-(420-288)*.82*z, .52*z*kb, r=w, sy=1+.08*math.sin(t*9)), golge=0)
    else:
        u = t-to; i = np.zeros((H, W), f32); L = [(960+26*math.sin(j*.5-u*3)*j/18, 412-j*15*min(1, u*1.2)) for j in range(26)]; cv2.polylines(i, T.q(L), False, .9*max(0, 1-u*.42), 6, cv2.LINE_AA, 3); cizgi(F, i)
    F = kaynat(F, t); ters(F)
    if t < to: g = np.exp(-(((xx-960)/520)**2+((yy-370)/400)**2)).astype(f32); F *= (.30+.95*g)[..., None]
    else: F *= f32(lerp(.62, .26, sg(t, to, to+1.6)))
    yazi(F, '25 ŞUBAT 1495', 960, 190, 150, 'bebas', sg(t, C('G14')-.1, C('G14')+.15)*(1-sg(t, C('G15')-.2, C('G15'))), KREM); return yazi(F, '35 YAŞINDAYDI', 960, 190, 150, 'bebas', sg(t, C('G15')-.05, C('G15')+.15), KREM)
@plan(g16, g17)
def f_g16(t): F = zemin(t, 100); k = kadeh(); bas(F, k, MT(k, 210, 300, 960, 500, 1.15), golge=0); F = kaynat(F, t); ters(F); isik(F, 960, 480, .5, .85); yazi(F, 'SÖYLEYEN ÇOK', 420, 480, 130, 'bebas', sg(t, A('G16@söyleyen')-.05, A('G16@söyleyen')+.15), KREM); return yazi(F, 'KANITLAYAN YOK', 1500, 480, 130, 'bebas', sg(t, A('G16@kanıtlayan')-.05, A('G16@kanıtlayan')+.15), KREM)
@plan(g17, g18)
def f_g17(t):
    F = zemin(t, 100); n = np.zeros((H, W), f32); cv2.line(n, (0, 900), (W, 904), 1., 7, cv2.LINE_AA); cizgi(F, n); [bas(F, TURK75(), MT(TURK75(), 1100, 3080, x, y, s, sx=sx), golge=0) for x, y, s, sx in ((520, 902, .33, 1), (740, 902, .35, 1), (985, 902, .33, -1), (1205, 902, .35, -1), (1415, 902, .32, -1))]; F = kaynat(F, t); ters(F); return isik(F, 960, 660, .5, .85)
@plan(g18, g19)
def f_g18(t):   # aynı kaftan
    tk = A('G18@kaftanını')-.45
    if t < tk: F = zemin(t, 120); cek(F, t, 65, [(g18, (2230, 1690, 2.4)), (tk, (2250, 1690, 2.6), lambda u: u)], acil=g18, X=900); F = kaynat(F, t); F *= np.array((.80, .66, .58), f32); isik(F, 900, 480, .62, .8); kunye(F, t, A('G18@sinan')-.05, tk-.02, 'Sinan Bey', x=1240, y=880); return F
    F = zemin(t, 120); q = kaftan(); bas(F, q, MT(q, 550, 640, 960, 560, .86+.03*(t-tk), r=.01*math.sin(t*1.7)), golge=.55, off=(18, 22)); F = kaynat(F, t); F *= np.array((.80, .66, .58), f32); return isik(F, 960, 520, .62, .8)
@plan(g19, g20)
def f_g19(t):
    F = zemin(t, 100); i = np.zeros((H, W), f32); r = random.Random(2); u = t-g19
    for j in range(9): w = 6*math.sin(t*5+j); cv2.polylines(i, T.q([(925+j*9+w*k/12, -10+k*52+(t*900 % 52)) for k in range(12)]), False, 1., 4, cv2.LINE_AA, 3)
    for j in range(7): R_ = (j*95+u*190) % 660; cv2.ellipse(i, (960, 690), (int(R_*1.35), int(R_*.36)), 0, 0, 360, max(0, 1-R_/660), 6, cv2.LINE_AA)
    cizgi(F, i); F = kaynat(F, t); ters(F); return isik(F, 960, 600, .6, .8)
@once
def kumas():   # sarık bezi: uzun, yumuşak kıvrımlar
    s = T(W+200, 260, 44); s.alan([(-20, 14)]+[(x, 14+9*math.sin(x/90)) for x in range(0, W+220, 20)]+[(W+220, 246)]+[(x, 246+9*math.sin(x/110)) for x in range(W+200, -20, -20)], 6)
    for k in range(9):
        x0 = s.r.uniform(-100, W-200); L = s.r.uniform(500, 1300); y0 = 40+k*22; e = s.r.uniform(-1, 1); q = [(x0+L*u, y0+(26*e)*math.sin(u*math.pi*1.2)+10*math.sin(u*7+k)) for u in np.linspace(0, 1, 40)]; s.cz(q, 4 if k % 3 else 6)
        for u in np.linspace(.05, .55, 26): x, y = x0+L*u, y0+(26*e)*math.sin(u*math.pi*1.2)+10*math.sin(u*7+k); s.cz([(x, y), (x+9, y+s.r.uniform(10, 24))], 3)
    return s.P()
@plan(g20, gson)
def f_g20(t):   # sarığın bezi ekranı örter
    tk = A('G20@sarığının')-.35; F = zemin(t, 100); h = SARIK()
    if t < tk: bas(F, h, MT(h, 1246, 1212, 960, 540, 3.1+.10*(t-g20), r=-.02), golge=0); F = kaynat(F, t); ters(F); return isik(F, 960, 520, .55, .85)
    k_ = 1-io(sg(t, tk, tk+1.1)); k_ > .02 and bas(F, h, MT(h, 1246, 1212, 960, 540, 3.25*k_, r=-.03-(1-k_)*5), golge=0); ters(F); isik(F, 960, 520, .55, .85); q = kumas(); u = (t-tk)/2.5
    for k in range(6):
        v = io(sg(u, k*.13, k*.13+.35)); yn = 1 if k % 2 == 0 else -1; X = -yn*(W+260)*(1-v)-100
        if v > 0: bas(F, q, np.array(((1, .02*yn, X), (0, .98, k*182-38)), f32), golge=.5, off=(4, 14), ton=1.2)
    return kaynat(F, t, 4)
# ── H ──
h1, h3, h4, h5, h6, h8, h9, h10, h11, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22, hson = [C(k)-e for k, e in (('H01', .8), ('H03', .7), ('H04', .3), ('H05', .2), ('H06', .3), ('H08', .7), ('H09', .15), ('H10', .7), ('H11', .4), ('H13', .4), ('H14', .3), ('H15', .15), ('H16', .6), ('H17', .9), ('H18', .7), ('H19', .2), ('H20', .15), ('H21', .6), ('H22', .5), ('H23', 0))]; BIT = 653.39
@plan(h1, h3)
def f_h1(t):
    tk = C('H02')-.45
    if t < tk: p = cem_goz(kf(t, [(h1, .1), (tk, -.2)]), .3, .25+.75*max(0, 1-abs(t-h1-1.6)/.1)); F = zemin(t, 40); z = 4.6+.12*(t-h1); bas(F, p, MT(p, 1285, 1318, 960, 520, z), acil=sg(t, h1, h1+.5)); F = kaynat(F, t); F *= np.array((.72, .66, .64), f32); return isik(F, 960, 520, .55, .85)
    F = cantali(t, 1.2); F *= .85; b = bosk(); u = ou(sg(t, tk, tk+.6)); bas(F, b, MT(b, 550, 400, 960, lerp(1700, 520, u), 1.36, r=lerp(.2, .006, u)), golge=.6, off=(24, 30), ton=1.16); F = kaynat(F, t, 5); isik(F, 960, 500, .78, .6); return satirlar(F, t, [('Beni ülkeme götürün,', 330, A('H02@beni')-.1), ('benim yüzümden', 570, A('H02@benim')-.1), ('savaş çıkarmasınlar.', 720, A('H02@savaş')-.1)], b=136)
    q = kumas(); F = zemin(t, 100); [bas(F, q, np.array(((1, .02*(1 if k % 2 == 0 else -1), -100), (0, .98, k*182-38)), f32), golge=.5, off=(4, 14), ton=1.2) for k in range(6)]; F = kaynat(F, t, 4); isik(F, 960, 500, .85, .45); return F
@plan(h3, h4)
def f_h3(t):
    F = sah(t, 83, [(h3, (1880, 1320, 2.1)), (h4, (1890, 1290, 2.6), lambda u: u)], acil=h3, isk=(960, 480, .65, .72)); return yazi(F, 'İSTANBUL', 260, 150, 120, 'bebas', sg(t, A('H03@istanbula')-.1 if any(q['id'] == 'H03' and q['w'].startswith('istanbula') for q in WORDS) else h3+.6, h3+1.2), serit=True)
@plan(h4, h5)
def f_h4(t): F = sah(t, 83, [(h4, (1590, 1540, 1.9)), (h5, (1610, 1500, 2.0), lambda u: u)], acil=h4); kunye(F, t, h4+.3, h5-.05, 'Venedik’in elçisi', y=860); return F
def arkadan(t, z, kol=0., X=960, golge=0., yk=560):
    F = zemin(t, 150); d = DUVAR(); bas(F, d, MT(d, 1110, 635, 985, 470, 2.75), a=.38); bayezid_arka(F, X, yk+230*z*.5, 1.0*z, kol, 0)
    F = kaynat(F, t)
    if golge > 0: kurye_golge(F, t, lerp(1900, 1480, golge), 1190, 2.3, .62, 0, eg=.12, bs=1.0)
    return isik(F, X, 480, .68, .72)
@plan(h5, h8)
def f_h5(t):
    ti = A('H07@başına')-.75; ta = A('H07@allah')-.1; kol = io(sg(t, ti, ti+.8)); F = arkadan(t, kf(t, [(h5, 1.15), (ti, 1.25), (ti+1., 1.5), (h8, 1.75, lambda u: u)]), kol); F = yazi(F, 'Demek doğruymuş.', 480, 830, 100, 'serif', sg(t, A('H06@demek')-.05, A('H06@demek')+.2)*(1-sg(t, ti-.2, ti)), serit=True); return F
@plan(h8, h9)
def f_h8(t): F = arkadan(t, 1.8+.05*(t-h8), 1., yk=560); yazi(F, 'ŞÜKÜR?', 300, 800, 190, 'bebas', sg(t, A('H08@şükür')-.05, A('H08@şükür')+.12), serit=True); return yazi(F, 'YAS?', 1650, 800, 190, 'bebas', sg(t, A('H08@yas')-.05, A('H08@yas')+.12), serit=True)
@plan(h9, h10)
def f_h9(t): return kara(arkadan(t, 1.0, 1., X=760, golge=ou(sg(t, h9, h9+1.0))), t, h10-.5, h10)
@plan(h10, h11)
def f_h10(t):
    F = zemin(t, 60); q = tabut(); u = ou(sg(t, h10-.05, h10+1.0)); bas(F, q, MT(q, 750, 500, lerp(-900, 960, u), 860, 1.0), golge=.5, off=(16, 22)); F = kaynat(F, t); return isik(F, 960, 640, .8, .6)
@plan(h11, h13)
def f_h11(t):   # pazarlık biter sanmıştım; bitmedi
    td, tb = A('H11@biter')-.2, A('H12@bitmedi')-.12; F = zemin(t, 60); q = tabut(); bas(F, q, MT(q, 750, 500, 960, 860, 1.0), golge=.5, off=(16, 22)); F = kaynat(F, t); isik(F, 960, 640, .8, .6); L = []
    for i, a in enumerate((0, .1, .2, .25, .12, .05)): L.append(max(1-in2(sg(t, td+a, td+a+.5)), io3(sg(t, tb+a*.7, tb+a*.7+.35))))
    return kafes(F, t, L)
@plan(h13, h14)
def f_h13(t):
    tk = A('H13@yıllarca')-.2; F = zemin(t); kir(F, 3000+(t-h13)*8, 620); z = 1.0+.012*(t-h13); kuleler(F, [('a', 640, 985, 520), ('b', 1310, 985, 470), ('d', 1130, 990, 700*z), ('c', 890, 1000, 860*z)]); u = ou(sg(t, h13+.3, h13+2.2)); q = tabut(); u < 1 and bas(F, q, MT(q, 750, 500, lerp(2300, 965, u), 1035, lerp(.34, .24, u)), golge=.4); v = sg(t, h13+2.3, h13+2.9); b = balta()
    for x, sx in ((700, 1), (1235, -1)): w = v; w > 0 and (bas(F, b, MT(b, 80, 1490, x+46*sx, 1040, .36), a=w, golge=.3), bas(F, MUHAF(), MT(MUHAF(), 1230, 3150, x, 1040, .27, sx=sx), a=w, golge=.45))
    F = kaynat(F, t)
    if t > tk: g = .5+.5*math.cos((t-tk)*4.4); F *= np.array((lerp(.72, 1, g), lerp(.58, 1, g), lerp(.52, 1, g)), f32)
    isik(F, 960, 560, .85, .5); return yazi(F, 'NAPOLİ', 260, 150, 130, 'bebas', sg(t, A('H13@napoli')-.1, A('H13@napoli')+.1), serit=True)
@plan(h14, h15)
def f_h14(t):
    ts = A('H14@sekiz')-.1; F = zemin(t, 60); G = zemin(t); kir(G, 3060, 620); kuleler(G, [('a', 640, 985, 520), ('b', 1310, 985, 470), ('d', 1130, 990, 700), ('c', 890, 1000, 860)]); F = F*.74+G*.26; F = kaynat(F, t); i = np.zeros((H, W), f32); r = random.Random(5)
    for j in range(8):
        u = sg(t, ts+j*.13, ts+j*.13+.10); x = 470+j*140
        if u > 0: cv2.line(i, (x, 640), (int(x+r.uniform(-14, 14)*u), int(640+240*u)), 1., 26, cv2.LINE_AA)
    cizgi(F, i); isik(F, 960, 560, .85, .5); yazi(F, 'OCAK 1499', 960, 190, 120, 'bebas', sg(t, h14+.2, h14+.4)); yazi(F, 'NAPOLİ', 260, 150, 130, 'bebas', 1, serit=True); return yazi(F, '8 GÜN', 960, 430, 300, 'bebas', sg(t, ts, ts+.15))
@plan(h15, h16)
def f_h15(t): F = sah(t, 31, [(h15, (1540, 1420, 1.08)), (h16, (1540, 1560, 1.16), lambda u: u)], acil=h15, r=.008*math.sin(t*1.8)); return F
@plan(h16, h17)
def f_h16(t):
    F = zemin(t); kiyi_ = BULUT(); deniz(F, t, 600); bas(F, kiyi_, MT(kiyi_, 1250, 780, 900, 200, 1.6), a=.6); u = sg(t, h16, h17); g = GEMI2(); bas(F, g, MT(g, 1500, 2400, lerp(1250, 1000, ou(u)), 930+8*math.sin(t*1.4), lerp(.50, .62, ou(u)), r=.012*math.sin(t*1.1), sx=-1), golge=.25); q = tabut(); bas(F, q, MT(q, 750, 500, lerp(1250, 1000, ou(u))-20, 930-lerp(.50, .62, ou(u))*590+8*math.sin(t*1.4), lerp(.50, .62, ou(u))*.40, r=.012*math.sin(t*1.1)), golge=.35, off=(5, 6)); D = deniz_ink(); d = np.zeros((H, W), f32); d[900:] = D[330:510, 150:150+W]; K_ = np.zeros((H, W), f32); K_[905:] = 1; K_ = cv2.GaussianBlur(K_, (0, 0), 3); F = F*(1-K_[..., None])+kagit(30, 200)*K_[..., None]; cizgi(F, d); F = kaynat(F, t); return isik(F, 1000, 520, .85, .5)
def tabut_katir(F, X, Y, s, t, a=1.):   # iki katır arasında tabut; altın yok
    f = t*3.2; katir_yuru(F, X+640*s*1.6, Y, s, f, altin=False); katir_yuru(F, X-640*s*1.6, Y, s, f+1.1, altin=False); q = tabut(); hop = 6*math.sin(f*2)*s; i = np.zeros((H, W), f32); yk = Y-900*s
    for dy in (0, 60): cv2.line(i, (int(X-900*s), int(yk+dy*s+hop)), (int(X+960*s), int(yk+dy*s+hop)), 1., max(4, int(26*s)), cv2.LINE_AA)
    cizgi(F, i); bas(F, q, MT(q, 750, 280, X, yk-150*s+hop, 1.05*s, r=.008*math.sin(f)), golge=.45); return F
@plan(h17, h18)
def f_h17(t): F = zemin(t); k = (t-h17)*150; kir(F, 1800+k, 770, v=2); sehir(F, 1900-k*.42, 930, .62, -1); tabut_katir(F, 860+(t-h17)*10, 1000, .47, t); F = kaynat(F, t); isik(F, 960, 520, .85, .5); return yazi(F, 'BURSA', 240, 150, 130, 'bebas', sg(t, A('H17@bursaya')-.1 if any(q['id'] == 'H17' and q['w'].startswith('bursaya') for q in WORDS) else h17+.8, h17+1.3), serit=True)
@plan(h18, h19)
def f_h18(t):   # boş parmaklık
    F = zemin(t, 40); p = blok(72, 840, 930, 1190, 1240, 3.0) if False else DUVAR(); bas(F, p, MT(p, 1110, 635, 985, 540, 2.95), a=.6); F = kaynat(F, t); isik(F, 960, 540, .7, .75); kafes(F, t, [1]*6); return yazi(F, '13 YIL', 960, 540, 330, 'bebas', sg(t, A('H18@on')-.05, A('H18@on')+.15), serit=True)
@plan(h19, h20)
def f_h19(t):
    F = cantali(t); z = 1.05+.02*(t-h19); L = yigin(150, 1500, 1010, 260, 520, 12); [koy(F, SIK, 960+(x-960)*z, 540+(y-540)*z, .46*z, rot=q, sy=e, par=p, golge=.4, off=(4, 6)) for y, x, e, q, p, k in L]; bas(F, zarf(), mektupM(640, 520, .80*z, -.08), golge=.6, off=(22, 30), ton=1.16); sol, sag = muh_yari(); koy(F, sol, 600, 530, .48, rot=-.1, golge=.6); koy(F, sag, 690, 545, .48, rot=.5, golge=.6); F = kaynat(F, t, 5); return isik(F, 900, 540, .62, .8)
@plan(h20, h21)
def f_h20(t): F = zemin(t); k = (t-h20)*170; kir(F, 4000+k, 640); katir_yuru(F, 1180+(t-h20)*20, 975, .50, t*4.3+1.3, altin=False); kurye_golge(F, t, 560+(t-h20)*22, 1090, 1.45); F = kaynat(F, t); F *= np.array((.86, .82, .84), f32); isik(F, 960, 520, .8, .6); return kara(F, t, h21-.6, h21-.05)
@plan(h21, h22)
def f_h21(t):
    F = cantali(t, 1.2); F *= .8; b = bosk(1500, 760, 71); u = ou(sg(t, h21, h21+.8)); Y = lerp(1700, 540, u); bas(F, b, MT(b, 750, 380, 960, Y, 1.14, r=0), golge=.6, off=(24, 30), ton=1.14); [yazi(F, m, 960, Y+dy, 108, 'serif') for m, dy in (('Sen bister-i gülde yatasın', -255), ('şevk ile handân,', -130), ('ben kül döşenem', 75), ('külhen-i mihnetde, sebeb ne', 200))]; F = kaynat(F, t, 5); return kara(isik(F, 960, 540, .72, .7), t, h21, h21+1e-3) if False else (isik(F, 960, 540, .72, .7), kunye(F, t, h21+.5, h22-.05, 'Cem Sultan’ın divanından'))[0]
@plan(h22, BIT+1)
def f_h22(t):
    from bc import gul_kul
    tk = A('H22@ben')-.6; F = gul_kul(t, h22, tk, BIT)
    if t < tk: return satirlar(F, t, [('Sen gül döşeğinde', 420, A('H22@sen')-.1), ('gülerek yatarken,', 590, A('H22@gülerek')-.1)], b=104, serit=True)
    ts = C('H23')-.08
    if t < ts-.35: return satirlar(F, t, [('ben külün içinde', 700, A('H22@ben')-.05), ('yatıyorum.', 868, A('H22@yatıyorum')-.1)], b=104, serit=True)
    tp = ts+2.35
    if t < tp: F *= 1-sg(t, ts-.35, ts)*.97; return yazi(F, 'SEBEP NE?', 960, 540, 330, 'bebas', sg(t, ts, ts+.18)*(1-sg(t, tp-.35, tp-.05)), KREM)
    # son kare: kapının önünde küçük pabuçlar; yanlarına tek bir altın düşer
    u = t-tp; F = odaF(t, 1.34+.03*u, 960, 690); K_ = kaynat(F, t); F = K_; d = u-1.55
    if d > -.45: v = (d+.45)/.45; x, y = 1225, 838; Y = lerp(-80, y, v*v) if v < 1 else y-120*abs(math.sin(d*7.5))*math.exp(-d*4.2); don = math.cos(d*13*math.exp(-max(0, d)*1.1)) if v > 1 else math.cos(v*9); yat = io(sg(d, .9, 1.7)); koy(F, AKCE, x, Y+20*yat, .22, rot=.3*yat, sx=lerp(max(.08, abs(don)), 1, yat), sy=lerp(1, .42, yat), golge=.55, off=(10, 14))
    isik(F, 990, 640, .50, .92); F *= sg(t, tp, tp+.9); return kara(F, t, BIT-1.5, BIT-.3)
for f in (f_g14, f_g16, f_g17, f_g19, f_g20, f_h1): f.tonsuz = True

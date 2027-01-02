"""El: bilek (0,0), +x yönüne uzanır, boyu ~105. Parmaklar eklemli; dış çizgi birleşik biçimden çıkar."""
from murekkep import *
def _dis(p, en=150.):
    """Birleşik biçimin yalnız dış çizgisi: parmak aralarında kalan küçük delikler leke gibi duruyordu."""
    o = skia.Path(); m = skia.PathMeasure(p, False)
    while True:
        L = m.getLength()
        if L > en: m.getSegment(0, L, o, True); o.close()
        if not m.nextContour(): break
    return o
def _pr(P, w): n = 18; Q = ornek(P, n); u = np.linspace(0, 1, n); z = np.interp(u, np.linspace(0, 1, len(w)), w); z[-3:] *= (.93, .76, .46); return serit(Q, z)
# her poz: avuç, arkadaki parmaklar, öndeki parmaklar, başparmak, iç çizgiler
POZ = {
 # el öptürmek: avuç aşağı, parmaklar gevşek iner; başparmak yanda
 'uzat': dict(av=[(-8, -15), (14, -19), (40, -23), (60, -18), (66, -4), (58, 12), (34, 17), (10, 15), (-8, 15)], ark=[([(52, 4), (70, 15), (80, 30)], (15, 13, 10)), ([(57, 0), (78, 10), (91, 28)], (16, 14, 10))], on=[([(58, -6), (83, 0), (100, 20)], (17, 14, 10)), ([(56, -12), (82, -10), (102, 7)], (17, 14, 10))], bas=[([(14, 8), (36, 23), (60, 25)], (19, 16, 11))], ic=[[(66, -17), (76, -15)], [(20, -8), (38, -12), (50, -10)]]),
 # avuç yukarı, vermek
 'ver': dict(av=[(-8, -14), (14, -14), (38, -12), (60, -4), (62, 8), (40, 20), (12, 19), (-8, 14)], ark=[([(50, 0), (76, -6), (96, -16)], (15, 13, 10)), ([(54, 2), (82, -2), (104, -9)], (16, 14, 10))], on=[([(54, 6), (82, 5), (104, 0)], (16, 14, 10)), ([(48, 10), (74, 12), (94, 9)], (15, 13, 10))], bas=[([(12, -4), (30, -21), (50, -29)], (18, 15, 11))], ic=[[(16, 4), (34, 8), (50, 4)]]),
 # bir şeyi kavramak (sap, dizgin, perde): parmaklar sarar
 'tut': dict(av=[(-8, -15), (12, -18), (34, -22), (48, -16), (52, 0), (48, 18), (28, 22), (8, 17), (-8, 14)], ark=[], on=[([(40, 14), (56, 17), (52, 27), (36, 25)], (14, 13, 11)), ([(44, 5), (62, 7), (60, 18), (40, 17)], (15, 14, 12)), ([(44, -6), (65, -5), (64, 7), (42, 7)], (16, 15, 12)), ([(42, -16), (63, -17), (64, -5), (42, -4)], (16, 15, 12))], bas=[([(6, -8), (24, -19), (44, -18), (58, -4)], (19, 18, 16, 12))], ic=[]),
 # kalem ya da kaşık tutmak: başparmakla işaret parmağı uçta buluşur
 'kalem': dict(av=[(-8, -15), (14, -19), (38, -20), (52, -10), (52, 8), (40, 20), (14, 19), (-8, 15)], ark=[([(40, 14), (60, 19), (60, 30), (44, 29)], (14, 13, 10)), ([(46, 8), (68, 14), (70, 26), (54, 27)], (15, 13, 10))], on=[([(46, -1), (72, 7), (84, 21)], (15, 13, 9)), ([(44, -12), (72, -12), (92, 12)], (16, 14, 9))], bas=[([(14, 4), (40, 20), (64, 22), (85, 16)], (18, 16, 13, 9))], ic=[[(60, -15), (70, -13)]]),
 # kâğıdın kenarını tutmak: parmaklar bize bakan yüzde, başparmak arkada kalır
 'sar': dict(av=[(-8, -15), (14, -19), (36, -22), (52, -17), (56, 0), (52, 15), (30, 19), (8, 16), (-8, 15)], ark=[], on=[([(44, 13), (64, 18), (78, 17)], (15, 13, 10)), ([(50, 5), (74, 8), (91, 8)], (16, 14, 10)), ([(50, -5), (77, -5), (96, -3)], (16, 14, 10)), ([(46, -14), (71, -16), (88, -13)], (15, 13, 10))], bas=[], ic=[[(16, -8), (32, -11), (44, -9)]]),
 # kâğıdı kenarından kıstırmak: başparmak bize bakan yüzde, parmaklar arkada
 'kis': dict(av=[(-8, -15), (14, -19), (34, -21), (47, -14), (51, 2), (46, 16), (28, 21), (8, 16), (-8, 15)], ark=[], on=[], bas=[([(10, 2), (34, 10), (62, 9), (88, 2)], (22, 19, 16, 11))], ic=[[(16, -10), (30, -13), (40, -10)]]),
 # düz duran el (diz, göğüs, omuz)
 'dur': dict(av=[(-8, -15), (14, -18), (40, -22), (60, -16), (64, 0), (58, 14), (34, 19), (10, 16), (-8, 15)], ark=[([(52, 10), (72, 15), (86, 16)], (14, 12, 9))], on=[([(56, 5), (80, 9), (98, 9)], (16, 13, 10)), ([(58, -4), (85, -3), (105, -1)], (16, 14, 10)), ([(55, -12), (80, -14), (99, -12)], (16, 13, 10))], bas=[([(12, 8), (32, 24), (54, 29)], (18, 15, 10))], ic=[[(18, -6), (36, -9), (48, -7)]]),
}
SON_EL = [None]                                                                            # son çizilen el; araya giren kâğıdın üstüne yeniden çizmek için
MANSET = [None]                                                                            # kisi.yen son çizdiği kol ağzını buraya bırakır
def el(b, x, y, a=0., s=1., poz='uzat', ayna=1, ten=TEN, golge=None, w=3.4, elde=None):
    """elde(b): parmakların arkasında, avucun önünde çizilecek nesne (kaşık sapı, kalem). Az önce bir yen çizildiyse el onun ağzından çıkar: önce ağzın karanlığı, sonra el, en üstte manşet."""
    m = MANSET[0]; MANSET[0] = None; SON_EL[0] = (b, b.C.getTotalMatrix(), m, (x, y, a, s, poz, ayna, ten, golge, w, elde))
    if m and m['b'] is b:
        M = b.C.getTotalMatrix(); p = M.mapXY(x, y); q = m['M'].mapXY(*m['uc']); z = m['M'].mapRadius(1.)
        if math.hypot(p.x()-q.x(), p.y()-q.y()) < z*m['w']*.55: m['agiz'](); _el(b, x, y, a, s, poz, ayna, ten, golge, w, elde); m['ust'](); return
    _el(b, x, y, a, s, poz, ayna, ten, golge, w, elde)
def el_yine(b):
    """Son eli, ondan sonra çizilmiş kâğıdın üstüne bir daha çizer: kâğıt parmakların altında kalır."""
    q = SON_EL[0]
    if not q or q[0] is not b: return
    b.save(); [k_.setMatrix(q[1]) for k_ in b.k]; _el(b, *q[3]); b.restore(); (q[2]['ust']() if q[2] and q[2]['b'] is b else None)
def pz(eski, yeni, v, esik, g=.06):
    """Elin biçimi tek karede değişmesin: v, esik'i geçerken yeni biçim eskisinin üstünde belirir, sonra eskisi silinir; arada el saydamlaşmaz."""
    return (eski, yeni, ln(v, esik-g, esik+g))
def _el(b, x, y, a, s, poz, ayna, ten, golge, w, elde):
    if isinstance(poz, tuple):
        p1, p2, u = poz
        if 0 < u < 1:
            for p_, g_ in ((p1, 1-ln(u, .5, 1.)), (p2, ln(u, 0., .6))): b.kat(g_) if g_ < 1 else None; _el(b, x, y, a, s, p_, ayna, ten, golge, w, elde); b.restore() if g_ < 1 else None
            return
        poz = p1 if u <= 0 else p2
    P = POZ[poz]; g = golge or kar(ten, SEPYA, .45); b.save(); b.tasi(x, y); b.don(a); b.olc(s, s*ayna); z = b.olcek()*b.S; L = min(2., max(.55, (1.0/max(.05, z))**.6)); INC = kar(MUREKKEP, g, .35)
    def parca(p, gol=True):
        b.boya(p, ten); b.save(); b.kirp(p); q = skia.Path(p); q.offset(0, 9 if ayna > 0 else -9); d = skia.Op(p, skia.Op(q, p, skia.kIntersect_PathOp) or skia.Path(), skia.kDifference_PathOp)
        b.yika(egri([(-20, 8), (40, 15), (110, 30), (110, 60), (-20, 60)]) if ayna > 0 else egri([(-20, 12), (110, 30), (110, 60), (-20, 60)]), g, .34, 7); b.restore(); b.kontur(p, w*L, MUREKKEP, uc=.62, en=34)
    for q, w_ in P['ark']: parca(_pr(q, w_))
    av = egri(P['av']); pr = [_pr(q, w_) for q, w_ in P['on']]
    if elde and not P['bas']: elde(b)
    b.boya(av, ten); t = av
    for q in pr[::-1] if poz != 'tut' else pr: (b.boya(q, ten), b.kontur(q, w*L*.9, MUREKKEP, uc=.62, en=30))
    hep = av; bp = [_pr(q, w_) for q, w_ in P['bas']]
    for q in pr: hep = skia.Op(hep, q, skia.kUnion_PathOp) or hep
    b.boya(av, ten); tum_ = hep
    for q in bp: b.boya(q, ten); tum_ = skia.Op(tum_, q, skia.kUnion_PathOp) or tum_
    b.save(); b.kirp(tum_); b.yika(egri([(-20, 6), (40, 12), (110, 26), (110, 60), (-20, 60)]), g, .30, 8); b.restore(); b.kontur(_dis(hep), w*L, MUREKKEP, uc=.6, en=60)
    for q in P['ic']: b.hat(firca(q, 2.2*L), INC, .6)
    if elde: elde(b)
    for (q_, w_), q in zip(P['bas'], bp):
        Q = ornek(q_, 18); z = np.interp(np.linspace(0, 1, 18), np.linspace(0, 1, len(w_)), w_); z[-3:] *= (.93, .76, .46)
        if elde or poz in ('tut', 'kis'): b.boya(serit(Q[5:], z[5:]), ten); b.save(); b.kirp(serit(Q[5:], z[5:])); b.yika(egri([(-20, 6), (40, 12), (110, 26), (110, 60), (-20, 60)]), g, .30, 8); b.restore()
        if poz in ('tut', 'kis'):                                                                    # başparmak parmakların üstüne kapanır
            T_ = turev(Q); T_ /= np.hypot(T_[:, 0], T_[:, 1])[:, None]+1e-6; N_ = np.stack([-T_[:, 1], T_[:, 0]], 1)*z[:, None]*.5; b.hat(firca([tuple(p) for p in np.vstack([(Q+N_)[4:], (Q-N_)[:2:-1]])], w*L, n=40, uc=(.25, .3), us=.3), MUREKKEP); continue
        tb = skia.Op(q, av, skia.kDifference_PathOp); y_ = -7 if q_[-1][1] > 0 else 7; b.hat(firca([(q_[0][0]+6, q_[0][1]+y_)]+[(u[0], u[1]+y_) for u in q_[1:]], 2.6*L, uc=(.1, .5)), MUREKKEP); b.kontur(_dis(tb, 30.), w*L, MUREKKEP, uc=.6, en=30) if tb and not tb.isEmpty() else None
    b.restore()
__all__ = [n for n in globals() if not n.startswith('_')]

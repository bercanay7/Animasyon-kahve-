"""Çini kuşları. Gövde yandan, kanat iki düzlemli gerçek çırpış (kol ve el ayrı açıda, el gecikir), izdüşümle çizilir.
kus(c, tur, x, y, s, **poz): s=1 → gövde yaklaşık 100 birim. kanat=None: kapalı; sayı: çırpış açısı (derece)."""
import math, skia, numpy as np
from cini import renk, kar, sm, AK, KOB, LAC, TUR, ZUM, MER, TAH, SOL, KUM
from cizgi import dolgu, kalem, yol, serit
D = math.radians
TUR_ = dict(
  kuyruksallayan=dict(L=78, H=44, by=6, bas=19, gaga=(17, 5, 0), ky=('uzun', 78, 3), bc=26, sirt=SOL, karin=AK, kn=(KOB, SOL, KOB), leke=MER, tac=KOB, kan=1.25),
  huthut=dict(L=100, H=52, by=20, bas=20, gaga=(48, 6, .35), ky=('band', 62, 4), bc=22, sirt=(226, 138, 92), karin=(240, 206, 172), kn=((226, 138, 92), AK, TAH), ibik='yelpaze', serit=True, kan=1.4),
  bulbul=dict(L=84, H=48, by=6, bas=20, gaga=(18, 6, 0), ky=('duz', 46, 3), bc=26, sirt=(226, 170, 84), karin=(250, 234, 204), kn=((226, 170, 84), KOB, TAH), kan=1.3),
  ordek=dict(L=130, H=80, by=30, bas=27, yassi=True, gaga=(34, 17, 0), ky=('kisa', 28, 3), bc=14, sirt=TUR, karin=AK, bs=ZUM, tasma=AK, kn=(TUR, MER, KOB), pul=True, kan=1.3),
  sahin=dict(L=112, H=62, by=14, bas=24, gaga=(20, 13, .8), ky=('duz', 66, 4), bc=22, sirt=KOB, karin=AK, kn=(KOB, SOL, LAC), benek=TAH, kan=1.85),
  balikcil=dict(L=104, H=50, by=96, bas=17, gaga=(58, 8, 0), ky=('kisa', 24, 3), bc=112, sirt=SOL, karin=AK, kn=(SOL, AK, LAC), ibik='sarkik', tac=LAC, kan=1.7),
  tavus=dict(L=112, H=58, by=62, bas=16, gaga=(18, 7, .2), ky=('tavus', 190, 7), bc=40, sirt=TUR, karin=KOB, bs=KOB, kn=(ZUM, MER, KOB), ibik='telli', pul=True, kan=1.3),
  papagan=dict(L=96, H=52, by=8, bas=26, gaga=(17, 17, 1.2), ky=('uzun', 104, 3), bc=16, sirt=ZUM, karin=(120, 178, 120), kn=(ZUM, MER, KOB), tasma=MER, kan=1.4),
  keklik=dict(L=92, H=66, by=8, bas=21, gaga=(14, 9, .3), ky=('kisa', 24, 3), bc=20, sirt=(178, 168, 176), karin=KUM, kn=(KOB, AK, MER), gg=MER, serit=True, kan=1.1),
  turna=dict(L=112, H=52, by=92, bas=16, gaga=(38, 7, 0), ky=('kisa', 34, 4), bc=104, sirt=AK, karin=AK, bs=TAH, tac=MER, kn=(AK, SOL, TAH), kan=1.9),
  karga=dict(L=108, H=56, by=10, bas=25, gaga=(30, 12, .3), ky=('duz', 54, 4), bc=24, sirt=LAC, karin=KOB, kn=(LAC, KOB, TAH), kan=1.6),
  guvercin=dict(L=98, H=56, by=14, bas=20, gaga=(14, 6, .1), ky=('duz', 48, 4), bc=18, sirt=SOL, karin=(206, 216, 230), bs=TUR, kn=(SOL, KOB, KOB), pul=True, kan=1.5),
  kirlangic=dict(L=82, H=40, by=2, bas=18, gaga=(10, 5, 0), ky=('catal', 84, 2), bc=10, sirt=LAC, karin=AK, bs=LAC, tasma=MER, kn=(LAC, KOB, LAC), kan=1.75),
  saksagan=dict(L=94, H=50, by=6, bas=21, gaga=(24, 9, .1), ky=('uzun', 112, 4), bc=26, sirt=TAH, karin=AK, kn=(AK, KOB, TAH), kan=1.35),
  serce=dict(L=72, H=48, by=2, bas=20, gaga=(12, 9, 0), ky=('duz', 38, 3), bc=16, sirt=(190, 120, 84), karin=AK, tac=(120, 60, 40), kn=((190, 120, 84), AK, TAH), kan=1.2),
  turac=dict(L=96, H=64, by=10, bas=20, gaga=(14, 8, .3), ky=('kisa', 30, 3), bc=20, sirt=LAC, karin=KOB, benek=AK, tasma=MER, kn=(ZUM, AK, LAC), kan=1.1))
def _don(P, a): ca, sa = math.cos(a), math.sin(a); return [(x*ca-y*sa, x*sa+y*ca) for x, y in P]
def _tel(L, w, sv=.0):                                                                # tek telek: kökü (0,0), ucu (0,L)
    return [(0, 0), (w*.32, L*.18), (w*.52, L*.62), (w*.34+sv, L*.93), (sv, L), (-w*.26+sv*.6, L*.92), (-w*.42, L*.60), (-w*.24, L*.16)]
def _ciz(c, P, col, tah, k=True):
    y = yol(P, True); c.drawPath(y, dolgu(col)); 
    if k: c.drawPath(y, kalem(TAH, tah))
    return y
def kanat(c, T, ox, oy, fi, elg, on, L, tah, ac=1., yaw=22., el=26., sol=1.):
    """fi: kol açısı, elg: el açısı farkı (derece); on: yakın kanat mı; ac: açıklık 0..1 (yukarı kalkarken el toplanır)."""
    k1, k2, k3 = T['kn']; yan = 1 if on else -1; e = D(el); w = D(yaw)
    def iz(f):                                                                         # (açıklık, arka) → ekran
        f = D(f); Y, Z = math.sin(f), math.cos(f)*yan; sx = Z*math.sin(w); sy = -Y*math.cos(e)+Z*math.sin(e); return lambda s, k: (s*sx-k*math.cos(w)*.98, s*sy+k*.10)
    A = iz(fi); B = iz(fi+elg); bil = (L*.40, -L*.10); bx, by = A(*bil); koy = .0 if on else .22; q = lambda col: kar(col, TAH, koy); O = lambda f, P, x0=0., y0=0.: [(ox+x0+f(*p)[0], oy+y0+f(*p)[1]) for p in P]; top = 1-ac
    n2 = 8
    for i in range(n2-1, -1, -1):                                                      # el telekleri: uçtan bileğe
        u = i/(n2-1); kk = (u*L*.20, u*L*.05); a = D(8+66*(1-u)+34*top); ln = L*(.40+.27*u**.8); 
        P = [(kk[0]+x*math.cos(a)*-.0+y*math.sin(math.pi/2-a)+x*math.cos(math.pi/2-a)*-1, kk[1]+y*math.cos(math.pi/2-a)+x*math.sin(math.pi/2-a)) for x, y in _tel(ln, L*.15, L*.02)]
        _ciz(c, O(B, P, bx, by), q(k3 if i % 2 else kar(k3, k2, .35)), tah); 
        if on and L > 60: a0, a1 = O(B, [kk, P[4]], bx, by); c.drawLine(a0[0], a0[1], a0[0]+(a1[0]-a0[0])*.86, a0[1]+(a1[1]-a0[1])*.86, kalem(AK, tah*.7, .55))
    n1 = 6
    for i in range(n1):                                                                # kol telekleri
        u = i/(n1-1); kk = (bil[0]*(1-u*.92), bil[1]*(1-u)+0); ln = L*(.40-.06*u); P = [(kk[0]+x-.05*y, kk[1]+y) for x, y in _tel(ln, L*.13)]; _ciz(c, O(A, P), q(k2 if i % 2 else kar(k2, k3, .30)), tah)
    U = O(A, [(0, L*.17), (0, -L*.03), (L*.20, -L*.10)]); V = O(B, [(0, 0), (L*.13, L*.0), (L*.24, L*.08), (L*.10, L*.17), (0, L*.20)], bx, by); W = O(A, [(L*.20, L*.20)])
    y = _ciz(c, U+V+W, q(k1), tah*1.1); c.save(); c.clipPath(y, True)                  # örtü tüyleri: pul sıraları
    if L > 40:
        for r in range(3):
            for j in range(9): s = L*(.02+.072*j+(.036 if r % 2 else 0)); k = L*(-.05+.075*r); f, dx, dy = (A, 0, 0) if s < bil[0] else (B, bx, by); s2 = s if s < bil[0] else s-bil[0]; k2_ = k if s < bil[0] else k+L*.06; Q = O(f, [(s2-L*.036, k2_), (s2-L*.02, k2_+L*.05), (s2, k2_+L*.066), (s2+L*.02, k2_+L*.05), (s2+L*.036, k2_)], dx, dy); c.drawPath(yol(Q), kalem(AK if sum(k1) < 480 else TAH, tah*.75, .8 if sum(k1) < 480 else .45))
    c.restore()
def _kapali(c, T, L, H, tah, ti=0.):                                                    # kapalı kanat gövdenin üstünde
    k1, k2, k3 = T['kn']; o = (L*.24, -H*.16); u = (-L*.66, H*.10)
    for i in range(4):
        d = i*H*.085; P = [(o[0]-L*.20, o[1]+H*.10+d), (-L*.20, -H*.18+d*1.3), (u[0]+i*L*.075, u[1]+d*.35), (-L*.12, H*.10+d*1.1)]; _ciz(c, P, k3 if i % 2 == 0 else kar(k3, k2, .45), tah)
    P = [(o[0]-L*.02, o[1]-H*.05), (L*.02, -H*.36), (-L*.30, -H*.18), (-L*.34, H*.02), (-L*.08, H*.26), (L*.18, H*.20)]; _ciz(c, P, k2, tah)
    if T.get('serit'): c.save(); c.clipPath(yol(P, True), True); [c.drawPath(yol([(L*(.10-.13*j), -H*.5), (L*(.02-.13*j), 0), (L*(.06-.13*j), H*.4)]), kalem(TAH, H*.09)) for j in range(4)]; c.restore()
    P = [(o[0]+L*.04, o[1]), (L*.10, -H*.38), (-L*.10, -H*.30), (-L*.14, -H*.02), (L*.04, H*.18), (L*.22, H*.12)]; y = _ciz(c, P, k1, tah); c.save(); c.clipPath(y, True)
    for r in range(4):
        for j in range(4): x = L*(.18-.095*r); z = -H*.34+H*.17*j+(H*.085 if r % 2 else 0); c.drawArc(skia.Rect.MakeXYWH(x-L*.05, z-H*.09, L*.10, H*.18), 90, 180, False, kalem(AK if sum(k1) < 480 else TAH, tah*.8, .85 if sum(k1) < 480 else .5))
    c.restore()
def _kuyruk(c, T, L, H, ka, tah, t, ac=1.):
    tp, KL, n = T['ky']; k1, k2, k3 = T['kn']; c.save(); c.translate(-L*.44, -H*.02); c.rotate(math.degrees(ka))
    if tp == 'tavus':
        for i in (0, 6, 1, 5, 2, 4, 3):
            u = (i-3)/3; Lk = KL*(1-.07*abs(u)-.05*(i % 2)); a = D(15*u*ac+4); P = np.array([(-Lk*v*math.cos(a), Lk*v*math.sin(a)+KL*.20*v**2.2*(1+.12*math.sin(t*1.3+i))) for v in np.linspace(0, 1, 16)])
            serit(c, P, np.linspace(17, 13, 16), TAH); serit(c, P, np.linspace(13, 9, 16), ZUM if i % 2 else kar(ZUM, TUR, .55))
            for v, r in ((15, 13), (9, 7.5)): x, y = P[v]; q = skia.Rect.MakeXYWH(x-r*1.35, y-r*.95, r*2.7, r*1.9); c.drawOval(q, dolgu(TUR)); c.drawOval(q, kalem(TAH, tah*.8)); c.drawCircle(x+r*.2, y, r*.58, dolgu(KOB)); c.drawCircle(x+r*.3, y, r*.26, dolgu(MER))
    elif tp == 'catal':
        for yan in (1, -1): _ciz(c, [(8, -4), (-KL*.5, yan*7-2), (-KL, yan*20*ac), (-KL*.45, yan*2+6), (6, 8)], k3 if yan < 0 else k2, tah)
    else:
        w = {'uzun': 15, 'duz': 17, 'band': 17, 'kisa': 15}[tp]
        for i in range(n):
            u = (i-(n-1)/2)/max(1, (n-1)/2); a = D((5 if tp == 'uzun' else 9)*u*ac); P = _don([(8, -w*.4), (-KL*.55, -w*.55), (-KL*.96, -w*.34), (-KL*(1-.04*abs(u)), w*.10), (-KL*.55, w*.50), (8, w*.4)], -a); cc = k3 if tp != 'band' else TAH; y = _ciz(c, P, cc if i % 2 == 0 else kar(cc, k2, .4), tah)
            if tp == 'band': c.save(); c.clipPath(y, True); c.drawRect(skia.Rect.MakeLTRB(-KL*.72, -40, -KL*.52, 40), dolgu(AK)); c.restore()
            if tp == 'uzun' and i in (0, n-1): c.drawPath(yol(_don([(-KL*.2, 0), (-KL*.92, 0)], -a)), kalem(AK, w*.28))
    c.restore()
def kus(c, tur, x, y, s=1., yon=1, egim=-.35, kanat_=None, elg=0., ac=1., bas=0., boyun=0., gaga=0., goz=1., bak=(.3, 0.), kuy=0., adim=None, bacak=True, t=0., tah=2.4, solgun=0., yaw=22., el=26., baslik=False, ibik=1., kac=1., kboy=1.):
    T = TUR_[tur]; L, H = T['L'], T['H']; c.save(); c.translate(x, y); c.scale(s*yon, s); tah = tah/max(s, .35)**.72; sk = T['sirt']; kk = T['karin']; bs = T.get('bs', sk)
    BL = T['bc']
    if bacak:
        fk = math.sin(adim)*.5 if adim is not None else 0; gc = T.get('gg', kar(MER, TAH, .25) if tur in ('ordek', 'keklik', 'turna', 'balikcil', 'guvercin') else TAH)
        for z, f in ((-6, -fk), (6, fk)):
            hx, hy = z+2, H*.34; dz = (hx-BL*.10+math.sin(f)*BL*.4, hy+BL*.45); ay = (hx+BL*.10+math.sin(f)*BL*.9, hy+BL-max(0, math.cos((adim or 0)+(0 if z < 0 else math.pi)))*(BL*.18 if adim is not None else 0)); w = max(3.2, L*.032); c.drawPath(yol([(hx, hy-6), dz, ay]), kalem(TAH, w+tah)); c.drawPath(yol([(hx, hy-6), dz, ay]), kalem(gc, w*.8))
            for a in (-.25, .15, .5, 2.9): c.drawLine(ay[0], ay[1], ay[0]+math.cos(a)*BL*.05+math.cos(a)*9, ay[1]+abs(math.sin(a))*3, kalem(gc if gc != TAH else TAH, w*.7))
    c.save(); c.rotate(math.degrees(egim)); omuz = (L*.12, -H*.18)
    if kanat_ is not None: kanat(c, T, omuz[0], omuz[1], kanat_, elg, False, L*T['kan']*kboy, tah, ac, yaw, el)
    _kuyruk(c, T, L, H, kuy, tah, t, kac)
    Bg = [(-L*.50, -H*.04), (-L*.26, -H*.40), (L*.10, -H*.50), (L*.40, -H*.30), (L*.47, H*.06), (L*.30, H*.40), (-L*.02, H*.50), (-L*.32, H*.26)]; yg = yol(Bg, True)
    BY = T['by']; ba = -egim*.92-D(62)+boyun; r = T['bas']; n0 = (L*.30, -H*.16); bx = n0[0]+math.cos(ba)*(BY+r*.8); by = n0[1]+math.sin(ba)*(BY+r*.8)
    if BY > 40: e_ = (n0[0]+math.cos(ba+.75)*BY*.45, n0[1]+math.sin(ba+.75)*BY*.45); g_ = (bx-math.cos(ba-.8)*BY*.32, by-math.sin(ba-.8)*BY*.32); from_ = np.array([(1-v)**3*np.array((L*.12, -H*.02))+3*(1-v)**2*v*np.array(e_)+3*(1-v)*v*v*np.array(g_)+v**3*np.array((bx, by)) for v in np.linspace(0, 1, 18)])
    else: s0 = (L*.17, -H*.03); from_ = np.array([(s0[0]+(bx-s0[0])*v, s0[1]+(by-s0[1])*v) for v in np.linspace(0, 1, 10)])
    m = len(from_); d = np.gradient(from_, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); v = np.linspace(0, 1, m); kn = (H*(.40 if BY < 40 else .36)*(1-v)**1.8+r*(.94 if BY < 40 else .56)*(1-(1-v)**2.2)+ (0 if BY < 40 else r*.10)); yb = skia.Path(); yb.addPoly([skia.Point(*p) for p in np.concatenate([from_+N*kn[:, None], (from_-N*kn[:, None])[::-1]])], True); kf = skia.Path(); kf.addCircle(bx, by, r)
    tam = skia.Op(skia.Op(yg, yb, skia.kUnion_PathOp), kf, skia.kUnion_PathOp); c.drawPath(tam, dolgu(sk)); c.save(); c.clipPath(tam, True)
    if bs != sk: kb = skia.Path(); kb.addCircle(bx, by, r*1.16); c.drawPath(kb, dolgu(bs)); (BY > 40) and c.drawPath(yol([tuple(p) for p in from_[m//3:]]), kalem(bs, r*2.2))
    kr = yol([(L*.62, -H*.30), (L*.30, -H*.02), (L*.02, H*.10), (-L*.30, H*.12), (-L*.52, H*.02), (-L*.4, H*.9), (L*.6, H*.9)], True); c.drawPath(kr, dolgu(kk))
    if T.get('tasma'): q0 = (n0[0]+(bx-n0[0])*.52, n0[1]+(by-n0[1])*.52); c.drawLine(q0[0]-math.sin(ba)*60, q0[1]+math.cos(ba)*60, q0[0]+math.sin(ba)*60, q0[1]-math.cos(ba)*60, kalem(T['tasma'], r*.42))
    if T.get('pul') or T.get('benek'):
        cc = T.get('benek') or KOB
        for i in range(5):
            for j in range(3):
                px, py = L*(.36-.15*i)+(j % 2)*L*.07, H*(.10+.14*j)
                if T.get('benek'): c.drawOval(skia.Rect.MakeXYWH(px-2.6, py-4.4, 5.2, 8.8), dolgu(cc, .85))
                else: c.drawArc(skia.Rect.MakeXYWH(px-8, py-6, 16, 13), 20, 140, False, kalem(cc, tah*.9, .8))
    if T.get('leke'): c.drawOval(skia.Rect.MakeXYWH(L*.29, -H*.16, H*.34, H*.36), dolgu(T['leke']))
    c.restore(); c.drawPath(tam, kalem(TAH, tah*1.15))
    c.save(); c.translate(bx, by); c.rotate(math.degrees(-egim+bas))                    # baş: ekrana göre
    if T.get('ibik') == 'yelpaze':
        for i in range(6): a = D(-172+(i*(10+14*ibik))+12*(1-ibik)); q = r*(1.9+.25*math.sin(i*.6)); P = _don([(r*.7, -4), (q*.9, -7), (q*1.15, 0), (q*.9, 7), (r*.7, 4)], a); ytel = _ciz(c, P, sk, tah*.9); c.save(); c.clipPath(ytel, True); c.drawCircle(math.cos(a)*q*1.15, math.sin(a)*q*1.15, r*.42, dolgu(TAH)); c.drawCircle(math.cos(a)*q*.92, math.sin(a)*q*.92, r*.10, dolgu(AK)); c.restore()
    elif T.get('ibik') == 'telli':
        for i in range(4): a = D(-128+i*18); q = r*2.1; c.drawLine(math.cos(a)*r*.8, math.sin(a)*r*.8, math.cos(a)*q, math.sin(a)*q, kalem(TAH, tah)); c.drawCircle(math.cos(a)*q, math.sin(a)*q, r*.24, dolgu(TUR)); c.drawCircle(math.cos(a)*q, math.sin(a)*q, r*.24, kalem(TAH, tah*.7))
    elif T.get('ibik') == 'sarkik':
        for i in range(2): P_ = np.array([((1-v)**3*-.2*r+3*(1-v)**2*v*-1.4*r+3*(1-v)*v*v*-2.6*r+v**3*-3.2*r, (1-v)**3*(-.7*r+i*4)+3*(1-v)**2*v*(-1.*r+i*6)+3*(1-v)*v*v*(.0*r+i*10)+v**3*(1.1*r+i*12)) for v in np.linspace(0, 1, 16)]); serit(c, P_, 8, TAH); serit(c, P_, 5, LAC)
    if T.get('tac'): kc = skia.Path(); kc.addCircle(0, 0, r*.97); c.save(); c.clipPath(kc, True); c.drawPath(yol([(r*1.1, -r*.25), (r*.1, -r*.30), (-r*.6, -r*.02), (-r*1.3, r*.3), (-r*1.3, -r*1.4), (r*1.2, -r*1.4)], True), dolgu(T['tac'])); c.restore()
    gl, gh, ge = T['gaga']; ga = gaga*.38; ys = T.get('yassi'); gr = T.get('gg', TAH if tur in ('karga', 'kuyruksallayan', 'huthut', 'kirlangic', 'saksagan', 'turac') else (222, 150, 70))
    if ys:                                                                               # ördek: yassı, ucu yuvarlak gaga
        _ciz(c, _don([(r*.70, gh*.10), (r*.9+gl*.5, gh*.42), (r*.9+gl*.92, gh*.40), (r*.9+gl*.96, gh*.62), (r*.9+gl*.4, gh*.74), (r*.72, gh*.56)], ga*1.2), kar(gr, TAH, .2), tah*.9)
        _ciz(c, _don([(r*.66, -gh*.66), (r*.9+gl*.28, -gh*.30), (r*.9+gl*.70, -gh*.02), (r*.9+gl*1.04, gh*.02), (r*.9+gl*1.08, gh*.34), (r*.9+gl*.75, gh*.46), (r*.9+gl*.3, gh*.40), (r*.70, gh*.42)], -ga*.5), gr, tah*.9); c.drawCircle(r*.9+gl*.26, -gh*.06, 1.9, dolgu(TAH))
    else:
        alt = [(r*.72, gh*.12), (r*.9+gl*.6, gh*.25+ge*gh*.45), (r*.9+gl*.90, gh*.10+ge*gl*.30), (r*.75, gh*.62)]; _ciz(c, _don(alt, ga*1.2), kar(gr, TAH, .2), tah*.9)
        ust = [(r*.70, -gh*.62), (r*.9+gl*.5, -gh*.40+ge*gh*.08), (r*.9+gl, gh*.05+ge*gl*.42), (r*.9+gl*.55, gh*.22+ge*gl*.12), (r*.72, gh*.20)]; _ciz(c, _don(ust, -ga*.5), gr, tah*.9)
    if baslik: _ciz(c, [(r*.62, -r*.62), (0, -r*1.12), (-r*.98, -r*.5), (-r*1.0, r*.35), (-r*.2, r*.66), (r*.62, r*.42)], MER, tah); c.drawLine(0, -r*1.1, -r*.1, -r*1.6, kalem(TAH, tah*1.4)); c.drawCircle(-r*.12, -r*1.7, r*.2, dolgu(KUM)); c.drawPath(yol([(-r*.9, -r*.05), (-r*.1, r*.12), (r*.6, -r*.1)]), kalem(KUM, r*.13))
    else:
        er = r*.40*(1.12 if tur in ('kuyruksallayan', 'serce', 'bulbul') else 1.); ex, ey = r*.26, -r*.16; c.drawCircle(ex, ey, er, dolgu(AK)); c.save(); kg = skia.Path(); kg.addCircle(ex, ey, er); c.clipPath(kg, True); c.drawCircle(ex+bak[0]*er*.55, ey+bak[1]*er*.55, er*.58, dolgu(TAH)); c.drawCircle(ex+bak[0]*er*.55+er*.18, ey+bak[1]*er*.55-er*.2, er*.17, dolgu(AK))
        if goz < 1: c.drawRect(skia.Rect.MakeLTRB(ex-er*1.2, ey-er*1.2, ex+er*1.2, ey-er*1.1+er*2.3*(1-goz)), dolgu(kar(bs if not T.get('tac') else T['tac'], AK, .15))); c.drawLine(ex-er, ey-er*1.1+er*2.3*(1-goz), ex+er, ey-er*1.1+er*2.3*(1-goz), kalem(TAH, tah*.8))
        if goz < .12: c.drawCircle(ex, ey, er*1.2, dolgu(kar(bs if not T.get('tac') else T['tac'], AK, .15 if not T.get('tac') else 0.))); c.restore(); c.drawPath(yol([(ex-er*.95, ey-er*.05), (ex-er*.45, ey+er*.42), (ex+er*.3, ey+er*.46), (ex+er*.95, ey+er*.02)]), kalem(TAH, tah*1.15))      # uyuyan göz: halka değil kirpik çizgisi
        else: c.restore(); c.drawCircle(ex, ey, er, kalem(TAH, tah*.95))
    c.restore()
    if kanat_ is None: _kapali(c, T, L, H, tah)
    else: kanat(c, T, omuz[0], omuz[1], kanat_, elg, True, L*T['kan']*kboy, tah, ac, yaw, el)
    c.restore(); c.restore()
def baykus(c, x, y, s=1., goz=1., bak=(0, 0), bas=0., t=0., tah=2.4):                   # önden baykuş
    c.save(); c.translate(x, y); c.scale(s, s); tah /= max(s, .35)**.72; P = [(0, -58), (-40, -44), (-52, 0), (-40, 52), (0, 66), (40, 52), (52, 0), (40, -44)]; y_ = _ciz(c, P, KOB, tah); c.save(); c.clipPath(y_, True); c.drawPath(yol([(0, -22), (-30, 6), (-26, 58), (0, 74), (26, 58), (30, 6)], True), dolgu(AK))
    for r in range(4):
        for j in range(-2, 3): c.drawArc(skia.Rect.MakeXYWH(j*13+(6.5 if r % 2 else 0)-7, 4+r*14, 14, 14), 0, 180, False, kalem(KOB, tah*.9))
    c.restore(); [_ciz(c, [(z*46, -18), (z*60, 16), (z*46, 56), (z*34, 30), (z*36, -6)], LAC, tah) for z in (-1, 1)]; [c.drawLine(z*12+k, 64, z*12+k*1.5, 74, kalem((222, 150, 70), 4)) for z in (-1, 1) for k in (-5, 0, 5)]
    c.save(); c.translate(0, -44); c.rotate(math.degrees(bas)); Q = [(0, -30), (-26, -36), (-44, -50), (-44, -10), (-30, 20), (0, 30), (30, 20), (44, -10), (44, -50), (26, -36)]; _ciz(c, Q, KOB, tah)
    for z in (-1, 1):
        c.drawCircle(z*19, -4, 19, dolgu(AK)); c.drawCircle(z*19, -4, 19, kalem(TAH, tah)); c.drawCircle(z*19, -4, 12.5, dolgu((232, 170, 76))); c.drawCircle(z*19+bak[0]*5, -4+bak[1]*5, 7.5, dolgu(TAH)); c.drawCircle(z*19+bak[0]*5+2.4, -7+bak[1]*5, 2.4, dolgu(AK))
        if goz < 1: c.save(); k = skia.Path(); k.addCircle(z*19, -4, 18.5); c.clipPath(k, True); c.drawRect(skia.Rect.MakeLTRB(z*19-20, -24, z*19+20, -24+40*(1-goz)), dolgu(SOL)); c.drawLine(z*19-20, -24+40*(1-goz), z*19+20, -24+40*(1-goz), kalem(TAH, tah)); c.restore()
    _ciz(c, [(0, 2), (-6, 8), (0, 24), (6, 8)], (222, 150, 70), tah*.9); c.restore(); c.restore()
def ucus(faz):                                                                          # faz 0..1 → çırpış açısı, el farkı, açıklık, gövde yükselişi
    a = 2*math.pi*faz; return dict(kanat_=14+44*math.cos(a), elg=-30*math.sin(a)-6, ac=1-.45*max(0, -math.sin(a))), -7*math.cos(a-.5)

def bas_yeri(tur, x, y, s=1., yon=1, egim=-.35, boyun=0., dx=0., dy=-1.):                # başın (dx,dy yarıçap kadar ötesinin) duvardaki yeri
    T = TUR_[tur]; L, H, r = T['L'], T['H'], T['bas']; ba = -egim*.92-D(62)+boyun; bx = L*.30+math.cos(ba)*(T['by']+r*.8); by = -H*.16+math.sin(ba)*(T['by']+r*.8); X = bx*math.cos(egim)-by*math.sin(egim)+dx*r; Y = bx*math.sin(egim)+by*math.cos(egim)+dy*r; return x+X*s*yon, y+Y*s
def donus(u): f = math.cos(math.pi*max(0., min(1., u))); return f if abs(f) > .12 else math.copysign(.12, f)   # olduğu yerde dönüş: yon çarpanı
def kapan(u, pz):                                                                       # u 0..1: açık kanat gövdeye toplanır (sonra kapalı çizilir)
    u = max(0., min(1., u)); u = u*u*(3-2*u); return dict(kanat_=pz['kanat_']*(1-u)-46*u, elg=pz['elg']*(1-u)-34*u, ac=pz['ac']*(1-u)+.05*u, kboy=1-.42*u)

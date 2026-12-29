"""I02: Mehmed'in sinisi, tepeden. Kâseler döner. Ekmek kabuğu kayık olur, denizi geçip taçlı nara dayanır. Eller kavuşur; sini, üstünde Mehmed yazan gümüş bir akçeye döner."""
from ortak import *
from s_h import kf
from s_i import tabak, nar
K2 = lambda s, son=False: ykel('I02', s, son)
CX, CY, R = 960, 540, 452
GUM_ = rgb('ced3da')
def T0(): return y0('I02')-1.1
def T_ak(): return K2('Söz')+.10                                                       # bakır gümüşe döner
def _zem(b):
    b.parca(tum(), rgb('1f5a3c'), 'kece', 0, 1, 0); r = _r(761)
    for i in range(-1, 9):
        for j in range(-1, 6): x, y = 120+245*i+(122 if j % 2 else 0), 90+225*j; b.parca(egri([(x, y-96, 's'), (x+104, y, 's'), (x, y+96, 's'), (x-104, y, 's')]), rgb('2a6b49') if (i+j) % 2 else rgb('184a31'), 'kece', 6, 16, 8); gunes_(b, x, y, 26, rgb('c9a24e'), KIZIL, 10, 12)
def disk_(b, metal, zem, ip_):
    """Dövme sini: halkalar, kenarda lale dizisi, ortada boş göbek."""
    b.parca(daire(CX, CY, R), metal, 'atlas', 60, 26, 20, ton=('r', CX-160, CY-200, R*1.5, zem), dokuH=.25); b.parca(daire(CX, CY, R-30), kar(metal, zem, .30), 'atlas', 48, 14, -8, ton=('r', CX-120, CY-160, R*1.3, zem), dokuH=.2)
    for q, w in ((.905, 6), (.66, 8), (.625, 3)): b.ip(daire(CX, CY, R*q), ip_, w, .9, 3, .5)
def _sini(b):
    disk_(b, rgb('c98a4e'), rgb('8a4f28'), rgb('6e3a1c'))
    for i in range(24): a = i*math.pi/12; x, y = CX+R*.785*math.cos(a), CY+R*.785*math.sin(a); b.save(); b.tasi(x, y); b.don(a+math.pi/2); b.ip(egri([(0, 34), (-20, 6), (-15, -26), (-6, -10), (0, -36), (6, -10), (15, -26), (20, 6), (0, 34)]), rgb('6e3a1c'), 4, .9, 3, .5); b.restore()
def _gumus(b):
    disk_(b, GUM_, rgb('8f97a2'), rgb('666e79')); r = _r(762)
    for i in range(60): a = i*math.pi/30; b.parca(daire(CX+R*.945*math.cos(a), CY+R*.945*math.sin(a), 7), kar(GUM_, FIL, .3), 'atlas', 72, 6, 6)
    for i in range(26):                                                                   # kenar yazısı: okunmayan nakış, kabartma çizgi
        a = i*2*math.pi/26; b.save(); b.tasi(CX+R*.785*math.cos(a), CY+R*.785*math.sin(a)); b.don(a+math.pi/2); w = r.uniform(24, 40); b.ip(egri([(-w, r.uniform(-4, 14)), (-w*.4, r.uniform(-26, 0)), (w*.2, r.uniform(4, 18)), (w, r.uniform(-18, 6))], False), rgb('565e69'), 7, .95, 5, .5); (b.ip(daire(r.uniform(-14, 14), -34, 3), rgb('565e69'), 6, .95, 4, .5) if i % 2 else None); b.restore()
def kam(t):
    T = T0(); return kf(t, (T, (1230, 640, 1.62)), (T+.75, (1200, 630, 1.52)), (K2('gün')+.1, (960, 560, 1.10)), (K2('istedi')-.2, (1000, 560, 1.16)), (K2('geçecek'), (990, 500, 1.30)), (K2('alacaktı'), (968, 420, 1.46)), (T_vr()-.55, (962, 480, 1.38)), (T_vr(), (960, 552, 1.56)), (T_vr()+.25, (960, 550, 1.52)), (T_ak()+1.2, (960, 540, 1.06)), (y1('I02')+.1, (960, 540, 1.10)), (y1('I02')+2., (960, 540, 1.12)))
def T_vr(): return K2('Söz')-.10                                                            # eller kavuşur
def deniz(b, t, r):
    if r < 6: return
    p = daire(CX, CY, r); b.save(); b.kirp(p); b.parca(daire(CX, CY, R*.60), rgb('2f66a8'), 'atlas', 54, 26, -10, ton=('r', CX-60, CY-90, R*.8, rgb('1c4378')), dokuH=.3)
    for i in range(15): y = CY-290+42*i+4*math.sin(t*1.1+i); x = np.linspace(CX-310, CX+310, 26); b.ip(yol(np.stack([x, y+9*np.sin(x*.030+t*1.7+i*1.7)+4*np.sin(x*.071-t*1.3+i)], 1)), rgb('6fa5dd') if i % 3 else rgb('d9ecf6'), 5 if i % 3 else 3.4, .8, 4, .5)
    b.restore(); b.kordon(p, rgb('6e3a1c'), 7, h=4, met=0)
def kabuk(b, x, y, a, s, bez=1.):
    """Ekmek kabuğundan kayık; yelkeni Musa'nın sarısı."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = _p(Color=renk((0, 0, 20), .35), MaskFilter=bul(9)); b.C.drawPath(egri([(-40, -58), (4, -96, 's'), (48, -58), (54, 40), (34, 84), (-26, 84), (-46, 40)]), q); b.parca(egri([(-46, -50), (0, -96, 's'), (46, -50), (50, 36), (30, 78), (-30, 78), (-50, 36)]), rgb('b8712f'), 'kece', 74, 26, 22, ton=('r', -14, -20, 90, rgb('7a431a'))); b.parca(egri([(-28, -40), (0, -70, 's'), (28, -40), (31, 34), (18, 58), (-18, 58), (-31, 34)]), rgb('f0d49a'), 'kece', 66, 14, -8)
    b.parca(serit(np.linspace([0, 34], [0, -50], 6), 8), rgb('6a3d20'), 'iplik', 96, 4, 4); b.parca(egri([(-44*bez, -30, 's'), (0, -44), (44*bez, -30, 's'), (38*bez, 14, 's'), (0, 2), (-38*bez, 14, 's')]), MUS, 'atlas', 120, 16, 16); b.restore()
def tac_nar(b, x, y, s, t, u):
    """Taçlı nar: karşı yakanın sultanı."""
    b.save(); b.tasi(x, y); b.olc(s); b.don(.05*math.sin(t*1.7)); b.C.drawPath(daire(8, 12, 72), _p(Color=renk((30, 10, 10), .35), MaskFilter=bul(12))); nar(b, 0, 0, 68); b.parca(egri([(-26, -56, 's'), (-36, -104, 's'), (-14, -84), (0, -116, 's'), (14, -84), (36, -104, 's'), (26, -56, 's')]), ALTIN, 'sirma', 110, 9, 9); [b.parca(daire(q, -104-10*(q == 0), 6), KIZIL, 'atlas', 122, 5, 5) for q in (-34, 0, 34)]; b.restore()
def sini(b, t):
    T = T0(); an, iz, dz, gc, sl, ka, sz, vr, ak = K2('Sonra')+.45, K2('izin'), K2('denizi'), K2('geçecek'), K2("Süleyman'ın"), K2('alacaktı'), K2('alacaktı', True)+.02, T_vr(), T_ak(); b.save(); kamera(b, *kam(t)); bas(b, 'szem', _zem, 1.2, pay=170); q = _p(Color=renk((0, 10, 0), .45), MaskFilter=bul(26)); b.C.drawPath(daire(CX+14, CY+24, R+6), q); bas(b, 'ssini', _sini, 1.4)
    u = sm(t, ak, ak+1.1)
    if u > 0: b.save(); b.kirp(daire(CX, CY, (R+30)*u)); bas(b, 'sgum', _gumus, 1.4); b.restore()
    deniz(b, t, R*.60*(sm(t, dz-.55, dz+.35)-sm(t, sz-.45, sz+.25)))
    # altı yıl: altı kâse, her yıl bir adım döner; sonra çekilirler
    a0 = T-.4; a1 = an+.9; y_ = ln(t, a0, a1)*3+3; ad = math.floor(y_)+sm(y_-math.floor(y_), .1, .7) if y_ < 6 else 6.
    for i in range(6):
        a = (i+ad)*math.pi/3+.52; c = sm(t, an+.25+.05*i, an+1.05+.05*i); r = 306+1250*c*c
        if c < 1: tabak(b, CX+r*math.cos(a), CY+r*math.sin(a), 92, (1, 2, 0, 3, 5, 4)[i], 74)
    np_ = yay(t, iz-.1, iz+.5, .8)*(1-sm(t, sz-.4, sz+.2)); (tac_nar(b, CX, 236, .98*np_, t, 0) if np_ > .02 else None)
    k0 = sm(t, iz-.5, iz+.1); v = sm(t, dz+.1, ka+.15); B = egri_nokta(v); g = sm(t, sz-.5, sz+.1); bx, by = lerp(1640, B[0], k0), lerp(800, B[1], k0); by += 6*math.sin(t*2.); bx += 1300*g*g; by += 300*g*g
    if k0 > 0 and g < 1: kabuk(b, bx, by, B[2]*k0+.05*math.sin(t*1.9), .92, 1.)
    # eller
    M, Y = KIM['mehmed'], KIM['musa']; so = 4*math.sin(t*1.4); cek = sm(t, vr+.32, vr+1.05); kv = sm(t, sz-.1, vr+.02)*(1-cek); sal = 9*math.sin((t-vr)*7)*math.exp(-(t-vr)*1.6) if t > vr else 0
    ye = kd2(t, a0, an); gx, gy = lerp(lerp(560, 470, sm(t, an, an+.6)), 900, kv), lerp(lerp(748, 800, sm(t, an, an+.6))-60*ye, 584+sal, kv); gx -= 620*cek; gy += 260*cek
    kol(b, [(gx-760, gy+470), (gx-400, gy+225), (gx-70, gy+30+so*.5)], 170, 104, M['kaf'], h=120, ten=M['y']['ten'], els=3.2, tut=False, a=-.42+.30*kv)
    mx, my = (lerp(1395, bx+96, k0), lerp(742, by+76, k0)); mx, my = lerp(mx if g <= 0 else lerp(EL_SON[0], 1395, g), 1010, kv), lerp(my if g <= 0 else lerp(EL_SON[1], 742, g), 566+sal, kv); mx += 700*cek; my += 260*cek
    kol(b, [(mx+760, my+470), (mx+400, my+225), (mx+70, my+30-so*.5)], 170, 104, Y['kaf'], h=150, ten=Y['y']['ten'], els=3.2, tut=False, a=math.pi+.42-.30*kv)
    if t < vr+.40 and kv > .85: pa = -620*cek, 260*cek; b.save(); b.tasi(*pa); b.kat(1-sm(t, vr+.32, vr+.40)); [b.parca(egri([(988+3*i, 530+19*i+sal), (952+3*i, 522+19*i+sal), (922+4*i, 531+19*i+sal), (921+4*i, 543+19*i+sal), (952+3*i, 541+19*i+sal), (988+3*i, 547+19*i+sal)]), M['y']['ten'], 'ten', 190+i, 9, 7) for i in range(4)]; b.restore(); b.restore()          # parmaklar elin üstünde, el çekilirken onunla gider
    w = ykel('I02', "Mehmed'in", False)
    ke, dg = K2('kendi')-.10, K2('değil')
    if ke < t < dg+.75:                                                                   # "kendi adına değil": sarı ad teyelle belirir, tutunamaz, düşer
        q_ = ln(t, dg+.02, dg+.62); b.save(); b.tasi(CX, CY+44); b.don(.30*q_*q_); b.tasi(-CX, -CY-44+760*q_**2.2); b.kat(1-sm(q_, .55, 1.)); yazi(b, 'Musa', CX, CY+44, 150, MUS, sm(t, ke, ke+.60), 'atlas', 104, kont=rgb('7a5a1c')); b.restore(); b.restore()
    if t > ak+.2: yazi(b, 'Mehmed', CX, CY+44, 150, rgb('1f6b43'), sm(t, son_mehmed()-.25, son_mehmed()+.65), 'atlas', 104, kont=rgb('565e69')); 
    b.restore()
def son_mehmed():
    from saat import YSOZ
    return [q for q in YSOZ['I02'] if 'Mehmed' in str(q)][-1][1] if False else K2("Mehmed'in")+.10
def kd2(t, a, b_): return sum(max(0, math.sin((t-a)*math.pi/((b_-a)/3)-i*0))**2 for i in range(1)) if a < t < b_ else 0.
def egri_nokta(v):
    P = np.array([(1130, 690), (1120, 590), (1030, 520), (962, 440), (960, 372)], float); Q = ornek([tuple(p) for p in P], 60); i = min(58, int(v*58)); f = v*58-i; p = Q[i]*(1-f)+Q[i+1]*f; d = Q[min(59, i+3)]-Q[max(0, i-3)]; return p[0], p[1], math.atan2(d[1], d[0])+math.pi/2
EL_SON = (egri_nokta(1.)[0]+96, egri_nokta(1.)[1]+76)
L_ = isik_((-.46, -.64, .60), (1.24, 1.06, .82), (.34, .33, .36), (.12, .09, .06), [(960, 460, 520, 700, (.22, .15, .07))], (760, 200, 1700, ((255, 236, 190), (236, 196, 140), (120, 96, 80)), (0, .5, 1), .30), 1.0, ruz=.16, parla=.75)
def sahne(t, S): b = Bez(S); sini(b, t); return b, L_, None
kare = kareci(sahne)

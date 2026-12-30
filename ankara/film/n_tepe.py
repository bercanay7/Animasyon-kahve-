"""E07-E08: tepe. Baba oğul sırt sırta; halka kapanır. Sonra Musa'nın omzundan üç sancak küçülür, bütün manzara Musa'nın gözüne sığar."""
from ortak import *
import s_a, s_e
from s_h import kf
from s_e1 import gen
AKS = s_e.AKS; Y7 = lambda s, son=False: ykel('E07', s, son)
def T0(): return y0('E07')-1.6
def T_om(): return y1('E07')+.9                                                          # omuz planına kesme
def T_goz(): return ykel('E08', 'Kimlerin')-1.0                                         # manzara göze çekilir
# ---- 1. tepe
def tepe1(b, t):
    a, c = Y7('etrafını')-.2, Y7('esir')-.35; T = T0(); m = Y7('Musa')
    cx, cy, z = kf(t, (T, (940, 506, 1.08)), (Y7('etrafını')+.6, (935, 520, 1.14)), (m-.3, (930, 520, 1.16)), (m+.9, (1010, 430, 1.92)), (Y7('Kronikte')-.4, (1022, 428, 2.02)), (Y7('esir')+.3, (930, 480, 1.36)), (T_om()+.3, (930, 484, 1.42)))
    b.save(); kamera(b, cx, cy, z); bas(b, 'a1arka', s_a._a1_arka, 1.4); s_a._mizraklar(b, t, 0, a-.3, a+2.0); bas(b, 'a1tepe', s_a._a1_tepe); hu = math.sin(t*1.7)
    # boş at: gidebilirdi. Dizgini Musa'nın elinden sarkar, at başını çeker, sonra bırakılır
    ka, kb = Y7('Kaldı'), Y7('kimse'); ce = sm(t, ka-.1, ka+.4)*(1-sm(t, kb+.1, kb+.6)); br = sm(t, kb+.2, kb+.9); X = 1290+16*ce+640*br*br; f = t*7*(br > 0)
    at(b, X, 800, .80, 1, f, col=AL, yele=SIYAH, ortu=rgb('8a6a1c'), dizgin=KIREM, boyun=.02+.18*ce, bas=.02-.10*ce, kulak=.5*ce+.3*max(0, math.sin(t*2.2)), kuyruk=.4*hu, yur=min(1, br*3), kos=.5*br, t=t) if X < 1920 else None
    # baba: elinde gürz yok, eli kılıcında; oğul sırtı ona dönük
    gb = lerp(-.75, .55, sm(t, a+.4, a+.7)); gb = lerp(gb, -.8, sm(t, a+1.6, a+1.9)); gb = lerp(gb, -.2, sm(t, c+.4, c+.8))
    boydan(b, 'bayezid', 832, 792, 1.02, -1, ifade=dict(bak=(gb, .1), cat=.7, kas=.35, goz=1.05*kirp_goz(t, a+1.1, m+1.8, c-.5)), kol1=((-54, 66), (30, 118)), kol2=((36, 78), (18, 128)), t=t, bas=.03*hu, egil=.012*hu)
    gm = lerp(.8, -.7, sm(t, a+.9, a+1.2)); gm = lerp(gm, .55, sm(t, m-.2, m+.1)); gm = lerp(gm, .95, sm(t, ka+.1, ka+.35)); gm = lerp(gm, -.55, sm(t, Y7('kaçamadı')+.1, Y7('kaçamadı')+.4)); gm = lerp(gm, .1, sm(t, kb-.1, kb+.25)); gm = lerp(gm, -.8, sm(t, Y7('babasıyla')-.2, Y7('babasıyla')+.15)); gm = lerp(gm, .5, sm(t, Y7('esir')+.1, Y7('esir')+.5))
    e = lerp(196, 60, sm(t, kb+.15, kb+.6)); boydan(b, 'musa', 1010, 796, 1.0, 1, ifade=dict(bak=(gm, .05), cat=.45, kas=.25+.2*ce, goz=1.08*kirp_goz(t, a+1.5, m+1.2, ka+.9, kb+.7, c)), kol1=((-34, 74), (18, 130)), kol2=((62, 60), (e, lerp(92, 118, br))), t=t+1, bas=-.03*hu)
    if br < .35: D = egri([(1010+e+66-10, 796-400+92+6), ((1010+e+66+X+175)/2, 548+36*(1-ce)), (X+176, 800-330)], False); b.kordon(D, KIREM, 7, h=6, met=0)
    # halka kapanır: önce arkadakiler, "esir"de öndekiler parmaklık gibi
    s_a._mizraklar(b, t, 1, c-.6, c+.6)
    for i, (x, y) in enumerate(((560, 300), (700, 250), (1130, 262), (1270, 300), (936, 330))):
        u = yay(t, c+.10*i, c+.10*i+.36, 1.2); (igne(b, x, y+(1-u)*700, 900, .05*math.sin(i*2.)+.006*math.sin(t*2.6+i), 13, flama=(rgb('5a2238'), rgb('23424e'))[i % 2] if i < 4 else None, t=t+i, h=28, ip_=None) if u > 0 else None)
    b.restore()
# ---- 2. omuz: aşağıda ova, üç sancak uzaklaşır
def _om_yer(b):
    for P, c1, c2, s, n in (([(-60, 430), (420, 400), (1000, 440), (1500, 396), (1980, 430)], 'b9602f', '93492f', 91, 12), ([(-60, 600), (500, 566), (1060, 610), (1560, 570), (1980, 604)], 'ae5c30', '84432c', 92, 11), ([(-60, 860), (400, 820), (980, 870), (1500, 816), (1980, 850)], '9a4c2a', '743824', 93, 9)): q = tepe(b, P, rgb(c1), h=5+3*(s-90), kabH=18); tarla(b, q, P, s, rgb(c1), rgb(c2), n, 170, .85, .25)
    for P, w in (([(790, 1010), (800, 800), (740, 600), (700, 470), (690, 424)], (90, 60, 34, 16, 7)), ([(1180, 1010), (1200, 780), (1140, 600), (1130, 480), (1120, 432)], (80, 54, 30, 14, 7)), ([(1560, 1010), (1530, 800), (1640, 610), (1660, 480), (1690, 422)], (90, 60, 34, 16, 7))): b.parca(serit(ornek(P, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, 5), w)), rgb('d89a5a'), 'keten', 34, 12, 7)
def _om_gok(b): gok(b, 1330, -300, rgb('c9542a'), rgb('f2a444'), 34, None, 17, tohum=2, ton=.07); b.parca(daire(1010, 356, 104), rgb('f7cf6c'), 'bez', 3, 60, 8, kal=.6); b.dikis(daire(1010, 356, 90), rgb('fff0c0'), 14, 12, 4)
GID = (('suleyman', SUL, 'sancakların', (790, 930), (690, 420), .74, -1, 3), ('isa', ISA, 'birer', (1180, 890), (1120, 428), .66, -1, 1), ('mehmed', MEH, 'küçüldüğünü', (1560, 930), (1690, 418), .72, 1, 2))
def yolcu3(b, t, S_=1.):
    """Üç küme: her biri kendi yoluna, küçülerek."""
    T = T_om()
    for i, (k, col, w, A, B, s0, yo, n) in enumerate(GID):
        u = ln(t, T-.9+.95*i, ykel('E08', 'birer')+.5+1.05*i); q = u; s = math.exp(lerp(math.log(s0), math.log(.075), q)); g_ = (s0-s)/(s0-.075); x, y = lerp(A[0], B[0], g_), lerp(A[1], B[1], g_); a = 1.
        if a <= 0: continue
        b.save(); (b.kat(a) if a < 1 else None)
        ge = 1-sm(s, .125, .175)
        if ge < 1: b.kat(1-ge) if ge > 0 else b.save(); s_e.takim(b, x+yo*30*s, y-4*s, s*.8, yo, t, 7, n, tohum=i+1, kon=1); s_e.sancak(b, x-yo*84*s, y-6*s, s, col, t, yo, ruz=1.6); atli(b, k, x, y, s, yo, t*7.5+i, 1, .5, bin=dict(pelerin=kar(col, SIYAH, .25), ruz=1.), at_=dict(col=(YAGIZ, KIR, AL)[i], boyun=.08), t=t); b.restore()
        if ge > 0: b.kat(ge) if ge < 1 else b.save(); b.parca(serit(np.linspace([x, y], [x, y-560*s], 4), max(2., 14*s)), rgb('7a4a26'), 'iplik', 30, 3, 3); w_ = 10*s*math.sin(t*4+i); b.parca(egri([(x, y-540*s, 's'), (x+yo*170*s, y-520*s+w_), (x+yo*320*s, y-500*s-w_, 's'), (x+yo*190*s, y-440*s), (x+yo*300*s, y-380*s+w_, 's'), (x, y-370*s, 's')]), col, 'atlas', 34, 6, 5); b.parca(egri([(x-60*s, y+6*s), (x, y-190*s), (x+90*s, y+6*s)]), kar(col, SIYAH, .5), 'kece', 28, 5, 4); b.restore()
        b.restore(); (b.restore() if a < 1 else None)
        for j in range(3):                                                               # toz izi
            v = ((t*.7+j/3.) % 1); (bulut(b, x-yo*(150+140*v)*s*1.6, y-8*s, s*(.5+.5*v), rgb('e0a05a'), .7*(1-v)*sm(v, 0, .2)*a, tohum=j+950, ic=rgb('f4cf90'), h=20) if s > .09 else None)
def sirt(b, x, y, s, t, a=0.):
    """Musa arkadan: kaftanın sırtı, ense, sarık."""
    K = KIM['musa']; b.save(); b.tasi(x, y+3*math.sin(t*1.6)); b.olc(s); b.don(a); p = egri([(-70, 60), (-190, 112), (-286, 210), (-330, 420), (-344, 700, 's'), (344, 700, 's'), (330, 420), (286, 210), (190, 112), (70, 60)]); b.parca(p, MUS, 'kadife', 90, 110, 52, pay=6)
    b.parca(serit(ornek([(0, 92), (4, 330), (0, 700)], 10), 15), kar(MUS, SIYAH, .22), 'kadife', 96, 8, 6); b.kordon(egri([(-150, 128), (-60, 158), (60, 158), (150, 128)], False), ALTIN, 9, h=5); [b.kivrim(q, 40, 14, p) for q in ([(-210, 160), (-196, 400), (-230, 690)], [(-100, 200), (-90, 420), (-120, 690)], [(210, 160), (196, 400), (230, 690)], [(100, 200), (90, 420), (120, 690)])]
    b.parca(egri([(-62, 20), (-58, 96), (0, 122), (58, 96), (62, 20), (0, -10)]), K['y']['ten'], 'ten', 94, 40, 22); [b.parca(egri([(z*92, -36), (z*112, -20), (z*106, 16), (z*88, 26)]), kar(K['y']['ten'], (150, 60, 40), .2), 'ten', 94, 12, 8) for z in (-1, 1)]; H_ = egri([(-92, -60), (-92, -8), (-60, 22), (0, 30), (60, 22), (92, -8), (92, -60)]); b.parca(H_, rgb('3a2218'), 'iplik', 98, 40, 22, aci=1.57); killar(b, ornek([(-88, -50), (0, -46), (88, -50)], 14), ornek([(-80, 10), (-40, 34), (0, 40), (40, 34), (80, 10)], 14), ton4(rgb('3a2218')), 150, 77, 3., .04, (.8, 1.08), 3); q = dict(K['sar']); sarik(b, 0, -86, q.pop('en')*1.0, q.pop('boy')*.95, tohum=4, **q); b.restore()
def omuz(b, t):
    T = T_om(); v = sm(t, T-.2, T_goz()+1.); b.save(); kamera(b, lerp(930, 985, v), lerp(560, 500, v), lerp(1.04, 1.20, v)); bas(b, 'omgok', _om_gok, 1.3, pay=170); bas(b, 'omyer', _om_yer, 1.3, pay=170); yolcu3(b, t); b.restore()
    sirt(b, 372-50*v, 640+26*v, 1.06+.10*v, t, .012*math.sin(t*.9))
OM_L = dict(AKS, arka=(1010, 356, 1500, ((255, 215, 120), (250, 120, 46), (120, 28, 26)), (0, .42, 1), 1.15))
# ---- 3. göz
GX, GY, GK = 900., 590., 4.3                                                             # yüzün büyük göz: başın ortası nerede, ölçek
def yuz_(b, t):
    T = T_goz(); bas(b, 'omgok', _om_gok, 1.3, pay=170); u = sm(t, T, T+3.4); b.save(); kamera(b, 960, 540, 1+.06*u); w = ykel('E08', 'gördü')
    kir = 1-sm(t, w+.55, w+.72)*(1-sm(t, w+.80, w+1.05)); g = dict(ifade_()); g['goz'] = 1.16*max(.05, kir); g['cat'] = .55-.25*u; yarim(b, 'musa', GX, GY, GK, 1, 0., uz=900, **g); b.restore()
def ifade_(): return dict(bak=(.0, .0), kas=.25, cat=.55, goz=1.16, agiz=0., gul=-.1)
def goz_yeri(t):
    u = sm(t, T_goz(), T_goz()+3.4); z = 1+.06*u; f = lambda x, y: ((x-960)*z+960, (y-540)*z+540); return [(*f(GX+(gx+1)*GK, GY+(gy-1.5)*GK), 9.2*GK*z*k) for gx, gy, k in ((-10, -13, 1.), (60, -14, .86))]
YUZ_L = isik_((.40, -.52, .62), (1.18, .80, .50), (.30, .22, .28), (.14, .07, .05), [], (1010, 356, 1500, ((255, 215, 120), (250, 120, 46), (120, 28, 26)), (0, .42, 1), 1.1), 1.05, ruz=.4, parla=.7)
def _ciz(f, L, t, S): b = Bez(S); f(b, t); return np.asarray(isikla(b, L, t, S))
def kare(t, S=1.):
    if t < T_om(): return _ciz(tepe1, AKS, t, S)
    T = T_goz()
    if t < T: return _ciz(omuz, OM_L, t, S)
    A = _ciz(omuz, OM_L, t, S); B = _ciz(yuz_, YUZ_L, t, S).astype(np.float32); h, w = A.shape[:2]; u = sm(t, T, T+1.15); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); G = goz_yeri(t)
    # manzara, büyüyen göz bebeğinin içine çekilir: yüz büyükten küçüğe iner (önce gözün içindeyiz)
    k = math.exp(lerp(math.log(2300/G[0][2]), 0., u)); ex, ey = G[0][0]*S, G[0][1]*S; cx, cy = lerp(w/2, ex, sm(u, .0, .9)), lerp(h/2, ey, sm(u, .0, .9))
    if k > 1.001: B = cv2.warpAffine(B, np.float32([[k, 0, cx-ex*k], [0, k, cy-ey*k]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    kir = ykel('E08', 'gördü')+.5; son = 1-sm(t, kir, kir+.12)*(1-sm(t, kir+.35, kir+.5)); son2 = .80
    for i, (gx, gy, r) in enumerate(G):
        px, py = cx+(gx*S-ex)*k, cy+(gy*S-ey)*k; R = r*S*k*1.02; f = 2.25*R/h*1.0; f = max(f, .0); M = np.float32([[f, 0, px-w/2*f], [0, f, py-h*.46*f]]); a = cv2.warpAffine(A, M, (w, h), flags=cv2.INTER_AREA if f < .5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        d = np.sqrt((X-px)**2+(Y-py)**2)/max(R, 1e-3); m = np.clip((1.0-d)*R/2.5, 0, 1)*lerp(1., son2, u)*(son if u > .9 else 1.); m = m*np.where(Y < py-R*lerp(2., .62, u), 0, 1); a *= (1-.45*np.clip(d-.55, 0, .5)/.5*u)[..., None]; B = B*(1-m[..., None])+a*m[..., None]
    return np.clip(B+.5, 0, 255).astype(np.uint8)

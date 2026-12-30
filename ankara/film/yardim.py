"""H-K ve O bölümlerinin yardımcıları: geniş dünya önbelleği, deniz, gemi, er, boş kaftan, kar."""
from ortak import *
def _kim(f): return (getattr(f, '__module__', ''), getattr(f, '__qualname__', ''))        # aynı adlı iki katman karışmasın
def bolge(b, ad, f, x0, y0, x1, y1, k=1., a=1., dx=0., dy=0.):
    """Kareden geniş dünyayı önbellekler: f dünya koordinatında çizer."""
    q = ('B', ad, b.S, k, x0, y0, x1, y1, _kim(f))
    if q not in _ON:
        if len(_ON) >= EN_COK: _ON.pop(next(iter(_ON)))
        c = Bez(b.S*k, x1-x0, y1-y0, saydam=True); c.tasi(-x0, -y0); f(c); _ON[q] = c.resim()
    else: _ON[q] = _ON.pop(q)
    b.koy(_ON[q], x0+dx, y0+dy, b.S*k, a)
def alan(S, f, q=4):
    """f(X,Y) alanını 1/q çözünürlükte hesaplar, büyütür (piksel ölçüsü 1920x1080)."""
    w, h = int(round(W*S)), int(round(H*S)); w2, h2 = max(2, w//q), max(2, h//q); X, Y = np.meshgrid((np.arange(w2, dtype=np.float32)+.5)*W/w2, (np.arange(h2, dtype=np.float32)+.5)*H/h2); return cv2.resize(f(X, Y).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
def yuk_ekle(A, dh, mask=None, renk_=0.):
    """Beş diziye yükseklik (px) ekler; renk_: tepeyi açar, çukuru koyultur."""
    A = A.dizi() if isinstance(A, Bez) else list(A); m = 1 if mask is None else mask; H_ = A[1].astype(np.float32); d = dh*m; H_[..., 0] += np.maximum(d, 0)/HU; H_[..., 1] += np.maximum(-d, 0)/HU; A[1] = H_
    if renk_: k = 1+renk_*np.clip(dh/18., -1, 1)*m; C = A[0].astype(np.float32); C[..., :3] *= k[..., None]; A[0] = np.clip(C, 0, 255).astype(np.uint8)
    return A
def sinir(cx, cy, cz, x0=-60, x1=1980):
    """Kamera çizili alanın dışına taşmasın."""
    h = W/2/cz; return (min(max(cx, x0+h), x1-h) if x1-x0 > 2*h else (x0+x1)/2), cy, cz
# ---- deniz
def dalga_alani(S, t, y0, boy=1., sakin=0., aci=0.):
    """Ufku y0'da olan denizin yüksekliği (px)."""
    def f(X, Y):
        d = np.maximum(Y-y0, 0.); p = d+46; z = 5200./p; x = (X-960)*z/300.; g = np.clip(d/520., 0, 1); A = (2.+22*g**1.15)*boy*(1-.65*sakin); v = .9*z
        h = np.sin(v*1.25-t*1.15+.55*np.sin(x*.55+t*.23)+x*(.10+aci))+.55*np.sin(v*2.15-t*1.7+x*.42+1.3)+.35*np.sin(v*3.4+x*-.75-t*2.2+.8); h = np.sign(h)*np.abs(h)**.85; yum = np.exp(-(8/(d+3))**1.2); return A*h*yum
    return alan(S, f, 3)
def gemi(b, x, y, s=1., yon=1, t=0., govde=rgb('7a4426'), yel=FIL, serit_=KIZIL, icinde=None, flama=ALTIN, sis=1.):
    """Tek ya da çift yelkenli; (x,y) su hattı ortası. icinde(b): güvertedekini çizer (0,0 güverte)."""
    sl = math.sin(t*1.25+x*.01); b.save(); b.tasi(x, y+5*sl*s); b.don(.028*math.sin(t*1.1+x*.013)); b.olc(s*yon, s); r = 26*(.6+.4*math.sin(t*1.6+x))*sis
    b.parca(serit(ornek([(8, -40), (6, -300), (4, -452)], 14), np.linspace(15, 9, 14)), kar(KAHVE, (120, 80, 50), .3), 'iplik', 18, 6, 5, aci=1.57)
    p = egri([(14, -440, 's'), (96+r, -390), (168+r*1.6, -262), (150+r, -118, 's'), (74, -100), (12, -112, 's'), (24+r*.5, -270)]); b.parca(p, yel, 'keten', 30, 40, 26, kal=.7, dokuH=.5); b.save(); b.kirp(p); [b.parca(serit(ornek([(0, y_), (90+r, y_+18), (220+r, y_+4)], 12), 26), serit_, 'atlas', 34, 8, 4) for y_ in (-372, -286, -200)]; b.restore(); b.kordon(p, KEMIK, 5, met=0); [b.kivrim([(26, -430+90*i), (90+r, -390+90*i), (150+r*1.4, -366+92*i)], 16, 7, p) for i in range(3)]
    p = egri([(-2, -430, 's'), (-70+r*.4, -330), (-158+r*.4, -128, 's'), (-80, -108), (-4, -112, 's'), (-14+r*.4, -260)]); b.parca(p, kar(yel, KUM, .25), 'keten', 26, 34, 20, kal=.7, dokuH=.5); b.kordon(p, KEMIK, 5, met=0)
    if icinde: icinde(b)
    f = [6*math.sin(t*5+i*1.4) for i in range(3)]; b.parca(egri([(4, -452, 's'), (-40, -458+f[0]), (-86, -450+f[1], 's'), (-44, -436+f[2]), (4, -430, 's')]), flama, 'atlas', 30, 8, 5)
    g = egri([(-196, -76, 's'), (-120, -58), (0, -50), (120, -60), (206, -92, 's'), (186, -34), (132, 14), (0, 28), (-128, 16), (-176, -26)]); b.parca(g, govde, 'iplik', 36, 34, 22, aci=.02); b.kordon(egri([(-196, -76), (-120, -58), (0, -50), (120, -60), (206, -92)], False), ALTIN, 7, h=4); b.dikis(egri([(-180, -36), (0, -14), (184, -44)], False), KEMIK, 14, 9, 4); [b.parca(daire(-110+55*i, -30+4*abs(i-2)*-1, 9), ALTIN, 'sirma', 48, 7, 6) for i in range(5)]
    b.ip(egri([(-210, 20), (-120, 34+3*sl), (0, 38-3*sl), (120, 34+3*sl), (220, 16)], False), rgb('eef6f4'), 7, .95, 5., .5); b.restore()
def denizci_iz(b, t, y0, n=26, tohum=5, a=1.):
    """Dalga sırtlarında yürüyen ak dikişler."""
    r = _r(501, tohum)
    for i in range(n):
        u = r.random(); v = (r.random()+t*.028*(1 if i % 2 else 1.25)) % 1.; y = y0+10+(H+40-y0)*v**1.7; s = .12+1.0*((y-y0)/(H-y0)); x = ((u*2600+t*30*s*(1 if i % 3 else -1)) % 2700)-380; L = 170*s+30; g = min(1, v*6)*min(1, (1-v)*8)
        if y > y0+8: b.dikis(egri([(x, y), (x+L*.3, y-10*s), (x+L*.65, y-3*s), (x+L, y+7*s)], False), rgb('f2f7f2'), 16*s+4, 10*s+4, 4.2*s+1, .8*a*g)
# ---- insanlar
def er(b, x, y, s=1., yon=1, faz=0., kos=1., renk_=ISA, i=0, t=0., yur=1., mizrakli=True, sah=0., ifade=None):
    """Boyalı kaftanlı süvari eri; yüzü ve atı i'ye göre değişir."""
    r = _r(511, i); yk = dict(sakal=[rgb('2a1c18'), rgb('6a4a30'), rgb('8a7f74'), rgb('4a2c1c')][i % 4], sakalt=['kisa', 'yok', 'sivri', 'top'][i % 4], sboy=.4+.3*r.random(), biyik=.9+.4*r.random(), ten=[rgb('c08a5c'), rgb('d6a274'), rgb('b57c52'), rgb('e0b086')][(i//2) % 4], en=.92+.22*r.random(), burun=.8+.5*r.random(), tohum=60+i); yk.update(ifade or {}); c = [DORU, KIR, AL, YAGIZ][i % 4]
    b.save(); b.tasi(x, y); b.olc(s*yon, s); b.tasi(-110, 0); b.don(-sah); b.tasi(110, 0); at(b, 0, 0, 1, 1, faz, col=c, yele=(SIYAH, rgb('6a5a50'), SIYAH, rgb('14101a'))[i % 4], yur=yur, kos=kos, t=t, ortu=kar(renk_, SIYAH, .35), boyun=.12, tohum=i+3, dizgin=(KIZIL, HARDAL, LACI, KEMIK)[i % 4]); b.tasi(0, -4*abs(math.sin(faz))*yur-14*kos*abs(math.sin(faz)))
    if mizrakli: igne(b, 86, -470, 470, .10+.03*math.sin(faz), 9, flama=renk_ if i % 2 == 0 else None, t=t+i, h=12)
    binici(b, dict(yk, bak=(.7, 0)), lambda c_: kulah(c_, -4, -62, kar(renk_, KEMIK, .2 if i % 2 else .55), rgb('4a3222'), uc=.62+.2*(i % 3 == 0), en=92), kaf=renk_, kusak=HARDAL, faz=faz, t=t, kol_=((26, 60), (90, 60))); b.restore()
def yaya(b, x, y, s=1., yon=1, renk_=MUS, i=0, t=0., faz=0., yur=0., ifade=None, fener_=False, **k):
    r = _r(512, i); yk = dict(sakal=[rgb('2a1c18'), rgb('6a4a30'), rgb('8a7f74'), rgb('4a2c1c')][i % 4], sakalt=['kisa', 'yok', 'sivri', 'top'][i % 4], sboy=.4+.3*r.random(), biyik=.9+.4*r.random(), ten=[rgb('c08a5c'), rgb('d6a274'), rgb('b57c52'), rgb('e0b086')][(i//2) % 4], en=.92+.22*r.random(), burun=.8+.5*r.random(), tohum=70+i); yk.update(ifade or {})
    if fener_: k.setdefault('kol2', ((58, 40), (104, 24))); k.setdefault('on', lambda c: fener(c, 170, -372, .9))
    adam(b, x, y, s, yon, renk_, kusak=(TURKU, KIREM, HARDAL)[i % 3], yuzk=yk, baslik=lambda c: kulah(c, -4, -62, kar(renk_, KEMIK, .2 if i % 2 else .55), rgb('4a3222'), uc=.62+.2*(i % 3 == 0), en=92), tohum=70+i, faz=faz, yur=yur, t=t, **k)
def bos_kaftan(b, x, y, s, a, col, kusak=None, t=0., h=16, acik=0., ic=FIL):
    """Yere serilmiş, içi boş kaftan: iki kol yana düşmüş (hafif kırık, simge okunmasın), yaka açık."""
    b.save(); b.tasi(x, y); b.don(a); b.olc(s); q = _p(Color=renk((0, 0, 0), .34), MaskFilter=bul(20)); b.C.drawPath(egri([(-150, -200), (150, -200), (210, 300), (0, 340), (-210, 300)]), q); K = kar(col, SIYAH, .25)
    for z, P in ((-1, [(-84, -168), (-150, -70), (-176, 50), (-130, 150)]), (1, [(84, -168), (166, -120), (214, -20), (238, 96)])): Q = ornek(P, 26); g = serit(Q, np.linspace(92, 74, 26)); b.parca(g, col, 'kadife', h-2, 26, 14); [b.kivrim([tuple(Q[5+6*i]+[-26*z, -10]), tuple(Q[7+6*i]+[20*z, 6])], 14, 9, g) for i in range(3)]; b.kordon(yol([tuple(Q[-1]+[-34, 4*z]), tuple(Q[-1]+[34, -4*z])]), ALTIN, 7)
    G = egri([(-52, -214), (-104, -184), (-112, -60), (-104, 60), (-142, 200), (-176, 316, 's'), (-60, 338), (40, 326), (168, 338, 's'), (138, 190), (104, 50), (112, -70), (100, -186), (48, -214), (0, -190)]); b.parca(G, col, 'kadife', h, 70, 30, pay=5); [b.kivrim(P, 26, 14, G) for P in ([(-70, -120), (-60, 60), (-110, 300)], [(-30, 40), (-40, 180), (-30, 320)], [(60, -100), (50, 80), (90, 310)], [(20, 60), (26, 200), (30, 320)])]
    y_ = egri([(-44, -214, 's'), (0, -150), (46, -214, 's'), (0, -196)]); b.parca(y_, kar(ic, SIYAH, .5), 'bez', h+1, 10, -6); g = egri([(-10, -152, 's'), (-14, 60), (-24, 326, 's'), (22, 326, 's'), (18, 60), (12, -152, 's')]); b.parca(g, ic, 'atlas', h+2, 9, 4); [b.kordon(egri(P, False), ALTIN, 6) for P in ([(-46, -214), (-12, -150), (-14, 60), (-24, 326)], [(46, -214), (12, -150), (18, 60), (22, 326)])]
    if kusak: p = egri([(-108, 4), (0, 22), (108, 2), (106, 40), (30, 58), (-106, 42)]); b.parca(p, kusak, 'sirma' if kusak in (ALTIN, SAFRAN) else 'atlas', h+6, 10, 8, ol=.7); b.parca(serit(ornek([(40, 40), (84, 110), (60, 190), (110, 260)], 20), np.linspace(34, 26, 20)), kusak, 'sirma' if kusak in (ALTIN, SAFRAN) else 'atlas', h+5, 9, 7, ol=.7)
    b.restore()
# ---- kar
_KR = {}
def kar_tanesi(b, x, y, r, a=0., col=rgb('f6f4ee'), n=6, h=20):
    """Tığ işi kar: altı kollu dantel."""
    b.save(); b.tasi(x, y); b.don(a); p = skia.Path()
    for i in range(n): q = i*2*math.pi/n; ca, sa = math.cos(q), math.sin(q); p.moveTo(0, 0); p.lineTo(r*ca, r*sa); [(p.moveTo(r*k*ca, r*k*sa), p.lineTo(r*(k*ca+.24*math.cos(q+z*.9)), r*(k*sa+.24*math.sin(q+z*.9)))) for k in (.45, .72) for z in (-1, 1)]
    b.ip(p, col, max(1.6, r*.11), 1., 3., .4); b.ip(daire(0, 0, r*.30), col, max(1.4, r*.08), 1., 2., .4); b.restore()
def kar_yagisi(b, t, n=90, tohum=3, a=1., r0=5, r1=15, hiz=110, ruz=40, dantel=.4):
    r = _r(521, tohum); p = skia.Path()
    for i in range(n):
        q, v, f = r.uniform(r0, r1), r.random(), r.random(); y = (r.uniform(0, H+120)+t*hiz*(.5+q/r1)) % (H+120)-60; x = (r.uniform(-100, W+100)+t*ruz*(.5+q/r1)+18*math.sin(t*1.1+i)) % (W+200)-100
        if q > r1*(1-dantel*.5): kar_tanesi(b, x, y, q*1.3, t*.5*(f-.5)+f*3)
        else: p.addCircle(x, y, q*.42)
    b.parca(p, rgb('f6f4ee'), 'kece', 16, 4, 3, a=a)
DIK_ = rgb('8a3418')
def dikis5(b, a, c, w, k=1., h=80, n=5):
    """Saruca'nın o akşamki dikişi, küçük boyda: a'dan c'ye kolun üst yüzünde n kısa ilmek."""
    dx, dy = c[0]-a[0], c[1]-a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L*w/2, dx/L*w/2
    for i in range(n): u = (i+.5)/n; x, y = a[0]+dx*u, a[1]+dy*u; b.kordon(yol([(x-nx, y-ny), (x+nx, y+ny)]), DIK_, 4.6*k, h=h, met=0)
__all__ = [n for n in globals() if not n.startswith('__')]

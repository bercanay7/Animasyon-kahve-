"""A ve M'nin ortak kalabalığı: 164v'nin insanları ve at yerinde, canlı. halk(K, kam, t, ...) yalnız kadraja girenleri çizer.
dx: atla birlikte gidenlerin (çocuklar, at, itenler) kayması; kral ve yanındakiler yerinde durur."""
from motor import *
import motor, oyun as O, kass_oyna as KO
BIZ = KO.BIZ; ATA = (-.75, .25); ILERI = (.62, -.12)
GIDEN = KO.SIRA+['c_adam_3', 'c_adam_2', 'c_adam_1']; KAL = ['c_sarayli_4', 'c_sarayli_3', 'c_sarayli_2', 'c_sarayli_1', 'c_kassandra', 'c_priamos']; USTTE = ['c_borazan_1', 'c_borazan_2']
def gorunur(ad, kam, dx=0., pay=50.):
    p = parca(ad); x, y, z = kam; rx, ry = 960/z+pay, 540/z+pay; a, b, c, d = p.x0+dx, p.y0, p.x0+p.en+dx, p.y0+p.boy
    if os.path.exists(f'{KLASOR}/{ad}_bas.json'): q = parca(ad+'_bas'); a, b, c, d = min(a, q.x0+dx), min(b, q.y0), max(c, q.x0+q.en+dx), max(d, q.y0+q.boy)
    return a < x+rx and c > x-rx and b < y+ry and d > y-ry
def halk(K, kam, t, dx=0., bak=None, sarki=0., cek=0., ac=KO.AR, salla=0., at_bak=None, at_bas=0., at_kirp=0., kirp=None, tek={}, gozler=0., celenk=1., serit=1., yol=None):
    """bak: işlev(sıra, ad) -> bakış | None; sarki 0..1; cek 0..1 ipe asılma; salla: atın yaslanması; tek: {ad: dict(...)} kişiye özel"""
    bak = bak or (lambda i, ad: None); koy(K, 'c_dip', parca('c_dip').mil[0]+dx, parca('c_dip').mil[1], kam)
    for j, ad in enumerate(GIDEN+USTTE):
        gd = ad in GIDEN; d = dx if gd else 0.
        if not gorunur(ad, kam, d): continue
        m = parca(ad).mil; ev = 'kalabalik' in ad; it = 'adam' in ad; b = bak(j, ad); w = dict(bakis=b, kirp=kirp)
        if ev: w['tek'] = {y: dict(agiz=KO.sarki(t, j*3+i, guc=sarki)) for i, y in enumerate(KO.YUZLU(ad))} if sarki > .02 else None
        elif ad in USTTE: w['agiz'] = None
        else: w['agiz'] = KO.sarki(t, j, guc=sarki) if sarki > .02 and not it else 0.
        hey = cek*(.045+.030*math.sin(2*math.pi*t/.62+j*.35)); w.update(egil=(.010 if ev else 1.)*(hey if gd else 0.)+(0 if ev else .010*math.sin(t*2.1+j*1.7)*(1-cek)), bas_rot=0 if ev else .045*math.sin(t*2.6+j*2.3)*max(sarki, .25), ziplama=0 if ev else sarki*1.8*abs(math.sin(t*4.2+j*1.1)))
        w.update(tek.get(ad, {})); KO.kisi(K, ad, kam, t, m[0]+d, m[1], **w)
    yer = KO.at_arabali(K, kam, t=t, dx=dx, yol=yol, salla=salla, ac=ac, bakis=at_bak, bas=at_bas, kirp=at_kirp, gozler=gozler, celenk=celenk)
    if gorunur('c_halat', kam, dx): p = parca('c_halat'); koy(K, p, p.mil[0]+dx, p.mil[1], kam)
    for j, ad in enumerate(KAL):
        if not gorunur(ad, kam): continue
        w = dict(bakis=bak(20+j, ad), kirp=kirp, agiz=0.); w.update(tek.get(ad, {})); KO.kisi(K, ad, kam, t, **w)
    if gorunur('c_kassandra_el', kam): koy(K, 'c_kassandra_el', kam=kam)
    if serit > 0: [koy(K, s, kam=kam, a=serit) for s in ('c_serit_troya', 'c_serit_priamos', 'c_serit_kassandra')]
    return yer
def aralik_goz(K, kam, yer, x=448., y=939., en=17., bakis=(-.1, .1), kirp=0., a=1., rot=-.05, gir=0.):
    """kapağın aralığında tek göz (kapak ~.5 açıkken x 438..457 boş). yer: halk()'ın döndürdüğü çevirici; gir 0..1: karanlıktan öne gelir"""
    if a <= .01: return K
    from ic import boya_goz
    F, E = K; q = np.array([KO._k(u, v) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]); ek = lambda p: ((np.asarray(yer(*p), np.float64)-kam[:2])*kam[2]*S+(W/2, H/2)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array([ek(p) for p in q])*8).astype(np.int32)], 255, cv2.LINE_AA, 3); m = m.astype(f32)[..., None]/255*a
    p = ek((x+(1-gir)*7, y)); e = en*kam[2]*S*(.86+.14*gir); r = int(e)+3; X0, Y0 = int(p[0])-r, int(p[1])-r; a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0+2*r), min(H, Y0+2*r)
    if a1 <= a0 or b1 <= b0: return K
    g = np.zeros((2*r, 2*r, 4), f32); boya_goz(g, p[0]-X0, p[1]-Y0, e, rot, bakis[0], bakis[1], kirp, 1., -.2, 1); g = g[b0-Y0:b1-Y0, a0-X0:a1-X0]; w = m[b0:b1, a0:a1]; f = F[b0:b1, a0:a1]; f *= 1-g[..., 3:]*w; f += g[..., :3]*w; return K

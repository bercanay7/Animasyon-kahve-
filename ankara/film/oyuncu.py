"""Oyuncular: her kişinin sabit yüzü, rengi, giysisi. Atlı, tahtta oturan, sıradaki vezir, küçük kalabalık."""
from dunya import *
SUL, ISA, MUS, MEH, MTF, YAK = rgb('cf2f2c'), rgb('2f62b0'), rgb('e2a92c'), rgb('3f8a4c'), rgb('70418a'), rgb('d9762f')
# yüz: yuz() ayarları; bas: sarık; kaf: kaftan
def _y(**k): return k
KIM = {
 'bayezid': dict(y=_y(sakal=rgb('a4501f'), sakalt='top', ten=rgb('e3b088'), tohum=1), sar=dict(en=174, boy=118, tas=NAR, seritr=ALTIN, col=rgb('f4ead2')), kaf=rgb('7c1420'), kusak=ALTIN, desen='cinte', kurk=rgb('5a3320')),
 'suleyman': dict(y=_y(sakal=rgb('1e1416'), sakalt='kisa', sboy=.85, ten=rgb('dba67c'), en=1.13, goz=.74, burun=.95, biyik=1.15, tohum=2), sar=dict(en=168, boy=104, col=rgb('f2e6d0'), tepe=SUL, tepeh=74, seritr=ALTIN), kaf=SUL, kusak=SAFRAN),
 'isa': dict(y=_y(sakal=rgb('b0793e'), sakalt='sivri', sboy=.95, ten=rgb('ecc4a0'), en=.87, burun=1.45, kas=.35, tohum=3), sar=dict(en=126, boy=112, col=rgb('dfe4ec'), tepe=ISA, tepeh=96, n=4), kaf=ISA, kusak=GOK),
 'musa': dict(y=_y(sakal=rgb('2b1912'), sakalt='yok', biyik=1.5, ten=rgb('b97b4e'), en=1.0, burun=1.1, cat=.55, tohum=4, kasr=rgb('1c0e0a')), sar=dict(en=140, boy=84, col=rgb('ecd9a8'), tepe=MUS, tepeh=60, n=4), kaf=MUS, kusak=KIREM),
 'mehmed': dict(y=_y(sakal=rgb('6e3d1e'), sakalt='kisa', sboy=.32, biyik=.62, ten=rgb('efc7a4'), en=.95, burun=.72, goz=1.06, tohum=5), sar=dict(en=146, boy=96, tas=FIL, col=rgb('f8f1e0'), tepe=MEH, tepeh=44), kaf=MEH, kusak=ALTIN),
 'nedim': dict(y=_y(sakal=rgb('8a8178'), sakalt='sivri', sboy=.42, biyik=.7, ten=rgb('c98a60'), en=1.12, burun=1.5, goz=1.1, yas=.7, tohum=6), kaf=TURKU, kusak=KIREM),
}
def baslik_(kim):
    """Kişinin başlığı: yuz() koordinatında çizen işlev (sarık ya da KIM'deki 'bas')."""
    K = KIM[kim]
    if 'bas' in K: return K['bas']
    q = dict(K['sar']); en, by = q.pop('en')*.76, q.pop('boy')*.76; return lambda c: sarik(c, -6, -76, en, by, tohum=K['y']['tohum'], **q)
def bas_ciz(b, kim, s=1., a=0., **k):
    """Başı (0,0)'da çizer; k: ifade."""
    K = KIM[kim]; o = dict(K['y']); o.update(k); (K['arkasac'](b, s, a) if 'arkasac' in K else None); yuz(b, 0, 0, s, a=a, **o); 
    if 'bas' in K: b.save(); b.olc(s); b.don(a); K['bas'](b); b.restore(); return
    q = dict(K['sar']); sarik(b, -8*s, -76*s, q.pop('en')*.76*s, q.pop('boy')*.76*s, a=a, tohum=o['tohum'], **q)
def yarim(b, kim, x, y, s=1., yon=1, a=0., uz=460, omuz=1., **k):
    K = KIM[kim]; b.save(); b.tasi(x, y); b.olc(yon, 1); b.bas_olc = 1.; bust(b, 0, 0, s, 1, K['kaf'], K.get('desen'), K.get('kurk'), kusak=K['kusak'], uz=uz, tohum=K['y']['tohum'], omuz=omuz*K.get('en', 1.), mat=K.get('mat', 'kadife'), cap=K.get('cap', ALTIN)); bas_ciz(b, kim, s, a, **k); b.restore()
def boydan(b, kim, x, y, s=1., yon=1, ifade=None, **k):
    K = KIM[kim]; o = dict(K['y']); o.update(ifade or {}); k.setdefault('mat', K.get('mat', 'kadife')); k.setdefault('kalin', K.get('kalin', 1.)); adam(b, x, y, s, yon, K['kaf'], kusak=K['kusak'], desen=K.get('desen'), yuzk=o, baslik=baslik_(kim), tohum=o['tohum'], **k)
def binici(b, yuzk, baslik, kaf=KIZIL, kusak=ALTIN, faz=0., desen=None, cizme=rgb('8a4a22'), kol_=((26, 66), (88, 92)), bas=0., egil=0., t=0., pelerin=None, elde=None, bb=.46, kurk=None, ruz=0., ic=FIL, uzak=None):
    """at() koordinatında (ayak ortası 0,0; sağa bakar) eyerin üstünde oturan kişi."""
    e = b.dol; b.dol = e/.7; b.save(); b.tasi(-14, -252); b.don(egil); T = kar(kaf, SIYAH, .22); s_ = 5*math.sin(t*2.6)*(.4+ruz)
    if pelerin: p = egri([(-20, -146, 's'), (-60, -120), (-110-60*ruz+s_, -40), (-150-110*ruz+2*s_, 40), (-120-110*ruz+3*s_, 92, 's'), (-70-40*ruz+s_, 70), (-30, 20, 's')]); b.parca(p, pelerin, 'kadife', 10, 40, 20); [b.kivrim([(-30-10*i, -120), (-70-22*i-30*ruz+s_, -20), (-92-22*i-80*ruz+2*s_, 74)], 16, 8, p) for i in range(3)]
    # çizme ve şalvar
    b.parca(egri([(22, 60), (52, 66), (56, 118), (88, 128), (90, 142), (30, 142), (26, 110)]), cizme, 'kadife', 20, 12, 8); b.kordon(egri([(24, 74), (52, 78)], False), ALTIN, 4)
    b.parca(egri([(-46, -14), (10, -26), (64, 8), (70, 50), (54, 82), (18, 80), (-6, 48), (-52, 44)]), kar(kaf, KEMIK, .30), 'kadife', 18, 26, 16)
    p = egri([(-44, -40), (30, -40), (52, -4), (40, 34), (-6, 62), (-70, 84+s_), (-96, 60+s_), (-72, 10)]); b.parca(p, kaf, 'kadife', 22, 34, 18); [b.kivrim([(-20-6*i, -30), (-34-10*i, 20), (-50-8*i, 66+s_-6*i)], 15, 8, p) for i in range(4)]; b.kordon(egri([(52, -4), (40, 34), (-6, 62), (-70, 84+s_)], False), ALTIN, 5)
    uk = uzak or ((kol_[0][0]*.8, kol_[0][1]*.9), (kol_[1][0]*.9, kol_[1][1])); kol(b, [(34, -132), (34+uk[0][0], -132+uk[0][1]), (34+uk[1][0], -132+uk[1][1])], 40, 28, T, 'kadife', 20)
    G = egri([(-24, -168), (-58, -150), (-66, -96), (-52, -36), (0, -26), (42, -36), (56, -96), (48, -148), (22, -168)]); b.parca(G, kaf, 'kadife', 24, 40, 22)
    if desen == 'cinte': cintemani(b, G, -70, -160, 70, -20, 58, ALTIN, kaf, .46)
    (b.parca(egri([(-8, -166), (14, -110), (16, -34, 's'), (32, -34, 's'), (32, -110), (22, -166)]), ic, 'atlas', 26, 7, 4) if ic is not None else None); p = egri([(-58, -56), (0, -44), (50, -56), (50, -28), (0, -16), (-56, -28)]); b.parca(p, kusak, 'sirma' if kusak in (ALTIN, SAFRAN) else 'atlas', 28, 8, 6, ol=.7)
    if kurk: T4 = ton4(kurk); [(b.parca(serit(ornek(P, 20), 24), T4[0], 'iplik', 27, 9, 6, aci=1.4), killar(b, np.array(ornek(P, 20))+[-9*z, 0], np.array(ornek(P, 20))+[10*z, 14], T4[1:], 60, 4, 2.4, .02, (.6, 1.2), 3)) for z, P in ((-1, [(-26, -170), (-24, -120), (-6, -60)]), (1, [(26, -170), (40, -120), (30, -60)]))]
    b.save(); b.tasi(4, -206); b.bas_olc = .7; yuz(b, 0, 0, bb, a=bas, **yuzk); b.save(); b.olc(bb); b.don(bas); baslik(b); b.restore(); b.bas_olc = 1.; b.restore()
    kol(b, [(-34, -130), (-34+kol_[0][0], -130+kol_[0][1]), (-34+kol_[1][0], -130+kol_[1][1])], 46, 30, kaf, 'kadife', 34)
    if elde: elde(b, (-34+kol_[1][0], -130+kol_[1][1]))
    b.restore(); b.dol = e
def dizgin_(b, el, boyun=.12, bas=0., egil=0., col=None, sal=0., a=1.):
    """Dizgin: binicinin elinden atın gemine iner."""
    r_ = kar(col or KIZIL, SIYAH, .22); ex, ey = 212-60*boyun-4, -396+110*boyun+2; ag = (ex+.92*(90*math.cos(bas)-128*math.sin(bas)), ey+.92*(90*math.sin(bas)+128*math.cos(bas))); q = (-24+el[0], -128+el[1]); p = (-14+q[0]*math.cos(egil)-q[1]*math.sin(egil), -252+q[0]*math.sin(egil)+q[1]*math.cos(egil)); b.kordon(egri([p, ((p[0]+ag[0])/2, max(p[1], ag[1])+16+sal), ag], False), r_, 6.5, met=0, h=30)
def atli(b, kim, x, y, s=1., yon=1, faz=0., yur=0., kos=0., sah=0., at_=None, ifade=None, bin=None, t=0., **k):
    """sah: şahlanma açısı (rad)."""
    K = KIM[kim]; o = dict(K['y']); o.update(ifade or {}); b.save(); b.tasi(x, y); b.olc(s*yon, s); b.tasi(-110, 0); b.don(-sah); b.tasi(110, 0); A = dict(col=DORU, ortu=rgb('24407e'), dizgin=KIZIL, boyun=.12); A.update(at_ or {}); at(b, 0, 0, 1, 1, faz, yur=yur, kos=kos, t=t, **A); b.tasi(0, -4*abs(math.sin(faz))*yur-14*kos*abs(math.sin(faz)))
    B = dict(kaf=K['kaf'], kusak=K['kusak'], desen=K.get('desen'), kurk=K.get('kurk')); B.update(bin or {}); 
    kl = B.get('kol_', ((26, 66), (88, 92))); u_ = 0. if B.get('elde') else sm(kl[1][1], -20, 30); kl = ((kl[0][0], kl[0][1]+(max(kl[0][1], 64)-kl[0][1])*u_), (kl[1][0]+(min(kl[1][0], 94)-kl[1][0])*u_, kl[1][1]+(max(kl[1][1], 90)-kl[1][1])*u_)); B['kol_'] = kl; diz = B.pop('dizgin', B.get('elde') is None and kl[1][1] > -20)
    if diz or B.get('uzak'): dizgin_(b, kl[1] if diz else (B['uzak'][1][0]+58, B['uzak'][1][1]-2), A['boyun'], A.get('bas', 0.), B.get('egil', 0.), A['dizgin'], 5*math.sin(faz)*(yur+.2))
    binici(b, o, baslik_(kim), faz=faz, t=t, **B); b.restore()
def igne(b, x, y, L, a, w=9., col=rgb('dfe3ea'), flama=None, t=0., h=40, ip_=None):
    """Mızrak: dev bir iğne. (x,y) ucu; a yönü (0 = dik yukarı); gözünden iplik ya da flama geçer."""
    b.save(); b.tasi(x, y); b.don(a); p = egri([(0, 0, 's'), (w*.34, w*5), (w*.5, w*14), (w*.5, L-w*3), (w*.75, L-w), (0, L+w, 's'), (-w*.75, L-w), (-w*.5, L-w*3), (-w*.5, w*14), (-w*.34, w*5)]); b.parca(p, col, 'atlas', h, w*.9, w*.7, aci=1.57, dokuH=0, ton=(-w*.5, 0, w*.5, 0, (255, 255, 255)))
    if flama: s_ = 8*math.sin(t*3+x*.01); f = egri([(w*.4, w*9, 's'), (w*5.5, w*9.6+s_*.3), (w*11.5, w*11+s_, 's'), (w*8.4, w*12.4+s_*.8), (w*11, w*15+s_, 's'), (w*5, w*14.4+s_*.4), (w*.4, w*15, 's')]); b.parca(f, flama, 'atlas', h+6, w*1.6, w*.9); b.kivrim([(w*3, w*9.4), (w*3.4, w*12), (w*3, w*14.6)], w*1.2, w*.7, f); [b.ip(yol([(-w*.8, w*(9.2+j)), (w*.8, w*(9.6+j))]), KEMIK, 2.4, 1., 2., .4) for j in (0, 2.6, 5.2)]
    if ip_: b.ip(egri([(0, L-w), (w*3, L+w*4), (-w*2, L+w*11), (w*4, L+w*20)], False), ip_, 4, 1., 2.6, .6)
    b.restore()
__all__ = [n for n in globals() if not n.startswith('__')]

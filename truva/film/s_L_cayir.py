"""L04: çayır (çobanlar onu yakalamadı, o önlerine çıktı) ve dökülen altın masal (Odysseus atın içindeymiş). Çayır: gerçek levhanın temiz zemini, bütün figürler levhadan."""
from motor import *
from zaman import A
import oyun as O, portre, masal as MS, ic2 as IC, s_L_pul as PUL
t4 = A('L04'); tBAS = t4-.62; tBEN1 = A('L04@beni'); tYAK = A('L04@yakalamadı'); tON = A('L04@önlerine'); tBUM = A('L04@ben#2')+.02; tCIK = A('L04@çıktım'); tOD = A('L04@Odisseus'); tHIC = A('L04@hiç'); tDEM = A('L04@demiştim'); tKUZ = A('L04@Kuzenimdi'); tAT = A('L04@Atın'); tVAR = A('L04@vardı'); tSON = A('L04$'); tDIS = min(tSON+.42, A('L05')-.30)
KAY = -138.; X0 = 1262.; tH1 = min(tON-.02, tBUM-.46); tH2 = tH1+.23; tPK0 = tBEN1+.10; tPK1 = max(tPK0+.45, tH1-.30); tKAR = max(tCIK+.62, tOD-.34)      # tKAR: dünya kararmaya başlar
def tK0(): return (1225+KAY, 1955-60/4.9, 4.9)
KOD = (1225+(960-430)/3.3, 1955-(672-540)/3.3, 3.3)                                             # Odysseus karesi: portre solda
def kam(t):
    y = [(tBAS, tK0()), (tBAS+.10, tK0()), (t4+.28, (1712, 2252, 1.04), lambda u: git(u, 2.0)), (tON-.1, (1690, 2250, 1.07), io), (tBUM+.10, (1600, 2244, 1.16), io), (max(tBUM+.12, tCIK-.08), (1590, 2240, 1.18), io), (tCIK+.28, (1392, 2110, 2.02), git), (tKAR-.02, (1384, 2104, 2.10), io), (tKAR+.44, KOD, git), (tSON, (KOD[0]+6, KOD[1]+4, 3.36), io)]
    x, y_, z = yol(t, y); a, b = el(t, 2.2*float(sg(t, tBAS+.1, t4)), 31); s = O.sars(t, [(tBUM, 9.), (tCIK+.10, 5.)]); return x+(a+s[0])/z, y_+(b+s[1])/z, z
def hop(t, t0, s=.20): u = (t-t0)/s; return (0., 0.) if u <= 0 else (1., 0.) if u >= 1 else (u*u*(3-2*u), math.sin(math.pi*u))
# ---------- genç adam
def genc(K, k, t):
    """-> (elinin dünya yeri). solda durur; omzunun üstünden bakar; iki sekişte GERİ GERİ önlerine girer; bileklerini uzatır"""
    a, ah = hop(t, tH1); b, bh = hop(t, tH2); x = X0+KAY*(1-.5*a-.5*b); zi = 30*ah+34*bh; ay, sx, _ = O.donus(t, tPK0, 1, -1, .18) if t < tPK1 else O.donus(t, tPK1, -1, 1, .18)
    bump = O.vur(t, tBUM, .08, 0, 0)*math.exp(-5*max(0., t-tBUM)); ist = O.zarf(t, tBUM+.02, .10, max(.1, tCIK+.05-tBUM), .2); eg = -.035*(ah+bh)-.17*bump+.03*O.zarf(t, tPK0, .2, .5, .2); titre = ist*math.sin(t*34)*7
    bk = (-1., .1) if ay else O.gec(t, [(0, (-1., .1)), (tBUM+.14, (0., 0.))], .12, 0, .05); kp = max(O.zarf(t, tBUM-.02, .03, .03, .08), O.zarf(t, tCIK+.42, .06, .02, .1)); W_ = (1266., 2262.); ek = [((W_[0]+dx, W_[1]+dy), (30*ist, -16*ist+titre)) for dx, dy in ((-20, 0), (34, 6))]
    gz = lambda K_, hx, hy, sc, r: portre.bas(K_, 'sinon', hx, hy, k, sc, r, bk, kp, agiz=0. if ay else portre.soz_agzi(t, 'L04')*.7, ayna=ay, sx=sx)
    O.kisi(K, 'l_sinon_govde', k, t, x=x, egil=eg, ziplama=zi, golge=.42, goz_=gz, bas_ayna=ay, bas_sx=sx, bas_rot=.05*bump, ek=ek, tohum=2); return x+(W_[0]-1262)+30*ist, W_[1]-16*ist+titre-zi
# ---------- çobanlar
COB = [('l_bekci', 1452., 2702., 1., 0., 3), ('l_kisi_03', 1738., 2688., 1.17, .11, 5), ('l_kisi_07', 2030., 2716., 1.17, .24, 7)]
def coban(K, k, t, i):
    ad, xs, y, sc, gec_, th = COB[i]; ts = tBUM+gec_; hiz = 330.; u = max(0., ts-t); x = xs+hiz*u*(1. if i == 0 else 1.); f = t*2.35+i*.37; yur = min(1., u*8); h = 17*abs(math.sin(math.pi*f))*yur; sal = .040*math.sin(math.pi*f)*yur; v = t-ts
    if v > 0: x += -42*math.exp(-7*v)*math.sin(min(math.pi, v*13))-(34 if i else 0)*math.exp(-3.2*v)*min(1, v*8); 
    eg = sal-(.15+.06*i)*(math.exp(-5*v)*math.sin(min(math.pi*1.0, v*11)) if v > 0 else 0)+.045*O.zarf(t, ts+.22, .14, .3, .4); br = .10*math.sin(t*2.2+i*2)*yur+(-.13*O.zarf(t, ts+.12, .10, .9, .3) if v > 0 else 0)
    O.kisi(K, ad, k, t, x=x, y=y, sc=sc, egil=eg, bas=.5*br if ad == 'l_bekci' else 0, bas_rot=br, ziplama=h, golge=.42, tohum=th); return x, y, h
def cayir(t, k):
    K = levha('levha_z').ciz(k); F, E = K; F *= 1.42; L = [coban(K, k, t, i) for i in (2, 1)]; L0 = coban(K, k, t, 0)
    w = genc(K, k, t); F, E = K; el_ = (L0[0]-1440+1362, 2287-L0[2])                              # çobanın yumruğu
    r = O.vur(t, tCIK+.04, .10, 0, .15)
    if r > 0: O.ip(K, k, [el_, (el_[0]+(w[0]+16-el_[0])*kis(r, 0, 1.05), el_[1]+(w[1]-el_[1])*kis(r, 0, 1.05))], kalin=11, gergin=float(kis(.55+.5*sg(t, tCIK+.10, tCIK+.22))), t=t, titre=7*math.exp(-6*max(0, t-tCIK-.14)), sark=90)
    O.ip(K, k, [el_, (el_[0]+18, el_[1]+150+8*math.sin(t*5))], kalin=11, gergin=1., t=t)            # elinden sarkan ip
    O.toz(F, k, L0[0]-10, 2700, t, tBUM+.02, en=240, yuk=46, n=10, sure=.8, guc=.30, renk=(.46, .60, .58)); O.toz(F, k, w[0], 2696, t, tH2+.2, en=150, yuk=34, n=7, sure=.7, guc=.28, renk=(.46, .60, .58), tohum=3); return K
# ---------- Odysseus ve atın içi
KIC0 = (1500., 492., 2.0); ODX, ODY, ODS = 1547., 500., .98                                       # ic2'de reis'in yüzü ile altın yüz üst üste
def kam_ic(t):
    y = [(tKUZ-.1, KIC0), (tAT-.06, (1506, 490, 2.06), io), (tAT+.62, (1128, 548, 1.21), git), (tSON-.02, (1140, 548, 1.27), io), (tDIS, (960, 807, 26.), gir)]; x, y_, z = yol(t, y); a, b = el(t, 2.4, 33); return x+a/z, y_+b/z, z
def masal(t, k):
    K = MS.zemin((KOD[0]*.3+960+(t-tOD)*7, 540, 1.), t); K = (K[0].copy(), K[1].copy()); u = .12+.88*kis((t-tOD+.20)/1.0); km = (960., 540., 1.+.02*kis((t-tOD)/3)); MS.ciz(K, 'm_odysseus', km, u, x=ODX-150+150, y=ODY, sc=ODS, ortu=1); isikla(K, t, .5, -.6, guc=.6, altin=.8, cam=.8); return K
def ic(t):
    k = kam_ic(t); F = IC.ic(t, olay=[(tKUZ-3, 'biz'), (tAT+.10, 'reis'), (tAT+.80, 'biz')], ses=None, salla=0., isik=.86+1.2*float(sg(t, tSON, tDIS)), kam=k); X, Y, z = k; r = 190*z*S; q = np.exp(-(((xx-((1712-X)*z*S+W/2))/r)**2+((yy-((560-Y)*z*S+H/2))/(r*1.15))**2)); F = F*(1+(q*1.05*float(1-sg(t, tSON, tDIS)))[..., None]*np.array((.92, .98, 1.05), f32)); return F, k      # Odysseus'un yüzüne ışık
def kare(t):
    k = kam(t); F = None; po = float(sg(k[2], 1.9, 3.0)); g = float(sg(t, tKAR+.02, tKAR+.36)); g0 = float(sg(t, tBAS+.10, tBAS+.38))
    if t < tKAR+.38 and g0 > 0: K = cayir(t, k); isikla(K, t, kf(t, [(t4, -.5), (tKAR, .2)]), -.6, guc=.8, altin=.9, cam=.5); F = K[0]; F *= .0+1.*g0
    if g0 < 1:
        import s_L_hafiza as HF
        Z_ = HF.zemin((0, 0, 1.), t); F = Z_[0]*(1-g0)+(F if F is not None else 0)
    if g > 0: N = masal(t, k)[0]; F = N if F is None or g >= 1 else F*(1-g)+N*g
    kk = kam
    if t > tKUZ-.06: B, ki = ic(t) if t > tKUZ-.10 else (F, None); F = PUL.dok(F, B, t, tKUZ+.02, merkez=(1390, 620)); kk = kam_ic if t > tKUZ+1.2 else kam
    if t < t4+.3 and po > 0 or t > tKAR:                 # önde portre
        cik_ = float(gir(kis((t-tAT+.02)/.42))); zz = 200*k[2]
        if cik_ < 1 and (po > .01):
            K = (F, np.zeros((H, W, 3), f32)+np.array((0, .5, .5), f32)); kay = KAY if t < tON else 0.; b = O.gec(t, [(0, (0., 0.)), (tHIC, (-.2, -.9)), (tDEM-.05, (0., 0.))], .16, 0, .05) if t > tKAR else (0., 0.); om = O.zarf(t, tDEM+.04, .12, .18, .3) if t > tKAR else 0.
            px, py = (1225+kay-k[0])*k[2]+960, (1955-k[1])*k[2]+540; portre.sinon(K, px-760*cik_, py+260*cik_, zz, bakis=b, agiz=portre.soz_agzi(t, ['L03', 'L04'])*.7, omuz=om, gulus=.6*float(sg(t, tKUZ+.1, tKUZ+.4)), kirp=O.zarf(t, tKUZ-.30, .06, .02, .1), nefes=.5+.5*math.sin(t*1.6), a=po if t < tKAR+.5 else 1., golge=.5, gx=14, gy=10, gb=16); isikla(K, t, -.6, -.5, guc=.7, altin=.8, cam=.3); F = K[0]
    F = parla(F, .84, 16, .34); F = yolbul(F, kk, t, 30, .5); return O.ortu(F, float(sg(t, tDIS-.20, tDIS-.02)), (.93, .95, .97))

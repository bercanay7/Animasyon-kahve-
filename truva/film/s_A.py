"""A: atın içi, demir, "Duydun mu?"; kapağın aralığından dışarı; dört demirde dört geri sıçrama; üç yüz bize bakar; atın gözünün karanlığı."""
from motor import *
from zaman import A, hikaye, Z
from cerceve import genis
import cerceve, oyun as O, at_goz, s_A_soru as SORU
from at import at
import s_A_halk as HK, kass_oyna as KO
try: import ic2 as IC
except ImportError: import ic as IC
AD = '164v_z'
DEM = [d for d in Z['DEMIR'] if d < A('A04')]                                     # 1.62 + dört vuruş (bu sahnede donma yok: video zamanı = hikâye zamanı)
D0, D4 = DEM[0], DEM[1:5]; tBIZ = A('A01')-.12; tDIS = A('A02')-.06; tCEK = A('A02@çektiler'); tC2 = A('A03@çektiler'); tY1, tY2, tY3 = A('A04')-.30, A('A04@aptal')-.12, A('A04@mıydı')-.10; tAT = A('A05')-.16; tB = A('B01')-.5
tDURUS = D0-.72                                                                  # tekerlek durur; ilk demire kadar sessizlik (ses/miks.py bu adı okur)
OLAY = [(0, 'dinle'), (D0+.10, 'suclu'), (tBIZ, 'biz')]
# ---------- kameralar: içerisi (ic dünyası) ve baskı (164v birimi)
def kam_ic(t):
    x, y, z = yol(t, [(0, (960, 560, 1.10)), (tDURUS+.02, (960, 548, 1.02), io), (D0+.55, (985, 556, 1.10), io), (tBIZ+.55, (1080, 560, 1.22), io), (tDIS-.42, (1070, 575, 1.30), io), (tDIS+.02, (960, 807, 26.), gir)])
    a, b = el(t, 3.0, 1); s = O.sars(t, [(D0, 7.), (tDURUS, 9.)]); yur = 1-float(sg(t, tDURUS-.08, tDURUS+.08))                                     # at yürürken içerisi yalpalar, durunca öne savrulur
    return x+a/z+s[0]/z+yur*9*math.sin(t*4.1)/z, y+b/z+s[1]/z+yur*(7*abs(math.sin(t*8.2))-4)/z, z
CER = ((-170., -185.), (1234., 1592.))                                            # kadifenin dış köşeleri, baskı biriminde
KAR = (430, 944); tDUR = A('A03@durdu'); tIC = A('A03@içinden'); tDM = A('A03@demir'); ARA = (456, 942)                     # KAR: kapağın ortası (ses halkası), ARA: kapağın aralığı
def dx_(t): return 15*float(sg(t, tCEK-.02, tCEK+1.45))+22*float(sg(t, tC2-.02, tC2+1.35))                 # atın aldığı yol
def kam_dis(t):
    y = [(tDIS-.05, (*ARA, 26.)), (tDIS+.80, (500, 900, 2.65), cik), (tCEK-.10, (512, 890, 2.95), io), (tCEK+.40, (520, 900, 2.45), cik), (tDUR-.16, (505, 915, 2.55), io), (tDUR+.16, (440, 946, 5.6), git), (D4[0]-.05, (438, 946, 6.0), io)]
    for d, q in zip(D4, [(430, 930, 2.75), (500, 860, 1.46), (528, 735, .86), (528, 712, .52)]): y += [(d-.02, y[-1][1], io), (d+.17, q, cik)]
    y += [(tIC-.12, (528, 716, .57), io), (tIC+.42, (441, 942, 7.6), git), (tIC+1.42, (442, 941, 8.3), io), (tC2-.10, (436, 1216, 2.75), git), (tC2+.05, (437, 1216, 2.80), io), (tC2+.75, (447, 1214, 2.70), cik), (tY1-.02, (452, 1212, 2.80), io), (tY1, (552, 861, 9.5), kesme), (tY2-.02, (549, 857, 10.4), io), (tY2, (523, 757, 9.4), kesme), (tY3-.02, (526, 755, 10.1), io), (tY3, (861, 1023, 8.4), kesme), (tAT+.12, (865, 1019, 9.5), io)]      # soru: üç yüz, üç düz kesme, sözün vuruşunda
    x, y_, z = yol(t, y); a, b = el(t, 2.2, 5); s = O.sars(t, [(d, 15.) for d in D4]+[(tCEK, 13.), (tC2, 9.)]); w = float(sg(z, .8, 2.2))*(1-float(sg(x, 690, 800)))*(1-.75*O.zarf(t, tC2-.3, .2, 1.2, .2)); return x+dx_(t)*w+(a+s[0])/z, y_+(b+s[1])/z, z
def kam_at(t):
    x, y, z = yol(t, [(tAT+.08, (1736, 2396, 2.36)), (A('A05@Biliyorum')+.1, (1740, 2388, 2.72), io), (A('A05@oradaydım'), (1722, 2378, 3.5), io), (tB-.10, (1692.3, 2361.7, 105.), lambda u: git(u, 2.6))]); a, b = el(t, 1.6, 9); return x+a/z, y+b/z, z
def ic_kare(t):
    k = kam_ic(t); F = IC.ic(t, olay=OLAY, ses=D0, salla=1-.88*float(sg(t, tDURUS-.05, tDURUS+.15)), isik=kf(t, [(0, .35), (.7, 1.), (tDIS-.4, 1.), (tDIS, 2.2)]), karanlik=kf(t, [(0, .85), (.9, 0.)]), kam=k); F = yolbul(F, kam_ic, t, 30, .5)
    g = float(sg(t, tDIS-.17, tDIS-.01)); return O.ortu(F, g, (.93, .95, .97))
def bak_(t):
    """kim nereye bakar: önce duyarlar (ata), sonra çekerler (ileri); dört vuruşun her birinde birkaç baş daha ata döner, "çektiler"de hepsi önüne döner; sonda üçü bize"""
    def f(j, ad):
        k = (j*7) % 4; L = [(tDIS-1, HK.ATA if j < 12 else None or HK.ATA), (tCEK+.05+.03*(j % 5), HK.ILERI)]
        L += [(D4[k]+.10, HK.ATA), (tC2+.02*(j % 6), HK.ILERI if j < 20 else (-.4, .1)), (tY1-.10, HK.BIZ)]; return O.gec(t, L, .16, .05, .06)
    return f
def dis_kare(t):
    k = kam_dis(t); K = genis(AD, k); x, y, z = k; vu = max([math.exp(-7*(t-d)) for d in D4 if t >= d] or [0.])
    sar = max(float(sg(t, tCEK+.05, tCEK+.30))*(1-float(sg(t, tDUR-.05, tDUR+.05))), float(sg(t, tC2+.05, tC2+.30))*(1-float(sg(t, tY1-.12, tY1)))); cek = max(O.zarf(t, tCEK-.04, .16, 1.0, .5), O.zarf(t, tC2-.04, .16, .9, .5))
    gk = O.zarf(t, tDM-.06, .16, .62, .16); ack = KO.AR*(.55+.45*float(1-sg(t, tDIS+.5, tDIS+1.)))+.16*vu+.38*O.zarf(t, tDM-.16, .20, .60, .22)
    yer = HK.halk(K, k, t, dx_(t), bak_(t), sar, cek, ac=ack, salla=-.014*O.zarf(t, tCEK-.05, .08, .1, .5)-.012*O.zarf(t, tC2-.05, .08, .1, .5)+.016*O.zarf(t, tDUR, .05, .03, .4), at_bas=.05*O.zarf(t, tDUR, .06, .05, .5)-.03*vu, at_bak=(.1, .7) if D4[1] < t < tC2 else None,
            kirp=max(O.kirpma(t, 3), .0) if t < tY1-.2 else O.zarf(t, tY1+.02, .05, .02, .08)*.0, serit=0., tek={'c_priamos': dict(bakis=O.gec(t, [(0, (-.5, .1)), (tY3+.10, HK.BIZ)], .16, .05, .06))})
    if gk > .01: HK.aralik_goz(K, k, yer, bakis=O.gec(t, [(0, (.55, .1)), (tDM+.22, (-.08, .08))], .12, 0, .05), kirp=O.zarf(t, tDM+.50, .05, .02, .08), a=min(1., gk*2), gir=gk)
    F, E = K; lx = kf(t, [(tDIS, -.6), (tCEK, .3), (D4[0], -.5), (D4[3], .5), (tC2, -.2), (tY1, .3), (tY3, -.3)])
    vurus_ = max([math.exp(-5.5*(t-d)) for d in D4 if t >= d] or [0.]); isikla(K, t, lx, -.45, guc=.95+.55*vurus_, altin=1.0, cam=.7)
    for tt in (tCEK, tC2): O.toz(F, k, 321+dx_(t), 1405, t, tt, guc=.5) if tt <= t < tt+1.8 else None; O.toz(F, k, 521+dx_(t), 1212, t, tt, guc=.35) if tt <= t < tt+1.8 else None
    for d in D4: O.halka(K, k, KAR[0]+dx_(t), KAR[1], t, d, hiz=900, en=60, bukme=5, altin=2.4, omur=1.0, sik=2) if d <= t < d+1. else None
    F = K[0]*(1+.05*vurus_); F = parla(F, .84, 16, .35)
    if z < 2.2:                                      # çerçeveli geniş plan: oda baştan beri karanlık, ışık yalnız levhada
        e_ = 34/2.383*z*S; (ax, ay), (bx, by) = [((q[0]-x)*z*S+W/2, (q[1]-y)*z*S+H/2) for q in CER]; ic_ = np.clip(np.minimum(np.minimum(xx-ax, bx-xx), np.minimum(yy-ay, by-yy))/max(1., e_)+.5, 0, 1); hz = np.exp(-(((uu)/.95)**2+((vv)/1.3)**2)); F *= (ic_+(1-ic_)*.16*hz)[..., None]
    if z > 4: F = odak(F, 0, 0, .55, 5., float(sg(z, 4, 8)))
    F = yolbul(F, kam_dis, t, 30, .5); g = 1-float(sg(t, tDIS-.02, tDIS+.30)); return O.ortu(F, g, (.93, .95, .97))
def at_kare(t):
    k = kam_at(t); K = levha('levha').ciz(k); u = O.vur(t, A('A05@Biliyorum')-.02, .16, 0, .06); b = tuple(p+(q-p)*kis(u, -.1, 1.1) for p, q in zip(at_goz.SAG, at_goz.BIZ)); kp = O.zarf(t, A('A05@Biliyorum')-.30, .08, .02, .12)*.9
    at(K, k, bakis=b, kirp=kp, bas=.045*u-.035, ard=True, t=t); F, E = K; isikla(K, t, kf(t, [(tAT, .8), (tB, -.3)]), -.4, guc=.9, altin=1., cam=.55); F = parla(F, .88, 14, .30); F = odak(F, 0, 0, .7, 5., float(sg(k[2], 3, 4.5))*(1-float(sg(k[2], 9, 16)))); F = yolbul(F, kam_at, t, 30, .5)
    return F*(1-float(sg(t, tB-.34, tB-.12)))
def kare(t, don=None):
    if t < tDIS: F = ic_kare(t); r = 1.
    elif t < tY1: F = dis_kare(t)
    elif t < tAT+.09: i = int(t >= tY2)+int(t >= tY3); F = SORU.soru(i, t, (tY1, tY2, tY3)[i], (tY2, tY3, tAT+.09)[i])      # "Truvalılar aptal mıydı?": üç yüz bize bakar
    else: F = at_kare(t)
    return bitir(F, int(t*30), ken=1.)

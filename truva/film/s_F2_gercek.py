"""F2, gerçek yarı (F10-F13): bir damla altın bütün şehri ağlatır.
  gözyaşı   babanın altın yüzü gözden açılır, altından gencin mine yüzü çıkar; "Ağladı": göz kırpar, damla süzülür, çeneden kopar
  damla     (s_F2_damla) mine damlasının içinde az önce gülen üç yüz baş aşağı; "şimdi"de damla halka olup açılır, aynı üç yüz ağlıyor
  eller     (s_F2_eller) kralın eli "çözün" der, bekçi ucu çeker, düğüm açılır, ip düşer
  ikili     (s_F2_sarilma) kral çenesini kaldırır, "Artık"ta asasını bırakır, sarılır. DONMA 2: taç ve gözyaşı havada
  yer, boyun (s_F2_dugum) taç otlarda, ip sürünüp gider, atın boynunda düğüm olur. Son kare düğümdür
Planlar arası düz kesme. Ses bu dosyadaki sabitleri adıyla okur: tDM tVR tCZ tAR tBZ tCM tSI_ tTAC."""
from motor import *
from zaman import A, Z, DURMA
import oyun as O, portre as P, s_F2_masal as MS, s_F2_damla as DA, s_F2_eller as EL, s_F2_sarilma as SA, s_F2_dugum as DU
# ---------- anlar
tAG, tBI, tAL, tSI, tAC, tKR, tEL, tCZ = A('F10'), A('F11'), A('F11@alay'), A('F11@şimdi'), A('F11@acıyordu'), A('F11@Kral'), A('F11@ellerini'), A('F11@çözdürdü'); eCZ = A('F11$')
tKI, tOL, tON, tUN, tAR, tBZ = A('F12'), A('F12@ol'), A('F12@onları'), A('F12@unut'), A('F12@Artık'), A('F12@bizdensin'); eBZ = A('F12$'); tDN = DURMA[1][0]
tAY, tAD, tE2, tKM, tCM = A('F13'), A('F13@adamın'), A('F13@ellerini'), A('F13@kim'), A('F13@çözmez'); eCM = A('F13$'); tSN = Z['SAHNE']['G']
tDM, tVR = DA.tDM, DA.tVR                             # damla çeneden kopar; açılır
tEC = tKR-.13                                         # üç yüzden ellere kesme
tKP = eCZ+.24                                         # ellerden krala kesme
tCT, tIN, tKES = SA.tCT, SA.tIN, SA.tKES              # sarılmaya kesme, kolun inişi, yere kesme
tTAC, tKA, tBO, tSI_ = DU.tTAC, DU.tKA, DU.tBO, DU.tSI_      # taç otlara düşer, ip kaçar, boyna kesme, düğüm sıkılır
# ---------- 1. gözyaşı (karanlık minede portre)
PX, PY, PB = 960., 600., 980.
bas_ = lambda t: O.gec(t, [(0, .22), (tAG-.06, .52), (tDM-.15, .62)], .5, 0, .06); nef = lambda t: .5+.5*math.sin(t*2.3)
def yas_(t): return .10*float(sg(t, tAG-.80, tAG-.12))+.90*kis((t-tAG-.04)/(tDM-tAG-.04))**1.45
def omz(t): return .55*O.zarf(t, tAG+.26, .10, .04, .34)+.42*O.zarf(t, tAG+.92, .10, .04, .34)+.3*O.zarf(t, tAG+1.42, .08, .04, .3)      # iç çekişler
def aglayan(K, t, kay=0., maske=None, **k):
    kp = max(1-float(sg(t, tAG-.74, tAG-.46)), O.zarf(t, tAG-.09, .08, .05, .13), .9*O.zarf(t, tAG+.86, .09, .10, .2), .20); by = O.gec(t, [(0, .8), (tAG-.60, .35), (tAG+.02, .95)], .2, 0, .05)
    ag = .05+.10*O.zarf(t, tAG+.24, .10, .05, .4)+.12*O.zarf(t, tAG+.90, .10, .05, .4)+.012*math.sin(t*31)*(t > tAG); ys_ = yas_(t); f0 = P.yuz_sinon((-.32, by), min(1, kp), ag, min(ys_, .0999), 0., 1.)
    def f(R, E, p, k_):
        f0(R, E, p, k_)
        if ys_ > .10: P.damla(R, E, p, k_, P.SINON['yol'], (ys_-.10)/.90, 2.9 if t < tDM else 1.1)          # damla koptuktan sonra çenede yalnız izi kalır
    b, n, o = bas_(t), nef(t), omz(t); return P._kur(K, 'sinon', [('p_sinon_govde', None, (1256, 2008-6*o-1.7*n), 0., {}), P._bas('sinon', 'p_sinon_bas', f, b+.10*o, n, None)], PX, PY-kay, PB, None, 0., False, dict(maske=maske, **k))
_g = P.yeri('sinon', 'goz', PX, PY, PB, bas=.22, nefes=.5); MS.GOZ[:] = [MS.EX-960+_g[0]-2, MS.EY-540+_g[1]+16]; MS.ALT = lambda K, kam, t: aglayan(K, t, maske=MS.yuz_acik(t, kam) if t < MS.tDOK+.1 else None)
def cene(t): x, y, k = P.yeri('sinon', (1207.6, 2005.2), PX, PY, PB, bas=bas_(t)+.10*omz(t), nefes=nef(t)); return x, y
DA.CENE = cene
def aglayan_kare(t, kay): K = MS.zemin((MS.EX, MS.EY, 1.), t); aglayan(K, t, kay); return isikla(K, t, -.2, -.6, guc=.6, altin=.8, cam=.8)[0]
# ---------- kare
def kare_f(t, don=None):
    if t < tVR: return DA.dusus(t, aglayan_kare)
    if t < tEC: return DA.acilis(t)
    if t < tKP: return EL.eller_plan(t)
    if t < tKES: return SA.kare_s(t, don)
    return DU.kare_d(t)
don_yuz = SA.don_yuz

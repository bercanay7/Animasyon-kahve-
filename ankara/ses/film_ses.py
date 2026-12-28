"""Filmin müziği ve sesleri: ANKARA_KAYIT=KLASOR python film_ses.py vo.wav cikti.wav
Oyun: örtülen her kardeşle bir çalgı susar (İsa zurna, Süleyman çift tel, Musa ney); ezgi yine güzeldir, eksik olduğu söylenmez. Örtülerin hepsinde aynı altı nota çalar (ortu). Son cümlede ezginin son notası çalınmaz."""
import sys, os, importlib; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from calgi import *; import film, s_a, s_b, s_c, s_cd, s_d, s_e1, s_e, s_f, s_g, s_h, s_i, s_j, s_k, s_l, s_m, s_n, s_o; from saat import Z, kel, SOZ, SON
T = SON['t']; kur(T); z = lambda i: Z[i][0]; y = lambda i: Z[i][1]; Q = .235
OL = {m: sorted(importlib.import_module(m).olay()) for m in 's_b s_cd s_e1 s_e s_f s_g s_h s_i s_j s_k s_l s_m s_n s_o'.split()}; an = lambda m, ad, i=0: [o[0] for o in OL[m] if o[1] == ad][i]
def fis(t0, s=.6, g=.2, p=0., a=600, b=5000, us=1.4): m = int(s*SR); u = np.linspace(0, 1, m); ef(bant(rg.normal(0, 1, m), a, b)*np.sin(np.pi*u)**us/2.6, t0, g, p, .2)
def su_(t0, g=.5, p=0.): m = int(.7*SR); ef(bant(rg.normal(0, 1, m), 350, 6000)*np.exp(-np.linspace(0, 6, m)), t0, g*.6, p, .3); [damla(t0+.05+.05*i, g*.3, p+rg.uniform(-.3, .3), rg.uniform(500, 1500), .16) for i in range(9)]
def deniz_(t0, s, g=.3): [dalga(t0+i*2.4, 4.0, g*(.85+.15*(i % 2)), .6) for i in range(max(1, int(s/2.4)))]
def metal(t0, g=.2, p=0., f=1., k=3.2): m = int(1.6*SR); u = np.arange(m)/SR; ef(sum(np.sin(2*np.pi*q*f*u+i)*w*np.exp(-u*k*(1+.4*i)) for i, (q, w) in enumerate(((1840, 1), (2990, .7), (4720, .5))))*np.minimum(1, u/.004)*.4, t0, g, p, .5)
def vrak(t0, g=.3, p=0.): m = int(.34*SR); u = np.arange(m)/SR; ef(sum(np.sin(2*np.pi*f*u)*w for f, w in ((310, 1), (620, .8), (1240, .5)))*(.5+.5*np.sign(np.sin(2*np.pi*58*u)))*np.sin(np.pi*u/.34)**.6/2.2, t0, g, p, .2)
def gicir(t0, s=.4, g=.12, p=0., f=240): m = int(s*SR); u = np.arange(m)/SR; e = np.sin(np.pi*u/s); ph = 2*np.pi*np.cumsum(f*(1+.25*e+.03*np.sign(np.sin(2*np.pi*31*u))))/SR; ef(bant(np.sign(np.sin(ph))*(.5+.5*rg.random(m)), 300, 3200)*e/2.5, t0, g, p, .2)
def ters(n, t0, g=.2, p=0., s=.5): x = tel(n, s, .8)[::-1]; koy(x*np.linspace(0, 1, len(x)), t0, g, p, .3)
def adim_s(t0, s, g=.08, d=.34, p0=0., p1=0.): [cirp(t0+i*d, g*(1 if i % 2 else .8), p0+(p1-p0)*i*d/max(s, .1)) for i in range(max(1, int(s/d)))]
def kosu(t0, s, g=.16, p0=0., p1=0., h=.10): nal(t0, s, h, g, p0, p1); nal(t0+.07, s, h*1.07, g*.7, p0, p1)
def carp(t0, g=.6): davul(t0, .55*g, 0, 60, .7); gumbur(t0, .30*g); [metal(t0+.02+.05*i, .10*g, .4*(-1)**i, 1+.13*i, 5) for i in range(3)]; cirp(t0, .3*g)
ORT = (('E4', 0), ('G4', 1), ('A4', 2), ('C5', 3), ('B4-', 4.5), ('A4', 6))
def ortu(t0, d=.52, g=.22, sis=1., pes=1.):
    """Örtü: her kardeşte aynı altı nota. Güzel, yumuşak, kapanan."""
    dem(('A2', 'E3', 'A3'), t0-.3, 9*d+1.6, .12*pes, .3, .35); lir([(n, .11*i) for i, n in enumerate(('A2', 'E3', 'A3', 'C4', 'E4', 'A4'))], t0-.25, 1., .15*g/.22, 0); [(kopuz(n, t0+b*d, g, .1, 2.6, .5, False), cin(okt(n, 1), t0+b*d+.02, .035*sis, 3., -.25)) for n, b in ORT]; akor(('F2', 'C3', 'A3', 'C4'), t0+3*d, .13*g/.22, .05); akor(('A2', 'E3', 'A3', 'C#4', 'E4'), t0+6*d, .18*g/.22, .05); [cin(rg.choice(['E6', 'A5', 'C6', 'B5-', 'D6']), t0+.4+i*.3, .012*sis, 1.5, rg.uniform(-.7, .7)) for i in range(int(8*d/.3))]
KARD = dict(sul=('A3', 'A3', 'E3'), isa=('E4', 'D4', 'E4'), musa=('C4', 'B3-', 'C4'), meh=('A4', 'G4', 'A4'), mus=('E5', 'F#5', 'D5'), yak=('G4', 'A4', 'C5'))
def kardes(k, t0, q=.26, g=.2, p=0., cal='kopuz'):
    for i, n in enumerate(KARD[k]): (zurna(n, t0+i*q, q*.95, g*.17, p) if cal == 'zurna' else ney(n, t0+i*q, q*1.3+.3*(i == 2), g*.4, p) if cal == 'ney' else cin(n, t0+i*q, g*.25, 2.4, p) if cal == 'cin' else kopuz(n, t0+i*q, g, p, 1.6, .8, cal != 'tek'))
def hesap(t0, q=.21, n=8, g=.16):
    """Konstantinopolis'in hesabı: iki kefe."""
    [(kopuz(('A3', 'E3', 'B3-', 'E3', 'C4', 'E3', 'B3-', 'E3')[i % 8], t0+i*q, g, -.5+1.*(i % 2), .5, .85, False), def_(t0+i*q, g*.6, i % 2, -.5+1.*(i % 2))) for i in range(n)]
def gerilim(t0, q, n, g=.13): [kopuz(('A2', 'A2', 'B2-', 'A2', 'C3', 'B2-')[i % 6], t0+i*q, g, -.2+.1*(i % 5), .7, .75, False) for i in range(n)]
def fx(m, t, ad, g=.5, s=.8):
    """olay() listesindeki adın sesi. Müzikle birlikte yazılanlar burada boş geçilir."""
    a = ad.lower(); v = lambda *k: any(q in a for q in k); p = float(np.clip(.35*np.sin(t*2.3), -.6, .6))
    if v('sus', 'sofra', 'kamera', 'davul', 'dönüş', 'geri_sar', 'boru_kisa', 'dort_kabar', 'kurbaga', 'safak', 'nal davula'): return
    if v('demir', 'metal'): metal(t, .14*g, p, .5, 5); return
    if v('iğne hiç', 'igne_dizi', 'igne_iplik', 'igne_hizli', 'iğne diker', 'keski'): d = .16 if v('hiç', 'dizi') else .10 if v('hizli') else .22; [dikis_s(t+i*d, .15*g+.03, p) for i in range(max(1, int(s/d)))]; return
    if v('igne', 'dikiş atar'): dikis_s(t, .30*g+.06, p); (cirp(t+.05, .2*g, p) if v('atar') else None); return
    if v('uzaklaşır', 'at_kos_uzak'): nal(t, s, .12, .13*g, .2, .95); return
    if v('at_kos', 'nal_kosu', 'süvari', 'sürüsü tırıs', 'ordu_yuru'): kosu(t, s, .22*g, -.5*np.sign(p), .5*np.sign(p)); return
    if v('nal_uzak'): nal(t, s, .20, .13*g, -.8, -.3); return
    if v('nal_yavas', 'at tırıs', 'at adımı', 'yuruyus', 'tahtirevan'): (nal(t, s, .27, .17*g, -.2, .2), [gicir(t+.4+i*1.3, .4, .06*g, .2, 200) for i in range(int(s/1.3))] if v('tahtırevan', 'tahtirevan') else None); return
    if v('durur', 'dur_at'): [nal(t, .4, .16, .2*g)]; fil('soluk', t+.25, .10*g, p, 2.1); return
    if v('at soluğu', 'at içer'): fil('soluk', t, .16*g, .3, 2.0); (akinti(t, s, .07*g, 400, 1800) if v('içer') else None); return
    if v('ayak_kosu', 'koşan', 'ayak tıkırtısı', 'ağır adım', 'adim'): adim_s(t, s, .16*g, .19 if v('kos', 'koş') else .42, -.3, .3); return
    if v('kalabalik', 'sevinir', 'kahkaha'): [fis(t+rg.random()*s*.8, .3, .09*g, rg.uniform(-.7, .7), 250, 1400) for i in range(int(7*s))]; return
    if v('nehir', 'dere', 'hamam'): akinti(t, s, .20*g, 220, 1300); ([damla(t+.7+i*1.1, .10*g, rg.uniform(-.6, .6), rg.uniform(500, 1100), .25) for i in range(int(s/1.1))] if v('hamam') else None); return
    if v('deniz'): deniz_(t, s, .42*g); return
    if v('kayik'): [fis(t+i*.9, .6, .16*g, .4*(-1)**i, 250, 1600) for i in range(int(s/.9))]; return
    if v('yagmur'): yagmur_s(t, s, .12*g); return
    if v('su_sicrat', 'su çarpar'): su_(t, .75*g, p); return
    if v('damla'): damla(t, .45*g, p, 620, .3); return
    if v('yudum'): [damla(t+.2+.22*i, .16*g, 0, 300+40*i, .14, .15) for i in range(3)]; return
    if v('kar rüzgârı'): ruzgar(t, s, .32*g, 500, 2600); return
    if v('ruzgar_bez', 'geniş nefes', 'bez_kabar', 'şehir nefes'): bez_s(t, max(1.2, s), .75*g, 0, 90, 1900); ruzgar(t, s+.6, .22*g, 160, 1000); return
    if v('rüzgâr', 'ruzgar', 'esinti', 'yel', 'gece') and not v('yelken', 'yele'): ruzgar(t, s, .28*g, 180, 1100); return
    if v('ates_catir', 'alev'): (supur(t, .9, .4*g, 160, 2600), None) if v('alev') else None; catir(t, s, .24*g); return
    if v('carpisma'): carp(t, g*1.1); return
    if v('camur'): m_ = int(.9*SR); u = np.linspace(0, 1, m_); ef(bant(rg.normal(0, 1, m_), 70, 520)*np.sin(np.pi*u**.4)**1.2*(.6+.4*np.sin(2*np.pi*7*u)), t, .8*g, 0, .15); davul(t+.05, .4*g, 0, 44); return
    if v('yırtılır'): yirt_s(t, max(.5, s), .45*g, p); return
    if v('kopar'): yirt_s(t, .25, .4*g, p); kopuz('A2', t, .3*g, 0, 1.2, .95, False); [cirp(t+.06*i, .16*g, -.5+.25*i) for i in range(5)]; return
    if v('ip_gerilir', 'ip gerilir', 'gıcır', 'gicir'): gicir(t, s, .20*g, p, 210); return
    if v('ip_ceker', 'ip_coz', 'ip_duser', 'ip akar', 'iplik akar', 'dugum_cozulur'): fis(t, max(.25, s*.6), .26*g, p, 1300, 7000); (cirp(t, .22*g, p) if v('ceker', 'dugum') else None); return
    if v('ok uçar'): supur(t, .7, .28*g, 900, 5200, 1); return
    if v('ok_sap', 'ok sap', 'mızraklar', 'mızrak', 'sirik'): cirp(t, .5*g, p); davul(t, .28*g, p, 88, .4); ([cirp(t+.06*i, .24*g, (-1)**i*(.7-.05*i)) for i in range(int(s/.09))] if s > .9 else None); return
    if v('akçe duvarı'): [metal(t+rg.random()*s, .07*g, rg.uniform(-.7, .7), rg.uniform(.8, 1.7), 7) for i in range(46)]; gumbur(t+.2, .5*g); return
    if v('akçe yağar'): [metal(t+rg.random()*s, .06*g, rg.uniform(-.6, .6), rg.uniform(.9, 1.8), 8) for i in range(18)]; return
    if v('akçe'): metal(t, .11*g, p, 1.35, 6); return
    if v('kese'): cirp(t, .4*g, p); [metal(t+.03*i, .05*g, p, 1+.1*i, 8) for i in range(5)]; return
    if v('tabak', 'kapak', 'sahan'): metal(t, .09*g, p, .62 if v('kapak') else .8+.06*(int(t*10) % 6), 6); cirp(t, .12*g, p); return
    if v('zincir', 'terazi', 'kefe iner'): [metal(t+.07*i, .05*g, p, .7+.05*i, 6) for i in range(5)]; gicir(t, .3, .06*g, p, 330); return
    if v('ağırlık'): davul(t, .5*g, p, 60, .6); metal(t, .08*g, p, .5, 5); return
    if v('kâğıt', 'kagit', 'sayfa', 'keten açılır', 'bez katlanır', 'kumaş katlanır'): bez_s(t, max(.4, s), .30*g, p, 700, 5200); cirp(t+max(.3, s*.6), .16*g, p); return
    if v('kamış', 'murekkep'): [cizik(t+.17*i, .13, .10*g, p) for i in range(int(s/.17))]; return
    if v('muhur', 'mühür'): davul(t, .7*g, 0, 70, .5); cirp(t, .4*g); return
    if v('yolma'): yirt_s(t, .22, .35*g, p); return
    if v('titreme'): [def_(t+.085*i, .10*g*(1+.4*np.sin(i)), 1, .3) for i in range(int(s/.085))]; return
    if v('cigneme'): [cirp(t+.24*i, .14*g, .1) for i in range(int(s/.24))]; return
    if v('fener söner', 'kandil söner'): fis(t, .35, .24*g, p, 500, 2600, .8); return
    if v('kandil yanar'): fis(t, .5, .12*g, p, 1200, 6000); return
    if v('kuş'): [(lambda q: ef(np.sin(2*np.pi*np.cumsum(np.linspace(2600+300*(i % 3), 3300, q))/SR)*np.sin(np.pi*np.linspace(0, 1, q)), t+.2+i*.42+.1*(i % 2), .025*g*2, .5, .4))(int(.11*SR)) for i in range(int(s/.42))]; return
    if v('kervan çanı'): [cin(('A4', 'E5')[i % 2], t+i*.62, .05*g*(1-.6*i*.62/s), 2., .2+.7*i*.62/s) for i in range(int(s/.62))]; return
    if v('coker'): bez_s(t, .8, .5*g, p, 90, 1100); gumbur(t+.25, .30*g, 1.4); return
    if v('yama', 'küçük taht', 'kuşak yast', 'kitap', 'taht iner', 'oturur', 'taht', 'kumas_konar', 'tas ', 'dusus', 'sancak', 'kapı bezi kap', 'sicrama', 'bag'): cirp(t, .42*g, p); (davul(t, .32*g, p, 70, .5) if v('taht iner', 'boğuk', 'kitap', 'dusus') or a == 'taht' else None); return
    if v('sırma', 'sirma', 'yele'): [cin(rg.choice(['A5', 'E6', 'B5-', 'D6']), t+.05*i, .02*g, .9, p) for i in range(5)]; return
    if v('boya'): bez_s(t, s, .5*g, 0, 90, 900); akinti(t, s, .10*g, 160, 700); return
    if v('tomurcuk'): [(cirp(t+rg.random()*s, .07*g, rg.uniform(-.8, .8)), cin(rg.choice(['E6', 'A5', 'C6', 'D6']), t+rg.random()*s, .012, 1.2, rg.uniform(-.7, .7))) for i in range(22)]; return
    BOS.add(ad) if not v('bez', 'kumas', 'kumaş', 'perde', 'cadir', 'yelken', 'kilim', 'kapi', 'parçalar', 'doğrulur', 'kapı', 'ortu', 'kes') else None
    bez_s(t, max(.5, min(1.8, s)), .46*g, p, 140, 2600); (cirp(t+max(.35, min(1.4, s*.8)), .22*g, p) if v('iner', 'duser', 'atil') else None)
BOS = set(); [fx(m, *o) for m, L in OL.items() for o in L]
# --- A, C, D03, E03-E05 (pilottan) ---
# A01: tepe, iğneden mızraklar halka olur
dem(('A2', 'E3'), .1, 6.6, .10, .2, .2); ruzgar(0, 6.4, .16, 200, 1100); bez_s(.3, 2.2, .16, -.3); bez_s(3.0, 2.4, .16, .3); ney('E4', .5, 1.5, .08, .1, 'D4'); ney('D4', 2.05, .5, .07); ney('C4', 2.6, .5, .07); ney('B3-', 3.15, 1.2, .08); a, b = Z['A01']
for i in range(30): u = i/29; t = 1.5+(kel('A01', 'esir')-1.5)*u**.85; cirp(t, .10+.08*u, (-1)**i*(.8-.7*u)); (cin(('A5', 'B5-', 'D6', 'E6')[i % 4], t+.02, .012, .7, (-1)**i*.6) if i % 2 else None)
[(cirp(t, .34, p), supur(t-.06, .34, .16, 500, 5200, -1 if p > 0 else 1), davul(t+.02, .20, p, 62, .5)) for t, p in ((.52, .6), (.94, -.6), (1.24, .75), (1.44, -.75))]; davul(kel('A01', 'esir')-.02, .75); gumbur(kel('A01', 'esir')-.02, .35); kopuz('A2', kel('A01', 'esir'), .34, 0, 2.6)
# A02: yırtılır, düşer; karanlık otağ
T2 = s_a.T_a2(); [yirt_s(T2+.05+i*.30, .75, .30-.03*i, (-.6, .5, -.2, .7)[i]) for i in range(4)]; [yirt_s(kel('A02', 'toprakları')-.1+i*.35, .5, .16, .6*(-1)**i) for i in range(4)]; dem(('A1', 'E2', 'B2-'), T2, 4.2, .14, .2, .2)
to = kel('A02', 'Osmanlı')-.1; [(bez_s(to+.15*i, .9, .24, (-.7, .6, -.2, .3, 0)[i], 120, 1500), davul(to+.75+.16*i, .30, (-.6, .5, -.2, .3, 0)[i], 48)) for i in range(5)]; dem(('A2', 'E3', 'A3'), kel('A02', 'Geride')-.4, 3.8, .10, .3, .3)
[kopuz(n, kel('A02', 'kardeşler')-.2+.22*i, .2, -.6+.4*i, 2.2) for i, n in enumerate(('A3', 'C4', 'D4', 'E4'))]; kopuz('A2', kel('A02', 'tek'), .32, 0, 3.); cin('E5', kel('A02', 'tek')+.02, .05, 3.5); ney('E4', kel('A02', 'tek')+.3, 1.3, .07, .2, 'F#4')
# A03: otağ perde gibi iner, sabah; ezgi başlar
T3, T4 = s_a.T_a3(), s_a.T_a4(); bez_s(T3-.05, 1.3, .55, 0, 120, 2600); supur(T3, 1.1, .22, 300, 3000, 1); cirp(T3+.95, .3); davul(T3+.98, .5); t = T3+1.0; ezgi(t, Q, 0, 3, .24, .1); usul(t, Q, 3, .28); dem(('A2', 'E3'), t, 3.6, .10, .1, .2)
supur(T4+.1, 1.2, .3, 400, 5200); [cin(n, T4+.75+i*.07, .035, 2.4, -.4+.2*i) for i, n in enumerate(('A4', 'E5', 'A5', 'B5', 'E6'))]
# A04: dört kardeş, dört ayrı ses
a, b = Z['A04']; q = .26; [[kopuz(n, a+.5+(j*4+i)*q*1.25, .20, -.6+.4*j, 1.1, .8, False) for i, n in enumerate(P)] for j, P in enumerate((('A3', 'A3', 'E3'), ('E4', 'D4', 'E4'), ('C4', 'B3-', 'C4'), ('A4', 'G4', 'A4')))]; [def_(a+.5+i*q*2.5, .16, i % 2) for i in range(6)]
k = kel('A04', 'Kaça'); [kopuz(n, k+.55+i*.10, .24, 0, .6, .85, False) for i, n in enumerate(('E4', 'B3-', 'A3'))]; def_(k+.95, .34)
# A05: sayfa, iğne; ad
T5, TA = s_a.T_a5(), s_a.T_ad(); bez_s(T5, 1.6, .26, 0, 200, 3000); dem(('A2', 'E3'), T5+.4, 6.4, .07, .2, .3); t = T5+1.2; e = kel('A05', 'Tuhafına')
while t < e+.05: dikis_s(t, .11, -.4); t += .27
t = kel('A05', 'Tuhafına')+.45
while t < kel('A05', 'sor')+.35: dikis_s(t, .13, -.35); t += .13
ezgi(T5+1.0, .29, 3, 6, .15, .15, 0, 'ney' if False else 'kopuz')
[dikis_s(TA+i*.095, .11, -.3+.6*(i % 12)/12) for i in range(24)]; te = ezgi(TA+.05, .20, 0, 2, .30, .1); ezgi(TA+.05, .20, 0, 2, .030, -.2, 1, 'zurna'); usul(TA+.05, .20, 2, .42); davul(TA+.05, .6); davul(TA+1.05, .5)
# C01: fırtına
Tc, tk, ty = s_c.T_c1(), s_c.t_cak(), s_c.t_yak(); bez_s(Tc-.05, 1.3, .5, 0, 120, 2600); yagmur_s(Tc+.5, s_c.T_c2()-Tc+.2, .20); ruzgar(Tc+.3, 6.5, .30, 160, 900); supur(Tc+.6, 1.6, .20, 900, 6500, -1); gok_s(tk, 1.0); gumbur(tk+.02, .6); kopuz('A2', tk+.02, .36, 0, 2.4); nal(tk+.62, 1.0, .15, .16, .1, -.2); dem(('A1', 'E2', 'B2-'), tk, 3.0, .16, .05, .2); fil('soluk', tk+.12, .16, .1, 1.9)                               # atın soluğu: aynı kayıt, hızlandırılmış
gok_s(ty+.5, .30); [davul(ty+.25+i*.42, .30, 0, 46) for i in range(4)]; yu = s_c.t_yum(); ney('E4', yu+.1, 1.4, .10, .1, 'F#4'); kopuz('A3', yu+.25, .22); kopuz('E4', yu+.40, .20); dem(('A2', 'C#3', 'E3'), yu+.1, 2.4, .10, .2, .3)
# C02: otağ, öfke, kavuklar
T2_ = s_c.T_c2(); cirp(T2_+.55, .35); davul(T2_+.55, .4); ezgi(T2_+.6, .24, 0, 1, .18); ko = kel('C02', 'öfkelendi')
[davul(ko+.1+i*.40-.013*i*i*.5, .16+.028*i, 0, 44) for i in range(9)]; dem(('A1', 'B1-'), ko, 5.6, .17, .3, .1); bez_s(kel('C02', 'bir sürü')-.3, 1.7, .20, .1, 700, 5200); cizik(kel('C02', 'bir sürü')+.4, .5, .10)
for i, j in enumerate((0, 1, 2, 3, 4)): t = kel('C02', 'korkudan')-.1+.16*j; [kopuz(n, t+.05*m, .13, .1+.18*j, .5, .85, False) for m, n in enumerate((('E4', 'C4', 'A3'), ('D4', 'B3-', 'G3'), ('F#4', 'D4', 'B3-'), ('C4', 'A3', 'F#3'), ('E4', 'C4', 'E3'))[j])]; cirp(t+.2, .16, .1+.18*j)
supur(kel('C02', 'Nedimini')-.15, .5, .14, 500, 3000, -1); V = s_c.vurus(0); [(davul(v, .50 if i != 2 else .72, .15, 66, .7), def_(v+.004, .3, 0, .15)) for i, v in enumerate(V)]
# C03: söz ve davul; hayal yürüyüşü
[kopuz(n, z('C03')+.9+i*.5, .10, -.3, .8, .7, False) for i, n in enumerate(('A2', 'A2', 'B2-', 'A2', 'C3', 'B2-'))]; Th, Ts = s_c.T_h(), s_c.T_hs(); bez_s(Th, .9, .4, 0, 150, 2600); q = .19; n_ = int((Ts-Th-.5)/(5*q))+1; usul(Th+.55, q, n_, .24, .4); ezgi(Th+.55, q, 0, n_, .032, .2, 1, 'zurna'); ezgi(Th+.55, q, 0, n_, .16); nal(Th+.4, Ts-Th, .19, .09, -.1, .2); dem(('A2', 'E3'), Th+.3, Ts-Th, .06); ruzgar(Th+.2, 3.4, .10, 300, 1600)
bez_s(Ts, .8, .35, 0, 150, 2600); g = s_c.t_guler(); [kopuz(n, g+.1+.11*i, .22, 0, .8) for i, n in enumerate(('A3', 'C4', 'E4', 'A4'))]; [cirp(g+.35+.09*j, .12, .1+.18*j) for j in range(5)]; def_(g+.6, .4)
# D03: örtünün altındaki koz
Tk, TH, TA_ = s_d.T_k(), s_d.T_hi(), s_d.T_ka(); bez_s(Tk, 1.1, .45, 0, 130, 2600); dem(('A1', 'E2'), Tk+.6, TH-Tk, .13, .3, .1); [fil('soluk', Tk+1.0+i*1.35, .22, .3, .62, .3, 50, 900) for i in range(2)]; [kopuz(n, Tk+1.2+i*.36, .16, .2, .5, .8, False) for i, n in enumerate(('A2', 'B2-', 'C3', 'B2-', 'E3'))]; fil('soluk', Tk+1.75, .10, -.1, 1.5)
bez_s(TH-.05, 1.2, .7, .1, 110, 3000); supur(TH, 1.0, .28, 250, 4200); t = TH+.85; q = .175; K_ = kel('D03', 'Atları')-.05; n_ = int((K_-t)/(5*q)); usul(t, q, n_, .30); ezgi(t, q, 3, 3+n_, .22, .1); ezgi(t, q, 3, 3+n_, .022, -.2, 1, 'zurna'); [gumbur(v, .42 if v < K_+.5 else .34) for v in s_d.adim_i(0)]; [davul(v, .22, .2, 50) for v in s_d.adim_i(0)]
fil('boru3', K_+.02, .30, .25); fil('soluk', K_+.18, .20, -.5, 2.1); fil('soluk', K_+.42, .16, -.7, 2.4); nal(K_+.55, 1.3, .11, .20, -.3, -.95); nal(K_+.65, 1.3, .12, .16, -.4, -.95)
O_, A_, R = kel('D03', 'O da')-.1, kel('D03', 'ateşe'), kel('D03', 'üstlerine')-.05; fil('deve', O_+.05, .16, -.6, 1.15); [cin('E6', O_+.1+i*.27, .010, .5, -.6+.06*i) for i in range(8)]; nal(O_, 1.2, .17, .09, -.9, -.3); od = kel('D03', 'odun')-.15; [(cirp(od+.38+.13*i, .3, -.5+.2*i), ef(bant(rg.normal(0, 1, 4800), 200, 1400)*np.exp(-np.arange(4800)/600.), od+.38+.13*i, .4, -.5+.2*i, .1)) for i in range(3)]
[supur(A_+.1*i, .6, .22, 200, 2600, 1) for i in range(3)]; catir(A_, TA_-A_+.6, .30); fil('deve', R-.05, .22, -.3, 1.5); nal(R, 1.3, .085, .24, -.6, .5); nal(R+.05, 1.3, .09, .20, -.7, .4); fil('boru2', R+.22, .32, .4, 1.08); fil('uzak2', R+.75, .20, .8); [gumbur(R+.5+.19*i, .34-.03*i) for i in range(5)]; [davul(R+.05+.0875*2*i, .24, 0, 60, .4) for i in range(7)]
# kafile, tasın kuşağı: ezgi ağırlaşır, tek çana iner
bez_s(TA_, .95, .4, 0, 150, 2600); Tg, T1 = s_d.T_ge(), s_d.T_ge1(); [davul(TA_+.6+.62*i, .22, 0, 50, .6) for i in range(5)]; [cin('A5' if i % 2 else 'E5', TA_+.75+.31*i, .022, 1.4, .5*np.sin(i)) for i in range(11)]; ezgi(TA_+.6, .31, 0, 1, .20, .1); ezgi(TA_+.6+5*.31, .31, 7, 8, .20, .1); dem(('A2', 'E3'), TA_+.4, 4.4, .09, .2, .4); cin('A4', Tg+1.0, .05, 4.5); ney('A4', Tg+.4, 1.6, .06, .1, 'B4')
# E03: su titrer
gm = s_d.gum(); [gumbur(v, (.50, .62, .78, .62, .55)[i]) for i, v in enumerate(gm)]; [[damla(v+.10+.16*j, .20-.04*j, .1*(-1)**j, 420+90*j, .3) for j in range(4)] for v in gm[:3]]; ruzgar(T1, 5., .12, 120, 500); D = s_d.t_dus(); supur(D, .5, .2, 1200, 300); [damla(D+.12+.05*i, .20, rg.uniform(-.5, .3), rg.uniform(500, 1300), .16) for i in range(14)]; ef(bant(rg.normal(0, 1, 9600), 300, 4000)*np.exp(-np.arange(9600)/1500.), D+.62, .5, -.4, .3); cin('F4', D+.63, .10, 1.4, -.4)
bez_s(D+.6, 1.6, .34, .4, 80, 900); fil('gurleme', D+.75, .20, .4, .85, .4, 40, 1500); dem(('A1', 'A2'), D+.3, 2.0, .15, .4, .05)
# E04: boru sözü bastırır; bütün bez şişer
B = s_d.t_boru(); fil('boru', B-.03, 1.25, .15, .97, .5); fil('boru', B-.01, .42, -.2, .80, .6); fil('gurleme', B, .42, .3, .8); gumbur(B, .8); bez_s(B, 1.8, .8, 0, 80, 1400); bez_s(B+.25, 1.6, .4, -.4, 600, 5200); fil('uzak', B+.55, .20, -.7); fil('uzak2', B+.95, .16, .8)
# E05: sayfa; beşer beşer
TS, AN = s_d.T_s(), s_d.fil_an(); bez_s(TS, 1.1, .6, 0, 150, 3200); cirp(TS+.72, .35)
t = TS+.75
while t < z('E05')+1.25: dikis_s(t, .13, .2); t += .13
G_ = ('A3', 'B3-', 'C4', 'D4', 'E4', 'F#4', 'G4', 'A4', 'B4-', 'C5', 'D5'); [(kopuz(G_[min(10, i//5+i % 5)], v+.06, .15, -.5+.1*(i % 10), .7, .82, False), cirp(v+.30, .08, -.5+.1*(i % 10))) for i, v in enumerate(AN[:30])]; [def_(AN[5*i]+.3, .26, 0) for i in range(6)]; [def_(AN[5*i]+.3+.22, .14, 1) for i in range(6)]
[(gumbur(v+.28, .5), davul(v+.28, .5, -.3+.2*i, 60), kopuz(('E3', 'A2')[i], v+.28, .34, 0, 2.4)) for i, v in enumerate(AN[30:])]; te = AN[31]+.62; ezgi(te, .20, 7, 8, .30); ezgi(te, .20, 7, 8, .030, .2, 1, 'zurna'); usul(te, .20, 1, .4); davul(te+1.0, .6); kopuz('A2', te+1.0, .34, 0, 3.); kopuz('A3', te+1.02, .24, .2, 3.); fil('uzak', te+1.5, .16, .5, 1.1, .7); dem(('A2', 'E3', 'A3'), te+.2, 2.4, .09, .1, .5)
# B: Tuna; ip; el; oğlanın yolu
a, b = Z['B01']; dem(('A2', 'E3'), a-.6, 6.0, .09, .25, .3); ney('E4', a-.4, 1.8, .07, .1, 'D4'); [davul(a+.4+i*1.25, .18, 0, 50, .7) for i in range(6)]; t = kel('B01', 'Bayezid'); [zurna(n, t+.1+i*.2, .19 if i < 4 else .8, .030, -.3) for i, n in enumerate(('E4', 'F#4', 'G4', 'F#4', 'A4'))]; davul(kel('B01', 'yendi'), .42); t = kel('B01', 'Sonra'); dem(('A1', 'E2', 'B2-'), t, 3.4, .13, .2, .3); ney('C4', t+.5, 1.6, .08, .1, 'B3-')
dug = [o[0] for o in OL['s_b'] if o[1] == 'dugum_cozulur']; [(kopuz(n, t, .26, -.5+.2*i, 2.2, .6, False), davul(t, .30, 0, 44, .8)) for i, (n, t) in enumerate(zip(('A3', 'G3', 'F#3', 'E3', 'D3', 'C3'), dug))]; dem(('A1',), z('B02'), 6.4, .10, .2, .2)
a, b = Z['B03']; SCH = ('E4', 'G4', 'F#4', 'E4', 'D4', 'E4'); [kopuz(n, a+3.0+i*.42, .16, .1, 2., .5, False) for i, n in enumerate(SCH)]; [davul(an('s_b', 'ip_ceker', i), .34, -.4+.3*i, 46) for i in range(2)]; dem(('A2', 'B2-'), an('s_b', 'ip_ceker')-.6, 4.4, .11, .3, .15); [davul(kel('B03', 'Sıra')+i*.62, .20+.03*i, 0, 42, .5) for i in range(4)]
a, b = Z['B04']; ney('E4', a, 1.9, .06, .1, 'F#4'); t = kel('B04', 'Padişahın'); lir([(n, .16*i) for i, n in enumerate(('A2', 'E3', 'A3', 'C4', 'E4'))], t, 1., .15, 0); t = an('s_b', 'ip_duser'); akor(('A2', 'E3', 'A3', 'C#4', 'E4'), t+.1, .22, .06); ney('A4', t+.5, 1.7, .08, .15, 'G4'); [kopuz(n, t+.9+i*.3, .16, .1, 2.2, .5, False) for i, n in enumerate(SCH[:4])]
kon = [o[0] for o in OL['s_b'] if o[1] == 'kumas_konar']; [[kopuz(n, t+.05+.13*j, .19, -.4+.25*i, .9, .8, False) for j, n in enumerate(KARD[k])] for i, (k, t) in enumerate(zip(('sul', 'isa', 'musa', 'meh'), kon))]; dem(('A2', 'E3'), z('B05')-.2, 7.6, .07, .2, .3); kopuz('B3-', kel('B05', 'Aklında'), .2, 0, 2.6, .5, False)
t = an('s_b', 'nal_kosu')-.1; q = .185; n_ = int((s_c.T_c1()-t)/(5*q)); usul(t, q, n_, .26); ezgi(t, q, 0, n_, .22, .1); ezgi(t+5*q, q, 1, min(8, n_), .018, -.2, 1, 'zurna'); dem(('A2', 'E3'), t, 7.4, .07, .1, .2)
# C04-C05: üç çocuk, bir kitap; sonra beşi bir arada
a, b = Z['C04']; [supur(x-.1, .5, .22, 500, 4200, yo) for x, yo in ((s_c.T_b(), 1), (s_c.T_d(), -1))]; q = .245; t = a-1.2; dem(('A2', 'E3', 'A3'), t, 8.4, .07, .2, .2); te = ezgi(t, q, 3, 8, .13, .1, 0); ezgi(t, q, 3, 8, .040, -.25, 1, 'cin'); [kardes(k, kel('C04', w)-.03, .16, .17, p, c) for k, w, p, c in (('meh', 'Mehmed,', -.4, 'tek'), ('musa', 'Musa,', 0, 'ney'), ('mus', 'Mustafa.', .4, 'cin'))]
t = z('C05')-.6; akor(('F2', 'C3', 'F3', 'A3', 'C4'), t, .22, .06); q = .25; ezgi(t+.5, q, 6, 8, .22, .1); ezgi(t+.5, q, 6, 8, .022, -.3, 0, 'zurna'); ezgi(t+.5, q, 6, 8, .055, .3, 1, 'ney'); ezgi(t+.5, q, 6, 8, .032, 0, 1, 'cin'); usul(t+.5, q, 2, .20, .4); dem(('A2', 'E3', 'A3', 'C#4'), t+.2, 4.2, .09, .2, .3)
# D01: doğudan toz; D02: kaçanlar
t = an('s_cd', 'ruzgar'); dem(('A1', 'E2', 'B2-'), t, 7.2, .15, .3, .2); [davul(z('D01')+.1+i*.74, .22+.02*i, 0, 44, .8) for i in range(7)]; ney('B3-', z('D01')+.6, 2.0, .06, -.3, 'A3')
a, b = Z['D02']; [[kopuz(n, a+.1+j*1.6+i*.17, .16, (-.55, .55)[j % 2], .8, .85, False) for i, n in enumerate((('E4', 'D4', 'C4', 'B3-', 'C4'), ('A3', 'B3-', 'C4', 'B3-', 'A3'))[j % 2])] for j in range(5)]; [def_(a+.1+i*.4, .15, i % 2, .3*(-1)**i) for i in range(20)]; dem(('A2', 'B2-'), kel('D02', 'Timur')-.2, 3.6, .11, .5, .05); t = an('s_cd', 'ok_saplanir'); davul(t, .7, .1, 58); kopuz('A2', t+.02, .34, 0, 2.6)
# E01: susuz; E02: saf değiştirenler
a, b = Z['E01']; dem(('A2', 'E3'), a-1.2, 7.4, .08, .3, .3); ney('E4', a-.4, 2.2, .06, .2, 'F4'); ney('D4', a+2.4, 1.8, .06, .2, 'C4'); [cin('E6', a+.4+i*1.5, .014, 2.4, .4*(-1)**i) for i in range(4)]; gerilim(a+.2, .62, 10, .11)
a, b = Z['E02']; [davul(t, .62, 0, 52) for t in (an('s_e1', 'davul'), an('s_e1', 'davul', 1))]; q = .17; usul(a+.2, q, 2, .34, .9); [zurna(n, a+.2+i*q*1.5, q*1.4, .036, .2) for i, n in enumerate(('A4', 'A4', 'B4-', 'A4', 'G4', 'A4'))]; t = kel('E02', 'Timur'); m_ = t+.1; [zurna(n, m_+i*.22, .21 if i < 4 else 1.0, .030*(1-.12*i), -.4) for i, n in enumerate(('G4', 'F4', 'E4', 'D4', 'B3-'))]; dem(('A1', 'E2'), t-.3, 3.4, .13, .3, .1)
# E06: üç sancak üç yana; E07: halka
a, b = Z['E06']; dem(('A2', 'E3'), a-.6, 7.4, .08, .2, .3); [(kardes(k, t+.1, .22, .22, p, c), kardes(k, t+1.0, .22, .10, p*1.6, c)) for k, t, p, c in zip(('sul', 'meh', 'isa'), [o[0] for o in OL['s_e'] if o[1] == 'dikiş atar'], (-.5, .3, .55), ('kopuz', 'tek', 'zurna'))]
t = kel('E06', 'Babaları'); kopuz('A2', t+.4, .3, 0, 3.4, .6); ney('E4', t+1.2, 2.2, .08, .1, 'D4'); ney('C4', t+3.4, 1.0, .06, .1, 'B3-'); a, b = Z['E07']; dem(('A1', 'E2'), a, 5.4, .12, .25, .3); [davul(an('s_e', 'mızrak halkası dikilir')+.1*i, .14+.02*i, (-1)**i*.6, 60, .4) for i in range(10)]; t = an('s_e', 'nal davula basar'); davul(t, .9, 0, 46, 1.2); [def_(t+.5+.35*i, .16*(1-.25*i), 0) for i in range(4)]; gerilim(t+1.2, .5, 5, .12); kardes('musa', kel('E07', 'Musa')-.05, .24, .2, .2, 'ney'); [kopuz(n, kel('E07', 'Schiltberger')+.2+i*.3, .14, .1, 2., .5, False) for i, n in enumerate(SCH[:5])]; kardes('mus', kel('E07', 'Mustafa')+.1, .42, .24, .5, 'cin'); cin('B4-', y('E07')+.2, .04, 4.)
# F: kafes sanılan tahtırevan; kış; cenaze; kervan
a, b = Z['F01']; [(metal(a-1.0+.09*i, .05, -.6+.2*i, .4, 5), davul(a-1.0+.09*i, .14, -.6+.2*i, 74, .3)) for i in range(7)]; dem(('A2', 'E3', 'B3-'), a-.8, 5.0, .11, .2, .3); t = kel('F01', 'iki at')-1.6; ezgi(t, .33, 4, 6, .14, .1); ney('E4', t+.2, 2.0, .055, -.2, 'D4')
a, b = Z['F02']; dem(('A2', 'E3'), a-.5, 4.6, .08, .3, .3); [cin(n, a+i*.72, .035, 3.2, -.3+.1*i) for i, n in enumerate(('E5', 'C5', 'B4-', 'A4'))]; t = kel('F02', 'öldü'); kopuz('A2', t+.3, .28, 0, 3.4, .5, False); kopuz('B3-', kel('F02', 'hastalıktan'), .15, -.3, 2., .5, False); kopuz('C4', kel('F02', 'kendi'), .15, .3, 2., .5, False)
a, b = Z['F03']; q = .30; t = an('s_f', 'bahar kuşu')+.4; ezgi(t, q, 0, 5, .055, .1, 0, 'ney'); [kopuz(n, t+i*q*2.5, .13, -.2, 2., .5) for i, n in enumerate(('A2', 'E3')*5)]; dem(('A2', 'E3'), t, 7.4, .06, .2, .3)
a, b = Z['F04']; [kopuz(n, a+.1+i*.5, .13, .5+.05*i, 2., .5, False) for i, n in enumerate(SCH)]; cin('A4', a+3.2, .04, 4., .8); t = kel('F04', 'En'); kardes('meh', t+.2, .30, .2, .1, 'tek'); kardes('meh', t+1.6, .30, .15, .1, 'tek')
# G: harita; üç taht; terazi
a, b = Z['G01']; t = an('s_g', 'ip kopar'); dem(('A2', 'E3'), t, 7.4, .07, .2, .3); [kopuz(n, t+.5+i*.22, .13, -.5+.2*i, .9, .8, False) for i, n in enumerate(('E3', 'G3', 'A3', 'C4', 'D4', 'E4'))]; [kardes(k, t_+.05, .2, .22, p, c) for k, t_, p, c in zip(('sul', 'isa', 'meh'), [o[0] for o in OL['s_g'] if o[1] == 'yama basılır'], (-.5, -.1, .4), ('kopuz', 'zurna', 'tek'))]
a, b = Z['G02']; gerilim(a, .27, 14, .17); [def_(a+i*.54, .2, i % 2) for i in range(8)]; [davul(t, .30, 0, 58, .6) for t in [o[0] for o in OL['s_g'] if o[1] == 'taht iner']]; kardes('musa', kel('G02', 'Musa')-.05, .26, .2, .5, 'ney')
a, b = Z['G03']; akor(('F2', 'C3', 'A3', 'C4', 'F4'), kel('G03', 'derin')-.1, .24, .08); ney('A4', kel('G03', 'derin')+.1, 1.8, .07, .1, 'C5'); hesap(kel('G03', 'Oradaki')-.1, .215, 22, .16)
# H01: gelir gider gelir; her seferinde hızlı
a, b = Z['H01']; at = [o[0] for o in OL['s_h'] if o[1] == 'at_kos']; ca = [o[0] for o in OL['s_h'] if o[1] == 'carpisma']; q = .165; n_ = int((ca[1]-at[0])/(5*q)); usul(at[0], q, n_, .30); [kardes('isa', x+.1, .13, .24, -.4, 'zurna') for x in (at[0], at[1], at[3], at[4])]; ezgi(at[0]+5*q, q, 0, n_-1, .17, .1); [kardes('meh', x+.5, .15, .22, .3, 'tek') for x in ca]; q = .13; n_ = max(1, int((z('H02')-ca[1]-.6)/(5*q))); usul(ca[1]+.4, q, n_, .30, .9); ezgi(ca[1]+.4, q, 3, 3+n_, .16, .1)
# H02: birinci örtü. Zurna burada son kez duyulur
a, b = Z['H02']; dem(('A2', 'E3'), a-.2, 4.4, .08, .3, .3); [zurna(n, a+.2+x, d_, .026*(1-.13*i), .2+.12*i) for i, (n, x, d_) in enumerate((('E4', 0, .7), ('D4', .75, .4), ('E4', 1.2, .9), ('D4', 2.2, .5), ('C4', 2.8, 1.2)))]; ortu(an('s_h', 'ruzgar_bez')+.5, .56, .24); ney('E4', b+.6, 1.9, .07, .2, 'G4'); ney('D4', b+2.6, 1.6, .06, .2, 'E4'); lir([(n, .30*i) for i, n in enumerate(('A2', 'E3', 'A3', 'C4', 'E4', 'C4', 'A3', 'E3')*2)], b+.4, 1., .12, 0)
kopuz('A3', kel('H03', 'üç'), .3, 0, 3., .7)
# I01: sofra; I02: yaka; I03: kış
t = an('s_i', 'kopuz_sofra')-.2; q = .205; n_ = int((z('I02')-.9-t)/(5*q)); usul(t, q, n_, .26, 1.); ezgi(t, q, 0, min(8, n_), .26, .1); ezgi(t, q, 0, min(8, n_), .10, -.3, 1); (ezgi(t+40*q, q, 0, n_-8, .24, .1) if n_ > 8 else None); [cin(('E6', 'A5', 'C6')[i % 3], t+.4+i*.62, .014, 1.2, .6*np.sin(i)) for i in range(int(9/.62))]
a, b = Z['I02']; dem(('A2', 'E3'), a-.3, 8.0, .08, .3, .3); ezgi(a+.1, .31, 3, 5, .070, .2, 0, 'ney'); [kopuz(n, a+.1+i*.775, .12, -.2, 2., .5, False) for i, n in enumerate(('A2', 'E3', 'C3', 'G2', 'A2', 'E3', 'A2', 'E3'))]; kardes('meh', kel('I02', 'Mehmed'), .26, .15, -.3, 'tek')
a, b = Z['I03']; [davul(a+i*.52, .16+.012*i, 0, 48, .7) for i in range(14)]; gerilim(a, .26, 27, .13); [ney(n, x, d_, .075, .2, k_) for n, x, d_, k_ in (('E4', a+.3, 1.3, 'D4'), ('D4', a+2.0, 1.0, 'B3-'), ('E4', kel('I03', 'vazgeçmedi'), 1.1, 'G4'), ('A4', kel('I03', '1411')+.2, 1.6, 'G4'))]; t = kel('I03', 'Süleyman hamamdaydı')-.05; ezgi(t+.1, .34, 0, 2, .20, -.2)
a, b = Z['I04']; gerilim(a, .33, 11, .13); [def_(a+i*.33, .13, i % 2) for i in range(11)]; t = an('s_i', 'yolma'); kopuz('B2-', t+.05, .34, 0, 2., .95); davul(t, .4)
# I05: ikinci örtü. Çift tel burada son kez
a, b = Z['I05']; [davul(a-.4+i*.36, .24, 0, 50, .6) for i in range(7)]; [kopuz(n, a-.3+i*.24, .20*(1-.03*i), -.2, .9, .85) for i, n in enumerate(('A3', 'A3', 'E3', 'G3', 'A3', 'E3', 'D3', 'E3', 'C3', 'B2-', 'C3', 'A2'))]; dem(('A1', 'E2'), a+1.6, 3.2, .11, .3, .2); ortu(an('s_i', 'kar_ortu')+.45, .56, .24); t = an('s_i', 'tabak', 2); [cin(('A4', 'C5', 'E5', 'A5', 'C6', 'E6')[i % 6], t+i*.09, .025, 1.6, -.5+.1*i) for i in range(11)]; ney('E4', t+1.3, 1.8, .06, .2, 'G4')
kopuz('E3', kel('I06', 'iki'), .3, 0, 3., .7, False)
def dg(t0, q, a_, b_, g=.2, ince=True):
    """İki kardeş eksik ezgi: tek tel; üstünü çanlar doldurur."""
    t = t0; v = 0
    for n, d in EZ:
        if a_*5 <= v < b_*5: kopuz(n, t, g, .1, 1.9, .75, False); (cin(okt(n, 1), t+.01, g*.10, 2., -.3) if ince else None); t += d*q
        v += d
    return t
# J01-J02: beyler; kurbağa
a, b = Z['J01']; gerilim(a-.3, .30, 27, .16); [def_(a+i*.6, .15, 0) for i in range(12)]; ney('C4', a+.4, 1.2, .05, .4, 'B3-'); t = kel('J01', 'Yaşlı'); [kopuz(n, t+.1+i*.21, .15, .3, .5, .8, False) for i, n in enumerate(('E4', 'F#4', 'E4', 'D4', 'E4', 'C4', 'D4', 'B3-'))]
a, b = Z['J02']; t = an('s_j', 'kapak'); vrak(an('s_j', 'kurbaga'), .34, .1); vrak(an('s_j', 'kurbaga')+.42, .20, .1); [kopuz(n, t+.1+i*.06, .18, 0, .9, .9, False) for i, n in enumerate(('A2', 'B2-', 'E3', 'F3'))]; dem(('A2', 'B2-'), t+.4, an('s_j', 'sicrama')-t-.6, .08, .5, .05); kopuz('A3', y('J02')+.05, .24, 0, 1.6, .9, False); vrak(an('s_j', 'sicrama')+.05, .24, .3); supur(an('s_j', 'sicrama'), .6, .2, 400, 3000)
a, b = Z['J03']; [kopuz(n, a+.1+i*.26, .14, -.5+.06*i, .8, .8, False) for i, n in enumerate(('A3', 'C4', 'B3-', 'D4', 'C4', 'E4', 'D4', 'G4'))]; dem(('A2', 'E3'), a, 9.0, .07, .2, .3); ezgi(kel('J03', 'Musa'), .28, 5, 6, .06, .3, 0, 'ney'); hesap(kel('J03', 'O basit')-.3, .215, 14, .17)
a, b = Z['J04']; q = .16; [usul(x, q, int(d_/(5*q)), .30, .9) for x, d_ in ((a-.4, 2.6), (kel('J04', 'Yine')-.1, 1.8), (kel('J04', 'Çamurlu')-.6, 1.7))]; dg(a-.4, q, 0, 3, .17); [ney(n, x, d_, .075, .3, k_) for n, x, d_, k_ in (('E4', kel('J04', 'Yine'), .9, 'F#4'), ('G4', kel('J04', "Musa'nın"), 1.3, 'E4'))]; t = an('s_j', 'camur'); dem(('A1', 'B1-'), t, 3.6, .15, .1, .4); ney('D4', t+.5, 2.4, .07, .2, 'B3-')
# J05: üçüncü örtü. Ney burada son kez
a, b = Z['J05']; dem(('A2', 'E3'), a-.8, 6.4, .08, .3, .3); [ney(n, a-.4+x, d_, .080*(1-.07*i), .15, k_) for i, (n, x, d_, k_) in enumerate((('C4', 0, 1.0, 'B3-'), ('B3-', 1.1, .6, None), ('C4', 1.8, 1.3, 'D4'), ('B3-', 3.3, .8, None), ('A3', 4.2, 1.8, None)))]; [cin(rg.choice(['E6', 'A5', 'C6', 'D6']), a-.6+i*.38, .014, 2., rg.uniform(-.7, .7)) for i in range(16)]; t = an('s_j', 'safak'); ortu(t-.6, .62, .28, 1.3, 1.2); [supur(t+.2+i*.5, 1.4, .14, 220, 2600, (-1)**i) for i in range(3)]
# J06: kapanış gibi. Tek tel, davul, çan
a, b = Z['J06']; t = a+.2; q = .215; usul(t, q, 8, .30, .5); dg(t, q, 0, 8, .27); [akor(A_, t+i*10*q, .17, .05) for i, A_ in enumerate((('A2', 'E3', 'A3'), ('G2', 'D3', 'B3-'), ('F2', 'C3', 'A3'), ('E2', 'B2', 'G3')))]; dem(('A2', 'E3', 'A3'), t, 9.2, .08, .1, .2); te = t+40*q; akor(('A2', 'E3', 'A3', 'C#4', 'E4', 'A4'), te-.02, .30, .07); davul(te-.02, .5); [cin(n, te+i*.10, .035, 3.6, -.5+.2*i) for i, n in enumerate(('A4', 'C#5', 'E5', 'A5', 'C#6', 'E6'))]
# K01-K04: ateşler; KESME: hiçbir ses; kaçış
a, b = Z['K01']; dem(('A1', 'E2'), a, 9.6, .10, .3, .02); [davul(a+1.0+i*1.4, .14, 0, 44, .9) for i in range(6)]; kopuz('B2-', kel('K01', 'Musa'), .16, 0, 2.6, .5, False)
t = an('s_k', 'at_kos'); q = .15; n_ = int((an('s_k', 'dur_at', 1)-t)/(5*q)); usul(t, q, n_, .30, .9); [kopuz(('A2', 'E3', 'B2-', 'E3')[i % 4], t+i*q*2.5, .15, 0, .5, .9, False) for i in range(n_*2)]; g_ = kel('K03', 'Şişman'); [def_(g_+i*.31, .18, 0, .4) for i in range(int((an('s_k', 'dur_at', 1)-g_)/.31))]; kopuz('A2', kel('K04', 'Dedesi')-.6, .26, 0, 3.6, .5, False); kopuz('E3', y('K04')-.4, .18, 0, 3.6, .5, False)
# K05: geri sarma: ezgi tersinden, hızla
t = an('s_k', 'geri_sar'); R_ = [n for n, d in EZ][::-1]; k_ = 0; x = t
while x < t+3.6: u = (x-t)/3.6; ters(R_[k_ % len(R_)], x, .26, .5*np.sin(k_), .30); d_ = .17-.10*np.sin(np.pi*u); k_ += 1; x += d_
supur(t, 3.4, .30, 300, 5200, -1); cirp(t+3.6, .4); kopuz('A2', t+3.62, .3, 0, 2.8, .6, False)
# K06: örtüler kalkar; altı notanın ilk ikisi, gerisi yok
[(supur(x, .9, .22, 300, 2600, -1), kopuz('E4', x+.75, .22, 0, 2.8, .5, False), kopuz('G4', x+1.2, .16, 0, 2.8, .45, False)) for x in [o[0] for o in OL['s_k'] if o[1] == 'bez_kaldir']]; dem(('A1', 'E2'), z('K06')-.4, 8.4, .07, .3, .3)
B2 = an('s_k', 'boru_kisa'); fil('boru2', B2, .75, .1, .97, .4); gumbur(B2, .4); a, b = Z['K08']; [(kopuz(n, a-.6+i*.75, .20, -.5+.5*i, 2.6, .5, False), cin(okt(n, 1), a-.6+i*.75, .025, 2.6, -.5+.5*i)) for i, n in enumerate(('E4', 'G4', 'A4'))]
a, b = Z['K09']; kopuz('A2', kel('K09', "Süleyman'ınkini"), .22, 0, 3.6, .5, False); kopuz('B2-', kel('K09', 'Kolay')+.1, .18, 0, 3.6, .5, False)
# L: Kosova. Yakub'un ıslığı örtünün ezgisidir
a, b = Z['L01']; dem(('A2', 'E3'), a, 6.0, .08, .2, .3); [davul(a+1.4+i*.62, .20, 0, 52, .7) for i in range(6)]; t = kel('L01', 'Osmanlı'); [kopuz(n, t+i*.15, .16, .1, .8, .85, False) for i, n in enumerate(('E4', 'F#4', 'G4', 'A4', 'G4', 'A4'))]; t = kel('L01', 'ama'); dem(('A1', 'E2', 'B2-'), t, 5.4, .13, .15, .3); kopuz('A2', t+.1, .26, 0, 3., .6, False); kopuz('C3', kel('L01', "Musa'nın"), .15, 0, 2.6, .5, False)
a, b = Z['L02']; kopuz('A2', kel('L02', 'Bayezid')-.05, .28, -.3, 2.4, .8, False); t = an('s_l', 'dere')+.3; [(kopuz(n, t+x*.42, .16, .3, 2., .5, False), cin(okt(n, 1), t+x*.42, .022, 2., .3)) for n, x in ORT]; dem(('A2', 'E3', 'C#4'), t, 6.4, .06, .3, .3); [(kopuz(n, t+3.4+x*.42, .12, .3, 2., .5, False)) for n, x in ORT[:4]]
a, b = Z['L03']; gerilim(a-.1, .31, 9, .13); a, b = Z['L04']; [davul(a-.2+i*.8, .18, 0, 44, .8) for i in range(3)]; t = an('s_l', 'kapı bezi kapanır'); davul(t, .4, 0, 50); dem(('A1',), t, 3.4, .10, .2, .02); t = an('s_l', 'boya yürür'); ortu(t+.5, .54, .24, .8, 1.5); dem(('A1', 'E2'), t+1.4, 5.6, .13, .3, .3)
a, b = Z['L05']; [kopuz(n, a-.2+x, .18, .1, 3., .5, False) for n, x in (('E4', 0), ('D4', 1.55), ('C4', 2.1), ('B3-', 2.65))]; kopuz('A2', y('L05')-.3, .30, 0, 3.4, .7, False)
# M: mektup; iki padişah; kilim
a, b = Z['M01']; gerilim(a, .34, 8, .12); [kopuz(n, kel('M01', 'Kardeşlerini')+i*.42, .14, .2, 1.8, .6, False) for i, n in enumerate(('E4', 'D4', 'C4', 'B3-', 'A3'))]; a, b = Z['M02']; [kopuz(n, a+.4+i*.5, .18, -.2, 1.6, .7, False) for i, n in enumerate(('A3', 'E3', 'A3', 'E3'))]; t = an('s_m', 'taht gıcırdar'); [koy(tel(n, 2.2, .8), t, .24, p) for n, p in (('A3', -.4), ('B3-', .4))]; davul(an('s_m', 'bez yırtılır')+.05, .5)
a, b = Z['M03']; q = .20; t = kel('M03', 'Timur')-.2; [(def_(t+i*q*2, .18, i % 2, .2*(-1)**i), kopuz(('A3', 'E3', 'G3', 'E3', 'F#3', 'D3', 'E3', 'B2-')[i % 8], t+i*q*2, .13, -.3+.08*(i % 8), .6, .85, False)) for i in range(11)]; [kopuz(n, kel('M03', 'Schiltberger')+i*.34, .13, .4, 2., .5, False) for i, n in enumerate(SCH)]; dem(('A1', 'E2'), kel('M03', 'Bir torun')-.2, 7.6, .09, .3, .1); [davul(kel('M03', w)+.02, .5+.08*i, 0, 50) for i, w in enumerate(('"Zindana', 'boğdu,', 'ülkesini'))]
kopuz('B2-', z('M04')+.2, .2, 0, 3., .5, False)
# N: Mustafa; akçe; dördüncü değil, beşinci örtü
a, b = Z['N01']; dem(('A2', 'E3'), a-.2, 6.8, .07, .3, .3); kardes('mus', a+.9, .40, .22, .4, 'cin'); kardes('mus', kel('N01', 'Mustafa benim')-.05, .30, .30, .1, 'cin'); a, b = Z['N02']; [def_(a+i*.44, .14, i % 2) for i in range(14)]; [kopuz(('A2', 'E3', 'B2-', 'E3')[i % 4], a+i*.44, .13, 0, .7, .85, False) for i in range(14)]
a, b = Z['N03']; hesap(a-.1, .23, 9, .12); t = kel('N03', 'Bugünkü'); q = .27; dg(t, q, 3, 5, .11); dem(('A2', 'E3', 'A3'), t, 5.2, .06, .3, .3); kardes('mus', kel('N03', 'gerçek')-.05, .3, .26, .3, 'cin'); t = an('s_n', 'akçe duvarı yıkılır'); [davul(t+.3+i*.34, .26, 0, 52, .6) for i in range(5)]; ortu(an('s_n', 'ağır kumaş iner')+.5, .50, .22, 1.2)
# O: kanun; dönüş; türbe; bütün bez; son
a, b = Z['O01']; dem(('A1', 'E2'), a+.6, 10.8, .08, .2, .04); [kopuz(('A2', 'E2')[i % 2], a+1.2+i*1.5, .16, 0, 2.4, .5, False) for i in range(7)]; t = an('s_o', 'muhur'); gumbur(t, .4); a, b = Z['O02']; [kopuz(n, a+.2+i*.9, .13, .5*(-1)**i, 2.6, .5, False) for i, n in enumerate(('B3-', 'A3', 'B3-', 'A3'))]
a, b = Z['O03']; dem(('A2', 'E3'), a-.4, 6.2, .06, .3, .3); [kopuz(n, a+.1+i*.62, .16, .1, 2.6, .5, False) for i, n in enumerate(SCH)]; t = kel('O03', 'Belki'); kopuz('A3', t, .15, -.3, 2.6, .5, False); kopuz('B3-', kel('O03', 'Belki değildi'), .15, .3, 3., .5, False)
a, b = Z['O04']; dem(('A2', 'E3', 'A3'), a, 11.4, .07, .3, .3); [(cin(n, kel('O04', w)-.03, .06, 4.4, p), kopuz(n[:-1]+str(int(n[-1])-1), kel('O04', w)-.03, .12, p, 3., .5, False)) for w, n, p in (('Murad', 'A4', 0), ('Süleyman', 'E5', -.4), ('Musa', 'C5', .4), ('Yakub.', 'G5', .6))]
a, b = Z['O05']; t = a-.6; q = .225; sf = an('s_o', 'dort_kabar'); n_ = int((sf-t)/(5*q)); usul(t, q, n_, .22, .3); dg(t, q, 0, n_, .22); dem(('A2', 'E3'), t, sf-t-.05, .09, .15, .01); [akor(A_, t+i*10*q, .13, .05) for i, A_ in enumerate((('A2', 'E3', 'A3'), ('G2', 'D3', 'B3-'), ('F2', 'C3', 'A3'))) if t+i*10*q < sf-1]
# son: ezginin son ölçüsü, son notasız
[kopuz(n, z('O06')+2.1+x, .22, .05, 3., .5, False) for n, x in (('D4', 0), ('C4', .62), ('B3-', .93), ('C4', 1.24), ('B3-', 1.65))]
[kopuz(n, z('O06')+8.0+x*1.15, .13, -.05, 3.4, .5, False) for n, x in (('D4', 0), ('C4', .62), ('B3-', .93), ('C4', 1.24), ('B3-', 1.65))]     # bir daha sorar, yine bitirmez
n = int((T+1)*SR); u = np.arange(n)/SR                                                    # filmin havası: bezin çok hafif soluğu; boşluklar kopuk sessizlik olmasın
for p in (-.6, .6): ef(bant(rg.normal(0, 1, n), 110, 750)*(.7+.3*np.sin(2*np.pi*u/7.3+p)), 0, .012, p, 0)
def sus(a, b, y=('mz', 'ef'), k=.05):
    """a-b arasında tam sessizlik; k saniyede kısılır."""
    for q in y:
        for x in M[q]: i, j, m = int(a*SR), min(len(x), int(b*SR)), max(1, int(k*SR)); x[i:i+m] *= np.linspace(1, 0, m).astype(np.float32); x[i+m:j] = 0
tk = an('s_k', 'kesme_sus'); sus(tk, z('K03')-.1, k=.012)                                    # filmin tek kesmesi: her şey bir anda susar
sus(423.4, an('s_j', 'nal_uzak')-.02, ('mz',), .5); sf = an('s_o', 'dort_kabar'); sus(sf-.02, z('O06')+2.0, k=.03); bez_s(sf+.35, 1.8, .16, 0, 90, 900)
if BOS: print('eşleşmeyen olay adları:', sorted(BOS))
if __name__ == '__main__':
    w = wave.open(sys.argv[1]); v = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; assert w.getframerate() == SR and w.getnchannels() == 1; v = v.copy(); rm = lambda x: np.sqrt((x[np.abs(x) > .012]**2).mean()); R = {i: rm(v[int(q[0]*SR):int(q[1]*SR)]) for i, q in Z.items()}; o_ = np.median(list(R.values())); K = np.ones(len(v))
    for i, q in Z.items(): K[int((q[0]-.12)*SR):int((q[1]+.35)*SR)] = np.clip((o_/R[i])**.8, .62, 1.75)
    kn = int(.05*SR); v *= np.convolve(K, np.ones(kn)/kn, 'same'); r = np.sqrt((v[np.abs(v) > .02]**2).mean()); print('söz rms', round(r, 3), {i: round(20*np.log10(x/o_), 1) for i, x in R.items() if abs(20*np.log10(x/o_)) > 2}); X = bitir(sys.argv[2], -14.2, v*(.135/r), .9, float(sys.argv[3]) if len(sys.argv) > 3 else .85, .40); print('tamam', round(T, 2), 'tepe', round(20*np.log10(np.abs(X).max()), 2))

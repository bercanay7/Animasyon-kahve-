"""Sahne sesleri ve kısa ezgi parçaları (Ankara). olay adını sese çevirir: fx(an, ad, kazanç, süre)."""
from calgi import *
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
def fx(t, ad, g=.5, s=.8):
    """olay() listesindeki adın sesi. Müzikle birlikte yazılanlar burada boş geçilir."""
    a = ad.lower(); v = lambda *k: any(q in a for q in k); p = float(np.clip(.35*np.sin(t*2.3), -.6, .6))
    if v('sus', 'sofra', 'kamera', 'davul', 'dönüş', 'geri_sar', 'boru_kisa', 'dort_kabar', 'kurbaga', 'safak', 'nal davula'): return
    if v('yildirim'): gok_s(t, .9*g); return
    if v('makara', 'resim', 'kalem', 'iplik_cekilir', 'kopuz_sofra', 'yildirim', 'at_kisner'): return                      # elle yazılanlar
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
    if v('ekmek'): cirp(t, .10*g, p); fis(t, .25, .08*g, p, 500, 3000); return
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
BOS = set()

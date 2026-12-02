# =============================================================================== EPİKTETOS: beste
# İki dünya, görüntüyle aynı.
#  YUNAN (kanca, köle, sürgün, Nikopolis okulu, ev, kaynaklar, kandil): Sokrates'in çalgı ailesi: kithara/lir teli,
#    alçak Mi dronu (bir ve iki oktav üst katmanıyla), çok seyrek tef. Mi merkezli "Dor" (bugünkü Frig rengi);
#    okul La merkezli (Sokrates'te Akademi gibi "yeni yer") ve AKSAK ölçüde (7/8: 2+2+3): topal adamın okulu.
#  ROMA (B01@sarayı'ndan: saray, komplo, Nero'nun son gecesi, Domitianus): parlak ama soğuk. Çift aulos (ezgi + bir oktav
#    altında ikinci boru, bordun Fa), çerçeve davul (tören yürüyüşü), yüksek ve boş bir beşli ped (Do5-Sol5) ile Fa2-Do3.
#    Fa merkezli Lidya: Fa ile Si arasındaki üç tam ses (tritone) sarayın soğukluğu. Metal zil, org, koro, çan, yaylı takımı,
#    timpani YOK (dinî/Batı çağrışımı). Motordaki organ/choir/bell/timp/toll fonksiyonları duruyor, çağrılmıyor.
# Motifler (motifler.txt her çalışı saniyesiyle listeler):
#  BACAK: gergin tek tel, A01@tutmuş'tan A03@kırılıyor'a tremolo; perde Mi3'ten çeyrek seslerle yükselir, Si3'e varmadan
#    (La#3 ile Si3 arası) kopar. Hedefi Mi3 Si3 Mi4 (Sokrates'in YERİNDE beşlisi): G11 "isteyerek kalıyordu" ve G15'te gerilimsiz gelir.
#    "Söylemiştim"de aynı tel sakin tek Mi4; G12 "Köle!"de aynı tel gevşek Mi3.
#  EPAPHRODİTOS (İkaros: çık, düş): Fa4 La4 Si4 · Do5 (Lidya dörtlüsü, tritone'a tırmanır). Takılır: Fa La Si (Do gelmez);
#    düşer: Do5 Si4 La4 Fa4 (Fa yarıda kesilir, E07@öldürtüyor). E08'de lirin çıkan çizgisiyle kesişir.
#  AYIRMAK: Mi4 tınlar (elimizde) · Fa4 boğulur (elimizde değil). C10, F05, F06, F09, G13.
#  KANDİL: La3 Do4 Mi4 Re4 (sıcak, tek tel, açık biter); kapanışta Mi4'e çıkar, yine açık.
#  SENECA: iki borulu aulos, Re4 bordun üstünde La4 → Sol4 (C03 ekim, H08 bitiş köprüsü).
#  MÜZİK YAP (seri bağı, Sokrates'ten alıntı): Mi4 La4 · Sol4 Fa4 Mi4 (F12 "Sokrates"); G11'de iki ses.
MUZIK = [(0, .5), (5, 1.0), (3, .5), (1, .5), (0, 1.5)]
KIRIK = os.environ.get('KIRIK', 'darbe')        # 'darbe' | 'sessiz': yalnız efekt izini değiştirir (müzik ikisinde aynı)

AUL = Bus('aulos', SRL, gain=0.5, send=0.38)


def mel_lyre(t, ph, vel, **kw):
    for m, d, v in ph:
        lyre(t, m, vel=vel * v, **kw)
        t += d


def muzik(t, root='E4', beat=.42, vel=.24, parca=None, pan=-.1, ad='MÜZİK YAP', **kw):
    items = MUZIK if parca is None else MUZIK[:parca]
    ph = [(m + (1 if m % 12 in (1, 3, 6, 8, 10) else 0), d, v) for m, d, v in mot(root, items, beat)]
    _log(t, ad + (f'/{parca}' if parca else '') + ' (lir)', ph)
    mel_lyre(t, ph, vel, pan=pan, **kw)
    return sum(d for _, d, _ in ph)


def tel(t, m='E4', vel=.2, t60=None, bright=.5, pan=-.05, damp=.45):
    """Tek tel: Yunan dünyasının sesi."""
    lyre(t, m, vel=vel, t60=t60, bright=bright, damp=damp, pan=pan)


def seyrek(t0, t1, notes, period=3.0, vel=.1, **kw):
    notes = M(notes) if isinstance(notes, str) else notes
    t, i = t0, 0
    while t < t1:
        lyre(t, notes[i % len(notes)], vel=vel * rng.uniform(.8, 1.0) * (.8 if speaking(t) else 1.0), pan=rng.uniform(-.3, .3), **kw)
        t += period * rng.uniform(.8, 1.25)
        i += 1


def yerinde(t, vel=.14, ad='YERİNDE (Sokrates)'):
    _log(t, ad, [(note('E3'), 0, 1), (note('B3'), 0, 1), (note('E4'), 0, 1)])
    strum(t, ['E3', 'B3', 'E4'], vel=vel, spread=.035, t60=4.5, bright=.45)


def tok(t, vel=.3, f0=70):
    fdrum(t, 'dum', vel=vel, f0=f0, dur=1.6)


def dron(notes, t0, t1, gain=.12, att=2.0, rel=2.0, ust=1.3, cutoff_ust=1600, alt=.6):
    """Alçak dron + bir ve iki oktav üstünde katman (telefon hoparlörü 300 Hz altını vermez)."""
    if t1 <= t0:
        return
    drone(notes, t0, t1, gain=gain * alt, att=att, rel=rel)
    pad([m + 12 for m in M(notes)], t0, t1, gain=gain * ust, att=att, rel=rel, cutoff=cutoff_ust, voices=1,
        detune=3.0, sine=.55, bus=DRONE, width=.5)
    hi = [m + 24 for m in M(notes) if m + 24 <= 72]
    if hi:
        pad(hi, t0, t1, gain=gain * ust * .4, att=att, rel=rel, cutoff=2000, voices=1, detune=4.0, sine=.85, bus=DRONE, width=.7)


def isik(notes, t0, t1, gain=.06, att=1.5, rel=2.0, cutoff=2200):
    pad(M(notes), t0, t1, gain=gain, att=att, rel=rel, cutoff=cutoff, voices=1, detune=4.0, sine=.8, bus=DRONE, width=.8)


def aulos(t0, phrase, gain=.18, pan=.1, vib=9.0, glide=.06, att=.045, rel=.4, breath=.10, bord=None, bord_g=.35,
          accent=.35, cutoff=4200, ad='AULOS'):
    """Aulos: çift kamışlı nefesli (Sokrates'ten). ad=None: motif adı dışarıda yazılır."""
    fs = AUL.fs
    items = [(nn(it[0]), it[1], it[2] if len(it) > 2 else 1.0) for it in phrase]
    total = sum(d for _, d, _ in items)
    n = int((total + rel + .05) * fs)
    tt = np.arange(n) / fs
    pitch = np.full(n, np.nan)
    amp = np.zeros(n)
    acc = np.zeros(n)
    vibz = np.zeros(n)
    t = 0.0
    for m, d, v in items:
        i0, i1 = int(t * fs), int((t + d) * fs)
        if m is not None:
            if isinstance(m, tuple):
                pitch[i0:i1] = np.linspace(m[0], m[1], i1 - i0)
            else:
                pitch[i0:i1] = m
                acc[i0] = 1.0
                vibz[min(i0 + int(.3 * fs), i1):i1] = 1.0
            amp[i0:i1] = v
            amp[max(i0, i1 - int(.025 * fs)):i1] *= .55
        t += d
    valid = ~np.isnan(pitch)
    idx = np.where(valid, np.arange(n), 0)
    np.maximum.accumulate(idx, out=idx)
    pitch = pitch[idx]
    pitch[np.isnan(pitch)] = pitch[valid][0]
    i_end = min(int(total * fs), n - 1)
    amp[i_end:] = amp[max(i_end - 1, 0)]
    p = smooth(pitch, glide, fs) - .35 * np.clip(decays(acc, .06, fs), 0, 1)
    a = smooth(amp, att, fs) * (1 + accent * decays(acc, .12, fs))
    a[i_end:] *= rc(n - i_end)[::-1]
    c = wobble(n, fs, 6.0, (.1, .6)) + vib * smooth(vibz, .35, fs) * np.sin(2 * np.pi * rng.uniform(4.8, 5.6) * tt)

    def boru(pp, cc, g):
        f = mtof(pp) * 2 ** (cc / 1200)
        ph = 2 * np.pi * np.cumsum(f) / fs + rng.uniform(0, 6.3)
        y = np.zeros(n)
        for k in range(1, 16):
            fk = f * k
            w = (1.0 / k ** .55) * (1 + 1.6 * np.exp(-((fk - 1350) / 450) ** 2)) * (fk < fs * .45)
            if k % 2 == 0:
                w = w * .8
            y += w * np.sin(k * ph + rng.uniform(0, 6.3))
        return g * y

    y = boru(p, c, 1.0)
    if bord is not None:
        y += boru(np.full(n, float(note(bord))), wobble(n, fs, 5.0, (.1, .5)), bord_g)
    y = y / 4.0 + breath * noise(n, 1200, 6000, fs, 2) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 3.1 * tt)))
    y = lp(y, cutoff, fs, 2) * a
    place(AUL, y, t0, gain=gain, pan=pan)
    if ad:
        _log(t0, ad, [(m if not isinstance(m, tuple) else m[0], d, v) for m, d, v in items if m is not None])


# ------------------------------------------------------------------------------- yeni çalgılar ve motifler (bu film)
def _tr(phrase, k):
    out = []
    for it in phrase:
        m = nn(it[0])
        if m is not None:
            m = (m[0] + k, m[1] + k) if isinstance(m, tuple) else m + k
        out.append((m,) + tuple(it[1:]))
    return out


def cift_aulos(t0, phrase, gain=.08, pan=0.0, bord='F3', ad=None, rel=.4):
    """Roma: iki aulos birlikte (ezgi + bir oktav altında ikinci çalgıcı, 22 ms geriden; bordun Fa). Az vibrato: soğuk, tören."""
    aulos(t0, phrase, gain=gain, pan=pan - .25, vib=2.5, bord=bord, bord_g=.28, cutoff=5200, rel=rel, ad=None)
    aulos(t0 + .022, _tr(phrase, -12), gain=gain * .5, pan=pan + .3, vib=2.0, cutoff=3800, breath=.06, rel=rel, ad=None)
    if ad:
        _log(t0, ad + ' (çift aulos)', [(nn(it[0]) if not isinstance(nn(it[0]), tuple) else nn(it[0])[0], it[1], 1)
                                        for it in phrase if it[0] is not None])


def saray(t0, t1, gain=.07, ped=.03, att=1.5, rel=2.0):
    """Saray zemini: Fa2-Do3 dron (üst katmanlarıyla) + yüksek boş beşli Do5-Sol5 (cam gibi, soğuk)."""
    dron('F2 C3', t0, t1, gain=gain, att=att, rel=rel)
    if ped:
        isik('C5 G5', t0, t1, gain=ped, att=att, rel=rel, cutoff=2800)


def toren(t0, t1, bar=1.5, vel=.1, f0=82):
    """Çerçeve davulda tören yürüyüşü: dum . tek tek (konuşmada yarı yarıya)."""
    t = t0
    while t < t1 - .05:
        for dt, kind, v in [(0, 'dum', 1.0), (.5, 'tek', .45), (.75, 'tek', .35)]:
            tx = t + dt * bar
            if tx < t1:
                s = .6 if speaking(tx) else 1.0
                fdrum(tx, kind, vel=vel * v * s * rng.uniform(.9, 1.05), f0=f0 if kind == 'dum' else 205, pan=.15, dur=.9)
        t += bar * rng.uniform(.98, 1.02)


def nabiz(t0, t1, period=1.4, vel=.1, f0=62):
    t = t0
    while t < t1 - .05:
        fdrum(t, 'dum', vel=vel * (.7 if speaking(t) else 1.0) * rng.uniform(.9, 1.05), f0=f0, dur=1.2)
        t += period * rng.uniform(.98, 1.02)


EPAF = {'çık': [('F4', .32), ('A4', .32), ('B4', .45), ('C5', 1.3)],
        'takılır': [('F4', .32), ('A4', .32), ('B4', 1.7)],
        'düş': [('C5', .5), ('B4', .5), ('A4', .6), ('F4', .28)],
        'iki': [('F3', .5), ('A3', 1.5)]}


def epaf(t, kind='çık', gain=.08, pan=.1, cift=True):
    ph = EPAF[kind]
    if cift:
        cift_aulos(t, ph, gain=gain, pan=pan, ad=f'EPAPHRODİTOS/{kind}', rel=.12 if kind == 'düş' else .4)
    else:
        aulos(t, ph, gain=gain, pan=pan, vib=2.5, bord='F3', bord_g=.25, ad=f'EPAPHRODİTOS/{kind}')


def seneca(t, gain=.06, pan=.3):
    aulos(t, [('A4', 1.0), (('A4', 'G4'), .3), ('G4', 1.6)], gain=gain, pan=pan, vib=3, bord='D4', bord_g=.5, ad='SENECA')


def gergin_tel(t0, t1, m0=52.0, m1=58.5, p0=.26, p1=.09, v0=.06, v1=.15, ad='BACAK/gergin'):
    """Gergin tek tel: tremolo; perde m0'dan m1'e (çeyrek seslerle) yükselir, sıklık ve parlaklık artar."""
    t, k = t0, 0
    while t < t1 - .02:
        x = (t - t0) / max(t1 - t0, 1e-3)
        m = m0 + (m1 - m0) * x ** 1.25
        v = (v0 + (v1 - v0) * x) * (.8 if speaking(t) else 1.0) * rng.uniform(.85, 1.0)
        lyre(t, m, vel=v, t60=.5 + .3 * x, bright=.38 + .35 * x, damp=.55, pan=-.1 + .06 * np.sin(k), detune=1.0 + 4 * x)
        t += (p0 + (p1 - p0) * x) * rng.uniform(.93, 1.07)
        k += 1
    if ad:
        _log(t0, ad, [(m0, 0, 1), (m1, 0, 1)])


def gerilim(t0, t1, m0, m1, gain=.04):
    """Telin bir oktav üstünde ince, sürekli gerilim tonu (telefon bandı için): iki ses, yavaş vuru; sonda kesilir."""
    fs = STR.fs
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    x = tt / (t1 - t0)
    f = mtof(m0 + (m1 - m0) * x ** 1.25)
    y = 0
    for c in (-5, 5):
        ph = 2 * np.pi * np.cumsum(f * 2 ** (c / 1200)) / fs + rng.uniform(0, 6.3)
        y = y + np.sin(ph) + .3 * np.sin(2 * ph) + .12 * np.sin(3 * ph)
    e = env_ar(n, fs, 1.5, .03) * (.4 + .6 * x)
    place(STR, y * e * .5, t0, gain=gain, pan=.1)


def kopma(t, m=58.5):
    """Tel kopar: çok kısa, parlak bir koparma ve aşağı kıvrılan bir 'tıng' (kemik sesi değil, tel sesi)."""
    lyre(t, m + 12, vel=.1, t60=.18, bright=.9, damp=.15, dur=.2, pan=-.05)
    n = int(.09 * SR)
    tt = np.arange(n) / SR
    f = mtof(m + 24) * (.35 + .65 * np.exp(-tt / .02))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .022) * np.minimum(1, tt / .0005)
    place(FX, y, t, gain=.05, pan=-.05)
    _log(t, 'BACAK/kopar', [(m, 0, 1)])


def bacak_coz(t1, t2, t3, vel=.15, ad='BACAK/çözülüş'):
    """Gerilimsiz: telin hiç ulaşamadığı Si3'e varılır; Mi3 Si3 Mi4 (Sokrates'in YERİNDE beşlisi)."""
    for t, m in [(t1, 'E3'), (t2, 'B3'), (t3, 'E4')]:
        lyre(t, m, vel=vel, t60=4.5, bright=.42, damp=.5, pan=-.05)
    _log(t1, ad, [(note('E3'), 0, 1), (note('B3'), 0, 1), (note('E4'), 0, 1)])


def ayir(t_ic, t_dis, vel=.14):
    """AYIRMAK: Mi4 tınlar (elimizde) · Fa4 boğulur (elimizde değil)."""
    lyre(t_ic, 'E4', vel=vel, t60=4.0, damp=.45, bright=.5, pan=-.2)
    lyre(t_dis, 'F4', vel=vel * .9, t60=.25, dur=.3, damp=.95, bright=.4, pan=.25)
    _log(min(t_ic, t_dis), 'AYIRMAK', [(note('E4'), 0, 1), (note('F4'), 0, 1)])


def kandil(t, beat=.5, vel=.14, son=False):
    ph = [('A3', 1.0), ('C4', 1.0), ('E4', 1.6), ('D4', 2.4)] + ([('E4', 3.0)] if son else [])
    _log(t, 'KANDİL' + ('/son' if son else '') + ' (lir)', [(note(m), d, 1) for m, d in ph])
    for i, (m, d) in enumerate(ph):
        lyre(t, m, vel=vel * (1.0 if i < 2 else .9) * (.75 if speaking(t) else 1.0), t60=3.5, bright=.36, damp=.5, pan=-.1)
        t += d * beat


def aksak(t0, t1, root='A3', e=.17, vel=.075, tef=False, ad=None):
    """AKSAK (7/8 = 2+2+3): topal adamın okulu. Kök, beşli, üçlü/dörtlü sırayla; son vuruş uzun."""
    r = note(root)
    t, b = t0, 0
    if ad:
        _log(t0, ad, [(r, 0, 1), (r + 7, 0, 1), (r + 3, 0, 1)])
    while t < t1 - .05:
        for k, (dt, off, v) in enumerate([(0, 0, 1.0), (2, 7, .7), (4, 3 if b % 2 == 0 else 5, .8)]):
            tx = t + dt * e
            if tx >= t1:
                break
            s = .7 if speaking(tx) else 1.0
            lyre(tx, r + off + (12 if k else 0), vel=vel * v * s * rng.uniform(.85, 1.0), t60=1.1, damp=.62, bright=.42,
                 pan=-.25 + .25 * k)
            if tef and not speaking(tx):
                fdrum(tx, 'dum' if k == 0 else 'tek', vel=.05 if k == 0 else .03, f0=96 if k == 0 else 220, pan=.25, dur=.6)
        t += 7 * e * rng.uniform(.99, 1.01)
        b += 1


# ------------------------------------------------------------------------------- A: kanca (0-41 sn)
def a_kanca():
    """A: ilk kare tek tel; A01 'tutmuş'tan gergin tel (perde yükselir), A03 'kırılıyor'da kopar ve susar;
    'söylemiştim'de aynı tel sakin. A04 herkes anlatıyor; A06 'efendisine'de sarayın rengi ilk kez, uzakta."""
    kr = W('A03', 'kırılıyor')
    dron('E2 B2', 0.0, kr + .3, gain=.1, att=2.0, rel=.2)
    tel(0.1, 'E4', vel=.2, t60=3.5)
    gergin_tel(W('A01', 'tutmuş'), kr, 52.0, 58.5)
    gerilim(W('A01', 'büküyor'), kr + .02, 64.0, 70.5, gain=.035)
    kopma(kr, 58.5)
    # sessizlik (master_gain) ~11,3-12,9; dron ve tel döner
    dron('E2 B2', 12.85, S('A05') + 1.5, gain=.09, att=1.0, rel=2.0)
    tel(W('A03', 'söylemiştim'), 'E4', vel=.19, t60=4.5)
    _log(W('A03', 'söylemiştim'), 'BACAK/sakin', [(note('E4'), 0, 1)])
    for k, p in enumerate([-.6, .6, 0.0]):                               # herkes anlatıyor: aynı sahne üç vazoda
        lyre(W('A04', 'herkes') + k * .28, 'E4', vel=.08, t60=2.5, pan=p)
    lyre(W('A04', 'ama'), 'F3', vel=.12, t60=2.5, damp=.7)              # vazo ostrakon gibi çatlar
    tel(W('A04', 'anlatmıyor'), 'B3', vel=.11)
    arp(S('A05') + .2, W('A05', 'romada') - .2, ['E3', 'B3', 'E4', 'G4'], (0, 1, 2, 1, 3, 1), .5, vel=.08, bright=.42)
    lyre(W('A05', 'köle'), 'F3', vel=.11, t60=2.5, damp=.65)
    tel(W('A05', 'filozof'), 'E4', vel=.14)
    dron('E2 B2', S('A06') - 1.0, W('B01', 'sarayı') + .6, gain=.085, att=1.5, rel=1.2)
    gergin_tel(W('A06', 'bacağı'), W('A06', 'büken') + .45, 52.0, 53.5, p0=.22, p1=.16, v0=.05, v1=.07, ad='BACAK/anı')
    aulos(W('A06', 'efendisine') + .1, [('B4', 1.8)], gain=.035, pan=.45, vib=2, bord='F4', bord_g=.4, ad='SARAY/ilk renk')
    tel(W('A06', 'kırdı'), 'B3', vel=.13, t60=4.0)
    seyrek(Se('A06') + .6, W('B01', 'sarayı') - .3, ['E3', 'B3'], period=1.2, vel=.07)


# ------------------------------------------------------------------------------- B: efendi (41-108 sn)
def b_efendi():
    """B: 'sarayı'nda renk değişir: çift aulos, tören davulu, soğuk beşli. Ders odası anlarında Yunan teli araya girer."""
    ts = W('B01', 'sarayı')
    saray(ts - .2, W('B11', 'bacağından') + .5, gain=.065, ped=.028, att=.8)
    cift_aulos(ts, [('C5', .22), ('F4', .22), ('A4', .3), ('C5', 1.0)], gain=.06, ad='SARAY/tören')
    toren(W('B01', 'koridorlarda'), Se('B02') + .3, bar=1.5, vel=.09)
    epaf(W('B01', 'epaphroditos') + .05, 'çık', gain=.075)
    tel(W('B02', 'köleydi'), 'E4', vel=.13)                              # profil bir an kil renginde: köle
    aulos(W('B02', 'azatlı'), [('C5', .7)], gain=.04, vib=2, ad=None)
    # B03-B04: ders odasındaki pano
    tel(W('B03', 'efendisi'), 'E4', vel=.12)
    tel(W('B03', 'nasıl'), 'B3', vel=.12, t60=3.5)
    for k in range(2):
        lyre(W('B04', 'iki') + k * .2, 'E4', vel=.08, t60=1.5)
    # B05-B08: saray sahneleri (hafif alay)
    toren(S('B05'), Se('B08'), bar=1.6, vel=.07)
    aulos(W('B05', 'satıyor'), [('A4', .3), (('A4', 'G4'), .2), ('G4', .6)], gain=.04, vib=2, ad=None)
    cift_aulos(W('B06', 'ayakkabıcısı') + .1, [('F4', .2), ('A4', .2), ('C5', .8)], gain=.05, ad='SARAY/tören (alay)')
    aulos(W('B07', 'danışıyor'), [('C5', .4), (('C5', 'B4'), .25), ('B4', .8)], gain=.045, vib=2, ad=None)
    aulos(W('B08', 'ağlıyor'), [('A4', .4), ('G4', .4), ('F4', .9)], gain=.04, vib=6, ad='SARAY/sahte ağıt')
    fdrum(W('B08', 'milyon'), 'dum', vel=.09, f0=82)
    fdrum(W('B08', 'milyon') + .18, 'tek', vel=.05, f0=210)
    # B09 ders: öğrenciler gülüyor (Yunan teli)
    pizz(W('B09', 'gülüyor'), 'B4', vel=.09, t60=.6)
    pizz(W('B09', 'gülüyor') + .14, 'E5', vel=.08, t60=.6)
    tel(W('B09', 'hayır'), 'E3', vel=.12, t60=3.0)
    aulos(W('B10', 'zavallı'), [('A4', .5), (('A4', 'G4'), .3), ('G4', .9)], gain=.04, vib=5, ad=None)
    pizz(W('B11', 'alayla'), 'G4', vel=.07, t60=.5)
    gergin_tel(W('B11', 'bacağından') - .05, W('B11', 'bacağından') + .9, 52.0, 53.0, p0=.2, p1=.15, v0=.06, v1=.08, ad='BACAK/anı')
    dron('E2 B2', W('B11', 'bacağından') + .2, S('C01') + .8, gain=.075, att=1.2, rel=1.5)
    tel(Se('B11') + .4, 'E4', vel=.1)


# ------------------------------------------------------------------------------- C: komplo (110-185 sn)
def c_komplo():
    """C: saray gece: Fa-Si tritone, yavaş davul nabzı; üç kapı; Seneca ekimi; idamda müzik çekilir, 'uzatıyor'da tek tel.
    C08-C10 ders odası: zorbanın tehdidi davulda, Epiktetos'un cevabı telde; 'ayırmak'ta AYIRMAK."""
    saray(S('C01') - .5, S('C05') + .5, gain=.07, ped=0, att=1.0, rel=1.5)
    isik('F4 B4', S('C01'), S('C05') + .8, gain=.025, att=2.0, rel=1.5, cutoff=2400)        # Lidya'nın tritone'u
    nabiz(S('C01') + .3, S('C05') - .3, period=1.4, vel=.1)
    epaf(W('C02', 'epaphroditos') + .1, 'çık', gain=.06)
    for k in range(3):                                                  # komplocular birer birer: üç kapı
        tok(W('C03', 'öldürülüyor') + .05 + k * .6, vel=.12 - .02 * k, f0=66)
    seneca(We('C03', 'senecaya') + .05, gain=.055)
    # C05: idam (Epiktetos'un anlatısı): neredeyse yalnız ince ped; darbe yumuşak, kılıç yok; 'uzatıyor'da tel
    isik('F4 B4', S('C05') + .3, Se('C05') + .5, gain=.016, att=1.0, rel=1.0, cutoff=2000)
    dron('F2', S('C05'), Se('C05') + .3, gain=.05, att=1.0, rel=.8, ust=.8)
    tok(W('C05', 'vuruyor'), vel=.1, f0=58)
    tel(W('C05', 'uzatıyor'), 'E4', vel=.15, t60=4.5)
    # C06-C07: 'efendine söylerim'
    saray(Se('C05') + .3, S('C08') + .3, gain=.065, ped=.02, att=1.5, rel=1.5)
    nabiz(S('C06') + .5, W('C06', 'söylerim'), period=1.5, vel=.07)
    tel(W('C06', 'söylerim'), 'E4', vel=.14)
    epaf(Se('C06') - .4, 'takılır', gain=.05, cift=False)
    aulos(W('C07', 'efendin') + .1, [('B4', 2.2)], gain=.04, pan=-.3, vib=1.5, ad='SARAY/halka söner')
    # C08-C10: ders odası, hayalî sorgu
    dron('E2 B2', S('C08') - .4, S('D01') + .5, gain=.08, att=1.2, rel=1.5)
    tok(W('C08', 'zorba'), vel=.15)
    tok(W('C09', 'zincire'), vel=.13)
    tel(W('C09', 'bacağımı'), 'E3', vel=.13, t60=3.5)
    tel(W('C09', 'irademe'), 'E4', vel=.13)
    tel(W('C09', 'zeus'), 'B4', vel=.09)
    tok(W('C10', 'hapse'), vel=.12)
    tel(W('C10', 'bedenimi'), 'E3', vel=.11, t60=3.0)
    ayir(W('C10', 'elinde'), W('C10', 'olmayanı'))
    seyrek(Se('C10') + .5, S('D01') - .3, ['B3', 'E3'], period=1.2, vel=.07)


# ------------------------------------------------------------------------------- D: Nero'nun son gecesi (187-224 sn)
def d_gece():
    """D: efendinin son görevi: EPAPHRODİTOS tam çıkar (doruk). Kaçış: davul nabzı hızlanır; 'kıyıyor'da kapı, ışık söner,
    müzik kısa susar; 'Epaphroditos'ta motif alçakta iki ses. D05 Yunan dünyasına dönüş: özgürlük, ders."""
    saray(S('D01') - .6, W('D03', 'kıyıyor') + .3, gain=.07, ped=.022, att=1.2, rel=.3)
    epaf(Se('D01') + .05, 'çık', gain=.08)
    aulos(W('D02', 'çöküyor') + .1, [('C5', .45), ('A4', .45), ('F4', 1.2)], gain=.045, vib=2, ad='SARAY/ışıklar söner')
    nabiz(W('D02', 'kaçıyor'), W('D03', 'kıyıyor') - .05, period=.62, vel=.07, f0=70)
    aulos(W('D02', 'epaphroditos') + .1, [('F4', 1.2)], gain=.035, pan=.4, vib=2, ad=None)
    # sessizlik (master_gain) 'kıyıyor' sonrası ~1 sn
    ky = W('D03', 'kıyıyor')
    saray(ky + 1.3, Se('D04') + .6, gain=.06, ped=0, att=1.0, rel=1.2)
    epaf(W('D03', 'epaphroditos'), 'iki', gain=.06, cift=False)
    tok(W('D04', 'bedelini'), vel=.12, f0=58)
    aulos(W('D04', 'bedelini') + .2, [('B3', 2.4)], gain=.035, vib=1.5, ad=None)
    # D05-D06: Yunan dünyası
    dron('E2 B2', S('D05') - .6, S('E01') + .6, gain=.08, att=1.5, rel=1.5)
    tel(W('D05', 'özgürlüğüne'), 'E4', vel=.15, t60=4.0)
    lyre(W('D05', 'söylemiyor'), 'D4', vel=.08, t60=1.2)
    lyre(W('D05', 'söylemiyor') + .25, 'E4', vel=.08, t60=1.8)
    arp(W('D06', 'felsefe') - .2, S('E01') - .3, ['E3', 'B3', 'E4', 'G4'], (0, 1, 2, 1, 3, 1), .45, vel=.08, bright=.45)


# ------------------------------------------------------------------------------- E: sürgün (225-277 sn)
def e_surgun():
    """E: Domitianus (saray, sert); 'filozof'ta tek tel; deniz (sallanan lir), topal adam; 'gülerek'te hafif çıkış (tepki).
    E06-E07 eski efendi: EPAPHRODİTOS düşer, 'öldürtüyor'da kesilir. E08 kesişme: aulos iner, lir çıkar."""
    saray(S('E01') - .4, S('E04') + .5, gain=.07, ped=.022, att=1.0, rel=1.5)
    tok(W('E01', 'mal'), vel=.16, f0=62)
    cift_aulos(W('E02', 'domitianus') + .05, [('F3', .3), ('C4', .3), ('B3', 1.1)], gain=.06, ad='SARAY/Domitianus')
    tok(W('E02', 'domitianus'), vel=.14, f0=60)
    aulos(W('E02', 'kovuyor') + .1, [('B3', .4), ('A3', .4), ('F3', 1.0)], gain=.04, vib=2, ad=None)
    tel(W('E03', 'filozof'), 'E4', vel=.16, t60=4.0)
    # E04: deniz ve topal adam
    dron('E2 B2', S('E04') - .8, S('E06') + .5, gain=.08, att=1.5, rel=1.5)
    for k in range(2):                                                   # topal: uzun-kısa
        lyre(W('E04', 'topal') + k * .34, 'E3' if k == 0 else 'B3', vel=.07, t60=1.0, damp=.6)
    t = W('E04', 'denizi')
    while t < W('E04', 'nikopolise') - .2:                                # sallanan lir (6/8)
        for dt, m, v in [(0, 'E3', 1.0), (.3, 'B3', .6), (.6, 'E4', .7), (.9, 'B3', .5)]:
            lyre(t + dt, m, vel=.065 * v * (.8 if speaking(t + dt) else 1), t60=1.6, bright=.4, pan=-.2 + .4 * (dt / .9))
        t += 1.2
    strum(W('E04', 'nikopolise'), ['E3', 'B3', 'E4'], vel=.08, t60=3.5, spread=.05)
    tel(W('E05', 'sürgüne'), 'E4', vel=.12)
    mel_lyre(W('E05', 'gülerek'), [(note(m), .13, 1) for m in ['E4', 'G4', 'A4', 'B4']], .07, pan=.15, bright=.55)
    _log(W('E05', 'gülerek'), 'TEPKİ/gülerek (lir)', [(note(m), 0, 1) for m in ['E4', 'G4', 'A4', 'B4']])
    seyrek(Se('E05') + .3, S('E06') + .3, ['B3'], period=2, vel=.07)
    # E06-E07: sıra eski efendide
    saray(W('E06', 'efendisine') - .3, W('E07', 'öldürtüyor') + .6, gain=.07, ped=.024, att=1.0, rel=.6)
    nabiz(W('E06', 'efendisine'), W('E07', 'sürgüne'), period=1.4, vel=.08)
    epaf(W('E07', 'sürgüne') - .05, 'düş', gain=.07)
    t_od = W('E07', 'öldürtüyor')
    isik('F4', t_od + .6, S('E08') + .4, gain=.012, att=.8, rel=1.0, cutoff=1800)
    tok(W('E07', 'yirmi'), vel=.08, f0=58)
    tok(W('E07', 'yedi'), vel=.07, f0=58)
    # E08: iki eski köle: biri saraydan iner, öteki sürgünden çıkar
    saray(S('E08') - .3, W('E08', 'öteki') + .4, gain=.06, ped=.02, att=1.0, rel=.8)
    aulos(W('E08', 'saraydan'), [('C5', .5), ('B4', .45), ('A4', .45), ('F4', .5), ('C4', .5), ('B3', .6)], gain=.045, vib=2,
          bord='F3', bord_g=.2, rel=.3, ad='KESİŞME/iner (aulos)')
    dron('E2 B2', W('E08', 'öteki') - .2, S('F01') + .8, gain=.085, att=1.2, rel=1.5)
    mel_lyre(W('E08', 'sürgünden'), [(note(m), d, 1) for m, d in [('E3', .3), ('B3', .3), ('E4', .3), ('G4', .3), ('B4', 1.5)]],
             .1, pan=-.1, bright=.48)
    _log(W('E08', 'sürgünden'), 'KESİŞME/çıkar (lir)', [(note(m), 0, 1) for m in ['E3', 'B3', 'E4', 'G4', 'B4']])


# ------------------------------------------------------------------------------- F: okul (278-360 sn)
def f_okul():
    """F: Nikopolis: La merkezli, AKSAK okul ritmi (topal). AYIRMAK F05-F06; kandil gecesi (F07) KANDİL ilk kez;
    bebek (F10) KANDİL ninni gibi; F12 'Sokrates'te MÜZİK YAP alıntısı."""
    dron('A2 E3', S('F01') - 1.0, S('F07') + .5, gain=.075, att=1.5, rel=1.5)
    tel(W('F01', 'ulaştı'), 'A4', vel=.11)
    aksak(W('F02', 'ders'), Se('F02') + .4, 'A3', vel=.08, tef=True, ad='AKSAK (lir, 7/8)')
    aksak(Se('F02') + .4, W('F03', 'arrianos') - .2, 'A3', vel=.06)
    tel(W('F03', 'arrianos'), 'A4', vel=.12)
    aksak(W('F03', 'tarihçi'), W('F04', 'kelimeleriyle') - .3, 'A3', vel=.055)
    tel(W('F04', 'kelimeleriyle'), 'E4', vel=.13, t60=3.5)
    ayir(W('F05', 'elimizde'), W('F05', 'değil'))
    for w, m in [('düşündüğümüz', 'A3'), ('istediğimiz', 'C4'), ('kaçındığımız', 'E4')]:
        lyre(W('F06', w), m, vel=.08, t60=3.0, damp=.5)
    for w, m in [('bedenimiz', 'F4'), ('malımız', 'D4'), ('ünümüz', 'B3')]:
        lyre(W('F06', w), m, vel=.075, t60=.25, dur=.3, damp=.95)
    ayir(W('F06', 'elimizde'), W('F06', 'değil'), vel=.1)
    # F07-F08: gece, ev, demir kandil
    dron('A2 E3', S('F07') - .3, Se('F08') + .8, gain=.06, att=1.5, rel=1.5, ust=1.1)
    tel(S('F07') + .2, 'E4', vel=.09)
    lyre(W('F07', 'çalınıyor'), 'F3', vel=.11, t60=2.5, damp=.7)
    kandil(Se('F07') - .05, beat=.42, vel=.12)
    pizz(W('F08', 'iyiydi'), 'B4', vel=.06, t60=.5)
    pizz(W('F08', 'iyiydi') + .14, 'E5', vel=.05, t60=.5)
    lyre(W('F08', 'hırsız', 1), 'F3', vel=.09, t60=2.5, damp=.7)
    # F09: Stoacılık buradan başlar
    dron('A2 E3', S('F09') - .3, S('F10') + .6, gain=.07, att=1.2, rel=1.5)
    aksak(S('F09') + .1, W('F09', 'gücümüzün') - .2, 'A3', vel=.055)
    ayir(W('F09', 'ayırmak'), W('F09', 'ayırmak') + .38, vel=.12)
    # F10-F11: yalnız; bebek
    dron('A2 E3', S('F10') - .3, S('F12') + .6, gain=.065, att=1.5, rel=1.5)
    tel(W('F10', 'yalnız'), 'A3', vel=.11, t60=3.0)
    kandil(W('F10', 'bebeği', 1) - .1, beat=.38, vel=.1)
    seyrek(S('F11') + .3, S('F12'), ['E3', 'A3'], period=1.6, vel=.07)
    # F12: Sokrates (seri bağı)
    dron('E2 B2', S('F12') - .5, S('G02') + .5, gain=.075, att=1.5, rel=1.5)
    seyrek(S('F12') + .5, W('F12', 'sokrates') - .3, ['E3', 'B3', 'A3'], period=2.0, vel=.07)
    muzik(We('F12', 'sokrates') + .1, 'E4', beat=.42, vel=.17)


# ------------------------------------------------------------------------------- G: peki bacak? (362-471 sn)
def g_bacak():
    """G: kaynaklar: seyrek, alçak; gergin tel yalnız anı olarak (G01, G07, G12 yakınan). G11'de Sokrates: iki ses + YERİNDE.
    G12 'Köle!': aynı tel gevşek; G13 AYIRMAK; G15 BACAK çözülüşü (Mi3 Si3 Mi4)."""
    gergin_tel(W('G01', 'bacak') - .1, W('G01', 'bacak') + 1.0, 52.0, 54.0, p0=.2, p1=.12, v0=.07, v1=.1, ad='BACAK/anı')
    seyrek(S('G02') + .3, W('G03', 'kayboldu') - .3, ['E3', 'B3', 'A3', 'B3'], period=2.2, vel=.08)
    tel(W('G02', 'kelsos'), 'B3', vel=.12)
    dron('E2 B2', S('G02') - .3, S('G05') + .5, gain=.075, att=1.5, rel=1.5)
    lyre(W('G03', 'kayboldu'), 'F3', vel=.09, t60=2.5, damp=.7)
    tel(W('G03', 'kaldı'), 'E4', vel=.11)
    aulos(W('G04', 'efendisi'), [('B4', 1.8)], gain=.03, pan=-.4, vib=1.5, bord='F4', bord_g=.4, ad='SARAY/adsız efendi')
    dron('E2 B2', S('G05') - .3, S('G08') + .5, gain=.075, att=1.2, rel=1.5)
    seyrek(S('G05') + .2, W('G05', 'topal') - .3, ['E3', 'B3', 'A3'], period=2.0, vel=.07)
    aksak(W('G05', 'topal'), W('G05', 'topal') + 2.2, 'E3', e=.18, vel=.06, ad='AKSAK/topal (lir)')
    lyre(W('G06', 'hastalık'), 'F3', vel=.1, t60=2.5)
    gergin_tel(W('G07', 'işkence'), W('G07', 'işkence') + .8, 52.0, 53.0, p0=.18, p1=.14, v0=.05, v1=.06, ad='BACAK/anı')
    strum(W('G07', 'yatağı'), ['A3', 'C4', 'E4'], vel=.08, t60=3.5, spread=.06, bright=.36)
    lyre(W('G08', 'kelsosa'), 'E4', vel=.1, pan=-.6)
    lyre(W('G08', 'hastalığa'), 'A3', vel=.1, pan=.6, bright=.36)
    dron('E2 B2', S('G09') - .4, S('G11') + .5, gain=.075, att=1.2, rel=1.5)
    tel(W('G09', 'tek'), 'E4', vel=.12)
    aulos(W('G09', 'epaphroditos') + .1, [('F4', 1.6)], gain=.03, pan=.4, vib=1.5, ad='EPAPHRODİTOS/soluk')
    seyrek(S('G10') + .4, W('G10', 'söylemeden') - .3, ['B3', 'E3', 'A3'], period=2.0, vel=.07)
    tel(W('G10', 'söylemeden'), 'E4', vel=.1)
    # G11: Sokrates hapiste değildi: isteyerek kalıyordu
    dron('E2 B2', S('G11') - .4, Se('G15') + 1.5, gain=.08, att=1.5, rel=2.0)
    muzik(W('G11', 'sokratesi'), 'E4', beat=.4, vel=.12, parca=2)
    yerinde(W('G11', 'kalıyordu'), vel=.12)
    # G12: 'Bacağım sakat kaldı!' (gergin) → 'Köle!' (aynı tel, gevşek)
    gergin_tel(W('G12', 'bacağım') - .1, W('G12', 'köle') - .02, 52.0, 55.0, p0=.18, p1=.1, v0=.06, v1=.11, ad='BACAK/yakınan')
    tel(W('G12', 'köle'), 'E3', vel=.17, t60=4.5, damp=.5)
    _log(W('G12', 'köle'), 'BACAK/gevşek', [(note('E3'), 0, 1)])
    tel(W('G12', 'kızacaksın'), 'E4', vel=.12)
    ayir(W('G13', 'iradenin'), W('G13', 'engelidir'), vel=.12)
    for k in range(2):
        lyre(W('G14', 'topaldı') + k * .34, 'E3' if k == 0 else 'B3', vel=.07, t60=1.0, damp=.6)
    tel(W('G14', 'bacağıyla'), 'E3', vel=.1, t60=3.0)
    # G15: ben şunu düşünüyorum
    aulos(W('G15', 'efendi'), [('B3', 1.0)], gain=.025, pan=-.5, vib=1.5, ad=None)
    lyre(W('G15', 'hastalık'), 'A3', vel=.08, pan=.5)
    bacak_coz(W('G15', 'bacak'), W('G15', 'elinde'), W('G15', 'şeydi'), vel=.15)
    tel(W('G15', 'değildi'), 'E4', vel=.13, t60=4.5)


# ------------------------------------------------------------------------------- H: kandil (473-547 sn)
def h_kandil():
    """H: sıcak, tek çalgı (lir) ve alçak La dronu; az nota. Zalim/saray yalnız soluk bir aulos anısı.
    H07 sonrası KANDİL (açık); H08'de Seneca uzakta; bitiş ekranında KANDİL/son ve gerilimsiz bacak."""
    dron('A2 E3', Se('G15') + .4, DUR, gain=.06, att=2.5, rel=3.0, ust=1.1)
    kandil(We('H01', 'kandil') + .1, beat=.45, vel=.14)
    lyre(W('H02', 'drahmi'), 'A3', vel=.07, t60=2.5)
    pizz(W('H03', 'gülüyor'), 'B4', vel=.055, t60=.5)
    pizz(W('H03', 'gülüyor') + .15, 'E5', vel=.045, t60=.5)
    aulos(W('H04', 'zalim'), [('B4', 1.6)], gain=.025, pan=-.45, vib=1.5, bord='F4', bord_g=.45, ad='SARAY/zalim')
    lyre(W('H05', 'hastalığın'), 'A3', vel=.08, pan=.4)
    lyre(W('H05', 'hastalığın') + .25, 'E4', vel=.07, pan=.4)
    tel(W('H05', 'hayatıdır'), 'E4', vel=.12, t60=4.5)
    tel(W('H06', 'köleydi'), 'E4', vel=.09)
    aulos(W('H06', 'neronun'), [('F4', 1.2)], gain=.022, pan=.45, vib=1.5, ad=None)
    tel(W('H06', 'söylemiyor'), 'A3', vel=.09, t60=3.0)
    # H07: son soru; müzik yalnız dron. Ardından KANDİL açık.
    kandil(We('H07', 'koyarsın') + .55, beat=.36, vel=.13)
    seneca(W('H08', 'senecanın'), gain=.028, pan=.5)
    # bitiş ekranı kuyruğu
    t = Se('H08') + .4
    isik('A3 E4', t - .5, DUR, gain=.03, att=2.5, rel=4.0, cutoff=1600)
    kandil(t, beat=.62, vel=.15, son=True)
    bacak_coz(t + 7.0, t + 7.9, t + 8.8, vel=.1, ad='BACAK/çözülüş (kuyruk)')
    tel(DUR - 5.0, 'E4', vel=.1, t60=4.5)


SECTIONS = [a_kanca, b_efendi, c_komplo, d_gece, e_surgun, f_okul, g_bacak, h_kandil]


# =============================================================================== efektler (STEM=efekt → audio/efekt.wav; KIRIK=sessiz → efekt_sessiz.wav)
def _stickslip(n, fs, rate, formants):
    ph = np.cumsum(rate) / fs
    imp = np.zeros(n)
    imp[np.nonzero(np.diff(np.floor(ph)) > 0)[0]] = 1.0
    imp *= rng.uniform(.4, 1.0, n)
    y = np.zeros(n)
    for f0, r in formants:
        w = 2 * np.pi * f0 / fs
        y += lfilter([1.0], [1, -2 * r * np.cos(w), r * r], imp) * (1 - r)
    return y / (np.abs(y).max() + 1e-9)


def gicirti(t0, t1, vel=.08, pan=.1):
    """Bükülen bacak: kumaş sürtünmesi + tahta/eklem gıcırtısı (yapış-kay), yavaş yavaş sıklaşır; t1'de kesilir. Abartısız."""
    fs = SR
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    tt = np.arange(n) / fs
    x = tt / (t1 - t0)
    rate = 4 + 22 * x ** 1.6 + 3 * noise(n, None, 3, fs)
    y = _stickslip(n, fs, np.maximum(rate, 1), [(310, .993), (640, .99), (1150, .985)])
    y = y * (.25 + .75 * x ** 1.3)
    rustle = noise(n, 900, 4200, fs, 2) * (.5 + .5 * np.tanh(2 * noise(n, None, 6, fs))) * .25 * (.3 + .7 * x)
    e = env_ar(n, fs, .6, .006)
    place(FX, (y + rustle) * e, t0, gain=vel, pan=pan)


def bogu_darbe(t, vel=.3, f0=150, f1=72, lpf=900, pan=0.0):
    """Boğuk tahta darbe: kalın tahtaya keçeyle vurulmuş gibi; tiz çatırtı yok (kemik sesi değil)."""
    n = int(.7 * SR)
    tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt / .03)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .09)
    y += .55 * noise(n, None, 700, SR, 2) * np.exp(-tt / .018)
    y += .35 * np.sin(2 * np.pi * 46 * tt) * np.exp(-tt / .22)                 # sarsıntı
    y = lp(y * np.minimum(1, tt / .0015), lpf, SR, 2)
    place(FX, y / (np.abs(y).max() + 1e-9), t, gain=vel, pan=pan)


def catla(t, vel=.12, pan=.1):
    """Çömlek (ostrakon) çatlar: 3-5 kısa çıtırtı + kil tınısı."""
    for k, dt in enumerate(np.sort(rng.uniform(0, .09, rng.integers(3, 6)))):
        n = int(.06 * SR)
        tt = np.arange(n) / SR
        y = noise(n, 1500, 6500, SR, 2) * np.exp(-tt / .0018)
        y += .4 * np.sin(2 * np.pi * rng.uniform(1300, 2600) * tt) * np.exp(-tt / .015)
        place(FX, y * np.minimum(1, tt / .0003), t + dt, gain=vel * rng.uniform(.5, 1.0), pan=pan + rng.uniform(-.1, .1))


def kil(t, vel=.1, pan=0.0):
    """Kil parça yere/masaya değer: tık + kısa kil tınısı + küçük sekme."""
    for k, (dt, v) in enumerate([(0, 1.0), (.11, .35)]):
        n = int(.2 * SR)
        tt = np.arange(n) / SR
        y = noise(n, 1200, 6000, SR, 2) * np.exp(-tt / .0025)
        y += .45 * (np.sin(2 * np.pi * rng.uniform(900, 1300) * tt) * np.exp(-tt / .03) + .5 * np.sin(2 * np.pi * rng.uniform(2000, 2600) * tt) * np.exp(-tt / .02))
        y += .3 * np.sin(2 * np.pi * rng.uniform(180, 240) * tt) * np.exp(-tt / .025)
        place(FX, y * np.minimum(1, tt / .0004), t + dt, gain=vel * v, pan=pan)


def nal(t0, t1, vel=.1, pan0=.6, pan1=.25):
    """Uzakta atlılar: dörtnal (üç toynak + ara), toprakta boğuk; yaklaştıkça yükselir ve parlaklaşır."""
    t = t0
    while t < t1:
        x = (t - t0) / max(t1 - t0, 1e-3)
        g = vel * (.15 + .85 * x ** 1.5)
        for dt in (0, .085, .17):
            n = int(.15 * SR)
            tt = np.arange(n) / SR
            y = np.sin(2 * np.pi * np.cumsum(70 + 40 * np.exp(-tt / .01)) / SR) * np.exp(-tt / .04)
            y += .6 * noise(n, None, 400 + 1400 * x, SR, 2) * np.exp(-tt / .015)
            place(FX, y * np.minimum(1, tt / .001), t + dt + rng.normal(0, .006), gain=g * rng.uniform(.7, 1.0),
                  pan=pan0 + (pan1 - pan0) * x)
        t += .42 * rng.uniform(.96, 1.04)


def deniz(t0, t1, vel=.07):
    """Deniz ve küçük gemi: dalga kabarması (yavaş), köpük, gövdede ara ara tahta gıcırtısı."""
    fs = SRL
    n = int((t1 - t0) * fs)
    tt = np.arange(n) / fs
    sw = (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * tt / 4.3 + 1.0)) ** 2)
    sw2 = (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * tt / 3.7 + 2.5)) ** 2)
    e = env_ar(n, fs, 1.2, 1.5)
    L = noise(n, 60, 900, fs, 2) * sw + .3 * noise(n, 1500, 5500, fs, 2) * sw ** 3
    R = noise(n, 60, 900, fs, 2) * sw2 + .3 * noise(n, 1500, 5500, fs, 2) * sw2 ** 3
    place(DRONE, np.stack([L, R], 1) * e[:, None], t0, gain=vel)
    for tc in np.sort(rng.uniform(t0 + .6, t1 - 1.2, 3)):                    # gövde gıcırtısı
        m = int(.7 * SR)
        tm = np.arange(m) / SR
        rate = 9 + 10 * np.sin(np.pi * tm / .7) + 2 * noise(m, None, 4, SR)
        y = _stickslip(m, SR, np.maximum(rate, 1), [(260, .994), (540, .992), (980, .988)]) * env_ar(m, SR, .2, .3)
        place(FX, y, tc, gain=vel * .5, pan=rng.uniform(-.3, .3))


def alev(t0, t1, vel=.025, pan=-.2):
    """Kandil alevi: neredeyse sessiz; alçak, kıpırdayan bir hışırtı ve çok seyrek küçük çıtırtı."""
    fs = SRL
    n = int((t1 - t0) * fs)
    if n <= 0:
        return
    fl = .55 + .45 * np.tanh(1.5 * noise(n, None, 4.0, fs))
    y = noise(n, 90, 650, fs, 2) * fl * env_ar(n, fs, .8, 1.0)
    place(DRONE, y, t0, gain=vel, pan=pan)
    for dt in rng.uniform(0, t1 - t0, int((t1 - t0) * .5)):
        m = int(.01 * SR)
        tm = np.arange(m) / SR
        place(FX, noise(m, 1500, 6000) * np.exp(-tm / .0015), t0 + dt, gain=vel * rng.uniform(.4, 1.0), pan=pan)


def kalem(t0, t1, vel=.05, pan=.25):
    """Balmumu tablete kalem (stylus): kalem'den daha alçak ve kumlu çizikler."""
    t = t0
    while t < t1:
        d = rng.uniform(.1, .35)
        n = int(d * SR)
        tt = np.arange(n) / SR
        grain = .5 + .5 * np.sin(2 * np.pi * rng.uniform(18, 35) * tt + rng.uniform(0, 6))
        y = noise(n, 1300, 5200, SR, 2) * grain * np.minimum(1, tt / .015) * np.exp(-tt / (.7 * d))
        place(FX, y, t, gain=vel * rng.uniform(.6, 1.0), pan=pan + rng.uniform(-.05, .05))
        t += d + rng.uniform(.05, .25)


def muhur(t, vel=.12):
    """Balmumuna mühür: boğuk bası + kısa ezilme."""
    bogu_darbe(t, vel=vel, f0=120, f1=80, lpf=700, pan=.1)
    n = int(.25 * SR)
    tt = np.arange(n) / SR
    place(FX, noise(n, 400, 2500, SR, 2) * np.exp(-tt / .06) * np.minimum(1, tt / .01), t + .02, gain=vel * .3, pan=.1)


def toz(t, vel=.05):
    """Rulo toza döner: yumuşak tiz hışırtı, sönerek + birkaç kum tanesi."""
    n = int(1.4 * SR)
    tt = np.arange(n) / SR
    y = noise(n, 2500, 9000, SR, 2) * np.minimum(1, tt / .15) * np.exp(-tt / .45)
    place(FX, y, t, gain=vel, pan=-.15)
    for dt in rng.uniform(.05, 1.0, 9):
        m = int(.008 * SR)
        place(FX, noise(m, 3000, 9000) * np.exp(-np.arange(m) / (.0012 * SR)), t + dt, gain=vel * .6, pan=rng.uniform(-.4, .3))


def kese(t, vel=.06):
    """Kese el değiştirir: deri hışırtısı + boğuk birkaç sikke."""
    n = int(.35 * SR)
    tt = np.arange(n) / SR
    place(FX, noise(n, 500, 3000, SR, 2) * np.sin(np.pi * np.clip(tt / .35, 0, 1)) ** 2, t, gain=vel * .6, pan=.2)
    clinks(t + .12, count=4, spread=.2, vel=vel * .5, pan=.2)


def efektler():
    """Ayrı ve hafif; hepsi sözcüğe bağlı. Kırılma: KIRIK=darbe (boğuk tahta darbe) | sessiz (yalnız susma)."""
    kr = W('A03', 'kırılıyor')
    gicirti(W('A01', 'tutmuş') + .1, kr, vel=.075)                               # bükülen bacak (P001-P003)
    if KIRIK == 'darbe':
        bogu_darbe(kr, vel=.3)                                                  # A03 kırılıyor: kesme + sarsıntı
    catla(W('A04', 'ama'), vel=.1)                                              # P004 vazo ostrakon gibi çatlar
    kil(W('A04', 'anlatmıyor') + .25, vel=.08)                                  # kırık parça düşer
    kapi(W('B06', 'alıyor'), 'ac', vel=.1, pan=.3)                              # P012 kapı açılır
    kapi(W('C02', 'komplo'), 'ac', vel=.1, pan=-.3)                             # P019
    for k in range(3):                                                          # P020 üç kapı sırayla kapanır
        kapi(W('C03', 'öldürülüyor') + k * .6 - .45, 'kapa', vel=.1 - .02 * k, pan=-.4 + .4 * k)
    bogu_darbe(W('C05', 'vuruyor'), vel=.09, f0=110, f1=60, lpf=500)           # P022 gölgede kısa hareket: yumuşak, kılıç yok
    puff(Se('C05') + .15, vel=.06)                                              # ışık söner
    nal(W('D03', 'atlıların') - 1.6, W('D03', 'kıyıyor') - .1, vel=.07)        # P030 atlılar uzakta, yaklaşır
    kapi(W('D03', 'kıyıyor'), 'kapa', vel=.16, pan=-.1)                         # kapı kapanır
    puff(W('D03', 'kıyıyor') + .7, vel=.06)                                     # ışık söner
    kapi(W('D05', 'özgürlüğüne') - .3, 'kapa', vel=.1, pan=.2)                  # P032 kapı arkasında kapanır
    muhur(W('E01', 'mal'))                                                      # P034 mühür basılır
    kapi(W('E02', 'kovuyor') - .2, 'ac', vel=.12, pan=-.2)                      # P035 kapı açılır
    deniz(W('E04', 'denizi') - 1.2, W('E04', 'nikopolise') + 1.2, vel=.06)     # P037 deniz ve gemi
    kapi(W('E07', 'öldürtüyor'), 'kapa', vel=.14, pan=.1)                       # P040 kapı kapanır
    puff(W('E07', 'öldürtüyor') + .7, vel=.05)                                  # ışık söner
    kalem(W('F01', 'ulaştı'), W('F01', 'ulaştı') + .7, vel=.05)                # P042 kalem tablete değer
    kalem(W('F03', 'yazıyor'), W('F03', 'yazıyor') + 1.3, vel=.045)            # P044 Arrianos yazar
    kalem(W('F03', 'tarihçi'), Se('F03') + .4, vel=.04)
    kalem(S('F04') + .2, W('F04', 'kelimeleriyle') + .3, vel=.035)             # P045 kalem durur
    alev(S('F07') - .3, W('F07', 'çalınıyor') + .1, vel=.03)                   # P048 demir kandil
    alev(W('F07', 'toprak'), Se('F08'), vel=.022)                              # toprak kandil
    alev(W('F10', 'yalnız') - .3, Se('F10') + .3, vel=.022)                    # P051
    page(W('F11', 'yorumcudan'), vel=.08)                                       # P052 sayfa çevrilir
    toz(W('G03', 'kayboldu'))                                                   # P056 rulo toza döner
    page(W('G06', 'sözlüğü'), vel=.07)                                          # P059 sözlük
    kil(W('G06', 'hastalık'), vel=.06, pan=.2)                                  # ostrakon ΥΠΟ ΡΕΥΜΑΤΟΣ belirir
    alev(S('G12') - .3, Se('G13') + .5, vel=.025)                               # P065-P066 kandil
    whoosh(W('G12', 'köle'), vel=.03, dur=.3, lo=200, hi=900, pan=-.2)          # alev kıpırdar
    alev(S('H01') - .5, DUR - 3.0, vel=.022)                                    # H: kandil boyunca
    kese(W('H02', 'drahmi'))                                                    # P070 kese el değiştirir

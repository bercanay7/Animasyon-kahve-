"""Seçilen seslendirme take'lerini senaryo cümlelerine böler, aralarına kurgu boşlukları koyarak
tek anlatım izi (vo.wav) ve zaman çizelgesi (timeline.js) üretir.
Kullanım: python3 tools/build_vo.py   (vo/secim.json: {çekim öneki: dosya}; vo/bolumler.json: çekimler)"""
import json, re, difflib, subprocess, numpy as np, sys, os
eksik = []
SR = 48000
d = json.load(open('senaryo.json'))
sel = json.load(open('vo/secim.json'))
# merkez biçimi (13 Aralık): {"s01": "b"} → s01_b.mp3
sel = {k: (f'{k}_{v}.mp3' if isinstance(v, str) and len(v) == 1 else v) for k, v in sel.items()}
plan = json.load(open('vo/plan.json'))  # boşluklar: {"once": sn (ilk segmentten önce), "gap": {id: sn sonra}, "secGap": sn}
MERGE = {k: v for k, v in json.load(open('tools/merge.json')).items() if not k.startswith('_')}

def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

norm1 = lambda w: re.sub(r"[^\wçğıöşüâî]+", '', w.lower().replace('İ', 'i').replace('I', 'ı').replace("'", '').replace('’', '').replace('â', 'a').replace('î', 'i').replace('û', 'u'))
def words_of(text):
    return [w for w in (norm1(x) for x in re.sub(r'\[[^\]]*\]', ' ', text).replace('…', ' ').split()) if w]

# çekimler: vo/bolumler.json (tools/vo_sections.py). Bir bölüm birden çok çekime bölünmüş olabilir (vo_parca).
byid = {s['id']: s for s in d['segments']}
bol = json.load(open('vo/bolumler.json'))
adlar = []
for b in bol:
    if b['ad'] not in adlar: adlar.append(b['ad'])
secs = [(b['onek'], b['ad'], [byid[i] for i in b['ids']], k == len(bol) - 1 or bol[k + 1]['ad'] != b['ad']) for k, b in enumerate(bol)]
# Sokrates (3 Aralık): senaryoda "cikar": true işaretli cümle çekimde hizalanır ama filme girmez (kredisiz kısaltma).
SIRA0 = [(b, [x['id'] for x in sg if not x.get('cikar')]) for _, b, sg, _ in secs]
# rev3 (25 Kasım): yamalanan cümleler bölüm çekiminde eski okunuşla (cekim_tts) hizalanır; cekim_tts == '' olan cümle o çekimde yok.
# Yama çekimleri (vo/yama/bolumler.json + vo/yama/secim.json) sonra işlenir ve CLIP'i ezer; düzey eski klibin sesli RMS'ine eşitlenir.
YAMA = []
if os.path.exists('vo/yama/bolumler.json'):
    ysel = json.load(open('vo/yama/secim.json'))
    for b in json.load(open('vo/yama/bolumler.json')):
        sel[b['onek']] = 'yama/' + ysel[b['onek']]; YAMA.append((b['onek'], b['ad'], [byid[i] for i in b['ids']], False))
secs = [(o, b, [s for s in sg if s.get('cekim_tts', None) != ''], z) for o, b, sg, z in secs] + YAMA
YAMA_ON = {o for o, _, _, _ in YAMA}
KIRP = json.load(open('vo/yama/kirp.json')) if os.path.exists('vo/yama/kirp.json') else {}
if os.environ.get('VO_SIRA') and os.path.exists(os.environ['VO_SIRA']): KIRP.update(json.load(open(os.environ['VO_SIRA'])).get('kirp', {}))   # {id: kelime}: klip bu kelimeden önceki duraklamada başlar
ESKI_RMS = {}

CLIP = {}   # id → (klip, cümle başı/sonu klibe göre, [kelimeler klibe göre])
for onek, bolum, segs, bolum_sonu in secs:
    si = adlar.index(bolum); f = sel.get(onek)
    if not f or not os.path.exists('vo/' + f):
        # yer tutucu: çekim henüz yok. Tahmini sürede sessizlik; işaretler ve kelimeler eşit aralıkla dağıtılır (çekim gelince yeniden kurulur).
        print('YER TUTUCU:', onek, [s_['id'] for s_ in segs]); eksik.append(onek)
        for k, s in enumerate(segs):
            ws = words_of(s['tts']); dur = max(1.2, len(re.sub(r'\[[^\]]*\]', '', s['tts'])) / 12.3)
            dw = [x for x in re.sub(r'\[[^\]]*\]', ' ', s['alt']).replace('…', ' ').split() if norm1(x)]
            CLIP[s['id']] = (np.zeros(int(dur * SR), np.float32), 0, dur, [{'id': s['id'], 'w': w, 'd': dw[i] if i < len(dw) else '', 's': dur * i / len(ws), 'e': dur * (i + .8) / len(ws)} for i, w in enumerate(ws)])
        continue
    a = load('vo/' + f)
    hw = []
    for w in json.load(open('vo/' + f.rsplit('.', 1)[0] + '.words.json')):
        # Whisper "Zeus" + "'un" diye böler: kesmeyle başlayan parçayı önceki kelimeye ekle
        if hw and w['w'][:1] in "'’": hw[-1] = {**hw[-1], 'w': hw[-1]['w'] + w['w'], 'e': w['e']}
        else: hw.append(w)
    hyp = [norm1(w['w']) for w in hw]
    ref, owner, disp = [], [], []
    TX = (lambda s: s['tts']) if onek in YAMA_ON else (lambda s: s.get('cekim_tts') or s['tts'])
    for k, s in enumerate(segs):
        ws = words_of(TX(s)); ref += ws; owner += [k] * len(ws)
        # altyazı sözcükleri; tools/merge.json'daki çok kelimelik karşılıklar (ör. "1967'de" = beş kelime) açılır: ilk kelime sözcüğü taşır, kalanlar boş
        at = []
        for x in re.sub(r'\[[^\]]*\]', ' ', s['alt']).replace('…', ' ').split():
            if not norm1(x): continue
            n = next((v for k_, v in MERGE.get(s['id'], {}).items() if norm1(k_) == norm1(x)), 1); at += [x] + [''] * (n - 1)
        disp += at[:len(ws)] + [''] * max(0, len(ws) - len(at))
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    m = [None] * len(ref)
    for blk in sm.get_matching_blocks():
        for i in range(blk.size): m[blk.a + i] = blk.b + i
    # eşleşmeyenleri komşulardan doldur
    st = [None] * len(ref); en = [None] * len(ref)
    for i, j in enumerate(m):
        if j is not None: st[i], en[i] = hw[j]['s'], hw[j]['e']
    for i in range(len(ref)):
        if st[i] is None:
            p = max([k for k in range(i) if st[k] is not None], default=None)
            n = min([k for k in range(i + 1, len(ref)) if st[k] is not None], default=None)
            if p is not None and n is not None:
                st[i] = en[p] + (st[n] - en[p]) * (i - p) / (n - p); en[i] = st[i] + .2
            elif p is not None: st[i] = en[p] + .05; en[i] = st[i] + .3
            else: st[i] = max(0, st[n] - .4); en[i] = st[i] + .3
    # RMS zarfı ile kesim noktaları
    hop = int(.01 * SR)
    rms = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), 'same'))[::hop]
    thr = max(1e-4, np.percentile(rms, 20) * 2.2)
    def cut_between(e0, s1):
        lo, hi = int(max(0, e0 - .12) / .01), int(min(len(a) / SR, s1 + .12) / .01)
        if hi <= lo: return (e0 + s1) / 2
        seg = rms[lo:hi] < thr
        best, bi, cur, ci = 0, None, 0, None
        for i, q in enumerate(seg):
            if q: cur += 1; ci = i if cur == 1 else ci
            else: cur = 0
            if cur > best: best, bi = cur, ci
        c = (e0 + s1) / 2 if bi is None else (lo + bi + best / 2) * .01
        # Whisper'ın iki kelime zamanı üst üste binince (e0 ≈ s1) pencerede sessizlik yoktur ve kesim bir sesin
        # ortasına düşer ("güvenmez" → "güvenme"). Bu durumda ileriye, ilk gerçek duraklamaya (≥ 120 ms) kes.
        # Zaman çizelgesi değişmez: kesimden sonraki her örnek aynı mutlak zamanda kalır (ses kurulu tur 1).
        if rms[min(len(rms) - 1, int(c / .01))] > thr * .5:
            lo2, hi2 = int(max(0, e0 - .05) / .01), int(min(len(a) / SR, e0 + 1.2) / .01)
            run = 0
            for i in range(lo2, hi2):
                run = run + 1 if rms[i] < thr else 0
                if run >= 12: return (i - run / 2) * .01
        return c
    bounds = []
    for k in range(len(segs)):
        idx = [i for i, o in enumerate(owner) if o == k]
        bounds.append((st[idx[0]], en[idx[-1]]))
    cuts = [max(0, bounds[0][0] - .25)]
    for k in range(len(segs) - 1): cuts.append(cut_between(bounds[k][1], bounds[k + 1][0]))
    # son kesim: son kelimeden sonraki ilk sessizlik + kuyruk
    endt = bounds[-1][1]; j = int(endt / .01)
    while j < len(rms) and rms[j] > thr: j += 1
    cuts.append(min(len(a) / SR, j * .01 + .25))
    for k, s in enumerate(segs):
        c0, c1 = cuts[k], cuts[k + 1]
        clip = a[int(c0 * SR):int(c1 * SR)].copy()
        fl = int(.012 * SR); clip[:fl] *= np.linspace(0, 1, fl); clip[-fl:] *= np.linspace(1, 0, fl)
        # cümle içi duraklama (plan 'ara': {"J04@köle": 0.8}): kelimeden sonraki sessizlikte bölüp araya sessizlik koyar; sonraki kelimeler kayar
        idx = [i for i, o in enumerate(owner) if o == k]
        shift = {i: 0.0 for i in idx}; pieces = []; last = 0
        for key, dur in plan.get('ara', {}).items():
            sid, w = key.split('@'); w, n = (w.split('#') + ['0'])[:2]
            if sid != s['id']: continue
            hits = [i for i in idx if ref[i].startswith(norm1(w))]
            if len(hits) <= int(n) or hits[int(n)] == idx[-1]: print('ara bulunamadı', key); continue
            i0 = hits[int(n)]; cp = int((cut_between(en[i0], st[i0 + 1]) - c0) * SR)
            pieces.append((cp, dur))
            for i in idx:
                if i > i0: shift[i] += dur
        if pieces:
            parts = []
            for cp, dur in sorted(pieces):
                seg_ = clip[last:cp].copy(); f2 = int(.01 * SR); seg_[-f2:] *= np.linspace(1, 0, f2)
                parts += [seg_, np.zeros(int(dur * SR), np.float32)]; last = cp
            tail = clip[last:].copy(); f2 = int(.01 * SR); tail[:f2] *= np.linspace(0, 1, f2); parts.append(tail)
            clip = np.concatenate(parts)
        idx_ = [i for i, o in enumerate(owner) if o == k]
        def srms(c):
            r = np.sqrt(np.convolve(c ** 2, np.ones(hop * 3) / (hop * 3), 'same'))[::hop]; v = r[r > thr]; return float(np.sqrt(np.mean(v ** 2))) if len(v) else 1e-9
        if onek in YAMA_ON:
            ref_id = s['id'] if s['id'] in ESKI_RMS else max(ESKI_RMS, key=lambda q: list(byid).index(q) if list(byid).index(q) < list(byid).index(s['id']) else -1)
            g_ = ESKI_RMS[ref_id] / max(1e-9, srms(clip)); clip = clip * g_; print('yama', s['id'], f, 'düzey %+.1f dB' % (20 * np.log10(g_)), '(ölçü: %s)' % ref_id)
        else: ESKI_RMS[s['id']] = srms(clip)
        CLIP[s['id']] = (clip, bounds[k][0] - c0, bounds[k][1] - c0 + shift[idx_[-1]],
                         [{'id': s['id'], 'w': ref[i], 'd': disp[i] if i < len(disp) else ref[i], 's': st[i] - c0 + shift[i], 'e': en[i] - c0 + shift[i]} for i in idx_])
# düzey eşitleme (plan 'esitle': [id]): [softly] cümlesi bölümün öteki cümlelerinin medyan sesli RMS'ine çekilir (en çok +9 dB)
def _srms(c, thr_=None):
    hop_ = int(.01 * SR); r = np.sqrt(np.convolve(c ** 2, np.ones(hop_ * 3) / (hop_ * 3), 'same'))[::hop_]
    t_ = thr_ or max(1e-4, np.percentile(r, 20) * 2.2); v = r[r > t_]; return float(np.sqrt(np.mean(v ** 2))) if len(v) else 1e-9
for sid in plan.get('esitle', []):
    bol_ids = next(ids for _, ids in SIRA0 if sid in ids)
    komsu = [_srms(CLIP[q][0]) for q in bol_ids if q != sid]
    clip, cs, ce, ws_ = CLIP[sid]; g_ = min(10 ** (9 / 20), float(np.median(komsu)) / _srms(clip))
    CLIP[sid] = (clip * g_, cs, ce, ws_); print('eşitlendi', sid, 'düzey %+.1f dB' % (20 * np.log10(g_)))
# kırpma (rev3: F04'ün ilk cümlesi eski çekimden gerçek duraklamada atılır; altyazı sözcükleri yeni alt'tan)
for sid, kel in KIRP.items():
    clip, cs, ce, ws_ = CLIP[sid]
    i = next(k for k, w in enumerate(ws_) if w['w'].startswith(norm1(kel)))
    cut = (ws_[i - 1]['e'] + ws_[i]['s']) / 2 - .15
    # yeniden kurgu (16 Aralık): kelime zamanları kayabildiği için kesim, iki kelime arasındaki en sessiz 40 ms'lik pencerenin ortasına alınır
    lo_, hi_ = max(0., ws_[i - 1]['e'] - .15), ws_[i]['s'] + .05
    if hi_ - lo_ > .06:
        st_ = np.arange(lo_, hi_ - .04, .01)
        en_ = [float(np.sqrt(np.mean(clip[int(t_ * SR):int((t_ + .04) * SR)] ** 2))) for t_ in st_]
        cut = float(st_[int(np.argmin(en_))]) + .02
    c = int(max(0, cut) * SR)
    clip = clip[c:].copy(); fl = int(.012 * SR); clip[:fl] *= np.linspace(0, 1, fl); sh = c / SR
    at = [x for x in re.sub(r'\[[^\]]*\]', ' ', byid[sid]['alt']).replace('…', ' ').split() if norm1(x)]
    kal = ws_[i:]
    # alt güncellenmemişse (yeniden kurgu kırpması) altyazı sözcükleri atılan kelime sayısı kadar kaydırılır
    o_ = i if len(at) >= len(ws_) else 0
    CLIP[sid] = (clip, ws_[i]['s'] - sh, ce - sh, [{**w, 's': w['s'] - sh, 'e': w['e'] - sh, 'd': at[k + o_] if k + o_ < len(at) else ''} for k, w in enumerate(kal)])
    print('kırpıldı', sid, 'baş', round(sh, 2), 'sn;', len(ws_) - len(kal), 'kelime atıldı')
# 2) yeni oynatma sırası (vo/sira.json; yoksa çekim sırası): boşluklar plan.json'dan, bölüm sonuna secGap
# yeniden kurgu (16 Aralık): VO_SIRA başka bir sıra dosyası verir; 'cikar' listesindeki cümleler filme girmez
SIRA_YOL = os.environ.get('VO_SIRA', 'vo/sira.json')
SIRA_J = json.load(open(SIRA_YOL)) if os.path.exists(SIRA_YOL) else {'bolumler': SIRA0}
SIRA = SIRA_J['bolumler']; SIRA_CIKAR = set(SIRA_J.get('cikar', []))
# yeni cümle için yer (16 Aralık, harman): sira 'yeni': {id: {"alt": metin, "sure": sn}}; çekim gelene dek sessizlik, kelimeler eşit aralıkla
YENI = SIRA_J.get('yeni', {})
for sid, y in YENI.items():
    if sid in CLIP: continue
    dw = [x for x in y['alt'].replace('…', ' ').split() if norm1(x)]; dur = y['sure']; n_ = len(dw)
    CLIP[sid] = (np.zeros(int(dur * SR), np.float32), 0, dur, [{'id': sid, 'w': norm1(x), 'd': x, 's': dur * i / n_, 'e': dur * (i + .8) / n_} for i, x in enumerate(dw)])
    print('YENİ CÜMLE YERİ:', sid, dur, 'sn')
out = []; t = plan.get('once', 1.0); cues = {}; allwords = []
out.append(np.zeros(int(t * SR), np.float32))
for si, (bad, ids) in enumerate(SIRA):
    for k, sid in enumerate(ids):
        clip, cs, ce, ws_ = CLIP[sid]
        cues[sid] = {'s': round(t + cs, 3), 'e': round(t + ce, 3), 'sec': si}
        for w in ws_: allwords.append({**w, 's': round(t + w['s'], 3), 'e': round(t + w['e'], 3)})
        out.append(clip); t += len(clip) / SR
        g = SIRA_J.get('gap', {}).get(sid, plan['gap'].get(sid, plan.get('varsayilan', 0.35)))
        if k == len(ids) - 1: g += plan.get('secGap', 1.5)
        out.append(np.zeros(int(g * SR), np.float32)); t += g
assert len(cues) - len(YENI) == len([s for s in d['segments'] if not s.get('cikar') and s['id'] not in SIRA_CIKAR]), ('sırada eksik/fazla cümle', len(cues), len(d['segments']))
assert not (set(cues) & SIRA_CIKAR), 'çıkan cümle sırada'
t += plan.get('sonra', 0)
out.append(np.zeros(int(plan.get('sonra', 0) * SR), np.float32))
vo = np.concatenate(out)
import wave
VO_OUT = os.environ.get('VO_OUT', 'vo/vo.wav'); TL_OUT = os.environ.get('TL_OUT', 'timeline.js')
with wave.open(VO_OUT, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(vo, -1, 1) * 32767).astype(np.int16).tobytes())
open(TL_OUT, 'w').write('// tools/build_vo.py tarafından üretildi\nwindow.CUES = ' + json.dumps(cues) + ';\nwindow.WORDS = ' + json.dumps(allwords, ensure_ascii=False) + ';\nwindow.DUR = ' + str(round(t, 3)) + ';\n')
print('süre', round(t, 2), 'sn =', f'{int(t // 60)}:{t % 60:04.1f}', '| yer tutucu çekimler:', eksik or 'yok')

"""Yeniden kurgu (16 Aralık): kilitli SRT'nin (yayin/theodora.tr.srt, 172 öbek; yayin.md §8 kuralları) öbekleri yeni zamana taşınır.
Her öbeğin sözcükleri eski WORDS'te (zaman/eski/timeline.js) bulunur → (cümle, sözcük sırası) → yeni WORDS'teki aynı sözcüğün zamanı.
Çıkan cümlelerin öbekleri düşer; yeni cümleler (Y2, Y3) için öbekler YENI_OBEK'te (≤ 42 karakter/satır, ≤ 2 satır).
Kural: öbek ilk sözcüğün s'inde başlar, son sözcüğün e'sinden 0,3 sn sonra biter; sonraki öbekle arasında ≥ 0,05 sn.
Kullanım: python3 tools/srt_yeniden.py [--yaz]   (--yaz: yayin/theodora.tr.srt üzerine; yoksa yalnız denetim)"""
import json, re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
def tl(p):
    s = open(p, encoding='utf-8').read()
    return json.loads(re.search(r'window\.CUES = (\{.*?\});', s, re.S).group(1)), json.loads(re.search(r'window\.WORDS = (\[.*?\]);', s, re.S).group(1))
OC, OW = tl('zaman/eski/timeline.js'); NC, NW = tl('timeline.js')
norm = lambda w: re.sub(r"[^\wçğıöşüâî]+", '', w.lower().replace('İ', 'i').replace('I', 'ı').replace("'", '').replace('’', '').replace('â', 'a').replace('î', 'i'))
# kilitli SRT: git'teki 13 Aralık sürümü (dosya --yaz ile üzerine yazılsa da kaynak değişmez)
import subprocess
SRT = subprocess.run(['git', 'show', '913454f39:biyografi/theodora/yayin/theodora.tr.srt'], capture_output=True, text=True).stdout
obek = [b.split('\n', 2)[2] for b in SRT.strip().split('\n\n')]
# eski sözcük dizisi (gösterim sözcükleri boş olanlar atlanır: "1967'de" gibi çok kelimelik karşılıklar ilk kelimede)
ow = [(i, w) for i, w in enumerate(OW) if w.get('d')]
idx = {}; k = {}
for i, w in enumerate(OW): idx[i] = k.setdefault(w['id'], 0); k[w['id']] += 1   # cümle içi sıra
nyer = {}
for w in NW: nyer.setdefault(w['id'], []).append(w)
j = 0; cikti = []; dusen = 0
for ob in obek:
    toks = [norm(t) for t in ob.replace('\n', ' ').split() if norm(t)]
    ilk = son = None
    for t in toks:
        while j < len(ow) and norm(ow[j][1]['d']) != t: j += 1
        assert j < len(ow), ('eşleşmedi', ob, t)
        i, w = ow[j]; ilk = ilk or (w['id'], idx[i]); son = (w['id'], idx[i]); j += 1
    if ilk[0] not in nyer: dusen += 1; continue
    sw = nyer[son[0]]; q = son[1]
    while q + 1 < len(sw) and not sw[q + 1].get('d'): q += 1   # rakamın sesli karşılığı ('532.' = dört sözcük): öbek son sesli sözcükte biter
    cikti.append([nyer[ilk[0]][ilk[1]]['s'], sw[q]['e'] + .3, ob])
YENI_OBEK = {'Y2': ["Kız büyüyüp sahneye çıkıyor.", "İmparatorun yeğeni\nJüstinyen'le tanışıyor.", "Ama yasaya göre bir senatör,\nsahne kadınıyla evlenemez.", "Yasa değişiyor."],
             'Y3': ["Yeniden 532.", "Geçidin öbür ucundaki oda."]}
for sid, obs in YENI_OBEK.items():
    ws = nyer[sid]; q = 0
    for ob in obs:
        n = len([t for t in ob.replace('\n', ' ').split() if norm(t)]); q1 = q; c = 0
        while c < n: c += 1 if ws[q1].get('d') else 0; q1 += 1
        while q1 < len(ws) and not ws[q1].get('d'): q1 += 1   # rakamın sesli karşılığı ('532.' = dört sözcük)
        cikti.append([ws[q]['s'], ws[q1 - 1]['e'] + .3, ob]); q = q1
    assert q == len(ws), (sid, q, len(ws))
cikti.sort()
for a, b in zip(cikti, cikti[1:]): a[1] = min(a[1], b[0] - .05)
f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t % 3600 // 60, t % 60, round(t * 1000) % 1000)
metin = '\n'.join(f'{i + 1}\n{f(a)} --> {f(b)}\n{ob}\n' for i, (a, b, ob) in enumerate(cikti))
# denetim
uzun = [ob for _, _, ob in cikti if max(len(s) for s in ob.split('\n')) > 42 or ob.count('\n') > 1]
kisa = [(round(a, 2), ob) for a, b, ob in cikti if b - a < .5]
hiz = sorted(((len(ob.replace('\n', ' ')) / (b - a), round(a, 1)) for a, b, ob in cikti), reverse=True)[:3]
son_anlatim = max(c['e'] for c in NC.values())
print(f'öbek {len(cikti)} (düşen {dusen}, yeni {sum(len(v) for v in YENI_OBEK.values())}); son öbek {f(cikti[-1][1])}; anlatım sonu {son_anlatim:.2f}')
print('42/2 kuralı ihlali:', uzun or 'yok'); print('0,5 sn altı:', kisa or 'yok'); print('en hızlı (kar/sn):', [(round(h, 1), t) for h, t in hiz])
if '--yaz' in sys.argv: open('yayin/theodora.tr.srt', 'w', encoding='utf-8').write(metin); print('yazıldı: yayin/theodora.tr.srt')

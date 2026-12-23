"""senaryo.md -> vo/bolumler.json. Görüntü notlarını atar; altyazı metnini (satir) ve okunacak metni (metin) ayırır."""
import re, json
TAG = ['[calmly]', '[calmly]', '[calmly]', '[softly]', '[calmly]', '[calmly]', '[softly]', '[softly]']
OKU = [("7 Aralık 1482.", "Yedi Aralık bin dört yüz seksen iki."), ("1489'da", "Bin dört yüz seksen dokuzda"), ("1494'te", "Bin dört yüz doksan dörtte"),
       ("25 Şubat 1495'te", "Yirmi beş Şubat bin dört yüz doksan beşte"), ("Ocak 1499'da", "Ocak bin dört yüz doksan dokuzda"), ("Mantegna", "Mantenya")]
t = open('senaryo.md').read(); R = []
for i, b in enumerate(re.split(r'^## ', t, flags=re.M)[1:]):
    ad, g = b.split('\n', 1); s = [x.strip() for x in g.split('\n') if x.strip() and not re.fullmatch(r'\*.*\*', x.strip())]
    m = '\n\n'.join(s)
    for a, c in OKU: m = m.replace(a, c)
    m = re.sub(r'(^|[.?!:]\s+)([a-zçğıöşü])', lambda q: q.group(0) if q.group(1).startswith(':') else q.group(0).upper(), m)
    assert not re.search(r'\d|\*|`', m), re.findall(r'.{20}[\d*`].{10}', m)
    R.append(dict(i=i, ad=ad.strip(), satir=s, metin=TAG[i]+' '+m))
json.dump(R, open('vo/bolumler.json', 'w'), ensure_ascii=False, indent=1)
for r in R: print(f"=== {r['ad']} ({len(r['metin'])})\n{r['metin']}\n")
print('toplam', sum(len(r['metin']) for r in R))

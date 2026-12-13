"""Plan birleştirme ve çapa seyreltme (merkez onayı, 13 Aralık).
Girdi: zaman/planlar.json (tools/zamanla.py; cekim.md'nin her planı gerçek zamanda) + tools/birlesim.json (kararlar).
Çıktı: zaman/film.json ve zaman/film.js (window.FILM: animatiğin kullanacağı plan listesi) + rapor.
Seyreltme (kanca P001-P010 hariç; kanca sınandı): ilk çapa >= 0,5 sn, çapa arası >= 0,6 sn, son çapa ile kesme arası >= 0,7 sn.
Korunan sözcük ('koru') hiç atılmaz; çakışmada korunmayan atılır, ikisi de korunmayansa sonraki atılır. Atılan her çapa rapora yazılır.
Kullanım: python3 tools/birlestir.py [--rapor=dosya.md]"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
Z = json.load(open('zaman/planlar.json')); P = Z['planlar']; DUR = Z['DUR']
B = json.load(open('tools/birlesim.json'))
norm = lambda w: re.sub(r"[^\wçğıöşü]+", '', w.lower().replace('İ', 'i').replace('I', 'ı').replace("'", '').replace('’', ''))
KORU = {norm(w) for w in B['koru']}
KANCA = {'P001', 'P002', 'P003', 'P005', 'P006', 'P007a', 'P007b', 'P008', 'P009', 'P010'}
tl = open('timeline.js', encoding='utf-8').read()
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
olc = {}
for line in open('cekim.md', encoding='utf-8'):
    if re.match(r'^\| P\d', line):
        c = [x.strip() for x in line.strip().strip('|').split('|')]; olc[c[0]] = c[4]
byid = {p['id']: p for p in P}
grup = {g['ids'][0]: g for g in B['gruplar']}; icinde = {i for g in B['gruplar'] for i in g['ids'][1:]}
film = []
for p in P:
    if p['id'] in icinde: continue
    g = grup.get(p['id'])
    if g:
        ps = [byid[i] for i in g['ids']]
        assert all(byid[a]['bas'] + byid[a]['sure'] - byid[b]['bas'] < .01 for a, b in zip(g['ids'], g['ids'][1:])), ('komşu değil', g['ids'])
        cap = [{**c, 'rel': round(c['g'] - ps[0]['bas'], 3), 'kaynak': q['id']} for q in ps for c in q['capa']]
        film.append({'id': g['yeni'], 'kaynak': g['ids'], 'bas': ps[0]['bas'], 'sure': round(sum(q['sure'] for q in ps), 3), 'olcek': g['olcek'],
                     'gecisler': [round(q['bas'] - ps[0]['bas'], 3) for q in ps[1:]], 'capa': cap, 'gerekce': g['gerekce']})
    else:
        film.append({'id': p['id'], 'kaynak': [p['id']], 'bas': p['bas'], 'sure': p['sure'], 'olcek': olc[p['id']], 'gecisler': [],
                     'capa': [{**c, 'kaynak': p['id']} for c in p['capa']]})
for b in B['bol']:
    k = next(i for i, f in enumerate(film) if f['id'] == b['id']); f = film[k]
    sid = f['kaynak'][0]; w = [x for x in WORDS if norm(x['w']) == norm(b['kelime']) and f['bas'] <= x['s'] < f['bas'] + f['sure']][-1]
    kes = round(w['e'] + b['sonra'], 3)
    a_ = {**f, 'id': b['yeni'][0], 'sure': round(kes - f['bas'], 3), 'olcek': b['olcek'][0], 'capa': [c for c in f['capa'] if c['g'] < kes], 'gerekce': b['gerekce']}
    b_ = {**f, 'id': b['yeni'][1], 'bas': kes, 'sure': round(f['bas'] + f['sure'] - kes, 3), 'olcek': b['olcek'][1], 'capa': [], 'gerekce': b['gerekce']}
    film[k:k + 1] = [a_, b_]
# seyreltme
atilan = []
for f in film:
    if f['id'] in KANCA: continue
    cap = f['capa']; ko = lambda c: norm(c['w']) in KORU or norm(c['sozcuk']) in KORU
    def at(c, neden): cap.remove(c); atilan.append((f['id'], c['w'], c['rel'], neden))
    while cap and cap[0]['rel'] < .5 and not ko(cap[0]): at(cap[0], f"ilk çapa {cap[0]['rel']:.2f}")
    i = 0
    while i < len(cap) - 1:
        a, b = cap[i], cap[i + 1]
        if b['rel'] - a['rel'] < .6:
            if ko(a) and ko(b): i += 1; continue
            q = a if (ko(b) and not ko(a)) else b
            at(q, f"çapa arası {b['rel'] - a['rel']:.2f} ({a['w']}–{b['w']})"); i = max(0, i - 1); continue
        i += 1
    while cap and f['sure'] - cap[-1]['rel'] < .7 and not ko(cap[-1]): at(cap[-1], f"kesmeye {f['sure'] - cap[-1]['rel']:.2f}")
json.dump({'DUR': DUR, 'planlar': film}, open('zaman/film.json', 'w'), ensure_ascii=False, indent=1)
open('zaman/film.js', 'w').write('// tools/birlestir.py: birleşmiş plan listesi (gerçek zaman)\nwindow.FILM = ' + json.dumps(
    [{'id': f['id'], 'kaynak': f['kaynak'], 'bas': f['bas'], 'sure': f['sure'], 'olcek': f['olcek'], 'gecisler': f['gecisler'], 'capa': [[c['w'], c['rel'], c['kaynak']] for c in f['capa']]} for f in film], ensure_ascii=False) + ';\n')
# rapor
out = []; pr = lambda s='': (print(s), out.append(s))
sur = [f['sure'] for f in film]; n_cap = sum(len(f['capa']) for f in film)
pr(f"## Birleşmiş plan listesi: {len(film)} plan (önce {len(P)}), film {DUR:.2f} sn")
pr(f"- Ortalama {sum(sur) / len(sur):.2f} sn; kanca dışı {sum(f['sure'] for f in film if f['id'] not in KANCA) / sum(1 for f in film if f['id'] not in KANCA):.2f} sn")
pr(f"- 3 sn altı {sum(1 for x in sur if x < 3)} (kanca dışı {sum(1 for f in film if f['sure'] < 3 and f['id'] not in KANCA)}); 9 sn üstü {sum(1 for x in sur if x > 9)}")
pr(f"- Çapa {n_cap} ({n_cap / DUR * 10:.2f} / 10 sn); atılan {len(atilan)}")
pr('\n### Kurallar (kanca dışı)')
for f in film:
    if f['id'] in KANCA: continue
    bay = []
    if f['sure'] < 3: bay.append('KISA: ' + B['kalan_kisa'].get(f['id'], 'gerekçe yok!'))
    if f['sure'] > 9: bay.append('UZUN')
    c = [x['rel'] for x in f['capa']]
    if c and c[0] < .5: bay.append(f'ilk çapa {c[0]:.2f} (korunan)')
    ar = [b - a for a, b in zip(c, c[1:])]
    if ar and min(ar) < .6: bay.append(f'çapa arası {min(ar):.2f} (korunan)')
    if c and f['sure'] - c[-1] < .7: bay.append(f"kesmeye {f['sure'] - c[-1]:.2f} (korunan)")
    bos = [b - a for a, b in zip([0] + c, c + [f['sure']])]
    if max(bos) > 4: bay.append(f'eylemsiz {max(bos):.1f} sn (kamera hareketi ve geçiş anı: {f["gecisler"]})')
    if bay: pr(f"- {f['id']} ({'+'.join(f['kaynak'])}, {f['sure']:.2f} sn): " + '; '.join(bay))
pr('\n### Ardışık ölçek')
bit = lambda o: re.split(r'\s*→\s*', o)[-1].strip() or re.split(r'\s*→\s*', o)[0].strip()
bas_ = lambda o: re.split(r'\s*→\s*', o)[0].strip()
for a, b in zip(film, film[1:]):
    if bit(a['olcek'])[:4] == bas_(b['olcek'])[:4]: pr(f"- {a['id']} ({a['olcek']}) → {b['id']} ({b['olcek']})")
pr('\n### Atılan çapalar')
for pid, w, r, neden in atilan: pr(f'- {pid} `{w}` @{r:.2f}: {neden}')
for a in sys.argv[1:]:
    if a.startswith('--rapor='): open(a[8:], 'w').write('\n'.join(out) + '\n')

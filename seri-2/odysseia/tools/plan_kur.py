#!/usr/bin/env python3
"""Animatik planı: P (segment aralığı → sahne) ve SESSIZ (hangi segmentten sonra kaç sn sessiz plan) → film/plan.json ve motor/deneme/animatik_plan.js.
Zamanlar vo/zaman.json'dan; plan sırası ve sahne eşlemesi burada elle tutulur. Kullanım (seri-2/odysseia içinden): python3 tools/plan_kur.py"""
import json
P = [
  ('K01', 'K02', 'sayac', 'kanca.html pSayac', 'on iki gemi söner, kıyıda tek adam'),
  ('K03', 'K03', 'haykir', 'lib/haykir.js', 'yakın plan'),
  ('K04', 'K04', 'kordev', 'lib/kordev.js', 'kör dev kaya iki elde'),
  ('K05', 'K05', 'boskurek', 'yazılacak (geniş kadraj)', 'boş sıralar, suda kürek'),
  ('A01', 'A01b', 'sis', 'L2 + gece katı', 'üç kısa plan: sis → kuma oturan gemiler'),
  ('A02', 'A03', 'kurulus', 'L3', 'tek gemi geçer; mağara ağzına yürüyen küme'),
  ('A05', 'A08', 'magaraic', 'L4 dzMagara', 'sepetler, yalvaran tayfa, dinlemeyen kaptan'),
  ('A10', 'A13', 'devgirer', 'L4 + L5b', 'dev, odun, kaya kapanır'),
  ('B01', 'B07', 'sorgu', 'L4', 'dev yakın / kaptan yakın, çapraz'),
  ('B08', 'B10', 'kavrar', 'L4, gölge', 'uzanan el; darbe kadraj dışı'),
  ('B11', 'B14', 'uyuyandev', 'L4', 'kılıca giden el, duran el'),
  ('C01', 'C03', 'sabah', 'L4/L5b', 'taş kapanır; sayaç on iki adam → sekiz'),
  ('C04', 'C07', 'sirik', 'L4', 'zeytin gövdesi, sivriltme, kura'),
  ('C08', 'C10', 'aksam', 'L4', 'koçlar içeri; sayaç altı'),
  ('D01', 'D05', 'sarap', 'L4', 'tas, üç kez'),
  ('D06', 'D08', 'kimse', 'L4 + dipinto ΟΥΤΙΣ', 'ad yazılır'),
  ('D09', 'D09', 'devrilir', 'L4', 'yana yığılır (sırtüstü değil)'),
  ('E01', 'E01', 'koz_ates', 'L4 koyu', 'ateş yakın; arkada sırtüstü dev'),
  ('E02', 'E02', 'koz_sirik', 'L4 koyu', 'sırığın ucu közde kızarır'),
  ('E03', 'E03', 'yurek', 'L4 koyu', 'kaptan adamlarına döner'),
  ('E04', 'E04', 'kaldir', 'L4 koyu', 'dört adam kazığı devin başına taşır'),
  ('E05', 'E05', 'cevir', 'L4 koyu', 'kaptan abanır ve çevirir; kıvılcım (üslupla, yara yok)'),
  ('E06', 'E06', 'cizirti', 'L4 koyu', 'buhar; yakın'),
  ('E07', 'E07', 'haykiris_dev', 'L4', 'dev doğrulur, adamlar kaçışır'),
  ('E08', 'E08', 'firlat', 'L4', 'dev kazığı fırlatır'),
  ('F01', 'F05', 'komsular', 'L5b gece', 'düzensiz dev siluetleri'),
  ('F06', 'F06', 'kaptanyakin', 'L4', 'yüz'),
  ('G01', 'G02', 'esik', 'L5b', 'oturan kör dev'),
  ('G03', 'G06', 'koclar', 'L4', 'bağlama; koç altında adam'),
  ('G07', 'G08', 'yoklar', 'L5', 'sırt yoklayan el'),
  ('G09', 'G10', 'buyukkoc', 'L5 yakın', 'dev okşar'),
  ('G11', 'G13', 'gemiye', 'L1', 'sayaç altı adam; kürekler iner'),
  ('H01', 'H02', 'acilan', 'kanca.html pAcilan', 'ilk seslenme'),
  ('H03', 'H05', 'kaya1', 'lib/kordev.js', 'kaya geminin önüne; dalga geri sürükler'),
  ('H06', 'H08', 'yalvaris', 'lib/haykir.js cek=1', 'tayfa çeker'),
  ('H09', 'H11', 'haykir', 'lib/haykir.js a=1', 'doruk'),
  ('H15', 'H15', 'cagri', 'lib/kordev.js kal=0', 'dev seslenir (yakın)'),
  ('H16', 'H16', 'haykir', 'lib/haykir.js', 'Odysseus bir kez daha konuşur'),
  ('H17', 'H17', 'acilan', 'kanca.html pAcilan', 'geniş: kıyıda dev, açılan gemi'),
  ('H18', 'H18', 'beddua', 'lib/kordev.js kal=0', 'dev denize döner, seslenir'),
  ('H19', 'H19', 'bedduadeniz', 'lib/kordev.js, kamera denizde', 'ses suyun üstünden gemiye gider'),
  ('H20', 'H20', 'poseidon', 'deniz', 'deniz kabarır (su dokusunda)'),
  ('H20b', 'H20c', 'tayfa', 'sirenler.html alt şerit', 'kürekteki yoldaşlar, yakın'),
  ('H21', 'H22', 'kaya2', 'lib/kordev.js', 'arkaya düşer'),
  ('H23', 'H24', 'adak', 'L1', 'koç; duman göğe çıkmaz'),
  ('H25', 'H26', 'onbir', 'L8 ya da deniz + sayaç', 'on iki gemi tam'),
  ('I01', 'I04', 'tulum', 'yazılacak', 'bekçi tulumu verir'),
  ('I05', 'I07', 'ithaka', 'yazılacak', 'kıyı ateşleri; uyuyan kaptan'),
  ('I08', 'I11', 'acilir', 'yazılacak', 'rüzgâr spirali'),
  ('I12', 'I15', 'kovulma', 'yazılacak', 'örtünüp yatan kaptan'),
  ('J01', 'J05', 'liman', 'lib/liman.js 0–1,5 sn', 'on bir içeri, biri dışarı'),
  ('J06', 'J10', 'kayayagar', 'lib/liman.js 1,5–6,4 sn', 'sayaç söner'),
  ('J11', 'J14', 'halat', 'lib/liman.js 6,4–8,6 sn', 'tek gemi'),
  ('L01', 'L09', 'kirke', 'lib/kirke.js', 'uyarı'),
  ('L10', 'L12', 'yanki', 'lib/kordev.js kısa', 'bedduanın yankısı'),
  ('M01', 'M04', 'balmumu', 'sirenler.html', 'kemikli kıyı, balmumu'),
  ('M05', 'M10', 'sirenler', 'sirenler.html', 'iki katlı friz'),
  ('N01', 'N05', 'bogaz', 'lib/skylla.js 0–2,6 sn', 'pruvada kaptan'),
  ('N06', 'N08', 'skylla', 'lib/skylla.js 2,6–6,2 sn', 'herkes girdaba bakar'),
  ('N09', 'N10', 'altibos', 'yazılacak', 'altı boş kürek'),
  ('P01', 'P05', 'ada', 'yazılacak', 'yemin'),
  ('P06', 'P09', 'aclik', 'yazılacak', 'uyuyan kaptan'),
  ('P10', 'P12', 'kesim', 'yazılacak', 'kadraj dışı, duman'),
  ('P13', 'P15', 'deriler', 'yazılacak', 'sürünen deriler'),
  ('R01', 'R02', 'helios', 'disk + bulut', 'figür yok'),
  ('R03', 'R06', 'firtina', 'dzBulutFriz, dzSimsek', 'kırılan direk'),
  ('R07', 'R09', 'dokulur', 'yazılacak', 'görünmez olurlar'),
  ('R10', 'R11', 'tahta', 'yazılacak + sayaç', 'on iki, bir, bir tahta'),
  ('S01', 'S06', 'sal', 'yazılacak', 'ada, sal, fırtına'),
  ('S07', 'S07', 'kiyi', 'L1 (levha.html)', 'denizden çıkan adam'),
  ('S08', 'S10', 'ocak', 'yazılacak', 'anlatan adam; dönen vazo denemesi burada'),
  ('S11', 'S14', 'boskurek', 'kanca ile aynı sahne', 'boş sıralar; direkteki adam tek kare'),
  ('S18', 'S21', 'yabancigemi', 'deniz + dzGemi', 'uyuyan adam; kuma bırakılır'),
  ('S22', 'S22', 'ev', 'L7 dzPencere', 'yabancı siluetler'),
  ('Z00', 'Z01', 'sayac_son', 'kanca.html pSayac + boş sıralar', 'son soru'),
]
SESSIZ = [
  ('C07', 1.5, 'kura çekilir; sırık gübrenin altında'),
  ('E03', 2.0, 'kazık öncesi: köz ve nefes'),
  ('H11', 2.5, 'haykırıştan sonra: deniz, kimse konuşmaz'),
  ('H20', 1.5, 'Poseidon duydu: dalga'),
  ('J10', 2.0, 'liman sayacı söner'),
  ('N08', 1.5, 'altı adam oyuğa çekilir'),
  ('R09', 2.0, 'görünmez oldular'),
  ('S10', 2.0, 'anlatan adam susar'),
  ('Z01', 3.0, 'boş kürekler; bitiş ekranı bu planın içinde'),
]
Z = json.load(open('vo/zaman.json')); z = {s['id']: s for s in Z['segment']}; ids = list(z); sz = {k: (d, n) for k, d, n in SESSIZ}
planlar, kayma = [], 0.0
for a, b, k, src, n in P:
    planlar.append({'bas': round(z[a]['film_bas'] + kayma, 2), 'bit': round(z[b]['film_bit'] + kayma, 2), 'ilk': a, 'son': b, 'sahne': k, 'kaynak': src, 'not': n})
    for i in ids[ids.index(a):ids.index(b) + 1]:
        if i in sz:
            d, nn = sz[i]; t = z[i]['film_bit'] + kayma; planlar.append({'bas': round(t, 2), 'bit': round(t + d, 2), 'sessiz': True, 'sonra': i, 'not': nn}); kayma += d
planlar.sort(key=lambda q: q['bas'])
kap = set(); [kap.update(ids[ids.index(q['ilk']):ids.index(q['son']) + 1]) for q in planlar if 'ilk' in q]
assert not [i for i in ids if i not in kap], 'kapsanmayan segment'
top = round(Z['toplam'] + kayma, 1)
json.dump({'not': 'Animatik iskeleti: plan → segment aralığı → sahne (tools/plan_kur.py üretir). Sessiz planlar gerilim taşıyan yerlerde.', 'toplam': top, 'sessiz_toplam': kayma, 'planlar': planlar}, open('film/plan.json', 'w'), ensure_ascii=False, indent=1)
open('../motor/deneme/animatik_plan.js', 'w').write("// tools/plan_kur.py üretir (elle düzenlenmez)\nconst PLAN = " + json.dumps(planlar, ensure_ascii=False) + ";\nconst PLAN_TOPLAM = " + str(top) + ";\n")
print(len(planlar), 'plan; toplam', top, 'sn; sessiz', kayma)

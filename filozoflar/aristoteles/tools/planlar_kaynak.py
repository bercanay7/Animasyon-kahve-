"""Plan listesi kaynağı (Aristoteles; yönetmen: ana oturum). Çalıştır: python3 tools/planlar_kaynak.py
Çıktı: planlar.json, planlar.js (window.PLAN), planlar.md. Çapa yazımı film.js A() ile aynı: 'B02', 'B02@kelime', 'B02@kelime#1', '+0.4'.
Denetimler: çapa çözülüyor mu, planlar zaman sırasında mı, ardışık iki plan aynı ölçekte mi, 5 sn'yi aşan eylemsiz aralık.
Üslup (K3, merkez onayı 3 Aralık): açık zeminde kırmızı figür vazo; Sokrates'e ait her an beyaz zeminli lekythos çizgisiyle (ayna).
Görüntü kuralları: kölelik geçen karelerde tenler serinin ten tonunda (siyah uzuv yok); zincir/pranga/halka yok; Hermias'ın ölümü gösterilmez;
ölüm sahnesinde düz ağız, yeşil örtü yok, başın arkasında konturlu yastık yok; kalabalıkta siluetler değmez; yürüyen figür araclar/hareket."""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = open(os.path.join(ROOT, 'timeline.js'), encoding='utf-8').read()
CUES = json.loads(re.search(r'window\.CUES = (\{.*?\});', tl, re.S).group(1))
WORDS = json.loads(re.search(r'window\.WORDS = (\[.*?\]);', tl, re.S).group(1))
DUR = float(re.search(r'window\.DUR\s*=\s*([\d.]+)', tl).group(1))

SETLER = {
 'VASIYET': "Khalkis, oda: yatakta yarı doğrulmuş yaşlı Aristoteles (¾, düz ağız), kâtip, kapı; rulo (DL V.14/15 Yunancası). kapi/vazo Y planı. Örtü turuncu, yastık yok",
 'EL': "Kuryenin eli (ten #C9703F, lacivert-gri yen) açılan vasiyet rulosu, kırmızı kabartma mühür; arkada bastırılmış ¾ büst. kapi/vazo K planı (kapak B)",
 'LEKYTHOS': "Beyaz zeminli lekythos çizgisi: Sokrates'e ait her an (kâse, örtülü yatan figür, hücre). Sepya çizgi, krem zemin; Sokrates bölümünün kapı D/E dili",
 'LYKEION': "Atina, Lykeion'un stoası ve gezinti yolu; uzakta Akropolis; Aristoteles (kısa sakal, kısa saç) ve öğrenciler (derinlikli, siluetler değmez). kapi/vazo G ve O planları",
 'ATINA': "Atina kent: agora, ulak, kalabalık (sırasız), Pnyx; Makedon karşıtlığı (kalkanlar, toplanan halk; şiddet yok); rahip (hierophant: uzun asa, taç değil)",
 'ROMA': "Tek plan: beş yüz yıl sonra Atina'da bir imparator (Marcus, seriden tanıdık figür, fresk değil vazo diliyle) ve dört kürsü; kısa",
 'SARAY': "Atarneus/Assos: Hermias'ın sarayı, deniz kıyısı; Hermias (orta yaş, sakalsız değil kısa sakallı, yumuşak yüz), genç Aristoteles (daha koyu sakal); düğün işareti (taç değil, iki el ve bir çelenk; çelenk hale okunmasın); boş taht. Makedon sarayı: genç İskender (tek sahne, tarafsız)",
 'SIIR': "Şiirin dünyası: açık zeminde friz (karanlık zemin yok; Sokrates dersi), çizgisi altın-okra ile ayrışır: Erdem bakire olarak kişileştirilmiş (tanrıça değil, yüce figür değil; ışıkla), kahramanlar (Herakles, Akhilleus) frizde; Delfi'de heykel ve yazıt; ortak sofrada şarkı",
 'KACIS': "Atina'dan kaçış: gece değil alacakaranlık (açık zemin), Lykeion kapısı, raflar değil duvarlar arasında rulolar, deniz kıyısı, Khalkis'e giden tekne ya da yol",
 'DERLEYICI': "Okuyucu sahnesi: beş yüz yıl sonra bir derleyici (Diogenes Laertios) masada, önünde eski bir rulo, kendi kitabına geçirir; Roma dönemi oda, kandil",
 'POLITIKA': "Politika'nın rulosu: yazı yalnız Aristoteles'in elinden; açılan rulo, sütun sütun Yunanca; 'sonra anlatacağız' satırı ve ardından boş sütun",
 'SON': "Bitiş: lekythos ve kırmızı figür yan yana (kalan ve giden); son 20 sn bitiş ekranı (orta-sağ ve üst YouTube öğelerine boş)",
}
SAHIP = {'A': 'SAHİP-1', 'B': 'SAHİP-1', 'C': 'SAHİP-2', 'D': 'SAHİP-2', 'E': 'SAHİP-3', 'G': 'SAHİP-3'}
CUT = {'type': 'cut'}
def FADE(d=.6): return {'type': 'fade', 'dur': d, 'end': True}

# (çapa, set, ölçek, ne, [(çapa, eylem)], geçiş, ekran yazısı, hassasiyet)
P = [
 # ── A · Kanca (kapak B 0–5 sn, kapak A ~13 sn) ──
 ('A01-0.4', 'EL', 'ayrıntı', "İlk kare: kuryenin eli vasiyet rulosunu açar, kırmızı mühür (kapak B'nin karesi)",
  [('A01@kaçtı', "rulo tam açılır, Ambrakis satırı görünür"), ('A01@Politika', "arkadaki büst bir ton belirginleşir")], CUT, "", "Siyah uzuv yok; mühür yuvarlak kabartma"),
 ('A01@köleliği', 'POLITIKA', 'yakın', "Başka bir rulo: Politika'nın sütunları, aynı el",
  [('A01@sayıyordu', "rulo kapanır")], CUT, "", ""),
 ('A02', 'LEKYTHOS', 'orta', "Beyaz zemin: yatakta örtülü yatan Sokrates ve yanında kâse (kapak A'nın sol yarısı)",
  [('A02@Sokrates', "kâse hafifçe parlar"), ('A02@saygısızlık', "kamera kâseden kapıya kayar")], CUT, "", "Örtü göğüste, yüz açık değil uyku değil: Sokrates bölümündeki E24 aynası; kâse kupa değil"),
 ('A03', 'KACIS', 'geniş', "Kırmızı figür Aristoteles kapıdan çıkar, omzunda torba, elinde rulo; geriye bakar (kapak A'nın sağ yarısı)",
  [('A03@ikinci', "durur, başını çevirir"), ('A03@istemiyorum', "yürümeye devam eder (araclar/hareket)")], CUT, "", "Omuzda sopa yok (haç); torba ipi yumuşak"),
 ('A04', 'SON', 'orta', "İkiye bölünmüş kare: solda lekythos Sokrates (oturan, kalır), sağda kırmızı figür Aristoteles (yürür, çıkar)",
  [('A04@Aristoteles', "sağdaki figür çerçeveden çıkar")], CUT, "", ""),
 ('A05', 'LYKEION', 'yakın', "Aristoteles'in ¾ yüzü, gezinti yolunda durmuş; kuryenin bakışı",
  [('A05@bakıyorum', "kamera yavaş yaklaşır")], FADE(.5), "", ""),
 # ── B · Okul ──
 ('B01', 'ATINA', 'orta', "Agora: bir ulak koşarak gelir, kalabalık ona döner",
  [('B01@öldü', "ulak durur, kalabalık dalgalanır")], CUT, "MÖ 323", "Kalabalık sırasız"),
 ('B02', 'LYKEION', 'geniş', "Lykeion stoası, uzakta Akropolis (kapı G1)",
  [('B02@likeyon', "üç figür yürümeye başlar")], CUT, "", ""),
 ('B03', 'LYKEION', 'orta', "Yürüyerek ders (kapı O; derinlikli, geride olan basamakta)",
  [('B03@öğrencileriyle', "Aristoteles başını öğrencilere çevirir"), ('B03@Peripatos', "durur ve geri döner (ἀνακάμπτοντα)")], CUT, "", "Saf okunmasın: eşit olmayan aralık"),
 ('B04', 'LYKEION', 'ayrıntı', "Masada rulolar, her birinde bir şehir adı (Yunanca); el bir ruloyu yığına ekler",
  [('B04@yüz', "rulolar çoğalır"), ('B04@anayasasını', "yığın masayı doldurur")], CUT, "", ""),
 ('B05', 'ROMA', 'orta', "Zaman sıçraması: aynı stoada Roma giysili bir imparator (Marcus) ve dört kürsü",
  [('B05@markus', "imparator bir keseyi kürsüye koyar"), ('B05@okul#1', "kamera dört kürsüden birine (Peripatos) yaklaşır")], FADE(.5), "", "Kürsüye kalkan avuç açık kollar yok (toplu selam)"),
 ('B06', 'ATINA', 'geniş', "Pnyx'te toplanan halk, kalkanlar dağıtılır (savaş hazırlığı)",
  [('B06@savaşa', "kalkanlar kalkar")], FADE(.5), "", "Kalkık kol selam okunmasın; şiddet yok"),
 ('B07', 'SARAY', 'orta', "Hatıra: Makedon sarayında bir hekim (baba) kralın başında",
  [('B07@hekimiydi', "hekim bir şişe uzatır")], CUT, "", ""),
 ('B08', 'ATINA', 'yakın', "Rahip (uzun asa, örtülü baş) mahkeme önünde bir tablete suçlamayı kazır",
  [('B08@suçluyor', "kalem son çizgiyi çeker")], CUT, "", "Rahip tanrı ya da dinî simge değil; asa düz"),
 ('B09', 'POLITIKA', 'ayrıntı', "Tablette bir dize: şiirin ilk sözcüğü ΑΡΕΤΑ, kırmızı işaretli",
  [('B09@kendi', "kamera dizenin üstünde Aristoteles'in adına kayar")], CUT, "", ""),
 ('B10', 'SARAY', 'geniş', "Zaman sıçraması: deniz kıyısında Assos'un surları, gün doğumu (açık)",
  [('B10@gençliğine', "kamera sarayın kapısına iner")], FADE(.6), "", ""),
 # ── C · Dost ──
 ('C01', 'LYKEION', 'orta', "Genç Aristoteles Platon'un Akademi'sinde, korunun altında rulo okur",
  [('C01@yirmi', "yaprak düşer, yıllar geçer (gölge kayar)")], CUT, "", ""),
 ('C02', 'SARAY', 'geniş', "Tekneyle Ege kıyısına varış; Hermias sarayın basamaklarında karşılar",
  [('C02@Hermias', "Hermias kollarını açmaz, elini uzatır")], CUT, "", "Avuç açık kalkık kollar yok"),
 ('C03', 'SARAY', 'yakın', "Hermias'ın yüzü (¾); geçmişi gölge olarak duvarda: tezgâhta para sayan bir köle",
  [('C03@kölesiydi', "gölge belirir"), ('C03@yerine', "gölge tahta oturan siluete döner")], CUT, "", "Efendinin ölümü gösterilmez; ten serinin tonu"),
 ('C04', 'SARAY', 'orta', "Bahçede Aristoteles ve genç bir kadın; iki el, bir çelenk",
  [('C04@evlendi', "çelenk kadının saçına konur")], CUT, "", "Çelenk başın arkasında halka okunmasın"),
 ('C05', 'SARAY', 'ters açı', "Makedon sarayı: genç İskender rulo başında, Aristoteles yanında ayakta",
  [('C05@İskender', "İskender başını kaldırır")], CUT, "", "Tarafsız: fetih imgesi yok"),
 ('C06', 'SARAY', 'geniş', "Ulak; Atarneus'ta boş taht, rüzgârda perde",
  [('C06@öldürülmüştü', "tahtın gölgesi uzar")], FADE(.6), "", "Hermias'ın ölümü gösterilmez; haç/darağacı şekli yok"),
 ('C07', 'SIIR', 'orta', "Friz dünyası (açık zemin): Aristoteles yazar; frizde kişileştirilmiş Erdem belirir (ışık)",
  [('C07@erdemin', "Erdem figürü tam belirir")], FADE(.5), "", "Erdem tanrıça değil; hale yok, ışık arkadan değil kenardan"),
 ('C08', 'SIIR', 'yakın', "Dize ekranda değil; Erdem'in elinde av (geyik değil, zor bir yol: dağ yolu)",
  [('C08@avı', "yol frize uzanır")], CUT, "", ""),
 ('C09', 'SIIR', 'geniş', "Friz: Herakles, Akhilleus, Aias ve aralarına konan Hermias",
  [('C09@Hermias', "Hermias frize yerleşir"), ('C09@kahramanların', "friz ışıkla tamamlanır")], CUT, "", ""),
 ('C10', 'SIIR', 'ayrıntı', "Delfi'de heykel kaidesine yazıt kazınır",
  [('C10@yazıt', "son harf")], CUT, "", ""),
 ('C11', 'SIIR', 'orta', "Ortak sofra: Aristoteles ve dostları şarkı söyler; arkada gölgede suçlayan rahip",
  [('C11@ilahi', "rahibin gölgesi uzar"), ('C11@söylüyordu', "kamera sofradan rahibe kayar")], CUT, "", "Dinî karşılaştırma yok; sofra sıra değil"),
 ('C12', 'LYKEION', 'geniş', "Atina'ya dönüş: Lykeion'un ilk günü",
  [('C12@kurdu', "öğrenciler gelir")], FADE(.5), "", ""),
 # ── D · Kaçış ──
 ('D01', 'ATINA', 'orta', "Kapıya çakılmış suçlama tableti",
  [('D01@yazılmış', "tablet sallanır")], CUT, "", ""),
 ('D02', 'LEKYTHOS', 'yakın', "Lekythos: Sokrates'in eli kâseyi alır (Sokrates bölümündeki C planının aynası)",
  [('D02@kaldı', "el kâseyi kavrar"), ('D02@içti', "kâse kadrajdan çıkar")], CUT, "", "Kâse dudağa gitmez"),
 ('D03', 'LYKEION', 'ters açı', "Aristoteles stoada durur; iki yol: içeri (kürsü) ve dışarı (kapı)",
  [('D03@yol', "ışık iki yöne ayrılır")], CUT, "", ""),
 ('D04', 'LYKEION', 'ayrıntı', "Masada yazılmış savunma rulosu; el onu bırakır",
  [('D04@yazdı', "rulo kapanır"), ('D04@beklemedi', "el çekilir, rulo masada kalır")], CUT, "", ""),
 ('D05', 'KACIS', 'geniş', "Aristoteles kapıdan çıkar; arkasında okul ve rulolar; yol denize iner",
  [('D05@bırakıyor', "kapıda geri bakar"), ('D05@halkis', "tekne kıyıdan ayrılır")], CUT, "", "BEDEL; omzunda torba, sopa yok"),
 ('D06', 'KACIS', 'yakın', "Teknede Aristoteles'in yüzü (¾), arkada uzaklaşan Atina",
  [('D06@aklını', "bakışı ileri döner")], CUT, "", "Kurye 'ben' 2: yüz sakin, kahramanlık pozu yok"),
 ('D07', 'SON', 'orta', "Kanca karesinin dönüşü: ikiye bölünmüş kare, solda lekythos kâse",
  [('D07@ikinci', "sağdaki tekne uzaklaşır"), ('D07@Sokrates', "soldaki kâse söner")], FADE(.6), "", ""),
 # ── E · Vasiyet ──
 ('E01', 'VASIYET', 'geniş', "Khalkis: deniz kıyısında ev; içeri girilir",
  [('E01@yazdırıyor', "kamera odaya girer")], CUT, "", ""),
 ('E02', 'DERLEYICI', 'orta', "Okuyucu sahnesi: beş yüz yıl sonra bir derleyici kandil başında eski bir ruloyu kendi kitabına geçirir",
  [('E02@rastladığını', "eski rulo açılır"), ('E02@geçirir', "kalem yeni sayfaya geçer")], FADE(.5), "", ""),
 ('E03', 'VASIYET', 'yakın', "Yatakta Aristoteles yazdırır, kâtip yazar (kapı Y1)",
  [('E03@kemikleri', "Aristoteles bir an susar, başını çevirir")], CUT, "", "Düz ağız; yastık yok, örtü yeşil değil"),
 ('E04', 'VASIYET', 'ayrıntı', "Kâtibin tableti, satırlar",
  [('E04@davrandı', "kâtip başını kaldırır")], CUT, "", ""),
 ('E05', 'VASIYET', 'ters açı', "Kapı aralığında beklenen gençler (azat edilecekler), yüzleri ayrık",
  [('E05@hemen', "biri öne adım atar"), ('E05@evlendiğinde', "ötekiler bekler")], CUT, "", "Ten serinin tonu; zincir/halka yok; sıra değil"),
 ('E06', 'VASIYET', 'orta', "Rulo açılır, 'satılmasın' satırı (kapı Y2–Y4); 'azat'ta genç eşikte geri bakıp çıkar",
  [('E06@satılmasın', "rulo açılır"), ('E06@azat', "kapı aralanır, genç çıkar")], CUT, "", "Çıkan figür sakalsız genç, torbalı"),
 ('E07', 'VASIYET', 'ayrıntı', "Kâtibin tabletinde başka satırlar; kapı yine kapanır",
  [('E07@değil', "kapı kapanır")], CUT, "", ""),
 ('E08', 'POLITIKA', 'yakın', "Aynı el, genç: Politika rulosuna yazar",
  [('E08@Politika', "rulo açılır")], CUT, "", ""),
 ('E09', 'POLITIKA', 'ayrıntı', "Sütun yazısı (1255a1–2 Yunancası) kamera boyunca kayar",
  [('E09@köle', "kayma durur")], CUT, "", "Yazı yalnız Aristoteles'in elinden; y < 880"),
 ('E10', 'SIIR', 'orta', "Frizdeki Hermias'a dönüş (C09 karesi), gölgesinde tezgâh",
  [('E10@köleydi', "gölge belirir")], CUT, "", ""),
 ('E11', 'SON', 'geniş', "İki rulo yan yana: Politika ve vasiyet",
  [('E11@vasiyet', "vasiyet rulosu ışığa döner")], CUT, "", ""),
 ('E12', 'POLITIKA', 'yakın', "Politika'nın son sütunları; 1330a32–33 satırı",
  [('E12@ödül', "satır parlar"), ('E12@anlatacağız', "kalem satırın sonunda durur")], CUT, "", ""),
 ('E13', 'POLITIKA', 'ayrıntı', "Satırdan sonra boş sütun; rulo yarım kesilmiş kenarla biter",
  [('E13@yarım', "kamera boş sütunda durur")], CUT, "", ""),
 ('E14', 'EL', 'orta', "Kuryenin eli vasiyet rulosunu boş sütunun yanına koyar",
  [('E14@ödülün', "iki rulo yan yana"), ('E14@sayfa', "vasiyet boş sütunun üstüne kayar")], FADE(.6), "", ""),
 # ── G · Ayna ──
 ('G01', 'VASIYET', 'geniş', "Khalkis evi dışarıdan, akşam (açık); kapı kapalı",
  [('G01@öldü', "pencerede ışık söner")], CUT, "", "Ölüm gösterilmez; sanduka/yeşil örtü yok"),
 ('G02', 'LEKYTHOS', 'orta', "Lekythos: Sokrates ve yanında rulo yazan genç Platon",
  [('G02@Kaldı', "Sokrates oturur"), ('G02@Platon', "Platon yazar")], CUT, "", ""),
 ('G03', 'VASIYET', 'yakın', "Kırmızı figür: Aristoteles'in eli vasiyet rulosunu kâtibe uzatır",
  [('G03@Gitti', "el çekilir"), ('G03@yaptı', "rulo kâtibin elinde kalır")], CUT, "", ""),
 ('G04', 'SON', 'geniş', "İkiye bölünmüş kare: lekythos ve kırmızı figür, ortada boş zemin",
  [('G04@hatırlasınlar', "iki yarı yavaş birbirine yaklaşır")], CUT, "", ""),
 ('G05', 'SON', 'orta', "Bitiş ekranı: lekythos Sokrates solda küçük; orta-sağ ve üst boş",
  [('G05@Sokrates', "Sokrates başını kaldırır")], CUT, "", "Son 20 sn bitiş ekranı öğelerine boş"),
]

CIKAN = {'E02'}  # Fable son okuma O1 (3 Aralık): E02 filmden çıktı; P037 numarası boş kalır, sonraki planların numarası değişmez

def A(at):
    m = re.match(r'^([A-Z]\d+[a-z]?)(?:@([^#+-]+)(?:#(\d+))?)?([+-][\d.]+)?$', at)
    if not m: raise SystemExit('çapa bozuk: ' + at)
    sid, w, n, off = m.group(1), m.group(2), int(m.group(3) or 0), float(m.group(4) or 0)
    if sid not in CUES: raise SystemExit(f'cümle yok: {at}')
    if not w: return CUES[sid]['s'] + off
    nw = w.lower().replace('i̇', 'i').replace('I', 'ı')
    k = 0
    for x in WORDS:
        if x['id'] == sid and x['w'].startswith(nw.replace('İ', 'i').lower()):
            if k == n: return x['s'] + off
            k += 1
    print(f'UYARI kelime yok: {at} (cümle başı kullanıldı)'); return CUES[sid]['s'] + off

planlar, rows = {}, []
for i, (at, st, ol, ne, ey, tr, yazi, has) in enumerate(P):
    if at in CIKAN: continue
    pid = f'P{i+1:03d}'
    assert st in SETLER, st
    planlar[pid] = {'at': at, 'set': st, 'olcek': ol, 'ne': ne, 'eylem': [{'at': a, 'ne': n} for a, n in ey], 'tr': tr,
                    'yazi': yazi, 'hassasiyet': has, 'bolum': at[0], 'sahip': SAHIP[at[0]], 'levha': False}
    rows.append((pid, A(at), [A(a) for a, _ in ey]))
hata = 0
for k in range(1, len(rows)):
    if rows[k][1] <= rows[k-1][1]: print('SIRA HATASI', rows[k-1][0], rows[k][0]); hata += 1
    if planlar[rows[k][0]]['olcek'] == planlar[rows[k-1][0]]['olcek']: print('AYNI ÖLÇEK', rows[k-1][0], rows[k][0], planlar[rows[k][0]]['olcek'])
uzun = []
for k, (pid, t, es) in enumerate(rows):
    end = rows[k+1][1] if k + 1 < len(rows) else DUR
    isaret = sorted([t] + [e for e in es if t <= e < end] + [end])
    gap = max(b - a for a, b in zip(isaret, isaret[1:]))
    if gap > 5: uzun.append((pid, round(gap, 1), round(end - t, 1)))
print(f'{len(rows)} plan, film {DUR:.1f} sn; ortalama plan {DUR/len(rows):.1f} sn')
print('5 sn\'yi aşan eylemsiz aralık:', uzun)
json.dump(planlar, open(os.path.join(ROOT, 'planlar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(ROOT, 'planlar.js'), 'w', encoding='utf-8').write('// tools/planlar_kaynak.py tarafından üretildi\nwindow.PLAN = ' + json.dumps({k: {'id': k, **v} for k, v in planlar.items()}, ensure_ascii=False) + ';\n')
def mmss(t): return f'{int(t//60)}:{t%60:04.1f}'
L = ['# Aristoteles: plan listesi (tools/planlar_kaynak.py üretir)', '', '## Setler'] + [f'- **{k}**: {v}' for k, v in SETLER.items()]
L += ['', '| Plan | Zaman | Sahip | Set | Ölçek | Ne | Eylemler | Hassasiyet |', '|---|---|---|---|---|---|---|---|']
for pid, t, es in rows:
    p = planlar[pid]
    L.append(f"| {pid} | {mmss(t)} | {p['sahip']} | {p['set']} | {p['olcek']} | {p['ne'].replace('|','/')} | " + '; '.join(f"{e['at']}: {e['ne']}" for e in p['eylem']).replace('|','/') + f" | {p['hassasiyet']} |")
L += ['', '## 5 sn\'yi aşan eylemsiz aralıklar (sahip sözcüğe bağlı ara eylem ekler)', ''] + [f'- {pid}: en uzun boşluk {g} sn (plan {d} sn)' for pid, g, d in uzun]
open(os.path.join(ROOT, 'planlar.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if hata: raise SystemExit(f'{hata} sıra hatası')

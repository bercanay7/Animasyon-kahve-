# C2b: görsel dil kararına uyum (cekim_r2 → cekim_r3)

Girdi: `cekim_r2.md` (154 plan), `gorsel_ref/KARAR.md`, tur 13 kararı ve merkezin dört kuralı (Theodora baş/yüz yakını yok; en güçlü planlar geniş ve orta, ilk plan hazır 532 açılış karesi; el ve jest yok; 532'de kubbeli Ayasofya yok). Çıktı: `cekim_r3.md`. Senaryo, süre yöntemi, ilk 10 sn'deki iki kapak vaadi ve C2 düzeltmelerinin çekirdeği değişmedi. Kesme noktaları r2 ile aynı; plan numaraları (P001-P154) ve r2 kodları korunur.

## 0. Denetim

Aşağıdaki betik yalnız bitmiş `cekim_r3.md`'yi okur (üretici koddan bağımsız). Çalıştırma: `python3 -I denetim.py cekim_r3.md`. Dosya başlangıç sütununu bir ondalıkla yazdığı için süreler ±0,05 sn yuvarlanır (üreticinin kesin değerleri: en uzun P154 10,66 sn, en büyük eylemsiz aralık 3,54 sn).

```python
# C2b denetimi: cekim_r3.md'yi okur, yalnız dosyadaki metinden hesaplar.
import re, sys
YOL = sys.argv[1] if len(sys.argv) > 1 else 'cekim_r3.md'
FILM = 776.98                      # anlatım 771,98 + bitiş kartı 5,0
metin = open(YOL, encoding='utf-8').read()
satirlar = metin.split('\n')
sayi = lambda s: float(s.replace(',', '.'))
def sn(tc):                        # "m:ss,s" -> saniye
    m, r = tc.split(':'); return int(m) * 60 + sayi(r)

# 1. Planlar
P = []
for i, s in enumerate(satirlar):
    if re.match(r'^\| P\d{3} \|', s):
        c = [x.strip() for x in s.strip('|').split(' | ')]
        P.append(dict(sat=i + 1, id=c[0], st=sn(c[2]), olc=c[4], gor=c[5], kam=c[6], gec=c[7], ek=c[8], ses=c[9]))
for k, p in enumerate(P):
    p['dur'] = (P[k + 1]['st'] if k + 1 < len(P) else FILM) - p['st']
n = len(P); ort = FILM / n
uz = max(P, key=lambda p: p['dur'])
print(f"plan sayısı: {n}   ortalama: {ort:.2f} sn   en uzun: {uz['id']} {uz['dur']:.2f} sn")

# 2. Eylemler ve eylemsiz aralık (Kamera sütunundaki durak yazımından)
ey_rx = re.compile(r'→ (?:`[^`]+`|sessiz olay) (\d+,\d)(?: \(~(\d+,\d+) sn\))?')
en_buyuk = (0, ''); toplam = 0; ardisik = []
for k, p in enumerate(P):
    ey = [(sayi(a), sayi(b) if b else 0.0) for a, b in ey_rx.findall(p['kam'])]
    toplam += len(ey); son = 0.0
    for t, d in sorted(ey):
        en_buyuk = max(en_buyuk, (t - son, p['id'])); son = t + d
    en_buyuk = max(en_buyuk, (p['dur'] - son, p['id']))
    if k and P[k - 1]['olc'].split('→')[-1].strip() == p['olc'].split('→')[0].strip():
        ardisik.append(p['id'])
print(f"eylem: {toplam}   10 sn'de: {toplam / FILM * 10:.2f}   en uzun eylemsiz aralık: {en_buyuk[0]:.2f} sn ({en_buyuk[1]})")
print(f"aynı ölçekte ardışık çift: {len(ardisik)} {ardisik}")

# 3. El / jest sözcükleri
bolum = {}; ad = 'giriş'
for i, s in enumerate(satirlar):
    if s.startswith('## '): ad = s[3:].strip()
    bolum[i + 1] = ad
el_rx = re.compile(r'(?<![\wçğıöşüÇĞİÖŞÜ])(el|uzat|tut|jest|gösterir|parmak|kol)[\wçğıöşü]*', re.I)
tablo, kural = [], []
for i, s in enumerate(satirlar):
    for m in el_rx.finditer(s):
        once = s[:m.start()]
        capa = once.count('`') % 2 == 1          # ters tırnak içi = senaryo sözcüğü (çapa)
        kayit = (i + 1, m.group(0), bolum[i + 1])
        (tablo if re.match(r'^\| P\d{3}', s) else kural).append(kayit + ('senaryo çapası' if capa else 'AÇIKLANMALI',))
print(f"el|uzat|tut|jest|gösterir|parmak|kol: plan tablolarında {len(tablo)} eşleşme")
for x in tablo: print('   satır', x[0], x[1], '->', x[3])
print(f"   tablo dışında {len(kural)} eşleşme (Sabitler/Ön sınamalar kural metni):")
for x in kural: print('   satır', x[0], x[1], '(', x[2][:24], ')')

# 4. Renk adları
renk_rx = re.compile(r'(?<![\wçğıöşü])(mor|kehribar|purple|amber)[\wçğıöşü]*', re.I)
disarida = [(i + 1, m.group(0)) for i, s in enumerate(satirlar) for m in renk_rx.finditer(s) if bolum[i + 1] != 'Açık sorular']
icerde = sum(1 for i, s in enumerate(satirlar) for m in renk_rx.finditer(s) if bolum[i + 1] == 'Açık sorular')
print(f"renk adı (mor/kehribar/purple/amber): Açık sorular dışında {len(disarida)} {disarida}; Açık sorular içinde {icerde}")

# 5. Theodora yakınları
ty = [(p['id'], p['olc'], re.search(r'\(Theodora yakını: (.*?)\)\*', p['gor']).group(1)) for p in P if '(Theodora yakını:' in p['gor']]
print(f"Theodora yakını: {len(ty)}")
for x in ty: print('  ', x[0], x[1], '->', x[2])
isaretsiz = [p['id'] for p in P if p['olc'].split()[0] in ('yakın', 'ayrıntı') and 'Theodora' in p['gor'] and '(Theodora yakını:' not in p['gor']]
print(f"   Theodora geçen işaretsiz yakın/ayrıntı plan: {len(isaretsiz)} {isaretsiz}")

# 6. Damga ve etiketlerde Türkçe büyük harf (noktasız I yalnız ı'dan gelen sözcüklerde)
ek_sozcuk = set(w for p in P for w in re.findall(r'\b[A-ZÇĞİÖŞÜ]{2,}\b', p['ek']))
izinli_I = {'ARALIK', 'KAPISI', 'NİKA'}
print('damga/etiket sözcükleri:', ' '.join(sorted(ek_sozcuk)))
print('   ASCII "I" içeren, izin listesinde olmayan:', [w for w in ek_sozcuk if 'I' in w and w not in izinli_I])
```

Çıktı:

```
plan sayısı: 154   ortalama: 5.05 sn   en uzun: P154 10.68 sn
eylem: 429   10 sn'de: 5.52   en uzun eylemsiz aralık: 3.60 sn (P143)
aynı ölçekte ardışık çift: 0 []
el|uzat|tut|jest|gösterir|parmak|kol: plan tablolarında 4 eşleşme
   satır 153 tutar -> senaryo çapası
   satır 153 tutar -> senaryo çapası
   satır 185 tutkusu -> senaryo çapası
   satır 185 tutkusu -> senaryo çapası
   tablo dışında 19 eşleşme (Sabitler/Ön sınamalar kural metni):
   satır 3 kolajı ( giriş )
   satır 50 el ( Sabitler )
   satır 50 El ( Sabitler )
   satır 50 kol ( Sabitler )
   satır 50 Eliyle ( Sabitler )
   satır 50 gösterir ( Sabitler )
   satır 50 uzatır ( Sabitler )
   satır 50 tutar ( Sabitler )
   satır 50 el ( Sabitler )
   satır 50 ele ( Sabitler )
   satır 53 elbise ( Sabitler )
   satır 53 elbisesi ( Sabitler )
   satır 69 el ( Sabitler )
   satır 69 kol ( Sabitler )
   satır 69 el ( Sabitler )
   satır 70 Kol ( Sabitler )
   satır 94 kol ( Sabitler )
   satır 94 kol ( Sabitler )
   satır 354 elsiz ( Ön sınamalar (merkez) )
renk adı (mor/kehribar/purple/amber): Açık sorular dışında 0 []; Açık sorular içinde 6
Theodora yakını: 7
   P004 yakın -> duvara düşen gölge: diadem bandı + manto hattı; sahne gölgesine döner
   P011 ayrıntı -> üç kızın kucakları ve çelenkler (baş kadraj dışında)
   P037 ayrıntı -> kodeks sayfasında tam boy küçük mürekkep çizimi (baş yakını değil)
   P041 yakın -> kapıya düşen gölge: kısa sahne mantosu omuzdan kayar
   P084 yakın -> manto kıvrımı + geniş yaka + sağ omuz tokası
   P142 ayrıntı -> mozaikte manto ve yaka taşları
   P144 yakın -> yastık üstünde diadem (VURGU taş söner)
   Theodora geçen işaretsiz yakın/ayrıntı plan: 0 []
damga/etiket sözcükleri: ARALIK AYASOFYA BUGÜN BİNALAR ESKİ GİZLİ KAPISI KONSTANTİNOPOLİS KİTAP MAVİLER MÖ NİKA NİSAN OCAK RAVENNA SİCİLYA YEŞİLLER ÖLÜM
   ASCII "I" içeren, izin listesinde olmayan: []
```

**Eşleşmelerin gerekçesi.**

- Plan tablolarındaki 4 eşleşme senaryo sözcüğüdür, görüntü değil: P015 `tutar` ("…takımı tutar"; o anda iki kümede baş dalgası) ve P037 `tutkusu` ("büyük bir tutkusu var"; o anda kodeks çiziminde Jüstinyen bir adım yürür). Her biri Görsel ve Kamera sütununda birer kez geçer. Senaryo değiştirilmediği için çapa sözcüğü kalır; o anlardaki olay nesne olayıdır.
- Satır 3 "kolajı": üslup adı (arşiv kolajı, KARAR).
- Satır 50, 69, 70: Sabitler'deki yasak ve kural metni ("Yüz yok, el yok"; "nesne el değiştirir = yen ağzından yen ağzına"; "Kol yok" kalabalık kuralı). Yasağı yazmak için sözcük geçer.
- Satır 53 "elbise/elbisesi": KARAR'daki dönem kostümü terimi.
- Satır 94: hassasiyet listesindeki yasak poz ("öne uzanan düz kol"); kaçınılacak şeyin adı.
- Satır 354 "elsiz": Ön sınama 7'nin ölçütü.
- Renk adı: Açık sorular dışında 0. Açık sorular içindeki 6 geçiş, istenen soru 0'ın metnidir (senaryo sözcükleri ve iki seçenek).
- Theodora yakını: 7 planın 7'si de nesne (gölge, kucak ve çelenk, kodeks çizimi, manto kıvrımı ve yaka, mozaik taşları, yastıktaki diadem); başı yakın planda gösteren plan 0. Başı yalnız orta planlarda görünür (P003, P005, P082, P085, P087, P090 vb.).

## Sayım

| Kategori | Plan |
|---|---|
| El ve jest kaldırıldı | 32 |
| Yakın plan nesneye çevrildi | 8 |
| Set değişti | 16 |
| Hassasiyet için değişti | 35 |
| Öteki (ölçek, tempo, zaman sıçraması, yaş, kalabalık, damga) | 46 |
| **İçeriği değişen ayrı plan** | **97 / 154** |

Bir plan birden çok kategoride olabilir. Kalan 57 planda kayda geçen içerik değişikliği yok; Görsel metni KARAR terimleriyle (VURGU, set kodu, `KALABALIK.serit`, `R.ates`) yeniden yazıldı, kesme ve çapa sözcükleri r2 ile aynı.

Her yeni denetim r3 üzerinde geçti: plan içi en büyük eylemsiz aralık 3,54 sn (hedef ≤ 4, sınır ≤ 5), iki eylem arası en kısa 0,64 sn (≥ 0,6), son eylemden kesmeye en kısa 0,79 sn (≥ 0,7), aynı ölçekte ardışık çift 0. Eylem 429, 10 sn'de 5,52. Ölçek dağılımı: orta 53, geniş 48, yakın 26, ayrıntı 23, geçişli 4.

## 1. El ve jest kaldırıldı (32)

El ya da jest içeren her plan tek tek yeniden kuruldu. Kural: nesne yen ağızları arasında durur, yen ağzından yen ağzına geçer ya da kendisi hareket eder; tavır adımla, baş hareketiyle ve ötekilerin ona dönmesiyle taşınır. Kadraj dışından giren el, nesne ya da figür de kaldırıldı (nesne kadrajda baştan durur).

- **P003** (A03+A04; orta → geniş → orta): oturan kadının ayağa kalkışı → bir adım öne; tavır ötekilerin baş dönüşüyle
- **P011** (B02; yakın → ayrıntı): kucaktaki çelenkler → yen ağızları arasında; el yok
- **P012** (B03; orta → yakın): anahtar elde → belde asılı
- **P013** (B04; orta): kadraj dışından kayan kese → kadrajın içinde baştan duran kese; anahtar figürden figüre kendisi kayar
- **P017** (B07a; orta): kesikten kesiğe → yen ağzından yen ağzına; kadraja yürüyerek giriş → kadraj içinde adım
- **P020** (B09a; geniş): inen kalem → kadrajda duran kalem ucu
- **P024** (C02; geniş): taklit kol oyunuyla değil gölgeyle ve manto savuruşuyla
- **P035** (D03; orta → geniş): masaya kayan kitap → masada duran, kendiliğinden açılan kitap
- **P038** (D05b; orta): yukarıdan inen kapı → kadrajda duran, kapanan kapı
- **P063** (E12b; yakın): elinde kâğıt → yen ağızları arasında
- **P066** (E13b; geniş): sağdan giren adamlar → kadrajda baştan duran şerit
- **P070** (F02; orta): elindeki kitap → yen ağızları arasında
- **P071** (F03; yakın): kitabı koyan el → yen ağızlarından kayan kitap
- **P077** (F07; yakın): yandan kayıp gelen halka → kadrajda duran halka
- **P082** (G03; orta → geniş → orta): ayağa kalkış → bir adım; tavır ötekilerin baş dönüşüyle
- **P088** (G08b+G09a (söz 5); geniş → yakın): sandığa dökülen sikkeler (kadraj dışından) → kendiliğinden açılan kapak
- **P090** (G10 (söz 7); yakın → orta): toka jesti kaldırıldı: adım ve baş dönüşleri
- **P092** (G11b; ayrıntı): konan kesikler → masada duran, kendiliğinden kayan kesikler
- **P094** (G12b; geniş): kesikten kesiğe → yen ağzından yen ağzına
- **P097** (H03; orta): kayarak gelen kapı kâğıdı → kadrajda kapanan kapı
- **P098** (H04; yakın): kılıç kabzasıyla vuran kol → sarsılan kapı
- **P099** (H05; orta): indirilen kılıç → kendiliğinden inen kılıç ucu
- **P103** (H07b; yakın): kılıç çeken el → kınından kayan kılıç
- **P106** (H09; orta): "çekip indiren" eller yok: kâğıt kendisi kayar
- **P107** (H10a; orta → yakın): kenardan giren mızraklar → kenarda baştan duran mızraklar
- **P114** (I01b; orta): kadraj dışından inen blok → kadrajda asılı blok
- **P123** (J02a; ayrıntı): masaya yerleşen kitaplar → masada duran, ışığa çıkan kitaplar
- **P124** (J02b; yakın): aradan çıkan ayraç → yerinde duran, ışığa çıkan ayraç
- **P129** (J05b; orta): sayfaya giren kalem → kenarda duran kalem ucu
- **P139** (J10b; ayrıntı): kadraj dışından inen pres → kadrajda duran plaka
- **P143** (J12b; orta): eller pelerin altında → yen yok, el yok
- **P145** (K02; geniş): dizilen gemiler → sisten öne çıkan gemiler

## 2. Yakın plan nesneye çevrildi (8)

Theodora'nın baş ya da yüz yakını olan her plan tek tek yeniden kuruldu: ya nesne yakınına (gölge, manto, yaka, diadem, taş) ya da başın göründüğü orta plana. Sonuçta r3'te 7 Theodora yakını var, hepsi nesne (bkz. denetim): P004, P011, P037, P041, P084, P142, P144. Toka (küçük nesne) yalnız P084'te, ikinci işaret olarak.

- **P004** (A05; yakın): omuz üstü kadın yakını → duvardaki gölge (diadem ve manto hattı)
- **P005** (A06; yakın → orta): profil yakını → orta plan; imza toka değil manto + yaka + diadem
- **P019** (B08; yakın → orta): kız yakını → orta plan
- **P041** (D07b; yakın): Theodora yakını → kapı ve gölge
- **P084** (G05 (söz 1); yakın): 3/4 baş yakını → manto kıvrımı + yaka + toka
- **P090** (G10 (söz 7); yakın → orta): profil yakını → orta plan; toka jesti → adım
- **P142** (J12a; ayrıntı): yüz bölgesinin taşları → manto ve yaka taşları
- **P144** (K01; yakın): Theodora profili → yastık üstünde diadem

## 3. Set değişti (16)

Set bütçesi r2'de 28 iken r3'te 27: SARAY-ODA (13) ve SARAY-SALON (8) tek BİZANS-ODA modülünde (26 plan) birleşti; konsey de BİZANS-ODA'da (kathisma değil). ŞEHİR seti merkezin açılış karesine göre ŞEHİR-532 oldu. Hipodrom içi (HİPODROM-TRİBÜN, HİPODROM-KUM) Ön sınama 3'e bağlandı. Kalabalıklar her yerde `KALABALIK.serit`.

- **P001** (A01; geniş): akşam alacalı tek bina → merkezin 532 gece açılış karesi
- **P003** (A03+A04; orta → geniş → orta): saray odası → BİZANS oda seti (sütun arası pencere)
- **P030** (C07; orta): düz açık kâğıt → BİZANS oda (avluya açılan)
- **P031** (D01a; orta → geniş): düz gölge duvarı → BİZANS oda (taht salonu)
- **P040** (D07a; geniş): düz kâğıt → BİZANS oda
- **P043** (D09; orta): düz zemin → BİZANS oda
- **P062** (E12a; orta): saray salonu → BİZANS oda
- **P064** (E12c; geniş): saray salonu → BİZANS oda
- **P080** (G01; geniş): konsey: kathisma değil BİZANS oda
- **P081** (G02; geniş → orta): saray odası → BİZANS oda (konsey)
- **P082** (G03; orta → geniş → orta): BİZANS oda
- **P085** (G06a (söz 2); orta): BİZANS oda
- **P091** (G11a; geniş): BİZANS oda
- **P099** (H05; orta): saray → BİZANS oda
- **P121** (J01b; geniş): saray salonu → BİZANS oda
- **P122** (J01c; orta): BİZANS oda tahtları

## 4. Hassasiyet için değişti (35)

KARAR §5 hassasiyet listesine göre: hale okuması (yuvarlak ışık, başın arkasında taç gölgesi, alev halesi), yukarıdan inen ışık sütunu, secde ya da biat okuması (kümenin yatması), haç ya da T okuması (darağacı), film şeridi ya da hapis okuması (dikey parmaklık), rahip yakası okuması (göğüste tablion), başörtüsü okuması (gür saç kütlesi), ölüm meleği okuması (tiranın asası), mum alayı okuması (dizili meşaleler). Yangın her yerde `R.ates`, `BIZ.yangin`, `BIZ.pencereAlev` ve yuvarlak dilli alevle.

- **P001** (A01; geniş): alev açık kâğıt + hale kaldırıldı; iki tonlu yuvarlak dilli alev, pencereden yalayan ateş; sütun kalın porfir
- **P004** (A05; yakın): yuvarlak ışık konisi → dikdörtgen ışık kaması (hale okuması)
- **P012** (B03; orta → yakın): dikey kafes parmaklığı → baklava örgü (film şeridi okuması)
- **P014** (B05a; geniş): loca önünde parmaklık yok: dolu parapet
- **P015** (B05b+B06a; orta): kafes baklava örgü
- **P018** (B07b; geniş): kafes baklava örgü
- **P019** (B08; yakın → orta): yukarıdan ışık konisi → yandan ışık
- **P030** (C07; orta): tablion göğüste → bel hizasında (rahip yakası okuması)
- **P034** (D02b; geniş → orta): kümenin toplu yatması (C2 bulgu 24) → baş dalgası + ses halkası (secde/biat okuması)
- **P035** (D03; orta → geniş): tablion bel hizasında
- **P039** (D06; orta → ayrıntı): geniş başörtülü imparatoriçe → diademli, başı açık
- **P046** (E01; geniş): darağacı Π biçimi (T/haç okunmasın); kalabalık dizilmez, düzensiz sıklaşır
- **P048** (E03; geniş): darağacı Π biçimi
- **P053** (E06b; geniş): koyu korkuluk → dolu parapet
- **P054** (E07; orta): kümelerin locaya doğru yatması → baş dalgası + ses halkası (biat/secde okuması)
- **P055** (E08; orta → yakın): çentikler eğik, çaprazlayan çizgi yok
- **P059** (E10a; geniş): açık hale + alev kâğıdı → BIZ.yangin ve pencereAlev; meşaleler yatık, sıra yok (mum alayı okuması)
- **P060** (E10b; orta): hale → BIZ.yangin, R.ates
- **P066** (E13b; geniş): alev halesi → R.ates ışığı
- **P068** (E14b; geniş → yakın): hale → pencereAlev
- **P071** (F03; yakın): gökten düşen ışık → yandan ışık; kümenin yatması → baş dalgasının durulması
- **P072** (F04; geniş): yatan kümenin kalkması → baş dönüşü + sopalar
- **P073** (F05a; orta): gür beyaz saç kütlesi → kısa saç, kulak ve ense açık (başörtüsü okuması); kandil nişte
- **P077** (F07; yakın): kısa saç; hale denetimi
- **P084** (G05 (söz 1); yakın): yaka incileri az, VURGU tonunda
- **P087** (G07b+G08a (söz 4); orta): taç gölgesi başın arkasında değil yanda (hale okuması)
- **P091** (G11a; geniş): kandil nişte
- **P095** (H01; orta): dikey mızrak sırası → eğik mızraklı düzensiz küme (ön planda sık dikey çizgi)
- **P118** (I03a; orta → geniş): yukarıdan ışık sütunu → yandan ışık şeridi
- **P119** (I03b; yakın): ışık sütunu → yan ışık şeridi
- **P122** (J01c; orta): kümenin öne yatması → ses halkası (biat okuması)
- **P129** (J05b; orta): kandil nişte
- **P145** (K02; geniş): tiranın asası kaldırıldı (ölüm meleği okuması): kalkan
- **P146** (K03; yakın): asa → kalkan
- **P148** (K05a; orta): tiranın asası → kalkan

## 5. Öteki değişiklikler (46)

- **P002** (A02; orta): alaca saat → gece (açılış karesiyle aynı gök)
- **P003** (A03+A04; orta → geniş → orta): kapak A: baş orta planda görünür
- **P006** (A07; geniş): kalabalık KALABALIK.serit; gök gece
- **P007** (A08; orta): kalabalıktan tek kümeye iniş (Ön sınama 4)
- **P008** (A09; orta → yakın): orta → yakın (ardışık ölçek); gece
- **P009** (B01a; geniş): büyük sıçrama: 0,6 sn sessizlik (KARAR §3)
- **P011** (B02; yakın → ayrıntı): yakın → ayrıntı (başlar kadraj dışında)
- **P012** (B03; orta → yakın): orta → yakın
- **P014** (B05a; geniş): Hipodrom içi: Ön sınama 3
- **P019** (B08; yakın → orta): çocuk imzası atkı (toka değil)
- **P022** (B10; orta → yakın): orta → yakın (sayfa)
- **P023** (C01; orta): yaş geçişi KARAR kiti (yas değeri); manto hattı tur 13
- **P026** (C04; ayrıntı): eylem yoğunluğu: 2 → 4
- **P030** (C07; orta): P030 eylemsiz 4,53 sn → ≤ 2,3 sn
- **P031** (D01a; orta → geniş): orta → geniş; oturan erkek tam boy sınanır (Ön sınama 5)
- **P032** (D01b; geniş → orta): geniş → orta
- **P033** (D02a; orta → geniş): orta → geniş
- **P034** (D02b; geniş → orta): geniş → orta; Hipodrom içi Ön sınama 3
- **P035** (D03; orta → geniş): orta → geniş
- **P036** (D04; geniş → orta): geniş → orta; inen kemer → açığa çıkan kemer
- **P037** (D05a; yakın → ayrıntı): yakın → ayrıntı
- **P039** (D06; orta → ayrıntı): orta → ayrıntı
- **P043** (D09; orta): damga ≤ 3 sn
- **P048** (E03; geniş): eylemsiz 4,2 sn → ≤ 1,3 sn
- **P052** (E06a; orta → yakın): orta → yakın (ardışık ölçek)
- **P055** (E08; orta → yakın): orta → yakın
- **P068** (E14b; geniş → yakın): geniş → yakın
- **P075** (F06a; geniş → orta): geniş → orta
- **P076** (F06b; orta → geniş): orta → geniş
- **P081** (G02; geniş → orta): geniş → orta
- **P086** (G06b+G07a (söz 3); ayrıntı): renk adı yok: VURGU (senaryodaki "mor" sözcüğü için Açık soru 0)
- **P087** (G07b+G08a (söz 4); orta): eylemsiz 4,2 sn → ≤ 2,3 sn
- **P088** (G08b+G09a (söz 5); geniş → yakın): geniş → yakın
- **P089** (G09b (söz 6); orta → geniş): orta → geniş
- **P107** (H10a; orta → yakın): orta → yakın; kalabalıktan tek figüre iniş
- **P117** (I02b; geniş → orta): büyük sayfa çevirme → küçük sıçrama (cümle ortası; KARAR §3); geniş → orta
- **P118** (I03a; orta → geniş): orta → geniş
- **P119** (I03b; yakın): kalabalıktan tek figüre iniş
- **P120** (J01a; orta): yaş riği → yas değeri (KARAR §2)
- **P125** (J03; yakın → ayrıntı): yakın → ayrıntı
- **P143** (J12b; orta): damga ≤ 3 sn; renk adı yok
- **P144** (K01; yakın): plan içi sayfa çevirme → küçük sıçrama (0,35 sn)
- **P151** (L01; orta → geniş): orta → geniş
- **P152** (L02; orta → geniş): kız imzası atkı (toka değil)
- **P153** (L03; geniş → orta): geniş → orta
- **P154** (L04; orta → yakın → geniş): orta → yakın → geniş (ardışık ölçek)

## 6. KARAR ile çeliştiği için geri alınan önceki düzeltmeler

- **Kalabalığın toplu yatması (C2 bulgu 24, ayrıca bulgu 20'nin kalabalık kısmı).** P034, P054, P071, P072, P122: yatma ve kalkma secde/biat okuması verdiği için kaldırıldı; yerine baş dalgası, baş dönüşü ve ses halkası.
- **Sağ omuzda iri toka + asimetrik çapraz pelerin ana imza olarak (C2 bulgu 13).** Ana imza artık giysi büyüklüğünde: VURGU manto (ön kenar bele kadar dikey, sonra çapraz geri; tur 13), geniş mücevherli yaka ve `tac532`. Toka küçük nesne olarak yalnız yakında ikinci işaret (P084). Çocukta imza atkı (P019, P152).
- **"Alev açık kâğıt + hale" çözümü.** P001, P059, P060, P066, P068: `R.ates`, `BIZ.yangin`, `BIZ.pencereAlev`, iki tonlu yuvarlak dilli alev.
- **Tiranın asası (C2 bulgu 39 gerekçesindeki asa kesiği dahil).** P145, P146, P148: asa ölüm meleği okuması verdiği için kalkan. P149'daki iğne deliği (bulgu 39) korunur.
- **Işık konisi ve yukarıdan ışık.** P004 sahne konisi (bulgu 9) dikdörtgen ışık kamasına; P019, P071 (bulgu 20'deki "ışık gökten düşer"), P118, P119 yukarıdan ışık yandan ışığa.
- **P001'in alaca saati ve tek binası (C2 bulgu 7 ve r2 değişiklik notundaki P001-P008 alaca saati).** P001 merkezin hazır 532 gece açılış karesi; P002-P008 aynı gece.
- **Toka yakını ve profil yakınları.** A05/P004 omuz yakını, A06/P005 profil yakını, G05/P084 3/4 baş yakını, G10/P090 profil yakını ve toka jesti (bulgu 3'ün jest kısmı), K01/P144 profil: nesne yakınına ya da orta plana. P090'daki dikey yükselen manto (bulgu 3'ün çekirdeği) korunur.
- **Yaş riği.** P023, P120: KARAR'ın sürekli `yas` değeri; yaş geçişi 1-1,5 sn, başka eylem yok.
- **3 sn'yi aşan damgalar (bulgu 10'un kuralı içinde).** P043, P143, P145 ve P005-P006 damgası ≤ 3 sn; Bebas, `toLocaleUpperCase('tr')`.
- **P117 ve P144'teki büyük sayfa çevirmeleri (bulgu 25).** İkisi de cümle ortasında düştüğü için KARAR §3 gereği küçük sıçrama (0,35 sn kayan sayfa). Büyük sıçrama dört: P009, P046, P116, P138.
- **Kadraj dışından giren figür ve nesne.** Bkz. bölüm 1 (P013, P017, P020, P066, P088, P097, P107, P114, P139, P145 vb.): nesne ve figür kadrajda baştan durur, olay kadraj içinde.
- **Hypatios'un gür saçı, göğüste tablion, dikey parmaklık (bulgu 4'ün torq kısmı dışındaki kostüm notları ve r2 değişiklik notundaki tablion).** Hypatios kısa saçlı (P073, P077); Jüstinyen'in tablionu bel hizasında (P030, P035); ayı kafesi baklava örgü (P012, P015, P018); loca önü dolu parapet (P014, P053).

## 7. Korunan C2 çekirdeği

- İki kapak vaadi ilk 10 sn'de: yanan şehir 0,0 sn (P001), VURGU mantolu kadın 7,4 sn (P003 `Bir`, geniş açılıştan orta plana).
- Süre yöntemi ve 154 kesme noktası; ortalama 5,05 sn; P006 ve P008 bölmeleri (bulgu 11, 12); söz bölümü P084-P090 (bulgu 15).
- Tek şehir bağı (P001-P008), liman üç gemi kanca ile kapanışta (bulgu 28), P002 sancağı (bulgu 35).
- Küçük alanda "ışık alır" yok (bulgu 17); boş kesik yalnız anlatım ölümü söylediğinde (bulgu 21); gölge ölüm dili değil (bulgu 23); P137, P089, P149 olduğu gibi.
- İki kayıt + rulo kodeks dili (bulgu 14), İncil hep kapalı (bulgu 20'nin kitap kısmı), torq biçimi (bulgu 4), P057 ve P094 örgü deseni (bulgu 30), P111 harita dili (bulgu 1), P108-P109 tepeden iniş (bulgu 2, 33).
- Damga ve etiket kuralları (bulgu 10, 31), P146 alıntısı ekran katmanında (bulgu 32), RAVENNA · ~547 (bulgu 38), P154 sessiz olay (bulgu 37).
- Set ve figür bütçesi disiplini (bulgu 22): 27 set, 27 figür türü.

## 8. Okunan dosyalarda talimat benzeri metin

Bulunmadı.

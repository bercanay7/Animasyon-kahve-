# Tur 7: doğrulanmış hataların düzeltmesi + malzeme ve ışık katmanı (12 Aralık)

Fable'ın bağımsız okuması ve merkezin denetimi (`07-fable-ve-merkez-okumasi.md`): dil Marcus ve Ölümsüzlük karelerinden belirgin biçimde yoksuldu; görsel zenginlik hiç ölçülmemişti. Tur 6'daki "iyileşme durdu" kararım bu yüzden erkendi; kabul ediyorum.

## Doğrulanmış hataların düzeltmesi
| Hata | Düzeltme |
|---|---|
| **Minare** (ince şerefeli kule + sivri tepe, `acilis_R1_alev`) | Konstantin sütunu kalın gövdeli (74 px; eskisi 34), kaideli, başlıklı; tepesinde dik heykel. Ayrıca heykelin uzun asası kaldırıldı (başı açık figür + uzun asa = ölüm meleği, HASSASIYET). Sütun damgayla çakışmasın diye sağa alındı. `lib/setler.js` `BIZ.sehir`. |
| **"YAş"** | Yazı tipi dosyaları sorunsuz (latin + latin-ext birlikte Ş Ğ İ Ç Ö Ü'yü kapsıyor; `fontTools` ile denetlendi). Sorun **Bebas Neue'nun büyük harf yazı tipi olması**: küçük harfli "ş" küçük kalıyor. Bebas'la yazılan bütün metin `toLocaleUpperCase('tr')` ile çevriliyor (`etiket`, `damga`, kit sayfası). |
| **Beyaz sivri alevler, disk duman** | Alev ikinci sıcak tonla (`R.ates`: koyu kırmızı-kahve dipten sarı öze), geniş ve yuvarlak uçlu dillerle, açık çekirdekli, kıvılcımlı; duman 14 köşeli düzensiz bulut sütunları, altta ateşle ısınır, yukarıda saydamlaşır. |
| **Havada ayak** (kaldırılan muhafızlar) | Kesik kâğıt artık **yana** çekilip sayfadan çıkıyor; ayaklar zeminde. |
| **Öne uzanan düz kol** | Kit: gövde eğilince kol yerçekimiyle sarkar (eğimin yalnız %30'u kola geçer). İmparatorun kolları dirsekten bükük, gövdeye yakın; Rudolf'un "korku" kolu göğse gelir (alna giden el de selam riskiydi). |
| **Batı masal tacı** | `tac532`: başı saran alın bandı biçiminde Bizans diademi (dikdörtgen ve yuvarlak taşlar, üstte küçük inci sırası, şakaktan 2 inci); geniş mücevher yaka (`yaka`). Rudolf'un tacı: halka + iki yarım kubbe (mitra) + kemer, sivri diş ve haç yok. |
| **PRAG tarih tutarsızlığı** | Bütün filmde tek biçim: **"PRAG · 1601"** (damga ve etiket). |

## Malzeme ve ışık katmanı (kolaj motoru v3, `lib/motor_kolaj.js`)
- **Kesim kenarı:** lifli, düzensiz saydamlıklı desenle (kâğıt lifi dokusu) kalın kesim payı; figürde 11 px, mimaride ince ve soluk (çizgi değil, kâğıt kenarı).
- **Kâğıt dokusu:** 960×540 leke + 900 lif + gren (eskisi 640×360 düz gürültü).
- **Baskı tramı:** gölgeli parçalarda 45° nokta deseni (`ton(..., { tram })`).
- **Gerçek malzeme parçaları:** Met Open Access, yalnız `isPublicDomain: true` (CC0): Hollar'ın gök taraması (haçlı kısımlar kırpıldı), 16. yy Yunanistan haritası, 1620 yazı örneği, Bizans/Roma mozaik taşları. Kayıt `VARLIKLAR.md` (kaynak URL, lisans, kırpım, bilerek alınmayan dinî eserler).
- **Plan başına tek ışık havuzu** (`R.havuz`): dışı kararır, içi ısınır; figür **düşen gölgeleri** bu ışıktan ters yöne, yere yatık.
- **Sahneye göre zemin değeri** (`R.palet`): gece (serin ve koyu), altın, krem, sepya.
- **Koyu ön plan çerçevesi** (`BIZ.cerceve`): perde + saçak, hokka ve tüy kalem, çatı sırtları.
- **Yangın için ikinci sıcak ton** (`R.ates`), vurgu renginden ayrı.

## Sahneler
- **532 açılış:** arkadan yangınla aydınlanan şehir: gece göğü ufukta turuncu, şehir siyah kâğıt siluet, pencereler ateş tonunda, düzensiz duman, gravür gök dokusu, ön planda yangını yansıtan su.
- **Saray içi:** kiriş tavan, taş duvar + tramlı ahşap lambri, kurşun kafesli pencereden döşemeye ışık kaması, duvarda çerçeveli gerçek harita (Rudolf'un sanat odası), soldaki pencereden ışık havuzu ve sağa düşen gölgeler, ön planda koyu perde.
- **Belge:** ceviz masa, gerçek harita ve 1620 yazı örneği arşivin içinde, masa lambası havuzu, kalkık kâğıt gölgeleri, ön planda hokka ve tüy kalem.

## Yan yana zenginlik (yeni ölçüt)
`kareler/tur7/zenginlik_tur6_once.jpg` (Tur 6) ve `kareler/tur7/zenginlik_tur7.jpg` (Tur 7); her ikisinde Marcus `C1_2_kandil` ve Ölümsüzlük P23. Tek kareler `kareler/tur7/*.jpg`.

| Kare | Tur 6 | Tur 7 | Dürüst hüküm (Tur 7) |
|---|---|---|---|
| 532 açılış | gri-kahve düz, beyaz diş alev, minare | arkadan ışıklı siluet şehir, sıcak gök, yansıma | Ölümsüzlük'e **denk** (değer yapısı, atmosfer); Marcus'tan **yoksul** (figür ayrıntısı yok, binalar düz kütle) |
| Saray içi | düz duvar, ışıksız, gölgesiz | ışık kaması, kafes, lambri, gerçek harita, perde, düşen gölge | Ölümsüzlük P23'e **denk**; figürler hâlâ iç çizgisiz düz siluet: Marcus'tan **yoksul** |
| Belge | tek tonlu kâğıt yığını | gerçek harita ve yazı, lamba, hokka, ceviz | **denk** (en çok kazanan kare) |

Yardımcı sayılar (480 genişlikte): değer aralığı (parlaklığın %3–97'si) Tur 6 → Tur 7: 162 → 117 (gece sahnesi bilerek koyu) · 162 → 145 · 136 → **188** (başvurular 164 ve 181). Ton, kenar ve doku sayıları zenginliği yakalamıyor: Tur 6 kareleri de başvurulara sayıca denk çıkıyordu. Hüküm gözle verildi.

## Ölçümler (korunuyor; öncelik değil)
532 açılış render: 290 ms/kare (malzeme katmanıyla +70). Senkron %78 (7/9), ortalama fark 0,04 sn; `kılıcı` görünmedi (kol hareketi bilerek küçüldü: düz kol yok), `yaklaş` kamera eylemi zaten zayıftı. Donma yok, eylemsiz en uzun 2,5 sn.

## Kalan yoksulluk (Tur 8'in işi)
1. **Figürler iç çizgisiz düz siluet** (Marcus'ta kazıma kıvrım, yaka, kemer, saç dokusu var). En büyük fark bu.
2. El yakın planı (R3) hâlâ sopa; diadem nesnesi "kutu" gibi.
3. Mimari kemer ve pencereler tekrar eden şablon; kalabalık yok.

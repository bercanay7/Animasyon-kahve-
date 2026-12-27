# Pazar analizi: her hafta kanalın bütünü

**24 Aralık 2026 güncellemesi (Bercan):** Her yayınlanan uzun video ve Short için 48. saat ve 7. gün verisi ayrıca düzenli olarak Studio’dan otomatik çekilip [VIDEO_OLCUM_TAKIBI.md](VIDEO_OLCUM_TAKIBI.md) dosyasına işlenir. Bu, aşağıdaki 23 Aralık kararının ayrı video ölçümünü kaldıran kısmını günceller; toplu Pazar analizi ve yayın/kapak kararlarının kullanıcıya bırakılması aynen sürer. Pazar raporu hazırlanırken önce bu arşivi kullan; dönemleri eşitle, eksik veriyi tahmin etme. Studio erişimi varsa video ölçümü için kullanıcıdan ekran görüntüsü istemeye gerek yok.

**Kullanıcının kararı (23 Aralık 2026):** "Haftalık video bazında yapıyorduk; bundan sonra her pazar genel analiz yapalım." Ayrı ayrı 7. gün ölçümü kalktı; o hafta 7. gününü dolduran videolar bu analizin içinde bir satırdır. Her pazar 10:42'de merkez sohbetinde kendiliğinden başlar.

## Soru
Kanal bu hafta büyüdü mü, neden, ve gelecek hafta neyi **bir tane** değiştirelim? Tablo bunun kanıtıdır, kendisi sonuç değildir.

## Veri
Video ölçümlerinin tek kaynağı **[VIDEO_OLCUM_TAKIBI.md](VIDEO_OLCUM_TAKIBI.md)** (kullanıcı, 24 Aralık: "oradaki veriler güncel, son sürüm, oradan ölçüm takibi yapacağız"). Veriyi düzenli olarak GPT çekip bu dosyaya işler (kullanıcı, 24 Aralık); merkez yalnız okur, dosyaya sayı yazmaz. Pazar sabahı önce `git pull`, sonra bu dosya okunur; ekran görüntüsü beklenmez. Günü geçtiği hâlde satırı olmayan video varsa kullanıcıya tek satırla söylenir. Tahminler de (`analiz/tahminler.md`) bu dosyadaki 48. saat ve 7. gün satırıyla sınanır. Windsor'a ve hesap bağlamaya dönülmez.

Arşivde kanal geneli yok. Kullanıcı şu ekranları getirirse eklenir; gelmezse analiz onlarsız yapılır, eksik tek satırla söylenir:
1. Studio → Analytics → Genel bakış, son 7 gün
2. Aynı yerde İçerik, son 7 gün (trafik kaynakları görünsün)
3. Kitle, son 7 gün
4. Gelişmiş mod, video tablosu, son 7 gün
5. O hafta çıkan Shorts'ların "izlemeye devam eden" yüzdesi
- YouTube son iki günü geç doldurur: hafta cumartesiden cumaya alınır, önceki haftayla ve son dört haftanın ortalamasıyla karşılaştırılır.
- Okunamayan sayı boş bırakılır, tahmin edilmez.

## Neye bakılır
| Başlık | Ölçü |
|---|---|
| Kanal | görüntüleme, izlenme süresi, gösterim, tıklama oranı, net abone |
| Kitle | yeni ve geri dönen izleyici; Shorts'tan uzun videoya geçen var mı |
| Kaynak | göz atma, önerilen, arama, Shorts akışı; hangisi büyüdü |
| Uzun videolar | haftayı taşıyan ilk beş video (eskiler dahil); 7. gününü dolduranlar, son 5 videonun medyanıyla (`OLCUT_CIZGISI.md`) |
| Shorts | görüntüleme, "izlemeye devam eden" yüzdesi, denenen açılış yöntemi |
| Tahminler | `analiz/tahminler.md`'de günü gelen satırlar: tuttu, tutmadı, okunamadı |

## Okuma kuralları
- Haftalık sayılar küçük: tek videonun yaptığı sıçrama kanalın büyümesi sayılmaz, adı yazılır. Birkaç puanlık fark yok sayılır.
- Uzun video ile Shorts toplanmaz, ayrı okunur.
- Neden kesin değilse "belki" denir ve onu sınayacak şey yazılır.

## Çıktı
- `analiz/YYYY-AA-GG-pazar.md`: tablo, okuma, tek öneri; bir önceki pazarın önerisi işe yaradı mı. Tahminler ve ölçüt çizgisi güncellenir, commit ve push.
- Kullanıcıya kısa mesaj: üç cümlelik sonuç, küçük tablo, bir öneri. Studio'da hiçbir şey değiştirilmez; öneriyi uygulamak kullanıcının kararıdır.


---

## 27 Aralık 2026 — Pazar 20:15 analizi: ilk yayın performansı ve yaşayan katalog

**Ölçüm anı:** 27 Aralık 20:20–20:30 TSİ. Kaynak Studio Advanced Mode (Content, Content type, Traffic source, Subscription status, New and Returning Viewers); tarih 20–26 Aralık 2026, karşılaştırma 13–19 Aralık. Studio son 7 tam raporlama gününü bu tarihlerle verdi; son tamamlanan gün sonradan revize olabilir. Bu bölüm [ilk Pazar okumasını](../analiz/2026-12-27-pazar.md) tamamlar; onun 26 Aralık arşivini silmez. İlk 48s/7g kaynağı [VIDEO_OLCUM_TAKIBI.md](VIDEO_OLCUM_TAKIBI.md), commit [51d3d43](https://github.com/bercanay7/Animasyon-kahve-/commit/51d3d4307b0a44b7c7a5b54eef07fd509ba10f6e).

**27 Aralık kullanıcı kararı:** Pazar toplu değerlendirmesi 20:15 TSİ; yalnız son videolar değil tüm yayımlanmış katalog, format, yaş, kategori, gerçek ilk 48s/7g medyanı ve ayrı olgun katalog standardı. Studio erişimi doğrulandığından kullanıcıdan ekran görüntüsü gerekmez. Önceki saat/screenshot yöntemi yerine bu güncel yöntem geçerli. Katalog yaşını 26 Aralık sonuna göre sabitledim; kamuya açık ve o tarihte yayımlanmış 27 uzun, 18 Shorts, toplam 45 video. 27 Aralık Şahmeran yeni olup henüz pencereye girmedi. Video ID'lerini Studio public yayın listesiyle eşleştirdim; özel, planlı ve kesintili public pencereler video bazında hariç. Tüm Studio kanal düzeyi toplamları ise tüm içerik toplu raporu olduğundan 45 satırın toplamından farklı olabilir. Kişisel/özel video ayrıntısı yok.

### 1. Haftalık kanal resmi (Studio ağırlıklı toplamlar)

| Format | 13–19 Aralık views / saat / gösterim / TO / AVD | 20–26 Aralık views / saat / gösterim / TO / AVD | Yorum |
|---|---|---|---|
| Uzun | 1.037 / 45,6 / 25.191 / %1,7 / 4:14 | 1.495 / 47,5 / 27.902 / %1,7 / 3:35 | Views +%44, toplam gösterim +%11, AVD −39 sn |
| Shorts | 1.802 / 6,2 / 812 / %6,2 / 0:25 | 4.023 / 12,8 / 2.890 / %4,8 / 0:24 | Feed views 3.366 (%83,7); küçük resim TO feed değil |
| Kanal genel | 2.839 / 51,8 / 26.003 / %1,8 / 2:03; +8 abone | 5.518 / 60,3 / 30.792 / %2,0 / 1:23; +15 abone | Format karışımı değişti; genel AVD uzun videoyla kıyaslanmaz |

Studio Shorts engaged 796 → 1.632; stayed %51,3 → %47,0; APV %59,0 → %70,0. Uzun APV %41,2 → %43,2. Kamuya açık 45 satırın toplamı uzun 1.494 views / 27.902 gösterim / yaklaşık 47,6 saat (önceki raporlanan satırlar 1.011 / 24.795 / 44,1), Shorts 3.780 / 2.840 / yaklaşık 11,8 saat (önce 1.802 / 812 / 6,0); watch time satırları 0,1 saat yuvarlandığından toplam biraz değişebilir. Kanal toplamını tekil video medyanı diye kullanma. Uzun videonun haftalık toplam dağıtımı artmış; **yeni filmlerin eşit yaştaki düşük gösterimi** ile aynı şey değil.

Uzun trafik (views / gösterim / TO / AVD, 13–19 → 20–26):

| Kaynak | Önceki | Bu hafta |
|---|---|---|
| Browse | 489 (%47,2) / 2.742 / %4,5 / 3:55 | 834 (%55,8) / 4.555 / %3,3 / 3:15 |
| Suggested | 280 (%27,0) / 20.563 / %1,0 / 3:46 | 268 (%17,9) / 20.531 / %0,9 / 2:35 |
| Search | 114 (%11,0) / 495 / %9,1 / 4:12 | 147 (%9,8) / 688 / %8,6 / 4:40 |

Önerilen gösterim hacmi neredeyse sabit, AVD 1:11 azalmış; Browse hacmi büyüse de TO düşmüş. Önerilenlerden geniş kitleye ulaşırken tıklama/izleme düşük; tek bir video/kategori/algoritma nedenine indirgenemez. Bu haftanın 20.531 önerilen gösteriminin 6.688'i Neron'a ait. Shorts feed gösterim sayısı Studio raporunda verilmedi; feed views 3.366 (%83,7), arama 226, browse 254. Yalnız feed izlenmesi ve stayed/engaged karşılaştırılır; klasik thumbnail TO ayrı.

### 2. Geri dönen izleyiciler (kanal düzeyi, per-video tekil tahminleri toplanmadı)

| Metrik | 13–19 Aralık | 20–26 Aralık |
|---|---:|---:|
| Tekil izleyici | 1.138 | 1.838 |
| Yeni izleyici | 1.009 | 1.570 |
| Geri dönen izleyici | 129 | 137 |
| Geri dönenlerin views / izlenme süresi / AVD | 702 / 26,8 saat / 4:01 | 1.312 / 33,4 saat / 2:54 |
| Geri dönenlerin izlenme süresi payı | %51,8 | %55,5 |

137 geri dönen kişi önceki 129'a göre +8; bunların görüntülemeleri +%87, izlenme saati +%25. Bu, sadık kitleye dair olumlu işaret, tek haftada kalıcı büyüme kanıtı değil. Yeni+returning ayrı tahminler işleme/yaklaşım nedeniyle tekil toplamla birebir toplanmayabilir. Aylık kitle ~5.000, yeni %91, ara sıra %8, regular %0 (yuvarlak). Regular, altı ayı aşan seyir alışkanlığı gerektirir; kanal henüz genç. Abone ve geri dönen aynı şey değildir. Shorts'tan uzun videoya bire bir geçişi bu rapor kanıtlamaz. Yorumlarda yeni hikâye isteğinin olması olumlu nitel sinyal.

### 3. Eşit yayın yaşı: gerçek kanal standardı

İlk günlerden sonraki yaşam döngüsünden ayrı: 19 önceki uzun videonun yaklaşık 300–301 views ilk hafta referansı (önceki rapor 251 views son beş); Neron ve Marcus eklenince **21 uzun** medyanı 278 views, 5.662 gösterim, %1,8 TO, 3:18 AVD, %38,4 APV. Son beş uygun uzun (Marcus, Neron, Epiktetos, Sokrates, Salyangoz): 175, 278, 240, 249, 301; medyan **249**. Ölçüm tarihi itibarıyla tam 7 gün dolmayan Pandora ve sonrası dahil edilmedi. İlk hafta kategorileri aşağıda; n<3 tekil betimleme, n<5 zayıf.

| İlk 7g uzun | n | Views medyanı | Gösterim medyanı | TO medyanı | AVD medyanı | APV medyanı |
|---|---:|---:|---:|---:|---:|---:|
| Tümü | 21 | 278 | 5.662 | 1,8% | 3:18 | 38,4% |
| Mitoloji/masal | 5 | 421 | 14.443 | 1,9% | 2:56 | 40,5% |
| Tarih | 4 | 262,5 | 4.500 | 2,1% | 3:44 | 34,1% |
| Film/çizgi roman | 1 | 465 | 3.928 | 2,7% | 3:03 | 37,8% |
| Edebiyat | 5 | 329 | 5.151 | 1,7% | 3:22 | 37,7% |
| Felsefe/düşünür | 5 | 249 | 5.662 | 1,8% | 3:18 | 38% |
| Psikoloji | 1 | 188 | 3.168 | 2,9% | 4:19 | 48,8% |

| İlk 7g Shorts | n | Views medyanı | Thumbnail gösterim medyanı | Thumbnail TO | AVD | APV |
|---|---:|---:|---:|---:|---:|---:|
| Tümü | 16 | 1.355,5 | 287,5 | 4,25% | 0:20 | 57% |
| Mitoloji/masal | 8 | 1.447,5 | 273 | 4% | 0:21 | 56,8% |
| Tarih | 3 | 817 | 282 | 2,4% | 0:24 | 63,1% |
| Edebiyat | 4 | 1.263 | 259 | 4,75% | 0:15 | 50,5% |
| Felsefe/düşünür | 1 | 2.277 | 1.782 | 6,7% | 0:28 | 64,6% |

Yaklaşık 48s eşit yaş (46–50 saat arşiv snapshotları, eski kaba ölçüm ve 46s + 48s karışık Narkissos kayıtları dahil olduğu için tarihsel yaklaşık; n=12). Genel views 150, gösterim 2.800, TO %1,95, AVD 2:46, APV %38,6, 0:30 mevcut kayıtlar medyanı ~%58. Mitoloji/masal n=3: 136 views / 1.800 gösterim / %3 TO / 2:44 / %37,3 / ~%58 0:30. Edebiyat n=5: 161 / 3.500 / %1,5 / 2:47 / %36 / %57. Felsefe n=2, psikoloji ve film n=1, tarih için yeterli eşit yaş yok; kural çıkarma. Daha güncel dört yaklaşık 48s: Aristo 126/~1.100/%2,2/43,1/44,4; Son Soru 85/646/%3,9/~36/72,4; Kırmızı Başlıklı Kız 136/1.098/%3,2/30,5/58; Batman 184/2.995/%2,0/~43/63,4. Gösterim medyanı ~1.099, önceki beşin ~3.500 referansının üçte biri; Batman eski düzeye yaklaşan ilk yeni örnek. Yeni Shorts iki 48s snapshot: Kırmızı Başlıklı Kız 1.647, %47,1 stayed; Medusa 1.432, %44 stayed; n=2, genelleme yok. Truva'nın ilk 24s tam raporu 88 views, 913 gösterim, %3,4 TO, 4:12/%47,4. Önceki ilk 24s 19 uzun medyanı 3.147; Truva %29'u. İçerik tutma hedefe yakın/iyi iken dağıtımı dar; 48/72s beklenmeli.

Hedefler aynen: TO %3–5, güçlü %5–7; 0:30 %65–75; 5 dk APV %45–55, 10 dk %40–50, 30 dk %25–35. Bunlar YouTube eşikleri değil; hedef ve iç kanal ölçümü ayrı. Marcus 7:55 %38 APV/TO %1,0/0:30 %55,8, yeni kitleye giriş ve paket gelişim alanı. Batman 5:09 %43 / %2 / %63,4, iki A/B kapak payı %70,9/%29,1 ancak sonuç bekleniyor. Son Soru'nun güçlü girişi (%72,4) toplam APV'ye yansımıyor; Kırmızı Başlıklı Kız'da abone dışı AVD belirgin düşük. Truva daha iyi bir erken tutma örneği; kesin neden söylemeden eşit yaş trendini izle.

### 4. Olgun katalog: her yaş grubunun son yedi gün medyanı

Yaş grubu 26 Aralık sonuna göre sabit; aktif = raporlanan views >0. Medyan video başına, parantez min–maks. Karşılaştırma yalnız iki haftada da değer görünen ve önceki hafta sonunda zaten yayımlanmış satırlar; 0 ile eksik (—) ayrı. Düşük hacimde uç TO ve APV (tekrar izleme nedeniyle >%100 mümkün). 0–7 yaş grubu kısmi yayın haftasıdır, eşit ilk 7g değildir. n<3 sayısal betimleme, n<5 zayıf.

**Uzun (n=27):**

| Yaş (gün) | Uygun / ölçülü n | Aktif | Views toplam | Gösterim toplam | Saat toplam | Views medyanı (aralık) | Gösterim medyanı | TO medyanı | AVD / APV medyanı | Engaged/stayed | Aynı satırlar önce → şimdi views (ölçülü/uygun) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 0–7 | 7 / 7 | 7/7 | 1.091 | 17.872 | 22,6 | 161 (64–238) | 1.527 | 1,9% | 2:46 / 42,8% | — | — (0/0) |
| 8–30 | 8 / 8 | 8/8 | 169 | 8.286 | 9,8 | 12,5 (4–84) | 130,5 | 1,25% | 4:33 / 51,4% | — | 821 → 169 (8/8) |
| 31–60 | 9 / 9 | 9/9 | 86 | 944 | 8,6 | 6 (1–33) | 86 | 2,8% | 5:24 / 45,3% | — | 88 → 84 (8/9) |
| 61+ | 3 / 3 | 3/3 | 148 | 800 | 6,6 | 12 (8–128) | 79 | 7,3% | 4:53 / 54,5% | — | 102 → 148 (3/3) |

**Shorts (n=18):**

| Yaş (gün) | Uygun / ölçülü n | Aktif | Views toplam | Thumbnail gösterim toplam | Saat toplam | Views medyanı (aralık) | Thumbnail gösterim medyanı | Thumbnail TO medyanı | AVD / APV medyanı | Engaged/stayed medyanı | Aynı satırlar önce → şimdi views (ölçülü/uygun) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 0–7 | 3 / 3 | 3/3 | 3.633 | 2.247 | 11,6 | 1.430 (535–1.668) | 487 | 5,6% | 0:25 / 76,3% | 574 / 47,3% | 1745 → 535 (1/1) |
| 8–30 | 5 / 5 | 5/5 | 83 | 267 | 0,2 | 18 (12–21) | 61 | 2,2% | 0:26 / 81,3% | 6 / 62,5% | 36 → 83 (5/5) |
| 31–60 | 8 / 8 | 8/8 | 55 | 291 | 0 | 6,5 (4–10) | 31 | 3,5% | 0:19 / 76% | 4,5 / 69,1% | 21 → 55 (8/8) |
| 61+ | 2 / 2 | 2/2 | 9 | 35 | 0 | 4,5 (3–6) | 17,5 | 2,65% | 0:26 / 60,4% | 2 / 50% | — (0/2) |

**Yeni iç standart:** 8+ gün olmuş uzunların haftalık medyanı 10 views (n=20; aralık 1–128), Shorts 8 views (n=15; 3–21). 30 günden eski uzunlar 234 views (%15,7), 1.744 gösterim (%6,3), yaklaşık 15,2 saat (%31,9), +4 abone (public video satırlarının +6'sı içinde) getirdi. 61+ yaşta 148 views, 800 gösterim, 6,6 saat. 30+ yaşta Shorts 64 views (%1,7), 326 thumbnail gösterim (%11,5), düşük saat. Eski 12 uzun ve 10 Short'un her birinde en az bir görüntüleme kaydı var; ölçülü olunan katalog aktif, ancak çok düşük hacim. Sisifos'u çıkarınca 30+ uzunlar hâlâ 106 views ve ~10 saat; dolayısıyla tüm katalog katkısı tek videodan ibaret değil, fakat sıçramayı o taşıyor.

**Kalıcı örnekler** (aynı takvim penceresi): Sisifos (63 gün) 95 → 128 views; 656 gösterim, %7,3 TO, 3:51/%54,5, 5,2 saat, +1 abone. Aramada 71 views (%55,5), 264 gösterim, %13,6 TO, 3:56; Browse 19 / 51 / %3,9 / 4:14; Suggested 7 /117/%4,3/1:20. Lifetime Browse ağırlıklı ama bu hafta Search ağırlıklı (organik raf ömrü). Milton (44 gün): 19 → 33 views, 163 gösterim, %7,4, 11:13/%43,6, 4,4 saat, +2 abone. Search 16 views / 48 gösterim / %12,5 / 14:18, Suggested 7 /24/%8,3/9:25, Browse 2/23/%0/0:02. Arama az ama uzun iyi izlenme getiriyor. Prometheus (56 gün) 10 views, 143 gösterim, 12:52 AVD, 1,7 saat. Dönemler ve örneklem küçük, paket değişikliği gerektirmez.

Olgun katalog kategori bağlamı (yaş >7, farklı yaş karışımı; her kategori ayrı; n<3 medyan yok):

| Format / ana kategori | n | Views toplam | Views medyanı | Gösterim medyanı | TO medyanı | APV medyanı |
|---|---:|---:|---:|---:|---:|---:|
| Uzun / Felsefe/düşünür | 4 | 137 | 21,5 | 435,5 | 2,2% | 51,4% |
| Uzun / Edebiyat | 5 | 54 | 5 | 105 | 1,1% | 43,6% |
| Uzun / Mitoloji/masal | 5 | 164 | 10 | 94 | 3,8% | 54,5% |
| Uzun / Psikoloji | 1 | 17 | — | — | — | — |
| Uzun / Tarih | 4 | 21 | 4 | 63,5 | 4,25% | 32,8% |
| Uzun / Film/çizgi roman | 1 | 10 | — | — | — | — |
| Shorts / Edebiyat | 4 | 39 | 8,5 | 47 | 3,8% | 77,2% |
| Shorts / Mitoloji/masal | 8 | 88 | 9 | 36 | 2,35% | 79% |
| Shorts / Tarih | 3 | 20 | 7 | 18 | 4% | 80,1% |

Olgun uzunların benzer süre grupları: 6–12 dk n=13, views medyan 10, TO %1,4, AVD 4:20/APV %54,5; 12+ dk n=5, views 12, TO %4,7, AVD 7:30/APV %43,6. <6 dk n=2, yalnız iki örnek. Kategori/süre/yaş yüzeylerinin kesişiminde örnekler küçük, 1–3 views çok oynak, bu medyanları hedefe çevirmiyoruz.

### 5. Deney ve bir sonraki karar

Takvim değiştirilmedi. [PZ1](../analiz/tahminler.md) ≥72 saat arayla çıkan ilk uzun videonun 48s gösterimi ≥2.000 tahminini kayda almış. 1 Ocak Filozoflar ve 4 Ocak Thor arasında 2 Ocak Stanford da planlı olduğundan **Thor şu an 72s koşulunu sağlamaz**. Gerçek yayın takviminde araya başka uzun girmeyen ilk ≥72s aralığı oluşursa bu tek gözlemi değerlendir; bir videodan yayın sıklığı nedenselliği çıkarma. Şimdilik öncelikli deney: **mevcut A/B testlerine dokunmadan yeni filmlerin Browse ve Suggested gösterim/TO/AVD değişimini eşit ilk 48s/7g'de ölçmek**; Truva 24/48/72 özel ölçümü ve sonraki filmler bu hipotezin veri noktaları. Katalogda Search raf ömrünün işaretini takip et; bugünkü veriden paket/kurgu için otomatik değişiklik yok. İlk okumada değerlendirilen SE1, SE4, KB4 sonuçları korunuyor; yeni tamamlanmamış tahminler erken değil. Görünür ceza kanıtı yok; dağıtım sorununu ve izleyici yanıtını ayırmak gerekiyor.

### 6. Kaynak tablo — tüm uygun public videolar (yayın tarihi son 26 Aralık itibarıyla yaş; aynı pencere)

Views ve gösterim önceki 13–19 Aralık → bu 20–26 Aralık. TO, AVD/APV, saat, trafik ve abone dışı **bu hafta**. Trafik kaynakları ayrı Studio Content filtresinden view sayıları, — = satır/veri yok; 0 yalnız Studio'nun verdiği sıfır. Trafik toplamları ve abone dışı oranlarında gizlilik/işleme farkı olabilir. Abone dışı pay = Not subscribed views / ilgili video views; izlenme süresi payı değil. Shorts thumbnail TO feed değil. Saat 0,0 küçük yuvarlanmış bir sayı olabilir.

**Uzun videolar:**

| Video (ID) | Yaş | Süre | Kategori | Views önce→şimdi | Gösterim önce→şimdi | TO | AVD / APV | Saat | Browse / Suggested / Search views | Abone dışı views % |
|---|---:|---|---|---|---|---:|---|---:|---|---:|
| Truva Atı'ndan Ses Geldi. Neden Durmadılar? (KwAOw0PTw_U) | 0 | 8:53 | Mitoloji/masal | — → 64 | — → 815 | 2,8% | 3:51 / 43,3% | 2,3 | 48 / 7 / — | 18,8% |
| Bruce Wayne Parasız Olsaydı Batman Olabilir miydi? \| Öldüren Şaka (HKgeP59pkqs) | 1 | 5:09 | Film/çizgi roman | — → 161 | — → 2.632 | 1,9% | 2:18 / 44,8% | 3,2 | 111 / 34 / 1 | 47,8% |
| Kırmızı Başlıklı Kız'ı Kim Kurtardı ? (oNeF0O9N_WU) | 2 | 9:01 | Mitoloji/masal | — → 147 | — → 1.261 | 2,9% | 2:46 / 30,7% | 2,3 | 119 / 11 / 2 | 49,7% |
| Evrenin Sonu Geri Alınabilir mi? \| Asimov’un Son Sorusu (pdyt33T20RE) | 3 | 3:47 | Edebiyat | — → 127 | — → 844 | 3,6% | 1:22 / 36,5% | 0,9 | 103 / 4 / 7 | 61,4% |
| Aristoteles Neden Atina’dan Kaçtı? (MDPoQ9vSx6o) | 4 | 6:15 | Felsefe/düşünür | — → 179 | — → 1.527 | 1,9% | 2:40 / 42,8% | 1,9 | 160 / 8 / 1 | 63,7% |
| Pandora’nın Küpünden Umut Neden Çıkmadı? (cmn04xaM6vg) | 5 | 6:54 | Mitoloji/masal | — → 238 | — → 5.125 | 1,6% | 3:04 / 44,6% | 7,1 | 156 / 51 / 2 | 39,1% |
| Marcus Aurelius Kendini Nasıl Yönetiyordu? (l-1NDxz63FY) | 6 | 7:55 | Felsefe/düşünür | — → 175 | — → 5.668 | 1% | 3:00 / 38% | 4,9 | 98 / 53 / 2 | 56,6% |
| Neron Hocasına Ölmesini Emretti (IM4C8B4YPgk) | 8 | 8:41 | Felsefe/düşünür | 192 → 84 | 10.157 → 6.866 | 0,8% | 2:36 / 30% | 3,5 | 5 / 69 / 2 | 85,7% |
| Epiktetos'un Bacağını Efendisi mi Kırdı? (wHVDIMJp0E8) | 10 | 9:07 | Felsefe/düşünür | 218 → 28 | 5.681 → 706 | 1,4% | 4:20 / 47,6% | 1,5 | 5 / 6 / 5 | 32,1% |
| Sokrates Hiç Kitap Yazmadı. Geriye Ne Kaldı? (3o1-dsJdIwo) | 13 | 12:28 | Felsefe/düşünür | 249 → 15 | 4.605 → 165 | 3,6% | 7:07 / 57,1% | 1,8 | 2 / 2 / — | 13,3% |
| Ölümsüz Salyangoz: Sonsuza Dek Kim Olurdun? (pChDizTz4KY) | 15 | 8:35 | Felsefe/düşünür | 80 → 10 | 991 → 133 | 3% | 4:43 / 55,1% | 0,6 | 2 / 1 / 1 | — |
| Dune 3'ten Önce: Paul'ün Göremediği Tek Şey (HcBzXLBzaZo) | 17 | 6:28 | Edebiyat | 45 → 8 | 1.189 → 128 | 0% | 2:48 / 43,4% | 0,2 | 1 / 2 / 3 | 50% |
| Frankenstein: Canavarın Adı Neden Yok? (MTW7Mm6adZI) | 20 | 11:05 | Edebiyat | 19 → 5 | 275 → 105 | 1% | 4:22 / 39,5% | 0,3 | — / 1 / 1 | 20% |
| Gılgamış: Öleceğini Bile Bile Nasıl Yaşanır? (Jr8RpowN3y8) | 24 | 11:18 | Mitoloji/masal | 10 → 15 | 96 → 94 | 6,4% | 7:03 / 62,4% | 1,6 | — / 2 / 1 | 20% |
| Dorian Gray: Kimse Görmeseydi Ne Yapardın? (6K6-vHut4wg) | 28 | 8:17 | Edebiyat | 8 → 4 | 164 → 89 | 1,1% | 5:39 / 68,2% | 0,3 | 1 / 1 / — | 25% |
| Kendini Sevmek Ne Zaman Narsisizme Döner? \| Narkissos'un Hikâyesi (wqEdeNseLYo) | 32 | 8:52 | Psikoloji | 13 → 17 | 154 → 197 | 3,1% | 5:24 / 61,1% | 1,1 | 1 / — / 13 | 94,1% |
| Kalbinle mi Yaşarsın, Aklınla mı? \| I. Elizabeth ve Mary Stuart (ZWeXDUhtUMk) | 36 | 20:50 | Tarih | 21 → 6 | 189 → 86 | 4,7% | 6:20 / 30,5% | 0,6 | — / — / — | 16,7% |
| Yaptıkların Sana Döner mi? / Kurosawa'nın Kral Lear'ı (MLRvu-2hpho) | 39 | 8:04 | Film/çizgi roman | 10 → 10 | 86 → 77 | 2,6% | 3:39 / 45,3% | 0,2 | — / 1 / 7 | 70% |
| Kafka'nın Dönüşüm'ü: İşe Yaramasan da Seni Severler miydi? (SQ1rJU6jnhQ) | 40 | 6:39 | Edebiyat | 3 → 4 | 85 → 77 | 1,3% | 3:52 / 58,4% | 0,3 | — / — / — | 50% |
| İkaros: “Güneşe Yaklaşma”. Peki Öteki Uyarı Neydi? (L3ZG62RUzuY) | 42 | 5:55 | Mitoloji/masal | 5 → 3 | 71 → 86 | 1,2% | 2:03 / 34,8% | 0,1 | — / — / — | 33,3% |
| Milton'ın Şeytanı: "Ben Cehennemim" \| Kayıp Cennet (nTHWvpV4Pe4) | 44 | 25:46 | Edebiyat | 19 → 33 | 203 → 163 | 7,4% | 11:13 / 43,6% | 4,4 | 2 / 7 / 16 | 72,7% |
| Medici Ailesi (1/7): Faiz Yasakken Nasıl Zengin Oldular? (8ypi9eVU9qs) | 51 | 10:02 | Tarih | 5 → 1 | 48 → 62 | 0% | 2:02 / 20,3% | 0 | — / — / — | 100% |
| Prometheus: Asıl Tutsak Kimdi? \| Aiskhylos ve Azra Erhat (oJM5Dqe9Ylo) | 56 | 23:56 | Mitoloji/masal | 12 → 10 | 122 → 143 | 2,8% | 12:52 / 53,8% | 1,7 | 1 / — / 2 | 50% |
| Abdülhamid, Kendi Sonunu Getiren Kuşağı Nasıl Yetiştirdi? (VX0T2Ho7Ou0) | 58 | 6:20 | Tarih | — → 2 | 48 → 53 | 3,8% | 6:00 / 94,9% | 0,2 | — / — / — | 0% |
| Sisifos'u Neden Mutlu Hayal Etmeliyiz? \| Camus ve Absürt (JLIYCsqOiQ4) | 63 | 7:05 | Mitoloji/masal | 95 → 128 | 531 → 656 | 7,3% | 3:51 / 54,5% | 5,2 | 19 / 7 / 71 | 84,4% |
| Orfeus ve Evridiki: Ölüleri İkna Etti, Kendini Edemedi \| Mitoloji Kısa Film (gHTSj3wUFKc) | 65 | 4:48 | Mitoloji/masal | 2 → 8 | 62 → 79 | 3,8% | 4:53 / 101,9% | 0,5 | — / 1 / 4 | 62,5% |
| Şarlken: Kanuni'nin Rakibi Tahtı Neden Bıraktı? \| V. Karl (0RaTM5wnXfw) | 69 | 21:27 | Tarih | 5 → 12 | 38 → 65 | 9,2% | 7:30 / 35% | 0,9 | — / — / 6 | 58,3% |

**Shorts:**

| Short (ID) | Yaş | Süre | Kategori | Views önce→şimdi | Engaged / stayed | AVD / APV | Thumbnail gösterim / TO | Saat | Feed / Search views | Abone dışı views % |
|---|---:|---|---|---|---|---|---|---:|---|---:|
| Medusa'nın Saçı Neden Yılan? (IgiKvsXKZL8) | 1 | 0:34 | Mitoloji/masal | — → 1.430 | 574 / 44,1% | 0:25 / 76,3% | 487 / 3,7% | 4,6 | 1.332 / 72 | 97,3% |
| Kırmızı Başlıklı Kız Kurttan Nasıl Kaçtı? (QI0cUKYcBrY) | 2 | 0:33 | Mitoloji/masal | — → 1.668 | 697 / 47,3% | 0:20 / 60,7% | 448 / 5,6% | 4,7 | 1.541 / 86 | 96,9% |
| Marcus Aurelius Bunu Hiç Söylemedi (vGinWqd5TEs) | 7 | 0:44 | Felsefe/düşünür | 1.745 → 535 | 211 / 63% | 0:37 / 86% | 1.312 / 5,7% | 2,3 | 247 / 46 | 87,5% |
| Frankenstein: Yaratık Neden Canavar Oldu? #zamankuryesi (o_HxneNq3sA) | 17 | 0:35 | Edebiyat | 12 → 18 | 6 / 46,2% | 0:28 / 81,3% | 66 / 4,6% | 0,1 | 2 / 1 | 66,7% |
| Gılgamış'ın Başucundaki Yedi Ekmek #zamankuryesi (KT0y24rXB08) | 24 | 0:29 | Mitoloji/masal | 9 → 21 | 7 / 70% | 0:39 / 134,8% | 32 / 0% | 0,1 | 1 / 1 | 66,7% |
| İkaros'a Babasının Söylediği Tek Cümle #zamankuryesi (5_froTVuSh0) | 28 | 0:29 | Mitoloji/masal | 6 → 13 | 5 / 62,5% | 0:25 / 86,9% | 63 / 0% | 0 | 1 / — | 38,5% |
| Pandora Gelmeden Önce Tek Bir Uyarı #zamankuryesi (bOGGmvjy8No) | 29 | 0:26 | Mitoloji/masal | 6 → 19 | 8 / 61,5% | 0:20 / 79% | 61 / 3,3% | 0 | 3 / 2 | 36,8% |
| Sisifos'a Ölümden Dönüş İçin Tek Şart #zamankuryesi (ODh3nzyFl8g) | 30 | 0:34 | Mitoloji/masal | 3 → 12 | 5 / 62,5% | 0:26 / 77,3% | 45 / 2,2% | 0 | 3 / — | 41,7% |
| Narkissos Bunu Anladı, Yine de Gidemedi #zamankuryesi (VwJjK0neLsc) | 32 | 0:25 | Mitoloji/masal | 2 → 6 | 5 / 83,3% | 0:19 / 78,9% | 40 / 2,5% | 0 | 2 / — | 33,3% |
| Elizabeth Onu İdam Ettirdi. Taht Kime Kaldı? #MaryStuart #tarih (VnqyPPXydmw) | 34 | 0:28 | Tarih | 5 → 10 | 5 / 83,3% | 0:32 / 114,5% | 50 / 4% | 0 | 1 / 2 | 70% |
| Kafka'nın Dönüşüm'ü: İşe Yaramasan da Seni Severler miydi? #shorts (L__1HcosVV8) | 40 | 0:33 | Edebiyat | 3 → 9 | 5 / 83,3% | 0:35 / 107,7% | 67 / 3% | 0 | — / 5 | 55,6% |
| İkaros'un Unuttuğu İkinci Uyarı: "İkisinin Arasından Uç" #zamankuryesi (nD6GBuRPbq4) | 42 | 0:38 | Mitoloji/masal | 3 → 6 | 4 / 66,7% | 0:15 / 41,8% | 31 / 6,5% | 0 | — / 1 | 33,3% |
| Cehennemden Kaçılır mı? #shorts (H3q2oNXY0v0) | 42 | 0:25 | Edebiyat | 2 → 8 | 5 / 71,4% | 0:18 / 73% | 26 / 7,7% | 0 | — / 1 | 62,5% |
| "Ben Cehennemim": Milton'ın Şeytanı Pişman mıydı? #shorts (alcjiYsyDHk) | 43 | 0:38 | Edebiyat | 1 → 4 | 2 / 40% | 0:08 / 22% | 28 / 0% | 0 | — / 1 | 75% |
| Asıl Tutsak Zeus muydu? Prometheus #shorts (dQLNCCZhorw) | 55 | 0:53 | Mitoloji/masal | 3 → 5 | 1 / 25% | 0:11 / 20,8% | 31 / 0% | 0 | — / 1 | 60% |
| “Yarın Cumhuriyet ilan edeceğiz!” O sofradakiler nerede yetişti? #shorts (WsYW-irLDrE) | 58 | 0:46 | Tarih | 2 → 7 | 3 / 60% | 0:36 / 80,1% | 18 / 11,1% | 0 | — / 1 | 85,7% |
| Ölümü zincire vuran adam: Sisifos #shorts (GDA_X3E8GuY) | 62 | 0:43 | Mitoloji/masal | — → 6 | 2 / 33,3% | 0:41 / 96,4% | 19 / 5,3% | 0 | — / — | 66,7% |
| Şarlken Tahtı Neden Bıraktı? Kanuni'nin Rakibi #zamankuryesi (JkP7wnx_8yI) | 68 | 0:47 | Tarih | — → 3 | 2 / 66,7% | 0:11 / 24,4% | 16 / 0% | 0 | — / — | 66,7% |

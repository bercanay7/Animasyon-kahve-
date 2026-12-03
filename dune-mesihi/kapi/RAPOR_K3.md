# K3 üslup kapısı: Dune Mesihi (mürekkep + tek mavi)

Set sahibi raporu, 3 Aralık. Kapı kararı: 6 Aralık akşamı (başkan). Bu bir kapı seti; film motoru değil. Amaç üslubun okunup okunmadığını ve hassasiyet açısından temiz olup olmadığını görmek.

## Ne kopyalandı (ran/ → dune-mesihi/kapi/; ran/ değişmedi)
| Dosya | Kaynak | Değişiklik |
|---|---|---|
| `lib/ink.bundle.js` | `ran/lib/ink.bundle.js` (LemoLab ink-wash, MIT; hızlı birleştirici `comp_hizli.js` zaten içinde) | yok |
| `lib/film.js` | `ran/lib/film.js` | yok (kapıda yalnız `cam` kullanılıyor; film aşamasında çekim sistemi hazır) |
| `fonts/` + `fonts.css` | `ran/fonts/` | yalnız Bebas Neue ve iki Cormorant kesimi |
| `lib/main.js` | `ran/lib/main.js` | `?v=G|O|Y|K|klip`; kare başı ölçüm (`window.OLC`: çizim / birleştirme ms); kapak yazısı WebGL'e girmeden üstteki 2D tuvale (`#ust`) keskin çizilir (birleştiricideki kâğıt lifi Bebas'ı benekliyordu) |
| `tools/kare_cek.js`, `tools/klip_cek.js` | `ran/tools/` | sunucu kökü depo kökü (`araclar/hareket/hareket.js` kopyalanmadan yüklensin); `--olc N` ölçüm; klip 960×540 ve her n. kare PNG |

Yeni yazılanlar:
- `lib/dune_cizim.js` (`ran_cizim.js`'in yerine): testere dişi kumul sırtı (uzun rüzgâr yüzü, kısa dik rüzgâraltı yüzü, katmanlar birbirini `destination-out` ile örter), düz dikdörtgen taş saray (kubbe, minare, kemer yok; en yüksek blok eninden alçak), ayak izi (mürekkep / mavi), yürüyen Paul (`araclar/hareket` yürüyüş çözücüsü; ayak kaymaz), duran Paul, oturan Stilgar, ¾ baş-omuz silueti, "dar koridor" (ekran uzayında iki yandan kapanan ıslak mürekkep; altında kalan maviyi de siler), rüzgârla sürüklenen kum.
- `lib/kapi_sahneler.js`: beş görünüm.
- `kapi.html`.

Mavi: `DC.BLUE = #2E6FB0`, hem görüntüde hem kapak yazısında aynı. Başka renk yok (kâğıt ve sumi tonları dışında).

## Kareler
| Kare | Yol | Ne |
|---|---|---|
| G geniş | `kapi/kareler/G.png` (1920×1080) | gece çölü, üç kumul katmanı (parallaks), uzak sırtta düz taş saray; sarayın sağında ufukta ince mavi ışık çizgisi |
| O orta | `kapi/kareler/O.png` | sarayın içi: Paul ayakta (¾, sola), kolu bel hizasında öne (sayıyor), Stilgar taş sekide oturmuş başını ona kaldırmış dinliyor, kucağında yatay tomar; geniş yatay pencerede uzak kumul ve mavi ufuk çizgisi (C02–C06) |
| Y yakın | `kapi/kareler/Y.png` | Paul'ün başı ve omzu ¾ koyu siluet, yüz çizgisi yok (gözler siluetin gölgesinde); arkada omuz hizasının altından ufka inen ince mavi yol |
| K kapak A | `kapi/kareler/K_kapakA_1280.png` (+ `.jpg`, 1280×720) | sol üstte Bebas fildişi "HER ŞEYİ / GÖRDÜ. / KAÇAMADI." (KAÇAMADI mavi); sağda baş silueti, içinde gece çölü: ufuktan gelen soluk izler tek dar geçitte birleşir, geçitten sonraki tek yol mavi |
| klip | mp4: `/tmp/claude-0/-home-user-Animasyon-kahve-/c5e72785-e552-5172-bd1b-c2043a49716d/scratchpad/dune_k3_klip.mp4` (960×540, 15 sn, 30 fps; depoya girmez) · kare şeridi: `kapi/klip/serit.png` | aşağıda |

Komutlar (depo kökünden): `node dune-mesihi/kapi/tools/kare_cek.js çıktı.png "v=G&t=2" --olc 3` · `node dune-mesihi/kapi/tools/klip_cek.js çıktı.mp4 "v=klip" 15 30 [kare_dizini] [her_n]`.

### Klip (15 sn)
- 0–3,5 sn: açık kadraj, figür sağa yürür; arkasında mürekkep izleri birikir; 1–3 sn arası önünde soluk mavi izler belirir (görülen yol, uzaklaştıkça söner).
- 3,5–6,5 sn: mürekkep iki yandan kapanır (dar koridor, kehanet), kamera hafif yaklaşır; 6,5–9,5 dar kalır, kenarlar kaynar.
- 9,5–12 sn: koridor açılır; 10,2–12,6 arasında mavi izler söner (görü biter). 12–15 sn: açık kadraj, önünde mavi yok, yalnız arkasında izler: "kör yürüyüş" okuması.
- Donuk an yok: yürüyüş, kamera takibi, parallaks, sürüklenen kum, koridor kenarının kaynaması.
- Yürüyüş `HAREKET.yuruyusYolu` ile (faz ve x aynı integralden); izler gerçek basış anlarındaki bilek konumundan hesaplandı, ayak izinin üstünde basıyor.

## Ölçümler
Yazılımsal WebGL (SwiftShader), 4 çekirdek; ölçümler başka bir render ile aynı anda alındı, tek başına biraz daha kısa olur.
| Görünüm | Çizim (2D, ms) | Birleştirme (WebGL, ms) |
|---|---|---|
| G | 24 | 558 |
| O | 31 | 586 |
| Y | 15 | 543 |
| K | 8 | 535 |
| klip | 30 | 597 |
| klip, 450 kare ortalaması (tek işçi, tam koşu) | 24,7 | 554,5 (toplam kare başı 779 ms, PNG kodlama dahil; 450 kare ≈ 6 dk) |

Darboğaz Ran'daki gibi birleştirici (tam kare bleed örneklemesi). 8 dk'lık film için tahmin: ~14.400 kare × ~0,6–1 sn ≈ 2,5–4 sa tek işçi; 4 işçiyle ~1 sa (Ran: 96 dk).

## Kendi hassasiyet taramam (tam boy ve 168×94)
`kanal/HASSASIYET.md` listesi + görevdeki özel liste. Her kare tam boyda ve 168×94 küçültmede bakıldı (kontak: scratchpad `k168x3.png`, `K168.png`).

Yakalanıp düzeltilenler:
1. **Hale / diken tacı (Y, ilk sürüm):** kısa saç başın dışına ışınsal kuru darbelerle çizilmişti; başın çevresinde ışın halkası okunuyordu. Darbeler kaldırıldı; saç yalnız kontur içinde, konturla teğet.
2. **Göz bağı (Y ilk sürüm ve K):** Y'de yüz düzlemi + göz bandı "maske / göz bağı" okunuyordu, kaldırıldı; baş düz koyu siluet. K'de başın içindeki ufuk bandı göz hizasındaydı (açık şerit = göz bağı); iç sahne 110 px aşağı alındı, ufuk ağız/çene hizasında.
3. **Ağız / çene açıklığı (O, Paul'ün başı):** ayrı çene lekesiyle baş arasında boşluk "açık, çıkık ağız" okunuyordu; baş tek yumuşatılmış kütle oldu.
4. **Selam (O):** Paul'ün sayan kolu ilk sürümde omuz hizasında öne uzanıyordu (Roma selamı listesi); kol bel hizasına indi.
5. **Solucan ağzı (klip):** dar koridorun ilk kenarı sivri dişliydi; iki yandan kapanan dişler kum solucanının ağzı gibi okunuyordu (solucan hiç görünmeyecekti). Kenar düşük frekanslı, yuvarlak dalgaya çevrildi; damlalar kenara yapışık.
6. **Haç (O):** dikey yarık pencere + yatay mavi ufuk çizgisi haç oluşturacaktı; pencere geniş yatay dikdörtgen yapıldı, kayıt derzleri kaydırılmış (T, artı değil).
7. **Anahtar deliği (K):** geçidin iki yanı bakışımsız (sol yüksek ve geniş, sağ alçak), yolun üstünde yuvarlak açıklık yok, yol dolgu kama değil S kıvrımlı çizgi.

Temiz bulunanlar: hilal ve ay yok (gökte hiç cisim yok); yıldız yok; sancak, minare, kubbe, kemer yok; secde/namaz safı yok (iki figür, farklı duruş, aralarında boşluk; figürler birbirine değmiyor); darağacı yok; karikatür birleşimi yok (beyaz göz yok, kıvırcık top saç yok); masa + karşılıklı iki figür + tepeden ışık konisi (sorgu odası) yok; kapüşon, damıtıcı giysi, ornitopter, solucan, film paleti yok; gerçekçi yüz yok. "Nur yolu": klipte mavi yol sürekli parlayan şerit değil, sönükleşen tek tek ayak izleri; dik figürün önünde yerde, ışın değil.

## Açık kalan riskler ve zayıflıklar (başkanın kararına)
1. **G'deki saray küçük boyda gemi gibi okunabilir** (dalgaya benzeyen kumul çizgisi üstünde kademeli koyu kütle). Kumullar testere dişine çevrildikten sonra azaldı, gitmedi. Öneri: sarayı kumulun arkasından yarı görünür koymak, yanına ikinci daha alçak kütle; ya da sırtı daha yakın planda kullanmak.
2. **K'de mavi yol boyunda dikey iniyor:** küçük boyda "damar", "yara izi" ya da "gözyaşı izi" okunabilir (kırmızı olmadığı için kan okunmuyor). Kapak A'nın çölü siluet içinde küçük boyda zayıf okunuyor; asıl taşıyıcı yazı. Huni K4'te sınanmalı.
3. **Kapak yazısı 3 satır** (kapak sistemi en çok 2 satır der). "HER ŞEYİ GÖRDÜ." 290 px Bebas'ta 1549 px geniş; iki satıra sığmıyor. 290 px kuralı için 3 satır seçildi (genişlikler 797 / 653 / 990 px, 1080 ölçeğinde). Alternatif: 2 satır, ~210 px (büyük harf yüksekliği %18'in altına iner). `uretim_plani.md`'ye bir satır sapma notu gerekir.
4. **Süre rozeti bölgesi:** baş siluetinin omuz içi orada; düz koyu-gri doku (1280 ölçeğinde bölgenin medyan parlaklığı 63/255, en çok 127), önemli öğe yok.
5. **Figürler kaba:** Paul'ün yakın olmayan planlardaki başı ¾'ten çok profile yakın; Stilgar'ın başı küçük boyda belirsiz. Yürüyen figürün kolları bir ton açık ve kenar kılları seçilebiliyor. Kapı için okunur, film için ince ayar ister.
6. **İç mekânın penceresi** küçük boyda tablo ya da ekran gibi okunabiliyor.
7. **Gece tonu:** mürekkep birleştiricisinde yoğunluk ~0,85'in altında kalan alanlar açık gri çıkıyor; gece hissi tamamen koyu değil, "ay ışığı" gibi. Kapakta başın içi bilerek açık (silueti okutmak için).
8. Klip kısa sürümdür (ses yok); hareket şeridi (`araclar/hareket/serit.js`) çalıştırılmadı, ayak kayması gözle ve izlerin basış noktasıyla denetlendi.

## Tur 2 (başkanın tam boy bakışı; 3 Aralık)
Değişen kareler aynı yollarda: `kareler/G.png`, `O.png`, `Y.png` (yalnız doku), `K_kapakA_1280.png` + `.jpg`, `klip/serit.png`, klip mp4 aynı scratchpad yolunda (yeniden üretildi).

1. **K (engelleyici) yeniden kuruldu.** Sahne yalnız kafatasının içinde, yumuşak kenarlı bir ovalde; ufuk kafatasının ortasında. Alnın altı, yüz, boyun ve omuz düz koyu siluet. Siluetin okunması için zemin bir ton açık, yıkama dokulu. Ovalde gece çölü var: soldan önden gelen beş ayrık ayak izi dizisi, iki köşesiz kumulun arasındaki dar geçitte birleşiyor. Yalnız geçitten sonraki tek yol mavi; sağa ve yukarı çapraz akıp ufka varıyor. Aşağı akan ya da dikey mavi yok. Baş ¾'te kaldı (burun ve çene çıkıntısı hafif). Yazı 3 satır.
   - Ara denemede iki yeni okuma yakalandı ve atıldı. İki yuvarlak kumul tepesi göğüs gibi okunuyordu; iki sivri üçgen çadır ya da piramit gibi okunuyordu. Kumullar yassı ve köşesiz, biri uzun yamaçlı biri dik düşüşlü oldu.
   - Pencerenin düz yatay alt kenarı da "açılmış kafatası" okunuyordu; oval ve yumuşak kenarlı oldu.
2. **O:** penceredeki mavi ufuk çizgisi kaldırıldı; pencerede yalnız mürekkep tonlu, yumuşak tek kumul var. Stilgar'ın başı temiz bir yuvarlak kütle oldu, altında kısa sakal kütlesi.
3. **G:** saray artık kayalık bir sırtın üstünde. Sırtın tabanı kumulun altına gömülü; sarayla sırt arasında şevli taş temel var. Dikey kütleler yükseldi: en yüksek blok 270 birim boyunda, 120 birim eninde. Ufuktaki mavi çizgi kaldı. Yeni risk: dört düz damlı yüksek blok küçük boyda modern bir şehir ya da gökdelen silueti gibi okunabilir. Gerekirse kütlelere kademeli teras eklenir.
4. **Klip:** koridor duvarı artık düz perde değil.
   - Dıştan içe yoğunlaşan yedi yıkama katmanı var; ayrı katmanlar kâğıt üstünde kademeli gradyan gibi görünüyor.
   - Kenar boyunca tam boy, üç ince kuru fırça çizgisi var.
   - Kenardaki kaya topakları kalktı.
   - Ara denemedeki leke biçimli dikey darbeler "asılı figür, hayalet, yosun" okunduğu için atıldı.
   - İki yan ekran ortasından eşit uzaklıkta başlıyor ve eşit hızla kapanıyor.
5. **Doku:** gök ve kumullarda büyük, düşük yoğunluklu ıslak lekeler (`DC.yikama`) ve yamaçlarda seyrek kuru fırça süpürmesi (`DC.supur`) eklendi. Birleştiricide kenar koyulaşması güçlendirildi (`rim` 0,8 → 1,15, `bleed` 7 → 8). Yıkama kenarları artık kâğıtta seçiliyor. Süpürme darbeleri ilk denemede hız çizgisi gibi okunduğu için seyreltildi ve açıldı.

**Ölçüm (tur 2):** kare başı çizim 9–39 ms, birleştirme 570–660 ms. Klip 450 karede ortalama çizim 38,6 ms, birleştirme 596 ms, toplam 867 ms/kare.

**168×94'te yeniden bakış (dört kare ve kapak):**
- Hale, haç, hilal, minare, kubbe, sancak, darağacı, saf ve karikatür birleşimi yok.
- Kapakta göz bağı ya da kesik boğaz okunmuyor; mavi yalnız çapraz yol.
- Rozet bölgesi düz koyu: 1280 ölçeğinde medyan parlaklık 15/255, en çok 31.

**Tur 2'de açık kalanlar:**
- K'de kafatasındaki açık oval küçük boyda "beyin içi / düşünce" olarak okunuyor; bu amaçlanan okuma. Yine de "kafa feneri" ya da "açık kafatası" okuması tamamen sıfır değil.
- K'de mavi yol küçük boyda kısa kalıyor; vurguyu esas yazı taşıyor.
- Y'de ufka doğru gök açılıyor; bu açıklık başın değil boynun çevresinde, hale okunmuyor.
- G'de gökdelen okuması (madde 3).

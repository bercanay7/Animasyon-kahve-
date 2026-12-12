# Tur 3: zaman sıçraması geçişi v2 ve 6. yüzyıl Konstantinopolis sınaması (12 Aralık)

## Ne denendi
### 3a: dönem sınaması (Theodora serisi: 532)
- **Ses:** `ran` A01–A02 (hazır kayıt, kredisiz; `tools/ses_kes.py --proje=ran`, zaman çizelgesi depodakiyle aynı çıktı): "Bir kale yanıyor. İçinden yaşlı bir adam çıkıyor: kılıcı yok, adamları yok, yanında kimse yok. Bir ömür boyunca kurduğu her şeyi, birkaç gün önce kendi eliyle oğullarına vermişti." Anlatım Ran'ın; yalnız dönem dili, ilk 30 sn kuralları ve **mor vurgu** sınandı (Theodora ve Jüstinyen'in mozaikteki imparatorluk moru).
- **Set:** `lib/setler.js` `BIZ` (6. yy Konstantinopolis). **Doğru bilgi:** 532'de bugünkü kubbeli Ayasofya yok (537'de tamamlandı; eskisi ahşap çatılı bazilikaydı ve Nika isyanında yandı); siluette büyük kubbe çizilmedi. Hipodrom (kemerli duvar), Theodosius dikilitaşı (390), bazilika çatıları, heykelli sütun. Binalarda haç yok.
- **Plan:** R1 geniş (gece, yanan şehir; ilk kare ilk cümlenin nesnesi; `kale`de damga "KONSTANTİNOPOLİS · 532", `yanıyor`da alevler büyür) · R2 orta (yaşlı imparator, 532 kostümü, mor pelerin gövdenin arkasında; `çıkıyor` yürür, `kılıcı` boş eli bel hizasında açılır, `adamları` muhafızlar kadrajdan çıkar, `kimse` kamera geri çekilir) · R3 ayrıntı (mor yastıkta taç; `eliyle` kalkar, `oğullarına` sağdan giren ellere geçer).

### 3b: zaman sıçraması v2
- **Ses:** `olumsuzluk` C01–C04 (30,7 sn): "hep başka bir adla" → üç ad → "Sen kaçıncı adında kendin olmayı bırakırdın?" → "1922'de afişlerdeki adı Emilia Marty…"
- **Geçiş dili (kolaj):** **yeni sayfa + yıl damgası.** Adın sözcüğünde yeni çağ sayfası sağdan 0,35 sn'de kayar, giysi değişir; yıl damgası 0,18 sn'de büyükten oturur (112 px; 480'de ~28 px), ≤ 3 sn görünür, sonra kalkar. Yıl yalnız kaynakta varsa (1601, 1816, 1922; Montez damgasız). Büyük sıçrama (1922) plan geçişinde: sessizlikte sayfa çevrilir, sözcükte damga basılır. Levha yok.
- **Plan:** Z1 geniş (yol; gök yalnız 0,4 döngü/sn; `başka`da sayfa köşesi kalkar) · Z2 orta (zaman şeridi: ad başına sayfa + damga; `baş harfler`de E ve M büyür, kehribar olur, altı çizilir) · Z3 ayrıntı (belgeler, E ve M damgası, geri çekilme) · Z4 yakın (soru: Elina'nın profili, arkada beş ad etiketi sırayla yapıştırılır; `bırakırdın`da başını eğer) · Z5 geniş (1922: sayfa + "PRAG · 1922" damgası, afiş yapışır, `Emilia`da ad belirir) · Z6 orta (sahne: `sahneden` öne çıkar, `elli` perde, `selama` eğilir).

## Kareler
`kareler/tur3/ozet_480.jpg` (telefon boyu 9 kare), plan ve eylem kareleri `kareler/tur3/acilis_*`, `kareler/tur3/zaman_*` (tam boy + `_480`).

## Ölçümler
| | Tur 1 (A) | Tur 2 | Tur 3a (532) | Tur 3b (zaman) |
|---|---|---|---|---|
| Render ms/kare | 867 | 208 | 219 | 214 |
| Senkron ±0,2 içinde | %60 (9/15) | %67 (12/18) | **%89 (8/9)** | %75 (12/16) |
| Ortalama mutlak fark | 0,12 | 0,06 | 0,05 | 0,06 |
| Eylemsiz en uzun | 4,32 | 3,68 | **2,50** | 3,06 |
| Eylem sıklığı /10 sn | 4,1 | 5,0 | **6,0** | 5,2 |
| Ortalama plan süresi | 6,05 | 5,11 | 5,02 | 5,12 |
| Donma | yok | yok | **1,9 sn (R3 başı)** | yok |
| Vurgu alanı 480'de | toka 24–61 px | toka 9–41 px | **pelerin 1774 px, yastık 5450 px** | toka 10–25 px (orta), 179 px (yakın) |

## Bulgular (puansız; sert)
1. **Zaman sıçraması v2 tek bakışta okunuyor:** 480'de "1601", "1816", "PRAG · 1922" damgaları ve çağ sayfası (sivri çatı → sütun → gaz lambası → 1920 cephesi) birlikte okunuyor; levha yok, damga ≤ 3 sn. Bu turun en sağlam sonucu: geçiş dili olarak kabul.
2. **İmza nesnesinin boyu:** saç tokası orta planda 480'de 10–25 piksel: kimliği taşımıyor (yalnız yakın planda 179 px). Mor pelerin 1774 px: geniş ve orta planda bile tek bakışta. Kural: imza nesnesi bir **giysi parçası** (pelerin, şal, kuşak) olur; küçük nesne (toka, yüzük) yalnız yakın planda ikinci işaret.
3. **Düşen insan siluetleri ölüm okunur:** R2'de "adamları yok"u muhafızların öne devrilip düşmesiyle verdim: 480'de yıkılan beden (ceset/şiddet) okunuyor. Düzeltme: kolaj diline özgü eylem: kesik kâğıt **kaldırılır** (büyür, gölgesi uzar, yukarı çekilip çıkar). Yeni simge listesi adayı.
4. **Kamera eğrisi:** kamera anahtar karesinin eğrisi yok sayılıyordu (her durak `io3`); Z3 geri çekilmesi yine +0,27 geç. Düzeltme: anahtar kareye eğri verilebilsin (`[at, {…}, E.out3]`).
5. **Üst üste binen eylemler (yine):** Z6'da perde (`elli`) ile eğilme (`selama`) 0,56 sn arayla; perde kapanırken figürü örtüyor, eğilme "erken" ölçüldü. Kural (Tur 1, 2): iki eylem arası ≥ 0,6 sn ve birbirinin bölgesine girmez.
6. **Kayan zeminin önündeki yazı:** Z2'de baş harf olayı kayan çağ zemininin önünde ölçülemedi (taban yüksek). İzleyici için de zayıf. Ad etiketi kayan zeminde koyu kâğıt şerit (panel) üstüne yapıştırılmalı.
7. **Plan başında durgunluk:** R3 ilk 1,9 sn kıpırtısız (kamera `kurduğu`ya kadar sabit). Kural ihlali: her plan ilk saniyeden hareket eder (yavaş yaklaşma varsayılan).
8. **Koyu nesne koyu zeminde:** R3 gri kontrastı 14,8 (en düşük): siyah taç ve eller koyu masada. Siyah kâğıt açık zeminde okunur; ayrıntı planlarında zemin açık (kâğıt) olur.
9. **Alev tek vurgu rengi olmadan:** gece zemininde açık kâğıt alev + ışık halesi "yangın" okunuyor ama zayıf (480'de beyaz tutam). Theodora'da ilk kare yangınsa iki seçenek: (a) vurgu rengi tek film boyunca ateşin kehribarı olur, mor yalnız pelerinde siyah-mor değil koyu ton; (b) mor kalır, alev açık kâğıt + daha büyük ışık ve kıvılcım hareketi. Karar senaryo tarafının (ilk kare ateş mi, kadın mı?).
10. **Taç:** önce "kutu", sonra kalkık uçlu genel taç gibi okundu; dönem tacı (kavisli kuşak + inci sırası + kısa sarkan inci) okunuyor. **Uzun inci dizisi tespih okunur** (Ölümsüzlük K4): sarkan dizi 2 inciyle sınırlandı.
11. **El yakın planı:** üç turdur sopa; kod için çözüm el değil kadraj: el kadraj kenarında küçük, nesne (taç, kalem) büyük ve açık zeminde.
12. **Dönem doğruluğu çalışıyor:** sütun ilk hâlinde fabrika bacası gibi okundu (düz tepe + duman); başlık + heykel ile düzeldi. Duman yumurta yığını gibi (kâğıt kenarlı elipsler): daha düzensiz şerit gerekir.

## Sonraki tur (Tur 4: pekiştirme)
Bulgu 3–8'in düzeltmesi aynı seslerle yeniden render; iyileşme anlamlı değilse dur.

# Yapım turu 02: kancanın sessiz animatiği (P001–P010) ve kör okuması

Tarih: 12 Aralık 2026. Sessiz, kredisiz.
- Sayfa `test/kanca/kolaj.html`, sahne `test/kanca/sahne.js`.
- Zamanlar `cekim.md`'nin 94 sözcük/dk modelinden; seslendirmeden sonra yeniden hizalanacak.
- Render 39,4 sn: 1920 tam boy ve 480 kopya (mp4 depoya girmez).
- 0,5 sn şerit sayfaları: `kareler/02/sayfa_1..4.jpg`.

## Yapım (üç render turu)
- v1 → v2:
  - Gemiler görünmüyordu: ölçek hatası, gövde ekran dışına taşıyordu.
  - Alevler sivri dişti: bölüm içi yumuşak yangın `yanginY` eklendi.
  - Su koyuydu, gemiler kayboluyordu.
  - Damga kadrajdan taşıyordu.
  - P002'de iskele gemiye doğru iniyordu; yönü düzeltildi.
  - Yarı değer VURGU koyulaştı.
- v2 → v3:
  - Senkron düzeltmeleri (P002 `hazır`, P003 `Bir`).
  - P009 itmesi güçlendi.
- **Ölçüm, v3** (`gorsel/tools/olc.py`):
  - Senkron ±0,2 sn içinde 13/15 eylem, ortalama mutlak fark 0,16 sn. P001 `yanıyor` +0,77 sn geç ölçüldü; karede çöküş görünüyor, ölçüm bölgesi kuşkulu.
  - Ölçülemeyen eylemler: P003 `söz`, P008 `biner`, P010 `kız`. Küçük alan ya da tek karelik dönüş.
  - Eylemsiz en uzun aralık 3,6 sn. Donma 37,5–39,4 (P010 sonu, 1,9 sn).
  - Ardışık aynı ölçek yok; araç P003'ü "geniş" saydığı için P003 → P005'i işaretledi, ama plan orta ölçekte bitiyor.
- **Kapak A karesi (~9,4 sn):** yanan şehir (pencere), yarı değer manto, tahtta Jüstinyen, ona dönük başlar aynı karede.

## Kör okuma (Fable, yüksek çaba; plan listesini görmedi; 480 px, 0,5 sn şerit)
Okumanın özü:
- **Çalışan:** ilk 18 saniye. Yanan şehir → kaçış teknesi → yangına bakan morlu kadın; "kaçacak mı, kalacak mı" sorusu sessizde bile kuruluyor.
- **En iyi an:** 15,0 sn. Mor tam değere çıkıyor, ardından damga geliyor.
- Yer ve dönem damgayla kesinleşiyor. Ana kişi kadın, "imparatoriçe" tahmin ediliyor.

### Bulgular ve kararım
| # | Derece | Bulgu (okuyucu) | Kök neden | Karar |
|---|---|---|---|---|
| 1 | **kritik** | P010: aynı yöne dönük, yan yana diz çökmüş üç figür namaz oturuşu ya da infaz bekleyen tutsak okunuyor; 4,5 sn donuk. | Çocuk `otur` pozu kumda diz çökme gibi duruyor; üçü aynı yöne bakıyor ve eşit aralıklı. | Kızlar farklı yönlere bakar ve farklı biçimde oturur (biri yana, biri dizleri karnında); aralık eşit değil. Rüzgâr kum ve atkı uçlarını sürekli oynatır. Yedek: P011a yedeği gibi yalnız çelenkler ve yen ağızları. **Yeni simge (HASSASIYET).** |
| 2 | **kritik** | P007b: kalabalık başlarının üstünde tek siyah küp Kâbe çağrışımı yapıyor; plan anlaşılmıyor. | Ayrıntı itmesi spinadaki kare kaide kutusunu kadrajın üstüne aldı. | Spinadaki kare kaideler kalkar. Ayrıntı kadrajı spinayı ve tribünü dışarıda bırakır: yalnız kum, duman şeridi ve iz. **Yeni simge.** |
| 3 | **kritik** (sessizde) | 19. saniyeden sonra arena kadına bağlanmıyor; zaman yangınlı ve soluk arasında dört kez sıçrıyor. | Bağı anlatım kuruyor ("Hipodrom'da binlerce kişi ölecek", "Ben…", "gemiye binerdin"). Sessiz okumada eksik kalması beklenen bir şey. | Liste düzeyi. Sesli animatikte yeniden bakılacak. P007a'da yangının dumanı arenaya taşınırsa iki yer görselle bağlanır; öneri merkeze. |
| 4 | önemli | Kuşbakışı dikilitaş ve yatay spina haç ya da kılıç okunuyor; P009 itmesinde altında üç figür ("haç altında üç kişi"). | Tek dikey dikilitaş spinanın ortasında. | Dikilitaş spinanın bir ucuna kayar, spinaya ikinci alçak anıt (dikey olmayan) eklenir. Üç kız spinadan uzaklaşır, itme haçsız kadraja iner. **Yeni simge.** |
| 5 | önemli | Saray penceresindeki yangın oda içinde ocak ya da mangal okunuyor. | Pencerede şehir silueti kaybolmuş; yangın gri bloğun üstünde. | Pencerede gök, ufuk çizgisi ve açık okunan çatı silueti; yangın binaların arkasında küçük. Pencere pervazı ve kemer kenarı belirgin. |
| 6 | önemli | P003 6,5 sn boyunca eylem görülmüyor. | Eylemler var (`kaçış`, `Bir`, `söz`, `karısı`) ama 480'de küçük: harita kıvrımı, tek karelik baş dönüşü. | Baş dönüşü ve adım daha büyük ve görünür; `karısı`nda ışık genişlemesi belirgin. |
| 7 | önemli | Oturan Jüstinyen'in mavimsi moru ikinci renk okunuyor; "iki morlu kişi". | Merkez kararı 1: "VURGU'nun koyu doygunluksuz hâli". 480'de hâlâ renk okunuyor. | Ton neredeyse nötr koyuya iner (doygunluk ≈ 0); "ikisi aynı rengi giyer" fikri görselde taşınmaz, anlatım taşır. **Merkeze soru.** |
| 8 | önemli | Turuncu yangın mordan daha doygun (0–18 sn). | P001-P002'de yangın asıl konu; P003-P006 penceresinde gereksiz parlak. | Pencere yangını VURGU'nun altına iner (Ön sınama 2 ölçütü). P001-P002 olduğu gibi kalır. |
| 9 | önemli | P007a'da kumdaki kümeler araba mı insan mı belli değil; kaldırma telefon boyunda leke. | Küme 7 px baş ölçeğinde. | Kümeler büyür, kaldırılan küme kadrajın ortasında olur. |
| 10 | önemli | P008 teknesinin yeri ve nedeni belirsiz. | Sessizde beklenen ("gemiye biner miydin"). | Sesli animatikte bakılacak. |
| 11 | önemli | P006'daki noktalı siyah yaka apolet ya da modern ceket yakası okunuyor. | Yaka bandı omuz uçlarına kadar koyu. | Yaka bandı daralır, omuz uçlarına uzanmaz; üç inci VURGU tonunda kalır. |
| 12 | küçük | Yuvarlak alevler gün batımı bulutu gibi. | `yanginY` çok yumuşak. | Taban dilleri biraz uzar (sivrilmeden); kıvılcım artar. |
| 13 | küçük | P005 velaları duş ya da hastane perdesi gibi düz; sahne ikirciği. | Düz pano. | Saçak, ağır kıvrım, bağ. "Sahne" okuması niyet; tutuyor. |
| 14 | küçük | Arena modern stadyum gibi; duman şeritleri hız çizgisi gibi. | Düz yatay duman. | Duman şeritleri düzensiz ve kıvrık. |

Okuyucunun 4,5 sn'deki "parıltı ve çubuk" bulgusu iskelenin inişi. Telefon boyunda kısa kalıyor; kendi bulgum olarak 6. maddeye eklendi.

## Yeni simgeler (merkez `kanal/HASSASIYET.md`'ye taşır)
- **Yan yana, aynı yöne dönük, diz çökmüş ya da çömelmiş küçük figürler (çocuk oturuşu dahil):** namaz oturuşu ya da infaz bekleyen tutsak okunur. Yönler ve oturuş biçimleri farklı, aralık eşit değil.
- **Kalabalık başlarının üstünde tek siyah küp:** Kâbe çağrışımı. Kare koyu kütle, kalabalığa dönük merkezde durmaz.
- **Kuşbakışı uzun yatay set + ortasında tek dikey sivri anıt:** Latin haçı ya da kılıç okunur.
- **Koyu omuz bandı + nokta sırası omuz uçlarında:** apolet okunur (dönem hatası).

## Durum
Durma ölçütü sağlanmadı: üç kritik bulgu var. Sıradaki tur:
- 1, 2, 4, 5, 6, 7, 8, 9 ve 11 düzeltilip yeniden render edilir;
- ayrı bir kör okuyucu (Opus, önceki turları görmez) yeniden okur.
3 ve 10 sesli animatikte bakılacak.

## Merkezden görsel yön (kullanıcının okuması, 12 Aralık)
Konsey dorukları (G05–G11) romantik cesaret anı gibi parlatılmaz: Theodora ışıkta durur, ama kamera onu aşağıdan bakışla ya da zafer jestiyle kahramanlaştırmaz. H10–H11'de sayı, odadaki cesaretten daha ağır durur. Bu yön P086 ve P081 sınamalarında (Ön sınama 7 ve 16) ölçüt olarak eklendi.

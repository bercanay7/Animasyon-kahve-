# Erdem Melih: yeni EM işaretinin dövme sürümü (on birinci yön)

Kullanıcının isteği (9 Aralık): "Tasarımı dövmeyle bağdaştıralım", önceki tasarım becerileriyle harmanlanarak.

İşaret `yeni/` klasöründekiyle aynı:
- E'nin orta kolu M'nin tırnağına uzanır;
- kuyruk iki harfin altından geçip iğne ucuyla biter;
- üstte iğne yıldızı vardır.

## Dövmeden gelen iki öğe
- **Dövme yazısı gibi çizilmiş çapraz.** M'nin kalın çaprazı önce ince bir dış çizgiyle (lining) çizildi. İçine siyah-gri dövmenin nokta gölgesi verildi; koyu kenardan açık kenara seyrelir.
  - Noktalar Poisson disk örneklemesiyle dağıtıldı (tohumlu, her üretimde aynı).
  - Koyu yanda noktalar üst üste binip neredeyse katı bir alan kurar, açık yanda küçülüp seyrelir.
  - Mürekkep kaplaması doğrusal ve geçişte dikiş yok.
- **Mürekkep damlası:** süsün alt iğnesinin ucundan bir damla düşer.

## Becerilerden alınan
- "Monogram Luxury": özel serif, iç içe harfler.
- Tek vurgu ilkesi: dokulu öğe yalnız bir vuruş, geri kalan sade.
- Logo ölçeklenebilirlik listesi: gölgeli işaret büyük boylar için. Küçük boyda gölgesiz işaret kullanılır; sekme simgesi `yeni/` klasöründen kopyalandı.

## Kullanım
- Nokta gölgesi 200 px ve üstünde görünür; daha küçükte gri bir ton olarak okunur.
- Baskıda en az 3 cm genişlik ve mat kâğıt.
- Sekme simgesi ve çok küçük kullanımlar `yeni/` klasöründeki gölgesiz işaretle yapılır.

## Dosyalar
| Yer | Ne |
|---|---|
| `marka-rehberi.png` | rehber: dövmeyle bağ, gölgenin yakın planı, düzenler, küçük boy, kurallar, renkler, üç seçeneğin karşılaştırması |
| `svg/`, `png/` | `yeni/` ile aynı adlar ve renk çeşitleri |
| `favicon/` | gölgesiz işaretten (`yeni/` ile aynı) |
| `kaynak/` | `dovme.py` (Poisson örnekleme, mürekkep damlası), `dovme2.py` (çaprazın bulunması), `dovme3.py` (dış çizgi ve nokta gölgesi), `isaret_dovme.py` → `isaret_dovme.svg`/`.json`, `rehber.html` |

**Yeniden üretmek:**
1. Bu klasördeki kaynak betikleri `yeni/kaynak/` içindekilerle aynı klasöre koy.
2. `python3 isaret_dovme.py` çalıştır.
3. `ISARET=isaret_dovme python3 build10.py CIKTI` çalıştır.

## Denenip bırakılanlar
- Kuyruğun ucunu noktaya dağıtmak: ince çizgide kırıntı gibi göründü.
- Kuyruğun altına nokta gölgesi: doku bandı gibi okundu, gölge gibi değil.
- Çaprazı boyuna eritmek (üstten alta): harf "dağılıyor" gibi okundu.
- Boşluk + nokta iki evreli gölge: ortada dikiş çizgisi bıraktı.

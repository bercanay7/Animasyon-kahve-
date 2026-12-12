# Tur 4: pekiştirme (Tur 2 ve Tur 3 bulgularının düzeltmesi, aynı seslerle yeniden render) (12 Aralık)

## Ne değişti
- **Kamera anahtar karesine eğri** (`lib/cekim.js`): `[at, {x,y,z}, E.out3]`; eylem olan kamera hareketi hızlı başlar (Tur 3 bulgu 4).
- **İmza nesnesi giysi boyunda:** Elina'ya kehribar **atkı** (`imza: 'atki'`, kit): omuzları sarar, iki ucu bele iner (Tur 3 bulgu 2). Mor pelerin gövdenin **arkasında** (`arka` katmanı, kolajda `vurguAlt`: siyah kâğıdın altında, kesim paylı).
- **Kolaja özgü "yok olma" eylemi:** muhafızlar devrilmez; kesik kâğıt sayfadan **kaldırılır** (büyür, gölgesi uzar, yukarı çıkar) (Tur 3 bulgu 3: düşen beden ölüm okunuyordu).
- **Ad etiketi koyu kâğıt şerit üstünde** (kayan zeminde okunur) (Tur 3 bulgu 6).
- **R3:** açık kâğıt zemin (siyah taç okunur) ve ilk saniyeden yaklaşma (donma giderildi) (Tur 3 bulgu 7, 8).
- **Z6:** perde kısa ve yarım kapanır, eğilmeyi örtmez (bulgu 5). Duman düzensiz bulut (yumurta yığını değil).
- **Tur 2 testi:** saray pencereleri karanlıktan kehribara (parlaklık olayı); gün/gece yalnız pencerede ve ~1,8 döngü/sn (tüm kare titremesi kalktı); yatak eteği kısa (sanduka okuması kalktı).

## Ölçümler (aynı ses, önce → sonra)
| Test | Senkron ±0,2 | Ort. mutlak fark | Donma | Vurgu alanı 480'de (imza) |
|---|---|---|---|---|
| Tur 2 sesi (B01–B05) | %67 → **%83** (15/18) | 0,06 → 0,05 | yok → yok | toka 7–47 px (değişmedi; Tur 2 sahneleri tokalı kaldı) |
| 3a (532, Ran sesi) | %89 → %89 (8/9) | 0,05 → **0,03** | **1,9 sn → yok** | pelerin 1774 → 1780 px; R3 gri kontrastı 14,8 → **30,8** |
| 3b (zaman, C01–C04) | %75 → **%88** (14/16) | 0,06 → **0,02** | yok → yok | toka 10–25 px → **atkı 540–754 px** (orta planda) |

Render: 196–237 ms/kare.

## Kalan sapmalar (ölçüm ve tasarım)
- Tur 2 Q1 pencere: karanlıktan ışığa döndü ama pencere 480'de 3×6 piksel; ölçüm eşiğin hemen altında (1,3 / 1,5). Küçük nesnenin renk olayı geniş planda zayıf kalır: geniş planda olay büyük alanda olur (bütün kanat, kule ışığı).
- Q2 `geri` (uzanma) yaş geçişinin içinde kaldı; Q4 `üç` sürekli yazının içinde: ikisi de "uzun dönüşüm/akış sürerken ikinci eylem" kuralının kanıtı; eylem listesinden çıkarılması doğru (sahne değil, plan hatası).
- Z2 `baş harfler`: şerit etiketle de ölçülemedi (bölge kayan zemini içeriyor); gözle okunuyor (harf büyür, kehribar olur, altı çizilir). Ölçüm sınırı olarak kayda geçti.
- Z5 `1922` damgası sayfa geçişinden 0,15 sn sonra: ikisi tek bileşik olay; ölçüm ayıramıyor, izleyici için tek "sıçrama" anı.

## Kareler
`kareler/tur4/ozet_480.jpg` ve aynı klasörde tam boy + 480 kareler.

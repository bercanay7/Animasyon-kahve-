# Yapım turu 09: Hipodrom kuşbakışı, three.js üslup kapısı

Tarih: 13 Aralık 2026. Kullanıcı izni ve merkez kararı: three.js yalnız gerçek perspektif isteyen planlarda "katman üreticisi"; motor değişmez.

## Neden Hipodrom, kubbe değil (benim kararım)
- **Kullanım:** kuşbakışı Hipodrom 48 Hipodrom planının en çok tekrar eden kadrajı: motif dönüşleri P007a-b, P009, P104, P148. Bugünkü Ayasofya'nın iç kubbesi ise tek planda (P113) geçiyor.
- **Neon bulgusu:** dört Neon okumasının tekrar eden bulgularından biri kuşbakışı Hipodrom'du: "kuşbakışına yandan çizilmiş dikilitaş, perspektif karışıyor". Ayrıca dikilitaş üç okuma boyunca minare okundu. Gerçek perspektif bunu kökten çözüyor; kamera yaklaşması da hesapla geliyor.
- **Sonuç:** kubbe ikinci aday olarak kalıyor.

## Hat
- **`lib/hipo3b.js`:** three.js r160 (MIT, `araclar/vendor/three-0.160.0/`, ASSETS.md'de kayıtlı).
  - Ekran dışı WebGL tuvaline yalnız mimariyi çiziyor: kum, tribün basamakları (9 halka), dış duvar, başlangıç kapıları, spina, küt dikilitaş, oval havuz, kathisma.
  - Çizim biçimi:
    - 3 tonlu toon gölgeleme, renkler kolaj paletinden;
    - koyu kenar çizgisi yalnız spina, dikilitaş, loca ve kapıda;
    - tek güneş, gölge spina boyunca düşüyor. İlk denemede dikilitaşın gölgesi spinayı dik kesip **haç** kuruyordu.
  - Çıktı ressamın 0. katmanına basılıyor. Kâğıt dokusu, ışık havuzu ve kenar ışığı ressamın kendi `bitir()`'inden geliyor.
- **Kalabalık, kümeler, kaldırma ve iz 2B kâğıt siluet olarak kaldı:**
  - 3B koltuk ve kum konumları kameradan ekrana izdüşürülüyor;
  - derinliğe göre ölçekleniyor, arkadan öne basılıyor;
  - tribün kalabalığı dağınık: boşluk, boy farkı, seyrek eğik kol.
- **Belirlenimcilik:** 3B kamera yalnız plan zamanına bağlı, rastgele yok (tohumlu); 2B plan kamerası sabit (çift kamera yok).
- **Maliyet:** 653 ms/kare tek işçi eşdeğeri; 2B tepe ≈ 360 ms. SwiftShader'da "GPU stall due to ReadPixels" uyarısı var, kareler doğru.
- **Düzeltilen hatalar:**
  - sRGB çıktı dönüşümü paleti soluklaştırıyordu; doğrusal çıktıya geçildi.
  - Kenar çizgileri dünya başlangıcında kalıp kareyi kesen uzun teller çiziyordu; artık gövdenin çocuğu.

## Üslup kapısı
- **Sayfa:** `test/hipo3b/kolaj.html`, 15,4 sn.
  - 0–5,4 sn: bugünkü 2B tepe (v8 P007a).
  - 5,4–15,4 sn: 3B sürüm, 10 sn alçalan ve yaklaşan kamera.
  - Eylemler P007a ile aynı sırada: duman çekilir, kalabalık koyulaşır, `ölecek`te tek küme kaldırılır, taban izi kalır.
- **Kareler:** `kareler/09/`
  - `hipo3b_480.jpg`: 2B ile üç 3B an, 480 px;
  - `hipo3b_tam.jpg`;
  - `hipo2b_tam.jpg`.
- **Betim (hükümsüz):**
  - 3B'de stadyum derinlikli okunuyor: basamaklar, karşı tribün, loca.
  - Dikilitaş dik duran küt bir taş blok; minare biçimi yok.
  - Kümeler kumun üstünde, kalabalık basamaklarda.
  - 2B'deki "oyun tahtası" yassılığı kalktı. Kolaj dokusu ve sepya paleti korunuyor; mimari kâğıt kesik değil düz boyalı. Bu fark Neon'a ve merkeze soru.

## Sıradaki
- Merkez Neon'a izletecek; karar ondan sonra.
- Geçerse P007a-b, P009, P104 ve P148 3B'ye geçer.
  - P009 ve P010'daki üç kız da 3B konumdan izdüşürülecek.
  - Dikilitaşın kuşbakışı sorunu bu planlarda kendiliğinden kapanır.

## Karar (merkez ve Neon, 13 Aralık): Hipodrom 3B denendi, 2B seçildi
- **Neon (TERCİH: İLK):**
  - 2B, Hipodrom'un biçimini tek bakışta okutuyor ve kolaja sadık.
  - 3B'de kamera yaklaştıkça U biçimi kayboluyor. Kavisli uçlar kadrajdan çıkınca düz tribün sıraları küçük boyda yine "saf" okunuyor.
  - 9–11 sn'de tutarsızlıklar var:
    - bir kümenin yerinde beyaz leke beliriyor, bulanık koyu bir leke kümeye dönüşüyor;
    - dikilitaş sola yatık;
    - loca alınlığı kalkınca merdiven tepesinde koyu bir kutu kalıyor.
- **Merkez:**
  - Mimari düz boyalı ve soluk, kümeler kolajın koyu siluetleri; iki dil yan yana duruyor.
  - Kuşbakışının ilk anı U biçimini göstermeli.
- **Sonuç:**
  - `lib/hipo3b.js`, vendor ve ASSETS kaydı dalda kalıyor; kubbe (P113) ikinci aday olarak animatikten sonra.
  - HASSASIYET satırını merkez taşıyor: "kuşbakışında kadraj daralınca düz tribün sıraları saf okunur".

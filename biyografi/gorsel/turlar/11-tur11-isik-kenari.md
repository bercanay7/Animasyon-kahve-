# Tur 11: ışık kenarı (siyah kâğıdın ışığa bakan kenarı)

Tarih: 12 Aralık 2026.

## Neden
- Tur 10'dan sonra Marcus'a karşı kalan fark ışıkta. Marcus'ta kandil parlayan bir odak; figür ve eşyalar ona göre aydınlanıyor.
- Bizde ışık havuzu yalnız zemini ısıtıyordu; siyah kâğıt figürler ışıktan habersizdi.
- Gerçek kesik kâğıt tiyatrosunda arkadan gelen ışık kâğıdın kenarını yakar.

## Motor (`motor_kolaj.js` v5): `R.kenarIsik({ katlar, d, r, renk, a })`
- **Kenar nasıl bulunuyor:** her katmanın siyah kâğıt maskesinden, aynı maskenin ışığa doğru d px kaydırılmışı çıkarılır. Kalan, ışığa bakan kenar şerididir.
- **Kayma yönü:** tuval altı dikey şeride bölünür; her şeritte yön, şeridin ortasından ışık noktasına.
  - İlk deneme ışık noktasına göre ölçeklemeydi. Kalınlık uzaklıkla büyüdü ve öndeki başlarda kayık baskı ("çift görüntü") okundu; bırakıldı.
- **Renk ve sönme:** şerit ışık rengine boyanır ve ışık noktasından r yarıçapında söner. Siyah kâğıdın üstüne, üst katmandan önce basılır.
- **Işık noktası:** varsayılan olarak ışık havuzunun merkezi.

## Uygulama
- **532 açılış:** yangına bakan kenarlar ateş renginde (`katlar` 3–6).
  - Üç kademe kalabalığın başlarının tepesi, sütun ve binaların yangın tarafı.
  - 480 px'te başlar birbirinden ayrılıyor: kalabalık "kütle"den "insanlar"a döndü.
- **Saray içi:** pencereye bakan kenarlar. Açık zeminde neredeyse görünmüyor; etkisi küçük.
- **Rudolf'un korku kolu (Q5):**
  - Tur 10'da 1,7'ye indirilen kol omuz hizasında öne uzanan düz kola dönüştü: işaret ya da selam riski.
  - 2,4'te ise ön kol yüzün önünde dikey kalkıyordu.
  - Son hâl: kol masaya uzanır, bel hizasında yatay; sonraki "önce"de şişeyi iten harekete bağlanıyor. Korku öteki elin yanağa gitmesiyle veriliyor.

## Yan yana zenginlik (dürüst)
Kâğıt: `kareler/tur11/zenginlik_tur11.jpg`. Yakın plan: `kareler/tur11/isik_kenari_yakin.jpg`.

| kare | karar |
|---|---|
| 532 açılış | **biraz daha zengin** (Tur 10'a göre). Kenar %13,0 → 16,4, doku 10,7 → 12,4. Ateşin ışığı artık kalabalığa değiyor. Marcus'la **denk**. |
| saray içi | **aynı** (ışık kenarı açık zeminde görünmüyor; kol düzeltmesi zenginlik değil). Marcus'tan ışıkta **yoksul**. |
| belge | aynı |

**Durma ölçütü:** artış var (532 açılış), ama Tur 9–10'dakinden küçük. Getiri azalıyor.

## Simge taraması
- **Işık kenarı ve hale:** başların tepesindeki ince sıcak şerit küçük boyda hale okunabilir mi diye bakıldı.
  - Şerit başı saran halka değil; yalnız ışık tarafında, baştan ayrık durmayan ve gövde kenarı boyunca süren bir çizgi.
  - Kalabalığın hepsinde aynı yönde. Tek bir figürü kutsal gösteren bir vurgu yok.
- **Öne uzanan kol (Q5):** giderildi (yukarıda).

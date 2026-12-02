// KONUSMA seti, SAHİP-2: P036, P037, P038, P039. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2konusma_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P036 · geniş · D05 · Tuna ordugâhı: Marcus askerlerin önünde, iki elinde yazılı konuşma; askerler dağınık
  //   D05@okuyor: rulo açılır, okur
  //   D05@Dio: geçiş: Dio'nun rulosu
  //   D05@kalemiyle: Dio yazar
  //   yazı: künye: Cassius Dio 72.23–26
  plan('P036', yt('P036'), { over: ytYazi('P036') });
  // P037 · orta · D06 · Marcus okur; arkada askerler
  //   D06@korktuğu: Marcus başını rulodan kaldırır
  //   D06@öldürmesi: rüzgâr ruloyu kıpırdatır
  plan('P037', yt('P037'), { over: ytYazi('P037') });
  // P038 · yakın · D07 · Marcus'un yüzü (profil), sakal
  //   D07@ödülü: göz kapağı iner (ağır kırpış)
  plan('P038', yt('P038'), { over: ytYazi('P038') });
  // P039 · geniş · D08 · Askerler dinler; vexillum
  //   D08@affetmek: bir asker kalkanını indirir
  //   D08@dost: kamera geri çekilir
  plan('P039', yt('P039'), { over: ytYazi('P039') });
})();

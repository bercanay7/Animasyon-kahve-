// SENATO seti, SAHİP-2: P050, P051. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2senato_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P050 · orta · E11 · Çadırda Marcus mektup yazar; boş bir sedir örtülü (karısı adsız; yüz yok)
  //   E11@karısı: kamera örtülü boş sedire kayar
  //   E11@senatoya: rulo mühürlenir
  //   E11@öldürülmesin: haberci ruloyu alır
  plan('P050', yt('P050'), { over: ytYazi('P050') });
  // P051 · geniş · E12 · Senato salonu (fresk panosu): senatörler sırasız; rulo okunur
  //   E12@saltanatımda: okuyan senatör ruloyu açar
  //   E12@sizinkiyle: senatörler birbirine döner
  plan('P051', yt('P051'), { over: ytYazi('P051') });
})();

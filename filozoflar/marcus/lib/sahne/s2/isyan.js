// ISYAN seti, SAHİP-2: P033, P034, P035, P041, P047. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2isyan_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P033 · geniş · D02 · Doğu: kum rengi tepeler, ordu kampı; general Avidius Cassius çadır önünde
  //   D02@175: kamera generale iter
  //   D02@Cassius: general başını kaldırır
  plan('P033', yt('P033'), { over: ytYazi('P033') });
  // P034 · orta · D03 · Atlı haberci gelir; general mor pelerin alır
  //   D03@ölmüş: haberci başını eğer
  //   D03@ilan: askerler generalin çevresinde toplanır (sırasız); general pelerini omzuna alır
  plan('P034', yt('P034'), { over: ytYazi('P034') });
  // P035 · yakın · D04 · General ikinci haberciyi dinler; yüzü dönmez
  //   D04@ölmemiş: ikinci haberci gelir
  //   D04@dönmüyor: general sırtını döner, kampa yürür
  plan('P035', yt('P035'), { over: ytYazi('P035') });
  // P041 · geniş · E02 · Doğu yolu, uzak siluet: yaya general, iki atlı yaklaşır
  //   E02@yüzbaşının: atlı yaklaşır
  //   E02@bitirmiş: toz bulutu; figürler toz içinde kaybolur
  //   yazı: künye: Cassius Dio 72.27
  plan('P041', yt('P041'), { over: ytYazi('P041') });
  // P047 · orta · E08 · Suriye'de bir komutan çadırda sandığı bulur, kapakları kapatır, götürür
  //   E08@komutanı: komutan sandığı açar
  //   E08@kaldırmış: kapağı kapatır
  //   E08@ölecekti: sandığı tek başına taşır (araclar/hareket)
  plan('P047', yt('P047'), { over: ytYazi('P047') });
})();

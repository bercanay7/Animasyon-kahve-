// SERVET seti, SAHİP-2: P026, P027, P028. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2servet_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P026 · geniş · D01 · Bahçe terasları, kır evleri; kamera yukarıdan kayar
  //   D01@bahçeler: çeşmeler akar
  //   D01@paralar: terasların ardında gemiler ve keseler
  plan('P026', yt('P026'), { over: ytYazi('P026') });
  // P027 · orta · D02 · Mahkemede yaşlı sanık senatör, yüzü öfkeli; çevresi dinler
  //   D02@felsefeyle: senatör parmağıyla uzağı gösterir (bükük kol)
  //   D02@sestertius: dinleyenler fısıldaşır
  plan('P027', yt('P027'), { over: ytYazi('P027') });
  // P028 · geniş · D03 · Kapak B: fildişi ayaklı yuvarlak masalar dizisi, sonu görünmez
  //   D03@masa: kamera dizinin içine kayar
  //   D03@zorbanın: en öndeki masada Seneca yazar
  //   yazı: künye: Cassius Dio 61.10
  plan('P028', yt('P028'), { over: ytYazi('P028') });
})();

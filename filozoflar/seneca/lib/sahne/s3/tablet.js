// TABLET seti, SAHİP-3: P055, P062, P064, P069. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3tablet_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P055 · yakın · F12 · Kâtipler hızla yazar; Seneca konuşur (gölge)
  //   F12@kâtip: iki kâtip oturur
  //   F12@yazdırıyor: tabletler dolar
  plan('P055', yt('P055'), { over: ytYazi('P055') });
  // P062 · ayrıntı · F19 · Boş mumlu tablet; kalem yanında yatar (kurye 'ben' 2)
  //   F19@inandı: mumun yüzeyi yavaşça düzleşir
  //   F19@faturası: kalem yuvarlanıp durur
  plan('P062', yt('P062'), { over: ytYazi('P062') });
  // P064 · ayrıntı · G02 · Tacitus'un rulosunda bir not (ileride TACITUS setinin eli)
  //   G02@halk: kalem bir satırın altını çizer
  //   G02@kocasına: D03 masa dizisi bir panelde kısa
  plan('P064', yt('P064'), { over: ytYazi('P064') });
  // P069 · ayrıntı · H04 · Sol panel: zorba için yazan el (C06 mektubu); sağ panel: buhar
  //   H04@yazan: el yazar
  //   H04@buharın: sağ panelde buhar
  plan('P069', yt('P069'), { over: ytYazi('P069') });
})();

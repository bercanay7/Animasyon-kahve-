// LYKEION seti, SAHİP-2: P017, P028, P031, P032. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2lykeion_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P017 · orta · C01 · Genç Aristoteles Platon'un Akademi'sinde, korunun altında rulo okur
  //   C01@yirmi: yaprak düşer, yıllar geçer (gölge kayar)
  plan('P017', yt('P017'), { over: ytYazi('P017') });
  // P028 · geniş · C12 · Atina'ya dönüş: Lykeion'un ilk günü
  //   C12@kurdu: öğrenciler gelir
  plan('P028', yt('P028'), { over: ytYazi('P028') });
  // P031 · ters açı · D03 · Aristoteles stoada durur; iki yol: içeri (kürsü) ve dışarı (kapı)
  //   D03@yol: ışık iki yöne ayrılır
  plan('P031', yt('P031'), { over: ytYazi('P031') });
  // P032 · ayrıntı · D04 · Masada yazılmış savunma rulosu; el onu bırakır
  //   D04@yazdı: rulo kapanır
  //   D04@beklemedi: el çekilir, rulo masada kalır
  plan('P032', yt('P032'), { over: ytYazi('P032') });
})();

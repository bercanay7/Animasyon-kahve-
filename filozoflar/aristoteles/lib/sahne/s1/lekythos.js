// LEKYTHOS seti, SAHİP-1: P003. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1lekythos_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P003 · orta · A02 · Beyaz zemin: yatakta örtülü yatan Sokrates ve yanında kâse (kapak A'nın sol yarısı)
  //   A02@Sokrates: kâse hafifçe parlar
  //   A02@saygısızlık: kamera kâseden kapıya kayar
  plan('P003', yt('P003'), { over: ytYazi('P003') });
})();

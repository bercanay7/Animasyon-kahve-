// KAYNAK seti, SAHİP-2: P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2kaynak_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P052 · ayrıntı · F11 · Dört yüz yıl sonraki şerhin sayfası (rulo/kodeks; süssüz)
  //   F11@yorumcudan: sayfa çevrilir
  plan('P052', yt('P052'), { over: ytYazi('P052') });
})();

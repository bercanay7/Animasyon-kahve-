// DERLEYICI seti, SAHİP-3: P037. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3derleyici_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P037 · orta · E02 · Okuyucu sahnesi: beş yüz yıl sonra bir derleyici kandil başında eski bir ruloyu kendi kitabına geçirir
  //   E02@rastladığını: eski rulo açılır
  //   E02@geçirir: kalem yeni sayfaya geçer
  plan('P037', yt('P037'), { over: ytYazi('P037') });
})();

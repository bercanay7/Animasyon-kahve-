// LEKYTHOS seti, SAHİP-3: P051. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3lekythos_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P051 · orta · G02 · Lekythos: Sokrates ve yanında rulo yazan genç Platon
  //   G02@Kaldı: Sokrates oturur
  //   G02@Platon: Platon yazar
  plan('P051', yt('P051'), { over: ytYazi('P051') });
})();

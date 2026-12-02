// DEFTER seti, SAHİP-3: P072. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3defter_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P072 · yakın · G08 · Defter: III.14 satırı yazılır (ΜΗΚΕΤΙ ΠΛΑΝΩ…)
  //   G08@Oyalanma: kalem iner
  //   G08@okumayacaksın: kalem durur
  //   G08@acele: papirüs sarılır
  //   yazı: künye: Kendime Düşünceler III.14
  plan('P072', yt('P072'), { over: ytYazi('P072') });
})();

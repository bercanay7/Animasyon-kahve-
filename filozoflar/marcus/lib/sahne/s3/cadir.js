// CADIR seti, SAHİP-3: P065. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3cadir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P065 · orta · G01 · Boş çadır: masada sarılı defter, kandil sönük
  //   G01@defter: kamera deftere iter
  plan('P065', yt('P065'), { over: ytYazi('P065') });
})();

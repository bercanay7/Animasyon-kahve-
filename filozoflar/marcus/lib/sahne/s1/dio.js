// DIO seti, SAHİP-1: P020. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1dio_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P020 · orta · C06 · Okuyucu ekimi: bir kuşak sonra Dio masasında yazar (kandil, rulolar)
  //   C06@Dio: Dio kalemi kaldırır
  //   C06@zayıf: geçiş: rulodan çadıra
  //   yazı: künye: Cassius Dio, Roma Tarihi 72.6
  plan('P020', yt('P020'), { over: ytYazi('P020') });
})();

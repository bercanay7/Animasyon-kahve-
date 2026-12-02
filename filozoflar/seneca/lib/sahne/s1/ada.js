// ADA seti, SAHİP-1: P010, P012. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1ada_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P010 · geniş · B01 · Sürgün adası: çıplak kaya, deniz; tek başına Seneca kıyıda
  //   B01@suçlama: dalga kıyıyı döver
  //   B01@sürgün: kamera yavaşça yaklaşır
  plan('P010', yt('P010'), { over: ytYazi('P010') });
  // P012 · ters açı · B03 · Kıyıya bir gemi yanaşır; haberci tablet uzatır
  //   B03@geri: Seneca tableti açar, başını kaldırır
  //   B03@hoca: gemi yelken açar
  plan('P012', yt('P012'), { over: ytYazi('P012') });
})();

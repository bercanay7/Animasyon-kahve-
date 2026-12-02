// KONUSMA seti, SAHİP-1: P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1konusma_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P022 · orta · C07 · Ordugâh mahkemesi: Marcus oturur, önünde iki davacı (dağınık), katip
  //   C07@davaları: davacı tablet uzatır (kol bükük)
  //   C07@gün: kandil yanar, gün kararır
  plan('P022', yt('P022'), { over: ytYazi('P022') });
})();

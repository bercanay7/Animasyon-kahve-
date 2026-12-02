// YOLCULUK seti, SAHİP-1: P007. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1yolculuk_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P007 · orta · A06 · Bugün: masada açık bir kitap (sayfa başında ΤΑ ΕΙΣ ΕΑΥΤΟΝ), bir okurun eli sayfayı çevirir (koyu siluet, yüz kadraj dışı)
  //   A06@Kendime: sayfa çevrilir
  //   A06@nasıl: kamera sayfadan kalkar, sayfadaki Yunanca satırlar papirüs çizgisine döner
  plan('P007', yt('P007'), { over: ytYazi('P007') });
})();

// AKADEMI seti, SAHİP-1: P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1akademi_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P022 · geniş · C04@Aristophanes · Tiyatro sahnesi (kırmızı figür): sepette havada asılı, maskeli bir 'Sokrates'; seyirciler güler
  //   C04@havada: sepet sallanır
  //   C04@saçma: seyirciler el çırpar
  plan('P022', yt('P022'), { over: ytYazi('P022') });
})();

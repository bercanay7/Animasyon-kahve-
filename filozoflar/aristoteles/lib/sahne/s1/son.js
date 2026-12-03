// SON seti, SAHİP-1: P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P005 · orta · A04 · İkiye bölünmüş kare: solda lekythos Sokrates (oturan, kalır), sağda kırmızı figür Aristoteles (yürür, çıkar)
  //   A04@Aristoteles: sağdaki figür çerçeveden çıkar
  plan('P005', yt('P005'), { over: ytYazi('P005') });
})();

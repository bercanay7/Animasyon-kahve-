// SON seti, SAHİP-3: P073. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P073 · geniş · H08 · Bitiş: fresk duvarında Seneca'nın paneli ve uzakta tahta oturan bir filozofun gölgesi (Marcus); sağ ve üst boş (bitiş ekranı)
  //   H08@Marcus: uzak panel aydınlanır
  //   H08@ekranda: kamera durur; bitiş ekranı alanı boş
  plan('P073', yt('P073'), { over: ytYazi('P073') });
})();

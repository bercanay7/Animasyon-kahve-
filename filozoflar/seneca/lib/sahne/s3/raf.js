// RAF seti, SAHİP-3: P070, P071. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3raf_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P070 · geniş · H05 · Bugün: kitapçı rafı; SENECA sırtlı kitaplar, öğüt kitapları
  //   H05@raflarda: kamera raf boyunca kayar
  //   H05@sakin: bir kitap öne çıkar
  plan('P070', yt('P070'), { over: ytYazi('P070') });
  // P071 · yakın · H06 · Rafta bir boşluk: bir kitap yeri boş
  //   H06@rafta: boşluk aydınlanır
  plan('P071', yt('P071'), { over: ytYazi('P071') });
})();

// ORDUGAH seti, SAHİP-3: P058. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3ordugah_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P058 · geniş · F05 · Tuna yolu: Marcus ve yanında genç Commodus at üstünde
  //   F05@Tuna: ordu yürür
  //   F05@Commodus: kamera Commodus'a kayar
  plan('P058', yt('P058'), { over: ytYazi('P058') });
})();

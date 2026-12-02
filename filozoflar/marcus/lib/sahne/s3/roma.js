// ROMA seti, SAHİP-3: P056, P057. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3roma_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P056 · geniş · F03 · Roma, meydan: kalabalık (sırasız); Marcus kürsüde
  //   F03@Sekiz: kalabalıktan eller sekizi gösterir (parmak sayısı: açık avuçlar, yumruk yok)
  //   F03@altın: kamera Marcus'a döner
  //   yazı: künye: Cassius Dio 72.32
  plan('P056', yt('P056'), { over: ytYazi('P056') });
  // P057 · yakın · F04 · Marcus gülümser (tek gülümseme yeri: kaynakta var)
  //   F04@gülümsüyor: ağız hafif kıvrılır
  //   F04@veriyor: kalabalık dağılır
  plan('P057', yt('P057'), { over: ytYazi('P057') });
})();

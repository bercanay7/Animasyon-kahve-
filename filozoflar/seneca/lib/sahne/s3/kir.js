// KIR seti, SAHİP-3: P065. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3kir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P065 · yakın · G03 · Paulina yaşlı, solgun (ten fildişi-gri; renk geri çekilir); bahçede oturur
  //   G03@solgundu: yüzünün rengi son kez söner
  plan('P065', yt('P065'), { over: ytYazi('P065') });
})();

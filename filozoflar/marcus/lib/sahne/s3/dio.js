// DIO seti, SAHİP-3: P064. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3dio_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P064 · yakın · F11 · Dio'nun masası: altın renkli bir mühür pasa döner (tek renk dönüşü sözcükte)
  //   F11@altından: altın parıltı
  //   F11@pas: altın pas rengine döner
  //   yazı: künye: Cassius Dio 72.36.4
  plan('P064', yt('P064'), { over: ytYazi('P064') });
})();

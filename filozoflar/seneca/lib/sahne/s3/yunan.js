// YUNAN seti, SAHİP-3: P058, P059. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3yunan_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P058 · ayrıntı · F15 · Fresk duvarında küçük çerçeveli kırmızı figür vazo resmi: kâse ve oturan yaşlı adam
  //   F15@Atina: çerçeve aydınlanır
  plan('P058', yt('P058'), { over: ytYazi('P058') });
  // P059 · yakın · F16 · Vazo resminin içinde kâse
  //   F16@Sokrates: kâse hafifçe parlar
  plan('P059', yt('P059'), { over: ytYazi('P059') });
})();

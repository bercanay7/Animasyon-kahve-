// SON seti, SAHİP-1: P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P022 · geniş · C04 · Fresk duvarında uzak bir panel: tahtta oturan bir filozofun gölgesi (Marcus ekimi)
  //   C04@Marcus: panel bir an aydınlanır, söner
  plan('P022', yt('P022'), { over: ytYazi('P022') });
})();

// ATINA seti, SAHİP-2: P029. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2atina_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P029 · orta · D01 · Kapıya çakılmış suçlama tableti
  //   D01@yazılmış: tablet sallanır
  plan('P029', yt('P029'), { over: ytYazi('P029') });
})();

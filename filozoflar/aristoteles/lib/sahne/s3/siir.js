// SIIR seti, SAHİP-3: P045. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3siir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P045 · orta · E10 · Frizdeki Hermias'a dönüş (C09 karesi), gölgesinde tezgâh
  //   E10@köleydi: gölge belirir
  plan('P045', yt('P045'), { over: ytYazi('P045') });
})();

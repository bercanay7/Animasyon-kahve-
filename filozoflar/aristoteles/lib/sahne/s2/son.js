// SON seti, SAHİP-2: P035. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P035 · orta · D07 · Kanca karesinin dönüşü: ikiye bölünmüş kare, solda lekythos kâse
  //   D07@ikinci: sağdaki tekne uzaklaşır
  //   D07@Sokrates: soldaki kâse söner
  plan('P035', yt('P035'), { over: ytYazi('P035') });
})();

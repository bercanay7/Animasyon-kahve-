// ROMA seti, SAHİP-2: P029, P030, P031, P035, P039, P040. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2roma_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P029 · geniş · D02 · Gece Roma'dan çıkan küçük grup (4–5 figür), atlarla; uzakta çiftlik evi
  //   D02@çöküyor: sarayın ışıkları söner
  //   D02@kaçıyor: grup yola çıkar (walk.js)
  //   D02@Epaphroditos: grup içinde halkalı figür
  plan('P029', yt('P029'), { over: ytYazi('P029') });
  // P030 · orta · D03 · Çiftlik evinin kapısı; içeride kandil; uzakta atlıların tozu
  //   D03@atlıların: toz yaklaşır
  //   D03@kıyıyor: kapı kapanır, ışık söner (yöntem yok)
  //   D03@Epaphroditos: kapı aralığında halkalı el
  plan('P030', yt('P030'), { over: ytYazi('P030') });
  // P031 · yakın · D04 · Epaphroditos'un siluet profili, ay ışığı
  //   D04@bedelini: yüz karanlığa döner
  plan('P031', yt('P031'), { over: ytYazi('P031') });
  // P035 · geniş · E02 · Domitianus siluet (defne tacı) senato önünde; filozoflar kapıdan çıkarılır
  //   E02@Domitianus: siluet döner
  //   E02@kovuyor: kapı açılır, sakallı figürler dağınık çıkar
  plan('P035', yt('P035'), { over: ytYazi('P035') });
  // P039 · geniş · E06 · Fresk dünyası: saray koridoru, bu kez boş
  //   E06@efendisine: kapıda halkalı siluet görünür
  plan('P039', yt('P039'), { over: ytYazi('P039') });
  // P040 · orta · E07 · Epaphroditos askerler arasında yürütülür (siluet), sonra kapı kapanır
  //   E07@sürgüne: yürür
  //   E07@öldürtüyor: kapı kapanır, ışık söner (yöntem yok)
  //   E07@yirmi: boş koridor
  plan('P040', yt('P040'), { over: ytYazi('P040') });
})();

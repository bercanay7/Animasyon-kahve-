// KACIS seti, SAHİP-2: P033, P034. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2kacis_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P033 · geniş · D05 · Aristoteles kapıdan çıkar; arkasında okul ve rulolar; yol denize iner
  //   D05@bırakıyor: kapıda geri bakar
  //   D05@halkis: tekne kıyıdan ayrılır
  plan('P033', yt('P033'), { over: ytYazi('P033') });
  // P034 · yakın · D06 · Teknede Aristoteles'in yüzü (¾), arkada uzaklaşan Atina
  //   D06@aklını: bakışı ileri döner
  plan('P034', yt('P034'), { over: ytYazi('P034') });
})();

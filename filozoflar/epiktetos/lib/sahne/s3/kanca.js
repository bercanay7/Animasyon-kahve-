// KANCA seti, SAHİP-3: P054, P072. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3kanca_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P054 · yakın · G01 · Bacak sahnesinin donmuş karesi (A01'in karesi)
  //   G01@bacak: kare bir sayfaya dönüşür
  plan('P054', yt('P054'), { over: ytYazi('P054') });
  // P072 · orta · H04 · Bacak sahnesi son kez: efendinin elleri, altın halka
  //   H04@zalim: halka parlar
  plan('P072', yt('P072'), { over: ytYazi('P072') });
})();

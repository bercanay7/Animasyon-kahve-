// ATINA seti, SAHİP-1: P007, P012, P014. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1atina_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P007 · orta · B01 · Agora: bir ulak koşarak gelir, kalabalık ona döner
  //   B01@öldü: ulak durur, kalabalık dalgalanır
  //   yazı: MÖ 323
  plan('P007', yt('P007'), { over: ytYazi('P007') });
  // P012 · geniş · B06 · Pnyx'te toplanan halk, kalkanlar dağıtılır (savaş hazırlığı)
  //   B06@savaşa: kalkanlar kalkar
  plan('P012', yt('P012'), { over: ytYazi('P012') });
  // P014 · yakın · B08 · Rahip (uzun asa, örtülü baş) mahkeme önünde bir tablete suçlamayı kazır
  //   B08@suçluyor: kalem son çizgiyi çeker
  plan('P014', yt('P014'), { over: ytYazi('P014') });
})();

// SARAY seti, SAHİP-2: P018, P019, P020, P021, P022. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P018 · geniş · C02 · Tekneyle Ege kıyısına varış; Hermias sarayın basamaklarında karşılar
  //   C02@Hermias: Hermias kollarını açmaz, elini uzatır
  plan('P018', yt('P018'), { over: ytYazi('P018') });
  // P019 · yakın · C03 · Hermias'ın yüzü (¾); geçmişi gölge olarak duvarda: tezgâhta para sayan bir köle
  //   C03@kölesiydi: gölge belirir
  //   C03@yerine: gölge tahta oturan siluete döner
  plan('P019', yt('P019'), { over: ytYazi('P019') });
  // P020 · orta · C04 · Bahçede Aristoteles ve genç bir kadın; iki el, bir çelenk
  //   C04@evlendi: çelenk kadının saçına konur
  plan('P020', yt('P020'), { over: ytYazi('P020') });
  // P021 · ters açı · C05 · Makedon sarayı: genç İskender rulo başında, Aristoteles yanında ayakta
  //   C05@İskender: İskender başını kaldırır
  plan('P021', yt('P021'), { over: ytYazi('P021') });
  // P022 · geniş · C06 · Ulak; Atarneus'ta boş taht, rüzgârda perde
  //   C06@öldürülmüştü: tahtın gölgesi uzar
  plan('P022', yt('P022'), { over: ytYazi('P022') });
})();

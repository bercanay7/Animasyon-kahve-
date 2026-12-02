// SON seti, SAHİP-3: P098, P099, P100. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P098 · orta · F17 · Beyaz zemin: yaşlı, değnekli bir filozof (Epiktetos) küçük bir kitapçığı kapatır; arkada boş kâse
  //   F17@Kriton: kâse belirir
  //   F17@veremezler: kitapçık kapanır
  plan('P098', yt('P098'), { over: ytYazi('P098') });
  // P099 · geniş · F18 · Bitiş ekranı: beyaz zemin, sağ üstte boş alanlar; sol altta küçük kâse ve rulo
  //   F18@ekranda: alanlar açılır
  plan('P099', yt('P099'), { over: ytYazi('P099') });
  // P100 · ayrıntı · F19 · Boş rulo; kalem havada (izleyiciye soru)
  //   F19@taşıyacak: kalem ruloya yaklaşır, değmez
  plan('P100', yt('P100'), { over: ytYazi('P100') });
})();

// POLITIKA seti, SAHİP-1: P002, P015. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1politika_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P002 · yakın · A01@köleliği · Başka bir rulo: Politika'nın sütunları, aynı el
  //   A01@sayıyordu: rulo kapanır
  plan('P002', yt('P002'), { over: ytYazi('P002') });
  // P015 · ayrıntı · B09 · Tablette bir dize: şiirin ilk sözcüğü ΑΡΕΤΑ, kırmızı işaretli
  //   B09@kendi: kamera dizenin üstünde Aristoteles'in adına kayar
  plan('P015', yt('P015'), { over: ytYazi('P015') });
})();

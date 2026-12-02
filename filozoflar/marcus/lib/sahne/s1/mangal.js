// MANGAL seti, SAHİP-1: P004, P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1mangal_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P004 · ayrıntı · A03@mektuplarını-0.3 · Mangal (kapı E): mühürlü demet korların üstünde
  //   A03@okumadan: duman yükselir
  //   A03@yok: alev tutuşur
  plan('P004', yt('P004'), { over: ytYazi('P004') });
  // P005 · yakın · A04 · Alev demeti sarar; mühürler (kırmızı balmumu yok: koyu kordon düğümleri) kararır
  //   A04@Adlarını: kordon düğümü alevde kararır, açılmaz
  //   A04@istemeyecek: kamera alevden yukarı kalkar, duman
  plan('P005', yt('P005'), { over: ytYazi('P005') });
})();

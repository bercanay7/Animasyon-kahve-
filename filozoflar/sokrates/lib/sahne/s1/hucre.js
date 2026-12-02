// HUCRE seti, SAHİP-1: P004. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1hucre_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P004 · yakın · A04 · Sokrates profil (kel, kırçıl sakal), elleri boş ve açık önünde; yazı yok
  //   A04@kitap: boş eller hafifçe açılır
  plan('P004', yt('P004'), { over: ytYazi('P004') });
})();

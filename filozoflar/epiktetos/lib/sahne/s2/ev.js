// EV seti, SAHİP-2: P048, P051. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2ev_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P048 · orta · F07 · Gece Epiktetos'un evi: ev tanrılarının nişinin yanında demir kandil; pencerede gölge; kandil yok olur
  //   F07@çalınıyor: pencerede gölge, kandil kaybolur
  //   F07@toprak: Epiktetos toprak kandili yerine koyar
  plan('P048', yt('P048'), { over: ytYazi('P048') });
  // P051 · orta · F10 · Epiktetos evinde yalnız; sonra kucağında kundak bebek, yanında bir kadın (dadı)
  //   F10@yalnız: kandil yanında oturur
  //   F10@bebeği#1: bebeği alır, kucağında tutar (profil, sakallı)
  plan('P051', yt('P051'), { over: ytYazi('P051') });
})();

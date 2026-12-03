// LEKYTHOS seti, SAHİP-2: P030. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2lekythos_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P030 · yakın · D02 · Lekythos: Sokrates'in eli kâseyi alır (Sokrates bölümündeki C planının aynası)
  //   D02@kaldı: el kâseyi kavrar
  //   D02@içti: kâse kadrajdan çıkar
  plan('P030', yt('P030'), { over: ytYazi('P030') });
})();

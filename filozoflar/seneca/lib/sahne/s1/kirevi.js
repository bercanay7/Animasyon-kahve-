// KIREVI seti, SAHİP-1: P002, P004. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1kirevi_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P002 · geniş · A02 · Sıva yırtığıyla geçiş: kır evi, akşam; pencerelerde ışık (kapı M0–M2)
  //   A02@zengin: kamera bahçe terasına kayar, bahçede sıra sıra masa
  //   A02@akşam: pencereler yanar
  // GERÇEK (kapı M0–M2): ilk SEN.WIPE_D (0,55) sn P001'den sıva maskesiyle zaman sıçraması (saydam karışım yok; geçiş çizimin içinde,
  //   bu yüzden tr 'cut'), sonra çerçeveli manzara panosu, kamera panonun içine iter, 'zengin'de pencereler sırayla yanar.
  //   Eksik: 'zengin'de bahçe terasındaki sıra sıra masalar (kapak B'nin vaadi) — SAHİP-1.
  plan('P002', (ctx, st) => SEN.villaFromClass(ctx, st.t, st.p, st.lt), { tr: { type: 'cut' } });
  // P004 · geniş · A03 · Meşaleli askerler yoldan eve yürür, evi sarar (kapı T1–T2)
  //   A03@sarıyor: askerler evin çevresine dağılır
  //   A03@öğrenci: uzakta Roma'nın ışıkları
  // GERÇEK (kapı T1–T2): alacakaranlık; 'Askerler'de altı asker meşaleyle yoldan gelir (walkScene, ayak kaymaz), 'sarıyor'da ikisi yana ayrılır.
  //   Eksik: 'öğrenci'de uzakta Roma'nın ışıkları; askerler küçük (kapı açık sorun 5) — SAHİP-1.
  plan('P004', (ctx, st) => SEN.villaSoldiers(ctx, st.t, st.p));
})();

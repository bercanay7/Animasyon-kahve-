// DERSLIK seti, SAHİP-1: P001, P009, P013, P014. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1derslik_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P001 · orta · A01-0.4 · İlk kare: oturan Seneca, eli önünde duran çocuğun omzunda (kapak A'nın kompozisyonu, yazısız); duvarda çocuğun gölgesi
  //   A01@öğrenci: çocuk adım atıp öğretmenin önüne gelir
  //   A01@Neron: gölge büyür, defne tacı belirir, kolları yanda (kapı K4)
  // GERÇEK (kapı K, tur 3): SEN.classroom + SEN.kPose ('yaşında' el omza, 'çocuk' baş kalkar, 'Neron' gölge büyür + defne, kollar yanda).
  //   Eksik: 'öğrenci'de çocuğun adımı (yürüyen figür: walk.js / araclar/hareket ile; ayak kaymasın) — SAHİP-1.
  plan('P001', (ctx, st) => SEN.classroom(ctx, st.t, st.p, SEN.kPose(st.t)));
  // P009 · orta · A08 · İlk karenin dönüşü: hoca ve çocuk; gölge duvarda
  //   A08@bırakamadı: Seneca elini çocuğun omzundan çeker; gölge kalır
  // GERÇEK (kapı K'nin dönüşü): gölge zaten büyük ve taçlı; 'bırakamadı'da Seneca'nın eli omuzdan çekilir, gölge kalır. Kamera yavaşça geri çekilir.
  plan('P009', (ctx, st) => {
    const tB = PE('P009', 0), k = { hand: 1 - ramp(st.t, tB - .1, tB + .9, E.io2), look: 1, grow: 1, wreath: 1 };
    SEN.classroom(ctx, st.t, st.p, k, { cam: [1040, 1010, 530, 560, 1.06, 1.0] });
  });
  // P013 · geniş · B04 · Saray dersliği: fresk duvar, boş sandalye ve küçük tabure
  //   B04@ne: kapıdan çocuk girer
  plan('P013', yt('P013'), { over: ytYazi('P013') });
  // P014 · orta · B05 · Seneca konuşur, çocuk dinler, sonra aynı jestle tekrarlar (söz sanatı)
  //   B05@söz: çocuk elini kaldırır, bükük kol, hatip jesti
  plan('P014', yt('P014'), { over: ytYazi('P014') });
})();

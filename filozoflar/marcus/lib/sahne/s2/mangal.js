// MANGAL seti, SAHİP-2: P045, P048, P049. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2mangal_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P045 · ayrıntı · E06 · Mangal: yazılar ateşe gider (Dio: yok etti; görüntü yakmaz: demet korlara bırakılır, karartılır)
  //   E06@okumuyor: el demetin üstünde durur, açmaz
  //   E06@yok: demet korlara bırakılır
  plan('P045', yt('P045'), { over: ytYazi('P045') });
  // P048 · yakın · E09 · Ammianus'un anlatısı: mühürlü demet açılmadan alevde (kapak B'nin karesi)
  //   E09@mühürlü: demet yakın
  //   E09@yaktırdı: alev demeti sarar
  //   yazı: künye: Ammianus Marcellinus XXI.16.11
  plan('P048', yt('P048'), { over: ytYazi('P048') });
  // P049 · ayrıntı · E10 · Kor ve kül; duman yükselir, boş mangal
  //   E10@bilmiyoruz: alev söner
  //   E10@bilmiyor: son duman kıvrılır
  plan('P049', yt('P049'), { over: ytYazi('P049') });
})();

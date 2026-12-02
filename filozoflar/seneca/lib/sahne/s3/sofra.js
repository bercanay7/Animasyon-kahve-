// SOFRA seti, SAHİP-3: P047, P048, P049, P050, P051, P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3sofra_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P047 · geniş · F04 · Kır evi gece: subay kapıda soru sorar; Seneca sedirde (kapı U1)
  //   F04@soru: subay içeri adım atar
  //   F04@açık: Seneca başını dik tutar
  // GERÇEK (kapı U1, geniş): gece; 'subay'da kapı açılır, subay kapıda; dost 1 kapıya döner; 'açık'ta Seneca başını dik tutar.
  //   Eksik: 'soru'da subayın içeri adımı (walk.js ile) — SAHİP-3.
  plan('P047', (ctx, st) => {
    const tS = Wd('F04', 'subay'), tA = PE('P047', 1), dr = ramp(st.t, tS - .3, tS + .6, E.io2);
    SEN.dinnerOrder(ctx, st.t, st.p, { door: dr, tablet: false, turn: dr > .5, sUp: .12 * ramp(st.t, tA - .1, tA + .7, E.io2), cam: [1000, 1030, 560, 570, .9, .94] });
  });
  // P048 · orta · F05 · Yüzbaşı emri bildirir (kapı U2)
  //   F05@ölecek: yüzbaşı tableti uzatır
  //   F05@eliyle: yüzbaşı geri çekilir, kapıda kalır
  // GERÇEK (kapı U2, orta): kapı açık; 'ölecek'te yüzbaşı katlanmış tableti (emir) uzatır (omuz altı, selam değil), dostların başı düşer;
  //   'eliyle'de kolu geri çekilir, kapıda kalır. Herkesin ağzı düz.
  plan('P048', (ctx, st) => {
    const tO = PE('P048', 0), tE = PE('P048', 1);
    SEN.dinnerOrder(ctx, st.t, st.p, { door: 1, give: ramp(st.t, tO - .1, tO + .7, E.io2) * (1 - ramp(st.t, tE, tE + .8, E.io2)), drop: ramp(st.t, tO - .2, tO + .8, E.io2), sUp: .12 });
  });
  // P049 · yakın · F06 · Seneca sakin, dostlar ağlar
  //   F06@öğütleri: Seneca elini dostunun omzuna koyar
  //   F06@hazırlık: dost başını kaldırır
  plan('P049', yt('P049'), { over: ytYazi('P049') });
  // P050 · ters açı · F07 · Dostların yüzleri; ön planda Seneca'nın omzu
  //   F07@hocasını: kandil alevi eğilir
  plan('P050', yt('P050'), { over: ytYazi('P050') });
  // P051 · orta · F08 · Seneca Paulina'ya sarılır (oturur hâlde)
  //   F08@erdemle: Paulina'nın başı onun omzunda
  plan('P051', yt('P051'), { over: ytYazi('P051') });
  // P052 · yakın · F09 · Paulina'nın profili; başını kaldırır
  //   F09@ölecek: gözler Seneca'ya
  //   F09@çıkmıyor: Seneca başını eğer
  plan('P052', yt('P052'), { over: ytYazi('P052') });
})();

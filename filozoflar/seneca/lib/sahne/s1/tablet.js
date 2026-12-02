// TABLET seti, SAHİP-1: P005, P008, P011, P019, P020, P024. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1tablet_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P005 · ayrıntı · A04 · Seneca'nın eli boş tablete uzanır; bir başka el tabletleri geri çeker
  //   A04@istiyor: el uzanır
  //   A04@Vermiyorlar: tabletler kadrajdan çekilir
  //   yazı: künye: Tacitus, Annales XV.62
  // GERÇEK (kapı Y'den): boş tablet (iki kanat boş); 'istiyor'da kalemli el uzanır, 'Vermiyorlar'da tablet kadrajdan çekilir, el boşlukta kalır.
  //   Eksik: tableti çeken "bir başka el" (şimdi tablet kendisi kayıyor) — SAHİP-1.
  plan('P005', (ctx, st) => {
    const tI = PE('P005', 0), tV = PE('P005', 1);
    SEN.tablet(ctx, st.t, st.p, { reach: ramp(st.t, tI - .2, tI + 1.0, E.io2), slide: ramp(st.t, tV - .05, tV + .9, E.lin), left: [], cam: 'kanat', z: [1.75, 1.85] });
  }, { over: (ctx, st) => kunye(ctx, 'Tacitus, Annales XV.62', st.lt, st.d) });
  // P008 · ayrıntı · A07 · Kalem mumda bir satır kazır: SCRIBERE…
  //   A07@kalemine: kalem mumu keser
  //   A07@zorbanın: satırın üstüne bir gölge düşer
  // GERÇEK (kapı Y'den): 'kalemine'de kalem mumu keser, ilk satır SCRIBERE DE kazınır; 'zorbanın'da satırın üstüne sağdan bir gölge düşer.
  plan('P008', (ctx, st) => {
    const tK = PE('P008', 0), tZ = PE('P008', 1);
    SEN.tablet(ctx, st.t, st.p, { times: [[tK, tZ - .15]], t0: st.at, cam: 'ilk', z: [2.15, 2.25], shade: ramp(st.t, tZ - .1, tZ + 1.0, E.io2) });
  });
  // P011 · yakın · B02 · Seneca kulübede yazar; rulo bir gemiye verilir
  //   B02@kitap: rulo mühürlenir
  //   B02@utanıp: rulo kandil alevine tutulur, kıvrılır
  plan('P011', yt('P011'), { over: ytYazi('P011') });
  // P019 · ayrıntı · C01 · Mumlu tablete başlık kazınır (kapı Y1–Y3)
  //   C01@Merhamet: DE CLEMENTIA kazınır
  // GERÇEK (kapı Y1–Y2): kalem gelir, 'yazıyor'dan SCRIBERE DE, 'Merhamet'te CLEMENTIA kazınır (De clementia I.1.1, kamu malı Latince).
  plan('P019', (ctx, st) => SEN.tablet(ctx, st.t, st.p, { t0: st.at }));
  // P020 · yakın · C02 · Tabletin yüzeyi ayna gibi parlar; içinde genç imparatorun profili
  //   C02@ayna: mumun yüzeyi parlar, yüz belirir
  //   yazı: künye: Seneca, De Clementia I.1
  // GERÇEK (kapı Y2–Y3, daha geniş kadraj: yakın): 'İlk cümlesi'nde kamera ilk satıra kayar; NERO CAESAR … SPECVLI VICE; 'ayna'da mum parlar.
  //   Eksik: mumun içinde genç imparatorun profili (yansıma) — SAHİP-1.
  plan('P020', (ctx, st) => {
    const tA = PE('P020', 0);
    SEN.tablet(ctx, st.t, st.p, { z: [1.45, 1.52], shine: ramp(st.t, tA - .1, Se('C02') + .5, E.io2) });
  }, { over: (ctx, st) => kunye(ctx, 'Seneca, De clementia I.1.1', st.lt, st.d) });
  // P024 · yakın · C06 · Senatoya giden mektup: kalem hızlı yazar, mühür basılır
  //   C06@mektup: mühür mumda
  //   C06@talihiymiş: mektup katlanır
  plan('P024', yt('P024'), { over: ytYazi('P024') });
})();

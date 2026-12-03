// POLITIKA seti, SAHİP-1: P002, P015. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js).
'use strict';
(() => {
  const GL = (s, h, ls = .22) => [...s].reduce((a, c) => a + ((DIP[c] || DIP[' '])[0] + ls) * h, 0) - ls * h; // dipinto satır genişliği

  // ══════════ P002 · yakın · A01@köleliği · Başka bir rulo: Politika'nın sütunları, aynı el ══════════
  //   plan başından: kamera sütunların üstünden yavaş kayar
  //   A01@sayıyordu: rulo kapanır (sağ silindir sola sarılır)
  // Yazı: Politika I.4-5, 1254a10-15 (kaynak/aristoteles_politika_I_1253b-1255b_grc.txt satır 21-23), aksansız büyük harf, bitişik (scriptio continua).
  //   μόνον ἄλλου ἐστὶ μόριον … ἀλλὰ καὶ ὅλως ἐκείνου. τίς μὲν οὖν ἡ φύσις τοῦ δούλου … ὁ γὰρ μὴ αὑτοῦ φύσει ἀλλʼ ἄλλου ἄνθρωπος ὤν, οὗτος φύσει δοῦλός ἐστιν, ἄλλου δʼ ἐστὶν ἄνθρωπος ὃς ἂν κτῆμα ᾖ ἄνθρωπος ὤν
  const POL = 'ΜΟΝΟΝΑΛΛΟΥΕΣΤΙΜΟΡΙΟΝΑΛΛΑΚΑΙΑΠΛΩΣΑΛΛΟΥΟΜΟΙΩΣΔΕΚΑΙΤΟΚΤΗΜΑΔΙΟΟΜΕΝΔΕΣΠΟΤΗΣΤΟΥΔΟΥΛΟΥΔΕΣΠΟΤΗΣΜΟΝΟΝΕΚΕΙΝΟΥΔΟΥΚΕΣΤΙΝΟΔΕΔΟΥΛΟΣΟΥΜΟΝΟΝΔΕΣΠΟΤΟΥΔΟΥΛΟΣΕΣΤΙΝΑΛΛΑΚΑΙΟΛΩΣΕΚΕΙΝΟΥ' +
    'ΤΙΣΜΕΝΟΥΝΗΦΥΣΙΣΤΟΥΔΟΥΛΟΥΚΑΙΤΙΣΗΔΥΝΑΜΙΣΕΚΤΟΥΤΩΝΔΗΛΟΝΟΓΑΡΜΗΑΥΤΟΥΦΥΣΕΙΑΛΛΑΛΛΟΥΑΝΘΡΩΠΟΣΩΝΟΥΤΟΣΦΥΣΕΙΔΟΥΛΟΣΕΣΤΙΝΑΛΛΟΥΔΕΣΤΙΝΑΝΘΡΩΠΟΣΟΣΑΝΚΤΗΜΑΗΑΝΘΡΩΠΟΣΩΝ';
  const POL_L = []; for (let i = 0; i < POL.length; i += 11) POL_L.push(POL.slice(i, i + 11));
  const R2 = { x: 330, y: 500, h: 360, W: 1640, colW: 330, gap: 70, lh: 44, th: 26 };
  plan('P002', (ctx, st) => {
    const t = st.t, tS = PE('P002', 0);
    const shut = ramp(t, tS - .05, tS + .85, E.io2), open = lerp(1, .06, shut);
    S1.camK(ctx, [[st.at, 1010, 520, 1.0], [tS, 900, 524, 1.03], [st.end, 760, 530, 1.06]], t);
    // zemin: kapakla aynı açık pişmiş toprak (tek odak yaprak)
    ctx.fillStyle = '#B88B62'; ctx.fillRect(-400, -400, 2800, 1900);
    const g = ctx.createRadialGradient(1000, 520, 0, 1000, 520, 1300); g.addColorStop(0, '#E6CFA6'); g.addColorStop(.5, '#D5B389'); g.addColorStop(1, '#B4875E');
    ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1900);
    const w = R2.W * open, x0 = R2.x, h = R2.h;
    // yaprak
    ctx.save(); ctx.translate(x0, R2.y);
    const top = [], bot = []; for (let i = 0; i <= 18; i++) { const u = i / 18, x = u * w; top.push([x, -h / 2 + Math.sin(u * 5.2) * 4]); bot.push([x, h / 2 + Math.sin(u * 4.4 + 1) * 5]); }
    ctx.beginPath(); ctx.moveTo(...top[0]); for (const q of top) ctx.lineTo(...q); for (const q of bot.slice().reverse()) ctx.lineTo(...q); ctx.closePath();
    const gg = ctx.createLinearGradient(0, -h / 2, 0, h / 2); gg.addColorStop(0, '#F8EDCF'); gg.addColorStop(1, SK.papyrus); ctx.fillStyle = gg; ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.stroke();
    ctx.save(); ctx.beginPath(); ctx.rect(40, -h / 2, Math.max(0, w - 46), h); ctx.clip();
    ctx.strokeStyle = 'rgba(160,130,80,.16)'; ctx.lineWidth = 1.2; for (let k = 0; k < 10; k++) { const y = -h / 2 + 18 + k * (h - 36) / 9; ctx.beginPath(); ctx.moveTo(30, y); ctx.lineTo(R2.W, y + 2); ctx.stroke(); }
    // sütunlar: 7 satırlık bloklar, soldan sağa
    POL_L.forEach((s, i) => { const c = Math.floor(i / 7), r = i % 7; dipinto(ctx, s, 74 + c * (R2.colW + R2.gap), -h / 2 + 48 + r * R2.lh, R2.th, { col: 'rgba(58,36,22,.82)', align: 'left', w: .1, seed: 20 + i }); });
    ctx.restore(); ctx.restore();
    // sağ silindir (yaprağın ucunda; kapanırken sola sarılır, dönüşü çizgilerle)
    S1.roller(ctx, x0 + w + 8, R2.y, h, { w: 62 });
    { ctx.save(); ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 2; const ph = (t * 3.1) % 1; for (let k = 0; k < 3; k++) { const yy = R2.y - h / 2 + ((k / 3 + ph * shut) % 1) * h; ctx.beginPath(); ctx.moveTo(x0 + w - 20, yy); ctx.lineTo(x0 + w + 36, yy); ctx.stroke(); } ctx.restore(); }
    // sol silindir + kuryenin eli (P001'deki aynı el: avuç silindirin arkasında, dört parmak önünde)
    S1.roller(ctx, x0 - 5, R2.y, h, { w: 70 });
    S1.hand(ctx, x0 + 14, R2.y + 46, -.02, 1.75);
  }, { mb: 4 });

  // ══════════ P015 · ayrıntı · B09 · Tablette bir dize: şiirin ilk sözcüğü ΑΡΕΤΑ, kırmızı işaretli ══════════
  //   plan başından: ΑΡΕΤΑ'nın altına kırmızı işaret çekilir, kamera dizenin üstünde yavaş kayar
  //   B09@kendi: kamera dizenin üstünden aşağıdaki ada (ΑΡΙΣΤΟΤΕΛΟΥΣ) kayar
  // Dize: DL V.7 (kaynak/diogenes_laertios_V_1-35_grc.txt satır 33-35; Athenaios XV 696b ile aynı): ἀρετά, πολύμοχθε γένει βροτείῳ, / θήραμα κάλλιστον βίῳ, / σᾶς πέρι, παρθένε, μορφᾶς
  // Ad: Athenaios XV 696a (kaynak/athenaios_XV_696a-697b_grc.txt satır 6): Ἀριστοτέλους ("Aristoteles'in"). Aksansız büyük harf (iota subscriptum düşer).
  const V15 = ['ΠΟΛΥΜΟΧΘΕ', 'ΓΕΝΕΙΒΡΟΤΕΙΩ', 'ΘΗΡΑΜΑΚΑΛΛΙΣΤΟΝΒΙΩ', 'ΣΑΣΠΕΡΙΠΑΡΘΕΝΕΜΟΡΦΑΣ'], AD15 = 'ΑΡΙΣΤΟΤΕΛΟΥΣ';
  const T15 = { x0: 300, x1: 1660, y0: 170, y1: 1060, lx: 400, ly: [320, 420, 520, 620], adY: 930, th: 58 };
  plan('P015', (ctx, st) => {
    const t = st.t, tK = PE('P015', 0);
    S1.camK(ctx, [[st.at, 860, 420, 1.28], [tK - .1, 1010, 440, 1.3], [tK + 1.0, 960, 830, 1.34], [st.end + .4, 990, 836, 1.36]], t);
    ctx.fillStyle = '#B88B62'; ctx.fillRect(-400, -400, 2800, 2000);
    // tablet: ahşap çerçeve, koyu mum; harfler mumda açık kazıma
    ctx.fillStyle = '#9A6438'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 4;
    ctx.fillRect(T15.x0, T15.y0, T15.x1 - T15.x0, T15.y1 - T15.y0); ctx.strokeRect(T15.x0, T15.y0, T15.x1 - T15.x0, T15.y1 - T15.y0);
    ctx.fillStyle = '#4A2E1C'; ctx.fillRect(T15.x0 + 34, T15.y0 + 30, T15.x1 - T15.x0 - 68, T15.y1 - T15.y0 - 60);
    ctx.strokeStyle = 'rgba(120,80,50,.35)'; ctx.lineWidth = 2; for (let k = 0; k < 9; k++) { const y = T15.y0 + 70 + k * 100; ctx.beginPath(); ctx.moveTo(T15.x0 + 50, y + 8 * Math.sin(k)); ctx.lineTo(T15.x1 - 50, y - 6 * Math.cos(k)); ctx.stroke(); } // mumda ince sıyrıklar
    const cr = 'rgba(226,190,140,.92)', red = '#C8382A', h = T15.th;
    // ΑΡΕΤΑ kırmızı; dizenin geri kalanı açık kazıma
    const wA = GL('ΑΡΕΤΑ', h);
    dipinto(ctx, 'ΑΡΕΤΑ', T15.lx, T15.ly[0], h, { col: red, align: 'left', w: .12, seed: 51 });
    dipinto(ctx, V15[0], T15.lx + wA + .22 * h + 26, T15.ly[0], h, { col: cr, align: 'left', w: .1, seed: 52 });
    for (let i = 1; i < 4; i++) dipinto(ctx, V15[i], T15.lx, T15.ly[i], h, { col: cr, align: 'left', w: .1, seed: 52 + i });
    // kırmızı işaret: ΑΡΕΤΑ'nın altına fırça çizgisi (plan başında çekilir)
    const u = ramp(t, st.at + .1, st.at + .9, E.io2);
    if (u > 0) { ctx.save(); ctx.strokeStyle = red; ctx.lineCap = 'round'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(T15.lx - 6, T15.ly[0] + h * .7); ctx.quadraticCurveTo(T15.lx + wA * .5, T15.ly[0] + h * .78, T15.lx - 6 + (wA + 12) * u, T15.ly[0] + h * .68); ctx.stroke(); ctx.restore(); }
    // ayraç ve ad (dizenin altında; ilk karede kadraj dışında, 'kendi'de görünür)
    ctx.strokeStyle = 'rgba(226,190,140,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(T15.lx, T15.adY - 100); ctx.lineTo(T15.lx + 520, T15.adY - 104); ctx.stroke();
    const ad = ramp(t, tK - .2, tK + .9, E.io2);
    dipinto(ctx, AD15, T15.lx + 40, T15.adY - h / 2, h * 1.05, { col: cr, align: 'left', w: .11, seed: 59 });
    // 'kendi': adın üstünden soluk bir ışık geçer (göz ada gider; kırmızı değil, krem)
    if (ad > 0 && ad < 1) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const gx = T15.lx + 40 + GL(AD15, h * 1.05) * ad; const lg = ctx.createLinearGradient(gx - 160, 0, gx + 160, 0); lg.addColorStop(0, 'rgba(255,240,210,0)'); lg.addColorStop(.5, 'rgba(255,240,210,.8)'); lg.addColorStop(1, 'rgba(255,240,210,0)'); ctx.fillStyle = lg; ctx.fillRect(gx - 160, T15.adY - h * 1.2, 320, h * 1.4); ctx.restore(); }
  }, { mb: 4 });
})();

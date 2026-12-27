// La Mancha değirmeni: kıvrılmış kâğıt gövde, koyu külah, tepede küçük pencereler, dört kafes kanat (kolun iki yanı eşit).
// Filmde dev çizilmez: "dev" görünen her şey bu parçadır.
let DG = null;
function degirmenKur() {
  const r = tohum(33);
  const govde = donelKabuk([[1.95, 0], [1.93, .5], [1.78, 5.2], [1.80, 5.32]], { n: 48, tw: 2048, th: 1024, renk: '#efe6d2', sizma: .10, doku: .5, boya(c, w, h) {
    // sıva: yama yama kâğıt
    for (let i = 0; i < 46; i++) { const x = r() * w, y = r() * h, a = 90 + r() * 260, b = 60 + r() * 150; c.save(); c.translate(x, y); c.rotate((r() - .5) * .5); c.shadowColor = 'rgba(60,40,20,.28)'; c.shadowBlur = 7; c.shadowOffsetY = 3; c.fillStyle = ['#f3ebd9', '#eadfc7', '#f6f0e1', '#e4d6ba'][r() * 4 | 0]; c.beginPath(); for (let k = 0; k < 9; k++) { const t = k / 9 * 6.28, q = .78 + r() * .3; c.lineTo(Math.cos(t) * a * q / 2, Math.sin(t) * b * q / 2); } c.closePath(); c.fill(); c.restore(); }
    // etek: mavi çivit şerit
    c.fillStyle = '#3e6a94'; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w; x += 24) c.lineTo(x, h - 74 - r() * 7); c.lineTo(w, h); c.fill(); c.fillStyle = 'rgba(255,255,255,.12)'; c.fillRect(0, h - 80, w, 5);
    // kapı (ön yüz = orta) 
    const kx = w * .5, pp = (x, y, a, b, rk) => { c.save(); c.shadowColor = 'rgba(30,15,5,.6)'; c.shadowBlur = 10; c.shadowOffsetY = 4; c.fillStyle = rk; c.fillRect(x - a / 2, y - b, a, b); c.restore(); };
    pp(kx, h - 6, 250, 330, '#d9c7a4'); pp(kx, h - 6, 200, 300, '#6b3f24'); c.strokeStyle = 'rgba(30,14,6,.6)'; c.lineWidth = 5; for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(kx + i * 40, h - 304); c.lineTo(kx + i * 40, h - 6); c.stroke(); } c.fillStyle = '#d8a24a'; c.beginPath(); c.arc(kx + 70, h - 150, 9, 0, 7); c.fill(); } });
  // tepe pencereleri: karanlık oyuk + pervaz; ayrı parça (içeriden ışık verilebilir)
  const pen = karton(Y().kutu(-.24, -.27, .48, .54, .05).kutu(-.155, -.185, .31, .37, .03), { kalin: .07, renk: '#5b3820' });
  const oyuk = karton(Y().kutu(-.165, -.195, .33, .39), { kalin: .01, renk: '#120b07', doku: .1, sizma: 0 });
  const kulah = donelKabuk([[2.18, 5.18], [2.12, 5.26], [.10, 7.35], [.0, 7.40]], { n: 48, tw: 2048, th: 768, renk: '#6a4327', sizma: .06, doku: .5, boya(c, w, h) { // saman yerine şerit kâğıt
    for (let j = 0; j < 9; j++) { const y = h - j * h / 9; for (let i = 0; i < 64; i++) { const x = i * w / 64 + (j % 2) * w / 128; c.save(); c.shadowColor = 'rgba(15,6,2,.55)'; c.shadowBlur = 8; c.shadowOffsetY = 4; c.fillStyle = ['#7a4f2e', '#6b4226', '#5c3820', '#85583a'][(hash(i * 7 + j * 13) * 4) | 0]; c.fillRect(x + 1, y - h / 9 - 18, w / 64 - 2, h / 9 + 12); c.restore(); } } } });
  // kanat: orta kol, iki yanı eşit kafes, üstünde krem bez
  const L = 5.0, G = .54, kn = Y().m(-.10, 0).l(.10, 0).l(.075, .95).l(G, .95).l(G, L).l(-G, L).l(-G, .95).l(-.075, .95);
  const br = 9; for (let i = 0; i < br; i++) for (const s of [-1, 1]) { const y0 = .95 + (L - .95) / br * i + .07, y1 = .95 + (L - .95) / br * (i + 1) - .05, a = .10, b = G - .07; if (!((i * 5 + (s > 0 ? 2 : 0)) % 9 === 0)) continue; kn.m(s * a, y0).l(s * b, y0).l(s * b, y1).l(s * a, y1); }
  const kanat = karton(kn, { kalin: .035, renk: '#efe2c4', sizma: .13, px: 190, boya(c) { for (let i = 0; i < br; i++) for (const s of [-1, 1]) { const y0 = .95 + (L - .95) / br * i, dy = (L - .95) / br; c.fillStyle = ['#f2e7cd', '#eadbb8', '#f6eeda'][(hash(i * 3 + s) * 3) | 0]; c.fillRect(s > 0 ? .02 : -G, y0, G, dy); }
    const td = (x, y, w, h, r = '#6f4526') => kat(c, Y().kutu(x, y, w, h), r, { g: .03, k: .5, kenar: .18 }); for (let i = 0; i <= br; i++) td(-G, .95 + (L - .95) / br * i - .035, G * 2, .07); td(-G, .92, .075, L - .92); td(G - .075, .92, .075, L - .92); td(-.10, 0, .20, L, '#54321b'); } });
  const bezk = karton(Y().kutu(-G + .03, .98, G * 2 - .06, L - 1.01), { kalin: .008, renk: '#eadcbc', sizma: .10, px: 60 });
  const gobek = donelKabuk([[.30, 0], [.30, .32], [.16, .44], [0, .46]], { n: 20, renk: '#4a2c18' });
  const kuyruk = karton(Y().m(-.09, 0).l(.09, 0).l(.07, 7.6).l(-.07, 7.6), { kalin: .14, renk: '#5b3820' });
  DG = { govde, pen, oyuk, kulah, kanat, gobek, kuyruk, bezk };
}
// a: kanat açısı (0 = çapraz duruş), yon: değirmenin yüzü, isik: pencerelerin içi
function degirmen(x, y, z, { olc = 1, yon = 0, a = 0, isik = 0, harf = 0, yik = 0, kanatOlc = 1, egik = 0, bez = null, sars = 0, dolu = 0 } = {}) {
  const T = M.zincir(M.yer(x, y, z), M.dy(yon), M.dx(yik), M.olcek(olc)), c = Motor.ciz, mr = [x, y + 3 * olc, z]; const h = { harf };
  c(DG.govde, T, h); c(DG.kulah, M.carp(T, M.zincir(M.yer(0, 5.2, 0), M.dz(egik), M.yer(0, -5.2, 0))), h);
  for (const s of [-1, 1]) { const q = s * .27, R = 1.815, W = M.zincir(T, M.dy(q), M.yer(0, 4.08, R), M.olcek(1.12)); c(DG.oyuk, W, { isir: isik, tint: isik ? [1, .62, .25] : renk('#120b07') }); c(DG.pen, M.carp(W, M.yer(0, 0, .02))); }
  const G = M.zincir(T, M.yer(0, 5.72, 1.62), M.dx(-.10)); c(DG.gobek, M.carp(G, M.dx(Math.PI / 2)));
  for (let i = 0; i < 4; i++) { const K = M.zincir(G, M.yer(0, 0, .24 + i * .012), M.dz(a + Math.PI / 4 + i * Math.PI / 2), M.olcek(kanatOlc, kanatOlc, 1), M.yer(0, .1, 0)), b = bez === null ? 1 : bez / .13, s = bez === null ? h : { harf, sizma: bez, tint: [kar(.22, 1, b), kar(.20, 1, b), kar(.18, 1, b)] }; c(DG.kanat, K, s); if (dolu) c(DG.bezk, M.carp(K, M.yer(0, 0, -.012)), s); } // dolu: bezin yırtığı yok, karşı ışıkta kol gibi okunur
  c(DG.kuyruk, M.zincir(T, M.yer(0, 0, -6.2), M.dx(.80)));
}

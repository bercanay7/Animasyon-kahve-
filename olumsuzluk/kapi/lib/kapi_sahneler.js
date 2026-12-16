// kapi_sahneler.js (Ölümsüzlük K3): sessiz film üslup kapısı. ?v=G|O|Y|A|K|S  (S = 15 sn salyangoz klibi)
// Ton resmi gri değerle (1 kâğıt, 0 mürekkep); tek renk kehribar (G.kirmizi → rgb(205,128,38)): mum, lamba, yanan parşömen, salyangoz izi.
// Planlar: G manzara (B01 Prag sarayı), O orta (Ö13 ekme: avukat bürosu, dört erkek + Elina), Y yakın (D05 saç tarama),
// A ayrıntı (G11 parşömen mumda), K ara yazı kartı (E06), S hareket (A01–A02 salyangoz, 15 sn).
'use strict';
const TAU = Math.PI * 2;
const QV = new URLSearchParams(location.search).get('v') || 'G';

function uzuv(G, p0, p1, w0, w1) { const dx = p1[0] - p0[0], dy = p1[1] - p0[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  const pts = [[p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2], [p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2], [p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2], [p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2]];
  let A = 0; for (let i = 0; i < 4; i++) { const a = pts[i], b = pts[(i + 1) % 4]; A += a[0] * b[1] - b[0] * a[1]; }
  const P = new Path2D(); P.moveTo(...pts[0]); for (const q of pts.slice(1)) P.lineTo(...q); P.closePath();
  for (const [c, w] of [[p0, w0], [p1, w1]]) { P.moveTo(c[0] + w / 2, c[1]); P.ellipse(c[0], c[1], w / 2, w / 2, 0, 0, TAU, A < 0); }   // eklem dairesi çokgenle aynı yönde: sıfır sarım deliği olmasın
  return P; }

// 1920'ler kadını (Elina / Emilia Marty): kısa kesik saç, düz uzun elbise; yüz yok, kimlik siluetten
function elina(G, o) { const g = G.g, s = o.s, f = o.f || 1, X = o.x, Y = o.y, T = (x, y) => [X + x * s * f, Y + y * s];
  const govde = [];
  for (const d of [-1, 1]) govde.push(uzuv(G, T(d * .03, -.3), T(d * .035, -.02), .03 * s, .022 * s), G.ell(T(d * .035 + .02, -.008), .03 * s, .012 * s));   // bacaklar, ayakkabı
  govde.push(G.pathOf([[-.016, -.83], [.02, -.83], [.022, -.8], [-.018, -.8]].map(p => T(...p)), true, .5));
  const hc = T(.01, -.875); govde.push(G.ell(hc, .045 * s, .052 * s));
  govde.push(G.pathOf([[-.058, -.84], [-.055, -.905], [-.02, -.935], [.032, -.932], [.062, -.9], [.066, -.855], [.05, -.85], [.042, -.885], [0, -.9], [-.035, -.88], [-.042, -.84]].map(p => T(...p)), true, .7));   // kesik saç (bob)
  const sh = T(.055, -.79), kol = o.kol ?? -.6, el = [sh[0] + Math.sin(kol) * .14 * s * f, sh[1] + Math.cos(kol) * .14 * s], kol2 = o.kol2 ?? kol + .9, wr = [el[0] + Math.sin(kol2) * .13 * s * f, el[1] + Math.cos(kol2) * .13 * s];
  govde.push(uzuv(G, sh, el, .034 * s, .024 * s), uzuv(G, el, wr, .024 * s, .018 * s));
  const elbise = G.pathOf([[-.075, -.79], [-.02, -.812], [.03, -.812], [.08, -.79], [.08, -.62], [.075, -.45], [.1, -.42], [.12, -.3], [.1, -.27], [-.1, -.27], [-.115, -.3], [-.1, -.42], [-.075, -.45], [-.078, -.62]].map(p => T(...p)), true, .45);   // düz, düşük bel, diz altı
  g.fillStyle = G.gri(o.v ?? .1); for (const P of govde) g.fill(P);
  g.fillStyle = G.gri(o.elbise ?? .34); g.fill(elbise); g.strokeStyle = G.gri(.08); g.lineWidth = Math.max(2, s * .006); g.stroke(elbise);
  g.strokeStyle = G.gri(.12, .8); g.beginPath(); g.moveTo(...T(-.1, -.44)); g.lineTo(...T(.1, -.44)); g.stroke();   // düşük bel kuşağı
  return { hc, wr }; }
// 1922 erkeği: takım elbise silueti (boya.js figürü, şapkasız, pelerinsiz); yaşlı: eğik + baston
function adam(G, o) { const r = G.figur({ kind: 'erkek', sapka: false, pelerin: false, ...o });
  if (o.baston) { const g = G.g, p = r.UB(.12, -.42); g.strokeStyle = G.gri(.08); g.lineWidth = o.s * .012; g.beginPath(); g.moveTo(...p); g.lineTo(p[0] + o.s * .05 * (o.f || 1), o.y); g.stroke(); }
  return r; }

// ── G: Prag sarayı, 1600'lerin başı (B01). Nehir, tepe, saray bloğu, katedral kuleleri (haçsız sivri), tek kehribar pencere (kule) ──
function sahneG(G, st) { const g = G.g, t = st.t; G.kamera(720 + t * 4, 520, 1 + st.p * .06);
  G.gok(640, { ust: .42, alt: .8, isik: [1050, 420, 520, .95] });
  G.bulutlar(120, 420, { n: 4, seed: 3, drift: t * 9, govde: .5, isik: .86 });
  G.kiyi(-300, 1800, 700, 150, { v: .5, seed: 2, k: 3 });                                    // uzak tepeler
  const tepe = G.pathOf([[-300, 760], [100, 700], [380, 610], [700, 575], [1000, 590], [1300, 640], [1800, 720], [1800, 800], [-300, 800]], true, .5); g.fillStyle = G.gri(.22); g.fill(tepe);
  g.fillStyle = G.gri(.14); g.fillRect(300, 480, 760, 105); g.fill(G.polyP([[290, 482], [330, 445], [1030, 445], [1070, 482]]));   // saray: uzun blok, damlı
  for (let i = 0; i < 26; i++) { g.fillStyle = G.gri(.34, .8); g.fillRect(318 + i * 28, 505, 9, 15); g.fillRect(318 + i * 28, 545, 9, 15); }
  g.fillStyle = G.gri(.1);
  g.fillRect(600, 360, 330, 90); g.fill(G.polyP([[595, 362], [765, 270], [935, 362]]));        // katedral nefi, dik çatı
  for (let i = 0; i < 6; i++) { const x = 640 + i * 52; g.fill(G.polyP([[x - 12, 362], [x, 318], [x + 12, 362]])); }   // payandaların küçük sivrileri
  for (const x of [585, 640]) { g.fillRect(x - 20, 250, 40, 200); g.fill(G.polyP([[x - 22, 252], [x, 150], [x + 22, 252]])); for (const d of [-1, 1]) g.fill(G.polyP([[x + d * 20 - 6, 252], [x + d * 20, 222], [x + d * 20 + 6, 252]])); }   // batı kuleleri
  g.fillRect(845, 230, 70, 220); g.fill(G.ell([880, 226], 40, 26)); g.fill(G.ell([880, 196], 22, 18)); g.fill(G.polyP([[874, 182], [880, 150], [886, 182]]));   // ana kule: kademeli başlık
  const ku = [190, 600]; g.fillRect(ku[0] - 42, ku[1] - 190, 84, 190); g.fill(G.polyP([[ku[0] - 58, ku[1] - 186], [ku[0], ku[1] - 290], [ku[0] + 58, ku[1] - 186]]));   // yuvarlak zindan kulesi, konik çatı (hekimin kulesi)
  const pen = G.polyP([[ku[0] - 9, ku[1] - 140], [ku[0] + 9, ku[1] - 140], [ku[0] + 9, ku[1] - 112], [ku[0] - 9, ku[1] - 112]]); g.fillStyle = G.gri(.75); g.fill(pen); G.kirmizi(pen, clamp(.5 + st.lt * .1));
  G.deniz(800, 1200, { t, ufuk: .55, on: .2, n: 70, yansima: [ku[0], 26, .8] });
  return { look: { sepia: .24, strength: .34 } }; }

// ── O: avukat bürosu (Ö13: G'deki dört erkek ilk yarıda; I. perde sahne yönergesi capek:10: yüksek dosya rafı ve merdiven) ──
function sahneO(G, st) { const g = G.g, t = st.t; G.kamera(700 + st.p * 60, 560, 1.02);
  G.zemin(.62); g.fillStyle = G.gri(.5); g.fillRect(-200, 820, 1900, 400);
  g.fillStyle = G.gri(.3); g.fillRect(60, 80, 520, 760);                                     // dosya rafı
  for (let r = 0; r < 9; r++) for (let c = 0; c < 6; c++) { g.fillStyle = G.gri(.18 + ((r * 7 + c * 3) % 5) * .03); g.fillRect(78 + c * 84, 100 + r * 80, 70, 64); g.fillStyle = G.gri(.82); g.fillRect(100 + c * 84, 120 + r * 80, 24, 10); }
  g.strokeStyle = G.gri(.14); g.lineWidth = 10; g.beginPath(); g.moveTo(420, 840); g.lineTo(520, 180); g.moveTo(500, 840); g.lineTo(590, 180); g.stroke();
  g.lineWidth = 6; for (let i = 0; i < 9; i++) { const u = (i + .5) / 9, y = 840 - u * 660; g.beginPath(); g.moveTo(420 + u * 100, y); g.lineTo(500 + u * 90, y); g.stroke(); }
  adam(G, { x: 545, y: 560, s: 300, f: -1, kol: 'kaldir', t, v: .12 });                       // kâtip merdivende
  const kapi = [1180, 260, 200, 580]; g.fillStyle = G.gri(.95); g.fillRect(...kapi); const lg = g.createRadialGradient(1280, 840, 20, 1280, 840, 520); lg.addColorStop(0, G.gri(1, .5)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(760, 500, 1040, 700);
  adam(G, { x: 900, y: 838, s: 360, f: -1, poz: 'otur', kol: 'yaz', t, v: .1 });               // avukat masanın arkasında
  g.fillStyle = G.gri(.2); g.fillRect(760, 640, 300, 34); g.fillRect(770, 674, 280, 166);    // masa: önü kapalı (bacaklar görünmez)
  adam(G, { x: 1130, y: 840, s: 400, f: -1, kol: 'yan', t, v: .14 });                          // Gregor (genç, dik), kapıya dönük
  adam(G, { x: 660 + Math.sin(t * .6) * 4, y: 842, s: 340, f: 1, lean: .16, kol: 'onde', baston: true, t, v: .16 });   // Hauk (yaşlı, eğik, baston)
  const e = clamp(st.lt / 4); elina(G, { x: 1300 - e * 40, y: 840, s: 430, f: -1, kol: -.25, kol2: -.2, v: .08 });   // Elina kapıda (karşı ışık)
  return { look: { sepia: .2, strength: .32 } }; }

// ── Y: saç tarama (D05; kapak A'nın kaynağı). Elina tuvalet masasında, sırtı yarı dönük; aynada yansıması; lamba kehribar; kapıda Prus mektupla (bulanık) ──
function sahneY(G, st) { const g = G.g, t = st.t, k = Math.sin(t * 2.2) * 14; G.kamera(720 - st.p * 30, 540, 1.03 + st.p * .05);
  G.zemin(.3);
  g.fillStyle = G.gri(.62); g.fillRect(80, 160, 230, 700);                                       // kapı aralığı (açık)
  G.yumusak(4, G2 => { const g2 = G2.g; g2.fillStyle = G2.gri(.14); g2.fill(G2.ell([195, 300], 34, 42)); g2.fill(G2.pathOf([[140, 350], [250, 350], [262, 600], [245, 860], [150, 860], [130, 600]], true, .5)); g2.fillStyle = G2.gri(.95); g2.fillRect(232, 470, 46, 64); }, 1);   // Prus, elinde mektup
  const lam = [1060, 760]; { const lg = g.createRadialGradient(lam[0], lam[1] - 80, 10, lam[0], lam[1] - 80, 760); lg.addColorStop(0, G.gri(1, .5)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080); }
  const ay = [760, 120, 520, 560]; g.fillStyle = G.gri(.16); g.fillRect(ay[0] - 24, ay[1] - 24, ay[2] + 48, ay[3] + 48); g.fillStyle = G.gri(.74); g.fillRect(...ay);
  g.save(); g.beginPath(); g.rect(...ay); g.clip();                                             // yansıma: yüz ¾, kesik saç, kalkık el + tarak
  const yc = [1000, 380]; g.fillStyle = G.gri(.14);
  g.fill(G.pathOf([[yc[0] - 150, 700], [yc[0] - 120, 560], [yc[0] - 40, 520], [yc[0] + 50, 520], [yc[0] + 130, 560], [yc[0] + 160, 700]], true, .5));   // omuzlar
  g.fill(G.pathOf([[yc[0] - 24, 540], [yc[0] + 30, 540], [yc[0] + 26, 470], [yc[0] - 20, 470]], true, .5));   // boyun
  g.fill(G.pathOf([[yc[0] - 70, yc[1]], [yc[0] - 62, yc[1] - 70], [yc[0] - 10, yc[1] - 104], [yc[0] + 52, yc[1] - 84], [yc[0] + 72, yc[1] - 20], [yc[0] + 64, yc[1] + 40], [yc[0] + 36, yc[1] + 92], [yc[0] - 6, yc[1] + 104], [yc[0] - 52, yc[1] + 64]], true, .7));   // baş ¾
  g.fillStyle = G.gri(.06); g.fill(G.pathOf([[yc[0] - 84, yc[1] + 50], [yc[0] - 88, yc[1] - 40], [yc[0] - 50, yc[1] - 112], [yc[0] + 20, yc[1] - 124], [yc[0] + 74, yc[1] - 96], [yc[0] + 92, yc[1] - 30], [yc[0] + 84, yc[1] + 30], [yc[0] + 60, yc[1] - 40], [yc[0] + 10, yc[1] - 70], [yc[0] - 40, yc[1] - 50], [yc[0] - 60, yc[1] + 52]], true, .7));   // bob saç
  g.fillStyle = G.gri(.4, .9); g.fill(G.ell([yc[0] + 30, yc[1] + 4], 6, 3.5));                   // göz: küçük, sıcak ton (karikatür beyazı değil)
  g.fillStyle = G.gri(.14); g.fill(uzuv(G, [yc[0] + 140, 600], [yc[0] + 175, yc[1] + 40], 60, 44)); g.fill(uzuv(G, [yc[0] + 175, yc[1] + 40], [yc[0] + 110, yc[1] - 70 + k * .5], 44, 34));
  g.fillStyle = G.gri(.92); g.save(); g.translate(yc[0] + 96, yc[1] - 82 + k * .5); g.rotate(-.9); g.fillRect(-8, -40, 16, 80); for (let i = 0; i < 9; i++) g.fillRect(-26, -36 + i * 9, 18, 3.5); g.restore();
  g.restore();
  g.fillStyle = G.gri(.36); g.fillRect(560, 800, 900, 50); g.fillStyle = G.gri(.2); g.fillRect(560, 850, 900, 300);   // tuvalet masası
  const ab = G.pathOf([[lam[0] - 44, lam[1] - 10], [lam[0] - 30, lam[1] - 120], [lam[0] + 30, lam[1] - 120], [lam[0] + 44, lam[1] - 10]], true, .4);
  g.fillStyle = G.gri(.92); g.fill(ab); G.kirmizi(ab, .9); g.fillStyle = G.gri(.15); g.fillRect(lam[0] - 7, lam[1] - 10, 14, 50); g.fillRect(lam[0] - 34, lam[1] + 36, 68, 10);
  // önde: Elina'nın sırtı ve başı (arkadan), kalkık sağ kol, elde tarak
  const bc = [470, 430]; g.fillStyle = G.gri(.08);
  g.fill(G.pathOf([[bc[0] - 300, 1100], [bc[0] - 270, 820], [bc[0] - 150, 700], [bc[0] + 150, 700], [bc[0] + 260, 800], [bc[0] + 300, 1100]], true, .5));   // omuz ve sırt
  g.fill(G.pathOf([[bc[0] - 50, 720], [bc[0] + 60, 720], [bc[0] + 54, 600], [bc[0] - 44, 600]], true, .5));   // ense
  g.fill(G.pathOf([[bc[0] - 150, bc[1] + 120], [bc[0] - 160, bc[1]], [bc[0] - 110, bc[1] - 110], [bc[0], bc[1] - 150], [bc[0] + 110, bc[1] - 110], [bc[0] + 160, bc[1]], [bc[0] + 150, bc[1] + 120], [bc[0] + 90, bc[1] + 180], [bc[0] - 90, bc[1] + 180]], true, .7));   // baş (bob, arkadan)
  g.fill(uzuv(G, [bc[0] + 210, 780], [bc[0] + 300, bc[1] + 130], 110, 80)); g.fill(uzuv(G, [bc[0] + 300, bc[1] + 130], [bc[0] + 170, bc[1] - 60 + k], 80, 62));
  g.fillStyle = G.gri(.9); g.save(); g.translate(bc[0] + 140, bc[1] - 80 + k); g.rotate(-.7); g.fillRect(-14, -70, 28, 140); for (let i = 0; i < 12; i++) g.fillRect(-46, -64 + i * 11, 32, 5); g.restore();
  return { look: { sepia: .22, strength: .34 } }; }

// ── A: parşömen mumun alevinde (G11): Kristina'nın elleri, parşömen kararıyor; kenarda kehribar kor; Yunanca satırlar okunmaz ──
function sahneA(G, st) { const g = G.g, t = st.t, u = clamp(st.lt / 12); G.kamera(720, 560 - st.p * 20, 1.05 + st.p * .06);
  G.zemin(.06);
  const mx = 720, my = 980; G.mum(mx, my, 260, t, { w: 60, r: 560 });
  const fl = G.pathOf([[mx, my - 260], [mx + 26, my - 300], [mx + Math.sin(t * 9) * 4, my - 380], [mx - 26, my - 300]], true, .9); G.kirmizi(fl, .85);
  g.save(); g.translate(720, 470); g.rotate(-.12);
  const pw = 560, ph = 300, kenar = []; for (let i = 0; i <= 20; i++) { const x = -pw / 2 + i / 20 * pw; kenar.push([x, ph / 2 - u * 70 * Math.exp(-Math.pow((x - 10) / 160, 2)) + G.noise1(i * .9 + t * .5, 4) * 6]); }
  const P = G.pathOf([[-pw / 2, -ph / 2], [pw / 2, -ph / 2], ...kenar.reverse()], true, .5); g.fillStyle = G.gri(.86); g.fill(P);
  g.strokeStyle = G.gri(.35); g.lineWidth = 3; const q = G.rng(9); for (let l = 0; l < 6; l++) { g.beginPath(); let x = -pw / 2 + 40; const y = -ph / 2 + 50 + l * 38; g.moveTo(x, y); while (x < pw / 2 - 50) { x += 14 + q() * 20; g.lineTo(x, y + (q() - .5) * 8); } g.stroke(); }
  g.strokeStyle = G.gri(.3); g.lineWidth = 22; g.lineJoin = 'round'; const korP = new Path2D(); korP.moveTo(...kenar[0]); for (const p of kenar.slice(1)) korP.lineTo(...p);
  const cg = g.createLinearGradient(0, ph / 2 - 160, 0, ph / 2); cg.addColorStop(0, G.gri(.86, 0)); cg.addColorStop(1, G.gri(.35, .9)); g.save(); g.clip(P); g.fillStyle = cg; g.fillRect(-pw / 2, ph / 2 - 160, pw, 200); g.restore();   // kararma
  g.stroke(korP); G.kirmiziCiz(r => { r.setTransform(g.getTransform()); r.lineWidth = 16; r.lineJoin = 'round'; r.filter = 'blur(3px)'; r.stroke(korP); r.filter = 'none'; });
  for (const [cx, cy, sd] of [[-pw / 2 + 30, -ph / 2 + 40, -1], [pw / 2 - 30, -ph / 2 + 40, 1]]) {   // eller: başparmak üstte, kol aşağıdan
    g.fillStyle = G.gri(.05); g.fill(uzuv(G, [cx + sd * 260, cy + 420], [cx + sd * 10, cy + 70], 120, 74)); g.fill(G.ell([cx, cy + 40], 50, 44));
    g.fill(uzuv(G, [cx + sd * 10, cy + 20], [cx - sd * 40, cy - 6], 30, 24)); }
  g.restore();
  return { look: { sepia: .2, strength: .32 } }; }

// ── S: salyangoz (A01–A02), 15 sn: karanlık taş zemin, salyangoz soldan sağa, ardında kehribar iz; sağda çıplak bir topuk; kamera yavaş yaklaşır ──
function sahneS(G, st) { const g = G.g, t = st.t, u = st.lt / 15; G.kamera(720 + u * 160, 600, 1.0 + u * .12);
  const yer = g.createLinearGradient(0, 380, 0, 1080); yer.addColorStop(0, G.gri(.42)); yer.addColorStop(.25, G.gri(.24)); yer.addColorStop(1, G.gri(.1)); g.fillStyle = yer; g.fillRect(-300, -300, 2200, 1700);
  g.fillStyle = G.gri(.55); g.fillRect(-300, -300, 2200, 680);                                   // uzak duvar
  const q = G.rng(5); for (let i = 0; i < 46; i++) { const y = 420 + Math.pow(q(), .7) * 640, k = (y - 380) / 700; g.fillStyle = G.gri(.07, .8); g.beginPath(); g.ellipse(q() * 1900 - 200, y, (14 + q() * 40) * k * 2, (4 + q() * 8) * k * 2, 0, 0, TAU); g.fill(); }   // çakıllar
  const sx = 150 + u * 400, sy = 860, b = Math.sin(t * 3) * 4;
  const iz = new Path2D(); iz.moveTo(-300, sy - 4); for (let x = -300; x <= sx - 90; x += 20) iz.lineTo(x, sy - 4 + Math.sin(x * .011) * 5); for (let x = sx - 90; x >= -300; x -= 20) iz.lineTo(x, sy + 22 + Math.sin(x * .011) * 5); iz.closePath();
  g.fillStyle = G.gri(.75); g.fill(iz); G.kirmiziT(iz, .9);                                          // kehribar iz
  const ct = Math.sin(t * 2.4) * .14;
  g.fillStyle = G.gri(.3); g.fill(G.pathOf([[sx - 130, sy + 22], [sx + 80 + b, sy + 22], [sx + 160 + b, sy + 8], [sx + 184 + b, sy - 30], [sx + 150 + b, sy - 52], [sx + 90, sy - 30], [sx - 40, sy - 10], [sx - 120, sy + 8]], true, .6));   // gövde
  g.strokeStyle = G.gri(.3); g.lineWidth = 12; g.lineCap = 'round'; for (const [a, l] of [[-1.2 + ct, 110], [-.8 - ct, 95]]) { g.beginPath(); g.moveTo(sx + 168 + b, sy - 40); g.lineTo(sx + 168 + b + Math.cos(a) * l, sy - 40 + Math.sin(a) * l); g.stroke(); g.fillStyle = G.gri(.3); g.fill(G.ell([sx + 168 + b + Math.cos(a) * l, sy - 40 + Math.sin(a) * l], 10, 10)); }
  const kx = sx - 10, ky = sy - 110; g.fillStyle = G.gri(.16); g.fill(G.ell([kx, ky], 125, 112));    // kabuk
  g.strokeStyle = G.gri(.5); g.lineWidth = 10; g.beginPath(); for (let a = 0; a < 5.2 * Math.PI; a += .08) { const rr = 112 * Math.exp(-a * .17), x = kx + Math.cos(a + 1.4) * rr, y = ky + Math.sin(a + 1.4) * rr * .92; a ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
  // bir insan ayağı (yandan): baldır yukarıdan iner, topuk salyangoza dönük, parmaklar sağda; beden yok
  const fx = 1260, fy = 900, F = (x, y) => [fx + x, fy + y]; g.fillStyle = G.gri(.09);
  g.fill(G.pathOf([[-90, -1400], [90, -1400], [100, -620], [70, -330], [64, -230], [70, -160], [110, -110], [200, -70], [290, -44], [330, -22], [334, 0], [40, 2], [-30, 0], [-62, -26], [-66, -90], [-56, -180], [-60, -330], [-110, -620]].map(p => F(...p)), true, .55));
  g.fillStyle = G.gri(.14); for (let i = 0; i < 4; i++) g.fill(G.ell(F(300 + i * 12, -8 - i * 6 + Math.sin(t * 1.4 + i) * 2), 16, 11));
  const yak = clamp(u * 1.4); g.fillStyle = G.gri(0, .35 * yak); g.beginPath(); g.ellipse(fx + 140, fy + 8, 230, 16, 0, 0, TAU); g.fill();   // ayak gölgesi
  return { look: { sepia: .22, strength: .34 } }; }

const SAHNE = { G: sahneG, O: sahneO, Y: sahneY, A: sahneA, S: sahneS };
if (QV === 'K') plan('K', 0, kartFn([{ text: 'Şarkı söylemek,', size: 76, font: 'Cormorant Garamond', italic: true, weight: 600 }, { text: 'susmakla aynı.', size: 76, font: 'Cormorant Garamond', italic: true, weight: 600, at: .8 }, { text: '', size: 30 }, { text: 'ELİNA', size: 30, font: 'Cinzel', spacing: 6, at: 1.6 }], { level: 1 }));
else plan(QV, 0, SAHNE[QV] || sahneG);

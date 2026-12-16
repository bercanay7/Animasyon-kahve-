// sahneler.js (Ölümsüzlük): plan listesi + setler. Sessiz film motoru (film.js, boya.js); tek renk kehribar (G.kirmizi → rgb(205,128,38)):
// yalnız mum, lamba, yanan parşömen ve salyangoz izi. Her plan bir cümleye ya da sözcüğe bağlı (S, Wd, AT); ölçek: G geniş, O orta, Y yakın, A ayrıntı, K kart.
// Kurallar: ardışık iki plan aynı ölçekte olmaz; kart ≤ 8 sn; durağan plan yok; yazı y < 880 (film kapısı içinde 4:3, alt bant altyazının).
// Kaynak: senaryo.json (capek:SATIR). Plan listesi ve gerekçeler: planlar.md.
'use strict';
const TAU = Math.PI * 2;
window.GORSEL = {};
const P = (id, at, fn, olcek, o = {}) => plan(id, at, fn, { olcek, ...o });
const ac = (st, at, d = .8) => clamp((st.t - AT(at)) / d);
const acS = (st, at, d = .8) => ss((st.t - AT(at)) / d);

// ── yardımcı biçimler ──
function uzuv(G, p0, p1, w0, w1) { const dx = p1[0] - p0[0], dy = p1[1] - p0[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  const pts = [[p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2], [p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2], [p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2], [p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2]];
  let A = 0; for (let i = 0; i < 4; i++) { const a = pts[i], b = pts[(i + 1) % 4]; A += a[0] * b[1] - b[0] * a[1]; }
  const Pt = new Path2D(); Pt.moveTo(...pts[0]); for (const q of pts.slice(1)) Pt.lineTo(...q); Pt.closePath();
  for (const [c, w] of [[p0, w0], [p1, w1]]) { Pt.moveTo(c[0] + w / 2, c[1]); Pt.ellipse(c[0], c[1], w / 2, w / 2, 0, 0, TAU, A < 0); }
  return Pt; }
// 1920'ler diva saçı: dalgalı kısa kesim (dış hatta üç dalga + ense tutamı); c baş merkezi, r yarıçap, f yön (±1); arka: arkadan görünüş
function sacDiva(G, c, r, f = 1, arka = false) { const pts = [];
  const prof = arka ? [[-1.05, .55], [-1.12, .1], [-1.0, -.5], [-.6, -.95], [0, -1.08], [.6, -.95], [1.0, -.5], [1.12, .1], [1.05, .55], [.82, .78], [.62, .6], [.4, .78], [.15, .66], [-.15, .66], [-.4, .78], [-.62, .6], [-.82, .78]]
    : [[-1.08, .62], [-1.16, .2], [-1.06, -.42], [-.7, -.92], [-.1, -1.1], [.5, -1.0], [.9, -.7], [1.08, -.3], [.98, -.18], [.8, -.42], [.5, -.62], [.1, -.66], [-.25, -.45], [-.45, -.1], [-.55, .3], [-.68, .62], [-.88, .82]];
  for (const [x, y] of prof) pts.push([c[0] + x * r * f, c[1] + y * r]);
  G.g.fill(G.pathOf(pts, true, .75));
}
// 1920'ler kadını (Elina / Kristina): o.sac 'diva' | 'kurdele' (Kristina: kısa saç + kurdele), o.elbise ton, o.kol/kol2 açı, o.tut (elde parşömen)
function kadin(G, o) {   // motor yükseltmesi: KOSTUM.figur'a bağlı (eski açı anlamı: kol = üst kol yönü, kol2 = ön kol yönü, 0 = aşağı)
  const kim = o.kim || (o.sac === 'kurdele' ? 'kristina' : 'elina'), k1 = o.kol ?? -.6, k2 = o.kol2 ?? k1 + .9;
  const r = KOSTUM.figur(G, { ...o, kim, golge: o.golge ?? (DUVAR || (ISIK ? { tip: 'zemin', isik: ISIK, a: .45, sq: .16 } : undefined)), kol: [k1, k2 - k1], kolB: o.kolB != null ? [o.kolB, (o.kolB2 ?? o.kolB + .6) - o.kolB] : undefined, elbise: (kim !== 'elina' || o.donem) ? o.elbise : undefined, v: kim === 'elina' ? undefined : o.v });
  return { hc: r.hc, wr: r.el }; }
// 1922 erkeği: boya.js figürü (şapkasız, pelerinsiz); o.baston, o.dosya (kâtip: koltukta dosya + kulakta kalem), o.mektup (elde açık kâğıt)
let DUVAR = null;   // gece sahnelerinde duvar gölgesi (otel o.gece)
let ISIK = null;   // planın tek ışık kaynağı (set ayarlar): figürlerin zemin gölgesi buradan
function adam(G, o) {   // motor yükseltmesi: KOSTUM.figur; kişi kimliği o.kim, yoksa parçadan (baston → hauk, dosya → kâtip, oturup yazan → avukat, mektup → prus)
  const kim = o.kim || (o.baston ? 'hauk' : o.dosya ? 'katip' : (o.poz === 'otur' && o.kol === 'yaz') ? 'avukat' : o.mektup ? 'prus' : 'adam');
  return KOSTUM.figur(G, { ...o, kim, v: undefined, golge: o.golge ?? (DUVAR || (ISIK ? { tip: 'zemin', isik: ISIK, a: .45, sq: .16 } : undefined)) }); }
// 1600'ler figürleri: imparator (tahtta, üç uçlu basit taç; haç yok), hekim, kız (uzun saç, uzun elbise)
function imparator(G, x, y, s, t, o = {}) { const g = G.g; g.fillStyle = G.gri(.13); g.fillRect(x - s * .2, y - s * .95, s * .4, s * .95);
  g.fillStyle = G.gri(.22); g.fill(G.pathOf([[x - s * .22, y - s * .95], [x - s * .12, y - s * 1.12], [x + s * .12, y - s * 1.12], [x + s * .22, y - s * .95]], true, .5));   // taht sırtı
  const r = BOYA.figur(G, { kind: 'erkek', x, y, s, f: o.f ?? 1, poz: 'otur', kol: o.kol || 'isaret', sakal: true, sapka: false, pelerin: true, t, v: .08 });
  const c = r.HB(.01, -.07); g.fillStyle = G.gri(o.golge ? .08 : .75); g.fill(G.pathOf([[c[0] - s * .045, c[1] + s * .01], [c[0] - s * .045, c[1] - s * .03], [c[0] - s * .025, c[1] - s * .012], [c[0], c[1] - s * .04], [c[0] + s * .025, c[1] - s * .012], [c[0] + s * .045, c[1] - s * .03], [c[0] + s * .045, c[1] + s * .01]], true, .2));
  return r; }
function kiz1600(G, o) { const r = G.figur({ kind: 'kadin', poz: 'ayakta', kol: 'onde', ...o }); return r; }

// ── setler ──
// salyangoz: koyu taş zemin, büyük salyangoz (sarmal kabuk), kehribar iz; o.u ilerleme (0..1), o.ayak (bacak + ayak), o.kam [cx, cy, z0, z1], o.zemin 'tas' | 'hali'
function salyangoz(G, st, o = {}) { const g = G.g, t = st.t, u = o.u ?? st.p, k = o.kam || [720, 600, 1, 1.1];
  G.kamera(k[0] + u * (o.kx ?? 120), k[1], lerp(k[2], k[3], eio(st.p)));
  if (o.zemin === 'hali') { G.zemin(.32); const q = G.rng(8); for (let i = 0; i < 30; i++) { g.fillStyle = G.gri(.26 + q() * .08, .8); g.fillRect(-300 + i * 80, 380, 40, 900); } }
  else { const yer = g.createLinearGradient(0, 380, 0, 1080); yer.addColorStop(0, G.gri(.42)); yer.addColorStop(.25, G.gri(.24)); yer.addColorStop(1, G.gri(.1)); g.fillStyle = yer; g.fillRect(-300, -300, 2200, 1700);
    g.fillStyle = G.gri(o.ufuk ?? .55); g.fillRect(-300, -300, 2200, 680);
    const q = G.rng(5); for (let i = 0; i < 46; i++) { const y = 420 + Math.pow(q(), .7) * 640, kk = (y - 380) / 700; g.fillStyle = G.gri(.07, .8); g.beginPath(); g.ellipse(q() * 1900 - 200, y, (14 + q() * 40) * kk * 2, (4 + q() * 8) * kk * 2, 0, 0, TAU); g.fill(); } }
  if (o.gok) o.gok(G, st);
  const sx = (o.x0 ?? 150) + u * (o.yol ?? 400), sy = o.y ?? 860, b = Math.sin(t * 3) * 4, sc = o.sc ?? 1;
  g.save(); g.translate(sx, sy); g.scale(sc, sc); g.translate(-sx, -sy);
  const iz = new Path2D(); iz.moveTo(-600, sy - 4); for (let x = -600; x <= sx - 90; x += 20) iz.lineTo(x, sy - 4 + Math.sin(x * .011) * 5); for (let x = sx - 90; x >= -600; x -= 20) iz.lineTo(x, sy + 22 + Math.sin(x * .011) * 5); iz.closePath();
  g.fillStyle = G.gri(.75); g.fill(iz); G.kirmiziT(iz, .9);
  const ct = Math.sin(t * 2.4) * .14;
  g.fillStyle = G.gri(.3); g.fill(G.pathOf([[sx - 130, sy + 22], [sx + 80 + b, sy + 22], [sx + 160 + b, sy + 8], [sx + 184 + b, sy - 30], [sx + 150 + b, sy - 52], [sx + 90, sy - 30], [sx - 40, sy - 10], [sx - 120, sy + 8]], true, .6));
  g.strokeStyle = G.gri(.3); g.lineWidth = 12; g.lineCap = 'round'; for (const [a, l] of [[-1.2 + ct, 110], [-.8 - ct, 95]]) { g.beginPath(); g.moveTo(sx + 168 + b, sy - 40); g.lineTo(sx + 168 + b + Math.cos(a) * l, sy - 40 + Math.sin(a) * l); g.stroke(); g.fillStyle = G.gri(.3); g.fill(G.ell([sx + 168 + b + Math.cos(a) * l, sy - 40 + Math.sin(a) * l], 10, 10)); }
  const kx = sx - 10, ky = sy - 110; g.fillStyle = G.gri(.16); g.fill(G.ell([kx, ky], 125, 112));
  g.strokeStyle = G.gri(.5); g.lineWidth = 10; g.beginPath(); for (let a = 0; a < 5.2 * Math.PI; a += .08) { const rr = 112 * Math.exp(-a * .17), x = kx + Math.cos(a + 1.4) * rr, y = ky + Math.sin(a + 1.4) * rr * .92; a ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
  g.restore();
  if (o.ayak) { const fx = o.fx ?? 1260, fy = o.fy ?? 900, F = (x, y) => [fx + x, fy + y]; g.fillStyle = G.gri(.09);
    if (o.ayak === 'topuklu') {   // 1920'ler kadın ayakkabısı (Elina): bilek + topuklu pabuç
      g.fill(G.pathOf([[-30, -1400], [40, -1400], [40, -300], [44, -150], [90, -90], [200, -40], [250, -14], [250, 0], [100, 0], [40, -20], [10, 0], [-14, 0], [-20, -60], [-40, -160], [-36, -300]].map(p => F(...p)), true, .5));
      g.fillRect(fx - 20, fy - 60, 26, 60); }
    else { g.fill(G.pathOf([[-90, -1400], [90, -1400], [100, -620], [70, -330], [64, -230], [70, -160], [110, -110], [200, -70], [290, -44], [330, -22], [334, 0], [40, 2], [-30, 0], [-62, -26], [-66, -90], [-56, -180], [-60, -330], [-110, -620]].map(p => F(...p)), true, .55));
      g.fillStyle = G.gri(.14); for (let i = 0; i < 4; i++) g.fill(G.ell(F(300 + i * 12, -8 - i * 6 + Math.sin(t * 1.4 + i) * 2), 16, 11)); }
    if (o.durur != null) { const a = o.durur; g.fillStyle = G.gri(0, .35 * a); g.beginPath(); g.ellipse(fx + 140, fy + 8, 230, 16, 0, 0, TAU); g.fill(); } }
  return { look: { sepia: .22, strength: .34 } }; }

// Prag sarayı (1600'ler): o.pen (kule penceresi kehribar 0..1), o.fener (yokuştan inen fener 0..1), o.gece
function prag(G, st, o = {}) { const g = G.g, t = st.t, k = o.kam || [720, 520, 1, 1.06];
  G.kamera(lerp(k[0], k[0] + (o.kx ?? 40), eio(st.p)), k[1], lerp(k[2], k[3], eio(st.p)));
  G.gok(640, { ust: o.gece ? .2 : .42, alt: o.gece ? .45 : .8, isik: o.gece ? [1100, 200, 300, .7] : [1050, 420, 520, .95] });
  G.bulutlar(120, 420, { n: 4, seed: 3, drift: t * 9, govde: o.gece ? .3 : .5, isik: o.gece ? .55 : .86 });
  G.kiyi(-300, 1800, 700, 150, { v: o.gece ? .3 : .5, seed: 2, k: 3 });
  g.fillStyle = G.gri(o.gece ? .14 : .22); g.fill(G.pathOf([[-300, 760], [100, 700], [380, 610], [700, 575], [1000, 590], [1300, 640], [1800, 720], [1800, 800], [-300, 800]], true, .5));
  g.fillStyle = G.gri(.14); g.fillRect(300, 480, 760, 105); g.fill(G.polyP([[290, 482], [330, 445], [1030, 445], [1070, 482]]));
  for (let i = 0; i < 26; i++) { g.fillStyle = G.gri(o.gece ? .2 : .34, .8); g.fillRect(318 + i * 28, 505, 9, 15); g.fillRect(318 + i * 28, 545, 9, 15); }
  g.fillStyle = G.gri(.1); g.fillRect(600, 360, 330, 90); g.fill(G.polyP([[595, 362], [765, 270], [935, 362]]));
  for (let i = 0; i < 6; i++) { const x = 640 + i * 52; g.fill(G.polyP([[x - 12, 362], [x, 318], [x + 12, 362]])); }
  for (const x of [585, 640]) { g.fillRect(x - 20, 250, 40, 200); g.fill(G.polyP([[x - 22, 252], [x, 150], [x + 22, 252]])); for (const d of [-1, 1]) g.fill(G.polyP([[x + d * 20 - 6, 252], [x + d * 20, 222], [x + d * 20 + 6, 252]])); }
  g.fillRect(845, 230, 70, 220); g.fill(G.ell([880, 226], 40, 26)); g.fill(G.ell([880, 196], 22, 18)); g.fill(G.polyP([[874, 182], [880, 150], [886, 182]]));
  const ku = [190, 600]; g.fillRect(ku[0] - 42, ku[1] - 190, 84, 190); g.fill(G.polyP([[ku[0] - 58, ku[1] - 186], [ku[0], ku[1] - 290], [ku[0] + 58, ku[1] - 186]]));
  const pen = G.polyP([[ku[0] - 9, ku[1] - 140], [ku[0] + 9, ku[1] - 140], [ku[0] + 9, ku[1] - 112], [ku[0] - 9, ku[1] - 112]]), pa = o.pen ?? 1;
  g.fillStyle = G.gri(lerp(.2, .75, pa)); g.fill(pen); if (pa > .02) G.kirmizi(pen, pa);
  if (o.fener != null) { const u = o.fener, fx = lerp(980, 1380, u), fy = lerp(585, 760, u) + Math.sin(t * 6) * 2, P = G.ell([fx, fy], 7, 9); g.fillStyle = G.gri(.9); g.fill(P); G.kirmizi(P, .9);
    const lg = g.createRadialGradient(fx, fy, 2, fx, fy, 60); lg.addColorStop(0, G.gri(1, .35)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(fx - 60, fy - 60, 120, 120); }
  G.deniz(800, 1200, { t, ufuk: o.gece ? .35 : .55, on: .15, n: 70, yansima: [ku[0], 26, pa * .8] });
  return { look: { sepia: .24, strength: .34 } }; }

// tiyatro sahnesi: çerçeve (proscenium), perdeler, ışıklar; o.perde (1 açık, 0 kapalı), o.seyirci, o.isik [x], o.bos (boş sahne: dekorlar)
function tiyatro(G, st, o = {}) { const g = G.g, t = st.t, k = o.kam || [720, 540, 1, 1.05];
  G.kamera(lerp(k[0], k[0] + (o.kx ?? 0), eio(st.p)), k[1], lerp(k[2], k[3], eio(st.p)));
  G.zemin(.12); g.fillStyle = G.gri(o.bos ? .36 : .3); g.fillRect(160, 160, 1120, 620);
  if (!o.bos) { const q = G.rng(44); for (let i = 0; i < 14; i++) { const x = 180 + i * 80, h = 80 + q() * 140, r = 30 + q() * 40; g.fillStyle = G.gri(.2); g.fillRect(x, 560 - h, 64, h); g.fill(G.polyP([[x - 4, 560 - h], [x + 32, 560 - h - r], [x + 68, 560 - h]])); g.fillStyle = G.gri(.7); for (let w = 0; w < 3; w++) if (q() < .5) g.fillRect(x + 12 + (w % 2) * 26, 560 - h + 20 + w * 34, 12, 16); }   // boyalı fon: şehir silueti (sahne dekoru)
    const bg = g.createLinearGradient(0, 160, 0, 560); bg.addColorStop(0, G.gri(.5, .25)); bg.addColorStop(1, G.gri(.5, 0)); g.fillStyle = bg; g.fillRect(160, 160, 1120, 400); }
  if (o.isik) for (const x of o.isik) { const lg = g.createRadialGradient(x, 700, 10, x, 700, 380); lg.addColorStop(0, G.gri(1, .6)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(x - 380, 300, 760, 520); }
  g.fillStyle = G.gri(.46); g.fillRect(160, 740, 1120, 60); g.strokeStyle = G.gri(.3); g.lineWidth = 2; for (let x = 180; x < 1280; x += 60) { g.beginPath(); g.moveTo(x, 740); g.lineTo(x - 20, 800); g.stroke(); }   // sahne tahtaları
  for (let x = 200; x < 1260; x += 70) { const lg = g.createRadialGradient(x, 800, 2, x, 800, 60); lg.addColorStop(0, G.gri(1, .7)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(x - 60, 740, 120, 70); }   // rampa ışıkları
  if (o.bos) { g.fillStyle = G.gri(.22); g.fillRect(230, 420, 160, 320); g.fill(G.polyP([[1060, 740], [1110, 380], [1200, 380], [1250, 740]])); }   // istif dekorlar
  ISIK = o.isik ? [o.isik[0], 100] : null; if (o.ic) o.ic(G, st); ISIK = null;
  if (o.isik) KOSTUM.sertIsik(G, o.isik[0], 600, 900, { orta: .85, koyu: .45 });   // tek kaynak: yukarıdan spot
  const pa = o.perde ?? 1, pw = 560 * (1 - pa) + 70;
  for (const d of [-1, 1]) { const x0 = d < 0 ? 160 : 1280 - pw; g.fillStyle = G.gri(.16); g.fillRect(x0, 160, pw, 640); g.fillStyle = G.gri(.24, .8); for (let i = 0; i < 6; i++) g.fillRect(x0 + i * pw / 6 + 6, 160, 8, 640); }
  g.fillStyle = G.gri(.06); g.fillRect(-300, -300, 2100, 460); g.fillRect(-300, -300, 460, 1700); g.fillRect(1280, -300, 600, 1700);   // çerçeve
  g.fillStyle = G.gri(.2); g.fill(G.pathOf([[160, 160], [720, 120], [1280, 160], [1280, 200], [720, 170], [160, 200]], true, .5));
  if (o.seyirci) { g.fillStyle = G.gri(.04); const q = G.rng(12); for (let r = 0; r < 3; r++) for (let i = 0; i < 18; i++) { const x = -60 + i * 90 + (r % 2) * 45, y = 900 + r * 70, s = 1.2 + r * .2; g.fill(G.ell([x, y], 34 * s, 40 * s)); g.fill(G.ell([x, y + 60 * s], 60 * s, 50 * s)); } }
  return { look: { sepia: .22, strength: .34 } }; }

// avukat bürosu (I. perde yönergesi, capek:10): raf + merdiven; o.kisiler(G, st) sahne içi
function buro(G, st, o = {}) {   // motor yükseltmesi: yarı ton dekor (ahşap kaplama, raf derinliği, döşeme) + kapıdan tek kaynaklı sert ışık
  const g = G.g, k = o.kam || [700, 560, 1.02, 1.02];
  G.kamera(lerp(k[0], k[0] + (o.kx ?? 60), eio(st.p)), k[1], lerp(k[2], k[3], eio(st.p)));
  const d0 = o.koyu ? .36 : .5; G.zemin(d0);
  for (let i = -2; i < 18; i++) { const x = i * 110; const pg = g.createLinearGradient(x, 0, x + 110, 0); pg.addColorStop(0, G.gri(d0 + .06)); pg.addColorStop(.85, G.gri(d0 - .02)); pg.addColorStop(1, G.gri(d0 - .1)); g.fillStyle = pg; g.fillRect(x, 0, 108, 560); g.fillStyle = G.gri(d0 - .12); g.fillRect(x + 12, 600, 86, 200); }   // ahşap kaplama + lambri
  g.fillStyle = G.gri(d0 - .14); g.fillRect(-300, 560, 2100, 26); g.fillRect(-300, 70, 2100, 16);
  const fl = g.createLinearGradient(0, 820, 0, 1100); fl.addColorStop(0, G.gri(d0 - .08)); fl.addColorStop(1, G.gri(d0 - .22)); g.fillStyle = fl; g.fillRect(-300, 820, 2100, 400);
  g.strokeStyle = G.gri(d0 - .25, .6); g.lineWidth = 2; for (let i = -12; i < 14; i++) { g.beginPath(); g.moveTo(720 + i * 40, 820); g.lineTo(720 + i * 140, 1100); g.stroke(); }   // döşeme tahtaları (perspektif)
  g.fillStyle = G.gri(.22); g.fillRect(60, 80, 520, 760); g.fillStyle = G.gri(.12); g.fillRect(580, 80, 26, 760);   // raf + yan yüzü (derinlik)
  for (let r = 0; r < 9; r++) for (let c = 0; c < 6; c++) { const x = 78 + c * 84, y = 100 + r * 80; g.fillStyle = G.gri(.14); g.fillRect(x, y, 70, 64); const ag = g.createLinearGradient(0, y, 0, y + 64); ag.addColorStop(0, G.gri(.32 + ((r * 7 + c * 3) % 5) * .03)); ag.addColorStop(1, G.gri(.2)); g.fillStyle = ag; g.fillRect(x + 3, y + 8, 64, 56); g.fillStyle = G.gri(.82); g.fillRect(x + 22, y + 22, 24, 9); }
  g.strokeStyle = G.gri(.12); g.lineWidth = 10; g.beginPath(); g.moveTo(420, 840); g.lineTo(520, 180); g.moveTo(500, 840); g.lineTo(590, 180); g.stroke();
  g.lineWidth = 6; for (let i = 0; i < 9; i++) { const u = (i + .5) / 9, y = 840 - u * 660; g.beginPath(); g.moveTo(420 + u * 100, y); g.lineTo(500 + u * 90, y); g.stroke(); }
  g.fillStyle = G.gri(.97); g.fillRect(1180, 260, 200, 580); g.fillStyle = G.gri(.18); g.fillRect(1170, 250, 12, 590); g.fillRect(1378, 250, 12, 590); g.fillRect(1170, 246, 220, 14);   // kapı + kasa
  g.save(); g.globalAlpha = .3; g.fillStyle = G.gri(1); g.fill(G.polyP([[1180, 840], [1380, 840], [1250, 1100], [700, 1100]])); g.restore();   // kapıdan yere düşen ışık
  ISIK = [1280, 500]; if (o.kisiler) o.kisiler(G, st); ISIK = null;
  KOSTUM.sertIsik(G, 1280, 560, 1500, { orta: .86, koyu: .42 });   // tek kaynak: açık kapı
  return { look: { sepia: .2, strength: .34 } }; }
const MASA = G => { G.g.fillStyle = G.gri(.2); G.g.fillRect(760, 640, 300, 34); G.g.fillRect(770, 674, 280, 166); };

// otel odası (III. perde, capek:870): pencere sabah ışığı, tuvalet masası + ayna + lamba (kehribar), kapı; o.ic kişiler
function otel(G, st, o = {}) {   // motor yükseltmesi: yarı ton dekor + tek kaynak. o.gece: yalnız lamba (F; duvara büyük gölgeler), yoksa sabah penceresi (D)
  const g = G.g, k = o.kam || [720, 560, 1, 1.05];
  G.kamera(lerp(k[0], k[0] + (o.kx ?? -40), eio(st.p)), k[1], lerp(k[2], k[3], eio(st.p)));
  duvarKagidi(G, o.gece ? .3 : .44, o.gece ? .26 : .39, 5);
  g.fillStyle = G.gri(o.gece ? .18 : .3); g.fillRect(-300, 640, 2100, 180); g.strokeStyle = G.gri(.14); g.lineWidth = 4; for (let x = -200; x < 1800; x += 150) g.strokeRect(x + 10, 660, 130, 140);   // lambri
  const fl = g.createLinearGradient(0, 820, 0, 1100); fl.addColorStop(0, G.gri(o.gece ? .2 : .3)); fl.addColorStop(1, G.gri(.1)); g.fillStyle = fl; g.fillRect(-300, 820, 2100, 400);
  // pencere + perdeler (kıvrımlı)
  g.fillStyle = G.gri(o.gece ? .14 : .92); g.fillRect(140, 180, 260, 460); g.fillStyle = G.gri(.2); g.fillRect(262, 180, 16, 460); g.fillRect(140, 400, 260, 12);
  for (const sd of [-1, 1]) { const x0 = sd < 0 ? 80 : 400; for (let i = 0; i < 5; i++) { const pg = g.createLinearGradient(x0 + i * 16, 0, x0 + i * 16 + 16, 0); pg.addColorStop(0, G.gri(.36)); pg.addColorStop(1, G.gri(.2)); g.fillStyle = pg; g.fillRect(x0 + i * 16 - (sd < 0 ? 0 : 0), 150, 16, 520); } }
  // kapı
  g.fillStyle = G.gri(.16); g.fillRect(1130, 200, 220, 640); g.strokeStyle = G.gri(.28); g.lineWidth = 6; g.strokeRect(1150, 230, 180, 260); g.strokeRect(1150, 520, 180, 290); g.fillStyle = G.gri(.6); g.fill(G.ell([1150, 540], 8, 8));
  // tuvalet masası, ayna (dikdörtgen), lamba
  g.fillStyle = G.gri(.13); g.fillRect(694, 294, 272, 352); g.fillStyle = G.gri(o.gece ? .4 : .66); g.fillRect(716, 316, 228, 308);
  g.fillStyle = G.gri(.22); g.fillRect(660, 640, 340, 40); g.fillStyle = G.gri(.15); g.fillRect(680, 680, 300, 160);
  const lm = [930, 640], ab = G.pathOf([[lm[0] - 26, lm[1] - 6], [lm[0] - 18, lm[1] - 72], [lm[0] + 18, lm[1] - 72], [lm[0] + 26, lm[1] - 6]], true, .4);
  g.fillStyle = G.gri(.92); g.fill(ab); G.kirmizi(ab, o.lamba ?? .85);
  if (!o.gece) { g.save(); g.globalAlpha = .32; g.fillStyle = G.gri(1); g.fill(G.polyP([[140, 180], [400, 180], [1100, 1100], [300, 1100]])); g.restore(); }   // pencereden ışık şeridi
  ISIK = o.gece ? [930, 600] : [270, 300];
  const GLG = o.gece ? { tip: 'duvar', isik: ISIK, a: .5, k: 1.5, dy: -60 } : null;
  if (o.ic) { if (GLG) { const eski = ISIK; ISIK = null; DUVAR = GLG; o.ic(G, st); DUVAR = null; ISIK = eski; } else o.ic(G, st); }
  ISIK = null;
  if (o.gece) KOSTUM.sertIsik(G, 930, 600, 1050, { orta: .78, koyu: .2 }); else KOSTUM.sertIsik(G, 270, 380, 1600, { orta: .88, koyu: .4 });
  return { look: { sepia: .22, strength: .36 } }; }

// ayna yakın planı (D05; kapak A kaynağı): Elina arkadan, kalkık kol, tarak; aynada ¾ yansıma; o.tara (tarama hareketi), o.goz (yansımada göz), o.egik
function ayna(G, st, o = {}) {   // motor yükseltmesi v3 (merkez notu): plan aynanın kendisi. Büyük oymalı çerçeve; içinde Elina'nın lamba ışığında PROFİL yansıması
  // (çene, burun, taç bandı, kürk etol net) saçını tarar; ön planda yalnız omzunun koyu kenarı. Haberi getiren Prus aynanın içinde, kapı aralığında küçük ve karanlık.
  // Kol koyu, ayrı yol, uca doğru incelir; yansımada göz noktası yok. o: tara (0/1), yakin (zum), egik (baş eğilir), kiragi, bos (yansıma silinir), prusGolge (0..1)
  const g = G.g, t = st.t, ta = o.tara ?? 1, k = ta * Math.sin(t * 2.2);
  const hc = [800, 440 + (o.egik || 0) * 40];
  if (o.yakin) G.kamera(hc[0] - 20 + (o.yakinX ? o.yakinX - 1010 : 0) * .3 - st.p * 15, 470, o.yakin * .8 + st.p * .06); else G.kamera(720 - st.p * 20, 540, (o.z0 ?? 1.0) + st.p * .05);
  duvarKagidi(G, .34, .3, 4);
  const F = [250, 40, 1180, 1000];   // çerçeve dış kutusu: x, y, w, h
  g.fillStyle = G.gri(.1); g.fillRect(F[0], F[1], F[2], F[3]);
  for (const [d, v] of [[14, .26], [34, .16], [46, .3], [62, .08]]) { g.strokeStyle = G.gri(v); g.lineWidth = d < 40 ? 8 : 5; g.strokeRect(F[0] + d, F[1] + d, F[2] - 2 * d, F[3] - 2 * d); }   // oymalı çerçeve: kademeli pervaz
  for (const [cx, cy] of [[F[0] + 38, F[1] + 38], [F[0] + F[2] - 38, F[1] + 38], [F[0] + 38, F[1] + F[3] - 38], [F[0] + F[2] - 38, F[1] + F[3] - 38]]) { g.fillStyle = G.gri(.32); g.fill(G.ell([cx, cy], 18, 18)); g.fillStyle = G.gri(.12); g.fill(G.ell([cx, cy], 8, 8)); }   // köşe rozetleri (yuvarlak; haç değil)
  const A = [F[0] + 70, F[1] + 70, F[2] - 140, F[3] - 140];   // ayna yüzeyi
  g.save(); g.beginPath(); g.rect(...A); g.clip();
  // aynadaki oda: arka duvar, solda kapı aralığı (Prus), sağdan lamba ışığı
  const ag = g.createLinearGradient(A[0], 0, A[0] + A[2], 0); ag.addColorStop(0, G.gri(.32)); ag.addColorStop(.6, G.gri(.58)); ag.addColorStop(1, G.gri(.78)); g.fillStyle = ag; g.fillRect(...A);
  g.fillStyle = G.gri(.16); g.fillRect(380, 260, 170, 760); const pa = o.prusGolge ?? 0; g.fillStyle = G.gri(.55); g.fillRect(380, 260, 26 + pa * 60, 760);   // kapı aralığı açılır
  if (pa > 0) { g.save(); g.globalAlpha = clamp(pa * 1.5); adam(G, { kim: 'prus', x: 470 - (1 - pa) * 40, y: 1020, s: 520, f: 1, kol: 'onde', mektup: true, t, golge: null }); g.restore(); }
  // Elina'nın profil yansıması (sola bakar), lamba ışığı sağdan
  const H = (pts, sm = .7) => G.pathOf(pts.map(([x, y]) => [hc[0] + x, hc[1] + y]), true, sm);
  g.fillStyle = G.gri(.42); g.fill(H([[-250, 1000], [-225, 300], [-110, 215], [-20, 236], [0, 290], [30, 236], [120, 212], [250, 290], [290, 1000]], .5)); g.strokeStyle = G.gri(.06); g.lineWidth = 4; g.stroke(H([[-250, 1000], [-225, 300], [-110, 215], [-20, 236], [0, 290], [30, 236], [120, 212], [250, 290], [290, 1000]], .5));   // gümüş gece elbisesi, V yaka
  g.fillStyle = G.gri(.14); g.fill(H([[-20, 104], [-18, 219], [46, 212], [50, 104]], .4));   // boyun (merkez notu: %15 kısa, ince)
  g.fillStyle = G.gri(.14); g.fill(H([[118, -40], [108, -112], [58, -160], [-10, -172], [-68, -144], [-98, -96], [-108, -44], [-104, -22], [-128, 14], [-110, 30], [-106, 44], [-114, 58], [-102, 70], [-106, 86], [-84, 110], [-34, 122], [30, 116], [92, 80], [120, 20]]));   // profil: alın, burun, dudak, çene
  g.fillStyle = G.gri(.04); g.fill(H([[-92, -104], [-60, -150], [0, -178], [70, -164], [124, -118], [140, -50], [134, 20], [122, 70], [96, 100], [74, 86], [88, 60], [70, 40], [92, 10], [76, -20], [96, -50], [60, -96], [0, -120], [-60, -100]], .75));   // dalgalı kısa saç (arka ve tepe)
  g.strokeStyle = G.gri(.22); g.lineWidth = 6; for (const [y0, x0] of [[-90, 110], [-30, 118], [30, 112]]) { g.beginPath(); g.moveTo(hc[0] + x0, hc[1] + y0); g.quadraticCurveTo(hc[0] + x0 + 18, hc[1] + y0 + 22, hc[0] + x0 - 4, hc[1] + y0 + 40); g.stroke(); }   // saç dalgaları
  g.strokeStyle = G.gri(.88); g.lineWidth = 8; g.beginPath(); g.moveTo(hc[0] - 88, hc[1] - 112); g.quadraticCurveTo(hc[0] + 10, hc[1] - 170, hc[0] + 132, hc[1] - 92); g.stroke(); g.fillStyle = G.gri(.95); g.fill(G.ell([hc[0] + 20, hc[1] - 150], 13, 10));   // taç bandı + taş
  etol(G, hc[0] + 10, hc[1] + 230, 230, -1);
  if (ta) { const sh = [hc[0] + 175, hc[1] + 250], el = [hc[0] + 250, hc[1] + 60 + k * 10], wr = [hc[0] + 70 + k * 18, hc[1] - 150 + k * 22];   // kol: koyu, ayrı yol, uca doğru incelir (opera eldiveni)
    g.fillStyle = G.gri(.05); g.fill(uzuv(G, sh, el, 78, 56)); g.fill(uzuv(G, el, wr, 52, 34)); g.fill(G.ell(wr, 30, 24));
    g.save(); g.translate(wr[0] - 20, wr[1] - 8); g.rotate(-1.15 + k * .15); g.fillStyle = G.gri(.9); g.fillRect(-9, -50, 18, 100); for (let i = 0; i < 11; i++) g.fillRect(-30, -46 + i * 9, 21, 3.5); g.restore(); }   // tarak
  if (o.kiragi) { const q = G.rng(21); g.strokeStyle = G.gri(.97, .85); g.lineWidth = 3; for (let i = 0; i < 90; i++) { const kk = clamp(o.kiragi * 1.3 - q() * .4), sd = q() * 4 | 0, u = q(); if (kk <= 0) continue;
      const [x, y, dx, dy] = [[A[0] + u * A[2], A[1], 0, 1], [A[0] + u * A[2], A[1] + A[3], 0, -1], [A[0], A[1] + u * A[3], 1, 0], [A[0] + A[2], A[1] + u * A[3], -1, 0]][sd], L = (40 + q() * 120) * kk;
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + dx * L + dy * L * .3, y + dy * L + dx * L * .3); g.moveTo(x + dx * L * .5, y + dy * L * .5); g.lineTo(x + dx * L * .7 - dy * L * .2, y + dy * L * .7 - dx * L * .2); g.stroke(); } }
  if (o.bos) { g.fillStyle = G.gri(.55, o.bos); g.fillRect(...A); }
  KOSTUM.sertIsik(G, 1180, 760, 1100, { orta: .8, koyu: .3 });   // lamba (aynanın içinde sağda, kadraj dışı)
  g.restore();
  // ön plan: lamba (kehribar) ve Elina'nın gerçek omzunun koyu kenarı
  const lam = [1290, 880], ab = G.pathOf([[lam[0] - 50, lam[1] - 10], [lam[0] - 34, lam[1] - 130], [lam[0] + 34, lam[1] - 130], [lam[0] + 50, lam[1] - 10]], true, .4);
  g.fillStyle = G.gri(.92); g.fill(ab); G.kirmizi(ab, .9); g.fillStyle = G.gri(.12); g.fillRect(lam[0] - 8, lam[1] - 10, 16, 120);
  g.fillStyle = G.gri(.03); g.fill(G.pathOf([[-200, 1200], [-200, 760], [40, 800], [200, 900], [290, 1200]], true, .6));   // omzun koyu kenarı
  etol(G, 60, 820, 160, 1);
  if (o.masa) o.masa(G, st);
  return { look: { sepia: .22, strength: .36 } }; }

// kürk etol (yakın plan): tüylü yuvarlak dizisi, c merkez, w genişlik
function etol(G, cx, cy, w, f = 1) { const g = G.g, q = G.rng(Math.round(cx)), ust = [], alt = [];   // kürk etol: tek parça, kenarları tüylü şerit (boncuk dizisi değil)
  for (let i = 0; i <= 24; i++) { const u = i / 24, v = (u - .5) * 2, x = cx + v * w * 1.08, y = cy + (v * v) * w * .42, th = w * (.15 + v * v * .1); ust.push([x, y - th * .5 + (q() - .5) * w * .05]); alt.push([x * .97 + cx * .03, y + th * .7 + (q() - .5) * w * .05]); }   // omuz kavsi: ortada yüksek, yanlarda sarkar
  g.fillStyle = G.gri(.03); g.fill(G.pathOf([...ust, ...alt.reverse()], true, .35));
  g.strokeStyle = G.gri(.18, .7); g.lineWidth = Math.max(1, w * .012); for (let i = 0; i < 16; i++) { const x = cx + (q() - .5) * w * 1.9, y = cy + (q() - .3) * w * .1; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (q() - .5) * w * .06, y + w * .05); g.stroke(); } }   // tüy izleri

// yarı ton dekor: duvar kâğıdı (açık/koyu desen), lambri, tavan pervazı; v0 zemin, v1 desen
function duvarKagidi(G, v0, v1, seed = 1) { const g = G.g; G.zemin(v0); g.fillStyle = G.gri(v1, .7);
  for (let r = -1; r < 14; r++) for (let c = -1; c < 18; c++) { const x = c * 96 + (r % 2) * 48, y = r * 96; g.fill(G.pathOf([[x, y - 26], [x + 14, y - 6], [x + 26, y], [x + 14, y + 6], [x, y + 26], [x - 14, y + 6], [x - 26, y], [x - 14, y - 6]], true, .9)); }
  const lg = g.createLinearGradient(0, 0, 0, 120); lg.addColorStop(0, G.gri(.2)); lg.addColorStop(1, G.gri(.2, 0)); g.fillStyle = lg; g.fillRect(-500, -400, 2500, 520); }

// parşömen: o.yan (0..1 yanma), o.mum, o.eller ('ust' köşelerden başparmak), o.satir (yazılma ilerlemesi), o.acil (katlı→açık)
function parsomen(G, st, o = {}) { const g = G.g, t = st.t, u = o.yan ?? 0; G.kamera(o.kamX ?? 720, 560 - st.p * 20, (o.z0 ?? 1.05) + st.p * .06);
  G.zemin(o.zemin ?? .06);
  const mx = 720, my = 980; if (o.mum !== false) { const mh = o.mumH ?? 260; G.mum(mx, my, mh, t, { w: 60, r: 560 }); G.kirmizi(G.pathOf([[mx, my - mh], [mx + 26, my - mh - 40], [mx + Math.sin(t * 9) * 4, my - mh - 120], [mx - 26, my - mh - 40]], true, .9), .85); }
  else { const lg = g.createRadialGradient(720, 470, 40, 720, 470, 700); lg.addColorStop(0, G.gri(1, .5)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080); }
  g.save(); g.translate(720, o.py ?? 470); g.rotate(o.rot ?? -.12);
  const ac_ = o.acil ?? 1, pw = 560, ph = 300 * ac_, kenar = [];
  for (let i = 0; i <= 20; i++) { const x = -pw / 2 + i / 20 * pw; kenar.push([x, ph / 2 - u * 70 * Math.exp(-Math.pow((x - 10) / 160, 2)) + G.noise1(i * .9 + t * .5, 4) * 6 * (u > 0)]); }
  const Pp = G.pathOf([[-pw / 2, -ph / 2], [pw / 2, -ph / 2], ...kenar.slice().reverse()], true, .5); g.fillStyle = G.gri(.86); g.fill(Pp);
  g.strokeStyle = G.gri(.35); g.lineWidth = 3; const q = G.rng(9), ns = Math.floor(6 * ac_), sat = o.satir ?? 1;
  for (let l = 0; l < ns; l++) { const sp = clamp(sat * ns - l); if (sp <= 0) break; g.beginPath(); let x = -pw / 2 + 40; const y = -ph / 2 + 50 + l * 38, end = -pw / 2 + 40 + (pw - 90) * sp; g.moveTo(x, y); while (x < end) { x += 14 + q() * 20; g.lineTo(Math.min(x, end), y + (q() - .5) * 8); } g.stroke(); }
  if (u > 0) { const cg = g.createLinearGradient(0, ph / 2 - 160, 0, ph / 2); cg.addColorStop(0, G.gri(.86, 0)); cg.addColorStop(1, G.gri(.35, .9)); g.save(); g.clip(Pp); g.fillStyle = cg; g.fillRect(-pw / 2, ph / 2 - 160, pw, 200); g.restore();
    const korP = new Path2D(); korP.moveTo(...kenar[0]); for (const p of kenar.slice(1)) korP.lineTo(...p); g.strokeStyle = G.gri(.3); g.lineWidth = 22; g.lineJoin = 'round'; g.stroke(korP);
    G.kirmiziCiz(r => { r.setTransform(g.getTransform()); r.lineWidth = 16; r.lineJoin = 'round'; r.filter = 'blur(3px)'; r.stroke(korP); r.filter = 'none'; }); }
  if (o.eller) for (const [cx, cy, sd] of [[-pw / 2 + 40, -ph / 2 + 10, -1], [pw / 2 - 40, -ph / 2 + 10, 1]]) {   // eller yukarıdan; başparmak önde, parmaklar arkada (alevden uzak)
    g.fillStyle = G.gri(.05); g.fill(uzuv(G, [cx + sd * 180, cy - 520], [cx + sd * 30, cy - 40], 120, 76));
    g.fill(G.pathOf([[cx - 46, cy - 56], [cx + 46, cy - 56], [cx + 52, cy - 10], [cx + 30, cy + 6], [cx - 30, cy + 6], [cx - 52, cy - 10]], true, .6));   // el sırtı
    g.fillStyle = G.gri(.12); g.fill(G.pathOf([[cx - sd * 6, cy - 8], [cx + sd * 4, cy + 46], [cx + sd * 22, cy + 50], [cx + sd * 24, cy - 4]], true, .8)); }   // başparmak parşömenin önünde
  if (o.kalem) { const p = kenar[0], sp = clamp(o.satir ?? 1), lx = -pw / 2 + 40 + (pw - 90) * ((sp * 6) % 1), ly = -ph / 2 + 50 + Math.min(5, Math.floor(sp * 6)) * 38;
    g.strokeStyle = G.gri(.1); g.lineWidth = 8; g.beginPath(); g.moveTo(lx, ly); g.lineTo(lx + 160, ly - 260); g.stroke(); g.fillStyle = G.gri(.75); g.fill(G.pathOf([[lx + 120, ly - 200], [lx + 210, ly - 330], [lx + 230, ly - 300], [lx + 150, ly - 190]], true, .7)); }   // tüy kalem
  g.restore();
  return { look: { sepia: .2, strength: .32 } }; }

// yakın profil (motor yükseltmesi): aynadaki profil yolunun aynısı; o.sac: 'janek' | 'kristina' | 'kiz' ; o.isik: 'sag' | 'alt' (alev)
function profil(G, st, o = {}) { const g = G.g, c = o.c || [760, 470], f = o.f ?? -1, sc = o.sc ?? 1.15; G.kamera(720, 540, (o.z ?? 1.04) + st.p * .06);
  G.zemin(o.zemin ?? .46); const lg = g.createRadialGradient(c[0] + 420 * -f, 380, 30, c[0] + 420 * -f, 380, 1000); lg.addColorStop(0, G.gri(1, .55)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080);
  const H = (pts, sm = .7) => G.pathOf(pts.map(([x, y]) => [c[0] + x * sc * -f, c[1] + y * sc]), true, sm);
  g.fillStyle = G.gri(o.giysi ?? .03); g.fill(H([[-270, 900], [-240, 250], [-120, 172], [130, 168], [260, 240], [300, 900]], .5));
  if (o.yaka) { g.fillStyle = G.gri(.82); g.fill(H([[-30, 172], [0, 250], [34, 172]], .2)); g.fillStyle = G.gri(.05); g.fill(H([[-8, 182], [8, 182], [5, 250], [0, 260], [-5, 250]], .2)); }   // gömlek yakası + kravat
  g.fillStyle = G.gri(.03); g.fill(H([[-20, 104], [-18, 190], [46, 182], [50, 104]], .4));
  g.fill(H([[118, -40], [108, -112], [58, -160], [-10, -172], [-68, -144], [-98, -96], [-108, -44], [-104, -22], [-128, 14], [-110, 30], [-106, 44], [-114, 58], [-102, 70], [-106, 86], [-84, 110], [-34, 122], [30, 116], [92, 80], [120, 20]]));
  g.fillStyle = G.gri(.0);
  if (o.sac === 'janek') g.fill(H([[-96, -100], [-60, -160], [10, -184], [80, -160], [126, -110], [130, -40], [112, 10], [100, -30], [70, -90], [20, -126], [-40, -118], [-80, -96]], .7));   // kısa, yana taranmış
  else if (o.sac === 'kristina') { g.fill(H([[-92, -104], [-60, -150], [0, -178], [70, -164], [124, -118], [140, -50], [134, 20], [122, 60], [100, 70], [96, 30], [80, -20], [60, -96], [0, -120], [-60, -100]], .75));
    g.fillStyle = G.gri(.62); g.fill(H([[96, -96], [150, -130], [146, -70], [104, -78]], .6)); g.fill(H([[100, -80], [148, -40], [114, -46]], .6)); }   // kurdele: ensede, yanda
  else if (o.sac === 'kiz') { g.fill(H([[-92, -104], [-60, -150], [0, -178], [70, -164], [124, -118], [140, -50], [136, 40], [130, 160], [110, 340 + Math.sin(st.t) * 6], [80, 330], [96, 150], [90, 40], [70, -40], [60, -96], [0, -120], [-60, -100]], .75)); }   // uzun örgü
  if (o.alev) G.kirmiziCiz(r => { const ag = r.createRadialGradient(c[0] + 120, 1100, 20, c[0] + 120, 1100, 560); ag.addColorStop(0, 'rgba(205,128,38,.55)'); ag.addColorStop(1, 'rgba(205,128,38,0)'); r.fillStyle = ag; r.fillRect(0, 480, 1440, 600); });   // alttan mum ışığı (tek vurgu rengi)
  
  return { look: { sepia: .22, strength: .34 } }; }
// ara yazı kartı (aynı aile: Cormorant italik söz + Cinzel kişi adı)
const Lq = (text, at, o = {}) => ({ text, at: at == null ? null : AT(at), size: 86, font: 'Cormorant Garamond', italic: true, weight: 600, ...o });
const Ls = (text, at, o = {}) => ({ text, at: at == null ? null : AT(at), size: 30, font: 'Cinzel', spacing: 6, ...o });
const KART = (id, at, lines, o = {}) => P(id, at, kartFn(lines, o), 'K');

// ── plan listesi (planlar.md) ──
function initSahne() {
  const W = (id, w, n = 0) => Wd(id, w, n), E = id => Se(id);
  // A Kanca
  P('P01', 0, (G, st) => salyangoz(G, st, { u: st.p * .5, kam: [560, 700, 1.25, 1.35], kx: 60, x0: 300, yol: 120 }), 'Y');
  P('P02', W('A02', 'dokunmazsa'), (G, st) => salyangoz(G, st, { u: .15 + st.p * .25, ayak: true, kam: [760, 600, 1, 1.06] }), 'O');
  P('P03', S('A03'), (G, st) => ayna(G, st, { z0: 1.1 }), 'Y');
  P('P04', S('A04'), (G, st) => tiyatro(G, st, { perde: lerp(0, 1, ss(st.lt / 3)), isik: [720], seyirci: true, kam: [720, 560, 1.08, 1], ic: G2 => { const g2 = G2.g, a = acS(st, W('A04', 'makropulos'), .8); g2.fillStyle = G2.gri(.92, a); g2.font = '700 76px Cinzel'; g2.textAlign = 'center'; g2.letterSpacing = '8px'; g2.fillText('VĚC MAKROPULOS', 720, 420); g2.font = '500 34px Cinzel'; g2.fillText('KAREL ČAPEK · 1922', 720, 490); g2.letterSpacing = '0px'; } }), 'G');
  P('P05', S('A05'), (G, st) => salyangoz(G, st, { u: .3 + st.p * .2, ayak: 'topuklu', fx: 1150, kam: [800, 600, 1, 1.08] }), 'O');
  // B Prag
  P('P06', S('B01'), (G, st) => prag(G, st, { pen: 0 }), 'G');
  P('P07', S('B02'), (G, st) => parsomen(G, st, { mum: true, satir: st.p * 1.1, kalem: true, rot: -.05 }), 'A');
  P('P08', S('B03'), (G, st) => { const g = G.g; G.kamera(720 + st.p * 30, 560, 1.02 + st.p * .05); G.zemin(.5); g.fillStyle = G.gri(.4); g.fillRect(-200, 820, 1900, 400);
    for (const x of [200, 1240]) { g.fillStyle = G.gri(.3); g.fillRect(x - 40, 100, 80, 720); }
    imparator(G, 900, 830, 420, st.t, { f: -1, kol: st.t > W('B03', 'önce') ? 'isaret' : 'onde' });
    G.figur({ kind: 'erkek', x: 470, y: 830, s: 400, f: 1, lean: .25 + Math.sin(st.t) * .02, kol: 'tut', sapka: false, pelerin: true, t: st.t, v: .14 });
    return { look: { sepia: .24, strength: .34 } }; }, 'O');
  KART('P09', W('B03', 'önce') - .1, [Lq('Önce kızında dene.', W('B03', 'önce')), { text: '', size: 30 }, Ls('İMPARATOR · ELİNA\'NIN AKTARIMIYLA', W('B03', 'önce') + .6, { size: 26 })]);
  P('P10', S('B04'), (G, st) => profil(G, st, { sac: 'kiz', giysi: .05, f: 1 }), 'Y');
  P('P11', S('B05'), (G, st) => { const g = G.g; G.kamera(720 - st.p * 40, 600, 1.02); G.zemin(.24); g.fillStyle = G.gri(.2); g.fillRect(-200, 820, 1900, 400);
    g.fillStyle = G.gri(.42); g.fillRect(260, 620, 720, 90); g.fillStyle = G.gri(.18); g.fillRect(250, 450, 40, 380); g.fillRect(950, 520, 40, 310); g.fillStyle = G.gri(.75); g.fill(G.pathOf([[300, 620], [940, 610], [960, 650], [300, 660]], true, .4));
    g.fillStyle = G.gri(.12); g.fill(G.pathOf([[330, 615], [380, 585], [430, 600], [520, 595], [900, 600], [940, 612], [330, 625]], true, .6)); g.fill(G.ell([360, 590], 30, 26));   // yatan kız (örtü altında)
    { const lx = 1180, ly = 700, fl = 1 + Math.sin(st.t * 7) * .04; g.fillStyle = G.gri(.14); g.fillRect(1120, ly, 130, 16); g.fillRect(1170, ly + 16, 30, 130);   // merkez notu: mumlar yerine tek gece lambası (başucu ritüeli okunmasın)
      g.fillStyle = G.gri(.22); g.fill(G.ell([lx, ly - 18], 34, 20)); g.fillStyle = G.gri(.7, .55); g.fill(G.pathOf([[lx - 16, ly - 30], [lx - 22, ly - 80], [lx - 10, ly - 120], [lx + 10, ly - 120], [lx + 22, ly - 80], [lx + 16, ly - 30]], true, .6));
      const P = G.pathOf([[lx, ly - 50], [lx + 8 * fl, ly - 66], [lx, ly - 90 * fl], [lx - 8 * fl, ly - 66]], true, .9); g.fillStyle = G.gri(.95); g.fill(P); G.kirmizi(P, .85);
      const lg = g.createRadialGradient(lx, ly - 70, 10, lx, ly - 70, 420); lg.addColorStop(0, G.gri(1, .35 * fl)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(lx - 420, ly - 490, 840, 840); }
    G.figur({ kind: 'erkek', x: 1010, y: 830, s: 380, f: -1, poz: 'otur', kol: 'tut', sapka: false, pelerin: true, t: st.t, v: .1 });
    return { look: { sepia: .24, strength: .34 } }; }, 'O');
  P('P12', S('B06'), (G, st) => prag(G, st, { gece: true, pen: 1 - acS(st, W('B06', 'kuleye'), 1.2) * .0 + 0, fener: clamp((st.t - W('B06', 'elina')) / 6) }), 'G');
  P('P13', S('B07'), (G, st) => { const g = G.g; G.kamera(720, 540, 1.05 + st.p * .05); G.zemin(.66);
    G.yumusak(10, G2 => { const r = BOYA.figur(G2, { kind: 'erkek', x: 1040 + st.p * 30, y: 1080, s: 900, f: -1, kol: 'onde', sakal: true, sapka: false, pelerin: true, t: st.t, v: .1 }); const c = r.HB(.01, -.07), s = 900;
      G2.g.fillStyle = G2.gri(.1); G2.g.fill(G2.pathOf([[c[0] - s * .045, c[1] + s * .01], [c[0] - s * .045, c[1] - s * .03], [c[0] - s * .025, c[1] - s * .012], [c[0], c[1] - s * .04], [c[0] + s * .025, c[1] - s * .012], [c[0] + s * .045, c[1] - s * .03], [c[0] + s * .045, c[1] + s * .01]], true, .2)); }, .55);   // duvarda ayakta imparatorun gölgesi (taçlı)
    kiz1600(G, { x: 480, y: 1000, s: 820, f: 1, kol: 'egik', t: st.t, v: .1 });
    return { look: { sepia: .24, strength: .34 } }; }, 'Y');
  // C Üç yüz yıl
  P('P14', S('C01'), (G, st) => { const g = G.g; G.kamera(720, 560, 1); const yil = Math.floor(lerp(0, 5, st.p)); G.zemin([.55, .5, .62, .45, .58, .52][yil]);
    const q = G.rng(30 + yil); for (let i = 0; i < 7; i++) { g.fillStyle = G.gri(.2 + q() * .2); const h = 200 + q() * 380; g.fillRect(i * 230 - 60, 820 - h, 170, h); if (yil % 2) g.fill(G.polyP([[i * 230 - 70, 820 - h], [i * 230 + 25, 820 - h - 80], [i * 230 + 120, 820 - h]])); }
    g.fillStyle = G.gri(.3); g.fillRect(-200, 820, 1900, 400);
    kadin(G, { x: 720, y: 830, s: 640, f: 1, kol: -.2, kol2: -.15, sac: 'diva', donem: true, elbise: [.34, .5, .26, .42, .3, .46][yil], v: .08 });
    return { look: { sepia: .22, strength: .34 } }; }, 'O');
  P('P15', S('C02'), (G, st) => { const g = G.g; G.kamera(720, 520, 1); G.zemin(.08); const ad = [['ELINA MAKROPULOS', '1585'], ['ELLIAN MACGREGOR', ''], ['EUGENIA MONTEZ', ''], ['JEKATERINA MYŠKINA', ''], ['ELSA MÜLLER', ''], ['EMILIA MARTY', '1922']];
    const at = [W('C02', 'elina'), W('C02', 'elyan'), W('C02', 'öjenya'), W('C02', 'öjenya') + 1.2, W('C02', 'öjenya') + 2.0, W('C02', 'ad') ];
    g.textAlign = 'center'; g.textBaseline = 'middle';
    ad.forEach(([a, y], i) => { const v = clamp((st.t - at[i]) / .5); if (v <= 0) return; const yy = 210 + i * 92; g.font = '600 66px Cinzel'; g.letterSpacing = '6px'; g.fillStyle = G.gri(.9, v); g.fillText(a, 720, yy); g.letterSpacing = '0px';
      if (st.t > W('C02', 'harfler') - .2) { const w = g.measureText(a).width, sp = a.indexOf(' '); g.fillStyle = G.gri(.98, v); } });
    const em = clamp((st.t - W('C02', 'harfler')) / .8); if (em > 0) { g.font = '700 150px Cinzel'; g.fillStyle = G.gri(.95, em); g.fillText('E · M', 720, 880 - 40 * (1 - em)); }
    return { look: { sepia: .2, strength: .28 } }; }, 'K');
  P('P15b', W('C02', 'ad'), (G, st) => { const g = G.g; G.kamera(720, 540, 1.25 + st.p * .1); G.zemin(.2); const lg = g.createRadialGradient(720, 520, 20, 720, 520, 600); lg.addColorStop(0, G.gri(1, .45)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080);
    g.fillStyle = G.gri(.82); g.fillRect(380, 300, 680, 480); const bas = acS(st, W('C02', 'harfler'), .6); G.muhur(720, 540, 110 * (1.3 - .3 * bas), { renk: false, seed: 3 });
    g.fillStyle = G.gri(.18, bas); g.font = '700 110px Cinzel'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('E·M', 720, 545);
    return { look: { sepia: .22, strength: .32 } }; }, 'A');
  P('P16', S('C03'), (G, st) => { const g = G.g; G.kamera(720, 600, 1.08 + st.p * .1); duvarKagidi(G, .3, .26, 7); g.fillStyle = G.gri(.18); g.fillRect(-300, 760, 2100, 600);   // merkez notu: aynanın yerine nesne. Bavul, pirinç levhada E. M. (adlar değişir, baş harfler kalır)
    g.fillStyle = G.gri(.1); g.fill(G.ell([720, 900], 520, 40)); const x0 = 300, y0 = 440, w = 840, h = 420; g.fillStyle = G.gri(.2); g.fillRect(x0, y0, w, h); g.fillStyle = G.gri(.26); g.fill(G.pathOf([[x0, y0], [x0 + 60, y0 - 70], [x0 + w - 60, y0 - 70], [x0 + w, y0]], true, .3));
    g.fillStyle = G.gri(.1); for (const x of [x0 + 150, x0 + w - 190]) g.fillRect(x, y0 - 60, 40, h + 60); g.fillStyle = G.gri(.45); for (const x of [x0 + 150, x0 + w - 190]) g.fillRect(x - 6, y0 + 150, 52, 40);
    g.strokeStyle = G.gri(.32); g.lineWidth = 4; g.strokeRect(x0 + 12, y0 + 12, w - 24, h - 24); g.fillStyle = G.gri(.55); for (const [x, y] of [[x0, y0], [x0 + w - 30, y0], [x0, y0 + h - 30], [x0 + w - 30, y0 + h - 30]]) g.fillRect(x, y, 30, 30);
    g.fillStyle = G.gri(.62); g.fillRect(620, 560, 200, 110); g.strokeStyle = G.gri(.3); g.lineWidth = 3; g.strokeRect(630, 570, 180, 90); g.fillStyle = G.gri(.14); g.font = '700 64px Cinzel'; g.textAlign = 'center'; g.fillText('E. M.', 720, 640);
    g.fillStyle = G.gri(.75, .9); g.font = 'italic 600 44px "Cormorant Garamond"'; const ad = ['Elina Makropulos', 'Ellian MacGregor', 'Eugenia Montez', 'Emilia Marty'][Math.min(3, Math.floor(st.lt / 1.1))]; g.fillText(ad, 720, 400);
    KOSTUM.sertIsik(G, 1100, 200, 1300, { orta: .82, koyu: .35 }); return { look: { sepia: .22, strength: .34 } }; }, 'A');
  P('P17', S('C04'), (G, st) => tiyatro(G, st, { isik: [720], seyirci: true, kam: [720, 580, 1, 1.04], ic: (G2, s2) => { const n = Math.floor(s2.lt * .9), egil = (s2.lt * .9) % 1 < .5 ? .3 * Math.sin(((s2.lt * .9) % 1) * 2 * Math.PI) : 0;
    kadin(G2, { x: 720, y: 750, s: 420, f: 1, kol: -2.4, kol2: -2.0, kolB: -1.0, sac: 'diva', elbise: .62, egil: egil * .05, v: .08 });
    const q = G2.rng(4); for (let i = 0; i < Math.min(12, n * 2); i++) { const x = 380 + q() * 680, y = 740 + q() * 20; G2.g.fillStyle = G2.gri(.85); G2.g.fill(G2.ell([x, y], 14, 6)); } } }), 'G');
  P('P18', S('C05'), (G, st) => tiyatro(G, st, { bos: true, isik: [600], kam: [640, 600, 1.15, 1.2], kx: 30, ic: G2 => { const g2 = G2.g; g2.fillStyle = G2.gri(.24); g2.fillRect(470, 560, 260, 180); g2.fill(G2.polyP([[470, 560], [520, 430], [680, 430], [730, 560]]));   // sahne tahtı (dekor)
    kadin(G2, { x: 560, y: 742, s: 330, f: 1, kol: -.9, kol2: -1.4, sac: 'kurdele', elbise: .6, v: .1 });
    adam(G2, { x: 690, kim: 'janek', y: 742, s: 360, f: -1, kol: 'onde', t: st.t, v: .12 }); } }), 'O');
  P('P19', S('C06'), (G, st) => profil(G, st, { sac: 'janek', giysi: .02, yaka: true }), 'Y');
  P('P20', S('C07'), (G, st) => { const g = G.g; G.kamera(720, 560 - st.p * 30, 1.1 + st.p * .1); G.zemin(.2); const lg = g.createRadialGradient(720, 520, 20, 720, 520, 600); lg.addColorStop(0, G.gri(1, .45)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080);
    g.save(); g.translate(720, 540); g.rotate(-.06); g.fillStyle = G.gri(.82); g.fillRect(-300, -170, 600, 340); g.strokeStyle = G.gri(.45); g.lineWidth = 4; g.beginPath(); g.moveTo(-300, -170); g.lineTo(0, 30); g.lineTo(300, -170); g.stroke();
    G.muhur(0, 30, 46, { renk: false, seed: 7 }); g.fillStyle = G.gri(.25); g.restore();   // Fable: çevirisiz Çekçe satır kaldırıldı
    return { look: { sepia: .22, strength: .32 } }; }, 'A');
  P('P21', S('C08'), (G, st) => { const g = G.g; G.kamera(720 - st.p * 40, 560, 1.02); G.zemin(.5); g.fillStyle = G.gri(.38); g.fillRect(-200, 820, 1900, 400);
    g.fillStyle = G.gri(.16); g.fillRect(860, 380, 360, 440); g.fillStyle = G.gri(.24); g.fillRect(880, 400, 320, 400); g.fillStyle = G.gri(.5); g.fill(G.ell([1040, 600], 40, 40)); g.fillStyle = G.gri(.16); g.fill(G.ell([1040, 600], 24, 24));
    adam(G, { x: 620, kim: 'prus', y: 830, s: 440, f: 1, kol: 'yan', t: st.t, v: .1 });
    return { look: { sepia: .22, strength: .34 } }; }, 'O');
  // D Saç tarama (bedel)
  P('P22', S('D01'), (G, st) => tiyatro(G, st, { bos: true, isik: [720], kam: [720, 560, 1, 1.04], ic: G2 => { const g2 = G2.g; g2.fillStyle = G2.gri(.24); g2.fillRect(590, 560, 260, 180); g2.fill(G2.polyP([[590, 560], [640, 430], [800, 430], [850, 560]]));
    kadin(G2, { x: 720, y: 742, s: 340, f: -1, kol: -1.2, kol2: -1.6, sac: 'diva', elbise: .3, v: .08 });
    adam(G2, { x: 480, kim: 'janek', y: 742, s: 340, f: 1, kol: 'onde', t: st.t, v: .12 });
    const pr = acS(st, W('D01', 'gölgeden'), 1.5); if (pr > 0) adam(G2, { x: lerp(1180, 980, pr), kim: 'prus', y: 742, s: 400, f: -1, kol: 'yan', t: st.t, v: .08 }); } }), 'G');
  P('P23', S('D02'), (G, st) => otel(G, st, { ic: G2 => { adam(G2, { x: 330, kim: 'prus', y: 840, s: 470, f: 1, kol: 'yan', t: st.t, v: .1 }); kadin(G2, { x: 820, y: 840, s: 420, f: -1, kol: -1.0, kol2: -1.2, tut: true, sac: 'diva', elbise: .55, v: .1 }); } }), 'O');
  KART('P24', W('D02', 'buz') - .1, [Lq('Buz gibiydiniz;', W('D02', 'buz')), Lq('sanki ölü bir kadını tutuyordum.', W('D02', 'sanki')), { text: '', size: 30 }, Ls('PRUS', W('D02', 'sanki') + .8)]);
  P('P25', S('D03'), (G, st) => { const g = G.g; G.kamera(720 + st.p * 50, 520, 1.02); G.gok(500, { ust: .12, alt: .3 }); g.fillStyle = G.gri(.14); g.fillRect(200, 120, 900, 700);
    for (let r = 0; r < 4; r++) for (let c = 0; c < 6; c++) { const on = (r * 5 + c * 3) % 4 === 0; g.fillStyle = G.gri(on ? .8 : .22); g.fillRect(250 + c * 140, 170 + r * 130, 60, 80); }
    g.fillStyle = G.gri(.3); g.fillRect(-200, 820, 1900, 400); g.fillStyle = G.gri(.08); g.fillRect(1180, 380, 14, 440); const lamp = G.ell([1187, 370], 22, 26); g.fillStyle = G.gri(.92); g.fill(lamp);
    const lg = g.createRadialGradient(1187, 700, 20, 1187, 700, 300); lg.addColorStop(0, G.gri(1, .45)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(887, 400, 600, 600);
    const git = acS(st, W('D03', 'eve'), 1.5); if (git < 1) adam(G, { x: 1240 + git * 260, kim: 'janek', y: 830, s: 330, f: git > 0 ? 1 : -1, kol: 'yan', t: st.t, v: .06 });   // Janek fenerin altında bekler, sonra gider (sahne dışı)
    return { look: { sepia: .22, strength: .36 }, karart: acS(st, W('D03', 'kendini'), 2) * .35 }; }, 'G');
  P('P26', S('D04'), (G, st) => otel(G, st, { kam: [600, 560, 1.15, 1.2], ic: G2 => { const s = Math.sin(st.t * 6) * .01; adam(G2, { x: 520, kim: 'prus', y: 840, s: 520, f: 1, kol: 'yanak', lean: .08 + s, mektup: true, t: st.t, v: .1 }); } }), 'O');
  P('P27', S('D05'), (G, st) => ayna(G, st, {}), 'Y');
  P('P28', S('D06'), (G, st) => otel(G, st, { ic: G2 => { const b = acS(st, W('D06', 'bağırıyor'), .5); adam(G2, { x: 360, kim: 'prus', y: 840, s: 480, f: 1, kol: 'yan', lean: b * .06, t: st.t, v: .1 });   // Fable E1: kalkık kol + koyu tarak 'şakakta silah' okunuyordu; kollar indi
    kadin(G2, { x: 860, y: 840, s: 430, f: -1, kol: -.25, kol2: -.15 + Math.sin(st.t * 1.5) * .05, sac: 'diva', elbise: .55, v: .1 }); } }), 'O');
  KART('P29', W('D07', 'üç') - .3, [Lq('337 yıl,', W('D07', 'üç')), Lq('ve hiçbir şey.', W('D07', 'hiçbir')), { text: '', size: 30 }, Ls('KURYE', W('D07', 'hiçbir') + .8)]);
  P('P30', W('D07', 'karşımda'), (G, st) => otel(G, st, { kam: [720, 560, .96, .99], ic: G2 => { adam(G2, { x: 330, kim: 'prus', y: 840, s: 440, f: 1, kol: 'yan', lean: -.04, t: st.t, v: .1 }); kadin(G2, { x: 980, y: 840, s: 400, f: 1, kol: -.2, kol2: -.1, sac: 'diva', elbise: .55, v: .1 }); } }), 'G');   // merkez notu: ayna yerine geniş; Elina sırtı dönük, kıpırtısız
  // E Adı olmayan şey
  P('P31', S('E01'), (G, st) => parsomen(G, st, { mum: false, acil: lerp(.15, 1, eio(clamp(st.lt / 2.5))), rot: -.04 }), 'A');
  P('P32', S('E02'), (G, st) => ayna(G, st, { tara: 0, yakin: 2.5, kiragi: acS(st, W('E02', 'dokunun'), 3) }), 'Y');
  P('P33', S('E03'), (G, st) => buro(G, st, { koyu: true, kisiler: G2 => { MASA(G2); const d = acS(st, S('E03') + 1.2, 1.4), u = acS(st, W('E03', 'uyandığında'), 1.5);
    adam(G2, { x: 900, y: 838, s: 360, f: -1, poz: 'otur', kol: 'yaz', t: st.t, v: .1 }); adam(G2, { x: 660, y: 842, s: 340, f: 1, lean: .16, kol: 'onde', baston: true, t: st.t, v: .16 });
    if (u < .5) kadin(G2, { x: 1080, y: 840 + d * 60, s: 420 * (1 - d * .4), f: -1, kol: -.4, kol2: -.2, sac: 'diva', elbise: .4, egil: d * .1, v: .08 });
    else { G2.g.save(); G2.g.globalAlpha = .8; kadin(G2, { x: 1280, y: 840, s: 440, f: -1, kol: -.3, kol2: -.2, sac: 'diva', elbise: .5, v: .2 }); G2.g.fillStyle = G2.gri(.9); G2.g.fillRect(1250, 452, 60, 22); G2.g.restore(); } } }), 'G');
  KART('P34', S('E04') + 1.5, [Lq('Can sıkıntısı…', W('E04', 'can')), Lq('hayır, o da değil.', W('E04', 'hayır')), { text: '', size: 30 }, Ls('ELİNA', W('E04', 'hayır') + .6)]);
  P('P35', S('E05'), (G, st) => tiyatro(G, st, { isik: [720], seyirci: true, kam: [720, 600, 1.2, 1.26], ic: G2 => kadin(G2, { x: 720, y: 750, s: 400, f: 1, kol: -.25, kol2: -.1, egil: .12 * Math.max(0, Math.sin(st.t * 1.3)), sac: 'diva', elbise: .5, v: .08 }) }), 'O');   // merkez notu: ayna yerine sahnede selam veren uzak Elina
  KART('P36', S('E06') - .1, [Lq('Şarkı söylemek,', S('E06')), Lq('susmakla aynı.', W('E06', 'susmakla')), { text: '', size: 30 }, Ls('ELİNA', W('E06', 'her') )]);
  P('P37', S('E07'), (G, st) => buro(G, st, { kisiler: G2 => { const s = 380; adam(G2, { x: 560, y: 840, s, f: 1, kol: 'yan', dosya: true, t: st.t, v: .14 }); adam(G2, { x: 700, y: 842, s: 340, f: 1, lean: .16, kol: 'onde', baston: true, t: st.t, v: .16 });
    adam(G2, { x: 820, kim: 'avukat', y: 840, s: 370, f: 1, kol: 'yan', t: st.t, v: .12 }); adam(G2, { x: 940, kim: 'gregor', y: 840, s: 400, f: 1, kol: 'yan', t: st.t, v: .14 }); adam(G2, { x: 1050, kim: 'prus', y: 840, s: 420, f: 1, kol: 'onde', t: st.t, v: .08 });
    kadin(G2, { x: 1290, y: 840, s: 440, f: -1, kol: -1.4 - Math.sin(st.t) * .2, kol2: -1.6, sac: 'diva', elbise: .5, v: .1 }); } }), 'O');
  P('P38', S('E08'), (G, st) => { const g = G.g; G.kamera(720, 600, 1.15 + st.p * .05); G.zemin(.22); const lg = g.createRadialGradient(720, 400, 20, 720, 400, 700); lg.addColorStop(0, G.gri(1, .45)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080);
    const a = Math.sin(st.t * .9) * .01; g.fillStyle = G.gri(.12); g.fillRect(712, 340, 16, 480); g.fill(G.polyP([[600, 830], [840, 830], [760, 800], [680, 800]]));   // terazi: kollar hiç oynamaz
    g.save(); g.translate(720, 350); g.rotate(a); g.fillRect(-300, -8, 600, 16); for (const sd of [-1, 1]) { g.strokeStyle = G.gri(.12); g.lineWidth = 4; g.beginPath(); g.moveTo(sd * 290, 0); g.lineTo(sd * 220, 200); g.moveTo(sd * 290, 0); g.lineTo(sd * 360, 200); g.stroke(); g.fill(G.pathOf([[sd * 200, 200], [sd * 380, 200], [sd * 340, 230], [sd * 240, 230]], true, .5)); } g.restore();
    g.save(); g.translate(720 - 290, 550 + a * 300); g.rotate(-.1); g.fillStyle = G.gri(.9); g.fillRect(-70, -40, 140, 40); g.restore();   // Janek'in mektubu: bir kefede, kefe inmez
    return { look: { sepia: .22, strength: .32 } }; }, 'A');
  // F Dönüş
  P('P39', S('F01'), (G, st) => otel(G, st, { gece: true, kam: [720, 560, .96, 1.0], lamba: .6, ic: G2 => { adam(G2, { x: 420, kim: 'prus', y: 840, s: 480, f: 1, kol: 'onde', t: st.t, v: .1 }); kadin(G2, { x: 900, y: 840, s: 430, f: -1, kol: -.3, kol2: -.1, sac: 'diva', elbise: .5, v: .1 }); } }), 'G');
  P('P40', S('F02'), (G, st) => ayna(G, st, { tara: 0, egik: acS(st, W('F02', 'çünkü'), 1.2), yakin: 2.1 }), 'Y');
  KART('P41', W('F02', 'çünkü') - .1, [Lq('Çünkü ölümden', W('F02', 'çünkü')), Lq('çok korkuyorum.', W('F02', 'çok')), { text: '', size: 30 }, Ls('ELİNA', W('F02', 'çok') + .8)]);
  P('P42', S('F03'), (G, st) => otel(G, st, { gece: true, kam: [760, 560, 1.12, 1.08], lamba: .5, ic: G2 => { adam(G2, { x: 520, kim: 'prus', y: 840, s: 480, f: 1, kol: 'yan', lean: -.03, t: st.t, v: .1 }); kadin(G2, { x: 860, y: 840, s: 430, f: -1, kol: -.2, kol2: -.1, egil: .02, sac: 'diva', elbise: .5, v: .1 }); } }), 'O');
  P('P43', S('F04'), (G, st) => parsomen(G, st, { mum: true, acil: .0001, zemin: .1, py: 380 }), 'A');
  P('P44', S('F05'), (G, st) => salyangoz(G, st, { zemin: 'hali', u: st.p, ayak: 'topuklu', fx: 1100, kam: [760, 620, 1.05, 1.1], sc: .8, x0: 250, yol: 200 }), 'Y');
  // G Formül
  P('P45', S('G01'), (G, st) => buro(G, st, { koyu: true, kisiler: G2 => { kadin(G2, { x: 780, y: 840, s: 440, f: -1, kol: -.4, kol2: -.2, sac: 'diva', elbise: .5, v: .1 }); kadin(G2, { x: 520, y: 840, s: 380, f: 1, kol: -.2, kol2: -.1, sac: 'kurdele', elbise: .66, v: .12 }); } }), 'O');
  P('P46', S('G02'), (G, st) => profil(G, st, { sac: 'kristina', giysi: .2 }), 'Y');
  P('P47', S('G03'), (G, st) => buro(G, st, { koyu: true, kam: [700, 560, 1.15, 1.2], kisiler: G2 => { kadin(G2, { x: 800, y: 840, s: 440, f: -1, kol: -.6 - Math.sin(st.t * 1.3) * .1, kol2: -.4, sac: 'diva', elbise: .5, v: .1 }); kadin(G2, { x: 560, y: 840, s: 380, f: 1, kol: -.2, kol2: -.1, sac: 'kurdele', elbise: .66, v: .12 }); } }), 'O');
  P('P48', S('G04'), (G, st) => parsomen(G, st, { mum: false, acil: lerp(.12, 1, eio(clamp(st.lt / 3))), rot: .05, eller: true }), 'A');
  KART('P49', W('G05', 'bu'), [Lq('Ben artık istemiyorum.', W('G05', 'ben')), { text: '', size: 30 }, Ls('ELİNA', W('G05', 'ben') + 1)]);
  const RET = (G, st, kac) => buro(G, st, { kam: [760, 560, 1.0, 1.04], kisiler: G2 => { const r = i => acS(st, kac[i], .8) * 40;
    adam(G2, { x: 470 - r(3), y: 840, s: 380, f: 1, kol: 'yan', dosya: true, t: st.t, v: .14 }); adam(G2, { x: 600 - r(1), y: 842, s: 340, f: 1, lean: .16, kol: 'onde', baston: true, t: st.t, v: .16 });
    adam(G2, { x: 730 - r(0), kim: 'gregor', y: 840, s: 400, f: 1, kol: 'yan', t: st.t, v: .14 }); adam(G2, { x: 850 - r(2), kim: 'avukat', y: 840, s: 370, f: 1, kol: 'yan', t: st.t, v: .12 }); adam(G2, { x: 970 - r(4), kim: 'prus', y: 840, s: 430, f: 1, kol: 'onde', t: st.t, v: .08 });
    kadin(G2, { x: 1200, y: 840, s: 440, f: -1, kol: -1.5, kol2: -1.55, tut: true, tutA: .1, sac: 'diva', elbise: .5, v: .1 }); } });
  const KAC = [W('G06', 'torununun'), W('G07', 'istemem'), W('G08', 'avukat'), W('G08', 'kâtibi'), W('G08', 'evet')];
  P('P50', S('G06'), (G, st) => RET(G, st, KAC), 'G');
  P('P51', S('G07'), (G, st) => { const g = G.g; G.kamera(640, 520, 1.25 + st.p * .05); const o = buro(G, st, { kam: [600, 520, 1.3, 1.34], kisiler: G2 => { adam(G2, { x: 600 - acS(st, KAC[1], .8) * 40, y: 842, s: 340, f: 1, lean: .16, kol: 'onde', baston: true, t: st.t, v: .16 }); } }); return o; }, 'O');
  P('P52', S('G08'), (G, st) => RET(G, st, KAC), 'G');
  P('P53', S('G09'), (G, st) => parsomen(G, st, { mum: false, acil: 1, zemin: .1, z0: 1.0, rot: .03 }), 'A');   // merkez notu: ayna yerine masada kimsenin almadığı parşömen
  P('P54', S('G10'), (G, st) => buro(G, st, { koyu: true, kam: [800, 560, 1.12, 1.16], kisiler: G2 => { const u = acS(st, W('G10', 'al', 1), 1.2); kadin(G2, { x: 900, y: 840, s: 440, f: -1, kol: -1.5, kol2: -1.55, tut: u < .9, sac: 'diva', elbise: .5, v: .1 }); kadin(G2, { x: 640, y: 840, s: 380, f: 1, kol: lerp(-.2, -1.3, u), kol2: lerp(-.1, -1.5, u), tut: u >= .9, sac: 'kurdele', elbise: .66, v: .12 }); } }), 'O');
  P('P55', S('G11'), (G, st) => parsomen(G, st, { eller: true, yan: clamp((st.t - W('G11', 'alevine')) / 10) }), 'A');
  P('P56', S('G12'), (G, st) => profil(G, st, { sac: 'kristina', giysi: .2, alev: true, zemin: .3 }), 'Y');
  P('P57', S('G13'), (G, st) => buro(G, st, { koyu: true, kam: [760, 560, 1.0, 1.03], kisiler: G2 => { const k = acS(st, S('G13'), .6), d = acS(st, W('G13', 'prus'), .8);
    for (const [x, v, km] of [[560, .14, 'gregor'], [700, .12, 'avukat'], [820, .14, 'katip']]) adam(G2, { x: x + k * 60 - d * 40, kim: km, y: 840, s: 390, f: 1, kol: k > .5 && d < .5 ? 'uzat' : 'yan', t: st.t, v });
    adam(G2, { x: 1000, kim: 'prus', y: 840, s: 430, f: -1, kol: d > .3 ? 'uzat' : 'yan', t: st.t, v: .08 });
    kadin(G2, { x: 1200, y: 840, s: 380, f: -1, kol: -1.4, kol2: -1.5, sac: 'kurdele', elbise: .66, v: .12 }); const fl = G2.ell([1110, 610], 10, 22); G2.g.fillStyle = G2.gri(.95); G2.g.fill(fl); G2.kirmizi(fl, .9); } }), 'G');
  P('P58', S('G14'), (G, st) => parsomen(G, st, { eller: true, yan: .5 + st.p * .5, z0: 1.15 }), 'A');
  P('P59', S('G15'), (G, st) => buro(G, st, { koyu: true, kam: [900, 560, 1.15, 1.2], kisiler: G2 => { MASA(G2); adam(G2, { x: 900, y: 838, s: 360, f: -1, poz: 'otur', kol: 'yaz', lean: .05, t: st.t, v: .1 });
    const g2 = G2.g; for (let i = 0; i < 5; i++) { const y = 600 - ((st.lt * 40 + i * 70) % 340); g2.fillStyle = G2.gri(.7, .25); g2.fill(G2.ell([1130 + Math.sin(st.t + i) * 20, y], 30 + i * 4, 16)); } } }), 'O');   // duman
  P('P60', S('G16'), (G, st) => ayna(G, st, { tara: 0, egik: -acS(st, W('G16', 'gülüyor'), .5) * .6, z0: 1.15 }), 'Y');
  P('P61', S('G17'), (G, st) => tiyatro(G, st, { perde: 1 - acS(st, S('G17'), 3.5), isik: [720], seyirci: false, kam: [720, 600, 1.35, 1.3], ic: G2 => kadin(G2, { x: 720, y: 750, s: 420, f: 1, kol: -.3, kol2: -.1, sac: 'diva', elbise: .5, v: .08 }) }), 'O');
  // H Okuyucu (Berkeley 1972)
  const salon = (G, st, o = {}) => { const g = G.g, k = o.kam || [720, 540, 1, 1.05]; G.kamera(lerp(k[0], k[0] + (o.kx ?? 0), eio(st.p)), k[1], lerp(k[2], k[3], eio(st.p)));
    G.zemin(.44); for (let i = -2; i < 16; i++) { const x = i * 120, pg = g.createLinearGradient(x, 0, x + 120, 0); pg.addColorStop(0, G.gri(.5)); pg.addColorStop(1, G.gri(.38)); g.fillStyle = pg; g.fillRect(x, 0, 118, 720); }   // 1970'ler ahşap panel
    g.fillStyle = G.gri(.3); g.fillRect(280, 140, 880, 400); g.fillStyle = G.gri(.14); g.fillRect(300, 160, 840, 360); g.fillStyle = G.gri(.9, .85); g.font = 'italic 500 46px "Cormorant Garamond"'; g.textAlign = 'center';
    if (o.yazi) { g.font = 'italic 600 58px "Cormorant Garamond"'; g.fillText(o.yazi, 720, o.yeni ? 300 : 340); if (o.ciz) { const w = g.measureText(o.yazi).width; g.strokeStyle = G.gri(.92, .9); g.lineWidth = 6; g.beginPath(); g.moveTo(720 - w / 2 - 10, 286); g.lineTo(720 - w / 2 - 10 + (w + 20) * o.ciz, 280); g.stroke(); }
      if (o.yeni) { g.globalAlpha = o.yeniA ?? 1; g.fillText(o.yeni, 640, 390); g.globalAlpha = 1; } }   // Fable: tahtadaki değişim görünür tebeşir eylemi   // merkez notu: tahtada Türkçesi, İngilizcesi küçük künye
    if (o.ing) { g.fillStyle = G.gri(.9, .5); g.font = 'italic 500 28px "Cormorant Garamond"'; g.fillText(o.ing, 720, o.yeni ? 460 : 420); }
    g.fillStyle = G.gri(.3); g.fillRect(-200, 720, 1900, 500); g.fillStyle = G.gri(.18); g.fillRect(640, 560, 160, 200); g.fill(G.polyP([[620, 560], [820, 560], [800, 530], [640, 530]]));   // kürsü
    if (o.konusmaci) { ISIK = [900, 0]; } if (o.konusmaci) adam(G, { x: 900, kim: 'gregor', y: 730, s: 380, f: -1, kol: o.kol || 'onde', t: st.t, v: .1 });
    if (o.seyirci) { g.fillStyle = G.gri(.06); for (let r = 0; r < 3; r++) for (let i = 0; i < 16; i++) { const x = -40 + i * 100 + (r % 2) * 50, y = 860 + r * 80, s = 1 + r * .2; g.fill(G.ell([x, y], 36 * s, 42 * s)); g.fill(G.ell([x, y + 64 * s], 64 * s, 52 * s)); } }
    ISIK = null; KOSTUM.sertIsik(G, 760, 380, 1100, { orta: .86, koyu: .42 });
    return { look: { sepia: .16, strength: .3 } }; };
  P('P62', S('H01'), (G, st) => salon(G, st, { yazi: 'Ruhun Ölümsüzlüğü', ing: 'The Immortality of the Soul', seyirci: true, kam: [720, 560, 1.06, 1] }), 'G');
  P('P63', S('H02'), (G, st) => salon(G, st, { yazi: 'Ruhun Ölümsüzlüğü', ciz: acS(st, W('H02', 'ruhun') - .3, .7), yeni: st.t > W('H02', 'ruhun') + .3 ? 'Ruhun Ölümlülüğü' : null, yeniA: acS(st, W('H02', 'ruhun') + .3, .8), ing: st.t > W('H02', 'ruhun') + .3 ? 'the mortality of the soul' : 'The Immortality of the Soul', konusmaci: true, kam: [800, 520, 1.25, 1.3], kol: st.t > W('H02', 'ruhun') ? 'isaret' : 'onde' }), 'O');
  P('P64', S('H03'), (G, st) => { const g = G.g; G.kamera(720, 560, 1.05 + st.p * .06); G.zemin(.3); const lg = g.createLinearGradient(1440, 0, 300, 700); lg.addColorStop(0, G.gri(1, .6)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080);   // sabah ışığı
    g.fillStyle = G.gri(.72); g.fill(G.pathOf([[100, 760], [1300, 740], [1340, 900], [80, 920]], true, .4)); g.fillStyle = G.gri(.82); g.fill(G.ell([300, 720], 160, 50));   // yatak, yastık
    g.fillStyle = G.gri(.14); g.fill(G.ell([1120, 560], 90, 90)); g.fillStyle = G.gri(.88); g.fill(G.ell([1120, 560], 74, 74)); g.strokeStyle = G.gri(.1); g.lineWidth = 8; const a = st.t * .5;
    g.beginPath(); g.moveTo(1120, 560); g.lineTo(1120 + Math.cos(a) * 50, 560 + Math.sin(a) * 50); g.moveTo(1120, 560); g.lineTo(1120 + Math.cos(a / 12 - 1) * 34, 560 + Math.sin(a / 12 - 1) * 34); g.stroke();   // saat
    return { look: { sepia: .16, strength: .3 } }; }, 'A');
  P('P65', S('H04'), (G, st) => { const g = G.g; G.kamera(720 + st.p * 40, 560, 1.02); G.zemin(.55); g.fillStyle = G.gri(.85); g.fillRect(860, 180, 380, 460); g.fillStyle = G.gri(.4); g.fillRect(1044, 180, 12, 460);
    g.fillStyle = G.gri(.3); g.fillRect(200, 640, 700, 40); g.fillRect(230, 680, 40, 180); g.fillRect(830, 680, 40, 180);
    g.save(); g.translate(420, 620); g.rotate(-.05); g.fillStyle = G.gri(.9); g.fillRect(-120, -16, 240, 16); g.fillStyle = G.gri(.2); g.fillRect(-120, -26, 240, 10); g.fillStyle = G.gri(.95); g.fillRect(40, -60, 6, 44); g.restore();   // yarım kalmış kitap (ayraç)
    const gel = acS(st, W('H04', 'yeniden'), 2); if (gel > 0) adam(G, { x: lerp(1300, 1080, gel), y: 860, s: 300, f: -1, kol: 'yan', t: st.t, v: .2 });   // pencerede beklenen biri
    return { look: { sepia: .16, strength: .3 } }; }, 'O');
  P('P66', S('H05'), (G, st) => ayna(G, st, { tara: 0, z0: 1.1, bos: acS(st, W('H05', 'bitmişti'), 2.5) }), 'Y');
  P('P67', S('H06'), (G, st) => { const g = G.g; G.kamera(720, 560, 1 + st.p * .04); G.zemin(.36); g.fillStyle = G.gri(.26); g.fillRect(-200, 820, 1900, 400);
    const n = 5, ay = W('H06', 'başka'); for (let i = 0; i < n; i++) { const x = 180 + i * 270; g.fillStyle = G.gri(.14); g.fillRect(x - 100, 200, 200, 620); g.fillStyle = G.gri(.72); g.fillRect(x - 86, 214, 172, 592);
      const d = st.t > ay ? clamp((st.t - ay) / 1.2) * (i / n) : 0; g.save(); g.beginPath(); g.rect(x - 86, 214, 172, 592); g.clip();
      kadin(G, { x, y: 820, s: 500, f: 1, kol: -.3 - d * 1.5, kol2: -.1 - d, sac: d > .4 ? 'kurdele' : 'diva', elbise: .3 + d * .4, v: .1 + d * .2 }); g.restore(); }   // aynı kişi aynalarda; "başka biri" ile yansımalar değişir
    return { look: { sepia: .18, strength: .32 } }; }, 'G');
  P('P68', S('H07'), (G, st) => salon(G, st, { yazi: 'Ya çok erken, ya çok geç', ing: 'too early, or too late', konusmaci: true, kam: [760, 540, 1.2, 1.15], kol: 'yan' }), 'O');
  P('P69', W('H07', 'elina', 0), (G, st) => parsomen(G, st, { mum: true, mumH: lerp(60, 30, st.p), acil: .0001, zemin: .08, py: 380, z0: 1.2 }), 'A');
  // J Kapanış
  P('P70', S('J01'), (G, st) => salyangoz(G, st, { u: .5 + st.p * .2, kam: [700, 600, 1.0, 1.04], ayak: true }), 'O');
  P('P71', S('J02'), (G, st) => salyangoz(G, st, { u: .7 + st.p * .1, ayak: true, sc: .5, x0: 500, yol: 200, fx: 1000, fy: 880, kam: [720, 500, .9, .9], ufuk: .2, gok: (G2, s2) => { const g2 = G2.g, q = G2.rng(77), son = clamp((s2.t - W('J02', 'yıldızlar')) / 6);
    g2.fillStyle = G2.gri(.04); g2.fillRect(-300, -300, 2200, 700); for (let i = 0; i < 90; i++) { const x = q() * 1900 - 200, y = q() * 360 - 200, k = q(); if (k < son) continue; g2.fillStyle = G2.gri(.95); g2.fill(G2.ell([x, y], 3 + k * 3, 3 + k * 3)); } } }), 'G');
  P('P72', S('J03'), (G, st) => salyangoz(G, st, { u: .95 + st.p * .05, x0: 700, yol: 60, ayak: true, durur: st.p, kam: [1000, 760, 1.3, 1.36], kx: 0 }), 'Y');
  P('P73', S('J04'), (G, st) => { const g = G.g; G.kamera(720, 540 - st.p * 40, 1.06 + st.p * .08); G.zemin(.24); const lg = g.createRadialGradient(720, 460, 20, 720, 460, 700); lg.addColorStop(0, G.gri(1, .5)); lg.addColorStop(1, G.gri(1, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080);
    g.save(); g.translate(720, 520); g.rotate(-.03); g.fillStyle = G.gri(.9); g.fillRect(-380, -420, 760, 840); g.fillStyle = G.gri(.18); g.font = '600 40px Cinzel'; g.textAlign = 'center'; g.fillText('PŘEDMLUVA', 0, -330);
    g.fillStyle = G.gri(.5); g.font = 'italic 500 34px "Cormorant Garamond"'; g.textAlign = 'left'; const sat = ['Tato nová komedie začala mne', 'zaměstnávati asi před třemi nebo', 'čtyřmi roky, tedy ještě před RUR…', '', '…V této komedii jsem měl naopak', 'úmysl říci lidem něco útěšného', 'a optimistického.'];
    sat.forEach((l, i) => g.fillText(l, -320, -240 + i * 56)); const u1 = acS(st, W('J04', 'komedi'), .8), u2 = acS(st, W('J04', 'avutucu'), .8); g.fillStyle = G.gri(.2); g.fillRect(-150, -226, 160 * u1, 4); g.fillRect(-20, 82, 250 * u2, 4);
    g.font = 'italic 500 30px "Cormorant Garamond"'; g.fillText('K. Č.', 240, 300);   // Fable: alt banttan yukarı
    g.fillStyle = G.gri(.1); g.font = 'italic 700 40px "Cormorant Garamond"'; const tr = acS(st, S('J04') + .4, 1); g.globalAlpha = tr; g.fillText('“İnsanlara avutucu ve iyimser', -320, 176); g.fillText('bir şey söylemek istedim.”', -320, 228);   // Fable: Türkçe büyük ve erken g.globalAlpha = 1;   // merkez notu: Türkçesi sayfada (kendi çevirimiz, capek önsöz)
    g.restore();
    return { look: { sepia: .22, strength: .3 } }; }, 'A');
  KART('P74', S('J05') - .1, [Lq('Sonun olmadığı bir yerde,', S('J05')), Lq('sen kim olurdun?', W('J05', 'sen')), { text: '', size: 30 }, Ls('ZAMAN KURYESİ', W('J05', 'sen') + 1)]);
  P('P75', S('J06'), (G, st) => tiyatro(G, st, { perde: .35 + st.p * .1, isik: [720], kam: [720, 540, 1, 1.02] }), 'G');
}

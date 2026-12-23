// dikey.js: filmin kolaj sahnelerini dikey kareye yeniden kuran ince katman.
// Filmin planları (mitolojiler/lib/b*.js) kendi film zamanlarıyla yüklenir, FP'ye alınır; Shorts planları onları Shorts zamanında, kendi dikey kamerasıyla çağırır.
'use strict';
// paralaksın sıfır noktası filmin dünya merkezinde kalır: film koordinatları dikey karede de aynı yeri gösterir
katDonusum = function (g, cam, p = 1, ox = 0) { const zk = 1 + (cam.z - 1) * p, xk = 960 + (cam.x - 960) * p, yk = 540 + (cam.y - 540) * p; g.translate(W / 2 + ox, H / 2); if (cam.r) g.rotate(cam.r * p); g.scale(zk, zk); g.translate(-xk, -yk); };
let FP = {};
function filmiAl() { for (const s of SHOTS) FP[s.id] = s; SHOTS.length = 0; window.ZAMAN = null; window.DUR = SZ.DUR; }
// T('A12') cümlenin Shorts'taki başı, Te sonu, Tw sözcüğün başı
const T = id => SZ.ZC[id].s, Te = id => SZ.ZC[id].e;
const Tw = (id, w, n = 0) => T(id) + Wd(id, w, n) - CUES[id].s;
// Shorts zamanı → film zamanı: cümle içinde birebir, aralarda doğrusal
const CAPA = SZ.SIRA.flatMap(k => [[SZ.ZC[k].s, CUES[k].s], [SZ.ZC[k].e, CUES[k].e]]);
function FT(t, capa = CAPA) { const a = capa[0], z = capa[capa.length - 1]; if (t <= a[0]) return a[1] + t - a[0]; if (t >= z[0]) return z[1] + t - z[0]; for (let i = 1; i < capa.length; i++) if (t <= capa[i][0]) { const [x0, y0] = capa[i - 1], [x1, y1] = capa[i]; return lerp(y0, y1, (t - x0) / Math.max(1e-6, x1 - x0)); } }
// filmin planını çiz. o.ft: kendi zaman çapaları [[shorts, film], …]
function filmCizdir(R, st, id, o = {}) { const f = FP[id], t = FT(st.t, o.ft); window.FIG_T = t; const hz = R.havuz; if (o.kar != null || o.hav) R.havuz = (x, y, r, q = {}) => hz(...(o.hav || [x, y, r]), { ...q, kar: (q.kar ?? .55) * (o.kar ?? 1) }); try { f.ciz(R, { ...st, t, at: f.at, lt: t - f.at, id }); } finally { R.havuz = hz; } return t; }
// o.kar: ışık havuzunun karartmasını çarpar (dik karede havuzun dışı daha çok yer kaplar), o.hav: havuzun yeri [x,y,r]
// Shorts planı: dik(id, başlangıç, film planı ya da çizim, {kam, ft, ek(R,st,filmT), ust(ctx,st,filmT)})
function dik(id, at, neyi, o = {}) { plan(id, at, 'yakin', (R, st) => { let t = FT(st.t, o.ft); if (typeof neyi === 'string') t = filmCizdir(R, st, neyi, o); else { window.FIG_T = t; neyi(R, st, t); } if (o.ek) o.ek(R, st, t); }, { kam: o.kam, tr: o.tr, ust: o.ust && ((c, st) => { if (!window.SART_YAZISIZ || o.ustHep) o.ust(c, st, FT(st.t, o.ft)); }) }); }
// künye: kaynağın adı ve yılı, güvenli alanda, büyük
function kunyeD(ctx, t, t0, t1, L, y = 300, px = 74) { const a = sg(t, t0, t0 + .18) * (1 - sg(t, t1 - .2, t1)); if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; L.forEach((s, i) => { const p = i ? px * .70 : px; ctx.font = `${i ? 600 : 700} ${p}px "Cormorant Garamond"`; const w = ctx.measureText(s).width, Y = y + (i ? px * .62 + i * px * .62 : 0); ctx.fillStyle = 'rgba(16,11,8,.84)'; ctx.fillRect(540 - w / 2 - 26, Y - p * .80, w + 52, p * 1.12); ctx.fillStyle = '#f4ead2'; ctx.fillText(s, 540, Y); }); ctx.restore(); }
// kurdun odasında döşeme filmin karesinin altında biter; dik kare daha aşağıyı gösterir, aynı tahtalarla sürer
function zeminDevam(R, a = .46) { R.kat(1, 1, .8); const c = PR.g(R), k = IM.kapi; c.save(); c.beginPath(); c.rect(-1600, 1286, 5400, 700); c.clip(); for (let i = 0; i < 9; i++) for (let j = 3; j < 10; j++) { c.save(); c.translate(-1500 + i * 620 + (j & 1) * 260, 1012 + j * 92); c.rotate(-PI / 2); c.drawImage(k, 150 + ((i * 3 + j) % 5) * 140, 40, 118, 1400, -90, 0, 90, 618); c.restore(); } c.fillStyle = `rgba(14,8,5,${a})`; c.fillRect(-1600, 1286, 5400, 700); c.restore(); }
// yazılı kitap sayfasının üstünde altyazı boğulmasın: arkasına yumuşak koyu şerit
function altGolge(c, a = .5, y = 1378) { const q = c.createLinearGradient(0, y - 150, 0, y + 150); q.addColorStop(0, 'rgba(20,12,6,0)'); q.addColorStop(.5, `rgba(20,12,6,${a})`); q.addColorStop(1, 'rgba(20,12,6,0)'); c.fillStyle = q; c.fillRect(0, y - 150, 1080, 300); }
// köy gravürü filmin karesine göre kesilir; dik karede üstü ve altı aynadan sürer (dikişsiz)
function koyDevam(R, a = 1, ust = false) { if (a <= 0) return; R.kat(0, .55, 0); const c = PR.g(R), s = .96, y0 = 470 - 857 * s, h = 1714 * s; c.save(); c.globalAlpha = a; c.globalCompositeOperation = ust ? 'source-over' : 'destination-over'; for (const y of [y0, y0 + 2 * h]) { c.save(); c.translate(0, y); c.scale(1, -1); c.drawImage(IM.koy_g, 960 - 1400 * s, 0, 2800 * s, h + 1); c.restore(); } c.restore(); }
// kesik portrelerin altı: altın kenarlı damask örtü (filmdeki sofranın örtüsü)
function ortu(R, y, k = 5) { R.kat(k, 1, 1.6); const c = PR.g(R); c.save(); c.beginPath(); c.rect(-1200, y, 4400, 1500); c.clip(); for (let i = -2; i < 3; i++) for (let j = 0; j < 2; j++) c.drawImage(IM.damask, i * 1142, y - 160 + j * IM.damask.height * .98); const q = c.createLinearGradient(0, y, 0, y + 620); q.addColorStop(0, 'rgba(255,200,130,.16)'); q.addColorStop(.15, 'rgba(20,6,6,.20)'); q.addColorStop(1, 'rgba(8,2,3,.72)'); c.fillStyle = q; c.fillRect(-1200, y, 4400, 1500); c.restore(); c.fillStyle = '#c99a4c'; c.fillRect(-1200, y - 4, 4400, 8); }

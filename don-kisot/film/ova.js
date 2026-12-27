// Ova: katlanmış kâğıttan arazi, kesme otlar, taşlar, aydınger toz katları
let OV = null;
const ovaY = (x, z) => .55 * Math.sin(x * .09 + z * .05) + .35 * Math.sin(x * .21 - z * .13 + 1.3) + 1.7 * Math.exp(-Math.pow((z + 6) / 15, 2)) + 2.2 * Math.exp(-Math.pow((z + 70) / 22, 2)) - .35;
function ovaKur() {
  const yer = arazi(ovaY, [-70, 70, 74], [-130, 30, 84], { renk: '#a98350', kenar: renk('#8a6a3c'), sizma: 0, doku: .7, tohum: 3 });
  const ot = []; const r = tohum(12); for (let k = 0; k < 5; k++) { const y = Y(); let x = -.75; const u = []; while (x < .75) { const w = .035 + r() * .03, h = .25 + r() * .55 * (1 - Math.abs(x) * .7), e = (r() - .5) * .35 + x * .25; u.push([x, w, h, e]); x += w * 1.15; } y.m(-.8, -.12); for (const [a, w, h, e] of u) y.l(a, .02).l(a + e + w * .45, h).l(a + w, .02); y.l(.8, -.12); ot.push(karton(y, { kalin: .008, renk: ['#d9ab58', '#c48f3e', '#e2bd72', '#b98438', '#cfa14e'][k], sizma: .8, doku: .4, px: 160, boya(c) { for (const [a, w, h, e] of u) kalem(c, [[a + w / 2, .02], [a + e + w * .45, h]], .006, 'rgba(110,64,20,.35)'); } })); }
  const tas = [0, 1, 2].map(k => karton(Y().egri([[-.3, 0, 1], [-.26, .16], [-.08, .28], [.12, .24], [.27, .13], [.3, 0, 1]].map(([x, y, s]) => [x + (r() - .5) * .08, y * (1 + r() * .4), s])), { kalin: .10, renk: '#a78a63', doku: .6, boya(c, S) { kat(c, Y().egri([[-.2, .02], [-.12, .14], [.05, .18], [.1, .03]]), '#b99d77', { g: .02 }); } }));
  // toz: aydınger, kenarı yumuşak
  const cv = new OffscreenCanvas(1024, 256), c = cv.getContext('2d'); const g = tohum(77); for (let i = 0; i < 90; i++) { const x = g() * 1024, y = 150 + (g() - .3) * 100, R = 40 + g() * 110, q = c.createRadialGradient(x, y, 0, x, y, R); q.addColorStop(0, 'rgba(255,255,255,.17)'); q.addColorStop(1, 'rgba(255,255,255,0)'); for (const d of [-1024, 0, 1024]) { c.setTransform(1, 0, 0, .55, d, 70); c.fillStyle = q; c.fillRect(x - R, y - R, R * 2, R * 2); } } c.setTransform(1, 0, 0, 1, 0, 0);
  // düz (önçarpımsız) beyaz + alfa
  const im = c.getImageData(0, 0, 1024, 256); for (let i = 0; i < im.data.length; i += 4) { const y = (i / 4 / 1024 | 0) / 256; im.data[i] = im.data[i+1] = im.data[i+2] = 255; im.data[i+3] *= Math.min(1, y * 5, (1 - y) * 5); }
  const toz = karton(Y().kutu(-1, 0, 2, 1), { kalin: 0 }); toz.tint = [1, 1, 1]; toz.tex = Motor.doku({ veri: new Uint8Array(im.data.buffer), w: 1024, h: 256 });
  OV = { yer, ot, tas, toz };
}
function ova({ harf = 0, tint = null } = {}) { Motor.ciz(OV.yer, M.bir(), { harf, golgesiz: false, merkez: [0, 0, -300], ...(tint ? { tint } : {}) }); }
// otlar: kameranın önündeki şeritte sabit tohumla
function otlar(n, [x0, x1], [z0, z1], { ruz = 0, t = 0, tohumN = 4, olc = 1, bos = null, goz = null } = {}) { const r = tohum(tohumN); for (let i = 0; i < n; i++) { const x = kar(x0, x1, r()), z = kar(z0, z1, Math.pow(r(), .8)), k = (r() * 5) | 0, o = (.7 + r() * .8) * olc, d = (r() - .5) * 1.1; if (bos && bos(x, z)) continue; const yk = goz ? yum(kis((Math.hypot(x - goz[0], z - goz[2]) - .55) / .95)) : 1; /* kameraya değen ot ekranı kapatmasın */ if (yk <= .01) continue; const s = ruz * (.10 * Math.sin(t * 2.1 + x * .8 + z * .3) + .10); Motor.ciz(OV.ot[k], M.zincir(M.yer(x, ovaY(x, z) - .04, z), M.dy(d), M.dz(-s), M.olcek(o * yk)), { buk: [0, s * .5, 0, 0] }); } }
function toz(x, y, z, w, h, a, { rk = [1, .78, .5], yon = 0 } = {}) { Motor.ciz(OV.toz, M.zincir(M.yer(x, y, z), M.dy(yon), M.olcek(w / 2, h, 1)), { saydam: a, tint: rk, sizma: 1.2, golgeAl: 0, doku: 0, isir: .15 }); }
// ışık durumları: 0 = akşam (karşıdan, alçak), 1 = öğle
const ISIK = {
  aksam: { gunes: [.10, .135, -1], gunR: [4.6, 2.35, .85], ortamUst: [.045, .040, .060], ortamAlt: [.085, .040, .018], gokUst: [.20, .085, .06], gokAlt: [1.05, .44, .12], gunHale: [2.2, 1.0, .30], sis: [.40, .16, .05], sisGun: [1.35, .58, .17], sisP: [.017, .07, 15, .93], dolguR: [.02, .015, .02], golgeYumusak: .5, isilti: .55, isi: .5 },
  ogle: { gunes: [.35, 1, .42], gunR: [2.35, 2.2, 1.92], ortamUst: [.36, .45, .58], ortamAlt: [.26, .21, .14], gokUst: [.16, .36, .66], gokAlt: [.72, .86, .92], gunHale: [0, 0, 0], sis: [.74, .80, .82], sisGun: [.74, .80, .82], sisP: [.007, .06, 18, .75], dolguR: [.06, .06, .06], golgeYumusak: .30, isilti: .15, isi: .05 },
};
function isikKar(u, a = 'aksam', b = 'ogle') { const A = ISIK[a], B = ISIK[b], o = {}; for (const k in A) o[k] = Array.isArray(A[k]) ? V.kar(A[k], B[k], u) : kar(A[k], B[k], u); o.gunes = V.birim(o.gunes); return o; }

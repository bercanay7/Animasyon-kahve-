// sahne_f.js: F. İncil ve gerdanlık (P066-P075, film 264,55-307,29 sn). pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten.
// Bütün üst düzey adlar F_ önekli (kanca/sahne.js, ortak.js, sahne_b..e.js küreselleriyle çakışmasın).
// Sabitler (cekim.md): 1 tempo, 2 VURGU (bu bölümde Theodora yok: karede mor yok), 3 kit (yüz yok, el yok), 7 hassasiyet, 9 Hipodrom.
// Merkez notları: İncil haçsız, kapak düz, köşe süslü; gerdanlık başa (alın çizgisine) geçer, okre, mor değil; karı-koca sarılması tek kesik siluet (el yok);
// Hipodrom'da tribün ve loca tek dünya koordinatından (F_H); darağacı benzeri şekil (direk + yatay kol + sarkan) hiçbir planda yok.
'use strict';
// ── F_ yardımcıları (D_ yardımcılarının kopyası + bu bölümün yenileri; ortak dosyaya öneri: raporda) ──
// üst tuvale (siyah kâğıdın ÜSTÜNE) tek renk parça
const F_ust = (R, P, css, a = 1) => { if (a <= 0.003) return; const e = R.VURGU; R.VURGU = css; R.vurgu(P, clamp(a)); R.VURGU = e; };
const F_OKRE = 'rgb(172,136,76)';
function F_okre(R, P, a = 1) { if (a >= .99) R.okre(P); else F_ust(R, P, F_OKRE, a); }
// mor taşımayan kişi: taç taşı koyu, bant okre (ortak kural v8)
function F_kisi(R, o, m = {}) { const k = KISI.yap(o); R.koyu(k.koyu, { renk: m.renk, payA: m.payA, pay: m.pay }); if (k.ic.l.length && (m.icA ?? 1) > .01) { const e = R.IC_RENK; if (m.icA != null) R.IC_RENK = `rgba(212,186,140,${(.78 * clamp(m.icA)).toFixed(3)})`; R.ic(k.ic, Math.max(1.4, k.boy * .004)); R.IC_RENK = e; }   // m.icA: iç kesiklerin görünürlüğü (karanlıktaki figürde çizgiler figürle birlikte söner)
  if (o.sapka === 'tac532') { F_okre(R, k.ustAcik.l[0], m.bantA ?? 1); if (k.vurgu.l[0]) F_ust(R, k.vurgu.l[0], R.renk(m.tas ?? .14), m.tasA ?? 1); }
  return k; }
// Jüstinyen: neredeyse nötr koyu chlamys + yanda yamuk tablion (Sabit 2; D_just ile aynı)
function F_just(R, o, m = {}) { const k = F_kisi(R, { ...JUST, ...o }, { renk: 'rgb(33,30,29)', tas: .2, ...m });
  const f = o.f || 1, S = k.boy, otur = o.poz === 'otur', x = o.x - f * S * .015, y = o.y - S * (otur ? .36 : .44);
  F_ust(R, YOL.poly([[x, y], [x + f * S * .07, y + S * .01], [x + f * S * .065, y + S * .1], [x + f * S * .005, y + S * .085]]), R.renk(lerp(.4, .6, m.isik || 0)), m.icA ?? 1);
  return k; }
// ses halkası: açık yaylar; merkez hedefe (loca) doğru ilerler (dalga dalga)
function F_halka(R, x, y, u, s = 1, tx = x, ty = y) { if (u <= 0 || u >= 1) return;
  for (let i = 0; i < 3; i++) { const v = clamp(u * 1.4 - i * .25); if (v <= 0 || v >= 1) continue; const cx = lerp(x, tx, v * .5), cy = lerp(y, ty, v * .5);
    R.cizgi(YOL.P(q => q.ellipse(cx, cy, (60 + 240 * v) * s, (24 + 90 * v) * s, 0, Math.PI * 1.12, Math.PI * 1.88)), 12 * s, 1, 1 - v * .8); } }

// ── Hypatios (H bölümünde de kullanılır): yaşlıca soylu (yas .8), uzun cübbe, başı açık, kısa AÇIK tonlu saç (kulak ve ense açık).
// o: KISI seçenekleri + otur:'koltuk' (oturakta dik oturuş; oturak: false ile oturak çizilmez, oturakO: F_oturak seçenekleri) + isik (0 karanlık .. 1 ışıkta: iç kesik ve saç tonu), bant (0..1 burma bant görünürlüğü), bantDx/bantDy (bandın başa göre kayması: P073 yatay kayış),
// ek (aynı kâğıda birleşen ek yollar: P072 tek kesik siluet), renk/payA. Ayırt edici nesne: P073'ten sonra alın çizgisinde açık, sıcak tonlu BURMA bant (okre, doygunluksuz; taş ve pendilia yok: Jüstinyen'in diademinden ayrılır).
const F_HYP = { cins: 'e', yas: .8, donem: '532', sac: 'kisa', baston: false };
// oturak (taht / tabure; H P102 de kullanır, ad ve imza sabit): F_oturak(R, { x, y, boy, f, yuk, arka, v, kenar }) → { ust }
//   x, y: oturanın ayak tabanı (KISI x, y: aynı değerler); boy: oturanın boyu (ölçek); f: oturanın bakış yönü (±1); yuk: oturak yüksekliği / boy (varsayılan .29: KISI 'otur' kalça hizası)
//   arka: arkalık (0 yok .. 1 omuz hizası; varsayılan .7); v: taş tonu (varsayılan .5); kenar: ön kenar ışığı (varsayılan .72). Dolu kaide (bacaklı masa değil: Π/darağacı okunmasın) + minder.
//   Oturanın uyluğu yatay, baldırı dik, ayağı yerde (KISI 'otur'). Figürden ÖNCE çizilir; döner: { ust: oturağın üst yüzü y }.
function F_oturak(R, o = {}) { const S = o.boy || 220, f = o.f || 1, x = o.x, y = o.y, ust = y - S * (o.yuk ?? .29), v = o.v ?? .5, a = o.arka ?? .7;
  const xb = x - f * S * .15, xo = x + f * S * .08, x0 = Math.min(xb, xo), x1 = Math.max(xb, xo);
  if (a > 0) { const ax = x - f * S * .17, aw = S * .07, top = ust - S * .34 * a; R.ton(YOL.P(q => { q.moveTo(ax - aw / 2, ust); q.lineTo(ax - aw / 2, top + aw / 2); q.quadraticCurveTo(ax - aw / 2, top, ax, top); q.quadraticCurveTo(ax + aw / 2, top, ax + aw / 2, top + aw / 2); q.lineTo(ax + aw / 2, ust); q.closePath(); }), v - .06, 1, { kw: Math.max(2, S * .008) }); }   // arkalık: yuvarlak tepeli dolu levha
  R.ton(YOL.rect(x0, ust + S * .03, x1 - x0, y - ust - S * .03), v, 1, { kw: Math.max(2, S * .008) });   // dolu kaide (yan yüz)
  R.ton(YOL.rect(x0 + S * .015, ust + S * .07, x1 - x0 - S * .03, y - ust - S * .1), v - .07, 1, { kenar: false });   // yan yüzde gömme pano (kaide okunur)
  R.ton(YOL.rect(x0 - S * .01, ust, x1 - x0 + S * .02, S * .035), o.kenar ?? .72, 1, { kw: Math.max(1.5, S * .006) });   // oturak tablası (açık ön kenar)
  R.ton(YOL.sp([[x0, ust + 1], [x0 + S * .02, ust - S * .022], [x1 - S * .02, ust - S * .026], [x1, ust + 1]], true, .6), v + .12, 1, { kenar: false });   // minder
  return { ust }; }
function F_hypatios(R, o = {}) {
  const O = { ...F_HYP, ...o }; delete O.otur; delete O.oturakO;
  if (o.otur === 'koltuk') { O.poz = 'otur'; if (o.egim == null) O.egim = -.14; if (o.oturak !== false) F_oturak(R, { x: o.x, y: o.y, boy: o.boy, f: O.f || 1, ...(o.oturakO || {}) }); }   // oturan Hypatios: dik sırt, oturak altında (teşehhüd yan oturuşu okunmasın)
  const k = KISI.yap(O), isik = o.isik ?? 1;
  R.koyu(o.ek ? { l: [...k.koyu.l, ...o.ek] } : k.koyu, { renk: o.renk, payA: o.payA, pay: o.pay });
  if (k.ic.l.length && isik > .05) { const e = R.IC_RENK; R.IC_RENK = `rgba(212,186,140,${(.78 * isik).toFixed(3)})`; R.ic(k.ic, Math.max(1.4, k.boy * .004)); R.IC_RENK = e; }
  const [bx, by] = k.bas, r = k.boy * .0625, f = O.f || 1, eg = (O.basEgim || 0) * f, B = (x, y) => { const c = Math.cos(eg), s = Math.sin(eg), X = f * x * r, Y = y * r; return [bx + X * c - Y * s, by + X * s + Y * c]; };
  // kısa açık tonlu saç: başın üst-arka kapağı, başın içinde (hale okunmasın: dışa taşmaz)
  F_ust(R, YOL.sp([[.42, -.96], [.6, -.74], [.1, -.8], [-.48, -.52], [-.8, .02], [-.9, -.4], [-.64, -.86]].map(([x, y]) => B(x, y)), true, .9), 'rgb(138,122,100)', .35 + .65 * isik);
  if ((o.bant ?? 0) > 0 && o.bantDuz) { const [cx, cy] = B(-.06, -.56), w = r * 1.5, h = r * .3, dx = o.bantDx || 0, dy = o.bantDy || 0, a = o.bant * (o.bantA ?? 1);   // elde ve kayarken düz burma (eğri bant havada hilal okunuyordu); başa değince bant olur
    F_okre(R, YOL.sp([[cx + dx - w / 2, cy + dy - h / 2], [cx + dx + w / 2, cy + dy - h / 2], [cx + dx + w / 2 + h * .3, cy + dy], [cx + dx + w / 2, cy + dy + h / 2], [cx + dx - w / 2, cy + dy + h / 2], [cx + dx - w / 2 - h * .3, cy + dy]], true, .4), a);
    for (let i = 0; i < 7; i++) F_ust(R, YOL.ell(cx + dx - w * .42 + i * w * .14, cy + dy, h * .34, h * .14, .9), 'rgb(116,88,46)', a * .9); }
  else if ((o.bant ?? 0) > 0) { const kb = KISI.yap({ ...O, sapka: 'tac532' }), m = new DOMMatrix().translate(o.bantDx || 0, o.bantDy || 0), a = o.bant, A = o.bantA ?? 1;
    const P = yolMat(kb.ustAcik.l[0], m); for (const dy of (o.bantKal ? [-r * .16, -r * .08, r * .08, r * .16] : [-r * .07, r * .07])) F_ust(R, yolMat(P, new DOMMatrix().translate(0, dy)), F_OKRE, a * A); F_okre(R, P, a * A > .99 ? 1 : a * A);   // biraz kalın (480'de okunsun: Ön sınama 15)
    const T = ([x, y]) => { const p = B(x, y); return [p[0] + (o.bantDx || 0), p[1] + (o.bantDy || 0)]; };
    for (let i = 0; i < 7; i++) { const u = i / 6, c = T([lerp(-.68, .56, u), -.5 - .14 * Math.sin(u * Math.PI)]); F_ust(R, YOL.ell(c[0], c[1], r * .1, r * .034, .9 * f + eg), 'rgb(116,88,46)', a * A * .9); }   // burma: eğik koyu okre kıvrımlar
  }
  return k; }
// gri duman (BIZ.duman alttan ateşle ısınıyor: gündüz sabahında turuncu leke okunuyordu): düzensiz, köşeli kâğıt bulutları, yükselir ve sağa yatar
function F_duman(R, x, y, s, t, tohum = 1, v = .5, a = .7) { const r = rng(tohum); for (let i = 0; i < 7; i++) { const u = ((t * (.05 + r() * .04) + r()) % 1), cx = x + (r() - .5) * 160 * s + u * 220 * s, cy = y - u * 360 * s, rw = (70 + r() * 70) * s * (1 + u), rh = rw * (.45 + r() * .2);
    R.ton(YOL.sp(Array.from({ length: 11 }, (_, j) => { const an = j / 11 * TAU, q = .72 + r() * .42; return [cx + Math.cos(an) * rw * q, cy + Math.sin(an) * rh * q]; }), true, .85), v + (r() - .5) * .06, a * (1 - u * .6), { kenar: false }); } }
// kısa yen (el yok): ağzı (mx, my), kol a yönünden gelir (radyan; 0 sağdan, PI/2 aşağıdan), uzunluk L, ağız genişliği w. Omuz hizasında düz kol değil: hep aşağıdan eğik gelir
function F_yen(R, mx, my, w, L, a, o = {}) { const c = Math.cos(a), s = Math.sin(a), nx = -s, ny = c, ex = mx + c * L, ey = my + s * L;
  const P = YOL.sp([[mx + nx * w * .5, my + ny * w * .5], [mx + c * L * .3 + nx * w * .42, my + s * L * .3 + ny * w * .42], [ex + nx * w * .3, ey + ny * w * .3], [ex - nx * w * .3, ey - ny * w * .3], [mx + c * L * .3 - nx * w * .42, my + s * L * .3 - ny * w * .42], [mx - nx * w * .5, my - ny * w * .5]], true, .5);
  R.koyu(P, { pay: o.pay ?? 2, payA: o.payA ?? .45, renk: o.renk }); R.ic(YOL.poly([[mx + nx * w * .4 + c * w * .12, my + ny * w * .4 + s * w * .12], [mx - nx * w * .4 + c * w * .12, my - ny * w * .4 + s * w * .12]], false), Math.max(1.4, w * .06)); }
// Hypatios'un karısı (omuz hattı, topuz; mor yok)
const F_KARI = { cins: 'k', yas: .62, donem: '532', sac: 'topuz' };

// ── kontrollü küme (baş yönü, baş kalkışı, eğik sopa, meşale, baş dalgası). Her figürün rastgeleliği tohumdan: parametre değişince küme yeniden karışmaz.
// o: { y, x0, x1, s, tohum, t, dalga, kalk (0..1 başlar yukarı: locaya bakış), hedef (x: başlar ona döner), don (0..1 dönen oran), hedef2 (dönünce bakılan x; yoksa ters yön),
//      burun (oran), sopa (oran), sopaU (0..1 kalkık), sopaYat (0..1 hedef açıya yatış), sopaHedef (radyan, dikeyden; eğik), mesale (oran), yj, dagink, ton, renk, payA }
function F_kume(R, o) {
  const r = rng(o.tohum || 1), s = o.s || 18, t = o.t || 0, q = [], mes = []; let x = o.x0;
  while (x < o.x1) {
    const h = s * (5.2 + r() * 1.6), w = s * (1.6 + r() * .5), hz = 4 + r() * 3, ph = r() * 9, yj = (r() - .5) * (o.yj ?? .8) * s, fr = r(), bu = r(), so = r(), sa0 = (r() - .5) * 1.2, sl = 3 + r() * 1.5, me = r(), es = r(), gp = r();
    const bx = x, dal = (o.dalga || 0) * s * .9 * Math.max(0, Math.sin(t * hz + ph)), kalk = (o.kalk || 0) * s * .5 * (.6 + es * .4), yb = o.y - dal, by = yb - h + yj;
    let f = fr < .5 ? -1 : 1; if (o.hedef != null) f = o.hedef > bx ? 1 : -1; if (o.don && es < o.don) f = o.hedef2 != null ? (o.hedef2 > bx ? 1 : -1) : -f;
    const ya = o.y + s;
    q.push(YOL.sp([[bx - w, ya], [bx - w * .95, by + s * 2.6], [bx - w * .55, by + s * 1.7], [bx - s * .35, by + s * 1.45], [bx + s * .35, by + s * 1.45], [bx + w * .55, by + s * 1.7], [bx + w * .95, by + s * 2.6], [bx + w, ya]], true, .8));
    const hx = bx + f * s * .12, hy = by + s * .6 - kalk; q.push(YOL.ell(hx, hy, s * .78, s * .92)); if (kalk > .5) q.push(YOL.rect(bx - s * .3, hy, s * .6, by + s * 1.6 - hy));
    if (bu < (o.burun ?? .55)) { const nx = hx + f * s * .7, ny = hy + s * .02; q.push(YOL.poly([[nx - f * s * .1, ny - s * .2], [nx + f * s * .18, ny + s * .05], [nx - f * s * .1, ny + s * .18]])); }
    const cub = (sx, sy, a, L) => { a = Math.sign(a || 1) * Math.max(.34, Math.abs(a)); const tx = sx + Math.sin(a) * L, ty = sy - Math.cos(a) * L; q.push(YOL.poly([[sx - s * .12, sy], [sx + s * .12, sy], [tx + s * .1, ty], [tx - s * .1, ty]])); return [tx, ty]; };
    const ac = lerp(sa0, o.sopaHedef ?? sa0, o.sopaYat || 0) + (o.salla || 0) * .35 * Math.sin(t * 8 + ph);
    if (so < (o.sopa || 0)) cub(bx - f * w * .7, by + s * 2.2, ac, s * sl * lerp(.3, 1, o.sopaU ?? 1));
    else if (me < (o.mesale || 0)) mes.push(cub(bx + f * w * .75, by + s * 1.9, ac * .8, s * 3.2));   // kısa eğik meşale direği (yatık; kol kalkık değil)
    const kr = rng(Math.round(bx * 13 + o.y)), kp = kr(), ka = (.45 + kr() * .45) * (kr() < .5 ? -1 : 1), kz = kr() * 6;
    if (kp < (o.kol || 0) * (o.kolU ?? 0) * 1.6 && (o.kolU ?? 0) > 0) { const sx = bx + Math.sign(ka) * w * .55, sy = by + s * 2.3, a = ka + .28 * Math.sin(t * 9 + kz), L = s * 2.6 * Math.min(1, o.kolU * 1.3), tx = sx + Math.sin(a) * L, ty = sy - Math.cos(a) * L;   // bağırış: eğik kalkan kol (yen ağzıyla biter; dik selam değil, açılar ve fazlar farklı)
      q.push(YOL.poly([[sx - s * .22, sy], [sx + s * .22, sy], [tx + s * .3, ty], [tx - s * .3, ty]])); }
    x += w * (1.1 + r() * .9); if (o.dagink && gp < .28) x += s * (3 + gp * 18);
  }
  if (o.ton != null) for (const p of q) R.ton(p, o.ton, 1, { kenar: false }); else R.koyu({ l: q }, { pay: Math.max(2, Math.min(5, s * .16)), payA: o.payA ?? .5, renk: o.renk });
  for (const [mx, my] of mes) { const rr = rng(Math.round(mx * 7 + my)); for (let k = 0; k < 3; k++) { const fl = 1 + .2 * Math.sin(t * (7 + k * 3) + mx + k), w = s * (.34 + rr() * .12) * fl, hh = s * (1.0 + rr() * .4) * fl * (k === 1 ? 1 : .7), dx = (k - 1) * s * .28, yat = hh * .55;   // alev: rüzgârla yatık damla (geniş taban, yuvarlak uç; koni, mum ve sivri diş okunmasın)
      R.ates(YOL.sp([[mx + dx - w, my], [mx + dx - w * .8 + yat * .3, my - hh * .45], [mx + dx + yat, my - hh], [mx + dx + w * .9 + yat * .4, my - hh * .5], [mx + dx + w, my]], true, .9), .6, { kutu: [mx - s * 1.5, my - s * 3, s * 4, s * 3.2], a: .5 }); } }
}
// kapalı İncil (merkez: haç yok; kapak düz, köşe süslü; açık renkli, geniş; ip yok: gizli kodeksten ayrışır). cx, alt kenar y, w × h; isik 0..1 (karanlıktan ışığa)
function F_kitap(R, cx, y, w, h, isik = 1, al = 1) { const x = cx - w / 2, v = lerp(.22, .9, isik);
  R.ton(YOL.rect(x, y - h, w, h), v, al, { kw: Math.max(2, w * .018) });
  R.ton(YOL.rect(x, y - h, w * .09, h), v - .16, al, { kenar: false });   // sırt (sol kenar, gölgeli)
  R.ton(YOL.poly([[x + w, y - h + h * .04], [x + w + w * .07, y - h + h * .1], [x + w + w * .07, y + h * .07], [x + w * .1, y + h * .07], [x + w * .09, y], [x + w, y]]), .95, al, { kw: Math.max(1.5, w * .012) });   // açık sayfa bloğu: yalnız sağ ve alt kenarda L şerit (Neon: kapağı çapraz kesen açık şerit ışık çizgisi okunuyordu; sayfa çizgileri kaldırıldı)
  const c = w * .17, d = v - .26;   // köşe süsleri: dört köşede küçük kademeli üçgen (geometrik; ortada hiçbir şey yok)
  for (const [ax, ay, sx, sy] of [[x + w * .09, y - h, 1, 1], [x + w, y - h, -1, 1], [x + w * .09, y, 1, -1], [x + w, y, -1, -1]]) {
    R.ton(YOL.poly([[ax, ay], [ax + sx * c, ay], [ax, ay + sy * c]]), d, al, { kenar: false }); R.ton(YOL.poly([[ax + sx * c * .18, ay + sy * c * .18], [ax + sx * c * .58, ay + sy * c * .18], [ax + sx * c * .18, ay + sy * c * .58]]), v - .08, al, { kenar: false }); } }
// kodeks (İncil; Neon/Fable v9: beyaz köşebentli kare kutu ya da peçete okunuyordu): dik duran, kapağı bize dönük kalın kitap, hafif üç çeyrek:
// koyu deri kapak, solda yuvarlatılmış sırt, sağda ve üstte açık SAYFA BLOĞU (kalınlık), kapakta ince iç çerçeve ve dört küçük köşe tunç parçası. Haç ve simge yok, çapraz çizgi yok.
// cx, y (alt kenar), w × h, isik 0..1, al saydamlık (F_kitap ile aynı imza; P075'in silik izi F_kitap'ta kalır)
function F_kodeks(R, cx, y, w, h, isik = 1, al = 1) { const x = cx - w / 2, d = w * .13, e = d * .45, v = lerp(.1, .2, isik), kw = Math.max(1.5, w * .012);
  R.ton(YOL.poly([[x + w * .06, y - h], [x + w * .06 + d, y - h - e], [x + w + d, y - h - e], [x + w, y - h]]), .84, al, { kw });   // üst: sayfa kenarları (kalınlık)
  R.ton(YOL.poly([[x + w, y - h], [x + w + d, y - h - e], [x + w + d, y - e], [x + w, y]]), .9, al, { kw });   // sağ: sayfa bloğu
  R.ton(YOL.rect(x + w + d * .82, y - h - e * .3, Math.max(1, d * .1), h - e * .2), .97, al, { kenar: false });   // sayfa bloğunda tek açık dikey parıltı (çapraz yok)
  R.ton(YOL.rect(x, y - h, w, h), v, al, { kw: Math.max(2, w * .016) });   // koyu deri kapak
  R.ton(YOL.P(q => { q.moveTo(x + w * .11, y - h); q.lineTo(x, y - h + h * .02); q.quadraticCurveTo(x - w * .04, y - h / 2, x, y - h * .02); q.lineTo(x + w * .11, y); q.closePath(); }), v - .08, al, { kw });   // sırt (yuvarlak, gölgeli)
  R.cizgi(YOL.poly([[x + w * .2, y - h * .86], [x + w * .9, y - h * .86], [x + w * .9, y - h * .14], [x + w * .2, y - h * .14], [x + w * .2, y - h * .86]], false), Math.max(1.2, w * .01), v + .14, al);   // iç çerçeve (yalnız kenar; ortası boş)
  const c = w * .1; for (const [ax, ay, sx, sy] of [[x + w * .11, y - h, 1, 1], [x + w, y - h, -1, 1], [x + w * .11, y, 1, -1], [x + w, y, -1, -1]]) F_ust(R, YOL.poly([[ax, ay], [ax + sx * c, ay], [ax, ay + sy * c]]), F_OKRE, .55 * al); }   // köşe tunçları (küçük, koyu)
// asılı örtü (loca parapetinde): düz kumaş, kenarında DÜZ DALGA bordür (madalyon ve kesişen çizgi yok); bord 0..1 bordürün ışığı; v kumaş tonu
function F_ortu(R, x0, x1, y0, y1, t, v = .7, bord = 0) { const n = 14, kv = (x1 - x0) * .012;
  const P = YOL.P(q => { q.moveTo(x0 - kv, y0); q.lineTo(x1 + kv, y0); for (let i = n; i >= 0; i--) { const u = i / n; q.lineTo(lerp(x1, x0, 1 - u) + Math.sin(t * .8 + u * 9) * kv * .4, y1 + Math.sin(u * TAU * 2.5) * (y1 - y0) * .025); } q.closePath(); });
  R.ton(P, v, 1, { kw: 3 });
  for (let i = 1; i < 4; i++) R.cizgi(YOL.poly([[lerp(x0, x1, i / 4), y0 + 6], [lerp(x0, x1, i / 4) + kv, y1 - (y1 - y0) * .34]], false), Math.max(2, (x1 - x0) * .006), v - .14, .55);   // kıvrım gölgeleri (dikey, kısa; kesişmez)
  const by = y1 - (y1 - y0) * .16, bw = (y1 - y0) * .06, pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pts.push([lerp(x0, x1, u), by + Math.sin(u * TAU * 5) * bw]); }
  R.cizgi(YOL.poly(pts, false), Math.max(3, (y1 - y0) * .045), lerp(v - .3, .93, bord), 1); }
// tek dünya: Hipodrom, karşı tribün + imparator locası (kathisma) + loca merdiveni + kum. P066, P069, P074 bu koordinatlardan (D'nin P044'ü ölçeği: baş yarıçapı ~14 px, loca figürü boy 220).
const F_H = { lx: 1180, zy: 600, lf: 470, lp: 400, top: 150, boy: 220, st0: 700, st1: 990 };   // lx loca ortası; zy arena duvarı; lf loca döşemesi; lp parapet üstü; merdiven x st0..st1 (lf'ye çıkar)
const F_TRIB = (() => { const rows = []; for (let k = 0; k < 6; k++) { const y = F_H.top + 30 + k * 72;
    for (const F of figurSirasi([[-900, y], [3000, y]], 13 + k * .7, 610 + k, { sik: 2.1, yj: .2, bas: true })) { const lx = F_H.lx;
      if (Math.abs(F.x - lx) < 215 && y > 150) continue; if (F.x > F_H.st0 - 40 && F.x < lx - 150 && y > F_H.lf - 60) continue; rows.push(F); } } return rows; })();
// tribün baş dokusu; dal(x, y) → baş dalgası yüksekliği (px)
function F_tribun(R, dal) { const l = dal ? F_TRIB.map(F => { const d = dal(F.x, F.y); return d ? yolMat(F.P, new DOMMatrix().translate(0, -d)) : F.P; }) : F_TRIB.map(F => F.P); R.koyu({ l }, { pay: 2, payA: .3 }); }
// TEK LOCA SETİ (kathisma; E'nin P052'si ve F/G/H'nin F_H planları aynı biçim): merdiven (sol), taş blok, kemerli üst (üçgen alınlık değil), koyu iç, kaide.
// o: { lx, lf (loca döşemesi), s (ölçek; F_H = 1), zy (kaide altı), icV (iç ton) }. Varsayılanlar F_H; R.kat çağırmaz.
function F_locaGovde(R, o = {}) { const s = o.s ?? 1, LX = o.lx ?? F_H.lx, LF = o.lf ?? F_H.lf, X = x => LX + (x - F_H.lx) * s, Y = y => LF + (y - F_H.lf) * s, zy = o.zy ?? Y(F_H.zy), lf = LF, lx = LX, k = v => Math.max(1.5, v * s);
  { const n = 7, x0 = X(F_H.st0), x1 = X(F_H.st1), pts = [[x0, zy]]; for (let i = 0; i < n; i++) { const ya = zy - (zy - lf) * (i + 1) / n, xa = lerp(x0, x1, i / n), xb = lerp(x0, x1, (i + 1) / n); pts.push([xa, ya], [xb, ya]); } pts.push([X(F_H.lx - 150), lf], [X(F_H.lx - 150), zy]);
    R.ton(YOL.poly(pts), .52, 1, { kw: k(3) }); for (let i = 0; i < n; i++) { const ya = zy - (zy - lf) * (i + 1) / n; R.cizgi(YOL.poly([[lerp(x0, x1, i / n), ya + 1], [lerp(x0, x1, (i + 1) / n), ya + 1]], false), k(3), .76, .8); }
    R.ton(YOL.poly([[x0 - 20 * s, zy], [x1 - 10 * s, lf - 22 * s], [x1 + 4 * s, lf - 22 * s], [x0 - 4 * s, zy]]), .36, 1, { kw: k(2) }); }   // eğik taş korkuluk (alçak, dolu; dikey çubuk yok)
  R.ton(YOL.rect(X(F_H.lx - 175), Y(210), 350 * s, zy - Y(210)), .36, 1, { kw: k(4) }); R.ton(YOL.rect(X(F_H.lx - 145), Y(240), 290 * s, lf - Y(240)), o.icV ?? .15, 1, { kenar: false });
  R.ton(YOL.P(q => { q.moveTo(lx - 200 * s, Y(222)); q.lineTo(lx + 200 * s, Y(222)); q.lineTo(lx + 200 * s, Y(196)); q.ellipse(lx, Y(196), 200 * s, 70 * s, 0, 0, Math.PI, true); q.closePath(); }), .32, 1, { kw: k(3) });   // kemerli üst (üçgen alınlık değil; haç ve hale yok)
  R.ton(YOL.rect(lx - 175 * s, lf, 350 * s, zy - lf), .4, 1, { kenar: false }); for (let i = 1; i < 3; i++) R.cizgi(YOL.poly([[lx - 175 * s, lf + i * 42 * s], [lx + 175 * s, lf + i * 42 * s]], false), k(2), .3, .5); }
// set: o.gok (0..1 duman örtüsünün yarılması), o.gunes (0..1 kuma yandan güneş), o.duman (kum üstünde akan duman), o.dal (tribün dalgası), o.ortuB (örtü bordürü ışığı)
function F_hipoSet(R, t, o = {}) { const { lx, zy, lf, lp, top } = F_H;
  // gök: dumanlı sabah; üstte koyu duman örtüsü, yarılınca ardında açık sabah
  R.kat(0, .5, 0); R.tonGrad(YOL.rect(-1400, -1400, 4800, 1700), .62, .8, -600, 300);
  { const u = o.gok ?? 1, r = rng(5); for (const sg of [-1, 1]) { const ox = sg * u * 620; R.ton(YOL.sp([[-1500 + ox * (sg < 0 ? 1 : 0), -1400], [sg < 0 ? 960 + ox : 3400, -1400], [sg < 0 ? 980 + ox : 3400, -100], ...(sg < 0 ? [[700 + ox, 40], [300 + ox, -20], [-300 + ox, 60]] : [[1700 + ox, 50], [1300 + ox, -30], [940 + ox, 20]]), [sg < 0 ? -1500 : 940 + ox, -60]], true, .9), .34 + r() * .04, .9, { kenar: false }); } }
  F_duman(R, 260, 120, 1.1, t, 3, .52, .55); F_duman(R, 1800, 130, 1.0, t, 8, .52, .55);
  // tribün gövdesi (basamaklar: kalın koyu gölge + açık kâğıt kenarı)
  R.kat(1, 1, .3); R.ton(YOL.rect(-1400, top, 4800, zy - top), .44, 1, { kenar: false });
  for (let k = 0; k < 7; k++) { const y = top + 44 + k * 72; R.cizgi(YOL.poly([[-1400, y + 3], [3400, y + 3]], false), 5, .26, .8); R.cizgi(YOL.poly([[-1400, y - 1], [3400, y - 1]], false), 2, .74, .6); }
  R.ton(YOL.rect(-1400, top - 40, 4800, 44), .5, 1, { kw: 3 });   // tribünün üst kemer duvarı
  F_locaGovde(R);
  return { lx, zy, lf, lp }; }
// loca önü: tahtın arkalığı + dolu taş parapet + asılı örtü (figürler arada çizilir)
function F_taht(R, s = 1, x = F_H.lx + 40, lf = F_H.lf) { const y = lf - 26 * s; R.ton(YOL.rect(x - 90 * s, y, 200 * s, 26 * s), .4, 1, { kw: 2 }); BIZANS.taht(R, x, y, .26 * s, y - 66 * s, 1); }   // basamaklı kürsü üstünde taht
function F_parapet(R, t, o = {}) { const s = o.s ?? 1, lx = o.lx ?? F_H.lx, lf = o.lf ?? F_H.lf, lp = o.lp ?? lf - (F_H.lf - F_H.lp) * s; if (o.kat !== false) R.kat(4, 1, .6); R.ton(YOL.rect(lx - 195 * s, lp, 390 * s, lf - lp + 16 * s), .46, 1, { kw: 4 }); R.ton(YOL.rect(lx - 195 * s, lp, 390 * s, 12 * s), .62, 1, { kenar: false });
  F_ortu(R, lx - 92 * s, lx + 92 * s, lp + 12 * s, lf + 6 * s, t, o.ortuV ?? .7, o.ortuB ?? 0); }   // o: lx, lf, lp, s (P052 ölçeği), kat: false (R.kat çağırma)
// arena duvarı + kum + kumdaki kümeler (alt): o.gunes, o.duman, o.kume ({...} her kümeye eklenir)
function F_kum(R, t, o = {}) { const { zy } = F_H;
  R.kat(5, 1, .3); R.ton(YOL.rect(-1400, zy - 6, 4800, 40), .48, 1, { kw: 3 }); R.ton(YOL.rect(-1400, zy + 34, 4800, 1600), .72, 1, { kenar: false });
  { const r = rng(7); for (let i = 0; i < 50; i++) { const y = zy + 60 + r() * 600, x = -800 + r() * 3400, l = 40 + r() * 140; R.cizgi(YOL.poly([[x, y], [x + l, y + 1]], false), 1.4 + (y - zy) / 300, .6, .35); } }
  if ((o.gunes || 0) > 0) { const g = R.g(), u = o.gunes; g.save(); const gr = g.createLinearGradient(-800, 0, 2600, 0); gr.addColorStop(0, `rgba(255,238,200,${.8 * u})`); gr.addColorStop(.6, `rgba(255,238,200,${.4 * u})`); gr.addColorStop(1, 'rgba(255,236,196,0)'); g.fillStyle = gr;
    g.beginPath(); g.moveTo(-1400, zy + 70); g.lineTo(lerp(-1400, 3000, E.out2(u)), zy + 96); g.lineTo(lerp(-1400, 3000, E.out2(u)), zy + 210); g.lineTo(-1400, zy + 250); g.closePath(); g.fill(); g.restore();   // alçak yan güneş: kuma yatay vuran ışık şeridi (soldan)
    R.ton(YOL.poly([[-1400, zy + 120], [lerp(-1400, 2600, E.out2(u)), zy + 140], [lerp(-1400, 2600, E.out2(u)) - 60, zy + 190], [-1400, zy + 205]]), .9, .55 * u, { kenar: false }); }
  if ((o.duman ?? 0) > 0) HIPO.dumanPerde(R, t, zy + 40, zy + 300, o.duman, 9);   // duman kumun üstünde, kümelerin ardında
  R.kat(6, 1, .5); const K = o.kume || {};
  for (const [y, x0, x1, s, th] of [[zy + 120, -900, 520, 11, 41], [zy + 130, 1320, 2900, 11, 42], [zy + 250, -900, 800, 14, 43], [zy + 240, 1500, 2900, 14, 44], [zy + 420, -900, 300, 18, 45], [zy + 410, 1900, 2900, 18, 46]])
    F_kume(R, { y, x0, x1, s, tohum: th, t, dagink: true, sopa: .14, hedef: F_H.lx, burun: .5, ...K });
}

// ═══ F. İncil ve gerdanlık ═══
// P066 (264,55; 7,32 sn) geniş → orta (P066 + P067): dumanlı sabah Hipodrom, karşı tribün ve loca; duman kumun üstünde akıyor. Kamera tribünden loca merdivenine iner.
// (`sekiz` çapası atıldı: üstteki duman örtüsü kamera hareketinin içinde ikiye ayrılır.) `pazar`da alçak yan güneş dumanın arasından kuma yatay vurur;
// `Jüstinyen`de merdivendeki imparatorun diadem bandı ışık alır; `çıkıyor`da dolu parapete varır; `İncil`de göğüs hizasındaki kitabın kapağı karanlıktan ışığa çıkar
pf('P066', (R, st) => { const t = st.t, lt = t - st.at, pz = ey(st, 'pazar', .8, E.io2), ju = ey(st, 'justinyen', .45), ic = ey(st, 'incil', .5),
    C = E_(st, 'cikiyor') - st.at, w = clamp((lt - 2.55) / (C - 2.55)), { lx, zy, lf } = F_H;
  R.havuz(lerp(700, lx - 160, clamp((lt - 2.4) / 1.6)), lerp(420, 380, pz), lerp(1500, 900, clamp((lt - 2.4) / 1.6)), { kar: lerp(.36, .3, pz), isi: .1 + .08 * pz, renk: '255,228,184' });
  F_hipoSet(R, t, { gok: E.io2(clamp((lt - .25) / 1.1)) });
  R.kat(2, 1, .4); F_tribun(R);
  // Jüstinyen: yürüyerek merdivenden locaya çıkar (yol: zemin → basamaklar → loca döşemesi → parapet)
  R.kat(3, 1, .7); F_taht(R);
  const yol = [[F_H.st0 - 140, zy], [F_H.st0, zy], [F_H.st1, lf], [lx - 70, lf]], Ls = yol.slice(1).map((p, i) => Math.hypot(p[0] - yol[i][0], p[1] - yol[i][1])), Lt = Ls.reduce((a, b) => a + b);
  let d = E.io2(w) * Lt, jx = yol[0][0], jy = yol[0][1]; for (let i = 0; i < Ls.length; i++) { if (d <= Ls[i]) { const u = d / Ls[i]; jx = lerp(yol[i][0], yol[i + 1][0], u); jy = lerp(yol[i][1], yol[i + 1][1], u); break; } d -= Ls[i]; if (i === Ls.length - 1) [jx, jy] = yol[3]; }
  const yuru = w > 0 && w < 1, JO = { x: jx, y: jy, boy: F_H.boy, f: 1, poz: yuru ? 'yuru' : 'dur', faz: E.io2(w) * Lt / 170, go: yuru ? 1 : 0, basEgim: .02 * Math.sin(t * .8) };
  const k = F_just(R, JO, { bantA: lerp(.35, 1, ju), isik: ju * .5 });
  { const bx = k.omuz[0] + F_H.boy * .09, by = k.omuz[1] + F_H.boy * .2;   // kitap göğüs hizasında, gövdenin önünde (Neon v1: kalkan/bohça okunuyordu: baştan açık, net dikdörtgen, sayfa bloğu görünür; yalnız altta tek kısa yen)
    R.kat(4, 1, .6); F_kodeks(R, bx, by, 36, 48, lerp(.55, 1, ic)); F_yen(R, bx - 24, by + 2, 10, 30, 2.4); }
  F_parapet(R, t);
  F_kum(R, t, { gunes: pz, duman: .9, kume: { dalga: .25 } });
  R.kat(8, 1.3, .5); F_kume(R, { y: 1010, x0: -900, x1: 2900, s: 21, tohum: 99, t, dagink: true, burun: 0, renk: 'rgb(30,24,19)' });   // ön çerçeve: bizim tribündeki başların arkası + dolu taş kenar (alçak açı; kamera inince çıkar)
  R.ton(YOL.rect(-1400, 930, 4800, 500), .3, 1, { kw: 4 }); R.ton(YOL.rect(-1400, 930, 4800, 12), .44, 1, { kenar: false });
}, { pazar: [0, 640, 1920, 300], justinyen: [700, 330, 320, 120], cikiyor: [1040, 300, 320, 220], incil: [1060, 320, 160, 100] },
  [[0, { x: 960, y: 400, z: 1 }], ['@pazar-0.35', { x: 954, y: 404, z: 1.02 }], ['@pazar', { x: 953, y: 405, z: 1.025 }, E.out3], [.36, { x: 975, y: 405, z: 1.1 }], [.47, { x: 1010, y: 410, z: 1.85 }],
    ['@cikiyor-0.35', { x: 1050, y: 380, z: 2.12 }], ['@cikiyor', { x: 1056, y: 378, z: 2.16 }, E.out3], ['@incil', { x: 1074, y: 372, z: 2.24 }, E.out3], [1, { x: 1080, y: 370, z: 2.3 }]]);

// P068 (271,87; 5,88 sn) yakın: loca parapeti (P075 ile aynı kadraj ve aynı dünya: taht sağda). Neon: baş kadraj dışındaydı; yemin eden görünsün.
// Jüstinyen tahtın SOLUNDA, profilde SAĞA dönük (P066 genişiyle aynı taraf ve yön: 180 derece kuralı), baş ve diadem (okre bant, koyu taş) kadrajda; kitap göğsünün önünde iki yen ağzı arasında, kapalı.
// `yemin`de kitap yen ağızlarından parapete iner, kapağı kalabalığa dönük oturur (sayfa açılmaz), baş hafifçe kitaba eğilir; `cezalandırmayacak`ta aşağıdaki kümede başlar locaya kalkar;
// `affedilecek`te baş dalgası durulur, eğik sopalar iner (oturma ve yatma yok)
const F_LY = { py: 560, x0: 380, x1: 1540, ox0: 560, ox1: 1160, kx: 990, kw: 220, kh: 160, jx: 730, tx: 1250 };   // yakın loca kadrajı: parapet üstü py, örtü ox0..ox1, kitap kx, Jüstinyen jx, taht ortası tx (P068 ve P075 ortak; taht sağda: P066/P069/P074 genişinde taht loca ortasının sağında)
function F_locaYakin(R, t, o = {}) { const { py, x0, x1, ox0, ox1 } = F_LY;
  R.kat(0, .6, 0); R.ton(YOL.rect(-800, -600, 3600, 1900), .14, 1, { kenar: false }); R.ton(YOL.rect(x0 - 160, -600, 70, py + 600), .3, 1, { kw: 3 }); R.ton(YOL.rect(x1 + 90, -600, 70, py + 600), .3, 1, { kw: 3 });   // loca içi karanlık, iki yan taş
  if (o.taht) { const tx = F_LY.tx; R.ton(YOL.rect(tx - 165, 60, 330, py), .3, 1, { kw: 2 }); R.ton(YOL.rect(tx - 141, 90, 282, py), .36, 1, { kenar: false }); }   // tahtın arkalığı (düz tepeli; P068 ve P075'te aynı yerde)
  return o; }
function F_locaOn(R, t, o = {}) { const { py, x0, x1, ox0, ox1 } = F_LY;
  R.kat(4, 1, .6); R.ton(YOL.rect(x0 - 600, py, x1 - x0 + 1200, 900), .46, 1, { kw: 5 }); R.ton(YOL.rect(x0 - 600, py, x1 - x0 + 1200, 26), .62, 1, { kenar: false });
  F_ortu(R, ox0, ox1, py + 26, py + 250, t, o.ortuV ?? .7, o.ortuB ?? 0); }
// aşağıdaki küme (yakın kadrajın altında, sırtı bize: başlar locaya dönük)
function F_kumeAlt(R, t, o = {}) { R.kat(6, 1.1, .5); for (const [y, s, th, x0, x1] of [[1130, 44, 71, -300, 2200], [1260, 58, 72, -400, 2300]]) F_kume(R, { y, x0, x1, s, tohum: th, t, burun: 0, yj: 1.2, ...o }); }
pf('P068', (R, st) => { const t = st.t, ym = ey(st, 'yemin', .5, E.out3), cz = ey(st, 'cezalandirmayacak', .3, E.out3), af = ey(st, 'affedilecek', .7, E.io2), { py, kx, jx } = F_LY;
  R.havuz(kx - 120, 380, 1100, { kar: .45, isi: .12 + .06 * ym, renk: '255,228,184' }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .5, x: 300, y: 200 });
  F_locaYakin(R, t, { taht: true });
  R.kat(3, 1, .7); const S = 1300, k = D_just(R, { x: jx, y: py + 930, boy: S, f: 1, basEgim: lerp(0, .1, ym) + .01 * Math.sin(t * .9), egim: .01 * Math.sin(t * .7) }, { bant: 1, tas: .14, isik: .3 });   // profil + diadem (okre bant, koyu taş)
  const kw = 150, kh = 205, by0 = py - 70, by = lerp(by0, py, ym), yx = lerp(0, 18, ym);   /* kodeks dik (en < boy): kutu okunmasın */   // kitabın alt kenarı: yen ağızları arasından parapete iner; yenler kitapla birlikte biraz alçalır
  F_yen(R, kx + kw / 2 - 6, by - kh * .3, 54, 260, 2.75, { pay: 3 }); F_yen(R, kx - kw / 2 - 2, by - kh * .4, 60, 140, 2.6, { pay: 3 });   // iki kol soldan (gövdeden) gelir; uzak kolun yeni kitabın ardında, yalnız ağzı sağ kenarda   // iki kol sağdan (gövdeden) gelir, yen ağızları kitabın iki yanında
  F_locaOn(R, t);
  R.kat(5, 1, .6); F_kodeks(R, kx, by, kw, kh, .85);
  F_kumeAlt(R, t, { dalga: lerp(lerp(.45, .7, cz), .05, af), kalk: 1.5 * cz, sopa: .3, sopaU: lerp(lerp(.6, 1, cz), .15, af) });   /* `cezalandırmayacak`ta başlar kalkar, sopalar yükselir, dalga artar */
}, { yemin: [700, 340, 460, 340], cezalandirmayacak: [0, 860, 1920, 220], affedilecek: [0, 760, 1920, 320] },
  [[0, { x: 940, y: 480, z: 1.14 }], ['@yemin-0.35', { x: 942, y: 484, z: 1.16 }], ['@yemin', { x: 942, y: 485, z: 1.162 }, E.out3], ['@cezalandirmayacak', { x: 950, y: 510, z: 1.17 }], ['@cezalandirmayacak+0.5', { x: 951, y: 512, z: 1.172 }, E.out3], ['@affedilecek-0.6', { x: 954, y: 518, z: 1.2 }, E.io2], ['@affedilecek', { x: 955, y: 520, z: 1.202 }, E.lin], [1, { x: 958, y: 524, z: 1.235 }, E.lin]]   /* yemin sonrası donukluk (merkez v5): sözcükler arasında yavaş itme */);

// P069 (277,74; 4,58 sn) geniş: tribünler (P066'nın dünyası); duman kalkıyor. `başka`da tribünün üstündeki duman perdesi yarılır, arka tribündeki küme görünür;
// `cevap`ta bütün kümelerde başlar locadan yana döner, eğik sopalar yeniden kalkar; `Hypatios`ta iki tribünden açık yaylı ses halkaları dalga dalga locaya ilerler
pf('P069', (R, st) => { const t = st.t, lt = t - st.at, bs = ey(st, 'baska', .7, E.io2), cv = ey(st, 'cevap', .5), hy = E.out2(clamp((t - E_(st, 'hypatios')) / .35)), { lx, zy, lf } = F_H;
  R.havuz(900, 420, 1500, { kar: .32, isi: .14, renk: '255,228,184' });
  F_hipoSet(R, t, { gok: 1 });
  R.kat(2, 1, .4); F_tribun(R);
  // arka tribündeki küme (perdenin ardında; tribün basamağında ayakta)
  F_kume(R, { y: 430, x0: 180, x1: 640, s: 13, tohum: 81, t, yj: .9, dagink: true, hedef: lx, don: cv, sopa: .3, sopaU: lerp(.35, 1, cv), sopaYat: cv, sopaHedef: -.6, dalga: .3 * cv + .5 * hy, kol: .45, kolU: hy, salla: hy });
  R.kat(3, 1, .7); F_taht(R);
  { const gc = ey(st, 'hypatios', .6, E.io2), A = 1 - .75 * gc; F_just(R, { x: lx - 70 - 34 * gc, y: lf, boy: F_H.boy, f: 1, basEgim: .02 * Math.sin(t * .9) - .06 * gc }, { renk: `rgba(33,30,29,${A.toFixed(3)})`, payA: A, bantA: A, tasA: A, icA: A, isik: .3 * A }); }   /* Neon v5: loca boş kalmasın; Jüstinyen yemin yerinde, `Hypatios`ta geriye, karanlığa çekilir */
  F_parapet(R, t); F_kodeks(R, lx - 22, F_H.lp, 20, 27, .8);   /* kitap parapette (P068'de konduğu yer) */
  // duman perdesi (saydam toz): tribünün sol yarısında; `başka`da ikiye yarılır (iki yarı yana kayar), genel duman yükselerek incelir
  R.kat(5, 1, 0); { const r = rng(12); for (const sg of [-1, 1]) { const ox = sg < 0 ? -bs * 400 : bs * 130, cx = 410 + sg * 150 + ox; for (let i = 0; i < 4; i++) { const cy = 230 + i * 95 - lt * 14, rw = 230 + r() * 80, rh = 70 + r() * 30;
      E_dol(R, YOL.sp(Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, q = .75 + r() * .4; return [cx + Math.cos(an) * rw * q, cy + Math.sin(an) * rh * q]; }), true, .9), 'rgb(190,178,160)', .62 * (1 - bs * (sg < 0 ? .7 : .95)), 26); } } }   /* Neon: opak bej, parmaklı leke okunuyordu; şimdi saydam, yumuşak kenarlı gri toz-duman (tribün ardından seçilir) */
  F_kum(R, t, { duman: lerp(.8, .4, clamp(lt / 4)), kume: { hedef: lx, don: cv, sopa: .4, sopaU: lerp(.35, 1, cv), sopaYat: cv * .6, sopaHedef: .7, kol: .45, kolU: hy, salla: hy, dalga: .5 * hy } });   /* merkez (Neon v1): ses yayı yok (Wi-Fi simgesi okunuyordu); bağırış kalkan kollar, sallanan sopalar, 0,3 sn sarsıntı ve HİPATYOS! yazısıyla */
}, { baska: [200, 160, 700, 440], cevap: [0, 380, 1920, 500], hypatios: [0, 360, 1920, 560] },
  [[0, { x: 1000, y: 440, z: 1.22 }], ['@baska-0.35', { x: 960, y: 430, z: 1.16 }], ['@baska', { x: 958, y: 430, z: 1.155 }, E.out3], ['@cevap', { x: 950, y: 432, z: 1.12 }], ['@hypatios', { x: 940, y: 436, z: 1.07 }], ['@hypatios+0.07', { x: 949, y: 431, z: 1.072 }, E.lin], ['@hypatios+0.15', { x: 933, y: 440, z: 1.07 }, E.lin], ['@hypatios+0.23', { x: 945, y: 433, z: 1.068 }, E.lin], ['@hypatios+0.31', { x: 938, y: 437, z: 1.066 }, E.lin], [1, { x: 935, y: 438, z: 1.02 }]],
  { ust: (ctx, st) => { const N = E_(st, 'hypatios'); if (st.t < N) return; F_yazi(ctx, st.t - N); } });

// HİPATYOS! (NİKA! ile aynı biçim ve konum: üst orta, Bebas 180 px, büyükten oturur; alt banda değil). P069'da `Hypatios`tan başlar, P070'in ilk 0,45 sn'sinde söner (toplam ~2 sn)
function F_yazi(ctx, d) { const u = clamp(d / .18), a = d < 1.6 ? 1 : clamp(1 - (d - 1.6) / .42); if (a <= 0) return; ctx.save(); ctx.translate(960, 200); const sc = lerp(1.25, 1, E.out2(u)); ctx.scale(sc, sc); etiket(ctx, 'Hipatyos!', 0, 0, u * a, { px: 180, align: 'center', golge: 'rgba(0,0,0,.65)', ls: 10 }); ctx.restore(); }
// P070 (282,33; 2,74 sn) orta: HYPATİOS-EV (iki planın birincisi). Yan duvarda nişte kandil (kemer ortasında asılı kandil yok).
// `eski`de siluet ve cübbe karanlıktan ışığa çıkar (ad ilk geçtiğinde imza; etiket yok); `imparatorun` (çapa atıldı; sözcüksüz 1,5 sn) arkasındaki duvara eski bir imparatorun gölgesi düşer (P029 işareti)
pf('P070', (R, st) => { const t = st.t, es = ey(st, 'eski', .5), ip = ey(st, 'imparator', .35, E.io2);
  R.havuz(lerp(560, 880, es), 560, lerp(420, 980, es), { kar: lerp(.72, .42, es), isi: .1 + .1 * es, renk: '255,214,150', parla: { x: 330, y: 560, r: 90, a: .45 } }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .15 + .65 * es, x: 330, y: 560 });
  R.kat(0, .7, 0); R.ton(YOL.rect(-800, -600, 3600, 1560), .56, 1, { kenar: false }); for (let i = 0; i < 5; i++) R.ton(YOL.rect(-800, 120 + i * 4, 3600, 3), .5, 1, { kenar: false });
  R.ton(YOL.rect(-800, 940, 3600, 700), .4, 1, { kenar: false }); for (let i = 0; i < 6; i++) R.cizgi(YOL.poly([[-800, 960 + i * 34], [2800, 960 + i * 34]], false), 2, .32, .5);   // sıvalı duvar + döşeme
  // yan duvar nişi + kandil (nişin dibinde, oturur; asılı değil)
  R.ton(YOL.P(q => { q.moveTo(230, 640); q.lineTo(230, 470); q.arc(330, 470, 100, Math.PI, 0); q.lineTo(430, 640); q.closePath(); }), .22, 1, { kw: 3 }); R.ton(YOL.rect(210, 640, 240, 20), .5, 1, { kw: 2 });
  R.ton(YOL.P(q => { q.ellipse(330, 626, 34, 12, 0, 0, TAU); q.moveTo(352, 622); q.lineTo(384, 610); q.lineTo(372, 628); }), .34, 1, { kw: 2 }); { const fl = Math.sin(t * 11) * 1.5; R.ates(YOL.ell(379, 596 + fl * .5, 9, 15 + fl, .25), .75, { a: .85 }); }   // yuvarlak dilli küçük alev (sivri diş yok)
  // imparatorun gölgesi: arka duvara (sağda) düşer; taçlı yaşlı profil, bulanık, saydam
  if (ip > 0) { const tx = 1440, ty = 880, S = 1.25, gk = KISI.yap({ cins: 'e', yas: .78, donem: '532', sapka: 'tac532', poz: 'otur', x: tx + 40 * S, y: ty - 6, boy: 600, f: -1, baston: false, egim: -.16, basEgim: -.08 }), g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0);   // P029'un yeğen işareti: duvarda düz tepeli tahtın gölgesi + DİK oturan taçlı yaşlı imparator (Neon v1: net kenarlı ve soluk; bulanık eğilen gölge değil)
    const oc = new OffscreenCanvas(g.canvas.width, g.canvas.height), og = oc.getContext('2d'); og.setTransform(g.getTransform()); og.translate(lerp(40, 0, ip), 0); og.fillStyle = 'rgb(28,18,10)';   // tek parça gölge (üst üste binen parçalar koyulaşmasın)
    for (const p of [YOL.rect(tx + 150 * S, ty - 470 * S, 70 * S, 330 * S), YOL.rect(tx + 140 * S, ty - 482 * S, 90 * S, 16 * S), YOL.rect(tx - 140 * S, ty - 164 * S, 320 * S, 24 * S), YOL.rect(tx + 140 * S, ty - 140 * S, 24 * S, 140 * S), YOL.rect(tx - 120 * S, ty - 140 * S, 24 * S, 140 * S), YOL.rect(tx - 250 * S, ty - 30 * S, 130 * S, 30 * S), ...gk.koyu.l]) og.fill(p); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = .3 * ip; g.drawImage(oc, 0, 0); g.restore(); }
  R.kat(3, 1, .8); F_hypatios(R, { x: 900, y: 960, boy: 600, f: -1, isik: es, basEgim: .02 * Math.sin(t * .9), payA: lerp(.2, 1, es) });
}, { eski: [700, 360, 420, 600], imparator: [[1150, 260, 560, 640], '1.47'] },
  [[0, { x: 900, y: 560, z: 1 }], ['@eski-0.35', { x: 902, y: 562, z: 1.03 }], ['@eski', { x: 903, y: 562, z: 1.035 }, E.out3], [1, { x: 940, y: 560, z: 1.08 }]],
  { ust: (ctx, st) => F_yazi(ctx, st.t - st.at + 1.56) });

// P071 (285,07; 3,95 sn) geniş: gece, saray avlusu. Hypatios avlunun ışık havuzunda yürüyor; arka cephede yüksek pencere.
// `Jüstinyen`de pencerede Jüstinyen'in silueti ışığa çıkar (koyu chlamys, yanda yamuk tablion); `göndermişti`de Hypatios havuzdan karanlığa yürür, havuz ardından daralır (kapı motifi yok)
pf('P071', (R, st) => { const t = st.t, lt = t - st.at, ju = ey(st, 'justinyen', .5), G = E_(st, 'gondermisti') - st.at, gd = ey(st, 'gondermisti', 1.0, E.io2);
  const hx = lt < G ? 620 + 60 * lt : 620 + 60 * G + 60 * (lt - G) + 560 * gd, hr = lerp(330, 120, gd);
  R.palet('gece'); R.havuz(lerp(700, 860, clamp(lt / G)), 900, hr * 2.2, { kar: .62, isi: .14, renk: '255,214,160' });
  R.kat(0, .6, 0); R.ton(YOL.rect(-800, -600, 3600, 900), .2, 1, { kenar: false });   // gece gökü
  R.kat(1, .85, .4); R.ton(YOL.rect(-800, 80, 3600, 880), .32, 1, { kenar: false }); R.ton(YOL.rect(-800, 64, 3600, 22), .4, 1, { kw: 2 });   // saray cephesi
  for (let i = 0; i < 8; i++) { const ax = -260 + i * 300; R.ton(YOL.P(q => { q.moveTo(ax, 960); q.lineTo(ax, 720); q.arc(ax + 90, 720, 90, Math.PI, 0); q.lineTo(ax + 180, 960); q.closePath(); }), .2, 1, { kenar: false }); }   // revak kemerleri (karanlık)
  // yüksek pencere: `Jüstinyen`de içi yanar, siluet ışığa çıkar
  const wx0 = 1220, wx1 = 1440, wy0 = 150, wy1 = 420; R.ton(YOL.rect(wx0 - 24, wy0 - 24, wx1 - wx0 + 48, wy1 - wy0 + 50), .26, 1, { kw: 3 });
  R.ton(YOL.P(q => { q.moveTo(wx0, wy1); q.lineTo(wx0, wy0 + 110); q.arc((wx0 + wx1) / 2, wy0 + 110, 110, Math.PI, 0); q.lineTo(wx1, wy1); q.closePath(); }), lerp(.12, .78, ju), 1, { kenar: false });
  if (ju > 0) R.isik((wx0 + wx1) / 2, wy0 + 160, 300, .3 * ju);
  R.kat(2, .85, .4); R.klipYol(YOL.P(q => { q.moveTo(wx0, wy1); q.lineTo(wx0, wy0 + 110); q.arc((wx0 + wx1) / 2, wy0 + 110, 110, Math.PI, 0); q.lineTo(wx1, wy1); q.closePath(); }));
  F_just(R, { x: 1338, y: 515, boy: 330, f: -1, basEgim: -.04 }, { renk: `rgba(24,20,18,${ju})`, payA: ju, bantA: ju, tasA: ju, isik: ju * .5, icA: ju }); R.klipBitir();
  R.ton(YOL.rect(wx0 - 30, wy1, wx1 - wx0 + 60, 24), .3, 1, { kw: 3 });   // pencere eşiği
  // avlu döşemesi + ışık havuzu (taşta açık leke; yürüdükçe ardında daralır)
  R.kat(1, .85, .4); R.ton(YOL.rect(-800, 960, 3600, 700), .38, 1, { kenar: false }); for (let i = 0; i < 7; i++) R.cizgi(YOL.poly([[-800, 980 + i * 26], [2800, 980 + i * 26]], false), 2, .3, .45);
  { const g = R.g(), cx = lerp(700, 860, clamp(lt / G)), gr = g.createRadialGradient(cx, 1000, 0, cx, 1000, hr); gr.addColorStop(0, 'rgba(255,224,170,.42)'); gr.addColorStop(1, 'rgba(255,224,170,0)'); g.save(); g.fillStyle = gr; g.beginPath(); g.ellipse(cx, 1000, hr, hr * .2, 0, 0, TAU); g.fill(); g.restore(); }
  R.kat(3, 1, .7); const yuru = true; F_hypatios(R, { x: hx, y: 965, boy: 330, f: 1, poz: yuru ? 'yuru' : 'dur', faz: (hx - 620) / 260, go: 1, isik: lerp(.8, .3, gd), payA: lerp(.7, .4, gd) });
}, { justinyen: [1220, 150, 220, 280], gondermisti: [600, 560, 900, 420] },
  [[0, { x: 960, y: 540, z: 1.06 }], ['@justinyen-0.35', { x: 960, y: 535, z: 1.045 }], ['@justinyen', { x: 960, y: 534, z: 1.042 }, E.out3], ['@gondermisti', { x: 960, y: 532, z: 1.02 }], [1, { x: 960, y: 530, z: 1 }]]);

// P072 (289,02; 6,97 sn) orta: HYPATİOS-EV'in ikinci planı, evin avlusu (gündüz, duman), meşale ışığı dalgalanıyor.
// `evinden`de meşaleli küme avluya dolar (yeni şerit sıraları; arka); `Prokopios'a`da meşale ve sopalar Hypatios'a doğru yatar (Savaşlar kaydı anlatımda; köşe kodu yok);
// `karısı`nda gölgede duran karısı ışığa adım atar ve ona sarılır: iki figür TEK KESİK siluet olur (el yok, merkez notu); `bırakmamaya`da küme öne uzanıp onu çeker,
// sarılı çift birlikte kümeye doğru bir adım sürüklenir, kadın geriye yaslanıp tutar; ayrılma yok (Neon: kendiliğinden ayrılıyordu), plan sarılı hâlde kesilir
pf('P072', (R, st) => { const t = st.t, ev = ey(st, 'evinden', .9, E.io2), pr = ey(st, 'prokopiosa', .6, E.io2), ka = ey(st, 'karisi', .55, E.io2), br = ey(st, 'birakmamaya', .55, E.out3), tek = 0;   /* br: kümenin çekişi (sarılı çift sürüklenir; kopma yok) */
  const fl = .04 * Math.sin(t * 7.3) + .03 * Math.sin(t * 11.1);
  R.havuz(lerp(1000, 1080, ka), 640, 900 + 40 * Math.sin(t * 6), { kar: .4, isi: .14 + fl, renk: '255,206,140' }); R.kenarIsik({ katlar: [3], d: 4, r: 1000, a: .55, x: 400, y: 400 });
  R.kat(0, .5, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1000), .58, .72, -300, 300); F_duman(R, 1500, 200, .8, t, 5, .5, .6);
  R.kat(1, .8, .4); R.ton(YOL.rect(-800, 260, 3600, 700), .5, 1, { kw: 3 }); R.ton(YOL.rect(-800, 244, 3600, 24), .42, 1, { kw: 2 });   // avlu duvarı
  R.ton(YOL.P(q => { q.moveTo(80, 960); q.lineTo(80, 560); q.arc(270, 560, 190, Math.PI, 0); q.lineTo(460, 960); q.closePath(); }), .2, 1, { kw: 3 });   // avlu kapısı açıklığı (kanatsız; küme buradan dolar)
  R.ton(YOL.rect(1500, 420, 200, 300), .3, 1, { kw: 3 });   // duvarda pencere boşluğu (karanlık)
  R.ton(YOL.rect(-800, 955, 3600, 700), .46, 1, { kenar: false }); for (let i = 0; i < 6; i++) R.cizgi(YOL.poly([[-800, 975 + i * 30], [2800, 975 + i * 30]], false), 2, .38, .45);
  // meşaleli küme: kapıdan avluya dolar (arka sıralar), sopalar ve meşaleler `Prokopios'a`da Hypatios'a doğru yatar
  R.kat(2, .9, .5); const kx1 = lerp(330, 820, ev) + 170 * br, K = { t, hedef: 1100, mesale: .3, sopa: .25, sopaYat: pr, sopaHedef: .75, dalga: .25 };
  F_kume(R, { y: 840, x0: -300, x1: kx1 - 60, s: 15, tohum: 91, ...K, dagink: true }); F_kume(R, { y: 900, x0: -300, x1: kx1, s: 19, tohum: 92, ...K });
  if (ev > 0) F_kume(R, { y: 960, x0: -300, x1: lerp(-300, kx1 - 180, ev), s: 23, tohum: 93, ...K, mesale: .35 });
  // Hypatios + karısı: `karısı`nda kadın ona adım atar, iki kesik tek kâğıt olur; `bırakmamaya`da adam yürür, kâğıt gerilip kopar
  R.kat(3, 1, .8); const HY = 960, HB = 540, ce = E.io2(clamp((t - E_(st, 'karisi') - .6) / .9)), hx = 1120 + 16 * ce - 95 * br, kxx = lerp(1450, 1188, ka) + 10 * ce - 70 * br, kegim = lerp(0, -.2, ka) + .07 * ce + .12 * br;   // ce: kadın onu hafifçe geri çeker; `bırakmamaya`da çift birlikte kümeye sürüklenir, kadın geriye yaslanıp tutar
  const KO = { ...F_KARI, x: kxx, y: HY, boy: HB * .94, f: -1, poz: ka > 0 && ka < 1 ? 'yuru' : 'dur', faz: ka * .7, go: Math.sin(ka * Math.PI), egim: kegim, basEgim: lerp(.02, .3, ka) * (1 - tek) + .1 * tek }, kk = KISI.yap(KO);
  // sarılan kol: omzundan adamın sırtını sarar (el yok, yen ağzıyla biter); ince açık konturla iki siluetten ayrılır. Kopunca kol kendi gövdesine döner
  let kol = null; if (ka > .5) { const [sx, sy] = kk.omuz, ex0 = hx + HB * .02, ey0 = HY - HB * .5, ri = E.io2(clamp(tek)), ex = lerp(lerp(sx, ex0, clamp((ka - .5) * 2)), sx - HB * .05, ri), ey = lerp(lerp(sy + HB * .1, ey0, clamp((ka - .5) * 2)), sy + HB * .22, ri), w = HB * .046, dx = ex - sx, dy = ey - sy, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
    kol = YOL.sp([[sx + nx * w * .6, sy + ny * w * .6], [lerp(sx, ex, .5) + nx * w * .5 - HB * .012, lerp(sy, ey, .5) + ny * w * .5 - HB * .02], [ex + nx * w * .75, ey + ny * w * .75], [ex - nx * w * .75, ey - ny * w * .75], [lerp(sx, ex, .5) - nx * w * .5 - HB * .012, lerp(sy, ey, .5) - ny * w * .5 - HB * .02], [sx - nx * w * .6, sy - ny * w * .6]], true, .5); }
  const birlesik = ka > .9 && tek <= 0;
  const hk = F_hypatios(R, { x: hx, y: HY, boy: HB, f: -1, poz: br > 0 && br < 1 ? 'yuru' : 'dur', faz: br * .6, go: .6 * Math.sin(br * Math.PI), egim: -.06 * br, isik: .9, ek: birlesik ? [...kk.koyu.l, kol] : undefined, basEgim: .02 * Math.sin(t * .8) });
  if (!birlesik) { R.koyu(kol ? { l: [...kk.koyu.l, kol] } : kk.koyu, { payA: lerp(.4, 1, ka) }); if (kk.ic.l.length) R.ic(kk.ic, 2); }   // birleşikken kadının iç kesikleri yok: tek kâğıt
  if (kol) { const e = R.IC_RENK; R.IC_RENK = 'rgba(226,206,168,.85)'; R.ic(kol, 2.4); R.IC_RENK = e; }   // Neon v1: sarılan kol ince açık konturla ayrılır (tek siyah blok okunuyordu)
  // gölge: kadın `karısı`ndan önce ışığın dışında (sağ yanda karanlık şerit)
  R.kat(7, 1, 0); { const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save(); const gr = g.createLinearGradient(1280, 0, 1560, 0); gr.addColorStop(0, 'rgba(14,9,6,0)'); gr.addColorStop(1, `rgba(14,9,6,${.78 * (1 - ka * .85)})`); g.fillStyle = gr; g.fillRect(1280, -600, 1800, 2000); g.restore(); }
}, { evinden: [0, 560, 860, 420], prokopiosa: [0, 420, 860, 400], karisi: [1100, 380, 420, 600], birakmamaya: [800, 380, 520, 600] },
  [[0, { x: 960, y: 590, z: 1 }], ['@evinden-0.35', { x: 950, y: 590, z: 1.02 }], ['@evinden', { x: 948, y: 590, z: 1.022 }, E.out3], ['@prokopiosa', { x: 970, y: 592, z: 1.04 }], ['@karisi', { x: 1010, y: 596, z: 1.06 }, E.out3], ['@birakmamaya', { x: 1000, y: 598, z: 1.08 }, E.out3], [1, { x: 990, y: 600, z: 1.09 }]]);

// P073 (295,99; 4,03 sn) geniş → yakın: Konstantin Forumu (ŞEHİR-532; sütunun filmdeki ilk ve tek görünüşü). Sütun kalın porfir gövde, iki halka, kaide; TEPESİ kadrajın üst kenarında kesilir (tur 04, Ön sınama 1 yedeği).
// Neon v1 (merkez): gerdanlık bölümün kilit olgusu, yakında net olsun. Genişte sütun (solunda boşluk); kamera kaidenin dibindeki Hypatios'a yakına iter (bel üstü). (`yok` çapası atıldı: boş yastık kamera hareketinin içinde ışık alır.)
// `Başına`da iki figür Hypatios'a bir adım yaklaşır; `gerdanlık`ta iki kol silueti (el yok, yen ağzı) yukarıdan okre burma halkayı başına indirir; halka alın çizgisine oturur, okre bant kalır; kollar çekilir
const F_FOR = { zy: 960, cx: 700, cw: 330, kx0: 330, kx1: 1070, ky: 640, sx1: 1180, sy: 900, hx: 1300, hb: 300 };
pf('P073', (R, st) => { const t = st.t, lt = t - st.at, yk = E.io2(clamp((lt - .2) / .5)), ba = ey(st, 'basina', .25, E.out3), G = E_(st, 'gerdanlik'), gIs = ey(st, 'gerdanlik', .15), gk = E.io3(clamp((t - G - .1) / .45)), kc = E.io2(clamp((t - G - .8) / .5)), { zy, cx, cw, kx0, kx1, ky, sx1, sy, hx, hb } = F_FOR;
  R.havuz(lerp(820, 1300, clamp((lt - .6) / 1.4)), lerp(620, 700, clamp(lt / 2)), lerp(1400, 700, clamp((lt - .6) / 1.4)), { kar: .36, isi: .14, renk: '255,226,180' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .6, x: 300, y: 300 });
  R.kat(0, .4, 0); R.tonGrad(YOL.rect(-1400, -1800, 4800, 2400), .58, .76, -900, 500);   /* duman yok: sütunun yanında duman baca okunur (Sabit 7) */
  // forumun revakları (alçak kemer dizisi, düz damlı; kule yok, kubbe yok)
  R.kat(1, .7, .4); R.ton(YOL.rect(-1400, 470, 4800, 300), .48, 1, { kw: 3 }); R.ton(YOL.rect(-1400, 452, 4800, 26), .4, 1, { kw: 2 });
  for (let i = 0; i < 22; i++) { const ax = -1300 + i * 190; R.ton(YOL.P(q => { q.moveTo(ax, 770); q.lineTo(ax, 590); q.arc(ax + 60, 590, 60, Math.PI, 0); q.lineTo(ax + 120, 770); q.closePath(); }), .26, 1, { kenar: false }); }
  R.ton(YOL.rect(-1400, 770, 4800, 900), .62, 1, { kenar: false }); for (let i = 0; i < 9; i++) R.cizgi(YOL.poly([[-1400, 800 + i * 40 + i * i * 3], [3400, 800 + i * 40 + i * i * 3]], false), 2, .52, .4);   // forum döşemesi
  R.kat(2, .75, .5); F_kume(R, { y: 780, x0: -1400, x1: 230, s: 11, tohum: 101, t, dagink: true, sopa: .1, dalga: .2 }); F_kume(R, { y: 790, x0: 1500, x1: 3400, s: 11, tohum: 102, t, dagink: true, sopa: .1, dalga: .2 });
  // Konstantin sütunu: kalın, yuvarlak gölgeli porfir gövde (doygunluksuz orta-koyu taş: koyu blok okunmasın), iki açık halka, kaide + basamak; tepesi kadrajın üstünde
  R.kat(3, 1, .7); R.ton(YOL.rect(cx - cw / 2, -2400, cw, ky + 2400), .27, 1, { kw: 3 }); R.ton(YOL.rect(cx + cw * .18, -2400, cw * .32, ky + 2400), .2, 1, { kenar: false }); R.ton(YOL.rect(cx - cw * .36, -2400, cw * .16, ky + 2400), .36, 1, { kenar: false });
  for (const y of [120, 420]) R.ton(YOL.rect(cx - cw / 2 - 8, y, cw + 16, 22), .46, 1, { kw: 2 });   // iki halka
  R.ton(YOL.rect(cx - cw * .62, ky - 60, cw * 1.24, 40), .36, 1, { kw: 2 });   // gövde tabanı (kaideye oturur)
  R.ton(YOL.rect(kx0, ky, kx1 - kx0, sy - ky), .5, 1, { kw: 4 }); R.ton(YOL.rect(kx0 - 20, ky - 24, kx1 - kx0 + 40, 30), .56, 1, { kw: 3 }); R.ton(YOL.rect(kx0 + 40, ky + 60, kx1 - kx0 - 80, sy - ky - 110), .45, 1, { kenar: false });   // kaide (düz panel)
  R.ton(YOL.rect(kx0 - 80, sy, sx1 - kx0 + 80, zy - sy), .56, 1, { kw: 3 }); R.ton(YOL.rect(kx0 - 80, sy, sx1 - kx0 + 80, 10), .66, 1, { kenar: false });   // basamak
  // boş yastık (basamakta, alçak tabure üstünde): yan ışık alır, taç yok
  R.ton(YOL.rect(470, 868, 150, 32), .34, 1, { kw: 2 }); R.ton(YOL.ell(545, 862, 86, 18), lerp(.36, .74, yk), 1, { kw: 2 }); if (yk > 0) F_ust(R, YOL.ell(520, 856, 40, 6), 'rgb(236,220,190)', .6 * yk);
  // iki figür (soylu erkekler): B basamakta, `Başına`da Hypatios'a bir adım yaklaşır; A baştan Hypatios'un hemen ARKASINDA (sağında, aynı yöne bakar), yerinde (gerdanlık ölçüm bölgesi sakin kalsın)
  const B = { ...DAN, yas: .66, x: lerp(920, 990, ba), y: sy, boy: hb * 1.0, f: 1, poz: ba > 0 && ba < 1 ? 'yuru' : 'dur', faz: ba * .5 + .3, go: Math.sin(ba * Math.PI) };
  F_kisi(R, B, { pay: 2 });
  const hk = KISI.yap({ ...F_HYP, x: hx, y: zy, boy: hb, f: -1 }), r = hk.boy * .0625, [hbx, hby] = hk.bas, gm = clamp((t - G - .5) / .18), otur = t >= G + .68;
  /* gerdanlık (Neon v3: tek uzun kol hortum okunuyordu). Yöntem: arkadaki adamın KENDİ İKİ KISA KOLU (KISI kolları: üst kol + dirsekten kırık, incelen ön kol, yen ağzı; el yok).
     Önce halka göğüs hizasında iki yen arasında DİK tutulur (yandan görülen dar dik halka); `gerdanlık`ta kollar dirsekten bükülerek kalkar, halka arkadan alın hizasına gelir,
     başın arka kenarından öne geçerken söner ve alın bandı belirir; sonra kollar yanlara iner. Başın üstünde ya da arkasında yatay halka hiçbir karede yok. */
  const g = E.out3(clamp((t - G) / .45)), dn = kc, kal = g * (1 - dn);   // kal: kolların kalkışı (0 göğüste tutuş, 1 alın hizası); dn: iniş
  const kO = [lerp(-.15, lerp(1.3, 1.02, dn), g), lerp(2.5, lerp(.85, .3, dn), g)], kAk = [lerp(kO[0] - .1, .12, dn), lerp(kO[1] + .12, .1, dn)];   // takıştan sonra: öndeki yen Hypatios'un omzunda kalır (sırta inip itme okunmasın), arkadaki kol yana iner   // dinlenme: göğüste tutuş (dirsek kırık); kalkış: üst kol omuz hizasına yakın öne, ön kol hafif yukarı (dik kalkık kol yok); iniş: yanlara
  const AO = { ...DAN, yas: .55, x: 1408, y: zy, boy: hb * 1.02, f: -1, poz: 'dur', basEgim: .03 * Math.sin(t * 1.1), kolPelerin: false, kolO: kO, kolA: kAk };
  const kA = F_kisi(R, AO, { pay: 2 });
  // Hypatios (başı açık); halka başa geçince okre bant
  F_hypatios(R, { x: hx, y: zy, boy: hb, f: -1, isik: 1, pay: 2, basEgim: .03 * Math.sin(t * .9) + .04 * clamp((t - G) / .3) * (1 - kc * .6), bant: otur ? 1 : E.io2(gm) });
  // halka: öndeki yen ağzında, dik ve dar (yandan görülen kolye); alın hizasına kalkar, başın arka kenarından öne kayarken söner
  if (!otur && t < G + .68) { const [ex, ey2] = kA.el, cx0 = ex - r * .3, cy0 = ey2, cx = lerp(cx0, hbx + r * .35, E.io2(gm)), cy = lerp(cy0, hby - r * .42, E.io2(gm)), rx = r * .26, ry = r * .62, th = r * .15, aH = 1 - E.io2(gm);
    const hal = YOL.P(q => { q.ellipse(cx, cy, rx, ry, 0, 0, TAU); q.ellipse(cx, cy, Math.max(1, rx - th), Math.max(1, ry - th), 0, TAU, 0, true); });
    F_okre(R, hal, aH); for (let i = 0; i < 8; i++) { const an = i / 8 * TAU, px = cx + Math.cos(an) * (rx - th * .5), py = cy + Math.sin(an) * (ry - th * .5); F_ust(R, YOL.ell(px, py, th * .4, th * .2, an + 1.2), 'rgb(104,78,40)', .9 * aH); } }
  R.kat(6, 1.15, .5); F_kume(R, { y: 1090, x0: -1400, x1: 380, s: 30, tohum: 105, t, dagink: true, sopa: .15, dalga: .15, burun: .4 }); F_kume(R, { y: 1100, x0: 1820, x1: 3200, s: 30, tohum: 106, t, dagink: true, sopa: .15, dalga: .15 });
}, { basina: [960, 500, 560, 420], gerdanlik: [1300, 640, 130, 100] },
  [[0, { x: 860, y: 520, z: .94 }], [.16, { x: 880, y: 530, z: .97 }], ['@basina-0.35', { x: 1220, y: 700, z: 1.8 }], ['@basina', { x: 1250, y: 705, z: 1.95 }, E.out3], ['@gerdanlik-0.95', { x: 1345, y: 712, z: 3.3 }], ['@gerdanlik', { x: 1346, y: 712, z: 3.31 }, E.lin], [1, { x: 1350, y: 714, z: 3.4 }]]);

// P074 (300,02; 3,78 sn) geniş: Hipodrom, loca geniş (P066'nın dünyası); kümeler sallanıyor. Alın çizgisinde açık burma bantla Hypatios locaya yürütülür.
// Gerdanlık sürekliliği (Neon): bant P074 boyunca başta, uzak ölçekte kalın (bantKal; 480'de seçilsin). `Hipodrom'daki`nde tribün kümelerinde baş dalgası geçer (sağdan); `oturtuyorlar`da kâğıdı tahtın üstüne oturur pozda yapıştırılır (oturan erkek: Ön sınama 5)
pf('P074', (R, st) => { const t = st.t, lt = t - st.at, H = E_(st, 'hipodromdaki'), dl = clamp((t - H) / 1.6), ot = ey(st, 'oturtuyorlar', .4, E.out2), O = E_(st, 'oturtuyorlar') - st.at, { lx, lf } = F_H;
  R.havuz(lx - 60, 360, 1100, { kar: .34, isi: .16, renk: '255,226,180' });
  F_hipoSet(R, t, { gok: 1 });
  R.kat(2, 1, .4); F_tribun(R, (x, y) => { if (dl <= 0 || dl >= 1) return 0; const fr = lerp(2400, 200, dl), d = Math.abs(x - fr); return d < 160 ? 9 * (1 - d / 160) * (x > lx ? 1 : .6) : 0; });
  R.kat(3, 1, .7); F_taht(R);
  const w = clamp(lt / (O - .35)), px = lerp(lx - 175, lx + 10, E.out2(w)), yuru = w < 1 && ot <= 0;
  if (ot <= 0) { F_kisi(R, { ...DAN, yas: .5, x: px - 70, y: lf, boy: F_H.boy * .98, f: 1, poz: yuru ? 'yuru' : 'dur', faz: (px - lx) / 170 + .4, go: yuru ? 1 : 0 });
    F_hypatios(R, { x: px, y: lf, boy: F_H.boy, f: 1, poz: yuru ? 'yuru' : 'dur', faz: (px - lx) / 170, go: yuru ? 1 : 0, bant: 1, bantKal: true }); }
  else { F_kisi(R, { ...DAN, yas: .5, x: lx - 90, y: lf, boy: F_H.boy * .98, f: 1 });
    const g = R.g(), sc = lerp(1.18, 1, ot), ox = lx + 40, oy = lf - 26; g.save(); g.translate(ox, oy); g.scale(sc, sc); g.translate(-ox, -oy);   // kâğıt "yapıştırılır": büyükten oturur
    F_hypatios(R, { x: lx + 34, y: lf - 70, boy: F_H.boy, f: 1, otur: 'koltuk', oturakO: { arka: .8 }, egim: .05, basEgim: -.06, bant: 1, bantKal: true }); g.restore(); }   /* Neon (hassasiyet): oturak görünmüyordu, yerde yan oturuş okunuyordu; oturak yüksek (parapetin üstünde görünür), sırt dik */
  F_parapet(R, t);
  F_kum(R, t, { duman: .35, kume: { dalga: .45, sopa: .25, sopaU: 1, hedef: lx } });
}, { hipodromdaki: [1400, 160, 700, 440], oturtuyorlar: [1100, 260, 200, 220] },
  [[0, { x: 1080, y: 360, z: 1.5 }], ['@hipodromdaki-0.35', { x: 1095, y: 360, z: 1.54 }], ['@hipodromdaki', { x: 1097, y: 360, z: 1.545 }, E.out3], ['@oturtuyorlar', { x: 1120, y: 356, z: 1.6 }, E.out3], [1, { x: 1126, y: 355, z: 1.62 }]]);

// P075 (303,80; 3,49 sn) yakın: loca parapeti ve asılı örtü (P068'de kitabın konduğu yer). Neon v1 (merkez): loca boş değil; tahtta bantlı Hypatios oturur (bel üstü parapetin üstünde, sırt dik).
// `Jüstinyen'in`de örtünün bordürü ışık alır ve P068'in kitabı parapette çok silik belirir (aynı yer); `yere`de kitap söner, örtünün ışığı kapanır; Hypatios tahtta kalır
pf('P075', (R, st) => { const t = st.t, ju = ey(st, 'justinyenin', .4), ye = ey(st, 'yere', .6, E.io2), { py, kx, kw, kh } = F_LY;
  R.havuz(kx, 520, lerp(1100, 820, ye), { kar: lerp(.42, .55, ye), isi: .14 - .05 * ye, renk: '255,228,184' }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .5, x: 300, y: 200 });
  F_locaYakin(R, t);
  R.kat(2, .8, .4); { const x = F_LY.tx; R.ton(YOL.rect(x - 165, 60, 330, py), .3, 1, { kw: 2 }); R.ton(YOL.rect(x - 141, 90, 282, py), .36, 1, { kenar: false }); }   // tahtın düz tepeli arkalığı: P068'deki yerde (loca sağı; yön sürekliliği)
  R.kat(3, 1, .7); F_hypatios(R, { x: F_LY.tx - 40, y: py + 470, boy: 1000, f: 1, poz: 'otur', egim: -.24, basEgim: .08 + .02 * Math.sin(t * .9), bant: 1, pay: 3 });
  F_locaOn(R, t, { ortuB: ju * (1 - ye * .8), ortuV: lerp(.7, .52, ye) });
  { const a = .24 * ju * (1 - ye); if (a > .005) { R.kat(5, 1, 0); F_kodeks(R, kx - 40, py, 150, 205, .9, a); } }   /* P068'deki dik kodeksle aynı yer, oran ve biçim (v10) */   // yemin yerinin izi: P068'de kitabın konduğu yer, silik (söner)
  F_kumeAlt(R, t, { dalga: .2, sopa: .2, sopaU: .5 });
}, { justinyenin: [640, 300, 640, 500], yere: [640, 300, 640, 500] },
  [[0, { x: 1044, y: 520, z: 1.12 }], ['@justinyenin-0.35', { x: 1044, y: 524, z: 1.14 }], ['@justinyenin', { x: 1044, y: 525, z: 1.142 }, E.out3], ['@yere', { x: 1044, y: 530, z: 1.16 }, E.out3], [1, { x: 1044, y: 532, z: 1.17 }]]);

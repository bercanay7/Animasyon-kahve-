// POLITIKA seti, SAHİP-3: P043, P044, P047, P048. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Politika'nın rulosu: yazı yalnız Aristoteles'in elinden (kalemli el kil teninde, himation koyu kahve yen).
// Yunanca: aksansız, büyük harf, bitişik (dipinto). Metinler kaynak/*_grc.txt'ten programla kesildi (scratchpad s3/grc.py; aksan, im ve boşluk düşer):
//   POL I 1254b39 + 1255a1–2 + 1255a3–4: kaynak/aristoteles_politika_I_1253b-1255b_grc.txt
//   POL VII 1330a25–30 + 1330a30–31 + 1330a31–33: kaynak/aristoteles_politika_VII_1330a_grc.txt
// Genel adlar s3 önekli ya da IIFE içinde. Görüntü içi Yunanca y ≤ 880 (kamera hesabıyla; RAPOR_SAHIP-3.md ölçüm).
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;
  const T = {
    // POL I 1254b39 "τό τε τῆς ψυχῆς κάλλος καὶ τὸ τοῦ σώματος"
    A_ONCE: 'ΤΟΤΕΤΗΣΨΥΧΗΣΚΑΛΛΟΣΚΑΙΤΟΤΟΥΣΩΜΑΤΟΣ',
    // POL I 1255a1–2 "ὅτι μὲν τοίνυν εἰσὶ φύσει τινὲς οἱ μὲν ἐλεύθεροι οἱ δὲ δοῦλοι, φανερόν, οἷς καὶ συμφέρει τὸ δουλεύειν καὶ δίκαιόν ἐστιν"
    A: 'ΟΤΙΜΕΝΤΟΙΝΥΝΕΙΣΙΦΥΣΕΙΤΙΝΕΣΟΙΜΕΝΕΛΕΥΘΕΡΟΙΟΙΔΕΔΟΥΛΟΙΦΑΝΕΡΟΝΟΙΣΚΑΙΣΥΜΦΕΡΕΙΤΟΔΟΥΛΕΥΕΙΝΚΑΙΔΙΚΑΙΟΝΕΣΤΙΝ',
    // POL I 1255a3–4 "ὅτι δὲ καὶ οἱ τἀναντία φάσκοντες ... λέγεται τὸ δουλεύειν"
    A_SONRA: 'ΟΤΙΔΕΚΑΙΟΙΤΑΝΑΝΤΙΑΦΑΣΚΟΝΤΕΣΤΡΟΠΟΝΤΙΝΑΛΕΓΟΥΣΙΝΟΡΘΩΣΟΥΧΑΛΕΠΟΝΙΔΕΙΝΔΙΧΩΣΓΑΡΛΕΓΕΤΑΙΤΟΔΟΥΛΕΥΕΙΝ',
    // POL VII 1330a25–30 "τοὺς δὲ γεωργήσοντας ... τὴν φύσιν"
    B_ONCE2: 'ΤΟΥΣΔΕΓΕΩΡΓΗΣΟΝΤΑΣΜΑΛΙΣΤΑΜΕΝΕΙΔΕΙΚΑΤΕΥΧΗΝΔΟΥΛΟΥΣΕΙΝΑΙΜΗΤΕΟΜΟΦΥΛΩΝΠΑΝΤΩΝΜΗΤΕΘΥΜΟΕΙΔΩΝΟΥΤΩΓΑΡΑΝΠΡΟΣΤΕΤΗΝΕΡΓΑΣΙΑΝΕΙΕΝΧΡΗΣΙΜΟΙΚΑΙΠΡΟΣΤΟΜΗΔΕΝΝΕΩΤΕΡΙΖΕΙΝΑΣΦΑΛΕΙΣΔΕΥΤΕΡΟΝΔΕΒΑΡΒΑΡΟΥΣΠΕΡΙΟΙΚΟΥΣΠΑΡΑΠΛΗΣΙΟΥΣΤΟΙΣΕΙΡΗΜΕΝΟΙΣΤΗΝΦΥΣΙΝ',
    // POL VII 1330a30–31 "τούτων δὲ τοὺς μὲν ἐν τοῖς ἰδίοις ... ἐπὶ τῇ κοινῇ γῇ κοινούς"
    B_ONCE: 'ΤΟΥΤΩΝΔΕΤΟΥΣΜΕΝΕΝΤΟΙΣΙΔΙΟΙΣΕΙΝΑΙΙΔΙΟΥΣΤΩΝΚΕΚΤΗΜΕΝΩΝΤΑΣΟΥΣΙΑΣΤΟΥΣΔΕΠΙΤΗΚΟΙΝΗΓΗΚΟΙΝΟΥΣ',
    // POL VII 1330a31–33 "τίνα δὲ δεῖ τρόπον χρῆσθαι δούλοις, καὶ διότι βέλτιον πᾶσι τοῖς δούλοις ἆθλον προκεῖσθαι τὴν ἐλευθερίαν, ὕστερον ἐροῦμεν"
    B: 'ΤΙΝΑΔΕΔΕΙΤΡΟΠΟΝΧΡΗΣΘΑΙΔΟΥΛΟΙΣΚΑΙΔΙΟΤΙΒΕΛΤΙΟΝΠΑΣΙΤΟΙΣΔΟΥΛΟΙΣΑΘΛΟΝΠΡΟΚΕΙΣΘΑΙΤΗΝΕΛΕΥΘΕΡΙΑΝΥΣΤΕΡΟΝΕΡΟΥΜΕΝ',
  };
  S3.POL = T;
  // ---------- rulo geometrisi (dünya) ----------
  const LH = 30, LS = .22, LDY = 46, NCH = 12, CW = 360; // harf yüksekliği, harf aralığı, satır aralığı, sütunda harf, sütun adımı
  const gw = ch => (DIP[ch] || DIP[' '])[0];
  const wOf = (s, n = s.length) => { let x = 0; for (let i = 0; i < n; i++) x += (gw(s[i]) + LS) * LH; return x; };
  // metin → satırlar (bitişik yazı: sözcük bölünmesi yok, NCH harfte kesilir)
  const lines = s => { const L = []; for (let i = 0; i < s.length; i += NCH) L.push(s.slice(i, i + NCH)); return L; };
  // sütun: {x, y, rows: [{s, p, hi}]}; p yazılma oranı; hi parlama (0..1)
  function col(ctx, c) {
    // görüntü içi Yunanca y ≤ 880 (altyazı bandı): ekranda 860'a yaklaşan satır söner (c.ymax: o sınırın dünya y'si; çağıran kameradan hesaplar)
    const ym = c.ymax ?? S3.YMAX ?? 1e9;
    c.rows.forEach((r, i) => { if (r.p <= 0) return; const y = c.y + i * LDY, fa = clamp((ym - (y + LH * .6)) / 50); if (fa <= 0) return;
      ctx.save(); ctx.globalAlpha *= fa;
      if (r.hi > 0) { ctx.save(); ctx.globalAlpha *= r.hi; ctx.fillStyle = 'rgba(232,150,90,.35)'; ctx.beginPath(); ctx.roundRect(c.x - 10, y - LH * .8, wOf(r.s) + 12, LH * 1.6, 10); ctx.fill(); ctx.restore(); }
      dipinto(ctx, r.s, c.x, y, LH, { col: r.col || 'rgba(58,36,22,.86)', align: 'left', p: r.p, w: .1, ls: LS, seed: 3 + i + Math.round(c.x) % 17 }); ctx.restore(); });
  }
  const tipOf = (c, i, p) => { const r = c.rows[i]; const n = r.s.length, q = clamp(p) * n, k = Math.floor(q); return [c.x + wOf(r.s, k) + (q - k) * gw(r.s[Math.min(k, n - 1)] || 'Α') * LH, c.y + i * LDY + Math.sin(q * PI * 2) * LH * .22]; };
  // yaprak: x0..x1 arası, y0..y1; sol sarılı uç (silindir); sağ uç: silindir (rightCyl) ya da yarım kesilmiş kenar (torn)
  function sheet(ctx, x0, x1, y0, y1, o = {}) {
    ctx.save(); ctx.lineJoin = 'round';
    const top = [], bot = [];
    for (let x = x0; x <= x1; x += 40) { top.push([x, y0 + Math.sin(x * .013) * 3]); bot.push([x, y1 + Math.sin(x * .011 + 1) * 3]); }
    ctx.beginPath(); ctx.moveTo(...top[0]); for (const q of top) ctx.lineTo(...q);
    if (o.torn) { const r = rng(o.seed || 7); const xe = x1; for (let y = y0; y <= y1; y += 18) ctx.lineTo(xe + (r() - .5) * 26 + Math.sin(y * .05) * 10, y); } // yarım kesilmiş kenar (düzensiz)
    else ctx.lineTo(x1, y1);
    for (const q of bot.slice().reverse()) ctx.lineTo(...q); ctx.closePath();
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#F8EDCF'); g.addColorStop(1, SK.papyrus);
    ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.stroke();
    ctx.strokeStyle = 'rgba(160,130,80,.14)'; ctx.lineWidth = 1.2; for (let y = y0 + 20; y < y1; y += 22) { ctx.beginPath(); ctx.moveTo(x0 + 30, y); ctx.lineTo(x1 - 10, y + 1); ctx.stroke(); } // papirüs lifleri
    ctx.restore();
  }
  function cyl(ctx, x, y0, y1) {
    ctx.fillStyle = SK.papyrusD; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x - 26, y0 - 16, 52, y1 - y0 + 32, 22); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.6; for (const dx of [-12, 0, 11]) { ctx.beginPath(); ctx.moveTo(x + dx, y0 - 10); ctx.lineTo(x + dx, y1 + 10); ctx.stroke(); }
  }
  // yazan el (yandan): parmaklar kalemi kavrar (dört boğum kalemin önünde), kalem aşağı-sola eğik, ucu tip'te; kol sağdan, yen koyu kahve.
  // (Üstten görünen açık el ayak gibi okunuyordu: kare taraması, tur 1.)
  function yazanEl(ctx, tip, lift = 0, k = 1, off = [0, 0]) {
    tip = [tip[0] + off[0], tip[1] + off[1]];
    const ang = -.42, R = q => { const c = Math.cos(ang), s2 = Math.sin(ang); return [q[0] * c - q[1] * s2, q[0] * s2 + q[1] * c]; };
    const tipL = [10, 150]; // el yerelinde (aynalı) kalem ucu
    const tp = [tip[0], tip[1] - 30 * lift], d = R([tipL[0] * k, tipL[1] * k]), o = [tp[0] - d[0], tp[1] - d[1]];
    const pa = R([10 * k, -90 * k]);
    ctx.save(); ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 7 * k; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(tp[0], tp[1]); ctx.lineTo(o[0] + pa[0], o[1] + pa[1]); ctx.stroke();
    ctx.strokeStyle = '#8A6A44'; ctx.lineWidth = 2.4 * k; ctx.beginPath(); ctx.moveTo(tp[0], tp[1] - 4); ctx.lineTo(o[0] + pa[0], o[1] + pa[1]); ctx.stroke(); ctx.restore();
    S3.el(ctx, o[0], o[1], ang, .95 * k, { sleeve: '#5E2C18', open: 0, mirror: true });
  }
  const ymaxOf = (fy, z) => fy + (860 - H / 2) / z; S3.ymaxOf = ymaxOf;
  S3.pol = { col, tipOf, sheet, cyl, lines, wOf, LH, LDY, CW, yazanEl };
  const masa = (ctx) => { lightGround(ctx, { x: 900, y: 420, r: 1400 }); }; // masa yüzeyi: zeminle aynı açık pişmiş toprak

  // ---------- P043 · yakın · E08 · Aynı el, genç: Politika rulosuna yazar. E08@Politika: rulo açılır ----------
  plan('P043', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tP = PE('P043', 0);
    const op = ramp(t, tP - .1, tP + .7, io);
    const fy3 = lerp(470, 476, u), z3 = lerp(1.12, 1.18, u); baseT(ctx); camAt(ctx, lerp(900, 930, u), fy3, z3); S3.YMAX = ymaxOf(fy3, z3);
    masa(ctx);
    const y0 = 250, y1 = 700, xL = 260, xR = lerp(560, 1480, op);
    sheet(ctx, xL, xR, y0, y1);
    ctx.save(); ctx.beginPath(); ctx.rect(xL + 20, y0, xR - xL - 30, y1 - y0); ctx.clip();
    const cA = { x: xL + 50, y: y0 + 50, rows: lines(T.A_ONCE).map(s => ({ s, p: 1 })) };
    const LA = lines(T.A), wp = ramp(t, tP + .5, st.end + .4, E.lin) * .9; // ilk satır yazılır
    const cB = { x: xL + 50 + CW, y: y0 + 50, rows: [{ s: LA[0], p: wp }] };
    col(ctx, cA); col(ctx, cB);
    ctx.restore();
    S3.YMAX = null; cyl(ctx, xL, y0, y1); cyl(ctx, xR, y0, y1);
    yazanEl(ctx, tipOf(cB, 0, wp), 1 - ramp(t, tP + .3, tP + .6, io), 1.1);
  });

  // ---------- P044 · ayrıntı · E09 · Sütun yazısı (1255a1–2) kamera boyunca kayar. E09@köle: kayma durur ----------
  //   Ara eylem (5,4 sn'lik boşluk): 'kölelik'te kalem girer, son sözcükleri (ΚΑΙΔΙΚΑΙΟΝΕΣΤΙΝ) 'adildir'e dek yazar.
  plan('P044', (ctx, st) => {
    const t = st.t, tK = PE('P044', 0), tKl = Wd('E09', 'kölelik'), tAd = Wd('E09', 'adildir', 0, true);
    const all = T.A_ONCE + T.A, L = lines(all), N = L.length;
    const kIdx = all.indexOf('ΔΟΥΛΟΙ'), kRow = Math.floor(kIdx / 12), fin = all.length - 'ΚΑΙΔΙΚΑΙΟΝΕΣΤΙΝ'.length;
    // satır ilerlemesi: son satırların 'ΚΑΙΔΙΚΑΙΟΝΕΣΤΙΝ' kısmı kalemle yazılır
    const wq = ramp(t, tKl, tAd, E.lin);
    const shown = fin + Math.round(wq * (all.length - fin));
    const y0 = 120, x0 = 640;
    const c = { x: x0, y: y0, rows: L.map((s, i) => { const a = i * 12, b = a + s.length; return { s, p: clamp((shown - a) / s.length), hi: 0 }; }) };
    // kamera: sütun boyunca aşağı kayar; 'köle'de ΔΟΥΛΟΙ satırı kadraj ortasında durur; sonra kalemin satırına çok yavaş iner
    const yK = y0 + kRow * LDY, yEnd = y0 + (N - 1) * LDY;
    const fy = t < tK ? lerp(yK - 260, yK, ramp(t, st.at, tK, E.out2)) : lerp(yK, lerp(yK, yEnd, .5), ramp(t, tKl - .5, st.end, E.sine));
    baseT(ctx); camAt(ctx, x0 + 230, fy, 1.7); S3.YMAX = ymaxOf(fy, 1.7);
    masa(ctx);
    sheet(ctx, x0 - 160, x0 + 560, y0 - 400, y0 + N * LDY + 300);
    // komşu sütunlar (kenarlarda, yarı görünür): önceki ve sonraki metin
    col(ctx, { x: x0 - 360 + 20, y: y0 - 40, rows: lines(T.A_ONCE + T.A).slice(0, 2).map(s => ({ s, p: 0 })) });
    col(ctx, c);
    const li = Math.min(N - 1, Math.floor((shown - 1) / 12)), lp = c.rows[li].p;
    S3.YMAX = null;
    if (t > tKl - .6) yazanEl(ctx, tipOf(c, li, lp), t > tAd ? ramp(t, tAd, tAd + .4, io) : 1 - ramp(t, tKl - .6, tKl - .1, io), 1.0);
  });

  // ---------- P047 · yakın · E12 · Politika'nın son sütunları; 1330a32–33 satırı ----------
  //   E12@ödül: satır parlar. E12@anlatacağız: kalem satırın sonunda durur. Ara eylem: 'sonlarına'da rulo sona dek açılır (sağ silindir kayar).
  const B_ALL = T.B_ONCE2 + T.B_ONCE + T.B;
  const BL = lines(B_ALL), B_START = (T.B_ONCE2 + T.B_ONCE).length, B_ATH = B_ALL.indexOf('ΑΘΛΟΝ');
  const NR = 12, BCOLS = [BL.slice(0, NR), BL.slice(NR, 2 * NR), BL.slice(2 * NR)]; // üç sütun (12 satır): 1330a25–30 … 1330a31–33 son sütunda
  function bCols(xc, y0, shown, hi) {
    return BCOLS.map((rows, k) => ({ x: xc + k * CW, y: y0, rows: rows.map((s, i) => { const a = k * NR * 12 + i * 12; return { s, p: clamp((shown - a) / s.length), hi: (a + s.length > B_START) ? hi : 0 }; }) }));
  }
  plan('P047', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tO = PE('P047', 0), tA = PE('P047', 1), tS = Wd('E12', 'sonlarına'), tC = Wd('E12', 'cümle');
    // Tur 4 (Fable): 'ödül'den 'anlatacağız'a dek sütundan kopulur: eşikteki azatlı genç (P041'in genci) geri bakar, dışarı iki adım atar; 'anlatacağız'da yine sütun
    if (t > tO + .5 && t < tA - .05) { S3.kapiKare(ctx, t, { tA: tO + 1.2, P: { t0: st.at, t1: st.end } }); return; }
    const q = t < tO ? ramp(t, tC, tO - .1, E.lin) * ((B_ATH + 5 - B_START) / (B_ALL.length - B_START)) : lerp((B_ATH + 5 - B_START) / (B_ALL.length - B_START), 1, ramp(t, tO + 1.5, tA, E.lin)); // 'ödül'de kalem bir an durur (el kenara çekilir, sözcük görünür)
    const shown = B_START + Math.round(q * (B_ALL.length - B_START));
    const hi = ramp(t, tO, tO + .5, io) * (1 - .4 * ramp(t, tO + 2.5, tO + 3.5, io));
    const op = ramp(t, tS - .2, tS + .8, io);
    const fy7 = lerp(400, 410, u), z7 = lerp(1.12, 1.17, u); baseT(ctx); camAt(ctx, lerp(1060, 1100, u), fy7, z7); S3.YMAX = ymaxOf(fy7, z7);
    masa(ctx);
    const y0 = 120, y1 = 740, x0 = 300, xR = lerp(1640, 1980, op);
    sheet(ctx, x0, xR, y0, y1);
    ctx.save(); ctx.beginPath(); ctx.rect(x0 + 20, y0, xR - x0 - 30, y1 - y0); ctx.clip();
    const C2 = bCols(x0 + 60, y0 + 50, shown, hi);
    C2.forEach(c => col(ctx, c));
    // ΑΘΛΟΝ: parlamada kırmızı-okra (sözcük, satırın içinde)
    if (hi > 0 && shown > B_ATH + 4) { const i = Math.floor(B_ATH / 12), c = C2[Math.floor(i / NR)], ri = i % NR, r = c.rows[ri], off = B_ATH - i * 12;
      const xa = c.x + wOf(r.s, off); ctx.save(); ctx.globalAlpha = hi; dipinto(ctx, r.s.slice(off, off + 5), xa, c.y + ri * LDY, LH, { col: '#A8401F', align: 'left', w: .12, ls: .22, seed: 9 }); ctx.restore();
      if (off + 5 > 12) { const c2 = ri + 1 < NR ? c : C2[Math.floor(i / NR) + 1], ri2 = (ri + 1) % NR, r2 = c2.rows[ri2]; ctx.save(); ctx.globalAlpha = hi; dipinto(ctx, r2.s.slice(0, off + 5 - 12), c2.x, c2.y + ri2 * LDY, LH, { col: '#A8401F', align: 'left', w: .12, ls: .22, seed: 10 }); ctx.restore(); } }
    ctx.restore();
    cyl(ctx, x0, y0, y1); cyl(ctx, xR, y0, y1);
    // kalem: satırın ucunda; 'anlatacağız'da durur (biraz kalkar, yerinde kalır)
    const gi = Math.max(0, Math.min(BL.length - 1, Math.floor((shown - 1) / 12))), c = C2[Math.floor(gi / NR)], ri = gi % NR;
    const aw = ramp(t, tO - .15, tO + .3, io) * (1 - ramp(t, tO + 1.1, tO + 1.5, io)); // 'ödül': el sağa ve yukarı çekilir, ΑΘΛΟΝ açıkta parlar
    yazanEl(ctx, tipOf(c, ri, c.rows[ri].p), (t < tC ? 1 - ramp(t, tC - .5, tC, io) : 0) + ramp(t, tA, tA + .5, io) * .4 + aw, 1.1, [300 * aw, -90 * aw]);
    S3.YMAX = null;
  });

  // ---------- P048 · ayrıntı · E13 · Satırdan sonra boş sütun; rulo yarım kesilmiş kenarla biter. E13@yarım: kamera boş sütunda durur ----------
  //   Kamera son satırdan sağa, boş sütuna kayar; 'yarım'da durur. Sağda yaprak düzensiz, yarım kesilmiş kenarla biter (silindir yok).
  plan('P048', (ctx, st) => {
    const t = st.t, tY = PE('P048', 0);
    const x0 = 300, y0 = 120, y1 = 740;
    const C2 = bCols(x0 + 60, y0 + 50, B_ALL.length, 0);
    const lastY = C2[2].y + (C2[2].rows.length - 1) * LDY;
    const xEmpty = x0 + 60 + 3 * CW + 150, xEnd = x0 + 60 + 4 * CW + 40;
    const k = ramp(t, st.at, tY, E.out3);
    const fy8 = lerp(lastY, 520, k) + 6 * Math.sin((t - st.at) * .7), z8 = lerp(1.75, 1.6, k);
    baseT(ctx); camAt(ctx, lerp(x0 + 60 + 2 * CW + 230, xEmpty + 60, k), fy8, z8); S3.YMAX = ymaxOf(fy8, z8);
    masa(ctx);
    sheet(ctx, x0, xEnd, y0, y1, { torn: true, seed: 13 });
    C2.forEach(c => col(ctx, c)); S3.YMAX = null;
  });
})();

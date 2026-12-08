// Frankenstein, ihlal Shorts'u: dikey için yazılmış planlar (dünya 1080×1920; filmin fener motoru, FIG/DK/HAREKET kurucuları).
// Her plan bir kesitle ya da bir kelimeyle başlar (SZ.KESIT[i].t0, A('C04@yaratığa')): ses değişirse görüntü kayar.
// Dikey dili: fener kadrajı ekranın orta-alt bölümünde (üst bant kanca ve ara yazı için karanlık perde); düşüş ve kurtarma
// yukarıdan aşağıya (uzak kıyı üstte, su ortada, yakın kıyı altta). Son plan ilk planın kompozisyonuna döner: son kare = ilk kare.
// Ölçek sırası: yakın → orta → geniş → orta → yakın → geniş → yakın → geniş → yakın (ardışık iki plan aynı ölçekte değil).
// Hassasiyet (kanal/HASSASIYET.md): darbe gösterilmez (sopa kalkar, ışık kesilir); kurşunda kan ve yara yok;
// sudan çıkarılan kız yatan beden olarak değil diz çöküp doğrulan biri olarak; sopalı kol dirsekten bükük.
'use strict';
// Kenar kararması dikey tuvale göre (filmin postHazirla'sı yatay oranla kurulu; dikeyde iç yarıçap dış yarıçapı geçer). Gılgamış Shorts'undaki düzeltme.
postHazirla = function () {
  const q = makeCanvas(512, 512), x = q.getContext('2d'), g = x.createRadialGradient(256, 246, 150, 256, 256, 330);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(12,5,1,.55)'); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  VIG = makeCanvas(DW, DH); VIG.getContext('2d').drawImage(q, 0, 0, DW, DH);
  for (let k = 0; k < 4; k++) { const c = makeCanvas(512, 512), y = c.getContext('2d'), id = y.createImageData(512, 512), r = rng(100 + k); for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (r() - .5) * 120; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } y.putImageData(id, 0, 0); GRAIN.push(c); }
};
(() => {
  const KS = i => SZ.KESIT[i].t0;
  const rel = (st, at) => A(at) - st.at;
  const KAYIT = (t, id, set, olcek, draw, o = {}) => { PLAN[id] = { at: 'C04', set, olcek, tr: o.tr || { type: 'cut' } }; shot(t, draw, { id, tr: { type: 'cut' }, ...o }); };
  // ayak kaymasın: yürüyüş ölçeği figürün boyundan (FIG.kisi poz uzayı ×1,05)
  const OLC = (boy, tip) => boy * ({ yaratik: 1.16, kiz: .91, cocuk: .58 }[tip] || 1) * 1.05 / 100;
  const kos = HAREKET.yuruyus({ tip: 'kos', uyluk: 23, baldir: 23, tur: .6 });
  const kosAgir = HAREKET.yuruyus({ tip: 'kos', uyluk: 23, baldir: 23, tur: .8 });
  const yuru = HAREKET.yuruyus({ tip: 'yuru', tur: 1.0 });
  const yuruY = HAREKET.yuruyus({ tip: 'yuru', tur: 1.2 });
  const kolKos = (y, f = .6) => ({ kolO: [.8 + Math.sin(TAU * y.faz) * f, .9], kolA: [-.6 - Math.sin(TAU * y.faz) * f, .9] });
  // su: figürün su çizgisinin altını gizler (kırpma) + çizgide kazınmış halka
  const suda = (R, sy, fn, halka = 0) => {
    const g = R.g; g.save(); g.beginPath(); g.rect(-2000, -2000, 5000, sy + 2000); g.clip(); fn(); g.restore();
    if (halka > 0) R.kazi([[halka[0] - halka[1], sy + 2], [halka[0] + halka[1], sy + 2]], 4, 'rgba(235,245,250,.7)');
  };

  // ── yatak odası (dikey): kapı solda, kepenkli pencere, ay ışığı; perdeli karyola sağda (filmin ODA_GECE'si dikeye dizildi) ──
  const YATAK_Y = 1160;
  function ODA(R, st, o = {}) {
    R.gok(-400, -200, 1500, 2300, [[0, '#4F6699'], [.6, '#6378A6'], [1, '#4A5272']], { firca: 1 });
    R.yika(g => g.rect(-400, 1560, 1900, 700), '#7A5E48', { firca: .8 });
    DK.pencere(R, 330, 860, 190, 260, { gece: '#9DB2DA', kepenk: .55, ay: true });
    R.yika(g => { g.moveTo(312, 990); g.lineTo(350, 990); g.lineTo(560, 1640); g.lineTo(350, 1640); g.closePath(); }, 'rgba(225,232,250,.6)', { kay: 0, firca: 0 });
    R.kara(g => { g.rect(-20, 960, 18, 600); g.rect(172, 960, 18, 600); g.rect(-20, 944, 210, 20); });
    if (o.kapiAcik != null) R.yika(g => g.rect(-2, 964, 174 * o.kapiAcik, 596), '#2A2230', { kay: 0 });
    R.kara(g => { g.rect(560, 660, 22, 900); g.rect(1046, 660, 22, 900); g.rect(545, 640, 540, 34); });
    R.kara(g => { g.rect(566, YATAK_Y, 496, 110); g.rect(570, YATAK_Y + 100, 24, 300); g.rect(1040, YATAK_Y + 100, 24, 300); });
    R.yika(g => g.rect(580, YATAK_Y - 50, 470, 60), '#B9B2A6', { firca: .6 });
    if (o.bos) R.yika(g => { g.moveTo(600, YATAK_Y - 40); g.quadraticCurveTo(700, YATAK_Y - 120, 820, YATAK_Y - 60); g.quadraticCurveTo(900, YATAK_Y - 30, 1000, YATAK_Y - 50); g.lineTo(1000, YATAK_Y); g.lineTo(600, YATAK_Y); g.closePath(); }, '#CFC8BC', { firca: .6 });   // atılmış örtü
  }
  // uzanan el sahnesi (P1 ve P9 aynı kare: döngü). ue: elin uzanması 0..1, uyuyan: Victor yatakta mı
  function UZANAN(R, st, ue, uyuyan = true, kacan = null) {
    ODA(R, st);
    // perde yatak örtüsünün arkasında ve üstünde biter: kırmızı krem örtünün üstünde leke gibi okunmasın (bağımsız okuma, 2. tur)
    DK.perde(R, 880, 1040, 676, YATAK_Y - 56, '#B0433A', { t: st.t * .3, kivrim: 4 });
    R.yika(g => g.ellipse(650, YATAK_Y - 30, 78, 30, 0, 0, TAU), '#E2DCD0', { firca: .4, kay: 0 });   // yastık: uyuyanın başı açık zeminde okunsun
    if (uyuyan) FIG.yatan(R, 830, YATAK_Y, 380, { f: 1, nefes: Math.sin(st.t * 1.6) * 1.2 });
    if (uyuyan) {   // yorgan: belden aşağısı örtülü (yatan beden ceset okunmasın; bağımsız okuma, 8 Aralık)
      R.isikli(g => { g.moveTo(800, YATAK_Y + 4); g.lineTo(800, YATAK_Y - 30); g.quadraticCurveTo(880, YATAK_Y - 70, 960, YATAK_Y - 52); g.quadraticCurveTo(1010, YATAK_Y - 44, 1040, YATAK_Y - 30); g.lineTo(1040, YATAK_Y + 4); g.closePath(); }, '#D9D1C2');
      R.cizgi([[820, YATAK_Y - 34], [900, YATAK_Y - 58], [1000, YATAK_Y - 44]], 3, { egri: true, a: .5 });
    }
    if (kacan) kacan(R);
    FIG.kisi(R, 450, 1640, 640, { tip: 'yaratik', f: 1, govde: .1, bas: .08, kolA: [.45, .4], kolO: [lerp(.2, 1.15, ue), lerp(.25, .55, ue)], sac: .2 + Math.sin(st.t * .9) * .1, goz: 1 });
  }
  const FEN_ODA = { isik: { x: 620, y: 1150, r: 640, sic: [1, .92, .78] }, kadraj: { tip: 'oval', x: 560, y: 1190, w: 1060, h: 1100, yum: 34 } };
  const CAM_P1 = [600, 1150, 1.15];

  // P1 · yakın · C04 · ihlal: ilk kare kancanın görüntüsü (el uzanmış, perde açık). "odadan"da Victor yataktan fırlar, ön planda kaçar.
  KAYIT(KS(0), 'F1', 'oda', 'yakin', (R, st) => {
    const p = clamp(st.lt / 1.83);
    R.cam(lerp(CAM_P1[0], 612, p), lerp(CAM_P1[1], 1130, p), lerp(CAM_P1[2], 1.22, p));
    const tV = rel(st, 'C04@odadan') - .12;
    UZANAN(R, st, 1, st.lt < tV, st.lt >= tV ? (R2) => {
      const y = HAREKET.yuruyusYolu(kos, { t0: 0, t1: 3, x0: 820, yon: -1, olcek: OLC(560, 'victor'), go: t => HAREKET.rampa(t, 0, .12) })(st.lt - tV);
      if (y.x > -300) FIG.kisi(R, y.x, 1600, 560, { tip: 'victor', f: -1, bacak: y.poz, govde: .28, ...kolKos(y) });
    } : null);
  }, { fener: FEN_ODA });

  // P2 · orta · C04@yaratığa: yaratık yalnız, boş yatağın yanında; el yavaşça iner; "ne"de ışık onu bırakıp açık kapıya kayar; "söz"de baş düşer
  KAYIT(A('C04@yaratığa') - .1, 'F2', 'oda', 'orta', (R, st) => {
    R.cam(520 + st.lt * 6, 1190, .98 + st.lt * .015);
    ODA(R, st, { kapiAcik: 1, bos: true });
    DK.perde(R, 880, 1040, 676, YATAK_Y - 56, '#B0433A', { t: st.t * .3, kivrim: 4 });
    const ue = 1 - E.io3(clamp(st.lt / 2.2)), dus = E.io3(clamp((st.lt - rel(st, 'C04@söz')) / .8));
    FIG.kisi(R, 460, 1640, 640, { tip: 'yaratik', f: 1, govde: .1 + dus * .08, bas: .08 + dus * .3, kolA: [.45 - (1 - ue) * .4, .4 - (1 - ue) * .2], kolO: [lerp(.1, 1.15, ue), lerp(.25, .55, ue)], sac: .2, goz: 1 });
  }, { fener: st => { const k = E.io3(clamp((st.lt - (A('C04@ne') - st.at)) / 1.8)); return { isik: { x: lerp(560, 150, k), y: 1150, r: lerp(640, 520, k), sic: [1, .92, .78] }, kadraj: FEN_ODA.kadraj, parlak: 1 - k * .3 }; } });

  // P3 · geniş · D05 · taş: köy; çocuklar kaçar, kadın yığılır; "taşlarla"da taşlar gökte yay çizer, yaratık sola kaçar (yatay film değil: dikey gök)
  KAYIT(KS(1), 'F3', 'koy', 'genis', (R, st) => {
    R.cam(560 - st.lt * 14, 1080, 1.0);
    R.gok(-500, 200, 1600, 1480, [[0, '#B48E6A'], [1, '#E4C29A']], { firca: 1.2 });
    const EV = 1190;   // evler uzakta: figürlerin gövdesi kara evin önüne değil açık zemine düşsün
    for (const [x, w, h] of [[-260, 220, 170], [20, 200, 220], [290, 230, 160], [580, 210, 210], [860, 220, 180], [1150, 200, 150]]) {
      R.kara(g => { g.rect(x, EV - h, w, h); g.moveTo(x - 22, EV - h); g.lineTo(x + w / 2, EV - h - 110); g.lineTo(x + w + 22, EV - h); g.closePath(); });
      R.isikli(g => g.rect(x + w / 2 - 20, EV - h + 55, 40, 54), '#F2C27A');
    }
    R.gok(-500, EV, 1600, 2200, [[0, '#B79A72'], [1, '#8A7052']], { firca: 1 });
    const tC = rel(st, 'D05@çığlık'), tB = rel(st, 'D05@bayıldı'), tT = rel(st, 'D05@taşlarla');
    // çocuklar: çığlıkla sağa kaçar
    for (let i = 0; i < 2; i++) { const y = HAREKET.yuruyusYolu(kos, { t0: 0, t1: 5, x0: 660 + i * 70, yon: 1, olcek: OLC(260 - i * 30, 'cocuk'), go: t => HAREKET.rampa(t, tC - .3 + i * .15, tC + .1 + i * .15) })(st.lt);
      if (y.x < 1300) FIG.kisi(R, y.x, 1600 + i * 14, 260 - i * 30, { tip: 'cocuk', f: 1, bacak: y.poz, govde: .2 * y.go, ...kolKos(y, .5 * y.go) }); }
    // kadın: yığılır (diz çöker, başı geriye)
    const d = E.io3(clamp((st.lt - tB) / .6));
    FIG.kisi(R, 860, 1610, 420, { tip: 'kiz', f: -1, bacak: d > .5 ? 'diz' : 'dur', govde: -d * .35, bas: -d * .45, kolO: [.3 + d * .9, .5], kolA: [.2, .3] });
    // atıcılar: kol geriye, sonra öne savrulur
    const at = (i, x, boy) => { const u = ((st.lt - tT + .45 - i * .22) % .44 + .44) % .44 / .44, on = st.lt > tT - .5;
      FIG.kisi(R, x, 1640, boy, { tip: 'koylu', f: -1, govde: on ? .1 + .1 * Math.sin(u * TAU) : 0, kolO: on ? [lerp(-.5, 1.7, E.io2(u)), lerp(.9, .3, u)] : [.2, .4], kolA: [.3, .4] }); };
    at(0, 990, 470); at(1, 1110, 440);
    // yaratık: önce durur, taşlarla kaçar (kollar başı korur)
    const y = HAREKET.yuruyusYolu(kosAgir, { t0: 0, t1: 6, x0: 560, yon: -1, olcek: OLC(560, 'yaratik'), go: t => HAREKET.rampa(t, tT - .5, tT + .1) })(st.lt);
    const kor = E.io3(clamp((st.lt - tT + .5) / .5));
    FIG.kisi(R, y.x, 1660, 560, { tip: 'yaratik', f: -1, bacak: y.go > .05 ? y.poz : 'dur', govde: .05 + .18 * kor, kolO: [lerp(.3, 1.4, kor), lerp(.4, 1.3, kor)], kolA: [lerp(.2, 1.2, kor), lerp(.3, 1.4, kor)], pel: Math.sin(st.lt * 5) * kor, goz: 1 });
    // taşlar: atıcının elinden yaratığa, gökte yay
    for (let i = 0; i < 7; i++) { const u = (st.lt - tT + .2 - i * .22) / 1.0; if (u < 0 || u > 1) continue;
      const hx = y.x + 40 - (st.lt - tT) * 0;
      const x = lerp(1000 + (i % 2) * 110, hx, u), yy = lerp(1330, 1300, u) - Math.sin(u * PI) * 380;
      R.kara(g => g.ellipse(x, yy, 22, 17, u * 4, 0, TAU)); }
  }, { tr: { type: 'kayma', dur: .32 }, fener: { isik: { x: 600, y: 1120, r: 900, sic: [1, .9, .76] }, kadraj: { tip: 'kare', x: 540, y: 1140, w: 1010, h: 1400, r: 60, yum: 24 } } });

  // P4 · orta · E05 · sopa: kulübe; kör ihtiyar oturur, yaratık dizlerinin dibinde; oğul kapıdan girer, "kopardı"da çeker,
  // "yere attı"da yaratık yere çöker, "sopayla"da sopa kalkar; "vurdu"da ışık kesilir (darbe gösterilmez)
  KAYIT(KS(2), 'F4', 'kulube', 'orta', (R, st) => {
    R.cam(540, 1150, 1.04 + st.lt * .012);
    R.gok(-400, 300, 1500, 1900, [[0, '#D8C0A0'], [1, '#B09070']], { firca: 1.3 });
    // yerleşim (bağımsız okuma, 8 Aralık: figürler üst üste biniyor, sopa oğlun başından çıkıyor gibiydi): ocak solda ihtiyarın arkasında,
    // kapı sağda; oğul sağdan girer, yaratık ihtiyarla oğul arasında; sopa kalktığında yaratık yerde ve oğuldan ayrık
    R.isikli(g => g.rect(830, 860, 210, 640), '#FFF6E0');
    R.kara(g => { g.rect(810, 840, 20, 660); g.rect(1040, 840, 20, 660); g.rect(810, 830, 250, 22); });
    R.yika(g => g.rect(-400, 1500, 1900, 700), '#6A5040', { firca: 1 });
    R.kara(g => { g.rect(0, 1240, 220, 24); g.rect(10, 1264, 30, 236); g.rect(180, 1264, 30, 236); });
    DK.ates(R, 110, 1495, 120, { t: st.t });
    const tO = rel(st, 'E05@kopardı'), tY = rel(st, 'E05@yere'), tS = rel(st, 'E05@sopayla');
    const ko = E.io3(clamp((st.lt - tO) / .5)), ya = E.io3(clamp((st.lt - tY) / .45)), v = E.io3(clamp((st.lt - tS + .1) / .55));
    FIG.kisi(R, 250, 1500, 500, { tip: 'ihtiyar', f: 1, bacak: 'otur', bas: -.2, kolO: [lerp(.7, 1.2, ko), .6], kolA: [.4, .6] });
    const xy = lerp(lerp(530, 650, ko), 620, ya);   // "yere attı"dan sonra ihtiyardan uzakta, yerde (ihtiyarın üstüne eğilmiş okunmasın)
    FIG.kisi(R, xy, 1520, 600, { tip: 'yaratik', f: -1, bacak: ko > .5 ? 'cok' : 'diz', govde: .22 + ko * .05 + ya * .2, bas: .15 + ya * .25, kolO: [lerp(.6, .35, ko), .3], kolA: [.3, .3], goz: 1 });
    const y = HAREKET.yuruyusYolu(yuru, { t0: 0, t1: 6, x0: 990, yon: -1, olcek: OLC(470, 'genc'), go: t => HAREKET.rampa(t, .05, .3) * (1 - HAREKET.rampa(t, tO - .9, tO - .5)) })(st.lt);
    const cek = ko * (1 - ya);   // "kopardı": kolu öne uzanır, "yere attı"da geri çekilir
    FIG.kisi(R, y.x, 1520, 470, { tip: 'genc', f: -1, bacak: y.go > .05 ? y.poz : 'dur', govde: .1 + cek * .1 - v * .08, kolO: [lerp(lerp(.4, 1.25, cek), 2.5, v), lerp(lerp(.5, .3, cek), .9, v)], kolA: [.3, .4],
      el: { on: (R2, e) => v > 0 ? FIG.uzuv(R2.g, e.e, [e.e[0] + Math.sin(e.a) * 28, e.e[1] + Math.cos(e.a) * 28], 2.2, 1.7) : null } });
  }, { tr: { type: 'kayma', dur: .32 }, fener: st => { const k = E.io3(clamp((st.lt - (A('E05@vurdu') - st.at) + .05) / .3));
    return { isik: { x: 500, y: 1150, r: lerp(760, 360, k), sic: [1, 1, .96] }, kadraj: { tip: 'kare', x: 540, y: 1130, w: lerp(1010, 700, k), h: lerp(1440, 900, k), r: 60, yum: 24 }, parlak: 1.15 * (1 - k * .86) }; } });

  // P5 · yakın · E06 · kıvrım: yerde diz çökmüş; "paramparça"da yumruk kalkar, "kaldırmadım"da iner
  KAYIT(KS(3), 'F5', 'kulube', 'yakin', (R, st) => {
    const tP = rel(st, 'E06@paramparça'), tK = rel(st, 'E06@kaldırmadım');
    R.cam(540, 1170, 1.42 + st.lt * .035);
    R.gok(-400, 300, 1500, 1900, [[0, '#B09070'], [1, '#8A6A50']], { firca: 1.3 });
    R.yika(g => g.rect(-400, 1500, 1900, 700), '#5A4232', { firca: 1 });
    const kalk = st.lt < tK ? .8 * E.io3(clamp((st.lt - tP + .2) / 1.0)) : .8 * (1 - E.io3(clamp((st.lt - tK) / .7)));
    FIG.kisi(R, 520, 1500, 620, { tip: 'yaratik', f: 1, bacak: 'diz', govde: .45 - kalk * .2, bas: .5 - kalk * .4, kolO: [lerp(.5, -.55, kalk), lerp(.3, 2.3, kalk)], serbest: true, kolA: [.6, .3], goz: 1, sac: Math.sin(st.t) * .2 });
  }, { fener: st => ({ isik: { x: 540, y: 1000, r: 520, sic: [1, .95, .86] }, kadraj: { tip: 'daire', x: 540, y: 1010, r: 500, yum: 40 }, parlak: .55 + .35 * E.io3(clamp(st.lt / .6)) }) });

  // ── nehir (dikey): uzak kıyı üstte, su ortada, yakın kıyı altta ──
  function NEHIR(R, st) {
    R.gok(-500, 200, 1600, 900, [[0, '#9CB894'], [1, '#D2DEB4']], { firca: 1.2 });
    R.yika(g => g.rect(-500, 880, 2100, 100), '#7E9A6A', { firca: 1 });
    for (const [x, h] of [[60, 380], [930, 340], [-180, 300]]) DK.kayin(R, x, 900, h, { sal: Math.sin(st.t * .5) });
    R.gok(-500, 960, 1600, 1460, [[0, '#6E92A6'], [1, '#4E7286']], { firca: 1 });
    for (let i = 0; i < 12; i++) { const y = 990 + i * 38, x = ((st.t * (90 + i * 6) + i * 230) % 1900) - 500; R.kazi([[x, y], [x + 90 + i * 4, y]], 3, 'rgba(235,245,250,.45)'); }
    R.yika(g => { g.moveTo(-500, 1440); g.quadraticCurveTo(540, 1400, 1600, 1450); g.lineTo(1600, 2300); g.lineTo(-500, 2300); g.closePath(); }, '#8EA676', { firca: 1 });
  }

  // P6 · geniş · E09 · kurtarma: kız uzak kıyıda yürür, "düştü"de suya düşer; "atladım"da yaratık atlar; "kıyıya"da ikisi yakın kıyıya çıkar;
  // "yeniden nefes"te kız diz çökmüş öksürür, yaratığın eli sırtında; "uğraştım"da kız başını kaldırır (yaşıyor)
  KAYIT(KS(5), 'F6', 'nehir', 'genis', (R, st) => {
    R.cam(560 + st.lt * 5, 1190, 1.12);
    NEHIR(R, st);
    const tD = rel(st, 'E09@düştü'), tA = rel(st, 'E09@atladım'), tK = rel(st, 'E09@kıyıya'), tY = rel(st, 'E09@yeniden'), tU = rel(st, 'E09@uğraştım');
    const yk = HAREKET.yuruyusYolu(yuruY, { t0: 0, t1: 8, x0: 470, yon: 1, olcek: OLC(330, 'kiz'), go: t => 1 - HAREKET.rampa(t, tD - .3, tD) })(st.lt);
    const XS = yk.x + 30;                                   // kızın düştüğü yer
    const c = E.io3(clamp((st.lt - tK + .25) / 1.3));       // kıyıya çıkış
    const dz = E.io3(clamp((st.lt - tY + .3) / .6));        // diz çökme
    const kaldir = E.io3(clamp((st.lt - tU) / .7));
    // kız
    if (st.lt < tD) FIG.kisi(R, yk.x, 950, 330, { tip: 'kiz', f: 1, bacak: yk.poz, kolO: [.15, .3], kolA: [-.1, .2] });
    else if (c <= 0) { const d = E.io3(clamp((st.lt - tD) / .45)), bob = Math.sin(st.lt * 5) * 6;
      suda(R, lerp(1200, 1085 + bob, d), () => FIG.kisi(R, XS, lerp(950, 1190, d), 330, { tip: 'kiz', f: 1, govde: lerp(.2, .9, Math.sin(d * PI)), kolO: [lerp(.2, 2.5, d), .4], kolA: [lerp(.1, 1.2, d), .6] }), d > .6 ? [XS, 50] : 0); }
    else { const x = lerp(XS, 740, c), gy = lerp(1170, 1640, c), sy = lerp(1085, 2400, E.in2(c));
      const pz = dz > 0 ? { bacak: dz > .5 ? 'diz' : 'dur', govde: lerp(.1, .55, dz) - kaldir * .35 + Math.sin(st.lt * 13) * .05 * clamp((st.lt - tY) / .3) * (1 - kaldir), bas: lerp(.2, .6, dz) - kaldir * .75, kolO: [lerp(1.2, .5, dz), lerp(.9, .2, dz)], kolA: [lerp(.5, .3, dz), .2] }
        : { govde: .15, bas: .25, kolO: [1.2, .4], kolA: [.3, .3] };
      suda(R, sy, () => FIG.kisi(R, x, gy, 330 * lerp(1, 1.75, c), { tip: 'kiz', f: 1, ...pz }), c < .5 ? [x, 50] : 0); }
    // yaratık
    if (st.lt < tA) FIG.kisi(R, 200, 1620, 520, { tip: 'yaratik', f: 1, govde: .08 + E.io3(clamp((st.lt - tD) / .4)) * .12, kolO: [.3, .4], goz: 1 });
    else if (c <= 0) { const j = clamp((st.lt - tA + .2) / .7), gy = lerp(1620, 1330, E.io2(j)) - Math.sin(j * PI) * 260, x = lerp(200, XS - 160, E.io2(j));   // kızın yanına iner: kollar başının üstünden geçmesin (2. tur)
      suda(R, j < 1 ? 5000 : 1190 + Math.sin(st.lt * 4) * 5, () => FIG.kisi(R, x, gy, 520, { tip: 'yaratik', f: 1, bacak: j < 1 ? 'cok' : 'dur', govde: j < 1 ? .5 : .25, kolO: [j < 1 ? 1.5 : .5, .45], kolA: [j < 1 ? .7 : .45, .7], goz: 1, pel: Math.sin(j * 6) }), j >= 1 ? [x, 80] : 0);
      if (j >= 1) for (let i = 0; i < 9; i++) { const u = (st.lt - tA - .5) / .6; if (u > 1) break; const a = -PI / 2 + (i - 4) * .3, r = 40 + u * 160; R.nokta(XS - 160 + Math.cos(a) * r, 1190 + Math.sin(a) * r * .8 + u * u * 120, 7 * (1 - u), '#F2F6F8'); } }
    else { const x = lerp(XS - 160, 320, c), gy = lerp(1330, 1660, c), sy = lerp(1190, 2400, E.in2(c));
      suda(R, sy, () => FIG.kisi(R, x, gy, 520 * lerp(1, 1.4, c), { tip: 'yaratik', f: 1, bacak: dz > .5 ? 'diz' : 'dur', govde: lerp(.2, .35, dz), bas: .15 + dz * .1, kolO: [lerp(.6, .1, dz), lerp(.4, .1, dz)], kolA: [lerp(.3, 0, dz), .1], goz: 1 }), c < .5 ? [x, 80] : 0); }
  }, { tr: { type: 'kayma', dur: .36 }, fener: { isik: { x: 560, y: 1150, r: 900, sic: [1, .97, .9] }, kadraj: { tip: 'kare', x: 540, y: 1090, w: 1010, h: 1580, r: 60, yum: 24 } } });

  // P7 · yakın · E10 · kurşun: uzak kıyıda tüfekli adam; kesitin başında namlu alevi; yaratık sarsılır, "omzuma"da eli omzunda, çöker; ışık kararır (kan ve yara yok)
  KAYIT(KS(7), 'F7', 'nehir', 'yakin', (R, st) => {
    R.cam(560, 1060, 1.3 + st.lt * .02);
    NEHIR(R, st);
    const av = FIG.kisi(R, 760, 955, 180, { tip: 'koylu', f: -1, govde: -.05, kolO: [1.45, .25], kolA: [1.3, .7],
      el: { on: (R2, e) => FIG.uzuv(R2.g, [e.e[0] - Math.sin(e.a) * 8, e.e[1] - Math.cos(e.a) * 8], [e.e[0] + Math.sin(e.a) * 30, e.e[1] + Math.cos(e.a) * 30], 2.2, 1.6) } });
    if (st.lt > .04 && st.lt < .2) { R.isikli(g => g.arc(av.elO[0] - 52, av.elO[1] - 3, 22, 0, TAU), '#FFF4C0'); }
    const d = E.io3(clamp((st.lt - .12) / .35)), s2 = E.io3(clamp((st.lt - rel(st, 'E10@omzuma') + .2) / .9));
    FIG.kisi(R, 470, 1700, 600, { tip: 'yaratik', f: 1, bacak: s2 > .55 ? 'diz' : 'dur', govde: lerp(.05, -.22, d) * (1 - s2) + .5 * s2, bas: .1 + .25 * s2 - .15 * d * (1 - s2),
      kolO: [lerp(.3, .4, Math.max(d * .4, s2)), lerp(.4, 2.6, Math.max(d * .4, s2))], kolA: [.05, .3], goz: 1, sac: -.3 * d });
  }, { fener: st => ({ isik: { x: 540, y: 1150, r: 700, sic: [1, .97, .9] }, kadraj: { tip: 'oval', x: 540, y: 1150, w: 1030, h: 1430, yum: 36 },
    parlak: (st.lt > .04 && st.lt < .2 ? 1.25 : 1) * (1 - .55 * E.io3(clamp((st.lt - .6) / 2.4))) }) });

  // P8 · geniş · C07: buzul; dağlar dikeyin tepesine kadar; kamera dağdan iki figüre iner; küçük Victor, büyük yaratık konuşur
  KAYIT(KS(8), 'F8', 'buzul', 'genis', (R, st) => {
    const p = E.sine(clamp(st.lt / 5));
    R.cam(540, lerp(960, 1110, p), lerp(1.0, 1.1, p));
    R.gok(-500, 0, 1600, 1150, [[0, '#8FA2C2'], [1, '#D6DCE4']], { firca: 1.2 });
    DK.daglar(R, -500, 1600, 1100, [[-260, 640], [120, 420], [400, 560], [700, 300], [980, 520], [1300, 430]], '#56688E', { kar: '#F4F6FA' });
    R.yika(g => { g.moveTo(-500, 1150); g.lineTo(1600, 1120); g.lineTo(1600, 2300); g.lineTo(-500, 2300); g.closePath(); }, '#C9D6E6', { firca: 1 });
    for (let i = 0; i < 16; i++) { const y = 1170 + i * 52, r = rng(i + 3); R.cizgi([[-500 + r() * 300, y], [300 + r() * 300, y + 14], [900 + r() * 300, y - 10], [1600, y + 6]], 3 + i * .3, { egri: true, renk: '#6C7E9C', a: .8 }); }
    const tI = rel(st, 'C07@iyi'), tA = rel(st, 'C07@acı'), tC = rel(st, 'C07@canavara');
    FIG.kisi(R, 250, 1560, 330, { tip: 'victor', f: 1, bas: -.12, kolO: [.15, .4], kolA: [-.05, .3] });
    const ac = E.io3(clamp((st.lt - tI + .2) / .6)) * (1 - E.io3(clamp((st.lt - tA) / .5))), gog = E.io3(clamp((st.lt - tA) / .5)) * (1 - E.io3(clamp((st.lt - tC - .3) / .6))), dus = E.io3(clamp((st.lt - tC) / .7));
    FIG.kisi(R, 700, 1680, 660, { tip: 'yaratik', f: -1, govde: .05 + dus * .1, bas: .05 + dus * .25, kolO: [lerp(lerp(.4, 1.25, ac), 1.0, gog) - dus * .3, lerp(lerp(.5, .9, ac), 2.0, gog)], kolA: [.2, .4], goz: 1, kenar: 'rgba(255,240,220,.8)', sac: Math.sin(st.t) * .4, pel: Math.sin(st.t * 1.3) * .6 });
  }, { tr: { type: 'iris', dur: .4 }, fener: { isik: { x: 600, y: 1150, r: 900, sic: [.96, .96, 1] }, kadraj: { tip: 'kare', x: 540, y: 1020, w: 1010, h: 1620, r: 60, yum: 24 } } });

  // P9 · yakın · C07@beni#1 · "Beni mutlu et": yatak odasına dönüş; el yeniden uzanır; son kare P1'in ilk karesi (döngü)
  const T9 = A('C07@beni#1') - .22;
  KAYIT(T9, 'F9', 'oda', 'yakin', (R, st) => {
    const p = clamp(st.lt / (DUR - T9)), e = E.io3(p);
    R.cam(lerp(585, CAM_P1[0], e), lerp(1185, CAM_P1[1], e), lerp(1.02, CAM_P1[2], e));
    UZANAN(R, st, lerp(.15, 1, E.io3(clamp(p / .9))), true);
  }, { tr: { type: 'kayma', dur: .3 }, fener: FEN_ODA });
})();

// Sayfa: film.html?en=1920&boy=1080 ; window.kare(sahne, t) çizer
window.HAZIR = false;
(async () => {
  const q = new URLSearchParams(location.search), t = document.getElementById('t'); t.width = +(q.get('en') || 1920); t.height = +(q.get('boy') || 1080);
  await document.fonts.load('600 40px "EB Garamond"'); const metin = await (await fetch('metin1605.txt')).text(); ZM = await (await fetch('zaman.json')).json();
  Motor.kur(t, { golge: +(q.get('golge') || 2048), ms: +(q.get('ms') || 4) }); Motor.dokular.kagit = kagitDoku(); Motor.dokular.harf = harfDoku(metin);
  degirmenKur(); ovaKur(); for (const k in KURUCU) KURUCU[k]();
  for (const f of SONRA) f(t); // ön çizimler (aynadaki görüntüler)
  // karışım: sahne cift(w) derse iki hâl ayrı çizilip w oranında karıştırılır; sonuç her zaman window.CIKTI
  const C2 = document.createElement('canvas'); C2.width = t.width; C2.height = t.height; const g2 = C2.getContext('2d', { alpha: false });
  window.kare = (ad, sn, bek = false) => { KARIS.w = 0; KARIS.yan = 0; YUZG.v = .30; let r = SAHNE[ad](sn); window.CIKTI = t; if (KARIS.w > 0) { const w = KARIS.w; g2.globalAlpha = 1; g2.drawImage(t, 0, 0); KARIS.yan = 1; r = SAHNE[ad](sn); g2.globalAlpha = w; g2.drawImage(t, 0, 0); window.CIKTI = C2; } if (bek) { const p = new Uint8Array(4); Motor.gl.readPixels(0, 0, 1, 1, Motor.gl.RGBA, Motor.gl.UNSIGNED_BYTE, p); } return r && r.n; };
  window.HAZIR = true;
})().catch(e => { console.error(e.stack || e); window.HATA = String(e.stack || e); });

SAHNE.film = t => { const k = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'], bas = q => q === 'C' ? ZBF().sarma[1] : ZM.B[q] + ({ D: .95, H: .5 }[q] || 0); let i = 0; while (i < 8 && t >= bas(k[i + 1])) i++; if (i === 2 && t > ZM.B.D + .75) i = cift(ara(ZM.B.D + .75, ZM.B.D + .95, t)) ? 3 : 2; return i === 1 ? kaynas(t, ZM.B.B, .3, () => SAHNE.fA(t), () => SAHNE.fB(t)) : SAHNE['f' + k[i]](t); };

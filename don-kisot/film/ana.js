// Sayfa: film.html?en=1920&boy=1080 ; window.kare(sahne, t) çizer
window.HAZIR = false;
(async () => {
  const q = new URLSearchParams(location.search), t = document.getElementById('t'); t.width = +(q.get('en') || 1920); t.height = +(q.get('boy') || 1080);
  await document.fonts.load('600 40px "EB Garamond"'); const metin = await (await fetch('metin1605.txt')).text();
  Motor.kur(t, { golge: +(q.get('golge') || 2048), ms: +(q.get('ms') || 4) }); Motor.dokular.kagit = kagitDoku(); Motor.dokular.harf = harfDoku(metin);
  degirmenKur(); ovaKur(); for (const k in KURUCU) KURUCU[k]();
  window.kare = (ad, sn, bek = false) => { const r = SAHNE[ad](sn); if (bek) { const p = new Uint8Array(4); Motor.gl.readPixels(0, 0, 1, 1, Motor.gl.RGBA, Motor.gl.UNSIGNED_BYTE, p); } return r && r.n; };
  window.HAZIR = true;
})().catch(e => { console.error(e.stack || e); window.HATA = String(e.stack || e); });

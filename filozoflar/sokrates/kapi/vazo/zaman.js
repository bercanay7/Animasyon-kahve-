// Sokrates kapısı: gerçek zaman çizelgesi (../../timeline.js: window.CUES, window.WORDS) üstünde S()/Se()/Wd() çapaları.
// Sabit saniye yazılmaz: her olay cümleye ya da kelimeye bağlı; seslendirme değişince planlar kendiliğinden kayar.
'use strict';
(function (g) {
  const norm = s => s.toLocaleLowerCase('tr').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ı/g, 'i').replace(/[^a-z0-9]/g, '');
  const Z = {};
  Z.S = id => { const c = g.CUES[id]; if (!c) throw new Error('cümle yok: ' + id); return c.s; };
  Z.Se = id => { const c = g.CUES[id]; if (!c) throw new Error('cümle yok: ' + id); return c.e; };
  // Wd(id, kelime, n=1, son=false): cümledeki n'inci eşleşen kelimenin başı (son: sonu)
  Z.Wd = (id, w, n = 1, end = false) => {
    const k = norm(w); let m = 0;
    for (const x of g.WORDS) if (x.id === id && (norm(x.d) === k || x.w === k)) { if (++m === n) return end ? x.e : x.s; }
    throw new Error('kelime yok: ' + id + '/' + w);
  };
  // kapı planları (film zamanı; aralıklar çakışmaz). ölçek: plan listesindeki ölçek etiketi
  Z.kur = () => {
    const S = Z.S, Se = Z.Se, Wd = Z.Wd;
    const dEnd = Wd('F02', 'sanırım', 1, true) + 1.15; // D klibi: "sanırım"ın sonundan 1,15 sn sonra biter (F03'ten önceki sessizlik)
    Z.planlar = [
      { id: 'E', olcek: 'ayrıntı → orta', t0: 0, t1: S('A03') - .25 },
      { id: 'B', olcek: 'orta', t0: S('D09') - .9, t1: S('D10') - .2 },
      { id: 'A', olcek: 'geniş', t0: S('E13') - .6, t1: S('E14') - .2 },
      { id: 'C', olcek: 'yakın', t0: S('E18') - .7, t1: S('E19') - .25 },
      { id: 'D', olcek: 'orta → ayrıntı', t0: Se('F01') - 3.5, t1: S('F03') - .05 },
    ];
    Z.klipD = [dEnd - 15, dEnd];
    return Z;
  };
  Z.plan = t => Z.planlar.find(p => t >= p.t0 && t < p.t1) || null;
  Z.planId = id => Z.planlar.find(p => p.id === id);
  g.ZAMAN = Z; g.S = Z.S; g.Se = Z.Se; g.Wd = Z.Wd;
})(typeof window !== 'undefined' ? window : globalThis);

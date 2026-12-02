// Epiktetos kapısı: gerçek zaman çizelgesi (../../timeline.js: window.CUES, window.WORDS) üstünde S()/Se()/Wd() çapaları.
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
    const S = Z.S, Se = Z.Se;
    Z.planlar = [
      { id: 'D', olcek: 'orta → ayrıntı (gölge) → yakın', t0: 0, t1: Se('A03') + .6 },
      { id: 'A', olcek: 'geniş', t0: S('B01') - .5, t1: S('B02') - .1 },
      { id: 'B', olcek: 'orta', t0: S('F02') - .4, t1: Se('F04') + .4 },
      { id: 'C', olcek: 'yakın', t0: S('G12') - .5, t1: Se('G12') + .5 },
    ];
    Z.klipD = [0, Se('A03') + .6]; // D klibi: kanca A01–A03, 'kıracaksın'dan 0,6 sn sonra biter
    return Z;
  };
  Z.plan = t => Z.planlar.find(p => t >= p.t0 && t < p.t1) || null;
  Z.planId = id => Z.planlar.find(p => p.id === id);
  g.ZAMAN = Z; g.S = Z.S; g.Se = Z.Se; g.Wd = Z.Wd;
})(typeof window !== 'undefined' ? window : globalThis);

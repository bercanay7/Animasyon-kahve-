// Aristoteles kapısı: gerçek zaman çizelgesi (../../timeline.js: window.CUES, window.WORDS) üstünde S()/Se()/Wd() çapaları.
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
      { id: 'K', olcek: 'ayrıntı', t0: 0, t1: S('A02') - .2 },                 // A01: elde açılan vasiyet (kapak B'nin karesi)
      { id: 'G', olcek: 'geniş', t0: S('B02') - .5, t1: S('B03') - .15 },      // B02: Lykeion
      { id: 'O', olcek: 'orta', t0: S('B03') - .15, t1: S('B05') },            // B03–B04: yürüyerek ders, 'Peripatos'ta dönüş
      { id: 'Y', olcek: 'yakın', t0: S('E06') - .45, t1: Se('E06') + .55 },    // E06: vasiyet, 'satılmasın', 'azat'
    ];
    // orta planın 15 sn klibi: B05'in ilk sözcüğünde biter; başında geniş planın son ~1,9 sn'si ('Lykeion') ve 'Dersleri'nde kesme
    Z.klipO = [S('B05') - 15, S('B05')];
    return Z;
  };
  Z.plan = t => Z.planlar.find(p => t >= p.t0 && t < p.t1) || null;
  Z.planId = id => Z.planlar.find(p => p.id === id);
  g.ZAMAN = Z; g.S = Z.S; g.Se = Z.Se; g.Wd = Z.Wd;
})(typeof window !== 'undefined' ? window : globalThis);

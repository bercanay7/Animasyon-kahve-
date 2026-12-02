// Seneca kapısı (K3): zaman çizelgesi (../../timeline.js: window.CUES, window.WORDS; şimdilik GEÇİCİ, seslendirmeden önce tahmin).
// Sabit saniye yazılmaz: her olay cümleye ya da kelimeye bağlı; seslendirme gelince planlar kendiliğinden kayar.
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
    const kEnd = Se('A01') + .35; // sınıf: gölge 'Neron'da büyür, A01'in sonundaki sessizlikte biraz durur
    Z.planlar = [
      { id: 'K', olcek: 'orta', t0: 0, t1: kEnd },
      // M'nin ilk 0,55 sn'si zaman sıçraması geçişi (sıva maskesi, K → M; saydamlıkla karışma yok)
      { id: 'M', olcek: 'geniş', t0: kEnd, t1: Wd('A02', 'Kır') - .1 },
      { id: 'D', olcek: 'orta', t0: Wd('A02', 'Kır') - .1, t1: S('A03') - .2 },
      { id: 'T', olcek: 'geniş', t0: S('A03') - .2, t1: Se('A03') + .45 },
      { id: 'Y', olcek: 'yakın', t0: S('C01') - .5, t1: Se('C02') + .4 },
      { id: 'U', olcek: 'orta', t0: S('F05') - .4, t1: Se('F05') + .3 },
    ];
    // 15 sn klip: 'yaşında'dan (el omza) gölgenin büyümesi, zaman sıçraması, kır evi, sofra ('Paulina')
    const k0 = Wd('A01', 'yaşında') - .4;
    Z.klip = [k0, k0 + 15];
    Z.trans = [kEnd, kEnd + .55];
    return Z;
  };
  Z.plan = t => Z.planlar.find(p => t >= p.t0 && t < p.t1) || null;
  Z.planId = id => Z.planlar.find(p => p.id === id);
  g.ZAMAN = Z; g.S = Z.S; g.Se = Z.Se; g.Wd = Z.Wd;
})(typeof window !== 'undefined' ? window : globalThis);

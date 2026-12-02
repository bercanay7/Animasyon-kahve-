// Marcus kapısı (K3): zaman çizelgesi (../../timeline.js: window.CUES, window.WORDS; şimdilik GEÇİCİ, seslendirmeden önce tahmin).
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
    const yEnd = Se('A02') + .35, eStart = Wd('A03', 'ihanet') - .15;
    Z.planlar = [
      // açılış: çadır (orta) → defter (yakın) → aynı çadır (orta) → mangal (ayrıntı). Aynı mekânda kesme; ardışık ölçekler farklı
      { id: 'C1', olcek: 'orta', t0: 0, t1: Se('A01') + .3 },
      { id: 'Y', olcek: 'yakın', t0: Se('A01') + .3, t1: yEnd },
      { id: 'C2', olcek: 'orta', t0: yEnd, t1: eStart },
      { id: 'E', olcek: 'ayrıntı', t0: eStart, t1: Se('A03') + .5 },
      // Tuna kıyısında ordugâh (geniş): C05 'Tuna kıyısına gidiyor' ve C08 'Granua ırmağının kıyısında'
      { id: 'R', olcek: 'geniş', t0: S('C05') - .3, t1: Se('C05') + .4 },
      { id: 'R2', olcek: 'geniş', t0: Wd('C08', "Quadi'lerin") - .4, t1: Se('C08') + .4 },
    ];
    // 15 sn klip: 'yazıyor'da kalem iner → defter (Yunanca satırlar, 'Sezarlaşma'da kalem durur) → çadır ('Marcus'ta baş kalkar, 'ihanet'te rüzgâr) → mangal ('mektuplarını')
    const k0 = Wd('A01', 'yazıyor') - .3;
    Z.klip = [k0, k0 + 15];
    Z.trans = [0, 0];
    return Z;
  };
  Z.plan = t => Z.planlar.find(p => t >= p.t0 && t < p.t1) || null;
  Z.planId = id => Z.planlar.find(p => p.id === id);
  g.ZAMAN = Z; g.S = Z.S; g.Se = Z.Se; g.Wd = Z.Wd;
})(typeof window !== 'undefined' ? window : globalThis);

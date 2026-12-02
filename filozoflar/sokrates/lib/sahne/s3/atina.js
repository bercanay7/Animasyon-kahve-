// ATINA seti, SAHİP-3: P065, P080. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3atina_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P065 · geniş · E13 · Kapı A planı: alacakaranlıkta Atina, güneş tepelerde
  //   E13@görevlisi: hapishane kapısında ışık
  plan('P065', yt('P065'), { over: ytYazi('P065') });
  // P080 · orta · E28 · Asklepios tapınağı önünde bir horoz (vazo motifi); tanrı figürü yok
  //   E28@tartışılıyor: horoz kanat çırpar
  plan('P080', yt('P080'), { over: ytYazi('P080') });
})();

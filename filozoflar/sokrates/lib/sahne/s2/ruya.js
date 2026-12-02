// RUYA seti, SAHİP-2: P038, P039, P046, P048, P049. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2ruya_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P038 · geniş · D05 · Rüya: siyah sır üstünde bir lir ve ışık; uyuyan Sokrates'in silueti
  //   D05@müzik: lirin telleri titrer
  plan('P038', yt('P038'), { over: ytYazi('P038') });
  // P039 · orta · D06 · Duvarda Ezop hayvanları belirir: tilki, karga; bir yanda Apollon'un lir motifi
  //   D06@Apollon: lir belirir
  //   D06@Ezop: tilki ve karga
  plan('P039', yt('P039'), { over: ytYazi('P039') });
  // P046 · geniş · D13 · Kapı aralığında ışık; kapıda uzun gölgeler belirir (yasalar: figür değil gölge)
  //   D13@yasaları: gölgeler büyür
  plan('P046', yt('P046'), { over: ytYazi('P046') });
  // P048 · orta · D15 · Duvarda gölgeler mahkeme sahnesini oynar: kürsü ve sürgün yolu
  //   D15@Seçmedin: sürgün yolu silinir
  plan('P048', yt('P048'), { over: ytYazi('P048') });
  // P049 · ayrıntı · D16 · Kapı aralığındaki ışık daralır
  //   D16@insanlar: ışık tek çizgiye iner
  plan('P049', yt('P049'), { over: ytYazi('P049') });
})();

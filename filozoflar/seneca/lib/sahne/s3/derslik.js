// DERSLIK seti, SAHİP-3: P072. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3derslik_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P072 · orta · H07 · İlk karenin dönüşü: boş derslik; duvarda yalnız gölge (kolları yanda)
  //   H07@sen: kamera izleyiciye döner gibi yaklaşır
  //   H07@ortağı: gölge kıpırdamaz
  // GERÇEK (kapı K'nin dönüşü, boş derslik): yalnız cathedra ve duvarda taçlı gölge (kollar yanda); 'sen'de kamera gölgeye yaklaşır; 'ortağı'nda gölge kıpırdamaz.
  plan('P072', (ctx, st) => {
    const tS = PE('P072', 0), c = ramp(st.t, tS - .2, tS + 2.5, E.io2);
    SEN.classroom(ctx, st.t, st.p, { hand: 0, look: 1, grow: 1, wreath: 1 }, { figures: false, cam: [1080 + 180 * c, 1120 + 180 * c, 540, 520, 1.0 + .12 * c, 1.04 + .12 * c] });
  });
})();

// SOFRA seti, SAHİP-1: P003, P006, P007. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1sofra_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P003 · orta · A02@Kır · Triclinium: Seneca, Paulina, iki dost (kapı D1)
  //   A02@Paulina: Paulina başını Seneca'ya çevirir
  // GERÇEK (kapı D, tur 3): triclinium; 'Paulina'da Paulina başını kaldırır, 'dostuyla'da dost 1 konuşur (el kendi göğsünde), 'akşam'da Seneca'nın eli kalkar.
  plan('P003', (ctx, st) => SEN.dinnerA02(ctx, st.t, st.p));
  // P006 · yakın · A05 · Seneca dostlarına döner (profil); arkadaki fresk panelleri hafifçe parlar
  //   A05@görüntüsü: duvardaki paneller birer birer aydınlanır: hayatının sahneleri (silik)
  plan('P006', yt('P006'), { over: ytYazi('P006') });
  // P007 · geniş · A06 · Duvar: hayatın panelleri yan yana, hepsi silik
  //   A06@görüntü: kamera panellerin üstünde kayar
  plan('P007', yt('P007'), { over: ytYazi('P007') });
})();

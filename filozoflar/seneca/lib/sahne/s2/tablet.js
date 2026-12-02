// TABLET seti, SAHİP-2: P029, P042. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2tablet_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P029 · ayrıntı · D04 · Seneca'nın kalemi durur
  //   D04@savunur: kalem havada bekler
  plan('P029', yt('P029'), { over: ytYazi('P029') });
  // P042 · ayrıntı · E09 · Mektup: kalem yazar; yanında Paulina'nın elinin gölgesi
  //   E09@soluğu: kandil alevi soluk gibi kıpırdar
  //   E09@kollamak: kalem durur
  //   yazı: künye: Seneca, Epistulae 104
  plan('P042', yt('P042'), { over: ytYazi('P042') });
})();

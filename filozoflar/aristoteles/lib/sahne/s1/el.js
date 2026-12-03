// EL seti, SAHİP-1: P001. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1el_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P001 · ayrıntı · A01-0.4 · İlk kare: kuryenin eli vasiyet rulosunu açar, kırmızı mühür (kapak B'nin karesi)
  //   A01@kaçtı: rulo tam açılır, Ambrakis satırı görünür
  //   A01@Politika: arkadaki büst bir ton belirginleşir
  ariPlan('P001', sceneK); // K3 kapısının sahnesi (lib/ari.js); sahip kendi plan('P001', …) çizimini yazınca bu satırı onunla değiştirir
})();

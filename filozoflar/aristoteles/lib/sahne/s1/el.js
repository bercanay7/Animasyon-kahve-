// EL seti, SAHİP-1: P001. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js).
'use strict';
(() => {
  // P001 · ayrıntı · A01-0.4 · İlk kare: kuryenin eli vasiyet rulosunu açar, kırmızı mühür (kapak B'nin karesi). K3 kapısının sahnesi (sceneK) + ara eylem.
  //   plan başından: rulo açılır, kamera yavaş yaklaşır (sceneK)
  //   A01@kaçtı: rulo tam açılır, Ambrakis satırı görünür (sceneK)
  //   A01@azat: ara eylem (kaçtı → Politika arası 5,5 sn idi): sıcak bir ışık şeridi yaprağın üstünden geçer ve azat satırında (ΕΛΕΥΘΕΡΑΝ…, ikinci satır) durur
  //   A01@Politika: arkadaki büst bir ton belirginleşir (sceneK)
  ariPlan('P001', (ctx, t) => {
    sceneK(ctx, t);
    const tA = Wd('A01', 'azat'), tP = PE('P001', 1);
    const go = ramp(t, tA - .25, tA + .9, E.io2), fade = 1 - ramp(t, tP - .3, tP + .6, E.io2) * .55;
    if (go <= 0) return;
    // yaprak yerel koordinatı (papyrusSheet ile aynı): ışık önce yaprak boyunca kayar, sonra ikinci satırın üstünde yumuşak bir bant olarak kalır
    const w = KP.w + 40, h = KP.h, y2 = -h / 2 + 34 + 42; // ikinci satırın ekseni
    ctx.save(); ctx.translate(KP.roll[0], KP.roll[1]); ctx.rotate(KP.tilt);
    ctx.beginPath(); ctx.rect(30, -h / 2 + 4, w - 36, h - 8); ctx.clip();
    // sıcak kil yıkaması (çarpma): soldan sağa ikinci satırın altına yayılır, sonra orada kalır; 'Politika'da söner
    ctx.globalCompositeOperation = 'multiply';
    const x1 = lerp(30, w - 20, E.out3(go));
    const g = ctx.createLinearGradient(x1 - 220, 0, x1, 0); g.addColorStop(0, `rgba(226,150,96,${(.42 * fade).toFixed(3)})`); g.addColorStop(1, 'rgba(226,150,96,0)');
    ctx.fillStyle = `rgba(226,150,96,${(.42 * fade).toFixed(3)})`; ctx.fillRect(40, y2 - 21, Math.max(0, x1 - 260), 42);
    ctx.fillStyle = g; ctx.fillRect(Math.max(40, x1 - 260), y2 - 21, 260, 42);
    ctx.restore();
  });
})();

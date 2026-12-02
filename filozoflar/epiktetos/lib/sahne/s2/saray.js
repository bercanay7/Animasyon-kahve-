// SARAY seti, SAHİP-2: P028. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk (Seneca K3): Pompei kırmızısı pano, koyu siluet Epaphroditos (STY_FR, LK_EPA), bileğinde altın halka.
'use strict';
(() => {
  // ── P028 · yakın · D01 · Epaphroditos'un elinde tomar, kandil ışığı. D01@görevi: tomar kapanır (sarılır) ──
  // Kamera yavaş yaklaşır; baştan kandil alevi kıpırdar ve baş tomara eğiktir; @görevi tomar sağdan sola sarılır, @olacak baş kalkar
  plan('P028', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tG = Wd('D01', 'görevi'), tO = Wd('D01', 'olacak'), tS = Wd('D01', 'son');
    S2E.cam(ctx, st, [1000, 560, 1.0], [1010, 548, 1.06]);
    ctx.fillStyle = FR.floor; ctx.fillRect(-1000, -1000, 4000, 3000);
    ctx.save(); camAt(ctx, 960, 540, 1.9, 960, 540); frescoWall(ctx, 'S2P028', { dado: 800, base: 900, top: 150, phase: -380, mod: [['red', 560], ['vista', 140], ['ochre', 330], ['vista', 140]] }); ctx.restore();
    // kandil ayağı sağda (alev kadrajın içinde, başın arkasında değil: önde)
    lampStand(ctx, 1560, 1260, 560, t, 1.4);
    const roll = ramp(t, tG - .1, tG + .8, E.io2), up = ramp(t, tO - .2, tO + .5, E.io2);
    const s = 15, fx = 700, fy = 1200;
    // tomar: iki el arasında yatay açık rulo; 'görevi'nde sağ (yakın el) uç sola sarılır
    const ry = 860, xL = 790, w0 = 250, w = w0 * (1 - .9 * roll);
    const f = { x: fx, y: fy, s, dir: 1, sty: STY_FR, lk: LK_EPA, seed: 8, idle: .4,
      p: { torso: .06, neck: .2 - .18 * up, head: .2 - .2 * up, handN: 'fist', handF: 'flat', mouthFlat: true } };
    f.ik = { hF: [xL, ry + 60], hN: [xL + w + 4, ry + 24] };
    const Wm = ctx.getTransform();
    f.preArm = (G) => { const g = G.g; g.save(); g.setTransform(Wm);
      if (G.pass === 'fig') S2E.scroll(g, xL, ry - 40, w0, 110, w / w0, { rows: 6, lw: 3, lw2: 2.4, paper: '#E9DDC0', roll: '#D8C49A' });
      else { g.fillStyle = '#000'; g.fillRect(xL - 20, ry - 50, w + 50, 130); }
      g.restore(); };
    shadedFigure(ctx, f, { light: { x: 1500, y: 600, r: 900, c: 'rgba(255,196,120,A)', a: .18 + .03 * Math.sin(t * 7) } });
    S2E.ringOn(ctx, f, s * .9, { glint: .4 + .2 * Math.sin(t * 3) });
  }, { post: window.S2E ? window.S2E.POSTF : { tex: .22, vig: .4, grain: .05 }, mb: 4 });
})();

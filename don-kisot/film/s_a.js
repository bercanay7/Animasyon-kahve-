// A: değirmenler. Dizilim filmin başında ve sonunda aynıdır.
const DIZI = (() => { const r = tohum(21), v = [[-4.6, -2, 1.0, .10], [5.2, -9, 1.0, -.12], [-13.5, -13, 1.0, .22], [15, -18, 1.05, -.25], [-.6, -25, 1.0, .02], [-24, -27, 1.0, .3], [9.5, -34, 1.0, -.1], [26, -33, 1.0, -.3], [-10, -42, 1, .1], [-34, -48, 1, .3], [20, -52, 1, -.2], [2.5, -56, 1, 0], [-20, -62, 1, .2], [37, -60, 1, -.3], [-4, -74, 1, 0], [13, -78, 1, -.1], [-30, -80, 1, .2], [29, -84, 1, -.2], [-14, -92, 1, 0], [5, -98, 1, 0]]; return v.map(([x, z, o, y], i) => ({ x, z, o, y: ovaY(x, z) - .25, yon: y, f: r() * 6.28, h: .6 + r() * .5 })); })();
function dizi(t, { ruz = 1, isik = 0, harf = 0, bez = null, dolu = 0 } = {}) { DIZI.forEach((d, i) => degirmen(d.x, d.y, d.z, { olc: d.o, yon: d.yon, a: ruz * (i ? .34 : .30) * Math.sin(t * (i ? .62 * d.h : .62) + (i ? d.f : 0)), isik, harf, bez, dolu })); }
SAHNE.a_isik = (t, u = kis(t / 10)) => { // sınama: aynı kare, ışık akşamdan öğleye
  ova(); otlar(150, [-11, 11], [4, 20.5], { ruz: 1, t }); dizi(2.2, { isik: .0 });
  for (const [x, z, w, a] of [[0, 1, 34, .30], [6, -14, 60, .34], [-8, -30, 90, .36], [0, -50, 120, .4]]) toz(x, ovaY(x, z) - .6, z, w, 3.6 + w * .03, a * (1 - u), {});
  const L = isikKar(yumc(u)); return Motor.bitir({ goz: [.6, 1.35, 21.5], hedef: [-.3, 4.0, 0], fov: 40, odak: 24, odakGuc: 1.1, odakYakin: 1.5, golgeMerkez: [0, 2, -4], golgeYari: 30, poz: kar(.95, .92, u), ...L });
};

// açılış karesi: yerden bakış
const TOZ_A = [[-3, 4.5, 26, 3.4, .62], [4, -3.5, 40, 4.4, .60], [-10, -10, 50, 5.2, .55], [8, -20, 80, 6, .55], [-6, -36, 110, 8, .5], [0, -56, 150, 11, .5]];
function acilis(t, u, k = {}) {
  ova(); otlar(120, [-9, 9], [5.5, 13.2], { ruz: 1, t, tohumN: 8, olc: .8 }); dizi(t, { isik: kar(4.2, 0, yum(u * 1.6)) });
  for (const [x, z, w, h, a] of TOZ_A) toz(x + t * .12, ovaY(x, z) - .9, z, w, h, a * (1 - yum(u * 1.2)), { rk: [1, .56, .24] });
  const L = isikKar(yumc(u)); return Motor.bitir({ goz: [1.5, 1.0, 15.6], hedef: [-1.0, 4.9, 0], fov: 46, odak: 17, odakGuc: .5, odakYakin: .38, odakPx: 9, golgeMerkez: [0, 2, -2], golgeYari: 26, poz: kar(.86, .86, u), kose: kar(.5, .22, u), ...L, ...k });
}
SAHNE.a_yer = t => acilis(t, 0);
SAHNE.a_yer2 = t => acilis(t, 0, { goz: [-.6, .55, 9.6], hedef: [-3.6, 5.6, -2], fov: 58 });
SAHNE.a_yer3 = t => acilis(t, 0, { goz: [3.2, .9, 24], hedef: [.4, 4.6, 0], fov: 34 });
const DUZ = { gunes: [-.55, .8, .75], gunR: [2.2, 2.0, 1.7], ortamUst: [.42, .46, .54], ortamAlt: [.34, .27, .19], gokUst: [.55, .48, .36], gokAlt: [.80, .72, .56], sisP: [0, 0, 0, 0], golgeYumusak: .5, odakGuc: 0, odakYakin: 0, isilti: .1, golgeYari: 4, kose: .3, poz: .8 };
SAHNE.k_dk = t => { Motor.ciz(OV.yer, M.yer(0, -ovaY(0, 0), 0)); atli(M.yer(-.2, 0, 0), { faz: t, yur: 1, miz: 1.25, kolA: .35, onA: .9 }); Motor.bitir({ ...DUZ, goz: [.3, 1.6, 6.2], hedef: [.1, 1.5, 0], fov: 32 }); };
SAHNE.k_dkyuz = t => { Motor.ciz(OV.yer, M.yer(0, -ovaY(0, 0), 0)); atli(M.yer(-.2, 0, 0), { faz: 0, miz: 1.25, kolA: .35, onA: .9, harf: t }); Motor.bitir({ ...DUZ, goz: [.3, 2.4, 2.4], hedef: [.0, 2.22, 0], fov: 32 }); };
SAHNE.k_kos = t => { Motor.ciz(OV.yer, M.yer(0, -ovaY(0, 0), 0)); atli(M.yer(-.2, 0, 0), { faz: t, kos: 1, miz: .06, kolA: .2, onA: 1.35, k: { sip: .1, kas: -.2 } }); Motor.bitir({ ...DUZ, goz: [.3, 1.6, 6.2], hedef: [.1, 1.4, 0], fov: 32 }); };
SAHNE.k_ikili = t => { Motor.ciz(OV.yer, M.yer(0, -ovaY(0, 0), 0)); atli(M.yer(-1.1, 0, 0), { faz: t, yur: 1, miz: 1.25, kolA: .35, onA: .9 }); esekli(M.yer(1.15, 0, .5), { faz: t + .2, yur: 1 }); Motor.bitir({ ...DUZ, poz: .62, goz: [.3, 1.5, 6.6], hedef: [.1, 1.35, 0], fov: 32 }); };
SAHNE.k_yuzler = t => { Motor.ciz(OV.yer, M.yer(0, -ovaY(0, 0), 0)); sancoUst(M.yer(.45, 1.5, 0), { k: { agiz: .9, kas: .2 }, onA: 2 }); alonso(M.yer(-.45, 1.0, 0), {}); Motor.bitir({ ...DUZ, poz: .62, goz: [.05, 2.0, 2.6], hedef: [.02, 1.95, 0], fov: 32 }); };
SAHNE.k_oturan = t => { Motor.ciz(OV.yer, M.yer(0, -ovaY(0, 0), 0)); alonso(M.yer(-.3, 0, 0), { h: { on: 1, kol: 1, gov: .8, kaf: .6, bac: .3 } }); Motor.bitir({ ...DUZ, poz: .62, goz: [.05, 1.0, 3.6], hedef: [.0, .75, 0], fov: 32 }); };

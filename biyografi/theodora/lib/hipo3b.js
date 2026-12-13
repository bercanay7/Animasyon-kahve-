// hipo3b.js: Hipodrom kuşbakışı için three.js "katman üreticisi" (merkez kararı, 13 Aralık; motor değişmez).
// three.js yalnız mimariyi (kum, spina, dikilitaş, tribün basamakları, loca, başlangıç kapıları) gerçek perspektifle ekran dışı tuvale çizer:
// düz gölgeleme (3 tonlu toon), koyu kenar çizgisi, sepya paleti; PBR yok. Kalabalık, kümeler ve figürler bizim 2B kâğıt siluetlerimizdir:
// 3B konumları kameradan ekrana izdüşürülüp kolaj ressamıyla basılır (derinliğe göre ölçek, arkadan öne sıra). Kâğıt dokusu ressamın bitir()'inde gelir.
// Belirlenimci: kamera yalnız t'ye bağlı, rastgele yok (tohumlu rng). Plan kamerası 2B'de sabit tutulur (çift kamera olmasın).
'use strict';
const HIPO3B = (() => {
  let ren = null, sahne = null, kam = null, kenarlar = [], hazir = false;
  const SW = 1920, SH = 1080;
  const ton = v => { const m = KOLAJ.renk(v).match(/\d+/g).map(Number); return new THREE.Color(m[0] / 255, m[1] / 255, m[2] / 255); };
  // U çizgisi (yukarıdan, x-z düzlemi): düz kısım x0..xe, sağda yarım daire (merkez xe, yarıçap b+off); sol uç düz (başlangıç kapıları)
  const G = { x0: -230, xe: 150, b: 82 };
  function uNoktalar(off, n = 28) { const { x0, xe, b } = G, r = b + off, pts = [[x0 - off * .4, -r]];
    pts.push([xe, -r]); for (let i = 1; i < n; i++) { const a = -Math.PI / 2 + i / n * Math.PI; pts.push([xe + Math.cos(a) * r, Math.sin(a) * r]); } pts.push([xe, r]); pts.push([x0 - off * .4, r]); return pts; }
  const sekil = pts => { const s = new THREE.Shape(); s.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) s.lineTo(p[0], p[1]); s.closePath(); return s; };
  function malzeme(v) { const g = new Uint8Array([90, 170, 255]); const tx = new THREE.DataTexture(g, 3, 1, THREE.RedFormat); tx.needsUpdate = true; tx.minFilter = tx.magFilter = THREE.NearestFilter;
    return new THREE.MeshToonMaterial({ color: ton(v), gradientMap: tx }); }
  function ekle(geo, v, kenar = true) { const m = new THREE.Mesh(geo, malzeme(v)); m.castShadow = m.receiveShadow = true; sahne.add(m);
    if (kenar) { const e = new THREE.LineSegments(new THREE.EdgesGeometry(geo, 30), new THREE.LineBasicMaterial({ color: ton(.18) })); m.add(e); /* kenar gövdenin çocuğu: konum sonradan veriliyor */ kenarlar.push(e); } return m; }
  function kur() { if (hazir) return;
    const cv = makeCanvas(SW, SH); ren = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true, alpha: true });
    ren.setPixelRatio(1); ren.setSize(SW, SH, false); ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFShadowMap; ren.outputColorSpace = THREE.LinearSRGBColorSpace;   // renkler paletteki gibi (sRGB dönüşümü soluklaştırıyordu)
    sahne = new THREE.Scene(); kam = new THREE.PerspectiveCamera(32, SW / SH, 5, 3000);
    sahne.add(new THREE.AmbientLight(0xffffff, .55)); const gun = new THREE.DirectionalLight(0xfff1dc, 2.1); gun.position.set(-420, 300, -6);   // gölge spina boyunca düşer (dik gölge + set haç okunuyordu) gun.castShadow = true;
    gun.shadow.mapSize.set(2048, 2048); Object.assign(gun.shadow.camera, { left: -420, right: 420, top: 300, bottom: -300, near: 10, far: 1200 }); sahne.add(gun);
    // zemin (sayfa) ve kum
    const zemin = new THREE.Mesh(new THREE.PlaneGeometry(2400, 1600), malzeme(.42)); zemin.rotation.x = -Math.PI / 2; zemin.position.y = -.5; zemin.receiveShadow = true; sahne.add(zemin);
    const kum = ekle(new THREE.ShapeGeometry(sekil(uNoktalar(0))), .68, false); kum.rotation.x = Math.PI / 2; kum.position.y = .01; kum.scale.z = -1;
    // tribün basamakları: her basamak U halkası (dış − iç), dışa doğru yükselir; sol uçta açık (başlangıç kapıları ayrı)
    for (let k = 0; k < 9; k++) { const ic = 6 + k * 9, dis = ic + 9, h = 3 + k * 3.2; const s = sekil(uNoktalar(dis)); s.holes.push(new THREE.Path(uNoktalar(ic).map(p => new THREE.Vector2(p[0], p[1])).reverse()));
      const geo = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); const m = ekle(geo, k % 2 ? .4 : .48, false); m.rotation.x = -Math.PI / 2; m.children; m.scale.y = -1; }
    // başlangıç kapıları (carceres): sol uçta alçak kemerli blok
    { const g = new THREE.BoxGeometry(14, 16, 2 * (G.b + 90)); const m = ekle(g, .4); m.position.set(G.x0 - 46, 8, 0); }
    // dış duvar
    { const s = sekil(uNoktalar(100)); s.holes.push(new THREE.Path(uNoktalar(87).map(p => new THREE.Vector2(p[0], p[1])).reverse())); const m = ekle(new THREE.ExtrudeGeometry(s, { depth: 34, bevelEnabled: false }), .34, false); m.rotation.x = -Math.PI / 2; m.scale.y = -1; }
    // spina: alçak uzun set; üstünde ucta küt dikilitaş (taş tonu), ortada alçak oval havuz (dikey anıt değil)
    { const m = ekle(new THREE.BoxGeometry(250, 4, 10), .54); m.position.set(-35, 2, 0); }
    { const kaide = ekle(new THREE.BoxGeometry(9, 4, 9), .32); kaide.position.set(-140, 6, 0); const govde = ekle(new THREE.BoxGeometry(5, 22, 5), .36); govde.position.set(-140, 19, 0);
      const uc = ekle(new THREE.ConeGeometry(3.6, 2.4, 4), .4); uc.position.set(-140, 31.2, 0); uc.rotation.y = Math.PI / 4; }
    { const m = ekle(new THREE.CylinderGeometry(14, 14, 1.2, 28), .74, false); m.scale.z = .45; m.position.set(40, 4.6, 0); }
    // kathisma (imparator locası): arka tribünün ortasında, düz çatılı dolu taş blok (haç, hale yok)
    { const m = ekle(new THREE.BoxGeometry(34, 34, 20), .36); m.position.set(-20, 30, -(G.b + 62)); const c = ekle(new THREE.BoxGeometry(40, 4, 24), .28); c.position.set(-20, 49, -(G.b + 62)); }
    hazir = true; }
  // tribün oturma yerleri (3B): her basamağın üst kenarında, U boyunca; dağınık (tohumlu), loca çevresi boş
  let KOLTUK = null;
  function koltuklar() { if (KOLTUK) return KOLTUK; const r = rng(311), out = [];
    for (let k = 0; k < 9; k++) { const off = 6 + k * 9 + 4.5, h = 3 + k * 3.2, pts = uNoktalar(off, 40); let L = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); L += d; }
      let s = r() * 3; while (s < L) { let i = 0, a = s; while (i < seg.length - 1 && a > seg[i]) { a -= seg[i]; i++; } const u = a / seg[i], x = lerp(pts[i][0], pts[i + 1][0], u), z = lerp(pts[i][1], pts[i + 1][1], u);
        if (!(Math.abs(x + 20) < 26 && z < 0) && r() > .14) out.push({ x: x + (r() - .5) * 1.6, y: h, z: z + (r() - .5) * 1.2, s: .8 + r() * .45, t: r() }); s += 1.9 + r() * 1.6 + (r() < .08 ? 5 : 0); } }
    return (KOLTUK = out); }
  // kamera: {x,y,z} konum, {x,y,z} hedef (t'ye bağlı, belirlenimci)
  function kamera(pos, hedef) { kam.position.set(pos.x, pos.y, pos.z); kam.lookAt(hedef.x, hedef.y, hedef.z); kam.updateMatrixWorld(); kam.updateProjectionMatrix(); }
  const V = () => new THREE.Vector3();
  // 3B nokta → ekran (px) + ölçek (1 dünya birimi kaç px; derinliğe göre)
  function izd(x, y, z) { const v = V().set(x, y, z).project(kam), v2 = V().set(x, y + 1, z).project(kam); return { x: (v.x + 1) / 2 * SW, y: (1 - v.y) / 2 * SH, s: Math.abs((v2.y - v.y) / 2 * SH), d: v.z }; }
  // çiz: mimari katmanı ressamın o anki katmanının ton tuvaline basar (2B kamera sabit varsayılır)
  function bas(R, t, pos, hedef) { kur(); kamera(pos, hedef); ren.render(sahne, kam); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); const g = R.g(); g.save(); g.setTransform(RS, 0, 0, RS, 0, 0); g.drawImage(ren.domElement, 0, 0, SW, SH); g.restore(); }
  // kalabalık: koltukları izdüşür, arkadan öne 2B kâğıt baş-omuz siluetleri (dağınık, seyrek eğik kol); soluk: ton + sis
  function kalabalik(R, t, o = {}) { const r = rng(77), fig = []; for (const k of koltuklar()) { const p = izd(k.x, k.y, k.z); if (p.d > 1 || p.x < -40 || p.x > SW + 40 || p.y < -40 || p.y > SH + 60) continue;
      const s = p.s * 2.3 * k.s; if (s < 1.5) continue; fig.push({ d: p.d, F: kucukFigur(p.x, p.y, s, rng(Math.round(k.t * 1e6)), { bas: true, kol: .05 }) }); }
    fig.sort((a, b) => b.d - a.d); if (o.soluk) { for (const f of fig) R.ton(f.F.P, .4, 1, { kenar: false }); } else for (const f of fig) R.ton(f.F.P, o.v ?? .2, 1, { kenar: false }); }
  return { kur, bas, izd, kalabalik, G, uNoktalar };
})();

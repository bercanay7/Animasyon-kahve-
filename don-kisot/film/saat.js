// Filmin saati: ses/zamanla.py çıktısı (zaman.json). ZB(id) başı, ZS(id) sonu, ZK(id, söz, kaçıncı) kelimenin başı.
let ZM = null; const ZB = q => ZM.Z[q][0], ZS = q => ZM.Z[q][1], ZK = (q, s, n = 0) => { const w = ZM.W[q].filter(v => v[0].toLocaleLowerCase('tr').startsWith(s.toLocaleLowerCase('tr'))); if (!w[n]) throw new Error('söz yok: ' + q + ' ' + s); return w[n][1]; }, ZKs = (q, s, n = 0) => { const w = ZM.W[q].filter(v => v[0].toLocaleLowerCase('tr').startsWith(s.toLocaleLowerCase('tr'))); return w[n][2]; };
const _on = {}; const bir = (ad, f) => _on[ad] || (_on[ad] = f()); // bir kez hesapla
// konuşan ağız: o cümle söylenirken kelimelerle açılır
const agizK = (t, ...qs) => { for (const q of qs) for (const [, a, b] of ZM.W[q]) if (t >= a && t <= b) return .25 + .75 * Math.abs(Math.sin((t - a) * 15)) * Math.sin((t - a) / (b - a) * Math.PI); return 0; };
const kirpi = (t, v = 0, h = .31) => { const w = (t * h + v) % 1; return w > .965 ? Math.sin((w - .965) / .035 * Math.PI) : 0; };
const tepe = (t, a, b, c, d) => yum(ara(a, b, t)) * (1 - yum(ara(c, d, t))); // girer, durur, çıkar
const kamF = (R, t) => yumusakKamera(R, t);
const kam = (t, goz, hedef, fov, odak, odakGuc = .6) => ({ t, goz, hedef, fov, odak, odakGuc });

const SONRA = []; // kurulumdan sonra bir kez çizilenler

"""Gılgamış XI, kuş satırları (146–158): kırık kil tablet. Blender (bpy), Cycles, işlemci, saydam zemin.
Kare zamanın saf fonksiyonudur, yarım kalan dizi kaldığı yerden sürer.

/root/.venv-blender/bin/python -W ignore araclar/blender/tablet.py CIKTI/ --font Nabuninuaihsus.ttf [--is harita|son|maske|seri] [--kare 0,30,59]
Gerekli: scipy, pillow, fonttools (aynı venv'e pip ile). Font: github.com/eggrobin/nabu-ninua-ihsus, ttf dalı (OFL 1.1, Yeni Asur biçimleri).
Metin: K 3375 (eBL, Gilgameš SB XI, NinNA2a iii 37–47); satır bölünmesi VAT 11294'teki (AššNA1c) gibi her dize ayrı satırda.
"""
import sys, os, math, hashlib, argparse, time, json, shutil
import numpy as np
a = argparse.ArgumentParser(); a.add_argument('cikti'); a.add_argument('--font', required=True); a.add_argument('--is', dest='isi', default='son')
a.add_argument('--kare', default=''); a.add_argument('--fps', type=int, default=15); a.add_argument('--sure', type=float, default=4); a.add_argument('--dur', type=float, default=.6)
a.add_argument('--gen', type=int, default=0); a.add_argument('--ornek', type=int, default=0); a.add_argument('--res', type=int, default=133, help='yükseklik haritası, piksel/cm')
a.add_argument('--ad', default=''); a.add_argument('--is_parca', type=int, default=0)
A = a.parse_args(); os.makedirs(A.cikti, exist_ok=True)

# --- Metin: okuma -> işaret (OSL, github.com/oracc/osl) ---------------------------------------------------------
IS = dict(zip('u₂ še ṣi ma TU mušen maš šar il lik i tu ram man za zu ul pa aš₂ šum is sah ra SIM ŠIR₃ a re bi qa ru ša₂ MEŠ mur ik kal ah hi tar ri at ta qi₂ ni IM kun sur qin nu ina UGU ziq qur KUR muš KI MIN u₄ na ka di šu₂ ti da ba šu luh ši te bu e lim tu₄ am ir mah tal as 4 5 6 7'.split(),
              '𒌑 𒊺 𒍢 𒈠 𒌅 𒄷 𒈦 𒊬 𒅋 𒌨 𒄿 𒌅 𒉘 𒎙 𒍝 𒍪 𒌌 𒉺 𒀾 𒋳 𒄑 𒆤 𒊏 𒉆 𒂡 𒀀 𒊑 𒁉 𒋡 𒊒 𒃻 𒎌 𒄯 𒅅 𒆗 𒄴 𒄭 𒋻 𒊑 𒀜 𒋫 𒆠 𒉌 𒅎 𒆲 𒋩 𒆥 𒉡 𒀸 𒌋𒅗 𒍨 𒄥 𒆳 𒈲 𒆠 𒈫 𒌓 𒈾 𒅗 𒁲 𒋙 𒋾 𒁕 𒁀 𒋗 𒈛 𒅆 𒋼 𒁍 𒂊 𒅆 𒌈 𒄠 𒅕 𒈤 𒊑 𒊍 𒐉 𒐊 𒐋 𒐌'.split()))
# boşluk = kelime arası, tire = işaret arası; [sol sütun sonu, orta sütun]
SATIR = {146: ('ik-tal-da', '5-šu₂ 6-ša₂ KUR-u₂ ni-muš KI-MIN'), 147: ('ba-a-ti', '7-a u₄-ma i-na ka-ša₂-di'),
 148: ('na-šu', 'u₂-še-ṣi-ma TU-mušen u₂-maš-šar'), 149: ('ta i-ši', 'il-lik TU-mušen i-tu-ram-ma'), 150: ('ba-a-bi', 'man-za-zu ul i-pa-aš₂-šum-ma is-sah-ra'),
 151: ('še-e-šu₂', 'u₂-še-ṣi-ma SIM-mušen u₂-maš-ŠIR₃'), 152: ('ma-ri', 'il-lik SIM-mušen i-tu-ram-ma'), 153: ('lim-tu₄', 'man-za-zu ul i-pa-aš₂-šum-ma is-sah-ra'),
 154: ('am-ma', 'u₂-še-ṣi-ma a-re-bi u₂-maš-ŠIR₃'), 155: ('mah-ri', 'il-lik a-re-bi-ma qa-ru-ra ša₂ a-MEŠ i-mur-ma'), 156: ('a-tu₄', 'ik-kal i-ša₂-ah-hi i-tar-ri ul is-sah-ra'),
 157: ('as-sah', 'u₂-še-ṣi-ma a-na 4 IM-MEŠ at-ta-qi₂ ni-qa-a'), 158: ('šar-di', 'aš₂-kun sur-qin-nu ina UGU ziq-qur')}
ISARET = [('148_guvercin', 148, 'mušen'), ('149_guvercin', 149, 'mušen'), ('151_kirlangic', 151, 'mušen'), ('152_kirlangic', 152, 'mušen'), ('154_kuzgun', 154, 'a-re-bi'), ('155_kuzgun', 155, 'a-re-bi')]

# --- Yükseklik haritası (cm) ---------------------------------------------------------------------------------------
W, H, R = 13.4, 14.2, A.res; NX, NY = int(W*R), int(H*R); KAL = 2.3      # y aşağı doğru satır sırası
X0, X1, Y0, SY = 2.62, 12.55, .62, 1.005                                    # orta sütunun sol/sağ kenarı, ilk satır üstü, satır aralığı
def gurultu(boy, tohum, okt=4, dus=.5):
    from scipy.ndimage import zoom
    r = np.random.RandomState(tohum); t = np.zeros((NY, NX), np.float32); g = 1.; top = 0
    for _ in range(okt):
        n = r.rand(int(H/boy)+4, int(W/boy)+4).astype(np.float32); k = zoom(n, max(1, int(math.ceil(boy*R))), order=3 if boy*R > 3 else 1)
        oy, ox = r.randint(0, max(1, k.shape[0]-NY)), r.randint(0, max(1, k.shape[1]-NX)); t += g*(k[oy:oy+NY, ox:ox+NX]-.5); top += g; g *= dus; boy /= 2
        if boy*R < 1.5: break
    return t/top*2                                                            # kabaca -1..1
def yum(x, a, b): x = np.clip((x-a)/(b-a), 0, 1); return x*x*(3-2*x)
def harita():
    from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf, rotate
    from PIL import Image, ImageDraw, ImageFont
    yy, xx = np.mgrid[0:NY, 0:NX].astype(np.float32)/R
    # dış çizgi: sol, üst, alt kırık; sağ kenar tabletin özgün, yuvarlak kenarı
    kir = [(1.5,2.6),(2.2,1.2),(3.4,.9),(5.2,.25),(7.6,.5),(9.2,.3),(10.2,1.1),(11.5,1.5),(12.1,2.75),(14,3.5),(14,11.4),(12.7,12.0),(12.0,13.0),(10.2,13.2),(8.8,13.95),(6.4,13.35),(4.8,13.7),(3.9,12.6),(2.6,12.0),(2.2,10.5),(1.0,9.5),(.9,8.1),(.3,6.9),(.6,5.0),(.35,3.9),(1.1,3.3)]
    im = Image.new('L', (NX, NY)); ImageDraw.Draw(im).polygon([(x*R, y*R) for x, y in kir], fill=255); m = np.asarray(im) > 0
    sd = (edt(m)-edt(~m)).astype(np.float32)/R; dk = sd+.24*gurultu(1.5, 1, 6, .62)                     # kırığa uzaklık
    ds = (13.05-.16*((yy-7.1)/6)**2+.03*gurultu(3, 2, 2))-xx                                             # özgün sağ kenara uzaklık
    ic = np.minimum(dk, ds) > 0
    z = -.012*((xx-7)**2)*.35-.006*(yy-7)**2*.5 + .035*gurultu(3.5, 3, 3)                                 # hafif bombeli, elle düzlenmiş yüz
    r = .95; t = np.clip(r-ds, 0, r); z -= r-np.sqrt(np.maximum(r*r-t*t, 0))
    # işaretler
    F = 2; font = ImageFont.truetype(A.font, 400); rs = np.random.RandomState(11); mask = np.zeros((NY, NX), np.float32); et = np.zeros((NY, NX), np.uint8); kutu = {}
    olc = .118*R*F/400*7.0                                                                            # font 400px -> harita ölçeği
    def glif(s):
        x0, y0, x1, y1 = font.getbbox(s); g = Image.new('L', (x1-x0+40, 640)); ImageDraw.Draw(g).text((20-x0, 60), s, font=font, fill=255); return g, x1-x0
    taban = 60+font.getmetrics()[0]
    def yaz(met, xa, xb, sira, sagdan=False):
        kel = [k.split('-') for k in met.split(' ')]; par = [(glif(IS[s]), s, i == len(k)-1) for k in kel for i, s in enumerate(k)]
        gen = [p[0][1]*olc/F/R for p in par]; ara = [(.13 if p[2] else .035) for p in par][:-1]; top = sum(gen)+sum(ara)
        if sagdan: sx, ek, x = 1., 0, xb-top
        else: sx = min(1, (xb-xa)/top); ek = max(0, (xb-xa-top)/max(1, len(ara))); ek = min(ek, .30); x = xa
        yer = []
        for n, ((g, gw), s, son) in enumerate(par):
            q = olc*rs.uniform(.96, 1.05); w2, h2 = int(g.width*q*sx), int(g.height*q); k = g.resize((w2, h2), Image.LANCZOS).rotate(rs.uniform(-2.2, 2.2), Image.BICUBIC)
            k = np.asarray(k, np.float32)/255; px = int((x-20*q*sx/F/R)*R*F)+rs.randint(-2, 3); py = int((Y0+sira*SY+.855)*R*F-taban*q)+rs.randint(-5, 6)+int(6*math.sin(x*.9+sira))
            yer.append((s, px, py, k)); x += gen[n]*sx+((ara[n]*sx+ek) if n < len(ara) else 0)
        return yer
    buyuk = np.zeros((NY*F, NX*F), np.float32); hepsi = []
    for i, (no, (sol, ort)) in enumerate(SATIR.items()):
        for sut, y in (('sol', yaz(sol, 0, X0-.34, i, True)), ('orta', yaz(ort, X0+.14, X1-.05, i))):
            for s, px, py, k in y:
                y0, x0 = max(py, 0), max(px, 0); y1, x1 = min(py+k.shape[0], NY*F), min(px+k.shape[1], NX*F)
                if y1 <= y0 or x1 <= x0: continue
                p = k[y0-py:y1-py, x0-px:x1-px]; buyuk[y0:y1, x0:x1] = np.maximum(buyuk[y0:y1, x0:x1], p); hepsi.append((no, sut, s, y0, x0, p))
    ink = buyuk > .30; d = edt(ink).astype(np.float32)/(R*F)                                             # V kesit: derinlik kenara uzaklıkla artar
    yon = np.minimum(d*1.2, .095); d1 = gf(yon, 1.7)[:NY*F, :NX*F].reshape(NY, F, NX, F).mean((1, 3))
    asinma = np.clip(1.0+.75*gurultu(2.0, 5, 3), .42, 1.18)*(.35+.65*yum(dk, .05, .55))*(.55+.45*yum(ds, .1, .7)); oyuk = d1*asinma
    kenar = gf((d1 > .004).astype(np.float32), .035*R); dudak = np.clip(kenar*(1-kenar)*4, 0, 1)*(d1 < .004)*.010   # bastırınca itilen kil
    z += dudak-oyuk
    # çizgiler: çift sütun çizgisi ve satır kılavuzları
    for xc in (X0-.17, X0-.02): xk = xc+.035*np.sin(yy*.55+xc)+.012*gurultu(2, 6, 2); z -= .030*np.exp(-((xx-xk)/.020)**2)*np.clip(1+.5*gurultu(1, 7, 2), .3, 1.2)
    for i in range(len(SATIR)+1): yk = Y0+i*SY-.045+.022*np.sin(xx*.6+i*1.7)+.012*gurultu(2.5, 8, 2); z -= .009*np.exp(-((yy-yk)/.016)**2)*np.clip(.8+1.1*gurultu(1.6, 9+i, 2), 0, 1.3)*(xx > X0)
    # yüzeyden kalkmış pullar: (x, y, yarıçap, derinlik)
    kop = np.zeros_like(z); n1, n2 = gurultu(.9, 21, 5, .6), gurultu(.35, 22, 4, .6)
    for x, y, q, de in [(11.9,2.75,.62,.13),(1.7,6.2,.55,.10),(12.35,8.9,.42,.12),(9.35,12.35,.62,.12),(3.3,1.55,.50,.10),(12.3,11.3,.6,.15),(6.0,12.75,.45,.09),(2.0,10.4,.42,.10)]:
        u = q-np.hypot((xx-x)*.9, yy-y)+.42*q*n1*1.6; kop = np.maximum(kop, de*(.55*yum(u, 0, .03)+.45*yum(u, .02, .35))*(1+.35*n2))
    z = np.where(kop > .01, np.minimum(z, z*.25-kop+.045*n2+.03*n1), z)
    # kırık yüz
    g = np.clip(.42+.34*gurultu(1.8, 31, 3), .14, .95); u = np.clip(g-dk, 0, None); dus = u/g
    kirik = yum(u, 0, .035); z -= kirik*(.03+(KAL*.52)*dus**1.25)+kirik*.07*np.abs(gurultu(.9, 32, 3, .5))*np.minimum(1, u*6)
    # tek kılcal çatlak
    xc = 7.55+.55*np.sin(yy*.42+.4)+.30*gurultu(1.6, 41, 5, .6); c = np.exp(-((xx-xc)/(.004+.011*np.clip(.55+.9*gurultu(.9, 42, 3), 0, 1)*yum(yy, 7.4, 11)))**2)*yum(yy, 7.5, 8.6); z -= .06*c
    iz = gurultu(.22, 54, 3, .6)[:, ::1]; iz = gf(iz, (1.2, 26)); z += .0048*gurultu(.075, 51, 3, .8)+.008*gurultu(.4, 52, 3)+.008*iz*yum(gurultu(3, 55, 2), -.2, .4)                                          # kil tanesi
    cuk = gurultu(.12, 53, 2, .5); z -= .030*yum(cuk, .80, 1.0)*(d1 < .003)                               # küçük gözenek
    # renk (doğrusal)
    b = np.array([.375, .262, .160], np.float32); koyu = np.array([.215, .130, .070], np.float32); acik = np.array([.50, .365, .225], np.float32); taze = np.array([.350, .232, .135], np.float32)
    v = gurultu(3.2, 61, 5, .55); v2 = gurultu(.5, 62, 4, .6); C = np.repeat(b[None, None], NY, 0).repeat(NX, 1)
    def kat(C, r, f): f = np.clip(f, 0, 1)[..., None]; return C*(1-f)+r*f
    C = kat(C, koyu, .72*yum(v, -.05, .45)); C = kat(C, acik, .50*yum(-v, 0, .5)+.18*yum(v2, .1, .5)); C = kat(C, taze*(1+.28*v2[..., None]), .8*np.maximum(kirik, kop > .02))
    C = kat(C, koyu*.62, .62*yum(oyuk, .012, .055)+.6*c); C = kat(C, np.array([.60, .50, .37], np.float32), .34*yum(gurultu(.10, 63, 3, .7)+.45*v, .52, .80))    # oyukta toz/kir, tuz lekesi
    C = np.clip(C*(1+.10*gurultu(.05, 64, 2))[..., None], .01, .9)
    # maske kimlikleri
    def kelime(no, hed):
        dz = [h for h in hepsi if h[0] == no and h[1] == 'orta']; q = hed.split('-')
        for i in range(len(dz)-len(q)+1):
            if [h[2] for h in dz[i:i+len(q)]] == q: return dz[i:i+len(q)]
    for n, (ad, no, hed) in enumerate(ISARET, 1):
        for _, _, _, y0, x0, p in kelime(no, hed):
            yy1, xx1 = np.nonzero(p > .30); et[np.minimum((y0+yy1)//F, NY-1), np.minimum((x0+xx1)//F, NX-1)] = n
    C = np.dstack([C, np.clip(np.maximum(kirik, .5*(kop > .02)), 0, 1)])                                 # alfa: kırık yüz
    return z.astype(np.float32), ic, C.astype(np.float32), et
# harita sonu
ara = os.path.join(A.cikti, 'ara'); os.makedirs(ara, exist_ok=True); kod = open(__file__, encoding='utf8').read(); kod = hashlib.md5(kod[kod.index('# --- Metin'):kod.index('# harita sonu')].encode()).hexdigest()[:8]; onb = f'{ara}/harita_{R}_{kod}.npz'
if os.path.exists(onb): q = np.load(onb); z, ic, C, et = q['z'], q['ic'], q['C'], q['et']
else: t0 = time.time(); z, ic, C, et = harita(); np.savez(onb, z=z, ic=ic, C=C, et=et); print(f'harita {time.time()-t0:.0f} sn', flush=True)
if A.isi == 'harita':
    from PIL import Image
    gy, gx = np.gradient(z*R); n = np.clip(.55+(-gx*.75-gy*.75)*-.5, 0, 1); im = (np.clip(C[..., :3], 0, 1)**(1/2.2)*n[..., None]*1.3*ic[..., None]).clip(0, 1); im[et > 0] = im[et > 0]*.5+np.array([.5, .2, 0]); Image.fromarray((im*255).astype(np.uint8)).save(f'{A.cikti}/ara/harita.png'); sys.exit()

# --- Sahne ------------------------------------------------------------------------------------------------------------
import bpy, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
kok = bpy.data.objects.new('kok', None); S.collection.objects.link(kok)
def agac(ad, z, ic, adim, renk=None, et=None, ters=False):
    z, ic = z[::adim, ::adim], ic[::adim, ::adim]; h, w = z.shape; no = np.full((h, w), -1, np.int64); q = ic[:-1, :-1] & ic[1:, :-1] & ic[:-1, 1:] & ic[1:, 1:]
    kul = np.zeros((h, w), bool); kul[:-1, :-1] |= q; kul[1:, :-1] |= q; kul[:-1, 1:] |= q; kul[1:, 1:] |= q; no[kul] = np.arange(kul.sum())
    iy, ix = np.nonzero(kul); co = np.empty((len(iy), 3), np.float32); co[:, 0] = ix*adim/R-6.75; co[:, 2] = 7.05-iy*adim/R; co[:, 1] = -(z[kul]+KAL*.5)         # yüz -Y'ye bakar
    if ters: co[:, 1] *= -1
    qy, qx = np.nonzero(q); f = np.stack([no[qy, qx], no[qy+1, qx], no[qy+1, qx+1], no[qy, qx+1]], 1); f = f[:, ::-1] if ters else f
    me = bpy.data.meshes.new(ad); me.vertices.add(len(co)); me.vertices.foreach_set('co', co.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel().astype(np.int32))
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 4, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); me.update(calc_edges=True)
    if renk is not None: c = np.ones((len(iy), 4), np.float32); c[:, :renk.shape[2]] = renk[::adim, ::adim][kul]; me.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', c.ravel())
    if et is not None: me.attributes.new('et', 'FLOAT', 'POINT').data.foreach_set('value', et[::adim, ::adim][kul].astype(np.float32))
    o = bpy.data.objects.new(ad, me); S.collection.objects.link(o); o.parent = kok
    if ad == 'on': ETEK.append((co, f))
    return o
ETEK = []
def etek():                                                                 # ön yüzün kenarını geriye uzatan duvar: ön ve arka ağın arasındaki boşluğu kapatır
    co, f = ETEK.pop(); say = np.bincount(f.ravel(), minlength=len(co)); f = f[(say[f] < 4).any(1)]; e = np.concatenate([f[:, [i, (i+1) % 4]] for i in range(4)]); k = np.sort(e, 1); k = k[:, 0]*len(co)+k[:, 1]
    _, il, sy = np.unique(k, return_index=True, return_counts=True); e = e[il[sy == 1]]; v, inv = np.unique(e, return_inverse=True); inv = inv.reshape(e.shape); n = len(v); p = co[v]; A3 = [p]; q = p.copy(); kom = np.maximum(np.bincount(inv.ravel(), minlength=n), 1)[:, None]
    for d in (.05, .18, .32, .46):                                                                       # halkalar ızgara basamağından kurtulup yumuşar, hafif içe kapanır
        for _ in range(14): t = np.zeros_like(q); np.add.at(t, inv[:, 0], q[inv[:, 1]]); np.add.at(t, inv[:, 1], q[inv[:, 0]]); q = .5*q+.5*t/kom
        A3.append((q+np.array([0, d, 0], np.float32))*np.array([1-.02*d, 1, 1-.02*d], np.float32))
    fs = np.concatenate([np.stack([inv[:, 1]+j*n, inv[:, 0]+j*n, inv[:, 0]+(j+1)*n, inv[:, 1]+(j+1)*n], 1) for j in range(4)]); me = bpy.data.meshes.new('etek'); me.from_pydata(np.concatenate(A3).tolist(), [], fs.tolist()); me.polygons.foreach_set('use_smooth', [True]*len(fs))
    c = np.tile(np.array([.36, .238, .138, 1], np.float32), (5*n, 1)); me.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', c.ravel()); o = bpy.data.objects.new('etek', me); S.collection.objects.link(o); o.parent = kok; return o
on = agac('on', z, ic, 1, C, et)
from scipy.ndimage import distance_transform_edt as edt
dd = np.minimum(edt(ic[::4, ::4])*4/R, 1.6); arka = np.repeat(np.repeat(-KAL*.5-.02+1.15*np.sqrt(np.maximum(1-(1-dd/1.6)**2, 0)), 4, 0), 4, 1)[:NY, :NX]
ica = np.repeat(np.repeat(dd > .10, 4, 0), 4, 1)[:NY, :NX]                                               # seyrek arka ağ ön yüzün kenarından taşmasın
ark = agac('arka', arka.astype(np.float32), ica, 4, np.full((NY, NX, 4), [.36, .238, .138, 1], np.float32), None, True)

m = bpy.data.materials.new('kil'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; L = nt.links.new
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'renk'; L(at.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .93; b.inputs['Specular IOR Level'].default_value = .18
if 'Diffuse Roughness' in b.inputs: b.inputs['Diffuse Roughness'].default_value = .8
tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 26; n.inputs['Detail'].default_value = 5; n.inputs['Roughness'].default_value = .7; L(tc.outputs['Object'], n.inputs['Vector'])
bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .55; bu.inputs['Distance'].default_value = .012; L(n.outputs['Fac'], bu.inputs['Height']); 
kn = nt.nodes.new('ShaderNodeTexNoise'); kn.inputs['Scale'].default_value = 3.2; kn.inputs['Detail'].default_value = 7; kn.inputs['Roughness'].default_value = .62; L(tc.outputs['Object'], kn.inputs['Vector'])   # kırık yüz: üç boyutlu pürüz
kb = nt.nodes.new('ShaderNodeBump'); kb.inputs['Distance'].default_value = .30; L(at.outputs['Alpha'], kb.inputs['Strength']); L(kn.outputs['Fac'], kb.inputs['Height']); L(bu.outputs['Normal'], kb.inputs['Normal']); L(kb.outputs['Normal'], b.inputs['Normal'])
et_ = etek(); on.data.materials.append(m); ark.data.materials.append(m); et_.data.materials.append(m)

def isik(ad, boy, renk): l = bpy.data.lights.new(ad, 'AREA'); l.size = boy; l.color = renk; o = bpy.data.objects.new(ad, l); S.collection.objects.link(o); return o
def koy(o, az, yuk, uz, guc):                                             # az: yüzün düzleminde yön (0 sağ, 90 üst), yuk: yüzeyden yükseklik açısı
    a, e = math.radians(az), math.radians(yuk); p = mathutils.Vector((uz*math.cos(e)*math.cos(a), -uz*math.sin(e), uz*math.cos(e)*math.sin(a))); o.location = p; o.data.energy = guc
    o.rotation_euler = (-p).to_track_quat('-Z', 'Y').to_euler()
ANA, DOL, ARK = isik('ana', 3.4, (1, .89, .76)), isik('dolgu', 26, (.80, .88, 1)), isik('arka', 9, (1, .80, .62))
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (.044, .047, .055, 1)
kam = bpy.data.cameras.new('k'); K = bpy.data.objects.new('k', kam); S.collection.objects.link(K); S.camera = K; kam.lens = 102; kam.sensor_width = 36; K.location = (0, -42, 0); K.rotation_euler = (math.pi/2, 0, 0); kam.clip_end = 200
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02; cy.seed = 7; cy.max_bounces = 4; cy.use_denoising = True
S.render.film_transparent = True; S.render.use_persistent_data = True; I = S.render.image_settings; I.file_format = 'PNG'; I.color_mode = 'RGBA'; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .26

def e5(x): x = min(max(x, 0), 1); return x*x*x*(x*(6*x-15)+10)
def kur(t):
    s = min(1, t/(A.sure-A.dur)); d = (e5(.18+.82*s)-e5(.18))/(1-e5(.18))                              # harekete hızlı girer, yumuşak durur
    kok.rotation_euler = (math.radians(-20*(1-d)-2.0), math.radians(9*(1-d)-1.2), math.radians(64*(1-d)+3.0)); kok.location = (.25*(1-d), 0, .12-.10*(1-d))
    koy(ANA, 146, 13+6*d, 26, 16500); koy(DOL, -40, 55, 34, 1650); koy(ARK, 60, -18, 26, 2600)
def boyut(gen): S.render.resolution_x = gen; S.render.resolution_y = int(round(gen*1.07/2)*2); S.render.resolution_percentage = 100
def al(yol, ornek): cy.samples = ornek; S.render.filepath = os.path.abspath(yol); t0 = time.time(); bpy.ops.render.render(write_still=True); print(f'{os.path.basename(yol)} {time.time()-t0:.1f} sn', flush=True)
SON = A.sure
if A.isi == 'son':
    boyut(A.gen or 1600); kur(SON if not A.kare else int(A.kare)/A.fps); al(f'{A.cikti}/{A.ad or "son"}.png', A.ornek or 96)
elif A.isi == 'seri':
    os.makedirs(f'{A.cikti}/seri', exist_ok=True); boyut(A.gen or 800)
    for k in ([int(x) for x in A.kare.split(',')] if A.kare else range(int(round(A.sure*A.fps)))):
        y = f'{A.cikti}/seri/{k:03d}.png'
        if os.path.exists(y) and not A.kare: continue
        d0 = int(math.ceil((A.sure-A.dur)*A.fps-1e-6)); y0 = f'{A.cikti}/seri/{d0:03d}.png'                 # duruş: tek kare, kopyası
        if k > d0 and os.path.exists(y0) and not A.kare: shutil.copy(y0, y); continue
        kur(k/A.fps); al(y, A.ornek or 48)
elif A.isi == 'maske':                                                          # son.png ile bire bir: işaret başına beyaz + alfa PNG, ayrıca kuslar.json
    from PIL import Image
    os.makedirs(f'{A.cikti}/maske', exist_ok=True); h, w = et.shape; q = ic[:-1, :-1] & ic[1:, :-1] & ic[:-1, 1:] & ic[1:, 1:]; kul = np.zeros((h, w), bool)
    kul[:-1, :-1] |= q; kul[1:, :-1] |= q; kul[:-1, 1:] |= q; kul[1:, 1:] |= q; e = et[kul]; vn = np.empty(len(e)*3, np.float32); on.data.vertices.foreach_get('co', vn); vn = vn.reshape(-1, 3)
    gs = A.gen or 1600; boyut(gs); GB = (S.render.resolution_x, S.render.resolution_y); boyut(800); SB = (S.render.resolution_x, S.render.resolution_y); n_kare = int(round(A.sure*A.fps))
    def izdus(t, p, B):                                                         # kameraya izdüşüm, piksel kutusu [x, y, gen, yuk]
        S.render.resolution_x, S.render.resolution_y = B; kur(t); bpy.context.view_layer.update(); M = np.array(K.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=B[0], y=B[1]) @ K.matrix_world.inverted() @ on.matrix_world)
        c = np.c_[p, np.ones(len(p))]@M.T; x = (c[:, 0]/c[:, 3]*.5+.5)*B[0]; y = (.5-c[:, 1]/c[:, 3]*.5)*B[1]; return [round(float(v), 1) for v in (x.min(), y.min(), x.max()-x.min(), y.max()-y.min())]
    J = {'son_png': GB, 'seri_png': SB, 'fps': A.fps, 'kare_sayisi': n_kare, 'duragan_ilk_kare': int(math.ceil((A.sure-A.dur)*A.fps-1e-6)), 'kutu': '[x, y, genişlik, yükseklik] piksel, sol üstten', 'isaretler': []}
    for n, (ad, no, hed) in enumerate(ISARET, 1):
        p = vn[e == n]; J['isaretler'].append({'ad': ad, 'satir': no, 'isaret': ''.join(IS[x] for x in hed.split('-')), 'okuma': hed, 'maske': f'maske/{ad}.png', 'son': izdus(SON, p, GB), 'seri': [izdus(k/A.fps, p, SB) for k in range(n_kare)]})
    json.dump(J, open(f'{A.cikti}/kuslar.json', 'w'), ensure_ascii=False, indent=1)
    mm = bpy.data.materials.new('maske'); mm.use_nodes = True; T = mm.node_tree; T.nodes.clear(); em, ou, at2 = T.nodes.new('ShaderNodeEmission'), T.nodes.new('ShaderNodeOutputMaterial'), T.nodes.new('ShaderNodeAttribute')
    at2.attribute_name = 'mk'; T.links.new(at2.outputs['Fac'], em.inputs['Strength']); T.links.new(em.outputs['Emission'], ou.inputs['Surface']); on.data.materials[0] = mm; ark.data.materials[0] = mm; et_.data.materials[0] = mm
    mk = on.data.attributes.new('mk', 'FLOAT', 'POINT'); cy.use_denoising = False; cy.max_bounces = 0; S.view_settings.exposure = 0; S.view_settings.view_transform = 'Raw'; S.view_settings.look = 'None'; S.render.image_settings.color_depth = '8'; boyut(gs); kur(SON)
    for n, (ad, _, _) in enumerate(ISARET, 1):
        on.data.attributes['mk'].data.foreach_set('value', (e == n).astype(np.float32)); on.data.update(); y = f'{A.cikti}/maske/{ad}.png'; al(y, 24)
        k = np.asarray(Image.open(y).convert('RGBA')); o = np.full_like(k, 255); o[..., 3] = np.where(k[..., 0] > 6, k[..., 0], 0); Image.fromarray(o).save(y)

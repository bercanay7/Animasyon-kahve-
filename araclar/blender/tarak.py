"""İzanaki'nin tarağı: Kofun dönemi tipi dik tarak (tategushi: U bükülmüş bambu çıtalar, iple bağlı, laklı baş). Kenar dişi kopar, ucu tutuşur.
Blender (bpy), Cycles, saydam zemin. Kare zamanın saf fonksiyonu, dizi kaldığı yerden sürer.
/root/.venv-blender/bin/python -W ignore araclar/blender/tarak.py CIKTI/ [--kare 0,20,37] [--gen 700] [--ornek 48]
Alev ayrı geçişte siyah üstüne çizilir, sonra alfaya çevrilip bindirilir (saydam filmde yayılan hacmin alfası olmaz).
"""
import bpy, sys, os, math, argparse, time, mathutils
import numpy as np
a = argparse.ArgumentParser(); a.add_argument('cikti'); a.add_argument('--kare', default=''); a.add_argument('--fps', type=int, default=15); a.add_argument('--sure', type=float, default=2.8)
a.add_argument('--gen', type=int, default=700); a.add_argument('--ornek', type=int, default=48); a.add_argument('--klasor', default='seri'); A = a.parse_args(); os.makedirs(f'{A.cikti}/{A.klasor}', exist_ok=True)
N, ADIM, BOY = 6, .40, 7.6; KIR = 2.15; T_KOP, T_YAN = .60, 1.15                       # iç içe U sayısı, diş aralığı (cm), diş boyu, kırılma yüksekliği, olay anları (sn)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
kok = bpy.data.objects.new('kok', None); S.collection.objects.link(kok); rs = np.random.RandomState(5)

def cita(ad, yol, en, der, mat, ucler=(True, True), kirik=(False, False), ton=.5):       # yol: (n,3); en/der: düzlem içi ve derinlik yarı ölçüleri, noktaya göre
    yol = np.asarray(yol, float); n = len(yol); tg = np.gradient(yol, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; dz = np.array([0, 1., 0]); yan = np.cross(tg, dz); K = 20
    ang = np.linspace(0, 2*math.pi, K, endpoint=False)+math.pi/K; c, s = np.cos(ang), np.sin(ang); kx = np.sign(c)*np.abs(c)**.45; ky = np.sign(s)*np.abs(s)**.45       # yuvarlatılmış dikdörtgen
    r = np.random.RandomState(abs(hash(ad)) % 9999 if False else sum(map(ord, ad))); V = []
    for i in range(n):
        h = yol[i][None]+yan[i][None]*(kx*en[i])[:, None]+dz[None]*(ky*der[i])[:, None]
        for uc, k in ((0, kirik[0]), (n-1, kirik[1])):
            if k and i == uc: h = h+tg[i][None]*(r.uniform(-.05, .20, K)*(1 if uc else -1))[:, None]
        V.append(h)
    V = np.concatenate(V); F = [(i*K+k, i*K+(k+1) % K, (i+1)*K+(k+1) % K, (i+1)*K+k) for i in range(n-1) for k in range(K)]; F += [tuple(range(K))[::-1], tuple((n-1)*K+k for k in range(K))]
    me = bpy.data.meshes.new(ad); me.from_pydata(V.tolist(), [], F); me.polygons.foreach_set('use_smooth', [True]*(len(F)-2)+[False]*2); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(yol, axis=0), axis=1))]
    at = me.attributes.new('lif', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', np.stack([np.repeat(L, K), np.tile(kx*.15, n)+ton*40, np.tile(ky*.22, n)], 1).ravel().astype(np.float32))
    me.attributes.new('ton', 'FLOAT', 'POINT').data.foreach_set('value', np.full(len(V), ton, np.float32)); me.materials.append(mat)
    o = bpy.data.objects.new(ad, me); S.collection.objects.link(o); o.parent = kok; return o

def bambu(ad, isi=False):
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; Y = nt.nodes.new; L = nt.links.new
    at = Y('ShaderNodeAttribute'); at.attribute_name = 'lif'; mp = Y('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.35, 16, 16); L(at.outputs['Vector'], mp.inputs['Vector'])
    n = Y('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 7; n.inputs['Roughness'].default_value = .65; L(mp.outputs['Vector'], n.inputs['Vector'])
    r = Y('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .30, (.085, .036, .014, 1); e[1].position, e[1].color = .72, (.36, .185, .075, 1); L(n.outputs['Fac'], r.inputs['Fac'])
    t = Y('ShaderNodeAttribute'); t.attribute_name = 'ton'; hs = Y('ShaderNodeHueSaturation'); mr = Y('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .62; mr.inputs['To Max'].default_value = 1.35; L(t.outputs['Fac'], mr.inputs['Value']); L(mr.outputs['Result'], hs.inputs['Value']); L(r.outputs['Color'], hs.inputs['Color'])
    tc = Y('ShaderNodeTexCoord'); sx = Y('ShaderNodeSeparateXYZ'); g = Y('ShaderNodeNewGeometry')
    lk = Y('ShaderNodeAttribute'); lk.attribute_name = 'lak'; pz = Y('ShaderNodeTexNoise'); pz.inputs['Scale'].default_value = 4.5; pz.inputs['Detail'].default_value = 10; pz.inputs['Roughness'].default_value = .7; L(tc.outputs['Object'], pz.inputs['Vector'])   # laklı baş, yer yer dökülmüş
    k = Y('ShaderNodeMath'); k.operation = 'MULTIPLY'; k2 = Y('ShaderNodeMapRange'); k2.inputs['From Min'].default_value = .70; k2.inputs['From Max'].default_value = .60; L(pz.outputs['Fac'], k2.inputs['Value']); L(k2.outputs['Result'], k.inputs[0]); L(lk.outputs['Fac'], k.inputs[1])
    mx = Y('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (.030, .009, .006, 1); L(hs.outputs['Color'], mx.inputs['A']); L(k.outputs['Value'], mx.inputs['Factor']); L(mx.outputs['Result'], b.inputs['Base Color'])
    pr = Y('ShaderNodeMapRange'); pr.inputs['To Min'].default_value = .62; pr.inputs['To Max'].default_value = .30; L(k.outputs['Value'], pr.inputs['Value']); L(pr.outputs['Result'], b.inputs['Roughness'])
    bu = Y('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .02; L(n.outputs['Fac'], bu.inputs['Height']); L(bu.outputs['Normal'], b.inputs['Normal'])
    if isi:                                                                               # yanan uç: kömür ve kor, 'kor' özniteliği uçta 1
        kr = Y('ShaderNodeAttribute'); kr.attribute_name = 'kor'; yv = Y('ShaderNodeValue'); yv.name = 'yanma'; c = Y('ShaderNodeMath'); c.operation = 'MULTIPLY'; L(kr.outputs['Fac'], c.inputs[0]); L(yv.outputs['Value'], c.inputs[1])
        m2 = Y('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.inputs['B'].default_value = (.008, .006, .005, 1); L(c.outputs['Value'], m2.inputs['Factor']); L(mx.outputs['Result'], m2.inputs['A']); L(m2.outputs['Result'], b.inputs['Base Color'])
        kn = Y('ShaderNodeTexNoise'); kn.inputs['Scale'].default_value = 9; L(tc.outputs['Object'], kn.inputs['Vector']); kq = Y('ShaderNodeMapRange'); kq.inputs['From Min'].default_value = .5; kq.inputs['From Max'].default_value = .7; kq.inputs['To Max'].default_value = 4.5; L(kn.outputs['Fac'], kq.inputs['Value'])
        em = Y('ShaderNodeMath'); em.operation = 'MULTIPLY'; L(c.outputs['Value'], em.inputs[0]); L(kq.outputs['Result'], em.inputs[1]); b.inputs['Emission Color'].default_value = (1, .11, .008, 1); L(em.outputs['Value'], b.inputs['Emission Strength'])
    return m
M, MY = bambu('bambu'), bambu('bambu_yanan', True)
def oznit(o, ad, f): v = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', v); o.data.attributes.new(ad, 'FLOAT', 'POINT').data.foreach_set('value', np.clip(f(v.reshape(-1, 3)), 0, 1).astype(np.float32))
def lakla(o): oznit(o, 'lak', lambda v: (1.62-v[:, 2]+.12*np.sin(v[:, 0]*5))/.12)
kopuk = None
for i in range(N):
    x = ADIM*(i+.5); u = BOY+rs.uniform(-.12, .12)-.05*i; u2 = BOY+rs.uniform(-.12, .12)-.05*i; eg = rs.uniform(-.035, .035, 2)
    sol = [(-x-eg[0]*(z/BOY)**2*2, 0, z) for z in np.linspace(u, 0, 90)]; yay = [(-x*math.cos(t), 0, -x*1.02*math.sin(t)) for t in np.linspace(0, math.pi, 60)[1:-1]]; sag = [(x+eg[1]*(z/BOY)**2*2, 0, z) for z in np.linspace(0, u2, 90)]
    def olc(y, kes=False):
        z = np.array(y)[:, 2]; k = np.clip((BOY-z)/3.6, 0, 1)**.6; bas = np.clip((1.9-z)/.7, 0, 1); e = (.115+.055*bas)*(.30+.70*k); return e, .20*(.45+.55*k)
    if i < N-1: y = sol+yay+sag; e, d = olc(y); o = cita(f'u{i}', y, e, d, M, ton=rs.rand()); lakla(o)
    else:                                                                                 # dış çıta: sağ dişi kopacak
        y = sol+yay+sag; e, d = olc(y); SAGLAM = cita('saglam', y, e, d, M, ton=.55); lakla(SAGLAM)                    # kırılana kadar görünen bütün çıta
        s1 = [p for p in sag if p[2] <= KIR]; s2 = [p for p in sag if p[2] >= KIR-.03]; y = sol+yay+s1; e, d = olc(y); GUDUK = cita('dis', y, e, d, M, kirik=(False, True), ton=.55); lakla(GUDUK)
        e, d = olc(s2); kopuk = cita('kopuk', s2, e, d, MY, kirik=(True, False), ton=.55); oznit(kopuk, 'lak', lambda v: v[:, 0]*0); oznit(kopuk, 'kor', lambda v: (v[:, 2]-(BOY-1.5))/.8); UC = mathutils.Vector(s2[-1]); DIP = mathutils.Vector(s2[0])
# bağ: üç bant ip
mi = bpy.data.materials.new('ip'); mi.use_nodes = True; bi = mi.node_tree.nodes['Principled BSDF']; bi.inputs['Base Color'].default_value = (.045, .012, .008, 1); bi.inputs['Roughness'].default_value = .42
gx = ADIM*N-.02
for q, z0 in enumerate((.22, .62, 1.02)):
    for j in range(4):
        z = z0+.082*j; p = [((gx+.05)*np.sign(math.cos(t))*abs(math.cos(t))**.22, .27*np.sign(math.sin(t))*abs(math.sin(t))**.5, z+.02*math.sin(3*t+j+q)) for t in np.linspace(0, 2*math.pi, 97)[:-1]]
        c = bpy.data.curves.new('ip', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .043; c.bevel_resolution = 4; s = c.splines.new('POLY'); s.points.add(len(p)-1); s.points.foreach_set('co', np.c_[np.array(p), np.ones(len(p))].ravel()); s.use_cyclic_u = True; s.use_smooth = True
        c.materials.append(mi); o = bpy.data.objects.new('ip', c); S.collection.objects.link(o); o.parent = kok

# alev: damla biçimli bölgede gürültüyle yontulan yayılım
bpy.ops.mesh.primitive_cube_add(size=2); ALV = bpy.context.object; ALV.name = 'alev'; ma = bpy.data.materials.new('alev'); ma.use_nodes = True; nt = ma.node_tree; nt.nodes.clear(); Y, L = nt.nodes.new, nt.links.new
tc = Y('ShaderNodeTexCoord'); no = Y('ShaderNodeTexNoise'); no.noise_dimensions = '4D'; no.name = 'dalga'; no.inputs['Scale'].default_value = 1.0; no.inputs['Detail'].default_value = 2.5; mp = Y('ShaderNodeMapping'); mp.name = 'akis'; mp.inputs['Scale'].default_value = (1.3, 1.3, .8); L(tc.outputs['Object'], mp.inputs['Vector']); L(mp.outputs['Vector'], no.inputs['Vector'])
sx = Y('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sx.inputs['Vector'])
def ma_(op, x, y=None, z=None):
    n = Y('ShaderNodeMath'); n.operation = op
    for i, v in enumerate((x, y, z)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L(v, n.inputs[i])
    return n.outputs[0]
sc = Y('ShaderNodeSeparateColor'); L(no.outputs['Color'], sc.inputs['Color']); h = ma_('MULTIPLY_ADD', sx.outputs['Z'], .5, .5)                         # 0 dip, 1 tepe
sal = ma_('MULTIPLY', ma_('POWER', h, 1.4), 1.25); X = ma_('MULTIPLY_ADD', ma_('SUBTRACT', sc.outputs[0], .5), sal, sx.outputs['X']); Q = ma_('MULTIPLY_ADD', ma_('SUBTRACT', sc.outputs[1], .5), sal, sx.outputs['Y'])
rr = ma_('SQRT', ma_('ADD', ma_('MULTIPLY', X, X), ma_('MULTIPLY', Q, Q))); prof = ma_('MULTIPLY', ma_('POWER', ma_('MAXIMUM', h, .0001), .42), ma_('POWER', ma_('MAXIMUM', ma_('SUBTRACT', 1, h), .0001), .95)); u = ma_('DIVIDE', rr, ma_('MULTIPLY_ADD', prof, 1.05, .001))
ic = ma_('MAXIMUM', ma_('SUBTRACT', 1, u), 0); yog = ma_('MULTIPLY', ma_('POWER', ic, .8), ma_('MINIMUM', ma_('MULTIPLY', h, 7), 1)); cr = Y('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position, e[0].color = 0, (1, .10, .008, 1); e[1].position, e[1].color = .62, (1, .62, .20, 1); k = cr.color_ramp.elements.new(.25); k.color = (1, .27, .03, 1)
L(ma_('MULTIPLY', ic, ma_('SUBTRACT', 1.25, h)), cr.inputs['Fac']); em = Y('ShaderNodeEmission'); L(cr.outputs['Color'], em.inputs['Color']); gv = Y('ShaderNodeValue'); gv.name = 'guc'; L(ma_('MULTIPLY', yog, gv.outputs[0]), em.inputs['Strength']); ou = Y('ShaderNodeOutputMaterial'); L(em.outputs[0], ou.inputs['Volume']); ALV.data.materials.append(ma)

def isik(tip, boy, renk, yer, guc, hedef=(0, 0, 2.5)):
    l = bpy.data.lights.new('i', tip); l.energy = guc; l.color = renk; o = bpy.data.objects.new('i', l); S.collection.objects.link(o); o.location = yer
    if tip == 'AREA': l.size = boy; o.rotation_euler = (mathutils.Vector(hedef)-mathutils.Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
    else: l.shadow_soft_size = boy
    return o
ANA = isik('AREA', 5, (1, .90, .78), (-12, -13, 13), 3600); DOL = isik('AREA', 18, (.78, .87, 1), (16, -18, 2), 1300); ARK = isik('AREA', 7, (1, .82, .62), (8, 14, 9), 2600); AI = isik('POINT', .45, (1, .47, .14), (0, 0, 0), 0)
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; BG = S.world.node_tree.nodes['Background']; BG.inputs[0].default_value = (.05, .053, .062, 1)
kam = bpy.data.cameras.new('k'); K = bpy.data.objects.new('k', kam); S.collection.objects.link(K); S.camera = K; kam.lens = 95; K.location = (.95, -42, 4.75); K.rotation_euler = (math.pi/2, 0, 0)
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02; cy.seed = 7; cy.max_bounces = 5; cy.use_denoising = True; cy.volume_step_rate = .6 if hasattr(cy, 'volume_step_rate') else 1
S.render.resolution_x = A.gen; S.render.resolution_y = int(round(A.gen*1.12/2)*2); S.render.use_persistent_data = False; I = S.render.image_settings; I.file_format = 'PNG'; I.color_mode = 'RGBA'; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .2
def yu(x): x = min(max(x, 0), 1); return x*x*x*(x*(6*x-15)+10)
def kur(t):
    s = yu(t/A.sure); kok.rotation_euler = (math.radians(-6), math.radians(-9), math.radians(-24+17*s)); kok.location = (-.75, 0, 0)
    g = yu((t-.15)/(T_KOP-.15)); but = t < .30; SAGLAM.hide_render = not but; GUDUK.hide_render = kopuk.hide_render = but; k = max(0, t-T_KOP); c = 1-math.exp(-k*3.4)                                          # önce esner, sonra kopar, yavaşlayarak ayrılır
    titre = .035*math.exp(-k*7)*math.sin(k*46) if k > 0 else 0
    R = mathutils.Matrix.Rotation(math.radians(3.5*g+22.5*c)+titre, 4, 'Y'); D = mathutils.Vector((.85*c, -.55*c, .45*c)); kopuk.matrix_local = mathutils.Matrix.Translation(DIP+D) @ R @ mathutils.Matrix.Translation(-DIP)
    bpy.context.view_layer.update(); uc = kopuk.matrix_world @ UC; y = max(0, t-T_YAN); b = (1-math.exp(-y*3.2))*(1+.35*math.exp(-((y-.28)/.14)**2)); ti = .5*math.sin(t*17.3)+.3*math.sin(t*29.1+1)+.2*math.sin(t*41.7+2)
    kopuk.data.materials[0].node_tree.nodes['yanma'].outputs[0].default_value = min(1, y*2.2)
    bo = 2.0*b*(1+.06*ti); ALV.scale = (.80*b**.8+.001, .80*b**.8+.001, bo+.001); ALV.location = uc+mathutils.Vector((.02*ti, 0, bo*.80-.12)); nt.nodes['dalga'].inputs['W'].default_value = t*1.3; nt.nodes['akis'].inputs['Location'].default_value = (0, 0, -t*3.6); nt.nodes['guc'].outputs[0].default_value = 9.0 if b > .01 else 0
    AI.location = ALV.location+mathutils.Vector((0, -.25, 0)); AI.data.energy = 900*b*(1+.10*ti); q = 1-.42*min(1, b); ANA.data.energy = 3600*q; DOL.data.energy = 1300*q; ARK.data.energy = 2600*q; return b
def ciz(y, orn): cy.samples = orn; S.render.filepath = y; bpy.ops.render.render(write_still=True)
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
tarak = [o for o in S.objects if o.type in ('MESH', 'CURVE') and o is not ALV]
for n in ([int(x) for x in A.kare.split(',')] if A.kare else range(int(round(A.sure*A.fps)))):
    y = os.path.abspath(f'{A.cikti}/{A.klasor}/{n:03d}.png')
    if os.path.exists(y) and not A.kare: continue
    t0 = time.time(); b = kur(n/A.fps); g1, g2 = y[:-4]+'_a.tmp.png', y[:-4]+'_b.tmp.png'
    ALV.hide_render = True; S.render.film_transparent = True; ciz(g1, A.ornek); r = np.asarray(Image.open(g1).convert('RGBA'), np.float32)/255
    if b > .01:
        ALV.hide_render = False; S.render.film_transparent = False; w = BG.inputs[0].default_value[:]; BG.inputs[0].default_value = (0, 0, 0, 1)
        for o in tarak: o.is_holdout = True
        AI.hide_render = True; ciz(g2, 16); AI.hide_render = False; BG.inputs[0].default_value = w
        for o in tarak: o.is_holdout = False
        f = np.asarray(Image.open(g2).convert('RGB'), np.float32)/255; f = np.clip(f-f[:8, :8].mean((0, 1)), 0, 1); hale = np.stack([gf(f[..., c], A.gen*.035) for c in range(3)], -1)*.75+np.stack([gf(f[..., c], A.gen*.011) for c in range(3)], -1)*.45
        ky = lambda n: np.clip(np.minimum(np.arange(n), np.arange(n)[::-1])/(n*.06), 0, 1); hale *= (ky(f.shape[0])[:, None]*ky(f.shape[1])[None])[..., None]      # hale kadraj kenarında sönsün
        f = 1-(1-f)*(1-np.clip(hale, 0, 1)); af = f.max(-1); po = r[..., :3]*r[..., 3:]; pr = f+po*(1-af[..., None]*.55)*(1-f); al = 1-(1-r[..., 3])*(1-af); r = np.dstack([np.clip(pr/np.maximum(al, 1e-4)[..., None], 0, 1), al]); k = np.clip((r[..., 3]-.012)/.11, 0, 1); r[..., 3] *= k*k*(3-2*k); r[r[..., 3] < .004] = 0; os.remove(g2)      # halenin ucu yumuşak sönsün
    os.remove(g1); Image.fromarray((r*255+.5).astype(np.uint8)).save(y+'.tmp', 'PNG'); os.replace(y+'.tmp', y); print(f'KARE {n} {time.time()-t0:.1f} sn', flush=True)

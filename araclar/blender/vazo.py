"""Frizi gerçek bir vazoya sarıp döndürür (Blender, Cycles, işlemciyle). Kare zamanın saf fonksiyonudur.

/root/.venv-blender/bin/python araclar/blender/vazo.py FRIZ.jpg CIKTI_KLASORU [--kare 0,45,90] [--fps 24] [--sure 6]
      [--ornek 48] [--gen 1280] [--yuk 720] [--aci0 -62] [--aci1 0] [--on 0.55] [--yakin 0]
"""
import bpy, sys, math, os, argparse, time
import numpy as np
a = argparse.ArgumentParser(); a.add_argument('friz'); a.add_argument('cikti')
a.add_argument('--kare', default=''); a.add_argument('--fps', type=int, default=24); a.add_argument('--sure', type=float, default=6)
a.add_argument('--ornek', type=int, default=48); a.add_argument('--gen', type=int, default=1280); a.add_argument('--yuk', type=int, default=720)
a.add_argument('--aci0', type=float, default=-62); a.add_argument('--aci1', type=float, default=0)
a.add_argument('--on', type=float, default=.5, help='levhanın hangi yatay noktası (0–1) sonda tam öne gelsin'); a.add_argument('--yakin', type=float, default=0)
A = a.parse_args(); os.makedirs(A.cikti, exist_ok=True)

# Profil (yarıçap, yükseklik): boyunlu amfora. Friz karın bandına oturur.
P = [(0,0),(.40,0),(.44,.03),(.44,.09),(.36,.14),(.30,.20),(.34,.30),(.50,.52),(.72,.86),(.90,1.22),(.985,1.56),(1.0,1.80),
     (.965,2.06),(.86,2.30),(.68,2.48),(.50,2.58),(.40,2.66),(.365,2.82),(.36,3.02),(.385,3.20),(.45,3.32),(.54,3.38),(.56,3.44),(.54,3.50),(.46,3.50),(.40,3.40),(.33,3.1),(.33,2.7)]
BANT = (1.08, 2.20)   # frizin alt ve üst yüksekliği

def egri(P, n=16):     # Catmull-Rom
    P = np.array(P, float); out = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = P[max(i-1,0)], P[i], P[i+1], P[min(i+2,len(P)-1)]
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    out.append(P[-1]); out = np.array(out); out[:,0] = np.maximum(out[:,0],0); return out

# Doku: siyah sır, önde tek resim panosu (Attika pano amforası gibi), kil bantlar. Levhanın en-boy oranı korunur, ayna yok.
def doku(yol, W=8192, H=4096):
    im = bpy.data.images.load(os.path.abspath(yol)); w, h = im.size; zmax = 3.5
    f = np.empty(w*h*4, np.float32); im.pixels.foreach_get(f); f = f.reshape(h, w, 4)[..., :3]
    gri = f.mean(2, keepdims=True); f = (gri+(f-gri)*.86)*np.array([.97, .97, 1.0], np.float32)      # müze kili: daha soluk, pembemsi
    y0, y1 = int(BANT[0]/zmax*H), int(BANT[1]/zmax*H); pw = min(int((BANT[1]-BANT[0])*w/h/(2*math.pi*.965)*W), W-2)
    b = f[np.linspace(0, h-1, y1-y0).astype(int)][:, np.linspace(0, w-1, pw).astype(int)]
    kil = np.array([.50,.225,.115], np.float32); sir = np.array([.013,.011,.011], np.float32)
    T = np.ones((H, W, 3), np.float32)*sir; R = np.ones((H, W), np.float32)*.27; k = int(.012/zmax*H)
    def koy(z0, z1, m=None, r=None): (T.__setitem__((slice(z0, z1), slice(None) if m is None else m), r if r is not None else kil), R.__setitem__((slice(z0, z1), slice(None) if m is None else m), .58))
    x0 = int(A.on*pw); kol = (np.arange(-k*2, pw+k*2)-x0) % W; koy(y0-k*2, y1+k*2, kol); ic = (np.arange(pw)-x0) % W
    T[y0:y1, ic] = b; R[y0:y1, ic] = .58-.24*np.clip(1-b.mean(2)*4, 0, 1)
    X = np.arange(W)/W
    def isin(z0, z1, n):
        for z in range(int(z0/zmax*H), int(z1/zmax*H)): koy(z, z+1, np.abs(((X*n) % 1)-.5) < .30*(1-(z/H*zmax-z0)/(z1-z0)))
    def cizgi(z, kal): koy(int(z/zmax*H), int((z+kal)/zmax*H))
    for z, kal in [(.10,.02),(.66,.016),(.70,.008),(1.00,.014),(3.36,.03),(2.70,.014),(3.02,.014)]: cizgi(z, kal)
    isin(.24, .62, 28)
    for z in range(int(2.30/zmax*H), int(2.47/zmax*H)): koy(z, z+1, np.abs(((X*52) % 1)-.5) < .25)
    for z in range(int(2.75/zmax*H), int(2.98/zmax*H)):                                            # boyunda iki sıra yaprak zinciri
        t = (z/H*zmax-2.75)/.23; koy(z, z+1, np.abs(((X*22+(.5 if t > .5 else 0)) % 1)-.5) < .34*math.sin(math.pi*((t*2) % 1))**.8)
    rs = np.random.RandomState(3); ph = rs.rand(6)*6.28; el = sum(np.sin(2*math.pi*X*n+q)/n**.5 for n, q in zip((3, 7, 13, 29, 53, 97), ph))      # el titremesi
    yy = (np.arange(H)[:, None]+(el*1.6).round().astype(int)[None]) % H; xx = np.arange(W)[None]
    return T[yy, xx], R[yy, xx]

def imaj(ad, arr, veri=False):
    H, W = arr.shape[:2]; im = bpy.data.images.new(ad, W, H, float_buffer=False)
    if veri: im.colorspace_settings.name = 'Non-Color'
    px = np.ones((H, W, 4), np.float32); px[..., :3] = arr if arr.ndim == 3 else arr[..., None]
    im.pixels.foreach_set(px.ravel()); im.update(); return im

bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
E = egri(P); N = 256; V, F, UV = [], [], []
for r, z in E:
    for k in range(N): t = 2*math.pi*k/N; V.append((r*math.sin(t), -r*math.cos(t), z))
for i in range(len(E)-1):
    for k in range(N):
        k2 = (k+1)%N; F.append((i*N+k, i*N+k2, (i+1)*N+k2, (i+1)*N+k))
        u0, u1, v0, v1 = k/N, (k+1)/N, E[i][1]/3.5, E[i+1][1]/3.5; UV += [u0,v0,u1,v0,u1,v1,u0,v1]
me = bpy.data.meshes.new('vazo'); me.from_pydata(V, [], F); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', UV)
me.polygons.foreach_set('use_smooth', [True]*len(F)); me.update(); vazo = bpy.data.objects.new('vazo', me); S.collection.objects.link(vazo)

def kulp(yon):          # iki kulp: boyundan omza
    c = bpy.data.curves.new('kulp', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .060; c.bevel_resolution = 8; c.resolution_u = 24
    s = c.splines.new('BEZIER'); s.bezier_points.add(2)
    for p, (x, z, hx, hz) in zip(s.bezier_points, [(.37,3.10,.20,.10),(.92,2.86,.02,-.22),(.79,2.33,.05,-.14)]):
        p.radius = 1.0 if x > .9 else 1.75; p.co = (yon*x, 0, z); p.handle_left = (yon*(x-hx), 0, z-hz); p.handle_right = (yon*(x+hx), 0, z+hz)
    o = bpy.data.objects.new('kulp', c); S.collection.objects.link(o); o.parent = vazo; return o
T, R = doku(A.friz); tR, tC = imaj('puruz', R, True), imaj('renk', T)

def mat(ad): m = bpy.data.materials.new(ad); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']
m, nt, b = mat('seramik'); L = nt.links.new
c = nt.nodes.new('ShaderNodeTexImage'); c.image = tC; r = nt.nodes.new('ShaderNodeTexImage'); r.image = tR
g = nt.nodes.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value = 5; g.inputs['Detail'].default_value = 8
o = nt.nodes.new('ShaderNodeTexCoord'); L(o.outputs['Object'], g.inputs['Vector'])
mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = .55
ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = .30; ramp.color_ramp.elements[0].color = (.55,.5,.46,1); ramp.color_ramp.elements[1].position = .62
L(g.outputs['Fac'], ramp.inputs['Fac']); L(c.outputs['Color'], mx.inputs['A']); L(ramp.outputs['Color'], mx.inputs['B']); L(mx.outputs['Result'], b.inputs['Base Color'])
ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L(g.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = .22; L(r.outputs['Color'], ad.inputs[2]); L(ad.outputs['Value'], b.inputs['Roughness'])
ince = nt.nodes.new('ShaderNodeTexNoise'); ince.inputs['Scale'].default_value = 60; ince.inputs['Detail'].default_value = 6; L(o.outputs['Object'], ince.inputs['Vector'])
bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .10; bu.inputs['Distance'].default_value = .01; L(ince.outputs['Fac'], bu.inputs['Height']); L(bu.outputs['Normal'], b.inputs['Normal'])
v = nt.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 9
bz = nt.nodes.new('ShaderNodeTexNoise'); bz.inputs['Scale'].default_value = 4; bz.inputs['Detail'].default_value = 5; L(o.outputs['Object'], bz.inputs['Vector'])
ek = nt.nodes.new('ShaderNodeVectorMath'); ek.operation = 'MULTIPLY_ADD'; L(bz.outputs['Color'], ek.inputs[0]); ek.inputs[1].default_value = (.35,.35,.35); L(o.outputs['Object'], ek.inputs[2]); L(ek.outputs['Vector'], v.inputs['Vector'])
cr = nt.nodes.new('ShaderNodeMapRange'); L(v.outputs['Distance'], cr.inputs['Value']); cr.inputs['From Min'].default_value = .002; cr.inputs['From Max'].default_value = .006
yr = nt.nodes.new('ShaderNodeMapRange'); L(g.outputs['Fac'], yr.inputs['Value']); yr.inputs['From Min'].default_value = .30; yr.inputs['From Max'].default_value = .38   # çatlak her yerde değil
mk2 = nt.nodes.new('ShaderNodeMath'); mk2.operation = 'MAXIMUM'; L(cr.outputs['Result'], mk2.inputs[0]); L(yr.outputs['Result'], mk2.inputs[1])
cx = nt.nodes.new('ShaderNodeMix'); cx.data_type = 'RGBA'; cx.inputs['A'].default_value = (.10,.045,.025,1); L(mk2.outputs['Value'], cx.inputs['Factor']); L(mx.outputs['Result'], cx.inputs['B']); dk = nt.nodes.new('ShaderNodeTexNoise'); dk.inputs['Scale'].default_value = 26; dk.inputs['Detail'].default_value = 9; dk.inputs['Roughness'].default_value = .72; L(o.outputs['Object'], dk.inputs['Vector'])
dm = nt.nodes.new('ShaderNodeMapRange'); L(dk.outputs['Fac'], dm.inputs['Value']); dm.inputs['From Min'].default_value = .685; dm.inputs['From Max'].default_value = .715
dx = nt.nodes.new('ShaderNodeMix'); dx.data_type = 'RGBA'; dx.inputs['B'].default_value = (.33,.155,.085,1); L(dm.outputs['Result'], dx.inputs['Factor']); L(cx.outputs['Result'], dx.inputs['A']); L(dx.outputs['Result'], b.inputs['Base Color'])
b2 = nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .25; b2.inputs['Distance'].default_value = .004; L(mk2.outputs['Value'], b2.inputs['Height']); L(bu.outputs['Normal'], b2.inputs['Normal']); L(b2.outputs['Normal'], b.inputs['Normal'])
me.materials.append(m)
mk, _, bk = mat('sir'); bk.inputs['Base Color'].default_value = (.012,.010,.010,1); bk.inputs['Roughness'].default_value = .24
nk = mk.node_tree; gk = nk.nodes.new('ShaderNodeTexNoise'); gk.inputs['Scale'].default_value = 14; gk.inputs['Detail'].default_value = 7
rk = nk.nodes.new('ShaderNodeMapRange'); rk.inputs['To Min'].default_value = .22; rk.inputs['To Max'].default_value = .52; nk.links.new(gk.outputs['Fac'], rk.inputs['Value']); nk.links.new(rk.outputs['Result'], bk.inputs['Roughness'])
bm = nk.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .35; bm.inputs['Distance'].default_value = .02; nk.links.new(gk.outputs['Fac'], bm.inputs['Height']); nk.links.new(bm.outputs['Normal'], bk.inputs['Normal'])
for y in (1, -1): kulp(y).data.materials.append(mk)

# Zemin ve fon tek yüzey, koyu keten
vs, fs = [], []
for k in range(41):
    t = k/40; y, z = (-14+t*2*18, 0) if t < .5 else (4+5*math.sin((t-.5)*math.pi), 5*(1-math.cos((t-.5)*math.pi)))
    if k == 40: y, z = 9, 14
    vs += [(-20, y, z), (20, y, z)]
fs = [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(40)]
mf = bpy.data.meshes.new('fon'); mf.from_pydata(vs, [], fs); mf.polygons.foreach_set('use_smooth', [True]*len(fs)); fo = bpy.data.objects.new('fon', mf); S.collection.objects.link(fo)
mm, nf, bf = mat('keten'); bf.inputs['Roughness'].default_value = .9; tn = nf.nodes.new('ShaderNodeTexNoise'); tn.inputs['Scale'].default_value = .8; tn.inputs['Detail'].default_value = 9
rf = nf.nodes.new('ShaderNodeValToRGB'); rf.color_ramp.elements[0].color = (.030,.021,.017,1); rf.color_ramp.elements[1].color = (.105,.070,.050,1); of = nf.nodes.new('ShaderNodeTexCoord')
nf.links.new(of.outputs['Object'], tn.inputs['Vector']); nf.links.new(tn.outputs['Fac'], rf.inputs['Fac']); nf.links.new(rf.outputs['Color'], bf.inputs['Base Color']); mf.materials.append(mm)
def isik(yer, boy, guc, renk, hedef=(0,0,1.7)):
    l = bpy.data.lights.new('i', 'AREA'); l.energy = guc; l.size = boy; l.color = renk; q = bpy.data.objects.new('i', l); S.collection.objects.link(q); q.location = yer
    import mathutils; q.rotation_euler = (mathutils.Vector(hedef)-mathutils.Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
isik((-4.4,-4.6,5.2), 2.6, 760, (1,.84,.66)); isik((4.6,3.8,3.6), 1.4, 170, (.80,.84,1)); isik((-1.5,4.5,4.6), 2.4, 210, (1,.66,.42), (0,8,1.6))
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (.010,.008,.010,1)

kam = bpy.data.cameras.new('k'); K = bpy.data.objects.new('k', kam); S.collection.objects.link(K); S.camera = K; kam.lens = 70
kam.dof.use_dof = True; kam.dof.aperture_fstop = 4
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = A.ornek; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03; cy.seed = 7
cy.use_denoising = True; cy.max_bounces = 5; S.render.use_persistent_data = True
S.render.resolution_x, S.render.resolution_y = A.gen, A.yuk; S.render.image_settings.file_format = 'PNG'; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
import mathutils
def yumusak(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def kur(t):
    s = yumusak(t/A.sure); vazo.rotation_euler = (0, 0, math.radians(A.aci0+(A.aci1-A.aci0)*s))
    u = 13.0-(13.0-(5.0 if A.yakin else 8.6))*s; z = 2.5-(.80 if A.yakin else .3)*s; hz = 1.80-(.14 if A.yakin else .05)*s
    K.location = (0, -u, z); K.rotation_euler = (mathutils.Vector((0,0,hz))-K.location).to_track_quat('-Z', 'Y').to_euler(); kam.dof.focus_distance = u-1.0
kareler = [int(k) for k in A.kare.split(',')] if A.kare else range(int(A.sure*A.fps))
for n in kareler:
    y = f'{A.cikti}/{n:05d}.png'
    if os.path.exists(y) and not A.kare: continue
    kur(n/A.fps); S.render.filepath = os.path.abspath(y); t0 = time.time(); bpy.ops.render.render(write_still=True); print(f'KARE {n} {time.time()-t0:.1f} sn', flush=True)

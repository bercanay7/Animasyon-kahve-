"""Kapak sahnesi: kurdun ağzında kırmızı başlıklı kız. Saydam zemin. python kapak_sahne.py KURT.npz MAKEHUMAN_data CIKTI.png [--gen 960 --ornek 24 --tel 150000 ...]"""
import bpy, sys, os, math, argparse, time, mathutils, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kurt_kur, kiz_kur, kiz_el, kurt_govde as G
a = argparse.ArgumentParser(); [a.add_argument(k) for k in ('npz', 'veri', 'cikti')]
for k, v in dict(gen=960, boy=0, ornek=24, tel=150000, az=33., el=-3., olc=3.1, kx=6.2, ky=0., kz=-5.0, kaz=24., kegim=0., mx=1., mz=-1.2, uzak=85., mm=80., omuz=.5, eller=1, elolc=3.3, elz=-.15, yuz=3500., yalniz_maske=0, maske='', levha='', kizsiz=0, cene='', ly=20., lx0=.45, ly0=.12, arka=75000.).items(): a.add_argument('--'+k, type=type(v), default=v)
A = a.parse_args(); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; t0 = time.time(); V = mathutils.Vector
yon = V((math.cos(math.radians(A.az))*math.cos(math.radians(A.el)), math.sin(math.radians(A.az))*math.cos(math.radians(A.el)), math.sin(math.radians(A.el)))); hedef = V((A.mx, 0, A.mz)); kam = hedef+yon*A.uzak
kurt_kur.kur.bakis = np.array(yon); kurt_kur.kur(S, A.npz, A.tel); M = mathutils.Matrix.Translation((A.kx, A.ky, A.kz))@mathutils.Matrix.Rotation(math.radians(A.kaz), 4, 'Z')@mathutils.Matrix.Rotation(math.radians(A.kegim), 4, 'X')@mathutils.Matrix.Scale(A.olc, 4)
Mn = np.array(M)
def kes(p): return kesw(p@Mn[:3, :3].T+Mn[:3, 3])
def kesw(w):                                 # alt çenenin içine giren kumaş
    q = np.stack(G.cene_uzayi([w[:, 0], w[:, 1], w[:, 2]]), 1); return (q[:, 2] < -.9)|((q[:, 0] > 10.6)&(q[:, 2] < .9+.55*(q[:, 0]-10.6)))|((q[:, 2] < .4)&(np.abs(q[:, 1]) > G.genis(q[:, 0])-.5))
k = None if A.levha or A.kizsiz else kiz_kur.kur(S, A.veri, tuple(M.inverted()@kam), omuz=A.omuz, kes=kes)
if k: k.matrix_world = M
for s in ((1, -1) if A.eller and k else ()):      # alt köpek dişlerini tutar
    t = G.cene_disari(np.array([10.55, s*2.45, 1.05])); an = G.cene_disari(np.array([[0, 0, 0], [1., 0, .10], [.05, s*1., .12]])); ile, yan = an[1]-an[0], an[2]-an[0]; o = np.array(M@V((-.45, s*.62, -1.35)))
    ust = np.cross(ile, [0, 1., 0]); ust *= np.sign(ust[2])
    kiz_el.el(S, A.veri, t-yan*.40+ile*.42+ust*A.elz, ile+yan*.22+ust*.42, yan-ile*.25, A.elolc, s < 0, o, kes=kesw)
print('kur', round(time.time()-t0, 1))
if A.levha:                                 # kesilmiş kâğıt kız: kameraya bakan levha, (lx0, ly0) noktası (kx, ky, kz)'ye oturur
    ri = bpy.data.images.load(os.path.abspath(A.levha)); ri.colorspace_settings.name = 'Non-Color'; or_ = ri.size[0]/ri.size[1]; nx, ny = 220, 320; uu, vv = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny), indexing='ij'); sag = np.cross(-np.array(yon), [0, 0, 1.]); sag /= np.linalg.norm(sag); dik = np.array([0, 0, 1.])
    Pv = np.array([A.kx, A.ky, A.kz])+((uu-A.lx0)*A.ly*or_)[..., None]*sag-((vv-A.ly0)*A.ly)[..., None]*dik; i = np.arange(nx*ny).reshape(nx, ny); Fv = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); Pv = Pv.reshape(-1, 3); Fv = Fv[~kesw(Pv[Fv].mean(1))]
    m = bpy.data.materials.new('levha'); m.use_nodes = True; lo = kurt_kur.ag(S, 'levha', Pv, Fv, m, None); ua = lo.data.uv_layers.new(name='uv'); li = np.empty(len(lo.data.loops), np.int32); lo.data.loops.foreach_get('vertex_index', li); ua.data.foreach_set('uv', np.stack([uu.ravel()[li], 1-vv.ravel()[li]], 1).astype(np.float32).ravel())
    def lmal(kod=None):
        nt = m.node_tree; nt.nodes.clear(); t = nt.nodes.new('ShaderNodeTexImage'); t.image = ri; e = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); x = nt.nodes.new('ShaderNodeMixShader'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(t.outputs['Alpha'], x.inputs[0]); nt.links.new(tr.outputs[0], x.inputs[1]); nt.links.new(e.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0])
        if kod is None: nt.links.new(t.outputs['Color'], e.inputs[0])
        else: e.inputs[0].default_value = (*kod, 1)
    lmal()
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.10, .30, .36, 1); b.inputs[1].default_value = .35
def isik(l, e, s, r=(1, 1, 1), h=(3, 0, -2)):
    L = bpy.data.lights.new('l', 'AREA'); L.energy = e; L.size = s; L.color = r; O = bpy.data.objects.new('l', L); S.collection.objects.link(O); O.location = l; O.rotation_euler = (V(h)-V(l)).to_track_quat('-Z', 'Y').to_euler()
isik((45, 40, 40), 48000, 14, (1, .95, .86)); isik((-35, 45, 35), A.arka, 14, (.72, .92, 1)); isik((-20, -45, 30), A.arka*.7, 14, (.72, .92, 1)); isik((50, -20, -15), 7000, 30, (1, .7, .6)); isik((40, 14, -4), A.yuz, 5, (1, .86, .74), (A.kx, 0, A.kz))
C = bpy.data.cameras.new('c'); CO = bpy.data.objects.new('c', C); S.collection.objects.link(CO); S.camera = CO; C.lens = A.mm; CO.location = kam; CO.rotation_euler = (-yon).to_track_quat('-Z', 'Y').to_euler()
def pozla(P, kapa):                         # açık yontulan çeneyi menteşeden kapatır; ağız köşesi yumuşak esner
    x, z = P[:, 0]-G.MEN[0], P[:, 2]-G.MEN[2]; f = np.degrees(np.arctan2(-z, x)); w = kiz_kur.yum(f, 16., 46.)*(1-kiz_kur.yum(f, 84., 140.)); t = np.radians(kapa)*w; c_, s_ = np.cos(t), np.sin(t); Q = P.copy(); Q[:, 0] = G.MEN[0]+x*c_-z*s_; Q[:, 2] = G.MEN[2]+x*s_+z*c_; return Q
HAM = {}
def cene(kapa):
    for o in [q for q in S.objects if q.type in ('MESH', 'CURVES') and q.name != 'levha' and not (k and q.parent == k)]:
        at = o.data.attributes['position']; n = len(at.data)
        if o.name not in HAM: b_ = np.empty(n*3, np.float32); at.data.foreach_get('vector', b_); HAM[o.name] = b_.reshape(-1, 3).astype(float)
        at.data.foreach_set('vector', pozla(HAM[o.name], kapa).astype(np.float32).ravel()); o.data.update_tag()
S.render.engine = 'CYCLES'; S.cycles.samples = A.ornek; S.cycles.use_denoising = True; S.cycles.max_bounces = 10; S.render.film_transparent = True; S.render.resolution_x = A.gen; S.render.resolution_y = A.boy or A.gen; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.render.image_settings.color_mode = 'RGBA'
if A.cene:                                  # dizi: --cene 54,40,20,0 (kapanma derecesi), CIKTI adının sonuna _00 eklenir; maske de kare başına
    MAL = None
    for i_, kp in enumerate(A.cene.split(',')): cene(float(kp)); S.render.filepath = os.path.abspath(A.cikti).replace('.png', f'_{i_:02d}.png'); bpy.ops.render.render(write_still=True); print('kare', i_, round(time.time()-t0, 1), flush=True)
elif not A.yalniz_maske: S.render.filepath = os.path.abspath(A.cikti); bpy.ops.render.render(write_still=True); print('bitti', round(time.time()-t0, 1))
if A.maske:                                  # renk kodlu parça maskesi: gravür süzgeci için (başlık R, ağız G, ten B, kurt gözü RG, diş GB, kız gözü RB)
    KOD = dict(yun=(1, 0, 0), yuntuy=(1, 0, 0), bag=(1, 0, 0), dil=(0, 1, 0), kizten=(0, 0, 1), elten=(0, 0, 1), goz=(1, 1, 0), dis=(0, 1, 1), kizgoz=(1, 0, 1), sac=(.5, .5, .5), kas=(.5, .5, .5), kirpik=(.5, .5, .5))
    for mm_ in [q for q in bpy.data.materials if q.name != 'levha']:
        nt = mm_.node_tree; nt.nodes.clear(); ad = mm_.name.split('.')[0]; o = nt.nodes.new('ShaderNodeOutputMaterial')
        if ad in ('kornea', 'kizkornea', 'salya'): e = nt.nodes.new('ShaderNodeBsdfTransparent')
        else:
            e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*KOD.get(ad, (0, 0, 0)), 1)
            if ad == 'ten': at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'islak'; c = nt.nodes.new('ShaderNodeCombineColor'); nt.links.new(at.outputs['Fac'], c.inputs[1]); nt.links.new(c.outputs[0], e.inputs[0])
        nt.links.new(e.outputs[0], o.inputs[0])
    if A.levha: lmal((1, 1, 1))
    S.cycles.samples = 8 if A.cene else 12; S.cycles.use_denoising = False; S.cycles.max_bounces = 4; S.view_settings.view_transform = 'Raw'; S.view_settings.look = 'None'; 
    if A.cene:
        for i_, kp in enumerate(A.cene.split(',')): cene(float(kp)); S.render.filepath = os.path.abspath(A.maske).replace('.png', f'_{i_:02d}.png'); bpy.ops.render.render(write_still=True)
    else: S.render.filepath = os.path.abspath(A.maske); bpy.ops.render.render(write_still=True)
    print('maske', round(time.time()-t0, 1))
    if A.levha:                             # levhanın kendi rengi, önündekiler siyah
        lmal(); [setattr(n.inputs[0], 'default_value', (0, 0, 0, 1)) for q in bpy.data.materials if q.name != 'levha' for n in q.node_tree.nodes if n.bl_idname == 'ShaderNodeEmission']; [q.node_tree.links.remove(l) for q in bpy.data.materials if q.name.split('.')[0] == 'ten' for l in list(q.node_tree.links) if l.to_node.bl_idname == 'ShaderNodeEmission']
        S.render.filepath = os.path.abspath(A.maske).replace('.png', '_lev.png'); bpy.ops.render.render(write_still=True)

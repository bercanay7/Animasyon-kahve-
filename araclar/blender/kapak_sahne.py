"""Kapak sahnesi: kurdun ağzında kırmızı başlıklı kız. Saydam zemin. python kapak_sahne.py KURT.npz MAKEHUMAN_data CIKTI.png [--gen 960 --ornek 24 --tel 150000 ...]"""
import bpy, sys, os, math, argparse, time, mathutils, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kurt_kur, kiz_kur
a = argparse.ArgumentParser(); [a.add_argument(k) for k in ('npz', 'veri', 'cikti')]
for k, v in dict(gen=960, boy=0, ornek=24, tel=150000, az=33., el=-3., olc=3.1, kx=6.2, ky=0., kz=-5.0, kaz=24., kegim=0., mx=1., mz=-1.2, uzak=85., mm=80., omuz=.5).items(): a.add_argument('--'+k, type=type(v), default=v)
A = a.parse_args(); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; t0 = time.time(); V = mathutils.Vector
yon = V((math.cos(math.radians(A.az))*math.cos(math.radians(A.el)), math.sin(math.radians(A.az))*math.cos(math.radians(A.el)), math.sin(math.radians(A.el)))); hedef = V((A.mx, 0, A.mz)); kam = hedef+yon*A.uzak
kurt_kur.kur.bakis = np.array(yon); kurt_kur.kur(S, A.npz, A.tel); M = mathutils.Matrix.Translation((A.kx, A.ky, A.kz))@mathutils.Matrix.Rotation(math.radians(A.kaz), 4, 'Z')@mathutils.Matrix.Rotation(math.radians(A.kegim), 4, 'X')@mathutils.Matrix.Scale(A.olc, 4)
k = kiz_kur.kur(S, A.veri, tuple(M.inverted()@kam), omuz=A.omuz); k.matrix_world = M; print('kur', round(time.time()-t0, 1))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.10, .30, .36, 1); b.inputs[1].default_value = .35
def isik(l, e, s, r=(1, 1, 1), h=(3, 0, -2)):
    L = bpy.data.lights.new('l', 'AREA'); L.energy = e; L.size = s; L.color = r; O = bpy.data.objects.new('l', L); S.collection.objects.link(O); O.location = l; O.rotation_euler = (V(h)-V(l)).to_track_quat('-Z', 'Y').to_euler()
isik((45, 40, 40), 48000, 14, (1, .95, .86)); isik((-35, 45, 35), 110000, 14, (.72, .92, 1)); isik((-20, -45, 30), 80000, 14, (.72, .92, 1)); isik((50, -20, -15), 7000, 30, (1, .7, .6)); isik((40, 14, -4), 9000, 8, (1, .90, .80), (A.kx, 0, A.kz))
C = bpy.data.cameras.new('c'); CO = bpy.data.objects.new('c', C); S.collection.objects.link(CO); S.camera = CO; C.lens = A.mm; CO.location = kam; CO.rotation_euler = (-yon).to_track_quat('-Z', 'Y').to_euler()
S.render.engine = 'CYCLES'; S.cycles.samples = A.ornek; S.cycles.use_denoising = True; S.cycles.max_bounces = 10; S.render.film_transparent = True; S.render.resolution_x = A.gen; S.render.resolution_y = A.boy or A.gen; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.render.image_settings.color_mode = 'RGBA'
S.render.filepath = os.path.abspath(A.cikti); bpy.ops.render.render(write_still=True); print('bitti', round(time.time()-t0, 1))

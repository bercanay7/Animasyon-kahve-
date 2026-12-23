import bpy,math,random,sys
MOD=sys.argv[-1]; random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=48; S.cycles.use_denoising=True; S.render.film_transparent=True; S.render.resolution_x=1280; S.render.resolution_y=720; S.render.image_settings.color_mode='RGBA'
m=bpy.data.materials.new('altin'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.93,.58,.14,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.30
n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=6; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.02; L.new(n.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs['Normal'],b.inputs['Normal'])
rr=N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=.18; rr.inputs['To Max'].default_value=.5; L.new(n.outputs['Fac'],rr.inputs['Value']); L.new(rr.outputs['Result'],b.inputs['Roughness'])
def sikke():
    bpy.ops.mesh.primitive_cylinder_add(vertices=72,radius=1,depth=.15); o=bpy.context.object; v=o.modifiers.new('b','BEVEL'); v.width=.035; v.segments=3; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    return o.data,o
D,o0=sikke(); o0.hide_render=True
def koy(x,y,z,rx=0,ry=0,rz=0,s=1):
    o=bpy.data.objects.new('s',D); v=o.modifiers.new('b','BEVEL'); v.width=.035; v.segments=3; o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); o.scale=(s,s,s); S.collection.objects.link(o); return o
def isik(t,loc,rot,g,b,c=(1,1,1)):
    l=bpy.data.lights.new('l',t); l.energy=g; l.color=c
    if t=='AREA': l.size=b
    o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=rot; S.collection.objects.link(o)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.035,.03,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
cam=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cam); S.collection.objects.link(C); S.camera=C; cam.type='ORTHO'
isik('AREA',(-9,-10,7),(math.radians(62),0,math.radians(-42)),1500,5,(1,.92,.78)); isik('AREA',(9,-7,3),(math.radians(75),0,math.radians(52)),500,3,(1,.6,.35))
if MOD=='parmak':     # dikey altın sütunlar: parmaklık
    cam.ortho_scale=17.8; C.location=(0,-30,0); C.rotation_euler=(math.radians(90),0,0)
    for i,x in enumerate((-1.2,1.35,3.9,6.45)):
        z=-6
        while z<6: koy(x+random.uniform(-.07,.07),random.uniform(-.07,.07),z,random.uniform(-.03,.03),random.uniform(-.03,.03),random.random()*6,.56); z+=.098
elif MOD=='goz':      # yüzü bize dönük tek sikke
    S.render.resolution_x=S.render.resolution_y=500; cam.ortho_scale=2.3; C.location=(0,-30,0); C.rotation_euler=(math.radians(90),0,0); koy(0,0,0,math.radians(84),0,.2)
elif MOD=='yigin':    # dökülen sikkeler (siluet dolgusu)
    cam.ortho_scale=17.8; C.location=(0,-30,0); C.rotation_euler=(math.radians(90),0,0)
    for i in range(1500): koy(random.uniform(-9.5,9.5),random.uniform(0,2.2),random.uniform(-5.6,5.6),math.radians(random.gauss(70,28)),math.radians(random.gauss(0,28)),random.random()*6,.52)
S.render.filepath=f'/tmp/claude-0/s/168265060195/scratchpad/cem/{MOD}.png'; bpy.ops.render.render(write_still=True)

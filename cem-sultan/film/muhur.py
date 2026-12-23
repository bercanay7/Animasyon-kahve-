import bpy, math, random
random.seed(3); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=40; S.cycles.use_denoising=True; S.render.film_transparent=True; S.render.resolution_x=S.render.resolution_y=640; S.view_settings.view_transform='Standard'
m=bpy.data.materials.new('mum'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.42,.012,.012,1); b.inputs['Roughness'].default_value=.32; b.inputs['Coat Weight'].default_value=.4
N=160; R=26; V=[]; F=[]
fx=[(random.uniform(0,6.28),random.uniform(.02,.055),k) for k in (2,3,5,7,9)]
def h(r,a):
    k=1+sum(g*math.sin(k*a+f) for f,g,k in fx); q=r
    if q<.70: z=.16+.015*math.sin(6*a)*max(0,1-abs(q-.35)/.3)+(.05 if abs(q-.60)<.035 else 0)-(.045 if .1<q<.5 and math.cos(8*a)>.55 else 0)
    else: u=(q-.70)/.30; z=.16+.16*math.sin(min(1,u*1.25)*math.pi)**.8 if u<.8 else max(0,.16+.16*math.sin(math.pi*min(1,u*1.25))**.8)*(1-(u-.8)/.2)
    return k,z
V.append((0,0,.16))
for i in range(1,R*3+1):
    r=i/(R*3)
    for j in range(N): a=2*math.pi*j/N; k,z=h(r,a); rr=r*(k if r>.68 else 1+(k-1)*r/.68*.6); V.append((rr*math.cos(a),rr*math.sin(a),z))
for j in range(N): F.append((0,1+j,1+(j+1)%N))
for i in range(R*3-1):
    for j in range(N): p=1+i*N; F.append((p+j,p+N+j,p+N+(j+1)%N,p+(j+1)%N))
me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('m',me); S.collection.objects.link(o); me.materials.append(m)
for p in me.polygons: p.use_smooth=True
def isik(loc,rot,g,s,c):
    l=bpy.data.lights.new('l','AREA'); l.energy=g; l.size=s; l.color=c; q=bpy.data.objects.new('l',l); q.location=loc; q.rotation_euler=rot; S.collection.objects.link(q)
isik((-3,2.6,2.2),(math.radians(-52),math.radians(-45),0),260,1.2,(1,.95,.85)); isik((3,-2,2),(math.radians(45),math.radians(50),0),60,2,(1,.7,.5))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.24,.2,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
c=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',c); S.collection.objects.link(C); S.camera=C; c.type='ORTHO'; c.ortho_scale=2.5; C.location=(0,0,6)
S.render.filepath='/tmp/claude-0/s/168265060195/scratchpad/cem/pilot/muhur.png'; bpy.ops.render.render(write_still=True)

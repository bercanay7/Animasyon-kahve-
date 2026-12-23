import bpy, math, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=40; S.cycles.use_denoising=True; S.render.film_transparent=True; S.render.resolution_x=S.render.resolution_y=640; S.view_settings.view_transform='Standard'
m=bpy.data.materials.new('altin'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.86,.50,.11,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.33
R=150; N=720; V=[]; F=[]; rg=np.random.default_rng(2)
def h(r,a):
    z=.0
    if r>.93: z=.05*math.sqrt(max(0,1-((r-.93)/.07)**2))+.0
    else: z=.05*max(0,1-abs(r-.915)/.02)
    for rr,n,s in ((.81,56,.030),):
        k=round(a/(2*math.pi)*n)*2*math.pi/n; d=math.hypot(r*math.cos(a)-rr*math.cos(k),r*math.sin(a)-rr*math.sin(k)); z+=.045*math.sqrt(max(0,1-(d/s)**2))
    if r<.72:
        for f,g in ((0,.0),(math.pi/7,.0)):
            q=.42+.22*math.cos(7*(a+f)); z+=.038*max(0,1-abs(r-q)/.032)**.6
        z+=.045*math.sqrt(max(0,1-(r/.11)**2))
    return z+.004*math.sin(a*3+r*7)+.003*math.sin(a*11-r*19)
V.append((0,0,h(0,0)))
for i in range(1,R+1):
    r=i/R
    for j in range(N): a=2*math.pi*j/N; k=1+.012*math.sin(3*a+1)+.007*math.sin(7*a); V.append((r*k*math.cos(a),r*k*math.sin(a),h(r,a)))
for j in range(N): F.append((0,1+j,1+(j+1)%N))
for i in range(R-1):
    p=1+i*N
    for j in range(N): F.append((p+j,p+N+j,p+N+(j+1)%N,p+(j+1)%N))
me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('m',me); S.collection.objects.link(o); me.materials.append(m)
for p in me.polygons: p.use_smooth=True
def isik(loc,rot,g,s,c):
    l=bpy.data.lights.new('l','AREA'); l.energy=g; l.size=s; l.color=c; q=bpy.data.objects.new('l',l); q.location=loc; q.rotation_euler=rot; S.collection.objects.link(q)
isik((-3,2.6,1.8),(math.radians(-55),math.radians(-52),0),330,1.4,(1,.93,.8)); isik((3,-2.5,1.6),(math.radians(55),math.radians(55),0),70,2,(1,.6,.35)); isik((0,0,7),(0,0,0),130,4,(1,.9,.75))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.20,.12,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
c=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',c); S.collection.objects.link(C); S.camera=C; c.type='ORTHO'; c.ortho_scale=2.12; C.location=(0,0,6)
S.render.filepath='/tmp/claude-0/s/168265060195/scratchpad/cem/pilot/sikke.png'; bpy.ops.render.render(write_still=True)

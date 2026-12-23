"""Kırmızı başlıklı kız: MakeHuman çekirdek ağı ve şekil hedefleri (CC0) üstüne ten, göz, kirpik, kaş, saç, yün başlık. Eksen: x ileri, y yan, z yukarı, birim 10 cm.
kur(S, veri_klasoru, bakis=(x,y,z) göz hedefi yerel eksende)"""
import bpy, numpy as np, gzip, math, os, json, mathutils
from mathutils.bvhtree import BVHTree
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
from kurt_kur import ag, malz, dugum, kabart, loft
T = 'targets/'
KARISIM = {'macrodetails/caucasian-female-child': .8, 'macrodetails/caucasian-female-baby': .2, 'macrodetails/universal-female-child-averagemuscle-averageweight': .80, 'macrodetails/universal-female-baby-averagemuscle-averageweight': .20,
  'expression/units/caucasian/eyebrows-left-inner-up': .75, 'expression/units/caucasian/eyebrows-right-inner-up': .75, 'expression/units/caucasian/eye-left-opened-up': .12, 'expression/units/caucasian/eye-right-opened-up': .12,
  'expression/units/caucasian/mouth-open': .03, 'expression/units/caucasian/mouth-part-later': .10, 'eyes/l-eye-scale-incr': .35, 'eyes/r-eye-scale-incr': .35, 'nose/nose-scale-horiz-decr': .25, 'nose/nose-point-up': .2, 'cheek/l-cheek-volume-incr': .25, 'cheek/r-cheek-volume-incr': .25, 'mouth/mouth-lowerlip-volume-decr': .4, 'mouth/mouth-upperlip-volume-decr': .7, 'mouth/mouth-scale-horiz-incr': .3, 'mouth/mouth-upperlip-height-decr': .35}
ASIN = 2            # dudak boyası kaç halka daralır
def oku(kl, karisim):
    V, F, g = [], {}, None
    for l in open(f'{kl}/3dobjs/base.obj'):
        if l.startswith('v '): V.append(l.split()[1:4])
        elif l.startswith('g '): g = l[2:].strip()
        elif l.startswith('f '): F.setdefault(g, []).append([int(t.split('/')[0])-1 for t in l.split()[1:]])
    V = np.array(V, float)
    for ad, w in karisim.items():
        for l in gzip.open(f'{kl}/{T}{ad}.target.gz', 'rt'):
            t = l.split()
            if len(t) == 4 and t[0] != '#': V[int(t[0])] += w*np.array(t[1:], float)
    return V[:, [2, 0, 1]], F
def altbol(V, F, kez=2):
    me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], [list(f) for f in F]); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = kez
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); W = np.empty(len(e.vertices)*3, np.float32); e.vertices.foreach_get('co', W); L = np.empty(len(e.loops), np.int32); e.loops.foreach_get('vertex_index', L); bpy.data.objects.remove(o); return W.reshape(-1, 3).astype(float), L.reshape(-1, 4)
def tel(S, ad, Q, r, C, kok, rough=.3, coat=.1):
    n, M = Q.shape[:2]; cu = bpy.data.hair_curves.new(ad); cu.add_curves([M]*n); cu.attributes['position'].data.foreach_set('vector', Q.astype(np.float32).ravel()); at = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.broadcast_to(r, (n, M)).astype(np.float32).ravel())
    C = np.broadcast_to(C, (n, M, 3)); cu.attributes.new('renk', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.concatenate([C, np.ones((n, M, 1))], 2).astype(np.float32).ravel()); m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    h = dugum(nt, 'ShaderNodeBsdfHairPrincipled', {'Roughness': rough, 'Radial Roughness': .4, 'Coat': coat}); h.parametrization = 'COLOR'; nt.links.new(dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color'], h.inputs['Color']); nt.links.new(h.outputs[0], dugum(nt, 'ShaderNodeOutputMaterial').inputs['Surface']); cu.materials.append(m)
    o = bpy.data.objects.new(ad, cu); S.collection.objects.link(o); o.parent = kok; return o
yum = lambda v, a, b: np.clip((v-a)/(b-a), 0, 1)**2*(3-2*np.clip((v-a)/(b-a), 0, 1))
def kur(S, kl, bakis=(10, 0, 0), karisim=KARISIM, omuz=1., kes=None, basliksiz=False, tohum=5):
    rs = np.random.RandomState(tohum); kok = bpy.data.objects.new('kiz', None); S.collection.objects.link(kok); V0, G = oku(kl, karisim); el, er = [V0[np.unique(np.array(G[f'helper-{s}-eye']))] for s in 'lr']; ml, mr = [(e.max(0)+e.min(0))/2 for e in (el, er)]; gr = (el.max(0)-el.min(0))[2]/2
    OLC = 1.36; M0 = (ml+mr)/2; V0 = (V0-M0)*OLC; ml, mr, gr = (ml-M0)*OLC, (mr-M0)*OLC, gr*OLC; O_ = 'joint-mouth'; ag_ = V0[np.unique(np.array(G[O_]))].mean(0); boyun = V0[np.unique(np.array(G['joint-neck']))].mean(0)            # yerel sıfır: iki gözün ortası
    F = [f for f in G['body'] if V0[f, 2].mean() > boyun[2]-.22 and abs(V0[f, 1].mean()) < (.50 if V0[f, 2].mean() < -.95 else 1.2)]; ix = np.unique(np.array(F)); yeni = np.full(len(V0), -1); yeni[ix] = np.arange(len(ix)); V, Fq = altbol(V0[ix], [[yeni[a] for a in f] for f in F]); x, y, z = V.T; a = np.abs(y)
    print('goz', ml, gr, 'agiz', ag_, 'boyun', boyun, 'kafa', V.min(0), V.max(0))
    bvh = BVHTree.FromPolygons(V.tolist(), Fq.tolist()); me_n = None
    # --- ten rengi
    e = ml[1]; c = np.tile([.61, .345, .245], (len(V), 1)); k = lambda p, r: np.exp(-((x-p[0])/9)**2-((a-p[1])/r[0])**2-((z-p[2])/r[1])**2)*yum(x, -.6, .1); kat = lambda c, w, r: c+(np.array(r)-c)*w[:, None]
    c = kat(c, .30*k((0, e+.12, ag_[2]*.62), (.24, .17)), [.62, .20, .15]); c = kat(c, .20*k((0, 0, ag_[2]*.55), (.12, .09)), [.62, .21, .16]); c = kat(c, .12*k((0, 0, ag_[2]*1.65), (.20, .10)), [.62, .22, .16]); c = kat(c, .18*k((0, e, -.02), (.26, .15)), [.46, .19, .15]); c = kat(c, yum(a, .62, .75)*.4*(x < 0), [.62, .2, .14])
    L_ = {int(q) for q in json.load(gzip.open(f'{kl}/uv_layers/lips_solid.json.gz'))}; kom = [set() for _ in V0]; [kom[v].add(q) for q, f in enumerate(G['body']) for v in f]
    for _ in range(ASIN): L_ = {q for q in L_ if q < len(G['body']) and all(kom[v] <= L_ for v in G['body'][q])}
    fi_ = [q for q, f in enumerate(G['body']) if V0[f, 2].mean() > boyun[2]-.22 and abs(V0[f, 1].mean()) < (.50 if V0[f, 2].mean() < -.95 else 1.2)]; pw = np.repeat([float(q in L_) for q in fi_], len(Fq)//len(fi_)); w = np.zeros(len(V)); say_ = np.zeros(len(V))      # alt bölme yüz sırasını korur
    for k4 in range(4): np.add.at(w, Fq[:, k4], pw); np.add.at(say_, Fq[:, k4], 1.)
    w /= say_
    for _ in range(3):
        pw = w[Fq].mean(1); w = np.zeros(len(V))
        for k4 in range(4): np.add.at(w, Fq[:, k4], pw)
        w /= say_
    c = kat(c, w*.75, [.54, .17, .145])
    m, b, nt = malz('kizten', Roughness=.52, Subsurface_Weight=.8, Subsurface_Scale=.045, Coat_Weight=.04, Coat_Roughness=.30); b.inputs['Subsurface Radius'].default_value = (1, .34, .18); tc = dugum(nt, 'ShaderNodeTexCoord').outputs['Object']; at = dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color']
    vo = dugum(nt, 'ShaderNodeTexVoronoi', {'Vector': tc, 'Scale': 13.}); le = dugum(nt, 'ShaderNodeMapRange', {'Value': vo.outputs['Distance'], 'From Min': .10, 'From Max': .24, 'To Min': 1., 'To Max': 0.}); sel = dugum(nt, 'ShaderNodeSeparateColor', {'Color': vo.outputs['Color']}); se = dugum(nt, 'ShaderNodeMapRange', {'Value': sel.outputs[0], 'From Min': .45, 'From Max': .9}); cl = dugum(nt, 'ShaderNodeAttribute', attribute_name='cil').outputs['Fac']
    m1 = dugum(nt, 'ShaderNodeMath', {0: le.outputs[0], 1: se.outputs[0]}, operation='MULTIPLY'); m2 = dugum(nt, 'ShaderNodeMath', {0: m1.outputs[0], 1: cl}, operation='MULTIPLY'); mx = dugum(nt, 'ShaderNodeMix', data_type='RGBA'); nt.links.new(m2.outputs[0], mx.inputs[0]); nt.links.new(at, mx.inputs[6]); mx.inputs[7].default_value = (.30, .115, .055, 1); no = dugum(nt, 'ShaderNodeTexNoise', {'Vector': tc, 'Scale': 6., 'Detail': 6.}); hv = dugum(nt, 'ShaderNodeHueSaturation', {'Color': mx.outputs[2]}); mr_ = dugum(nt, 'ShaderNodeMapRange', {'Value': no.outputs[0], 'To Min': .82, 'To Max': 1.18}); nt.links.new(mr_.outputs[0], hv.inputs['Value']); nt.links.new(hv.outputs[0], b.inputs['Base Color'])
    kabart(nt, b, [('ShaderNodeTexVoronoi', 60., .10), ('ShaderNodeTexNoise', 28., .10)]); [setattr(n.inputs['Distance'], 'default_value', .012) for n in nt.nodes if n.bl_idname == 'ShaderNodeBump']
    ag(S, 'kizten', V, Fq, m, kok, {'renk': c, 'cil': 1.0*k((0, e*.75, ag_[2]*.42), (.42, .20))*(1-w)})
    # --- gözler
    for mm in (ml, mr):
        n = np.array(bakis, float)-mm; n /= np.linalg.norm(n); u = np.cross([0, 0, 1.], n); u /= np.linalg.norm(u); v = np.cross(n, u); th = np.linspace(0, np.pi, 90)[:, None]; ph = np.linspace(0, 2*np.pi, 128, endpoint=False)[None]; Th = th*np.ones_like(ph); r = gr*.965; ir = .57
        cuk = np.where(Th < ir, 1-.13*np.cos(Th/ir*np.pi/2)**.8*(1-.0), 1.); yon = np.cos(Th)[..., None]*n+(np.sin(Th)*np.cos(ph))[..., None]*u+(np.sin(Th)*np.sin(ph))[..., None]*v; H = mm+r*cuk[..., None]*yon; Vg, Fg = loft(H); w_ = Th.ravel(); f = np.tile(ph, (90, 1)).ravel()
        lif = .5+.5*np.sin(f*41+3*np.sin(f*4))*np.sin(f*19+w_*14); hal = np.exp(-((w_-.23)/.07)**2)[:, None]; am = np.array([.018, .072, .075])*(.45+1.0*lif[:, None])*(1-hal)+np.array([.30, .20, .07])*hal; am = am*(1-yum(w_, ir-.10, ir)[:, None]*.85); ak = np.array([.70, .66, .63])*(1-.0*w_[:, None])+np.array([.0, -.22, -.24])*yum(w_, .75, 1.3)[:, None]*.7
        t_ = yum(w_, ir-.015, ir+.035)[:, None]; cc = am*(1-t_)+ak*t_; cc = np.where(w_[:, None] < .20, .002, cc); m, b, nt = malz('kizgoz', Roughness=.35, Subsurface_Weight=.15, Subsurface_Scale=.02); nt.links.new(dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color'], b.inputs['Base Color']); ag(S, 'kizgoz', Vg, Fg[:, ::-1], m, kok, {'renk': cc})
        H2 = mm+gr*(.985+.075*np.where(Th < .68, np.cos(np.clip(Th/.68, 0, 1)*np.pi/2)**1.5, 0))[..., None]*yon; o = ag(S, 'kizkornea', loft(H2)[0], Fg[:, ::-1], malz('kizkornea', Roughness=0., Transmission_Weight=1., IOR=1.35)[0], kok); o.visible_shadow = False
    # --- kirpik: yardımcı şeridin göze yakın kenarından uzak kenarına
    Q = []
    for s, mm in (('l', ml), ('r', mr)):
        for n_, adet in (('1', 5), ('2', 5)):
            for f in G[f'helper-{s}-eyelashes-{n_}']:
                p = V0[f]; o_ = np.argsort(np.linalg.norm(p-mm, axis=1)); i0, i1, d0, d1 = p[o_[0]], p[o_[1]], p[o_[2]], p[o_[3]]
                if np.linalg.norm(d0-i0)+np.linalg.norm(d1-i1) > np.linalg.norm(d1-i0)+np.linalg.norm(d0-i1): d0, d1 = d1, d0
                n = adet if p[:, 2].mean() > mm[2] else int(rs.rand() < .55); t = rs.rand(n)[:, None]; A = i0+(i1-i0)*t; B = d0+(d1-d0)*t+rs.normal(0, .012, (n, 3)); ust = A[:, 2].mean() > mm[2]-.01; ss = np.linspace(0, 1, 6)[None, :, None]; b_ = A[:, None]+(B-A)[:, None]*ss*(1.0 if ust else .28)*rs.uniform(.7, 1.1, (n, 1, 1)); b_[..., 2] += (1 if ust else -1)*.060*ss[..., 0]**2; Q.append(b_)
    Q = np.concatenate(Q); ss = np.linspace(0, 1, 6); tel(S, 'kirpik', Q, .0021*(1-.8*ss)[None], [.012, .008, .006], kok)
    # --- kaş
    Q = []
    for s in (1, -1):
        n = 520; u = rs.rand(n)**.9; Y = s*(e-.17+.52*u); Z = .275+.10*np.sin(np.clip(u*1.15, 0, 1)*np.pi*.62)-.07*yum(u, .7, 1)+.05*(1-u)+np.clip(rs.normal(0, 1, n), -1.7, 1.7)*(.024*(1-u*.72)); ag1 = np.stack([np.full(n, .25), s*(.35+.75*u), .75-1.15*u+rs.normal(0, .12, n)], 1)
        for i in range(n):
            h = bvh.ray_cast(mathutils.Vector((3, Y[i], Z[i])), mathutils.Vector((-1, 0, 0)))
            if h[0] is None: continue
            p, nn = np.array(h[0]), np.array(h[1]); nn *= np.sign(nn[0]); d = ag1[i]-nn*(ag1[i]@nn); d /= np.linalg.norm(d); ss = np.linspace(0, 1, 5)[:, None]; Q.append(p+d*ss*.115*rs.uniform(.7, 1.2)+nn*(.004+.022*ss-.016*ss**2))
    tel(S, 'kas', np.array(Q), .0015*(1-.8*np.linspace(0, 1, 5))[None], [.13, .065, .035], kok)
    # --- kafa uzaklık alanı (saç çarpışması)
    lo, hi, N = np.array([-2.3, -1.9, -2.6]), np.array([1.5, 1.9, 1.9]), (44, 44, 52); ek = [np.linspace(lo[i], hi[i], N[i]) for i in range(3)]; P = np.stack(np.meshgrid(*ek, indexing='ij'), -1).reshape(-1, 3); D = np.empty(len(P)); GN = np.empty((len(P), 3))
    for i, p in enumerate(P): q, nn, _, d = bvh.find_nearest(mathutils.Vector(p)); v = p-np.array(q); D[i] = d*(1 if v@np.array(nn) > 0 else -1)
    if D[0] < 0: D = -D
    D[P[:, 2] < -1.05] = .5; D = D.reshape(N); alan = lambda p: map_coordinates(D, ((p-lo)/(hi-lo)*(np.array(N)-1)).T, order=1, mode='nearest')
    def egim(p): h = .06; return np.stack([alan(p+np.eye(3)[i]*h)-alan(p-np.eye(3)[i]*h) for i in range(3)], 1)/(2*h)
    # --- saç: tepeden ayrılır, yüzün iki yanından dalgalanarak iner
    ust = V[:, 2].max(); fN = np.cross(V[Fq[:, 1]]-V[Fq[:, 0]], V[Fq[:, 2]]-V[Fq[:, 0]]); O = V[Fq].mean(1); al = np.linalg.norm(fN, axis=1); hat = ust*.60-.42*np.abs(O[:, 1])**1.4; ok = (O[:, 2] > np.where(O[:, 0] > -.55, hat, -.2-.0*O[:, 0]))&(O[:, 0] < .75); n = 90000; i = rs.choice(len(O), n, p=al*ok*(1+2.5*(O[:, 0] > -.9))/(al*ok*(1+2.5*(O[:, 0] > -.9))).sum()); p = V[Fq[i]]; w_ = rs.dirichlet([1, 1, 1, 1], n); p = (p*w_[..., None]).sum(1)
    s = np.where(p[:, 1]+rs.normal(0, .015, n) > 0, 1., -1.); d = np.stack([-.25-.2*rs.rand(n)+0*s, s*1.0, .10+0*s], 1); M = 30; ad = .092*rs.uniform(.8, 1.12, n)[:, None]; Q = [p]; hedefy = s*(.60+.16*rs.rand(n)); hedefx = -.10+.36*rs.rand(n)
    for j in range(M-1):
        g = np.stack([(hedefx-p[:, 0])*.10, (hedefy-p[:, 1])*.10, np.full(n, -.20)], 1); d = d*.90+g; d /= np.linalg.norm(d, axis=1)[:, None]; q = p+d*ad; u = alan(q); sinir = .045+.05*(j/8 if j < 8 else 1); it = np.clip(sinir-u, 0, .2); q = q+egim(q)*it[:, None]; d = (q-p)/(np.linalg.norm(q-p, axis=1)[:, None]+1e-6); p = q; Q.append(p)
    Q = np.stack(Q, 1); kum = rs.choice(n, 420, replace=False); _, kk = cKDTree(Q[kum, 8]).query(Q[:, 8]); k_ = kum[kk]; ss = np.linspace(0, 1, M)[None, :, None]; Q = Q+(Q[k_]-Q)*yum(ss, .12, .7)*rs.uniform(.45, .88, (n, 1, 1)); fz = rs.rand(420)[kk][:, None]*6.28+rs.normal(0, .12, n)[:, None]; fr = (2.3+rs.rand(420)[kk])[:, None]; dal = yum(ss[..., 0], .15, .5)*.075; a_ = fz+ss[..., 0]*fr*6.28
    Q[..., 0] += dal*np.sin(a_); Q[..., 1] += dal*np.cos(a_)*.8; Q += rs.normal(0, .010, (n, 1, 3))*ss; C = np.array([.115, .050, .022])*rs.lognormal(0, .28, (n, 1, 1))*(1+.9*ss)*np.exp(rs.normal(0, .2, 420))[kk][:, None, None]; C = np.broadcast_to(C, Q.shape); tamam = (np.abs(Q[..., 1]).max(1) < .93)&(True if kes is None else ~kes(Q[:, -1]))&(Q[..., 0].min(1) > -1.35)&(np.abs(np.diff(Q, axis=1)).max((1, 2)) < .16); Q, C = Q[tamam], C[tamam]; print('sac', len(Q)); tel(S, 'sac', Q, (.0052*(1-.55*ss[..., 0]**3)), np.clip(C, 0, .8), kok, .26, .2)

    if basliksiz: return kok
    # --- yün başlık: yüz açıklığından enseye giden halkalar, altta pelerin
    nU, nV = 150, 260; U = np.linspace(0, 1, nU)[:, None]; fi = np.linspace(-1, 1, nV)[None]; t = np.abs(fi); sg = np.sign(fi)
    onx = .66-.76*t**1.8; W_ = .98+.30*np.sin(U*np.pi*.75)-.42*U**3; Hh = ust-.08+.42*np.sin(np.clip(U*1.25, 0, 1)*np.pi*.62)-.45*U**2.5       # yan açıklık, tepe yüksekliği
    th = t*np.pi*.80; yan = th < np.pi/2; c1 = np.cos(np.minimum(th, np.pi/2)); yy = sg*W_*np.sin(np.minimum(th, np.pi/2))**.82; zz = np.where(yan, -.15+(Hh+.15)*c1**.85, -.15-(th-np.pi/2)*2.25); zz = np.broadcast_to(zz, (nU, nV)).copy(); xx = onx-U*(1.95+.25*np.cos(th))
    al_ = yum(-zz, .55, 1.12); psi = .05+U*(np.pi-.05); R_ = .50+.85*yum(-zz, 1.05, 1.75)+.30*yum(-zz, 1.7, 2.3); R_ = .50+(R_-.50)*omuz; cx = -.52; yc = sg*R_*1.05*np.sin(psi); xc = cx+R_*np.cos(psi)*.92; zc = zz-.34*np.sin(psi)**2*yum(-zz, 1.0, 1.6)      # boyunda büzülen pelerin
    yy = yy+(yc-yy)*al_; xx = xx+(xc-xx)*al_; zz = zz+(zc-zz)*al_
    kv = (.045*np.sin(fi*9+U*7+1.2*np.sin(U*5))*yum(U, .05, .3)+.035*np.sin(fi*17-U*11+2)*yum(U, .1, .4))*(1-al_)+al_*(.045+.05*yum(-zz, 1.3, 2.2))*np.sin(psi*13+1.6*np.sin(psi*3+zz)+sg*.7)
    H = np.stack([xx+kv*np.cos(psi)*al_+kv*.6*(1-al_), yy*(1+kv*(1-al_))+sg*kv*np.sin(psi)*al_, zz+kv*np.cos(th)*(1-al_)], -1); ken = .055*np.exp(-(U/.03)**2)*(1-al_)
    H[..., 1] += sg*ken*np.sin(th); H[..., 2] += ken*np.cos(np.minimum(th, np.pi/2)); i = np.arange((nU-1)*(nV)).reshape(nU-1, nV)[:, :-1]; Fh = np.stack([i, i+1, i+nV+1, i+nV], -1).reshape(-1, 4); Vh = H.reshape(-1, 3)
    if kes is not None: Fh = Fh[~kes(Vh[Fh].mean(1))]
    m, b, nt = malz('yun', Roughness=.92, Sheen_Weight=.08, Sheen_Roughness=.4); no = dugum(nt, 'ShaderNodeTexNoise', {'Vector': dugum(nt, 'ShaderNodeTexCoord').outputs['Object'], 'Scale': 5., 'Detail': 8.}); ra = dugum(nt, 'ShaderNodeValToRGB', {'Fac': no.outputs[0]}); ra.color_ramp.elements[0].color = (.30, .003, .005, 1); ra.color_ramp.elements[1].color = (.68, .010, .012, 1); nt.links.new(ra.outputs[0], b.inputs['Base Color']); kabart(nt, b, [('ShaderNodeTexNoise', 40., .5), ('ShaderNodeTexVoronoi', 34., .5)]); [setattr(n.inputs['Distance'], 'default_value', .02) for n in nt.nodes if n.bl_idname == 'ShaderNodeBump']
    o = ag(S, 'yun', Vh, Fh, m, kok); so = o.modifiers.new('k', 'SOLIDIFY'); so.thickness = .055; so.offset = 0; su = o.modifiers.new('s', 'SUBSURF'); su.levels = su.render_levels = 1
    ip = malz('bag', Base_Color=(.12, .002, .004, 1), Roughness=.7)[0]
    for P_ in ([(-.02, -.10, -1.13), (.06, 0, -1.10), (-.02, .10, -1.13)], [(.05, 0, -1.11), (.12, .20, -1.02), (.10, .30, -1.12), (.05, 0, -1.12)], [(.05, 0, -1.11), (.12, -.20, -1.02), (.10, -.30, -1.12), (.05, 0, -1.12)], [(.05, 0, -1.11), (.14, .07, -1.35), (.24, .12, -1.62)], [(.05, 0, -1.11), (.15, -.06, -1.36), (.26, -.10, -1.70)]):
        cv = bpy.data.curves.new('bag', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = .024; cv.bevel_resolution = 4; sp = cv.splines.new('NURBS'); sp.points.add(len(P_)-1); sp.use_endpoint_u = True; sp.order_u = 3; [setattr(q, 'co', (*c_, 1)) for q, c_ in zip(sp.points, P_)]; cv.materials.append(ip); o = bpy.data.objects.new('bag', cv); S.collection.objects.link(o); o.parent = kok
    # yün tüyü
    n = 60000; i = rs.randint(0, len(Fh), n); p = (Vh[Fh[i]]*rs.dirichlet([1, 1, 1, 1], n)[..., None]).sum(1); nn = np.cross(Vh[Fh[i, 1]]-Vh[Fh[i, 0]], Vh[Fh[i, 3]]-Vh[Fh[i, 0]]); nn /= np.linalg.norm(nn, axis=1)[:, None]; nn *= np.sign((nn*(p-[-.6, 0, 0])).sum(1))[:, None]; r_ = rs.normal(0, 1, (n, 3)); ss = np.linspace(0, 1, 5)[None, :, None]; Q = p[:, None]+nn[:, None]*(.024+.022*ss)+r_[:, None]*.020*ss+rs.normal(0, .010, (n, 5, 3))*ss; tel(S, 'yuntuy', Q, .0028*(1-.5*ss[..., 0]), np.array([.58, .008, .010])*rs.lognormal(0, .25, (n, 1, 1)), kok, .6, 0)
    return kok

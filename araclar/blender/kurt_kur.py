"""Kurt başını sahneye kurar: ten, göz, diş, dil, salya, kürk (tel tel eğri). Ağ kurt_govde.py'den gelir. kur(S, npz, tel=250000)"""
import bpy, numpy as np, math, mathutils
from scipy.spatial import cKDTree
import kurt_govde as G
def ag(S, ad, V, F, mat, kok, ozn={}):
    me = bpy.data.meshes.new(ad); me.vertices.add(len(V)); me.vertices.foreach_set('co', np.asarray(V, np.float32).ravel()); F = np.asarray(F, np.int32); k = F.shape[1]
    me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth()
    for n, v in ozn.items():
        v = np.asarray(v, np.float32)
        if v.ndim == 1: me.attributes.new(n, 'FLOAT', 'POINT').data.foreach_set('value', v)
        else: me.attributes.new(n, 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[v, np.ones(len(v))].astype(np.float32).ravel())
    me.materials.append(mat); o = bpy.data.objects.new(ad, me); S.collection.objects.link(o); o.parent = kok; return o
def malz(ad, **g):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    for k, v in g.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m, b, m.node_tree
def dugum(nt, tip, gir={}, **oz):
    n = nt.nodes.new(tip)
    for k, v in oz.items(): setattr(n, k, v)
    for k, v in gir.items():
        if hasattr(v, 'bl_idname'): nt.links.new(v, n.inputs[k])
        else: n.inputs[k].default_value = v
    return n
def kabart(nt, b, parca):                   # parca: [(tür, ölçek, güç)]
    son = None
    for tip, olc, guc in parca:
        t = dugum(nt, 'ShaderNodeTexCoord'); n = dugum(nt, tip, {'Vector': t.outputs['Object'], 'Scale': olc}); h = n.outputs[0]
        k = dugum(nt, 'ShaderNodeBump', {'Height': h, 'Strength': guc, 'Distance': .1}); 
        if son: nt.links.new(son.outputs[0], k.inputs['Normal'])
        son = k
    nt.links.new(son.outputs[0], b.inputs['Normal'])
def loft(H): n, k = H.shape[:2]; i = np.arange((n-1)*k).reshape(n-1, k); j = np.roll(i, -1, 1); return H.reshape(-1, 3), np.stack([i, j, j+k, i+k], -1).reshape(-1, 4)
def dis(kok_, yon, on, boy, a, b, egri, uc=1.5):       # kök, uzama yönü, ön-arka eksen, boy, yarı en, yarı kalınlık, geriye kıvrım
    yan = np.cross(yon, on); t = np.r_[np.linspace(-.25, .9, 15), .94, .97, .99, 1.0]; tt = np.clip(t, 0, 1); r = np.maximum((1-tt**uc)**.78, .015); th = np.linspace(0, 2*np.pi, 20, endpoint=False)
    m = np.outer(t*boy, yon)-np.outer(egri*boy*tt**1.8, on); H = kok_+m[:, None]+(np.cos(th)[None]*(r*a)[:, None])[..., None]*on+(np.sin(th)[None]*(r*b)[:, None])[..., None]*yan; return loft(H)+(np.repeat(t, 20),)
def kur(S, npz, tel=250000, tohum=3):
    d = np.load(npz); V, F = d['V'].astype(float), d['F']; kok = bpy.data.objects.new('kurt', None); S.collection.objects.link(kok); rs = np.random.RandomState(tohum)
    ay = np.abs(V[:, 1]); q = d['q']; agz, bur, R = d['agiz'], d['burun'], d['goz']; ic = np.clip((agz-.35)*2.2, 0, 1)
    # --- ten
    dud = (np.clip((np.abs(V[:, 1])-(G.genis(np.where(q[:, 2] < -.2, np.where(V[:, 2] < -.8, q[:, 0], V[:, 0]), V[:, 0]))-.22))/.15, 0, 1))*(1-np.clip(d['diseti']*1.6, 0, 1)); ic = ic*(1-dud*(V[:, 0] > -7))
    dn = np.stack([V[:, 0]*.9, V[:, 1], V[:, 2]], 1); pig = np.clip(np.sin(V[:, 0]*1.1+1.7*np.sin(V[:, 1]*1.3))*np.sin(V[:, 2]*1.4+V[:, 1])*2-.7, 0, 1)*.6
    derin = np.clip((4-V[:, 0]*.5-q[:, 0]*.5)/11, 0, 1); et = np.array([.36, .05, .05])*(1-.72*derin[:, None]); et = et*(1-.55*pig[:, None]*(1-d['diseti'][:, None])); et = et*(1-d['diseti'][:, None]*.6)+np.array([.42, .085, .085])*d['diseti'][:, None]*.6
    ten = np.tile([.030, .026, .025], (len(V), 1)); c = ten*(1-ic[:, None])+et*ic[:, None]; c = np.where(bur[:, None] > .5, [.012, .011, .012], c)
    m, b, nt = malz('ten', Roughness=.42, Subsurface_Weight=.12, Subsurface_Scale=.35, Coat_Weight=.0); b.inputs['Subsurface Radius'].default_value = (1, .3, .2)
    nt.links.new(dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color'], b.inputs['Base Color']); isl = dugum(nt, 'ShaderNodeAttribute', attribute_name='islak').outputs['Fac']; nt.links.new(isl, b.inputs['Coat Weight']); b.inputs['Coat Roughness'].default_value = .09
    kabart(nt, b, [('ShaderNodeTexVoronoi', 5.5, .22), ('ShaderNodeTexNoise', 9., .25)]); ag(S, 'ten', V, F, m, kok, {'renk': c, 'islak': np.clip(ic+bur*.8, 0, 1)})
    # --- göz
    for s in (1, -1):
        n = G.N0*[1, s, 1]; hedef = getattr(kur, 'bakis', None); n = n if hedef is None else hedef/np.linalg.norm(hedef)*.55+n*.45; n /= np.linalg.norm(n); u = np.cross([0, 0, 1.], n); u /= np.linalg.norm(u); v = np.cross(n, u)
        th = np.linspace(0, np.pi, 70)[:, None]; ph = np.linspace(0, 2*np.pi, 96, endpoint=False)[None]; T = th*np.ones_like(ph); r = G.GR-.04
        H = G.GOZ*[1, s, 1]+r*(np.cos(T)[..., None]*n+(np.sin(T)*np.cos(ph))[..., None]*u+(np.sin(T)*np.sin(ph))[..., None]*v); Vg, Fg = loft(H); w = T.ravel(); f = np.tile(ph, (70, 1)).ravel()
        iris = .66; lif = .5+.5*np.sin(f*37+3*np.sin(f*5))*np.sin(f*23+w*20); am = np.array([.95, .50, .05])*(0.55+.65*lif[:, None])*(1.15-.5*np.clip(w/iris, 0, 1)[:, None]); am = am*(1-np.clip((w-.55)/.1, 0, 1)[:, None]*.93)
        c = np.where(w[:, None] < iris, am, [.16, .10, .07]); c = np.where(w[:, None] < .20, .003, c)
        m, b, nt = malz('goz', Roughness=.25, Coat_Weight=1., Coat_Roughness=.01, Emission_Strength=.35); at = dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color']; nt.links.new(at, b.inputs['Base Color']); nt.links.new(at, b.inputs['Emission Color'])
        ag(S, 'goz', Vg, Fg[:, ::-1], m, kok, {'renk': c})
        # saydam tabaka
        kr = np.where(T < .72, .20*np.cos(np.clip(T/.72, 0, 1)*np.pi/2)**1.3, 0)+.025; H2 = H+(H-G.GOZ*[1, s, 1])/r*kr[..., None]; m2 = malz('kornea', Roughness=.0, Transmission_Weight=1., IOR=1.33)[0]; o = ag(S, 'kornea', loft(H2)[0], Fg[:, ::-1], m2, kok); o.visible_shadow = False
    # --- dişler
    dV, dF, dT = [], [], []; no = 0
    def ekle(x):
        nonlocal no; dV.append(x[0]); dF.append(x[1]+no); dT.append(x[2]); no += len(x[0])
    def yer(x, ust):                        # yay üstünde nokta ve teğet; x > merkez ise açıyla
        xc, a, ice = G.UYAY if ust else G.AYAY; w = float(G.genis(min(x, xc)))-ice
        if x <= xc: return np.array([x, w, .05 if ust else -.25]), np.array([1., 0, 0])
        s_ = math.asin(min((x-xc)/a, 1)); t = np.array([a*math.cos(s_), -w*math.sin(s_), 0]); return np.array([x, w*math.cos(s_), .05 if ust else -.25]), t/np.linalg.norm(t)
    UST = [(13.53, .62, .27, .24, .1), (13.28, .75, .30, .26, .1), (12.75, 1.15, .36, .32, .22), (11.35, 3.5, .74, .56, .28), (9.35, .75, .48, .27, .1), (7.75, 1.0, .72, .33, .08), (5.95, 1.2, .85, .36, .08), (3.6, 1.75, 1.15, .48, .1), (1.4, .85, .75, .5, 0)]
    ALTD = [(12.43, .5, .22, .2, .05), (12.2, .6, .25, .22, .08), (11.85, .75, .28, .24, .1), (10.75, 3.0, .66, .52, .24), (8.2, .7, .45, .26, .05), (6.6, .95, .66, .32, .05), (4.9, 1.1, .78, .34, .05), (2.5, 1.55, 1.1, .45, .05), (.2, .7, .7, .45, 0)]
    for ustte, L in ((1, UST), (0, ALTD)):
        for x, boy, a, b_, e in L:
            p, t = yer(x, ustte); dis_ = np.cross([0, 0, 1.], t); dis_ *= np.sign(dis_[1]) if abs(dis_[1]) > .05 else 1
            for s in (1, -1):
                y = np.array([0, 0, -1. if ustte else 1.])+dis_*.10+rs.normal(0, .035, 3); y /= np.linalg.norm(y); o_ = t-y*(t@y); o_ /= np.linalg.norm(o_); mir = np.array([1, s, 1])
                P = [dis(p, y, o_, boy*rs.uniform(.92, 1.05), a, b_, e, 1.35 if boy < 2 else 1.7)]
                if .9 < boy < 2: P += [dis(p+o_*k*a*.72, y, o_, boy*.5, a*.42, b_*.8, 0, 1.4) for k in (1, -1)]
                for X in P:
                    v = X[0] if ustte else G.cene_disari(X[0]); ekle((v*mir, X[1] if s > 0 else X[1][:, ::-1], X[2]))
    dV, dF, dT = np.concatenate(dV), np.concatenate(dF), np.concatenate(dT); k = np.clip(dT*1.5, 0, 1)[:, None]**.7; c = np.array([.42, .27, .12])*(1-k)+np.array([.80, .71, .54])*k
    m, b, nt = malz('dis', Roughness=.22, Subsurface_Weight=.35, Subsurface_Scale=.3, Coat_Weight=.7, Coat_Roughness=.05); b.inputs['Subsurface Radius'].default_value = (1, .7, .4); nt.links.new(dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color'], b.inputs['Base Color']); kabart(nt, b, [('ShaderNodeTexNoise', 3.5, .15)]); ag(S, 'dis', dV, dF, m, kok, {'renk': c})
    # --- dil
    n, K = 90, 60; t = np.linspace(0, 1, n); xq = -7+17.6*t; en = 2.55*np.minimum(1, ((1-t)/.16+.0)**.5)*(.82+.18*np.sin(t*3))+.02; zq = -1.0+.75*np.sin(t*np.pi)*.9+.35*np.exp(-((t-.97)/.06)**2); th = np.linspace(0, 2*np.pi, K, endpoint=False); cs, sn = np.cos(th), np.sin(th)
    kal = .62*np.minimum(1, ((1-t)/.1)**.5)+.02; H = np.stack([np.repeat(xq[:, None], K, 1), en[:, None]*cs[None], zq[:, None]+kal[:, None]*np.where(sn > 0, sn-.55*np.exp(-(cs/.16)**2)*sn+.25*cs**2, sn)[None]], -1); H[..., 2] += .10*np.sin(xq[:, None]*1.7+cs*2)*(sn > 0)
    m, b, nt = malz('dil', Base_Color=(.52, .12, .13, 1), Roughness=.35, Subsurface_Weight=.3, Subsurface_Scale=.4, Coat_Weight=.9, Coat_Roughness=.12); b.inputs['Subsurface Radius'].default_value = (1, .25, .2); kabart(nt, b, [('ShaderNodeTexVoronoi', 7., .5), ('ShaderNodeTexNoise', 2., .3)]); v, f = loft(H); ag(S, 'dil', G.cene_disari(v), f, m, kok)
    # --- salya
    m = malz('salya', Roughness=.02, Transmission_Weight=1., IOR=1.33)[0]
    for (a, b_, r) in [((10.9, 2.2, -1.2), (9.9, 2.0, 1.2), .035), ((6.1, 3.2, -.9), (5.2, 3.1, .5), .028), ((3.0, -3.9, -1.2), (2.2, -3.5, .8), .035), ((8.0, -2.9, -.6), (7.1, -2.6, .6), .03)]:
        a = np.array(a); b_ = G.cene_disari(np.array(b_)); t = np.linspace(0, 1, 50)[:, None]; Y = a+(b_-a)*t; Y[:, 0] -= .5*np.sin(np.pi*t[:, 0]); rr = r*(.45+2.2*np.exp(-t/.07)+1.8*np.exp(-(1-t)/.08)+1.3*np.exp(-((t-.42)/.03)**2)); th = np.linspace(0, 2*np.pi, 10, endpoint=False)
        H = Y[:, None]+rr[..., None]*np.stack([np.cos(th), np.sin(th), 0*th], -1)[None]; ag(S, 'salya', *loft(H), m, kok)
    # --- kürk
    P = V[F]; N = np.cross(P[:, 1]-P[:, 0], P[:, 2]-P[:, 0]); al = np.linalg.norm(N, axis=1); N /= al[:, None]+1e-9; O = P.mean(1); say = np.maximum.reduce([ic, bur])[F].max(1); Rg = R[F].min(1)
    ke = G.kulak([O[:, 0], np.abs(O[:, 1]), O[:, 2]]) < .5; ke &= O[:, 2] > 9.2; w = al*(say < .12)*(Rg > G.GR+.42)*(O[:, 0] > -24)*(1+1.6*np.clip((O[:, 0]+2)/8, 0, 1)+1.2*ke); i = rs.choice(len(F), tel, p=w/w.sum())
    r1, r2 = np.sqrt(rs.rand(tel)), rs.rand(tel); B = np.stack([1-r1, r1*(1-r2), r1*r2], 1); p = (P[i]*B[..., None]).sum(1); nr = N[i]
    if (nr*(p-[-6, 0, 3])).sum(1).mean() < 0: nr = -nr
    x, y, z = p.T; s = np.sign(y); a = np.abs(y); qq = np.stack(G.cene_uzayi([x, y, z]), 1); cene = np.clip((-.2-qq[:, 2])*(qq[:, 0] > -3), 0, 1)*(z < 0.5); kul = ke[i]; yum = lambda v, a0, b0: np.clip((v-a0)/(b0-a0), 0, 1)**2*(3-2*np.clip((v-a0)/(b0-a0), 0, 1))
    boy = np.interp(x, [-22, -12, -7, -3, 1, 4, 8, 13], [6.5, 5.6, 3.2, 1.7, .95, .62, .42, .26]); yan = yum(a, 3.6, 6)*yum(-x, -1, 5)*yum(-z, -5, 1); boy = boy*(1+.85*yan); boy = np.where(cene > .5, np.interp(qq[:, 0], [-3, 2, 8, 12], [2.6, 1.25, .6, .45])*(1+.8*yum(-qq[:, 2], 2.2, 3.6)), boy)
    ea = np.array([-.30, .30, 1.0]); ea /= np.linalg.norm(ea); eon = np.array([.78, .52, 0]); eic = kul & ((nr*np.stack([np.full(tel, eon[0]), eon[1]*s, np.zeros(tel)], 1)).sum(1) > .1); boy = np.where(kul, np.where(eic, 1.5, .55), boy)*rs.lognormal(0, .16, tel)
    D = np.stack([-np.ones(tel), s*(.10+.50*yan), -.12-.75*yan-.35*yum(-x, 8, 16)*(z < 6)], 1); D[z > 8] += [0, 0, .12]; g = np.stack([x-G.GOZ[0], a-G.GOZ[1], z-G.GOZ[2]], 1); gR = np.linalg.norm(g, axis=1); g[:, 1] *= s; D += g/gR[:, None]*(1.1*np.exp(-((gR-1.7)/1.1)**2))[:, None]
    cs, sn = math.cos(G.AC), math.sin(G.AC); cy = np.array([-cs, 0, sn])+np.array([-sn, 0, -cs])*.35; D = np.where((cene > .5)[:, None], cy+np.c_[np.zeros(tel), s*.15, np.zeros(tel)], D); D = np.where(kul[:, None], np.stack([np.full(tel, ea[0]), ea[1]*s, np.full(tel, ea[2])], 1)+(-.6*eic)[:, None]*np.stack([np.zeros(tel), s, np.zeros(tel)], 1), D)
    dal = lambda f, fa: np.sin(x*f+1.3*np.sin(z*f*.7+fa))*np.cos(z*f*.9+y*f*.8+fa); D += np.stack([0*x, dal(.8, 1), dal(.7, 4)], 1)*.22; D -= nr*(D*nr).sum(1)[:, None]; D /= np.linalg.norm(D, axis=1)[:, None]+1e-6
    kalk = np.interp(boy, [.2, 1, 4], [.30, .42, .50])*rs.uniform(.7, 1.3, tel); M = 7; t = np.linspace(0, 1, M)[None, :, None]; L = boy[:, None, None]
    Q = p[:, None]+L*(D[:, None]*(t*.92)+nr[:, None]*(kalk[:, None, None]*(t-.55*t**2)*1.25))+np.array([0, 0, -1.])*L*t**2*(.10+.05*(boy[:, None, None] > 2)); Q += (rs.normal(0, .055, (tel, 1, 3))*t**1.5+rs.normal(0, .02, (tel, M, 3))*t)*L
    kum = rs.choice(tel, tel//38, replace=False); _, k = cKDTree(p[kum]).query(p); k = kum[k]; kg = np.clip(boy/1.4, .25, 1)[:, None, None]*rs.uniform(.35, .85, (tel, 1, 1)); Q += (Q[k]-Q)*kg*t**1.4*.8
    # renk: sırt koyu, yan gri, yanak ve gerdan açık; tel boyunca kuşak
    koyu, gri, krem = np.array([.018, .021, .030]), np.array([.085, .086, .095]), np.array([.40, .37, .33]); ust = yum(z-.25*a, 4.6, 8.0); acik = np.clip(yum(-z, -3.0, 1.2)*yum(a, 1.5, 3.6)*yum(x, -14, -4)+cene*.75+.55*np.exp(-((x-3.4)/1.2)**2-((a-3.0)/1.0)**2-((z-8.0)/.9)**2), 0, 1)
    sirt = np.exp(-(a/1.5)**2)*yum(x, 0, 5); r = gri+(krem-gri)*acik[:, None]; r = r+(koyu-r)*np.clip(ust*.85+sirt*.75, 0, 1)[:, None]; r = r+(koyu*.5-r)*(np.exp(-((gR-1.7)/.55)**2)*.9)[:, None]; r = np.where(kul[:, None], np.where(eic[:, None], [.20, .17, .15], [.022, .022, .026]), r)
    r = r*rs.lognormal(0, .28, tel)[:, None]*np.exp(.35*dal(1.6, 2))[:, None]; tt = t[0, :, 0]; band = np.interp(tt, [0, .25, .55, .78, 1], [.35, .8, 1.35, 1.0, .30]); uc = np.interp(tt, [0, .25, .55, .78, 1], [.5, .9, 1.15, 1.05, .85]); kr = np.where(acik[:, None] > .5, uc[None], band[None]); C = np.concatenate([np.clip(r[:, None]*kr[..., None], 0, .9), np.ones((tel, M, 1))], 2)
    cu = bpy.data.hair_curves.new('kurk'); cu.add_curves([M]*tel); cu.attributes['position'].data.foreach_set('vector', Q.astype(np.float32).ravel()); ra = (np.interp(boy, [.2, 1, 5], [.010, .013, .020])[:, None]*(1-.88*tt[None]**2)).astype(np.float32); at = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', ra.ravel()); cu.attributes.new('renk', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', C.astype(np.float32).ravel())
    m = bpy.data.materials.new('kurk'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); h = dugum(nt, 'ShaderNodeBsdfHairPrincipled', {'Roughness': .34, 'Radial Roughness': .45, 'Coat': .15}); h.parametrization = 'COLOR'; nt.links.new(dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color'], h.inputs['Color']); nt.links.new(h.outputs[0], dugum(nt, 'ShaderNodeOutputMaterial').inputs['Surface']); cu.materials.append(m)
    o = bpy.data.objects.new('kurk', cu); S.collection.objects.link(o); o.parent = kok; return kok

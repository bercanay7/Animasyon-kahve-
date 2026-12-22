"""Kızın dişi kavrayan eli: MakeHuman ağının (CC0) sol eli, parmak eklemlerinden bükülür, hedefe oturtulur; sağ el aynası. el(S, kl, hedef, parmak_yonu, avuc_yonu, olcek, ayna, omuz_noktasi)"""
import bpy, numpy as np, math
from kiz_kur import oku, altbol, KARISIM, yum
from kurt_kur import ag, malz, dugum, kabart, loft
def don(P, m, eks, aci):                    # nokta başına açıyla dönme
    eks = eks/np.linalg.norm(eks); c, s = np.cos(aci)[:, None], np.sin(aci)[:, None]; q = P-m; return m+q*c+np.cross(np.broadcast_to(eks, q.shape), q)*s+eks*(q@eks)[:, None]*(1-c)
_o = {}
def ham(kl, buk):
    V, G = oku(kl, {k: v for k, v in KARISIM.items() if 'macro' in k}); J = lambda a: V[np.unique(np.array(G['joint-'+a]))].mean(0); bil = J('l-hand'); dir_ = J('l-elbow'); kol = (bil-dir_)/np.linalg.norm(bil-dir_)
    E = {f: [J(f'l-finger-{f}-{j}') for j in (1, 2, 3, 4)] for f in range(1, 6)}; a = (E[3][0]-bil); a /= np.linalg.norm(a); c = E[2][0]-E[5][0]; c -= a*(c@a); c /= np.linalg.norm(c); n = np.cross(a, c)       # a parmak yönü, c başparmak tarafı, n avuç içi ya da sırtı
    F = [f for f in G['body'] if (V[f].mean(0)-bil)@kol > -.16 and np.linalg.norm(V[f].mean(0)-bil) < 1.6]; ix = np.unique(np.array(F)); yeni = np.full(len(V), -1); yeni[ix] = np.arange(len(ix)); P, Fq = altbol(V[ix], [[yeni[t] for t in f] for f in F])
    bas = E[1][3]-E[1][0]; n = n*np.sign(n@(E[1][2]-(bil+E[3][0])/2)) if abs(n@(E[1][2]-(bil+E[3][0])/2)) > .02 else n         # başparmak avuç tarafına düşer
    D = np.full((6, len(P)), 9.); 
    for f in range(1, 6):
        for j in range(3): A, B = E[f][j], E[f][j+1]; t = np.clip((P-A)@(B-A)/((B-A)@(B-A)), 0, 1)[:, None]; D[f] = np.minimum(D[f], np.linalg.norm(P-A-(B-A)*t, axis=1))
    en = D.argmin(0); R = P.copy(); uc = np.zeros(len(P))
    for f in range(1, 6):
        s = en == f
        for j in (2, 1, 0):
            A, B = E[f][j], E[f][j+1]; u = (B-A)/np.linalg.norm(B-A); L = np.linalg.norm(B-A); w = yum((P[s]-A)@u, -.10*L-.02, .22*L+.02); eks = np.cross(u, n) if f > 1 else np.cross(u, n*.8+(-c)*.6); R[s] = don(R[s], A, eks, w*math.radians(buk[f-1][j]))
        uc[s] = yum((P[s]-E[f][2])@((E[f][3]-E[f][2])/np.linalg.norm(E[f][3]-E[f][2])), .02, .16)
    mer = bil+a*np.linalg.norm(E[3][0]-bil)*.98+n*.13; T = np.stack([a, n, c], 1); return (R-mer)@T, Fq, uc, (bil-mer)@T
def el(S, kl, hedef, a, n, olc, ayna, omuz, kok=None, kes=None, buk=((12, 20, 15), (62, 72, 40), (66, 76, 42), (68, 76, 42), (70, 74, 40))):
    if buk not in _o: _o[buk] = ham(kl, buk)
    Q, Fq, uc, bil = _o[buk]; Q, bil = Q*olc, bil*olc; a = np.array(a, float); a /= np.linalg.norm(a); n = np.array(n, float); n -= a*(n@a); n /= np.linalg.norm(n); c = np.cross(n, a) if not ayna else np.cross(a, n); 
    if c[2] < 0: c = -c                     # başparmak yukarı
    T = np.stack([a, n, c], 0); V = np.array(hedef)+Q@T; b = np.array(hedef)+bil@T; ters = np.linalg.det(T) < 0
    N = np.cross(V[Fq[:, 1]]-V[Fq[:, 0]], V[Fq[:, 2]]-V[Fq[:, 0]]); m, bs, nt = malz('elten', Roughness=.5, Subsurface_Weight=.8, Subsurface_Scale=.045*olc, Coat_Weight=.05); bs.inputs['Subsurface Radius'].default_value = (1, .34, .18); nt.links.new(dugum(nt, 'ShaderNodeAttribute', attribute_name='renk').outputs['Color'], bs.inputs['Base Color']); kabart(nt, bs, [('ShaderNodeTexNoise', 7., .25)])
    r = np.array([.60, .34, .24])*(1-uc[:, None]*.45)+np.array([.62, .17, .12])*uc[:, None]*.45; ag(S, 'el', V, Fq[:, ::-1] if ters else Fq, m, kok, {'renk': r})
    # yün kol: bilekten omuza, bilekte bol
    o = np.array(omuz, float); t = np.linspace(0, 1, 40)[:, None]; y = (b-o)/np.linalg.norm(b-o); dir_ = (b+o)/2+np.array([-.4, 0, -.9])*olc*.3; M = (1-t)**2*(b+(T[0])*.05*olc)+2*t*(1-t)*dir_+t*t*o; tg = np.gradient(M, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; u = np.cross(tg, [0, 0, 1.]); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(tg, u); th = np.linspace(0, 2*np.pi, 60, endpoint=False)[None]
    rr = olc*(.30+.05*np.exp(-t/.05)-.04*np.exp(-((t-.1)/.05)**2)+.10*t+.022*np.sin(th*4+t*18)*np.minimum(1, t*6)+.02*np.sin(t*38+2*np.sin(th))); H = M[:, None]+rr[..., None]*(np.cos(th)[..., None]*u[:, None]+np.sin(th)[..., None]*v[:, None]); Vk, Fk = loft(H); Fk = Fk if kes is None else Fk[~kes(Vk[Fk].mean(1))]; ob = ag(S, 'kol', Vk, Fk, bpy.data.materials['yun'], kok); so = ob.modifiers.new('k', 'SOLIDIFY'); so.thickness = .05*olc

import json,re,sys,statistics as st,random
sys.path.insert(0,'/home/user/Animasyon-kahve-/araclar/analiz')
import tempo_kontrol as tk
R='/home/user/Animasyon-kahve-/'; S='/tmp/claude-0/s/168265060195/scratchpad/'
V={'olumsuzluk':dict(egri=R+'analiz/ekran/olumsuzluk-48/egri.json'),
   'dorian-gray':dict(egri=S+'icanaliz/dorian7.json',egri2=S+'icanaliz/dorian48.json'),
   'dune-mesihi':dict(egri=S+'icanaliz/dune48.json')}
def olcek_yazi(p):
    O={};Y={}
    if p=='olumsuzluk':
        for L in open(R+'olumsuzluk/lib/sahneler.js',encoding='utf8'):
            m=re.match(r"\s*P\('(P\d+)'",L)
            if m:
                k=re.findall(r",\s*'([GOYAKT])'\s*(?:,|\)\s*;)",L); O[m.group(1)]=k[-1] if k else '?'
                Y[m.group(1)]=('fillText' in L) or ('yazi:' in L) or (k and k[-1]=='K')
    elif p=='dorian-gray':
        d=json.load(open(R+'dorian-gray/planlar.json'))['planlar']
        for k,v in d.items(): O[k]=v['olcek'][:1]; Y[k]=bool(v['yazi'])
    else:
        for L in open(R+'dune-mesihi/PLANLAR.md',encoding='utf8'):
            c=[x.strip() for x in L.split('|')]
            if len(c)>4 and re.match(r'P\d+$',c[1]):
                O[c[1]]=c[3][:1]; Y[c[1]]=bool(re.search(r'yazı|ekrana|not "|başlık|"[A-ZÇĞİÖŞÜ0-9]',c[4]))
    return O,Y
def egri(f):
    pts=sorted(json.load(open(f)))
    def v(t):
        w=[y for x,y in pts if abs(x-t)<=1.5]
        if not w: w=[min(pts,key=lambda p:abs(p[0]-t))[1]]
        return st.median(w)
    return v
def run(p,ek='egri'):
    sh=json.load(open(S+p+'.json')); dur=sh['dur']
    at=sorted((max(0,s['at']),s['id']) for s in sh['shots'])
    O,Y=olcek_yazi(p)
    rows,_=tk.yukle(R+p+'/senaryo.json',R+p+'/timeline.js'); rows=tk.tara(rows,[])
    t=open(R+p+'/timeline.js',encoding='utf8').read(); i0=t.index('{',t.index('window.CUES'))
    cues,_=json.JSONDecoder().raw_decode(t[i0:])
    for r in rows: r['e']=cues[r['id']]['e']
    # yeni ad (her yerde): AD regex, ilk geçiş
    seen=set()
    for r in rows:
        n=[tk.kok(m.group(1)) for m in tk.AD.finditer(r['alt']) if m.group(1).split()[0] not in tk.YAYGIN and m.start()>0]
        new=[a for a in n if a not in seen]; seen.update(n); r['N']=len(new)
        b=set(r['bayrak']); r['tur']='soyut' if 'M' in b else ('ad' if ('A' in b or r['N']>=2) else ('soru' if 'T' in b else 'olay'))
    v=egri(V[p][ek]); D=dur
    cuts=[a for a,_ in at[1:]]
    def shot_at(x):
        c=[s for s in at if s[0]<=x]; return c[-1]
    W=[]
    t0=0.0
    while t0+2<=D-0.01:
        m=t0+1; sa,sid=shot_at(m)
        cue=[r for r in rows if r['s']<=m<r['e']]
        gaps=[(a['e'],b['s']) for a,b in zip(rows,rows[1:]) if b['s']-a['e']>1.0]
        sil=any(g0<t0+2 and g1>t0 for g0,g1 in gaps)
        W.append(dict(t=t0,sl=(v(t0+2)-v(t0))/2,kes=any(t0<c<=t0+2 for c in cuts),
            olc_deg=any(t0<c<=t0+2 and O.get(shot_at(c)[1])!=O.get(shot_at(c-0.01)[1]) for c in cuts),
            yazi=Y.get(sid,False),sessiz=sil,uzun=(m-sa)>6,tur=cue[0]['tur'] if cue else '-',cid=cue[0]['id'] if cue else '',sid=sid,olc=O.get(sid,'?')))
        t0+=2
    return dict(W=W,v=v,cuts=cuts,rows=rows,D=D,at=at,O=O,Y=Y)
def m(x): return (st.mean(x)*60,len(x)) if x else (float('nan'),0)
def perm(a,b,n=4000):
    if not a or not b: return float('nan')
    obs=st.mean(a)-st.mean(b); allv=a+b; k=0; rnd=random.Random(1)
    for _ in range(n):
        rnd.shuffle(allv); d=st.mean(allv[:len(a)])-st.mean(allv[len(a):])
        if abs(d)>=abs(obs): k+=1
    return k/n
def analiz(p,ek='egri'):
    X=run(p,ek); W=[w for w in X['W'] if 30<=w['t'] and w['t']+2<=X['D']-22]; v=X['v']; D=X['D']
    print(f"\n##### {p} [{ek}] dur {D:.0f} gövde pencere {len(W)}  gövde ort {m([w['sl'] for w in W])[0]:+.2f} p/dk  çözünürlük-sd {st.pstdev([w['sl'] for w in W])*60:.1f}")
    # 4 sn kesme sonrası vs kesmesiz
    cuts=[c for c in X['cuts'] if 30<=c<=D-26]
    post=[(v(c+4)-v(c))/4 for c in cuts]
    ctrl=[]; t=30.0
    while t+4<=D-22:
        if not any(t-2<=c<=t+4 for c in X['cuts']): ctrl.append((v(t+4)-v(t))/4)
        t+=1
    oc=[c for c in cuts if X['O'].get([s for s in X['at'] if s[0]<=c][-1][1])!=X['O'].get([s for s in X['at'] if s[0]<c][-1][1])]
    print(f"kesme sonrası 4sn: {m(post)[0]:+.2f} (n={len(post)}) | kesmesiz 4sn: {m(ctrl)[0]:+.2f} (n={len(ctrl)}) p={perm(post,ctrl):.2f}")
    for k in ['olay','soyut','ad','soru','-']:
        a=[w['sl'] for w in W if w['tur']==k]; print(f"  tür {k:6s} {m(a)[0]:+6.2f} p/dk n={m(a)[1]}", f"p(vs olay)={perm(a,[w['sl'] for w in W if w['tur']=='olay']):.2f}" if k!='olay' else '')
    for lab,f in [('sessiz',lambda w:w['sessiz']),('uzun>6s',lambda w:w['uzun']),('yazı',lambda w:w['yazi']),('kesme',lambda w:w['kes'])]:
        a=[w['sl'] for w in W if f(w)]; b=[w['sl'] for w in W if not f(w)]
        print(f"  {lab:8s} evet {m(a)[0]:+6.2f} (n={len(a)}) hayır {m(b)[0]:+6.2f} (n={len(b)}) p={perm(a,b):.2f}")
    # 6 sn'de >=3 puan olaylar
    print("  belirgin (6sn |Δ|>=3, 30s..son-22):")
    t=30; last=-99
    while t+6<=D-22:
        d=v(t+6)-v(t)
        if abs(d)>=3 and t-last>=6:
            cs=[r for r in X['rows'] if r['e']>t and r['s']<t+6]
            nc=sum(1 for c in X['cuts'] if t<c<=t+6)
            print(f"   {int(t//60)}:{int(t%60):02d}-{int((t+6)//60)}:{int((t+6)%60):02d} Δ{d:+.1f} kesme{nc} | "+' / '.join(f"{r['id']}[{r['tur']}] {r['alt'][:60]}" for r in cs))
            last=t
        t+=1
    return X
if __name__=='__main__':
    for p in V: analiz(p)
    analiz('dorian-gray','egri2')

"""Aynı anda duyulan ve birbirine yarım ses / çeyrek ses sürten notalar. cakisma.py [harfler] — ses üretmez, yalnız olayları yazar."""
import sys, os; R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R); os.chdir(R)
import numpy as np, saz, calgi, calgi2
OL=[]
def kay(ad,t,d,m,g): OL.append((t,t+d,m,ad,g))
import bolum_a, bolum_bk as M
P=[saz,calgi,calgi2,bolum_a,M]
def koy(ad,f):
    for m in P:
        if hasattr(m,ad): setattr(m,ad,f)
def melo(ad,okt0):
    def f(E,t,q,g=.1,p=0,y=.5,okt=None,son=.5,**k):
        o=okt0 if okt is None else okt
        for c,d in E: kay(ad,t,d*q,saz.pr(c)+12*o,g); t+=d*q
    return f
import types
saz.ney=melo('ney',0); saz.kemence=melo('kemence',0); saz.ninni=melo('ninni',0)
for m in (bolum_a,M): m.ney=saz.ney; m.kemence=saz.kemence
def tek(ad,okt0,s0):
    def f(c,t,g=.1,p=0,s=None,y=.3,sert=.5,okt=None,**k): kay(ad,t,min(s or s0,1.6),saz.pr(c)+12*(okt0 if okt is None else okt),g)
    return f
for ad,o,s in (('tanbur',-1,3.6),('kanun',0,1.2),('ud',-1,2.)): koy(ad,tek(ad,o,s))
def kanun_(c,t,g=.1,p=0,s=None,y=.3,okt=0,yum=0,**k): kay('kanun',t,min(s or 1.2,1.6),saz.pr(c)+12*okt,g)
koy('kanun',kanun_)
def ceng_(c,t,g=.1,p=0,s=2.9,y=.4,okt=0): kay('ceng',t,min(s,1.5),saz.pr(c)+12*okt,g)
koy('ceng',ceng_)
def zurna_(E,t,q,g=.05,p=0,y=1,son=.2,dem_=None,uzak=1.):
    for c,d in E: kay('zurna',t,d*q,saz.pr(c),g); t+=d*q
koy('zurna',zurna_)
koy('yayli',lambda n,t,s,g=.1,*a,**k: kay('yayli',t,s,n,g))
def titrer(c,t,s,g=.03,*a,**k): kay('titrer',t,s,saz.pr(c),g)
koy('titrer',titrer)
bos=lambda *a,**k: None
for m in P: m.ef=bos
calgi.koy=bos; saz.koy=bos; calgi2.koy=bos
# efekt çalanlar sussun
for ad in dir(saz):
    pass
H=sys.argv[1] if len(sys.argv)>1 else 'abcdefghijklmno'
F={'a':M.a,'b':M.b,'c':M.c,'d':M.d,'e':M.e,'f':M.f,'g':M.g,'h':M.h,'i':M.i,'j':M.j,'k':M.k_son,'l':M.l,'m':M.m2,'n':M.l2,'o':M.h2}
AD=['do','do#','re','mib','mi','fa','fa#','sol','sol#','la','sib','si']
ad=lambda m: f"{AD[int(round(m))%12]}{int(round(m))//12-1}{'' if abs(m-round(m))<.2 else '~'}"
for h in H:
    OL.clear(); M.kok(0); M.mekan(1.); F[h](); E=sorted(OL); S=[]
    for i,(a,b,m,x,g) in enumerate(E):
        for (c,d,n,y,g2) in E[i+1:]:
            if c>=b: break
            if (x,y)==('kanun','kanun'): continue
            o=min(b,d)-c
            if o<.38: continue
            i_=abs(m-n); r=i_%12; r=min(r,12-r)
            if .25<r<1.3 and i_<25: S.append((round(c,1),x,ad(m),y,ad(n),round(i_,2),round(o,1)))
    print('##',h,len(E),'olay'); son=-9
    for s in S:
        print('  ',*s)

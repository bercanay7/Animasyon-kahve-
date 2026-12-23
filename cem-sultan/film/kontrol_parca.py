from parca import *
L=[('kaftan',kaftan),('pabuc',pabuc),('oda',oda),('anahtar',anahtar),('gul',gul),('belge',belge),('sandik',sandik),('kapak',kapak),('tabut',tabut),('mum',mum),('kadeh',kadeh),('fil',fil),('kesit',kesit),('GEMI',GEMI),('CEM119',CEM119),('ELCI',ELCI),('MUHAF',MUHAF),('CEM57T',CEM57T),('TURK75',TURK75),('SIRT',SIRT),('KOLS',KOLS),('KOLD',KOLD),('ANNE',ANNE)]
S=np.zeros((4*500,6*500,3),np.uint8)
for j,(n,f) in enumerate(L):
    p=f(); q=p.ink; m=p.mask if p.mask is not None else np.ones_like(q); g=(np.array((120,140,150),f32)/255)*(1-m[...,None])+(KAGIT*(1-q[...,None])+MUR*q[...,None])*m[...,None]; k=480/max(q.shape); g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); y,x=(j//6)*500,(j%6)*500; S[y:y+g.shape[0],x:x+g.shape[1]]=np.clip(g*255,0,255); cv2.putText(S,n,(x+6,y+494),0,.8,(255,255,255),2)
cv2.imwrite('/tmp/claude-0/s/168265060195/scratchpad/cem/kon/parca.jpg',S)
h=HAR(); print(h.p.ink.shape); cv2.imwrite('/tmp/claude-0/s/168265060195/scratchpad/cem/kon/harita.jpg',cv2.resize((1-h.p.ink)*255,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA))
F=zemin(0); U=terazi(F,0,.12); kefe_altin(F,*U[1],90); cv2.imwrite('/tmp/claude-0/s/168265060195/scratchpad/cem/kon/terazi.jpg',cv2.convertScaleAbs(np.clip(F,0,1),alpha=255))

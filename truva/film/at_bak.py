"""8x yakin parcalardan izgarali bakis: python at_bak.py AD x0 y0 x1 y1 CIKTI genislik [izgara]"""
import sys, json, cv2, numpy as np
V='/tmp/claude-0/s/168265060195/scratchpad/truva/yakin'
ad,x0,y0,x1,y1=sys.argv[1],*map(float,sys.argv[2:6]); o=sys.argv[6]; w=int(sys.argv[7]); g=len(sys.argv)<9 or sys.argv[8]!='0'
j=json.load(open(f'{V}/yer.json'))[ad]; k=j['olcek']; A=cv2.imread(f'{V}/{ad}.png'); a=A[int((y0-j['y0'])*k):int((y1-j['y0'])*k), int((x0-j['x0'])*k):int((x1-j['x0'])*k)]
z=w/(x1-x0); a=cv2.resize(a,(w,int(w*(y1-y0)/(x1-x0))),interpolation=cv2.INTER_AREA if z<k else cv2.INTER_CUBIC)
if g:
    s_=next(s for s in (1,2,5,10,20,50,100,200) if s*z>=70)
    for v in range(int(x0//s_+1)*s_, int(x1), s_): X=int((v-x0)*z); cv2.line(a,(X,0),(X,a.shape[0]),(0,200,255),1); cv2.putText(a,str(v),(X+2,12),0,.42,(0,0,0),3); cv2.putText(a,str(v),(X+2,12),0,.42,(0,255,255),1)
    for v in range(int(y0//s_+1)*s_, int(y1), s_): Y=int((v-y0)*z); cv2.line(a,(0,Y),(w,Y),(0,200,255),1); cv2.putText(a,str(v),(2,Y-3),0,.42,(0,0,0),3); cv2.putText(a,str(v),(2,Y-3),0,.42,(0,255,255),1)
cv2.imwrite(o,a,[1,90]); print(o,a.shape,z)

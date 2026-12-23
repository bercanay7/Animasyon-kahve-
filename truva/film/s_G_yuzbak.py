import sys, cv2, numpy as np, json
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'; T=[]
S=9; HW=44; HH=30
for ad in sys.argv[2:]:
    j=json.load(open(f'../parca/{ad}.json')); im=cv2.imread(f'../parca/{ad}.png',-1); k=j['olcek']; gx=np.mean([g[0] for g in j['goz']]); gy=np.mean([g[1] for g in j['goz']]); M=np.float32([[S/k,0,(j['x0']-gx+HW)*S],[0,S/k,(j['y0']-gy+HH)*S]]); a=im[...,3:].astype(np.float32)/255; q=(im[...,:3]*a+np.array((90,50,80))*(1-a)).astype(np.uint8); q=cv2.warpAffine(q,M,(2*HW*S,2*HH*S),flags=cv2.INTER_CUBIC,borderValue=(90,50,80))
    for v in range(int((gx-HW)//10)*10,int(gx+HW)+10,10): x=int((v-gx+HW)*S); cv2.line(q,(x,0),(x,q.shape[0]),(0,220,255) if v%50==0 else (0,150,170),1); cv2.putText(q,str(v),(x+2,10),0,.36,(0,255,255),1)
    for v in range(int((gy-HH)//10)*10,int(gy+HH)+10,10): y=int((v-gy+HH)*S); cv2.line(q,(0,y),(q.shape[1],y),(0,220,255) if v%50==0 else (0,150,170),1); cv2.putText(q,str(v),(2,y-2),0,.36,(0,255,255),1)
    cv2.putText(q,ad,(300,24),0,.6,(0,0,255),2); T.append(q)
while len(T)%2: T.append(np.zeros_like(T[0]))
cv2.imwrite(O+sys.argv[1], np.vstack([np.hstack(T[i:i+2]) for i in range(0,len(T),2)]),[1,90])

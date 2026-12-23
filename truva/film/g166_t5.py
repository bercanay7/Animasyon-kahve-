import numpy as np, cv2, time
import ates
V='/tmp/claude-0/s/168265060195/scratchpad/truva/g166'
O=[]
for ad in ('g_alev_1','g_alev_2','g_alev_4','g_alev_6','g_alev_7','g_alev_9'):
    im,x,y=ates.kesik(ad,.3,8); f=640/im.shape[0]; q=im[...,:3]*(im[...,3:]/255.)+np.array((38,24,40))*(1-im[...,3:]/255.); q=cv2.resize(q,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); O.append(q)
cv2.imwrite(V+'/at1.jpg',np.clip(np.hstack(O),0,255).astype(np.uint8),[1,92]); print(np.hstack(O).shape)

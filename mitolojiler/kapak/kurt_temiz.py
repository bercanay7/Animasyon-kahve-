import cv2,numpy as np
im=cv2.imread('out/e1g.png',-1).astype(np.float32);M=cv2.imread('out/e1m.png',-1)[...,:3].astype(np.float32)/255;b,g,r=M[...,0],M[...,1],M[...,2]
yy=np.arange(im.shape[0])[:,None];tut=np.maximum(np.minimum(np.minimum(r,g),b),(np.minimum(g,b)-r)*(yy<690));tut=cv2.dilate((tut>.4).astype(np.uint8),np.ones((3,3)));tut=cv2.GaussianBlur(tut.astype(np.float32),(0,0),1)
Y,X=np.mgrid[:im.shape[0],:im.shape[1]];bol=((X<545)&(Y>572+np.clip((X-440)*.0,0,0))&(Y<850)).astype(np.float32);bol*=1-((Y<600)&(X>470)).astype(np.float32)
im[...,3]*=1-bol*(1-tut);cv2.imwrite('out/e1t.png',im.clip(0,255).astype(np.uint8))

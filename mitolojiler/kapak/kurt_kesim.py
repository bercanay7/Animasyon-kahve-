import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1],-1).astype(np.float32)/255;h,w=im.shape[:2];s=w/1300;a=im[...,3]
P=np.array([[-10,-10],[1310,-10],[1310,1120],[1215,1075],[1120,1050],[1010,1012],[905,985],[815,1000],[770,1060],[735,1120],[690,1210],[-10,1310]])*s
m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[P.astype(np.int32)],255);k=cv2.GaussianBlur((a>.35).astype(np.float32)*(m/255.),(0,0),5*s);k=np.clip((k-.5)*5*s+.5,0,1)
kag=np.array([.055,.05,.055]);b=im[...,:3]*a[...,None]+kag*(1-a[...,None]);cv2.imwrite(sys.argv[2],(np.dstack([b,k]).clip(0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])

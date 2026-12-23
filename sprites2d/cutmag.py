# cutmag.py <png> <name> : one object on a magenta background
import cv2,numpy as np,os,sys
im=cv2.imread(sys.argv[1]).astype(np.float32); b,g,r=im[...,0],im[...,1],im[...,2]; mg=np.minimum(b,r)-g
a=1-np.clip((mg-25)/70,0,1); d=np.maximum(mg,0)*(a<1); o=np.dstack([b-d*.9,g,r-d*.9,a*255]).clip(0,255).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats((o[...,3]>60).astype(np.uint8)); i=1+int(np.argmax(s[1:,4])); x,y,w,h=s[i,:4]; q=o[y:y+h,x:x+w]; m=cv2.dilate((l[y:y+h,x:x+w]==i).astype(np.uint8),np.ones((3,3))); q[m==0]=0
D='/home/claude/fitnessanimator/sprites2d/spr/'+sys.argv[2]; os.makedirs(D,exist_ok=True); cv2.imwrite(D+'/f0.png',q); print(q.shape)

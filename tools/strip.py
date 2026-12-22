# strip.py video out.jpg cols width start end step
import cv2,sys,numpy as np
v,o,c,w,a,b,s=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]); c=int(c); w=int(w); V=cv2.VideoCapture(v); f=[]; t=a; h=w*9//16
n=int(round((b-a)/s)); V.set(0,a*1000); k=0; fps=30
for i in range(int((b-a)*fps)):
    ok,im=V.read()
    if not ok: break
    if i>=k*s*fps-1e-6: q=cv2.resize(im,(w,h),interpolation=3); cv2.putText(q,f'{a+i/fps:.2f}',(3,12),0,.4,(255,255,255),1); f.append(q); k+=1
while len(f)%c: f.append(np.zeros_like(f[0]))
cv2.imwrite(o,np.vstack([np.hstack(f[i:i+c]) for i in range(0,len(f),c)]),[1,82])
